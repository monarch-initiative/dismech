---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-17T13:42:07.775986'
end_time: '2026-12-17T13:53:33.969414'
duration_seconds: 686.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ACO2-Related Optic Atrophy
  mondo_id: MONDO:1060120
  category: Mendelian
  causal_genes: ACO2
  omim_id: not recorded
  synonyms: optic atrophy 9; OPA9; infantile cerebellar-retinal degeneration; ICRD
provider_config:
  trajectory_id: a3f00d81-db28-4b5b-9253-a7579ad98b29
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: a3f00d81-db28-4b5b-9253-a7579ad98b29
trajectory_id: a3f00d81-db28-4b5b-9253-a7579ad98b29
answer_status: successful
citation_count: 37
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 21
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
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
  path: ACO2-Related_Optic_Atrophy-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: ACO2-Related_Optic_Atrophy-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000045 I have extracted the requested visual
    content from the document. - Figure 5 (panel b) displays the enzymatic activity
    of aconitase '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ACO2-Related Optic Atrophy
- **MONDO ID:** MONDO:1060120 (if available)
- **Causal gene(s):** ACO2
- **OMIM:** not recorded
- **Synonyms:** optic atrophy 9; OPA9; infantile cerebellar-retinal degeneration; ICRD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ACO2-Related Optic Atrophy** covering all of the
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

# ACO2-related optic atrophy: disease-characteristics report

**ACO2 is the causal gene** for the disease considered here, not the similarly named *OPA1* gene. Pathogenic ACO2 variants produce a spectrum that includes isolated optic atrophy with either dominant or recessive inheritance and, usually with biallelic variants, the more extensive infantile cerebellar-retinal degeneration (ICRD). These presentations should be linked in a knowledge base without treating every person with ACO2-related optic atrophy as having ICRD. Evidence below comes from published patients, families and research-derived cells—not an individual patient’s electronic health record. (charif2021dominantaco2mutations pages 1-3, gibson2020recessiveaco2variants pages 1-2)

The principal disease-specific studies and their ascertainment limitations are summarized here; the 2023–2024 work is discussed in detail below.

| Year and evidence source | Cohort / variants | Main measurements and findings | Key limitations |
|---|---|---|---|
| **2012 — Spiegel et al., human multicase study**; PMID **22405087**; [DOI](https://doi.org/10.1016/j.ajhg.2012.01.009) (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, blackburn2020expandingtheclinical pages 12-13) | Eight affected individuals from two families with homozygous ACO2 p.Ser112Arg and infantile cerebellar-retinal degeneration (ICRD). | Onset at 2–6 months; progressive optic and retinal atrophy, seizures, profound developmental impairment, and progressive cerebellar/cerebral atrophy. Aconitase activity was severely reduced; mutant ACO2 failed to complement yeast ACO1 deficiency. Survival was reported up to 18 years. | Small, founder-enriched cohort; no standardized phenotype frequencies or control group; severe recessive phenotype does not represent isolated OPA9 or dominant disease. |
| **2019 — Sharkia et al., international human cohort**; PMID **30689204**; [DOI](https://doi.org/10.1002/jimd.12022) (sharkia2019clinicalradiologicaland pages 2-3, sharkia2019clinicalradiologicaland pages 4-5, charif2021dominantaco2mutations pages 10-11) | Sixteen patients with biallelic ACO2 variants; 10/16 were homozygous for founder variant c.336C>G (p.Ser112Arg), while six were compound heterozygotes. | Seizures occurred in **13/16 (81%)** and severe microcephaly in **12/16 (75%)**. Typical course included early hypotonia, ataxia, esotropia, optic atrophy followed by retinal dystrophy, and initially normal MRI progressing to predominantly cerebellar atrophy. | Retrospective, genetically heterogeneous cohort; many findings reported qualitatively rather than with complete frequencies; founder enrichment limits generalizability. |
| **2020 — Gibson et al., human sibling report and literature review**; [DOI](https://doi.org/10.1002/ajmg.a.61634) (gibson2020recessiveaco2variants pages 1-2) | Brother and sister with recessive isolated OPA9; compound-heterozygous c.[487G>T];[1894G>A], p.[(Val163Leu)];[(Val632Met)]. | Bilateral optic atrophy/pallor, reduced vision, refractive errors, dyschromatopsia or exotropia, and reduced optic pathways without the severe neurodevelopmental phenotype of ICRD. The literature review identified five earlier biallelic OPA9 cases from three families. | Two new patients; no functional assay in the reported siblings; variant position alone could not predict OPA9 versus ICRD severity. |
| **2021 — Charif et al., European human cohort with fibroblast studies**; [DOI](https://doi.org/10.1093/braincomms/fcab063) (charif2021dominantaco2mutations pages 1-3) | **61** individuals with ACO2 variants: **50 dominant** and **11 recessive** cases. | Recessive disease was more severe. Extraocular manifestations occurred in **11%** of dominant and **27%** of recessive cases. Patient fibroblasts showed reduced ACO2 abundance/activity, impaired respiration with citrate or pyruvate, restoration with downstream TCA-cycle intermediates, and reduced mtDNA abundance. | Ascertainment through genetically unresolved optic-neuropathy cohorts; incomplete phenotype data; fibroblasts may not reproduce retinal-ganglion-cell biology. |
| **2024 — Amore et al., cross-sectional comparative human study**; [DOI](https://doi.org/10.1016/j.ajo.2024.01.011) (amore2024afg3l2andaco2linked pages 1-2, amore2024afg3l2andaco2linked pages 2-3) | **23 ACO2** patients (44 eyes) compared with 13 AFG3L2 patients (26 eyes) and 72 OPA1 patients (143 eyes); 17 ACO2 patients were clinically affected and six subclinical. | All groups had bilateral, temporal-predominant optic atrophy. ACO2 cases had greater nasal and average RNFL thickness and better sectorial GCL preservation than AFG3L2 and OPA1 cases, suggesting comparatively preserved retinal ganglion cells. | Cross-sectional and retrospective; modest ACO2 sample; no longitudinal progression estimates; comparator findings cannot be assumed to establish an ACO2-specific mechanism. |
| **2024 — Yang et al., single human case with functional and transcriptomic analyses**; [DOI](https://doi.org/10.3389/fncel.2024.1492048) (yang2024transcriptomeanalysesreveal pages 1-2, yang2024transcriptomeanalysesreveal pages 6-6) | One girl with ICRD and compound-heterozygous c.854A>G (p.Asn285Ser) and c.1183C>T (p.Arg395Cys). | Biallelic leukocytes retained approximately **29.3%** of wild-type aconitase activity and **43.5%** of normal mtDNA copy number; monoallelic relatives retained approximately 69.0% activity and 61.4% mtDNA. Integrated transcriptomics identified 80 candidates, including validated ACO2-correlated LRP8 and ANK3. | Single family; leukocytes and public organoid datasets rather than patient neural tissue; structural and transcriptomic findings are partly predictive or associative. |
| **2024 — Penkl et al., exploratory two-patient treatment report**; [DOI](https://doi.org/10.3390/metabo14040238) (penkl2024anaplerotictherapyusing pages 5-8, penkl2024anaplerotictherapyusing pages 8-10) | Two brothers homozygous for c.2335_2340delCAACAG (p.Gln779_Gln780del); fibroblasts retained about 40% ACO2 activity. Triheptanoin was titrated to 35% of daily calories. | After two months, patient 1 improved from **35/66 to 46/66** on HFMS and patient 2 from **44/64 to 60/64** on CHOP-INTEND; patient 2 scored 56/64 at six months. Urinary succinate, malate, and fumarate increased. Nausea/vomiting occurred; therapy was stopped after two years because perceived daily benefit was modest. | Uncontrolled compassionate-use report; only two patients; motor scales were not validated for ACO2 deficiency; placebo, rehabilitation, learning, and natural-history effects cannot be excluded. |
| **2026 — Beaulieu et al., multicenter dominant-ACO2 human cohort**; [DOI](https://doi.org/10.1001/jamaophthalmol.2026.0634) (beaulieu2026clinicalandgenetic pages 6-11, beaulieu2026clinicalandgenetic pages 11-15, beaulieu2026clinicalandgenetic pages 15-18) | **49** included dominant cases from 37 families; 29 unique variants were represented, including missense, frameshift, nonsense, splice, in-frame deletion, and whole-exon-9 deletion alleles. | Median diagnosis age was 24 years and median acuity 0.46 logMAR. OCT showed RNFL thinning in **43/43** and GCL thinning in **37/38 (97%)**. Temporal disc pallor occurred in 33/41; 16/29 had color-vision defects. Additional symptoms affected 20/49, including three foveopathies and one retinitis pigmentosa. | Mostly retrospective and cross-sectional; heterogeneous imaging platforms; no formal penetrance or longitudinal progression estimate; several variants remained VUS and genotype–phenotype correlation was not demonstrated. |


*Table: Disease-specific human evidence spanning severe recessive ICRD, isolated recessive OPA9, dominant optic atrophy, functional assays, and exploratory triheptanoin treatment. Limitations emphasize small cohorts, ascertainment bias, and the lack of controlled therapeutic or longitudinal studies.*

## 1. Disease information and identifiers

**Definition.** ACO2 encodes mitochondrial aconitase, which catalyzes the citrate-to-isocitrate step of the tricarboxylic-acid cycle. Optic atrophy 9 (*OPA9*) denotes an ACO2-associated optic-neuropathy phenotype; *ICRD* denotes the usually more severe, early-onset neurodevelopmental and retinal phenotype. The clinical spectrum is broader than a simple isolated-versus-syndromic division: biallelic variants can cause either presentation, whereas heterozygous pathogenic variants are established causes of predominantly isolated dominant optic atrophy. (charif2021dominantaco2mutations pages 1-3, gibson2020recessiveaco2variants pages 1-2)

**Identifier reconciliation.** The supplied disease identifier is `MONDO:1060120 (ACO2-related optic atrophy)`; its mapping to other identifiers was not independently verified in the retrieved papers. Published identifiers are **OMIM #616289, optic atrophy 9**; **OMIM #614559, infantile cerebellar-retinal degeneration**; and **OMIM *100850, the ACO2 gene**, not an additional disease. One Gibson article prints “614599” for ICRD, inconsistent with independent ACO2 reports identifying **614559**; do not propagate that apparent transposition. ACO2-specific Orphanet, ICD-10/11 and MeSH identifiers could not be verified, and general optic-atrophy codes should not be presented as disease-specific. Synonyms include *OPA9*, *ACO2-associated optic neuropathy*, *ACO2-linked dominant optic atrophy* and, for the severe recessive presentation, *ICRD*. (gibson2020recessiveaco2variants pages 1-2, sharkia2019clinicalradiologicaland pages 1-2, charif2021dominantaco2mutations pages 1-3)

**Evidence provenance.** Frequencies below describe selected research cohorts with differing enrollment and examination completeness. They are **not** population frequencies, prospective natural-history estimates or pooled estimates across overlapping series. (beaulieu2026clinicalandgenetic pages 11-15, sharkia2019clinicalradiologicaland pages 2-3)

## 2. Etiology, risk and protective factors

The primary cause is an inherited or occasionally newly arising **germline ACO2 sequence or deletion variant** that impairs mitochondrial aconitase function. Both a single pathogenic allele and two pathogenic alleles can be sufficient, depending on the variants and phenotype. In the 2019 biallelic series, **10/16** patients were homozygous for the founder variant **c.336C>G, p.Ser112Arg**; this is a family/population genetic observation, not a global risk estimate. Consanguinity can increase the chance of a child inheriting two copies of an allele in affected families. (sharkia2019clinicalradiologicaland pages 2-3, spiegel2012infantilecerebellarretinaldegeneration pages 1-2, neumann2020haploinsufficiencydueto pages 1-2, penkl2024anaplerotictherapyusing pages 5-8)

**Variant interpretation matters.** In a 2026 series, **c.220C>G, p.Leu74Val** had a reported gnomAD frequency of **0.0047** and was treated as benign when present alone: three carriers were unaffected, and an affected carrier with no second established molecular cause was excluded. Earlier reports found it alongside another allele in some recessive OPA9 cases. Consequently, its co-occurrence with disease is **not** evidence that it independently causes dominant optic atrophy or protects against it. The reported frequency pertains to this allele, not the prevalence of ACO2 disease. (beaulieu2026clinicalandgenetic pages 11-15, gibson2020recessiveaco2variants pages 1-2)

**Non-genetic factors.** Fever or intercurrent infection coincided with symptom onset, episodic ataxia, or transient visual deterioration in several biallelic cases; infection is an observed *stress-associated exacerbating context*, not the inherited cause. Oxidative challenge increased death of ACO2-mutant **fibroblasts**, but no clinical study establishes a particular toxin, smoking, alcohol exposure, diet, occupation, radiation, age or sex as an ACO2-specific risk factor. No human protective allele, modifier gene, preventive dietary pattern, or validated gene–environment interaction was established. (tozawa2021complexhereditaryspastic pages 1-2, blackburn2020expandingtheclinical pages 2-3, penkl2024anaplerotictherapyusing pages 3-5, neumann2020haploinsufficiencydueto pages 1-2)

## 3. Phenotypes and functional impact

| Phenotype; type | Pattern, onset, severity and observed frequency | Function and evidence qualification |
|---|---|---|
| **Reduced visual acuity, bilateral optic-disc pallor/atrophy**; symptom and examination sign | Often insidious in childhood, but recognition can be later. In a **2026 dominant** series, median best-corrected visual acuity was **0.46 logMAR** (approximately 20/63; 45 measured); restricted temporal pallor occurred in **33/41**, diffuse pallor in **7/41**, and one examined disc appeared normal. Severity ranged from little impairment to legal blindness. In the separate **2024 comparative** study, all genetic groups showed bilateral temporal-predominant atrophy. | Limits reading, schooling, mobility and other vision-dependent tasks; no ACO2-specific EQ-5D or SF-36 estimate was identified. The 2026 examination denominator is **41**, not 49. (beaulieu2026clinicalandgenetic pages 11-15, amore2024afg3l2andaco2linked pages 1-2, beaulieu2026clinicalandgenetic pages 15-18) |
| **Retinal nerve-fiber and ganglion-cell-layer thinning; visual-field and color defects**; imaging/functional signs | In the 2026 dominant series, retinal nerve-fiber-layer thinning was present in **43/43** imaged patients; ganglion-cell-layer thinning in **37/38 (97%)**; visual-field mean deviation was worse than −2 dB in **17/24 (71%)**; color-vision defect in **16/29 (55%)**. | Central visual-field and color deficits can compound acuity loss. Different OCT devices prevented pooling raw thicknesses. A separate 2024 comparison found comparatively better preserved nasal/average nerve-fiber and ganglion-cell thickness in ACO2 than in *OPA1* or *AFG3L2* cases; this does not imply normal retinal structure. (beaulieu2026clinicalandgenetic pages 11-15, amore2024afg3l2andaco2linked pages 1-2) |
| **Retinal dystrophy, foveal changes, strabismus, nystagmus, refractive errors**; ocular signs | Retinal dystrophy emerges in many severe infantile cases but is **not obligatory** in isolated OPA9. In the 2026 dominant series, **three** patients had unusual foveopathy and **one** had retinitis pigmentosa. Esotropia is prominent in recessive infantile series; the two Gibson recessive-OPA9 siblings had exotropia and largely preserved neurodevelopment. | Retinal disease can add photoreceptor-related impairment; strabismus and refractive errors may be independently treatable, without reversing optic neuropathy. Do not assign an ICRD retinal-dystrophy frequency to dominant OPA9. (beaulieu2026clinicalandgenetic pages 11-15, sharkia2019clinicalradiologicaland pages 2-3, gibson2020recessiveaco2variants pages 1-2) |
| **Hypotonia, ataxia, developmental delay, impaired speech and mobility**; neurological signs/developmental manifestations | In the original eight severe cases, onset was **2–6 months** and disability became profound. The 2019 biallelic series describes early truncal hypotonia and ataxia, with most children not walking independently or acquiring language, although milder courses occur. | Severe cases need sustained assistance with movement, communication and daily care. These findings do **not** define isolated OPA9. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, sharkia2019clinicalradiologicaland pages 2-3, blackburn2020expandingtheclinical pages 1-2) |
| **Seizures, microcephaly and brain atrophy**; clinical and imaging signs | In the **2019 biallelic cohort**, seizures occurred in **13/16 (81%)** and severe microcephaly in **12/16 (75%)**. MRI may initially appear normal and later show predominantly cerebellar, sometimes cerebral, atrophy. | Seizures and loss of motor/developmental abilities add substantial morbidity; cohort-specific percentages must not be applied to all ACO2 genotypes. (sharkia2019clinicalradiologicaland pages 4-5, sharkia2019clinicalradiologicaland pages 3-4, lail2023childneurologyprogressive pages 1-2) |
| **Aconitase deficiency and reduced mitochondrial-DNA abundance**; laboratory/research abnormalities | In a 2024 single-family study, the affected child’s leukocyte aconitase activity was approximately **29.3%** of wild-type and mitochondrial-DNA copy number approximately **43.5%**; monoallelic relatives measured **69.0%** and **61.4%**, respectively. | Supports variant assessment, but neither assay has validated sensitivity, specificity or a universal clinical cutoff; routine metabolic screening may be normal. (yang2024transcriptomeanalysesreveal pages 6-6, lail2023childneurologyprogressive pages 1-2) |

**Ontology annotation rule.** The corresponding phenotype *labels* to map in an HPO-enabled knowledge base are optic atrophy, decreased visual acuity, abnormal color vision, visual-field defect, retinal dystrophy, esotropia/exotropia, nystagmus, hypotonia, ataxia, global developmental delay, seizures, microcephaly and cerebellar atrophy. Retrieved primary texts did not verify their exact HP identifiers or official ontology labels, so **no HP CURIEs are assigned rather than guessed**. (beaulieu2026clinicalandgenetic pages 11-15, sharkia2019clinicalradiologicaland pages 2-3)

## 4. Genetic and molecular information

**Gene and allele classes.** ACO2 is nuclear-encoded; disease-associated variants reported across families include missense, frameshift, nonsense, splice-altering, small in-frame deletion and exon-level deletion alleles. They are generally germline, not tumor-derived somatic variants. For dominant disease, an in-frame **c.1699_1749del51** segregated with optic atrophy; patient fibroblasts showed reduced ACO2 protein and respiratory capacity even though baseline measured aconitase activity was not reduced. This illustrates why a single functional readout cannot classify every variant. Loss of protein or effective enzyme function supports **loss of function/haploinsufficiency** in at least some dominant cases; a general dominant-negative mechanism for all missense variants is **not established**. (neumann2020haploinsufficiencydueto pages 1-2, charif2021dominantaco2mutations pages 4-5, beaulieu2026clinicalandgenetic pages 15-18)

**Representative biallelic genotypes, with phenotype-specific evidence:** c.336C>G (**p.Ser112Arg**), a founder-enriched ICRD allele; c.[487G>T];[1894G>A] (**p.[Val163Leu];[Val632Met]**), isolated recessive OPA9 in two siblings; c.[854A>G];[1183C>T] (**p.[Asn285Ser];[Arg395Cys]**), ICRD in a 2024 case; and homozygous c.2335_2340delCAACAG (**p.Gln779_Gln780del**) in two treated brothers. In a 2023 diagnostic case, c.2105_2106delAG (**p.Gln702Argfs*9**) was considered likely pathogenic and c.988C>T (**p.Pro330Ser**) a VUS; the second allele’s phase could not be confirmed because a paternal sample was unavailable. The 2023 neonatal case’s homozygous **c.1508G>C, p.Gly503Ala** was absent from the population/clinical databases checked by its authors and was supported by muscle functional assays. **Classification is variant-, evidence- and laboratory-specific; these examples are not a blanket ClinVar adjudication.** (sharkia2019clinicalradiologicaland pages 2-3, gibson2020recessiveaco2variants pages 1-2, yang2024transcriptomeanalysesreveal pages 1-2, penkl2024anaplerotictherapyusing pages 5-8, lail2023childneurologyprogressive pages 1-2, ricci2023biochemicalcharacterizationon pages 2-4)

A 2026 series detected a whole-**exon 9 deletion**, demonstrating the relevance of copy-number analysis; it did **not** establish recurrent pathogenic aneuploidies or translocations. No validated ACO2-specific modifier gene, protective allele, anticipation mechanism, disease-defining DNA-methylation signature or clinically established epigenetic abnormality was found. The verified gene reference is **OMIM *100850**; an HGNC CURIE was not verified and is therefore omitted. (beaulieu2026clinicalandgenetic pages 11-15, charif2021dominantaco2mutations pages 1-3, yang2024transcriptomeanalysesreveal pages 1-2)

## 5. Environmental and lifestyle information

ACO2-related disease is **not infectious or zoonotic**: the gene defect is primary. Illness and fever can transiently worsen a genetically affected person’s symptoms, including documented episodic visual loss; a 2024 family report describes febrile illness before neurological deterioration and renewed tremor during high-energy-demand periods. These are observations, not controlled evidence that antipyretics or infection prevention alter optic-nerve degeneration. No ACO2-specific causal evidence establishes pollution, occupation, smoking, exercise, alcohol, radiation or particular foods as disease triggers or protective exposures. (tozawa2021complexhereditaryspastic pages 1-2, penkl2024anaplerotictherapyusing pages 5-8, neumann2020haploinsufficiencydueto pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain; “inferred” marks an unproven transition.**

1. **A pathogenic germline ACO2 variant leads to** reduced effective mitochondrial aconitase protein or catalytic function; the amount of impairment varies by allele and genotype. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, neumann2020haploinsufficiencydueto pages 1-2, yang2024transcriptomeanalysesreveal pages 6-6)
2. **Reduced aconitase function leads to** impaired mitochondrial citrate → cis-aconitate → isocitrate flux through the early TCA cycle; patient fibroblasts also show citrate accumulation in a 2026 analysis. (charif2021dominantaco2mutations pages 1-3, beaulieu2026pathophysiologicalinsightsinto pages 3-6)
3. **The impaired TCA step leads to** substrate-dependent respiratory dysfunction and metabolic remodeling: patient fibroblasts respired less effectively on citrate or pyruvate, whereas supplying other TCA intermediates restored respiration in experimental conditions. This bypass is demonstrated **in cells**, not as a proven patient therapy. (charif2021dominantaco2mutations pages 1-3)
4. **Branch A:** ACO2 dysfunction **is associated with and may lead to** reduced mitochondrial-DNA abundance and altered transcription; the causal intermediate connecting aconitase to mitochondrial-DNA maintenance remains incompletely resolved. Fibroblast and leukocyte depletion was measured, but it was not uniform across assays and models. (neumann2020haploinsufficiencydueto pages 1-2, yang2024transcriptomeanalysesreveal pages 6-6, beaulieu2026pathophysiologicalinsightsinto pages 3-6)
5. **Branch B:** ACO2 dysfunction **increases susceptibility to** cell death after experimentally imposed oxidative stress in mutant fibroblasts; **inferred:** analogous stress susceptibility contributes to neuronal injury in patients. Baseline superoxide production and morphology were not necessarily abnormal, and disease-specific retinal apoptosis has not been directly demonstrated by those fibroblast experiments. (neumann2020haploinsufficiencydueto pages 1-2)
6. **Branches A and B, together with impaired energy metabolism, plausibly lead to** retinal-ganglion-cell dysfunction and loss, resulting in bilateral optic-nerve pallor, retinal-layer thinning, field defects and visual impairment. This neuron-level causal bridge is **inferred** from human anatomy/imaging and cellular studies, not proven by directly assaying living human retinal ganglion cells. Greater biallelic dysfunction **can result in** additional retinal and cerebellar injury, developmental disability and seizures; genotype-to-severity prediction remains imperfect. (amore2024afg3l2andaco2linked pages 1-2, beaulieu2026clinicalandgenetic pages 11-15, sharkia2019clinicalradiologicaland pages 2-3, gibson2020recessiveaco2variants pages 1-2)

**Recent molecular profiling.** A 2024 single-family study combined patient leukocytes and publicly available cerebellar/retinal-organoid transcriptomes; it identified **80 candidate genes**, with ACO2-correlated **LRP8** and **ANK3** protein changes independently checked by Western blot. These are exploratory associations, **not proven modifier genes**. A 2026 patient-fibroblast study measured **130 metabolites**, identified a **14-metabolite** signature including citrate accumulation and amino-acid alterations, and reported changes in immune-related and cell-cycle-related transcription; fibroblast compensation and tissue specificity limit direct inference to optic-nerve neurons. No ACO2-disease-specific single-cell atlas, spatial transcriptome, validated disease lipidomic/proteomic diagnostic signature, or causal Wnt/MAPK/mTOR/PI3K–AKT pathway was established. Findings about ACO2 in Parkinson disease or *C. elegans* immunity should **not** be recoded as demonstrated immune or epigenetic pathology in ACO2-related optic atrophy. (yang2024transcriptomeanalysesreveal pages 1-2, beaulieu2026pathophysiologicalinsightsinto pages 3-6, beaulieu2026pathophysiologicalinsightsinto pages 1-3, neumann2020haploinsufficiencydueto pages 5-6)

The most defensible pathway annotations, pending external ontology lookup, are mitochondrial aconitase activity, tricarboxylic-acid cycle, cellular respiration, mitochondrial-DNA maintenance and neuronal/visual-system degeneration. Relevant cell labels are retinal ganglion cell, optic-nerve axon, and—in retinal-dystrophy presentations—photoreceptor; the precise neuronal targets of cerebellar disease remain undetermined. **No GO or CL CURIE is assigned without a verified identifier and label.** (charif2021dominantaco2mutations pages 1-3, amore2024afg3l2andaco2linked pages 1-2, sharkia2019clinicalradiologicaland pages 2-3)

## 7. Anatomical structures affected

**Primary sites:** both optic nerves and their retinal ganglion-cell bodies/axons in predominantly isolated optic atrophy. A 2024 comparative study described **bilateral** temporal-predominant pallor; the 2026 study measured corresponding inner-retinal thinning. **Additional sites in syndromic disease:** cerebellum and cerebral cortex, corpus callosum and retinal photoreceptor-containing layers; optic pathways can appear reduced on MRI. Clinical consequences can extend to motor, developmental and seizure networks. **Subcellular site:** the mitochondrial compartment, where the nuclear-encoded aconitase acts. The retrieved sources do not justify assigning a disease-specific lateralized lesion or a particular cerebellar cell type. Exact UBERON, CL and GO cellular-component identifiers were not verified and are intentionally not supplied. (amore2024afg3l2andaco2linked pages 1-2, beaulieu2026clinicalandgenetic pages 11-15, spiegel2012infantilecerebellarretinaldegeneration pages 1-2, gibson2020recessiveaco2variants pages 1-2, charif2021dominantaco2mutations pages 1-3)

## 8. Temporal development

Isolated optic atrophy is commonly recognized insidiously in childhood or adolescence, but presentation ranges into adulthood; **age at diagnosis is not age at onset**. The 2026 dominant series’ median diagnostic age was **24 years** (IQR **8–51**; 45 individuals), illustrating late recognition as well as variable presentation. Severe ICRD began at **2–6 months** in the original families. Early MRI can be unremarkable and subsequently show progressive cerebellar/cerebral atrophy: in a 2023 patient, MRI at **11 months** appeared normal while repeat imaging at **4 years** showed marked cerebellar/vermis atrophy. The biallelic clinical spectrum also includes episodic infection-associated manifestations and occasionally milder or more slowly progressive disease. There is no validated staging system, population progression rate, remission probability, or established therapeutic window; transient recovery after a febrile visual episode is **not** remission of the underlying inherited disorder. (beaulieu2026clinicalandgenetic pages 11-15, spiegel2012infantilecerebellarretinaldegeneration pages 1-2, lail2023childneurologyprogressive pages 1-2, tozawa2021complexhereditaryspastic pages 1-2, sharkia2019clinicalradiologicaland pages 9-10)

## 9. Inheritance and population

**Dominant and recessive ACO2 disease both occur.** A 2021 selected European optic-neuropathy series identified **61** ACO2-variant cases, **50 dominant** and **11 recessive**; recessive cases were more severely affected and had extraocular findings in **27%**, compared with **11%** in dominant cases. These proportions are **within that ascertainment frame**, not an incidence or inheritance distribution for all affected people. The 2019 biallelic series’ **10/16** c.336C>G homozygotes reflect a reported founder-enriched subgroup; isolated cases and families are reported across multiple populations. Published data do not establish global incidence, prevalence per 100,000, carrier frequency, population sex ratio, penetrance percentage, mosaicism frequency or genetic anticipation. The 2026 dominant cohort contained 33 males and 16 females, but its sampling ratio does **not** establish male susceptibility; markedly variable expression and subclinical relatives are documented. (charif2021dominantaco2mutations pages 1-3, sharkia2019clinicalradiologicaland pages 2-3, beaulieu2026clinicalandgenetic pages 11-15, amore2024afg3l2andaco2linked pages 2-3)

## 10. Diagnosis and differential diagnosis

**Clinical work-up.** Record family history, visual acuity, color vision, fields, fundus findings, and OCT of peripapillary retinal nerve-fiber and macular ganglion-cell layers. Assess for retinal disease with multimodal imaging and electroretinography when suspected. For infants or patients with neurologic findings, evaluate development, gait/tone, seizures, hearing as indicated and serial brain MRI; EEG may characterize seizures, while electrophysiology may distinguish retinal from optic-pathway involvement. Normal initial MRI or routine blood/metabolic investigations do **not** rule out ACO2 disease. Muscle biopsy may show nonspecific mitochondriopathy; one severe 2023 case used muscle ACO2 protein and enzyme measurement to help establish pathogenicity. (beaulieu2026clinicalandgenetic pages 11-15, beaulieu2026clinicalandgenetic pages 15-18, lail2023childneurologyprogressive pages 1-2, ricci2023biochemicalcharacterizationon pages 2-4, spiegel2012infantilecerebellarretinaldegeneration pages 1-2)

**Molecular confirmation.** Include **ACO2** on a hereditary-optic-neuropathy panel; include broader inherited-retinal-disease and mitochondrial/nuclear-neurometabolic genes when findings are syndromic or genetically unresolved. Exome sequencing, with parental segregation/phasing where possible, has diagnosed recessive cases; genome sequencing or a panel with copy-number analysis can identify alleles missed by sequence-only approaches, including the reported ACO2 exon-9 deletion. Interpret variants using established ACMG/AMP criteria, allele frequency, family segregation and phenotype; research-based aconitase activity, protein abundance and mitochondrial-DNA measurements can help adjudicate uncertain alleles but are not validated stand-alone diagnostic tests. A 2023 case illustrates the problem of unconfirmed trans phase and a missense VUS requiring functional follow-up. Karyotyping, FISH, repeat-expansion and mitochondrial-DNA testing are **not specific tests of the nuclear ACO2 gene**; they may have roles in a broader differential. Chromosomal microarray is not a substitute for ACO2 sequence analysis, though dosage analysis can address larger deletions. (beaulieu2026clinicalandgenetic pages 11-15, lail2023childneurologyprogressive pages 1-2, yang2024transcriptomeanalysesreveal pages 1-2, ricci2023biochemicalcharacterizationon pages 2-4)

**Differential.** *OPA1*-related dominant optic atrophy, *AFG3L2*-related optic atrophy, *WFS1*-related disease, mitochondrial-DNA Leber hereditary optic neuropathy and other inherited or acquired optic neuropathies can overlap clinically; combined retinal dystrophy and infantile neurodegeneration substantially widen the genetic/metabolic differential. A 2024 direct comparison found relatively preserved retinal layers in ACO2 patients compared with *OPA1* and *AFG3L2* patients, but OCT alone does not definitively identify the gene. No ACO2-specific society diagnostic criteria or universal biochemical diagnostic threshold was identified. (amore2024afg3l2andaco2linked pages 1-2, spiegel2012infantilecerebellarretinaldegeneration pages 1-2)

## 11. Outcome and prognosis

Prognosis depends greatly on phenotype and alleles. Isolated optic atrophy may remain relatively mild or substantially impair vision, while severe early ICRD can cause profound lifelong motor, communication and visual disability. The original eight severe patients included survival to **18 years**, but survival to that age is **not** a life-expectancy estimate. A different 2023 neonatal ACO2 case progressed to respiratory failure and death at **5 months**; conversely, isolated recessive OPA9 siblings retained largely normal development into adolescence. In the 2026 dominant series, retinal imaging and acuity correlated, but no prospective visual-decline rate or validated individual prognostic biomarker emerged. Neither disease-specific mortality rate, five-/ten-year survival probability nor standardized quality-of-life score is available from the assessed cohorts. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, ricci2023biochemicalcharacterizationon pages 1-2, gibson2020recessiveaco2variants pages 1-2, beaulieu2026clinicalandgenetic pages 6-11)

## 12. Treatment and current implementation

**Established practice is supportive, phenotype-directed care rather than a proven ACO2-correcting therapy.** Appropriate services include refractive correction and low-vision rehabilitation; assessment and management of strabismus; seizure treatment when indicated; and individualized physiotherapy, occupational and speech/developmental support, nutrition, and management of intercurrent illness in severely affected children. In the 2019 recessive cohort, most seizures were reported controlled with conventional antiseizure drugs; this does not constitute an ACO2-specific drug response rate. No evidence supports surgery to reverse inherited optic-nerve atrophy. (gibson2020recessiveaco2variants pages 1-2, sharkia2019clinicalradiologicaland pages 4-5, penkl2024anaplerotictherapyusing pages 5-8)

**Exploratory anaplerotic treatment, April 2024.** Two brothers homozygous for **c.2335_2340delCAACAG** received **triheptanoin**, titrated to **35% of daily caloric intake**, to supply TCA intermediates downstream of aconitase. One motor-scale score increased **35/66 → 46/66** and the other **44/64 → 60/64** after two months (**56/64** at six months). Urinary downstream TCA intermediates increased, supporting substrate delivery. **Nausea/vomiting** occurred; the family stopped treatment after approximately **two years** because perceived everyday benefit was modest. These are uncontrolled observations in **two patients**, using scales not validated specifically for ACO2 disease; neither efficacy, disease-modification nor optimal dosing is established. The retrieved cropped study figures depict the reduced patient enzyme activity and the individual motor-scale trajectories, rather than a controlled trial effect. (penkl2024anaplerotictherapyusing pages 5-8, penkl2024anaplerotictherapyusing pages 8-10, penkl2024anaplerotictherapyusing media 14180a3f, penkl2024anaplerotictherapyusing media 18554cf7)

**Pipeline and negatives.** ACO2-targeted gene replacement/editing, RNA therapy, cell therapy, antioxidants and other targeted metabolic interventions remain unproven for this disorder; treatments used for *other* optic neuropathies must not be presented as approved ACO2 therapies. Searches of the clinical-trial registry returned no identifiable **ACO2-specific interventional trial or NCT identifier**. No disease-specific pharmacogenomic rule, comparative treatment-response rate, licensed curative drug or validated treatment algorithm was established. Suggested intervention *labels* for subsequent NCIT curation include low-vision rehabilitation, physical therapy, occupational therapy, speech therapy, seizure management, strabismus surgery and investigational triheptanoin treatment; **no NCIT CURIE is given without verifying its official label and identifier**. (penkl2024anaplerotictherapyusing pages 1-3, penkl2024anaplerotictherapyusing pages 8-10, charif2021dominantaco2mutations pages 1-3)

## 13. Prevention

Because pathogenic ACO2 alleles are inherited, primary prevention through a vaccine, sanitation, smoking modification or proven prophylactic medication is **not established**. For families with an established causal genotype, offer genetic counseling, segregation/cascade testing and reproductive discussion—including carrier testing for recessive disease and prenatal or preimplantation testing where appropriate to local practice. Once a relative is known to carry a familial pathogenic allele, eye assessment may identify subclinical disease and support timely visual accommodations; for an affected child, early developmental, rehabilitation and seizure care aims to reduce complications rather than prevent the underlying variant. No disease-specific population newborn-screening program, validated risk calculator or evidence-based preventive medication was identified. Do not treat a VUS or isolated p.Leu74Val carrier result as a proven actionable family genotype. (amore2024afg3l2andaco2linked pages 2-3, beaulieu2026clinicalandgenetic pages 11-15, lail2023childneurologyprogressive pages 1-2)

## 14. Natural disease in other species and comparative biology

The evidence reviewed documents **human naturally occurring ACO2 disease** and deliberately generated or experimentally manipulated nonhuman systems. It does **not** establish a naturally occurring ACO2-related OPA9/ICRD syndrome in a veterinary breed or wild population. Yeast and fly ortholog experiments support evolutionary conservation of aconitase function but do not constitute evidence of spontaneous animal optic atrophy. There is no infectious agent, zoonotic transmission route, breed designation or cross-species contagion to annotate. Taxon, ortholog-gene and VBO identifiers were not verified in these studies and are not supplied. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, buhl2025infantilecerebellar‐retinaldegeneration pages 1-2)

## 15. Experimental model organisms and research applications

**Yeast, experimental functional complementation:** wild-type human ACO2 rescued a yeast aconitase-deficient strain under restrictive conditions, whereas the ICRD-associated p.Ser112Arg mutant did not; a separate dominant-deletion variant also impaired yeast growth. This supports specific variant dysfunction, not replication of human optic-nerve anatomy. **Patient-derived human cells:** lymphoblasts, leukocytes, skin fibroblasts and, in one lethal case, muscle were used for enzyme, protein, respiration, stress-survival, mitochondrial-DNA and metabolic assays; accessibility is an advantage, but none is a retinal ganglion cell. **Drosophila, 2025:** neuronal knockdown or overexpression of the ACO2 ortholog **mAcon1** affected longevity, locomotion, activity, sleep and circadian rhythms; eye-specific mis-expression impaired visual synaptic transmission and caused neurodegeneration. The fly approximates selected neuronal/visual consequences, not human bilateral optic-disc pallor, full cerebellar anatomy or a validated genotype-specific natural history. No ACO2-OPA9-specific retinal-ganglion-cell knock-in mouse, human patient iPSC retinal-ganglion-cell line, disease-specific organoid intervention model or reproducible rescue trial was verified in the reviewed material. Mouse/CRISPR findings in *OPA1* disease must not be reassigned to ACO2. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, neumann2020haploinsufficiencydueto pages 1-2, buhl2025infantilecerebellar‐retinaldegeneration pages 1-2, beaulieu2026pathophysiologicalinsightsinto pages 3-6)

### Publication trail and exact abstract language

* **Spiegel et al., March 2012**, *American Journal of Human Genetics*, DOI [10.1016/j.ajhg.2012.01.009](https://doi.org/10.1016/j.ajhg.2012.01.009), **PMID 22405087**: “Their course was characterized by failure to acquire developmental milestones and culminated in profound psychomotor retardation and progressive visual loss, including optic nerve and retinal atrophy.” **Evidence:** human families, lymphoblasts and yeast. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2, blackburn2020expandingtheclinical pages 12-13)
* **Metodiev et al., October 2014**, *Journal of Medical Genetics*, DOI [10.1136/jmedgenet-2014-102532](https://doi.org/10.1136/jmedgenet-2014-102532), **PMID 25351951**: foundational report of isolated **or** syndromic ACO2 optic neuropathy; the primary full text was not available for direct quotation in this review. (chen2019anevaluationof pages 14-15, blackburn2020expandingtheclinical pages 12-12)
* **Sharkia et al., March 2019**, *Journal of Inherited Metabolic Disease*, DOI [10.1002/jimd.12022](https://doi.org/10.1002/jimd.12022), **PMID 30689204**: “Brain magnetic resonance imaging (MRI) is typically normal within the first months but global atrophy gradually develops affecting predominantly the cerebellum.” **Evidence:** human multicenter recessive cohort. (sharkia2019clinicalradiologicaland pages 2-3, charif2021dominantaco2mutations pages 10-11)
* **Charif et al., 2021**, *Brain Communications*, DOI [10.1093/braincomms/fcab063](https://doi.org/10.1093/braincomms/fcab063): “we identified 61 cases harbouring variants in ACO2, among whom 50 carried dominant mutations”. **Evidence:** human optic-neuropathy cohort and patient fibroblasts. A separate repository DOI appears in search metadata; the linked journal DOI is the publication identifier. (charif2021dominantaco2mutations pages 1-3)
* **Ricci et al., December 2023**, *JIMD Reports*, DOI [10.1002/jmd2.12400](https://doi.org/10.1002/jmd2.12400): “the patient died at 5 months of age.” **Evidence:** one human infant and muscle enzyme/protein assays; represents a severe syndromic presentation, not an isolated-optic-atrophy survival estimate. (ricci2023biochemicalcharacterizationon pages 1-2, ricci2023biochemicalcharacterizationon pages 2-4)
* **Amore et al., June 2024**, *American Journal of Ophthalmology*, DOI [10.1016/j.ajo.2024.01.011](https://doi.org/10.1016/j.ajo.2024.01.011): “ACO2 seems to be associated with an overall better preservation of retinal ganglion cells”. **Evidence:** cross-sectional comparison with *OPA1* and *AFG3L2*, not a treatment trial. (amore2024afg3l2andaco2linked pages 1-2)
* **Penkl et al., April 2024**, *Metabolites*, DOI [10.3390/metabo14040238](https://doi.org/10.3390/metabo14040238): “Motor abilities in both patients improved.” **Evidence:** uncontrolled exploratory two-brother treatment report; the later decision to stop treatment is crucial context. (penkl2024anaplerotictherapyusing pages 1-3, penkl2024anaplerotictherapyusing pages 8-10)
* **Yang et al., November 2024**, *Frontiers in Cellular Neuroscience*, DOI [10.3389/fncel.2024.1492048](https://doi.org/10.3389/fncel.2024.1492048): “The mitochondrial aconitase activity and mtDNA copy number in the proband’s leukocytes were significantly reduced.” **Evidence:** one human family plus biochemical and computational/transcriptomic analysis. (yang2024transcriptomeanalysesreveal pages 1-2)
* **Beaulieu et al., April 2026**, *JAMA Ophthalmology*, DOI [10.1001/jamaophthalmol.2026.0634](https://doi.org/10.1001/jamaophthalmol.2026.0634): the later dominant cohort supplies expanded imaging and variant data but should not displace the specifically requested 2023–2024 primary research. (beaulieu2026clinicalandgenetic pages 11-15, beaulieu2026clinicalandgenetic pages 15-18)

**Knowledge-base curation boundary:** `MONDO:1060120 (ACO2-related optic atrophy)` is supplied by the question, while the **OPA9/ICRD OMIM numbers** are supported by publications. Exact HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon and HGNC CURIE–label pairs were **not independently looked up** with the available sources. The clinical, cell, tissue, pathway, chemical and intervention labels above are proposed *mapping targets*, not fabricated ontology mappings. Likewise, only the **three PMIDs explicitly verified** above are printed; DOI links identify other primary studies. (charif2021dominantaco2mutations pages 1-3, sharkia2019clinicalradiologicaland pages 1-2, blackburn2020expandingtheclinical pages 12-13)

References

1. (charif2021dominantaco2mutations pages 1-3): Majida Charif, Naïg Gueguen, Marc Ferré, Zouhair Elkarhat, Salim Khiati, Morgane LeMao, Arnaud Chevrollier, Valerie Desquiret-Dumas, David Goudenège, Céline Bris, Selma Kane, Jennifer Alban, Stéphanie Chupin, Céline Wetterwald, Leonardo Caporali, Francesca Tagliavini, Chiara LaMorgia, Michele Carbonelli, Neringa Jurkute, Abdelhamid Barakat, Philippe Gohier, Christophe Verny, Magalie Barth, Vincent Procaccio, Dominique Bonneau, Xavier Zanlonghi, Isabelle Meunier, Nicole Weisschuh, Simone Schimpf-Linzenbold, Felix Tonagel, Ulrich Kellner, Patrick Yu-Wai-Man, Valerio Carelli, Bernd Wissinger, Patrizia Amati-Bonneau, Pascal Reynier, European ION Group, and Guy Lenaers. Dominant aco2 mutations are a frequent cause of isolated optic atrophy. JournalArticle, Jul 2021. URL: https://doi.org/10.17863/cam.72165, doi:10.17863/cam.72165. This article has 51 citations.

2. (gibson2020recessiveaco2variants pages 1-2): Shelley Gibson, Mahshid S. Azamian, Seema R. Lalani, Kimberly G. Yen, V. Reid Sutton, and Daryl A. Scott. Recessive aco2 variants as a cause of isolated ophthalmologic phenotypes. American Journal of Medical Genetics Part A, 182:1960-1966, May 2020. URL: https://doi.org/10.1002/ajmg.a.61634, doi:10.1002/ajmg.a.61634. This article has 17 citations.

3. (spiegel2012infantilecerebellarretinaldegeneration pages 1-2): Ronen Spiegel, Ophry Pines, Asaf Ta-Shma, Efrat Burak, Avraham Shaag, Jonatan Halvardson, Shimon Edvardson, Muhammad Mahajna, Shamir Zenvirt, Ann Saada, Stavit Shalev, Lars Feuk, and Orly Elpeleg. Infantile cerebellar-retinal degeneration associated with a mutation in mitochondrial aconitase, aco2. American journal of human genetics, 90 3:518-23, Mar 2012. URL: https://doi.org/10.1016/j.ajhg.2012.01.009, doi:10.1016/j.ajhg.2012.01.009. This article has 133 citations and is from a highest quality peer-reviewed journal.

4. (blackburn2020expandingtheclinical pages 12-13): Patrick R. Blackburn, Matthew J. Schultz, Carrie A. Lahner, Dong Li, Elizabeth Bhoj, Laura J. Fisher, Deborah L. Renaud, Amy Kenney, Niema Ibrahim, Mais Hashem, Mohammed Zain Seidahmed, Linda Hasadsri, Samantha A. Schrier Vergano, Fowzan S. Alkuraya, and Brendan C. Lanpher. Expanding the clinical and phenotypic heterogeneity associated with biallelic variants in aco2. Annals of Clinical and Translational Neurology, 7:1013-1028, Jun 2020. URL: https://doi.org/10.1002/acn3.51074, doi:10.1002/acn3.51074. This article has 20 citations and is from a peer-reviewed journal.

5. (sharkia2019clinicalradiologicaland pages 2-3): Rajech Sharkia, Klaas J. Wierenga, Amit Kessel, Abdussalam Azem, Enrico Bertini, Rosalba Carrozzo, Alessandra Torraco, Paola Goffrini, Camilla Ceccatelli Berti, M. Eileen McCormick, Barbara Plecko, Andrea Klein, Lucia Abela, Holger Hengel, Ludger Schöls, Stavit Shalev, Morad Khayat, Muhammad Mahajnah, and Ronen Spiegel. Clinical, radiological, and genetic characteristics of 16 patients with aco2 gene defects: delineation of an emerging neurometabolic syndrome. Journal of Inherited Metabolic Disease, 42:264-275, Mar 2019. URL: https://doi.org/10.1002/jimd.12022, doi:10.1002/jimd.12022. This article has 36 citations and is from a peer-reviewed journal.

6. (sharkia2019clinicalradiologicaland pages 4-5): Rajech Sharkia, Klaas J. Wierenga, Amit Kessel, Abdussalam Azem, Enrico Bertini, Rosalba Carrozzo, Alessandra Torraco, Paola Goffrini, Camilla Ceccatelli Berti, M. Eileen McCormick, Barbara Plecko, Andrea Klein, Lucia Abela, Holger Hengel, Ludger Schöls, Stavit Shalev, Morad Khayat, Muhammad Mahajnah, and Ronen Spiegel. Clinical, radiological, and genetic characteristics of 16 patients with aco2 gene defects: delineation of an emerging neurometabolic syndrome. Journal of Inherited Metabolic Disease, 42:264-275, Mar 2019. URL: https://doi.org/10.1002/jimd.12022, doi:10.1002/jimd.12022. This article has 36 citations and is from a peer-reviewed journal.

7. (charif2021dominantaco2mutations pages 10-11): Majida Charif, Naïg Gueguen, Marc Ferré, Zouhair Elkarhat, Salim Khiati, Morgane LeMao, Arnaud Chevrollier, Valerie Desquiret-Dumas, David Goudenège, Céline Bris, Selma Kane, Jennifer Alban, Stéphanie Chupin, Céline Wetterwald, Leonardo Caporali, Francesca Tagliavini, Chiara LaMorgia, Michele Carbonelli, Neringa Jurkute, Abdelhamid Barakat, Philippe Gohier, Christophe Verny, Magalie Barth, Vincent Procaccio, Dominique Bonneau, Xavier Zanlonghi, Isabelle Meunier, Nicole Weisschuh, Simone Schimpf-Linzenbold, Felix Tonagel, Ulrich Kellner, Patrick Yu-Wai-Man, Valerio Carelli, Bernd Wissinger, Patrizia Amati-Bonneau, Pascal Reynier, European ION Group, and Guy Lenaers. Dominant aco2 mutations are a frequent cause of isolated optic atrophy. JournalArticle, Jul 2021. URL: https://doi.org/10.17863/cam.72165, doi:10.17863/cam.72165. This article has 51 citations.

8. (amore2024afg3l2andaco2linked pages 1-2): Giulia Amore, Martina Romagnoli, Michele Carbonelli, Maria Lucia Cascavilla, Anna Maria De Negri, Arturo Carta, Vincenzo Parisi, Antonio Di Renzo, Costantino Schiavi, Chiara Lenzetti, Corrado Zenesini, Danara Ormanbekova, Flavia Palombo, Claudio Fiorini, Leonardo Caporali, Valerio Carelli, Piero Barboni, and Chiara La Morgia. Afg3l2 and aco2-linked dominant optic atrophy: genotype–phenotype characterization compared to opa1 patients. American Journal of Ophthalmology, 262:114-124, Jun 2024. URL: https://doi.org/10.1016/j.ajo.2024.01.011, doi:10.1016/j.ajo.2024.01.011. This article has 8 citations and is from a domain leading peer-reviewed journal.

9. (amore2024afg3l2andaco2linked pages 2-3): Giulia Amore, Martina Romagnoli, Michele Carbonelli, Maria Lucia Cascavilla, Anna Maria De Negri, Arturo Carta, Vincenzo Parisi, Antonio Di Renzo, Costantino Schiavi, Chiara Lenzetti, Corrado Zenesini, Danara Ormanbekova, Flavia Palombo, Claudio Fiorini, Leonardo Caporali, Valerio Carelli, Piero Barboni, and Chiara La Morgia. Afg3l2 and aco2-linked dominant optic atrophy: genotype–phenotype characterization compared to opa1 patients. American Journal of Ophthalmology, 262:114-124, Jun 2024. URL: https://doi.org/10.1016/j.ajo.2024.01.011, doi:10.1016/j.ajo.2024.01.011. This article has 8 citations and is from a domain leading peer-reviewed journal.

10. (yang2024transcriptomeanalysesreveal pages 1-2): Wenke Yang, Shuyue Wang, Ke Yang, Yanjun Li, Zhenglong Guo, Jianmei Huang, Jinming Wang, and Shixiu Liao. Transcriptome analyses reveal molecular mechanisms of novel compound heterozygous aco2 variants causing infantile cerebellar retinal degeneration. Frontiers in Cellular Neuroscience, Nov 2024. URL: https://doi.org/10.3389/fncel.2024.1492048, doi:10.3389/fncel.2024.1492048. This article has 4 citations.

11. (yang2024transcriptomeanalysesreveal pages 6-6): Wenke Yang, Shuyue Wang, Ke Yang, Yanjun Li, Zhenglong Guo, Jianmei Huang, Jinming Wang, and Shixiu Liao. Transcriptome analyses reveal molecular mechanisms of novel compound heterozygous aco2 variants causing infantile cerebellar retinal degeneration. Frontiers in Cellular Neuroscience, Nov 2024. URL: https://doi.org/10.3389/fncel.2024.1492048, doi:10.3389/fncel.2024.1492048. This article has 4 citations.

12. (penkl2024anaplerotictherapyusing pages 5-8): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

13. (penkl2024anaplerotictherapyusing pages 8-10): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

14. (beaulieu2026clinicalandgenetic pages 6-11): Cléis Beaulieu, A. Bouzidi, V. Desquiret-Dumas, X. Dieu, R. Makam, N. Jurkutė, C. Vignal, M. Philibert, S. Odent, X. Zanlonghi, М. М. Латыпов, E. Debourdeau, B. Bocquet, R. Yahia, L. Pons, F. Pollet-Villard, L. Jeanjean, S. Verrecchia, C. Froment, C. Engel, C. Poirsier, C. Arndt, H. Dollfus, P. Gohier, M. Charif, Marc Ferré, D. Prunier-Mirebeau, I. Meunier, P. Yu-Wai-Man, P. Amati-Bonneau, G. Lenaers, and Vasily M. Smirnov. Clinical and genetic spectrum of aco2-linked dominant optic atrophy. JAMA ophthalmology, 144 5:452-462, Apr 2026. URL: https://doi.org/10.1001/jamaophthalmol.2026.0634, doi:10.1001/jamaophthalmol.2026.0634. This article has 2 citations and is from a highest quality peer-reviewed journal.

15. (beaulieu2026clinicalandgenetic pages 11-15): Cléis Beaulieu, A. Bouzidi, V. Desquiret-Dumas, X. Dieu, R. Makam, N. Jurkutė, C. Vignal, M. Philibert, S. Odent, X. Zanlonghi, М. М. Латыпов, E. Debourdeau, B. Bocquet, R. Yahia, L. Pons, F. Pollet-Villard, L. Jeanjean, S. Verrecchia, C. Froment, C. Engel, C. Poirsier, C. Arndt, H. Dollfus, P. Gohier, M. Charif, Marc Ferré, D. Prunier-Mirebeau, I. Meunier, P. Yu-Wai-Man, P. Amati-Bonneau, G. Lenaers, and Vasily M. Smirnov. Clinical and genetic spectrum of aco2-linked dominant optic atrophy. JAMA ophthalmology, 144 5:452-462, Apr 2026. URL: https://doi.org/10.1001/jamaophthalmol.2026.0634, doi:10.1001/jamaophthalmol.2026.0634. This article has 2 citations and is from a highest quality peer-reviewed journal.

16. (beaulieu2026clinicalandgenetic pages 15-18): Cléis Beaulieu, A. Bouzidi, V. Desquiret-Dumas, X. Dieu, R. Makam, N. Jurkutė, C. Vignal, M. Philibert, S. Odent, X. Zanlonghi, М. М. Латыпов, E. Debourdeau, B. Bocquet, R. Yahia, L. Pons, F. Pollet-Villard, L. Jeanjean, S. Verrecchia, C. Froment, C. Engel, C. Poirsier, C. Arndt, H. Dollfus, P. Gohier, M. Charif, Marc Ferré, D. Prunier-Mirebeau, I. Meunier, P. Yu-Wai-Man, P. Amati-Bonneau, G. Lenaers, and Vasily M. Smirnov. Clinical and genetic spectrum of aco2-linked dominant optic atrophy. JAMA ophthalmology, 144 5:452-462, Apr 2026. URL: https://doi.org/10.1001/jamaophthalmol.2026.0634, doi:10.1001/jamaophthalmol.2026.0634. This article has 2 citations and is from a highest quality peer-reviewed journal.

17. (sharkia2019clinicalradiologicaland pages 1-2): Rajech Sharkia, Klaas J. Wierenga, Amit Kessel, Abdussalam Azem, Enrico Bertini, Rosalba Carrozzo, Alessandra Torraco, Paola Goffrini, Camilla Ceccatelli Berti, M. Eileen McCormick, Barbara Plecko, Andrea Klein, Lucia Abela, Holger Hengel, Ludger Schöls, Stavit Shalev, Morad Khayat, Muhammad Mahajnah, and Ronen Spiegel. Clinical, radiological, and genetic characteristics of 16 patients with aco2 gene defects: delineation of an emerging neurometabolic syndrome. Journal of Inherited Metabolic Disease, 42:264-275, Mar 2019. URL: https://doi.org/10.1002/jimd.12022, doi:10.1002/jimd.12022. This article has 36 citations and is from a peer-reviewed journal.

18. (neumann2020haploinsufficiencydueto pages 1-2): Marie Anne-Catherine Neumann, Dajana Grossmann, Simone Schimpf-Linzenbold, Dana Dayan, Katarina Stingl, Reut Ben-Menachem, Ophry Pines, François Massart, Sylvie Delcambre, Jenny Ghelfi, Jill Bohler, Tim Strom, Amit Kessel, Abdussalam Azem, Ludger Schöls, Anne Grünewald, Bernd Wissinger, and Rejko Krüger. Haploinsufficiency due to a novel aco2 deletion causes mitochondrial dysfunction in fibroblasts from a patient with dominant optic nerve atrophy. Scientific Reports, Oct 2020. URL: https://doi.org/10.1038/s41598-020-73557-4, doi:10.1038/s41598-020-73557-4. This article has 34 citations and is from a peer-reviewed journal.

19. (tozawa2021complexhereditaryspastic pages 1-2): Takenori Tozawa, Akira Nishimura, Tamaki Ueno, Akane Shikata, Yoshihiro Taura, Takeshi Yoshida, Naoko Nakagawa, Takahito Wada, Shinji Kosugi, Tomoko Uehara, Toshiki Takenouchi, Kenjiro Kosaki, and Tomohiro Chiyonobu. Complex hereditary spastic paraplegia associated with episodic visual loss caused by aco2 variants. Human Genome Variation, Jan 2021. URL: https://doi.org/10.1038/s41439-021-00136-y, doi:10.1038/s41439-021-00136-y. This article has 9 citations.

20. (blackburn2020expandingtheclinical pages 2-3): Patrick R. Blackburn, Matthew J. Schultz, Carrie A. Lahner, Dong Li, Elizabeth Bhoj, Laura J. Fisher, Deborah L. Renaud, Amy Kenney, Niema Ibrahim, Mais Hashem, Mohammed Zain Seidahmed, Linda Hasadsri, Samantha A. Schrier Vergano, Fowzan S. Alkuraya, and Brendan C. Lanpher. Expanding the clinical and phenotypic heterogeneity associated with biallelic variants in aco2. Annals of Clinical and Translational Neurology, 7:1013-1028, Jun 2020. URL: https://doi.org/10.1002/acn3.51074, doi:10.1002/acn3.51074. This article has 20 citations and is from a peer-reviewed journal.

21. (penkl2024anaplerotictherapyusing pages 3-5): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

22. (blackburn2020expandingtheclinical pages 1-2): Patrick R. Blackburn, Matthew J. Schultz, Carrie A. Lahner, Dong Li, Elizabeth Bhoj, Laura J. Fisher, Deborah L. Renaud, Amy Kenney, Niema Ibrahim, Mais Hashem, Mohammed Zain Seidahmed, Linda Hasadsri, Samantha A. Schrier Vergano, Fowzan S. Alkuraya, and Brendan C. Lanpher. Expanding the clinical and phenotypic heterogeneity associated with biallelic variants in aco2. Annals of Clinical and Translational Neurology, 7:1013-1028, Jun 2020. URL: https://doi.org/10.1002/acn3.51074, doi:10.1002/acn3.51074. This article has 20 citations and is from a peer-reviewed journal.

23. (sharkia2019clinicalradiologicaland pages 3-4): Rajech Sharkia, Klaas J. Wierenga, Amit Kessel, Abdussalam Azem, Enrico Bertini, Rosalba Carrozzo, Alessandra Torraco, Paola Goffrini, Camilla Ceccatelli Berti, M. Eileen McCormick, Barbara Plecko, Andrea Klein, Lucia Abela, Holger Hengel, Ludger Schöls, Stavit Shalev, Morad Khayat, Muhammad Mahajnah, and Ronen Spiegel. Clinical, radiological, and genetic characteristics of 16 patients with aco2 gene defects: delineation of an emerging neurometabolic syndrome. Journal of Inherited Metabolic Disease, 42:264-275, Mar 2019. URL: https://doi.org/10.1002/jimd.12022, doi:10.1002/jimd.12022. This article has 36 citations and is from a peer-reviewed journal.

24. (lail2023childneurologyprogressive pages 1-2): Noor Lail, Ashutosh K. Pandey, Sundararajan Venkatesh, Roberto D. Noland, Gabriel Swanson, Debkumar Pain, Helen M. Branson, Carolyn K. Suzuki, and Grace Yoon. Child neurology: progressive cerebellar atrophy and retinal dystrophy. Neurology, Oct 2023. URL: https://doi.org/10.1212/wnl.0000000000207649, doi:10.1212/wnl.0000000000207649. This article has 3 citations and is from a highest quality peer-reviewed journal.

25. (charif2021dominantaco2mutations pages 4-5): Majida Charif, Naïg Gueguen, Marc Ferré, Zouhair Elkarhat, Salim Khiati, Morgane LeMao, Arnaud Chevrollier, Valerie Desquiret-Dumas, David Goudenège, Céline Bris, Selma Kane, Jennifer Alban, Stéphanie Chupin, Céline Wetterwald, Leonardo Caporali, Francesca Tagliavini, Chiara LaMorgia, Michele Carbonelli, Neringa Jurkute, Abdelhamid Barakat, Philippe Gohier, Christophe Verny, Magalie Barth, Vincent Procaccio, Dominique Bonneau, Xavier Zanlonghi, Isabelle Meunier, Nicole Weisschuh, Simone Schimpf-Linzenbold, Felix Tonagel, Ulrich Kellner, Patrick Yu-Wai-Man, Valerio Carelli, Bernd Wissinger, Patrizia Amati-Bonneau, Pascal Reynier, European ION Group, and Guy Lenaers. Dominant aco2 mutations are a frequent cause of isolated optic atrophy. JournalArticle, Jul 2021. URL: https://doi.org/10.17863/cam.72165, doi:10.17863/cam.72165. This article has 51 citations.

26. (ricci2023biochemicalcharacterizationon pages 2-4): Federica Silvia Ricci, Serena Stanga, Mariarosa Mezzanotte, Cristina Marinaccio, Rossella D'Alessandro, Alessandra Somà, Stefano Sottemano, Alessandra Conio, Giovanni Morana, Marco Spada, Marina Boido, and Tiziana E. Mongini. Biochemical characterization on muscle tissue of a novel biallelic aco2 mutation in an infant with progressive encephalopathy. JIMD Reports, 65:3-9, Dec 2023. URL: https://doi.org/10.1002/jmd2.12400, doi:10.1002/jmd2.12400. This article has 5 citations and is from a peer-reviewed journal.

27. (beaulieu2026pathophysiologicalinsightsinto pages 3-6): Cléis Beaulieu, Aymane Bouzidi, Cinzia Bocca, Ismail Gouiza, Naïg Gueguen, Valérie Desquiret-Dumas, Béatrice Vary, Majida Charif, Magalie Barth, Morgane Le Mao, Florence Pascaretti-Grizon, Adélie Mellinger, Nolwenn Bounaix, Delphine Prunier-Mirebeau, Salim Khiati, Marco Spinazzi, Arnaud Chevrollier, Olivier R. Baris, and Guy Lenaers. Pathophysiological insights into aco2-related inherited disorders through combined functional and multi-omic analyses of aco2 patient-derived fibroblasts. Scientific Reports, Sep 2026. URL: https://doi.org/10.1038/s41598-026-65565-7, doi:10.1038/s41598-026-65565-7. This article has 0 citations and is from a peer-reviewed journal.

28. (beaulieu2026pathophysiologicalinsightsinto pages 1-3): Cléis Beaulieu, Aymane Bouzidi, Cinzia Bocca, Ismail Gouiza, Naïg Gueguen, Valérie Desquiret-Dumas, Béatrice Vary, Majida Charif, Magalie Barth, Morgane Le Mao, Florence Pascaretti-Grizon, Adélie Mellinger, Nolwenn Bounaix, Delphine Prunier-Mirebeau, Salim Khiati, Marco Spinazzi, Arnaud Chevrollier, Olivier R. Baris, and Guy Lenaers. Pathophysiological insights into aco2-related inherited disorders through combined functional and multi-omic analyses of aco2 patient-derived fibroblasts. Scientific Reports, Sep 2026. URL: https://doi.org/10.1038/s41598-026-65565-7, doi:10.1038/s41598-026-65565-7. This article has 0 citations and is from a peer-reviewed journal.

29. (neumann2020haploinsufficiencydueto pages 5-6): Marie Anne-Catherine Neumann, Dajana Grossmann, Simone Schimpf-Linzenbold, Dana Dayan, Katarina Stingl, Reut Ben-Menachem, Ophry Pines, François Massart, Sylvie Delcambre, Jenny Ghelfi, Jill Bohler, Tim Strom, Amit Kessel, Abdussalam Azem, Ludger Schöls, Anne Grünewald, Bernd Wissinger, and Rejko Krüger. Haploinsufficiency due to a novel aco2 deletion causes mitochondrial dysfunction in fibroblasts from a patient with dominant optic nerve atrophy. Scientific Reports, Oct 2020. URL: https://doi.org/10.1038/s41598-020-73557-4, doi:10.1038/s41598-020-73557-4. This article has 34 citations and is from a peer-reviewed journal.

30. (sharkia2019clinicalradiologicaland pages 9-10): Rajech Sharkia, Klaas J. Wierenga, Amit Kessel, Abdussalam Azem, Enrico Bertini, Rosalba Carrozzo, Alessandra Torraco, Paola Goffrini, Camilla Ceccatelli Berti, M. Eileen McCormick, Barbara Plecko, Andrea Klein, Lucia Abela, Holger Hengel, Ludger Schöls, Stavit Shalev, Morad Khayat, Muhammad Mahajnah, and Ronen Spiegel. Clinical, radiological, and genetic characteristics of 16 patients with aco2 gene defects: delineation of an emerging neurometabolic syndrome. Journal of Inherited Metabolic Disease, 42:264-275, Mar 2019. URL: https://doi.org/10.1002/jimd.12022, doi:10.1002/jimd.12022. This article has 36 citations and is from a peer-reviewed journal.

31. (ricci2023biochemicalcharacterizationon pages 1-2): Federica Silvia Ricci, Serena Stanga, Mariarosa Mezzanotte, Cristina Marinaccio, Rossella D'Alessandro, Alessandra Somà, Stefano Sottemano, Alessandra Conio, Giovanni Morana, Marco Spada, Marina Boido, and Tiziana E. Mongini. Biochemical characterization on muscle tissue of a novel biallelic aco2 mutation in an infant with progressive encephalopathy. JIMD Reports, 65:3-9, Dec 2023. URL: https://doi.org/10.1002/jmd2.12400, doi:10.1002/jmd2.12400. This article has 5 citations and is from a peer-reviewed journal.

32. (penkl2024anaplerotictherapyusing media 14180a3f): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

33. (penkl2024anaplerotictherapyusing media 18554cf7): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

34. (penkl2024anaplerotictherapyusing pages 1-3): Maximilian Penkl, Johannes A. Mayr, René G. Feichtinger, Ralf Reilmann, Otfried Debus, Manfred Fobker, Anja Penkl, Janine Reunert, Stephan Rust, and Thorsten Marquardt. Anaplerotic therapy using triheptanoin in two brothers suffering from aconitase 2 deficiency. Metabolites, 14:238, Apr 2024. URL: https://doi.org/10.3390/metabo14040238, doi:10.3390/metabo14040238. This article has 2 citations.

35. (buhl2025infantilecerebellar‐retinaldegeneration pages 1-2): Edgar Buhl, Suchika Garg, Marie Monaghan, Amy Preston, Marcus Likeman, Julianne Dare, Julie Evans, Lucie S. Taylor, Ian Berry, Kathryn Urankar, Paul G. D. Spry, Cathy Williams, Robert W. Taylor, Charlotte L. Alston, James J. L. Hodge, and Anirban Majumdar. Infantile cerebellar‐retinal degeneration associated with novel aco2 variants: clinical features and insights from a drosophila model. Clinical Genetics, 108:266-278, Apr 2025. URL: https://doi.org/10.1111/cge.14745, doi:10.1111/cge.14745. This article has 2 citations and is from a peer-reviewed journal.

36. (chen2019anevaluationof pages 14-15): Andrew T. Chen, Lauren Brady, Dennis E. Bulman, Arun N. E. Sundaram, Amadeo R. Rodriguez, Edward Margolin, John S. Waye, and Mark A. Tarnopolsky. An evaluation of genetic causes and environmental risks for bilateral optic atrophy. PLoS ONE, 14:e0225656, Nov 2019. URL: https://doi.org/10.1371/journal.pone.0225656, doi:10.1371/journal.pone.0225656. This article has 19 citations and is from a peer-reviewed journal.

37. (blackburn2020expandingtheclinical pages 12-12): Patrick R. Blackburn, Matthew J. Schultz, Carrie A. Lahner, Dong Li, Elizabeth Bhoj, Laura J. Fisher, Deborah L. Renaud, Amy Kenney, Niema Ibrahim, Mais Hashem, Mohammed Zain Seidahmed, Linda Hasadsri, Samantha A. Schrier Vergano, Fowzan S. Alkuraya, and Brendan C. Lanpher. Expanding the clinical and phenotypic heterogeneity associated with biallelic variants in aco2. Annals of Clinical and Translational Neurology, 7:1013-1028, Jun 2020. URL: https://doi.org/10.1002/acn3.51074, doi:10.1002/acn3.51074. This article has 20 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](ACO2-Related_Optic_Atrophy-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000045 I have extracted the requested visual content from the document. - Figure 5 (panel b) displays the enzymatic activity of aconitase ](ACO2-Related_Optic_Atrophy-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 15 |
| Off topic | 0 |

All extracted references resolved successfully.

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
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:1060120` (2 mentions) - the report calls it "ACO2-related optic atrophy"; MONDO calls it **ACO2-related optic atrophy with or without extraocular features**, and lists "optic atrophy 9" among its other names

Every term resolved, and every label the report gave matched.