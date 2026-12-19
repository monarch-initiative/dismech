---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-17T13:43:37.555667'
end_time: '2026-12-17T13:51:30.721422'
duration_seconds: 473.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: AARS2-Related Disorder
  mondo_id: MONDO:1060240
  category: Mendelian
  causal_genes: AARS2
  omim_id: not recorded
  synonyms: AARS2-RD; AARS2-related disorders; alanyl-tRNA synthetase 2-related disorder
provider_config:
  trajectory_id: 1042a8bf-b49a-4c72-bba3-33bf2088a9cb
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 1042a8bf-b49a-4c72-bba3-33bf2088a9cb
trajectory_id: 1042a8bf-b49a-4c72-bba3-33bf2088a9cb
answer_status: successful
citation_count: 30
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 5
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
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
  path: AARS2-Related_Disorder-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: AARS2-Related_Disorder-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000023 The requested information regarding the
    phenotype frequencies of AARS2-related infantile-onset cardiomyopathy (denominator
    n=18) an'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** AARS2-Related Disorder
- **MONDO ID:** MONDO:1060240 (if available)
- **Causal gene(s):** AARS2
- **OMIM:** not recorded
- **Synonyms:** AARS2-RD; AARS2-related disorders; alanyl-tRNA synthetase 2-related disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **AARS2-Related Disorder** covering all of the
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

# AARS2-related disorder: disease-characteristics research report

**AARS2-related disorder is caused by biallelic germline variants in *AARS2*, not by variants in the similarly named cytosolic gene *AARS1*.** *AARS2* encodes mitochondrial alanyl-tRNA synthetase. The established clinical spectrum encompasses severe fetal/neonatal or infantile cardiopulmonary disease and childhood- or adult-onset neurodegeneration, often with cerebral white-matter abnormalities and, in affected females, premature ovarian insufficiency. These are manifestations of one gene-related disease spectrum, not evidence that every patient develops both cardiac and neurologic disease. The evidence below is predominantly published patient series, case reports, experiments, and aggregated expert reviews—not individual electronic health records supplied for this report. (chmiela2024aars2relateddisorder pages 1-4, wade2026theclinicalradiological pages 1-2)

## 1. Disease information and identifiers

- **Disease-level identifier:** MONDO:1060240 (AARS2-related disorder), confirmed against the Open Targets disease record. **Gene:** HGNC:21022 (AARS2), as identified in a primary neuropathology report. The current approved gene name is *alanyl-tRNA synthetase 2, mitochondrial*; its locus is 6p21.1. (OpenTargets Search: AARS2-related disorder-AARS2, chmiela2024aars2relateddisorder pages 14-17, wang2018aars2compoundheterozygous pages 1-2)
- **OMIM distinction:** The requested umbrella name does **not** have a single verified umbrella OMIM entry. The *gene* is OMIM **612035**; associated *phenotypes* are **614096**, combined oxidative phosphorylation deficiency 8 (COXPD8), and **615889**, progressive leukoencephalopathy with ovarian failure (LKENP). These numbers should not be substituted for one another. (chmiela2024aars2relateddisorder pages 14-17)
- **Names used in the literature:** AARS2-RD; AARS2-related leukoencephalopathy/leukodystrophy; AARS2-related neurodegeneration with or without leukoencephalopathy; ovarioleukodystrophy; infantile mitochondrial cardiomyopathy/COXPD8. An axonal-spheroid/pigmented-glia pathology can resemble CSF1R-related disease, but *CSF1R* is **not** the causal gene for this entry. Specific Orphanet, ICD-10/ICD-11, and MeSH codes for this umbrella condition were not verified and should remain unassigned rather than guessed. (chmiela2024aars2relateddisorder pages 1-4, chmiela2024aars2relateddisorder pages 14-17, wang2018aars2compoundheterozygous pages 1-2)

## 2. Etiology, risk, protection, and environment

**Established cause:** Recessive pathogenic *AARS2* alleles impair a nuclear-encoded mitochondrial enzyme. Homozygous or compound-heterozygous variants occur; inheritance within a family and allelic phase matter more than incidental detection of a single rare variant. The recurrent c.1774C>T, p.Arg592Trp allele was described as a European-origin founder allele in early severe disease, but it is not a population-wide risk estimate or an exclusive predictor of cardiomyopathy. A 2026 leukoencephalopathy series also identified p.Arg592Trp, weakening a rigid genotype–phenotype separation. (chmiela2024aars2relateddisorder pages 1-4, kiralyborri2019siblingswithlethal pages 1-2, wade2026theclinicalradiological pages 1-2)

**Other risks:** Having two carrier parents creates a 25% affected-child risk **per pregnancy**; parental consanguinity can increase the opportunity for homozygosity but is neither necessary nor sufficient for disease. No validated common susceptibility locus, modifier gene, protective genetic allele, protective diet, lifestyle intervention, infectious cause, occupational toxin, or reproducible disease-specific gene–environment interaction was identified. Age at presentation and female-specific ovarian manifestations describe expression, not acquired causes. Hypoxia-responsive AARS2 biology in experimental cells does **not** establish hypoxia as an environmental cause of inherited AARS2-RD. (chmiela2024aars2relateddisorder pages 1-4, mao2024hypoxiainducesmitochondrial pages 1-2, chmiela2024aars2relateddisorder pages 14-17)

## 3. Phenotypes and patient impact

The following literature-aggregated figures are **within ascertained clinical cohorts**, not prevalence in the general population. Infants and neurologic patients have different denominators and should not be combined. GeneReviews summarizes the initial two phenotypes as follows. (chmiela2024aars2relateddisorder pages 4-6)

| Clinical phenotype | Cohort | Reported feature frequencies | Denominator and ascertainment caveats |
|---|---:|---|---|
| Infantile-onset cardiomyopathy | n=18 | Hypertrophic cardiomyopathy 83%; hypotonia 72%; pulmonary hypoplasia 44%; nonimmune hydrops 11%; lactic acidosis 83% | Lactic acidosis is 83% **among individuals tested**, not necessarily all 18. This literature-derived rare-disease cohort was clinically ascertained and is not a population-based prevalence sample. (chmiela2024aars2relateddisorder pages 4-6, chmiela2024aars2relateddisorder media 1af768dc) |
| Neurodegeneration with or without leukoencephalopathy | n=48 | Movement disorder 71%; cognitive impairment/decline 67%; spasticity/hyperreflexia 64%; psychiatric manifestations 46%; ocular manifestations 38%; premature ovarian failure 84% | Premature ovarian failure is 84% **of the female subgroup**, not all 48 individuals. This literature-derived rare-disease cohort was clinically ascertained and is not a population-based prevalence sample. (chmiela2024aars2relateddisorder pages 4-6, chmiela2024aars2relateddisorder media 1af768dc) |


*Table: GeneReviews-derived frequencies for the two principal AARS2-related phenotypes. Denominator restrictions and nonpopulation clinical ascertainment are shown to prevent overinterpretation.*

**Infantile phenotype:** Hypertrophic cardiomyopathy, hypotonia/myopathy, feeding difficulty, lactic acidosis, respiratory failure, pulmonary hypoplasia, and occasionally nonimmune hydrops or seizures occur before or soon after birth and are usually severe. Two siblings had fatal **primary pulmonary hypoplasia without cardiomyopathy**, showing that cardiac disease is not mandatory. These findings can prevent feeding and independent breathing and require neonatal intensive care. (chmiela2024aars2relateddisorder pages 4-6, kiralyborri2019siblingswithlethal pages 1-2)

**Neurologic phenotype:** Cognitive/executive impairment, mood or behavioral change, ataxia, dystonia, tremor, parkinsonism, chorea, spasticity, gait disturbance, and sometimes seizures, neuropathy, ocular findings, or myopathy may occur. Ovarian failure can manifest as primary or secondary amenorrhea and infertility; it is not universal. Disability may progress to loss of independent walking, continence, self-care, and communication. Rare patients instead have ataxia and eye-movement abnormalities **without** leukoencephalopathy, including reported sisters with relatively mild/nonprogressive findings. (chmiela2024aars2relateddisorder pages 6-8, kuo2019alanyltrnasynthetase2 pages 3-4, wang2018aars2compoundheterozygous pages 1-2, chmiela2024aars2relateddisorder pages 1-4)

**More recent ascertainment:** A 2026 study combined 15 newly identified leukoencephalopathy patients with 56 literature cases (**71 total**): mean onset **27.3 years** (range **0–57**); **16/71, 22.5%**, had childhood onset. Early psychiatric and cognitive manifestations were reported in **70%** and **86%**, respectively; pyramidal signs **82%**, gait disturbance **80%**, extrapyramidal features **45%**, seizures **10%**, and premature ovarian failure **82% of females**. These estimates differ from the earlier 48-person GeneReviews synthesis because cohorts, ascertainment, and definitions differ. Disease-specific EQ-5D, SF-36, or other validated quality-of-life scores were not established. (wade2026theclinicalradiological pages 1-2, chmiela2024aars2relateddisorder pages 4-6)

**Phenotype annotation suggestions, without inventing ontology IDs:** hypertrophic cardiomyopathy; hypotonia; pulmonary hypoplasia; nonimmune hydrops fetalis; lactic acidosis; leukoencephalopathy; cognitive impairment; ataxia; spasticity; dystonia; parkinsonism; premature ovarian insufficiency; nystagmus; optic atrophy; and seizures. Exact HP identifier-to-label mappings were not confirmed in the inspected resources, so no HP CURIEs are assigned. (chmiela2024aars2relateddisorder pages 1-4, chmiela2024aars2relateddisorder pages 4-6)

## 4. Genetic and molecular characterization

**Variant classes:** Reported germline alleles include missense, nonsense, frameshift, splice-altering, in-frame deletion, and intragenic copy-number deletion variants. Examples include recurrent **c.1774C>T (p.Arg592Trp)**; **c.1738C>T (p.Arg580Trp)** paired with either **c.1008dupT (p.Asp337\*)** or deletion of exons **5–7** in two infants; **c.1774C>T** paired with **c.647dup (p.Cys218Leufs\*6)** in siblings with pulmonary hypoplasia; and **c.390_392del (p.Phe131del)** paired with **c.984C>G (p.Ile328Met)** in siblings with ataxia without cerebral white-matter disease. In the latter report p.Phe131del occurred in **1/241,492** population chromosomes and p.Ile328Met was absent from the sampled gnomAD dataset: those are variant-specific observations, **not** AARS2 carrier-frequency estimates. Variant HGVS descriptions and classification require transcript-specific clinical confirmation. (sommerville2019instabilityofthe pages 7-8, kiralyborri2019siblingswithlethal pages 1-2, kuo2019alanyltrnasynthetase2 pages 3-4)

**Interpretation:** GeneReviews accepts biallelic *pathogenic/likely pathogenic* variants plus a compatible presentation as diagnostic; one or two variants of uncertain significance do **not** establish a diagnosis. Functional results are allele- and tissue-dependent: p.Arg580Trp caused markedly reduced AARS2 protein abundance in patient tissues while purified-mutant enzyme activities were relatively preserved; myocardial/skeletal-muscle translation and respiratory-chain impairment were demonstrable even when another patient’s fibroblast assays were normal. A 2026 series catalogued **72 distinct variants**, including **seven newly described**; missense alleles predominated. Disease-causing somatic mutations, validated epigenetic signatures, genetic anticipation, and a reproducible severity-modifying gene have not been established. (chmiela2024aars2relateddisorder pages 1-4, sommerville2019instabilityofthe pages 4-5, dallabona2014novel(ovario)leukodystrophy pages 3-4, wade2026theclinicalradiological pages 1-2)

## 5. Environmental and infectious information

This is an inherited disease, **not** an infection or recognized toxic-exposure syndrome. HIV, syphilis, progressive multifocal leukoencephalopathy, inflammatory disorders, heroin or methanol exposure, and prior chemo-/radiotherapy matter principally as **alternative explanations for acquired white-matter disease**, not established AARS2 disease triggers. No AARS2-specific preventive smoking, alcohol, exercise, dietary, or environmental-exposure effect has been quantified. (chmiela2024aars2relateddisorder pages 8-10, chmiela2024aars2relateddisorder pages 10-12)

## 6. Mechanism and pathophysiology

**Ordered causal chain, with evidence limits:**

1. **Biallelic pathogenic *AARS2* variants lead to** deficient or unstable mitochondrial alanyl-tRNA synthetase, or variant-dependent disruption of its tRNA-recognition/proofreading activity; the precise defect differs by allele. (gotz2011exomesequencingidentifies pages 1-2, sommerville2019instabilityofthe pages 4-5)
2. **Impaired enzyme abundance, charging, or editing leads to** altered mitochondrial alanine-tRNA availability and/or translational fidelity; loss of charging and protein instability are demonstrated in experimental systems, whereas the extent of missense-induced mistranslation in each human tissue is not fully established. (dallabona2014novel(ovario)leukodystrophy pages 3-4, sommerville2019instabilityofthe pages 5-5, chmiela2024aars2relateddisorder pages 14-17)
3. **Defective mitochondrial protein production leads to** inadequate respiratory-chain components and oxidative phosphorylation: combined complex I/III/IV deficiencies and cytochrome-c-oxidase-deficient muscle fibers were observed in severe patients; a 2024 patient-derived neuronal model found respiratory deficits and reduced ATP generation. (sommerville2019instabilityofthe pages 4-5, sommerville2019instabilityofthe pages 7-8, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 2-3)
4. **Respiratory insufficiency leads to** lower cellular energy supply and compensatory glycolysis/lactate production; patient-derived neural progenitors showed reduced basal/maximal respiration and ATP production and increased glycolytic dependence. **Branch A:** severe myocardial or respiratory-muscle vulnerability leads to infantile cardiopulmonary failure. **Branch B:** vulnerability of neural/white-matter systems leads to motor/cognitive decline and leukoencephalopathy; the specific causal transition to oligodendrocyte injury remains **inferred**, not demonstrated directly in affected human brain cells. **Branch C:** ovarian dysfunction leads to premature ovarian failure; its direct causal mechanism in recessive neurodegenerative disease is unresolved. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 2-3, sommerville2019instabilityofthe pages 7-8, chmiela2024aars2relateddisorder pages 1-4, yang2026advancesinresearch pages 9-11)
5. **Persistent cellular stress leads to** altered neuronal differentiation and integrated-stress-response programs in the **in-vitro** human neuronal model; whether those responses independently drive clinical progression, protect against it, or both remains unsettled. MRI/pathology demonstrate the downstream brain phenotype, not the entire proposed intermediate chain. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 8-9, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 5-6, wang2018aars2compoundheterozygous pages 1-2)

**Specific cellular evidence, 2023–2024 priority:** In the study appearing in *Human Molecular Genetics* **2024**, advance-published **17 November 2023**, patient-derived induced neuronal progenitors with *AARS2* variants **c.1709delG (p.Gly570Alafs\*21)** and a **c.1188G>A splice-altering allele** exhibited respiratory impairment, increased glycolytic reliance, and altered RNA-seq programs involving neuronal development and RNA/protein processing. Progenitors showed compensation—including increased mitochondrial-DNA copy number—that was less effective after neuronal maturation. HRI-associated integrated-stress-response changes, and MAPK/TGF-β developmental-pathway changes, were reported in this model; these are **experimental transcriptomic associations**, not validated patient biomarkers or proof of a specific therapeutic target. The authors’ abstract states: “RNA sequencing revealed distinct transcriptomic profiles showing dysregulation of neuronal differentiation and protein translation.” DOI: https://doi.org/10.1093/hmg/ddad196. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 2-3, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 8-9, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 5-6, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 1-2)

**Neuropathology and tissue specificity:** One biopsy-proven case showed severe demyelination, axonal spheroids, and pigmented macrophages/glia, alongside progressive frontoparietal disease; this establishes injury but does not mean microglia are the primary inherited molecular target. Yeast *ALA1* complementation demonstrated impaired mitochondrial oxidative growth for corresponding AARS2 alleles. Differences between fibroblast, muscle, and neural results warn against treating a normal fibroblast respiratory assay as exclusionary. (wang2018aars2compoundheterozygous pages 1-2, dallabona2014novel(ovario)leukodystrophy pages 3-4)

**New noncanonical branch—do not conflate with proven disease mechanism:** A **2024** physiological study found AARS2-mediated mitochondrial-protein lactylation during hypoxia: stabilization of AARS2 led to lactylation of **PDHA1 K336** and **CPT2 K457/K458**, decreasing substrate entry into oxidative phosphorylation; SIRT3 reversed these effects. A separate **2025** study proposed that particular POI-associated AARS2 variants—for example **p.Arg199Cys**—increase lactyltransferase activity; granulosa-cell AARS2 overexpression accelerated ovarian-follicle depletion in mice, and experimental β-alanine modulated this pathway. These findings are biologically interesting, but gain-of-function lactylation has **not** been shown to explain the complete, predominantly recessive human cardiomyopathy/leukoencephalopathy spectrum, and β-alanine is **not** an established AARS2-RD treatment. Abstract quote from the 2024 study: “mitochondrial alanyl-tRNA synthetase (AARS2) is a protein lysine lactyltransferase.” https://doi.org/10.1038/s41422-023-00864-6; 2025 ovarian work: https://doi.org/10.1038/s41420-025-02501-0. (mao2024hypoxiainducesmitochondrial pages 1-2, zhang2025aars2catalyzedlactylationinduces pages 5-6, zhang2025aars2catalyzedlactylationinduces pages 3-4, zhang2025aars2catalyzedlactylationinduces pages 1-2)

**Suggested annotation concepts, no unverified numeric mappings:** mitochondrial matrix; mitochondrial tRNA alanylation; mitochondrial translation; respiratory electron transport; oxidative phosphorylation; integrated stress response; neuronal differentiation; myelination; cardiomyocyte, neuron, oligodendrocyte, granulosa cell, and macrophage/microglial cells. The first three are upstream biochemical processes; respiratory deficiency and stress responses are intermediate; tissue degeneration is downstream. Exact GO and CL CURIEs were not verified. Disease-specific single-cell, spatial-transcriptomic, comprehensive proteomic/lipidomic, or validated metabolic-signature datasets were not established by these sources. (chmiela2024aars2relateddisorder pages 14-17, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 8-9, wang2018aars2compoundheterozygous pages 1-2)

## 7. Affected anatomy and localization

The most directly documented sites are **myocardium**, **skeletal muscle**, and, in the neurologic phenotype, **bilateral frontoparietal cerebral periventricular/deep white matter**, **corpus callosum**, descending motor tracts, and sometimes **cerebellum**, basal ganglia, retina/optic system, and **ovaries**. Severe early cases may involve **lungs** directly or secondarily; fetal hydrops is systemic. The subcellular site of canonical AARS2 action is the **mitochondrial matrix**. Imaging is generally bilateral but can be asymmetric clinically; lateralization is not a defining inheritance- or mechanism-level feature. Oligodendrocyte injury is biologically plausible and demyelination is pathologically documented, but direct selective AARS2 deficiency in a specific brain-cell population remains incompletely established. Exact UBERON, GO cellular-component, and CL numeric identifiers were not verified and are intentionally omitted. (chmiela2024aars2relateddisorder pages 1-4, wade2026theclinicalradiological pages 1-2, chmiela2024aars2relateddisorder pages 14-17, wang2018aars2compoundheterozygous pages 1-2, kuo2019alanyltrnasynthetase2 pages 3-4)

## 8. Temporal development

The severe cardiopulmonary phenotype may present prenatally, at birth, or during infancy and progresses over days to months; fetal loss is possible. Neurologic presentation ranges from childhood developmental problems to insidious adult psychiatric/cognitive complaints followed by progressive motor disability, although mild or slowly progressive atypical cases exist. In the 2026 combined leukoencephalopathy cohort, onset ranged from birth to **57 years**. The 2024 expert review describes progression toward severe neurologic disability within approximately **5–10 years** in typical progressive cases; this is not a formal staging system or universal survival estimate. Sustained disease remission and a defined therapeutic critical window have not been established. (chmiela2024aars2relateddisorder pages 4-6, wade2026theclinicalradiological pages 1-2, chmiela2024aars2relateddisorder pages 6-8, kuo2019alanyltrnasynthetase2 pages 3-4)

## 9. Inheritance and population characteristics

Inheritance is **autosomal recessive**. If both parents carry pathogenic alleles, recurrence probabilities per pregnancy are **25% affected, 50% carrier, 25% neither allele**; carriers are generally clinically unaffected. Roughly **60 cases** were described in the 2024 GeneReviews synthesis, whereas the 2026 neurologic series/literature review assembled **71 leukoencephalopathy cases** using a later search and its own inclusion criteria; do not sum these overlapping counts. The 2026 group reported approximately balanced sexes, but the female-specific ovarian phenotype introduces ascertainment differences. Reliable prevalence per 100,000, incidence, all-population carrier frequency, penetrance estimates, sex ratio for the entire disease spectrum, ancestry-specific rates, and geographic risk maps are unavailable. European-origin p.Arg592Trp founder evidence is variant-specific, not evidence that the disease is restricted to Europe. Anticipation has not been reported; parental mosaicism is a counseling possibility, not a quantified common mechanism. (chmiela2024aars2relateddisorder pages 4-6, wade2026theclinicalradiological pages 1-2, kiralyborri2019siblingswithlethal pages 1-2, chmiela2024aars2relateddisorder pages 14-17)

## 10. Diagnostics and differential diagnosis

**Clinical work-up:** For an affected infant, assess echocardiogram/ECG, respiratory status, feeding, lactate/acid–base balance, and, if indicated, respiratory-chain activity/histochemistry in muscle. Severe cases can show cytochrome-c-oxidase-deficient muscle and combined complex I/III/IV deficiencies; an ordinary lactate result can be normal in a neurologic case and cannot exclude the disorder. For neurologic presentations, MRI with T2/FLAIR and diffusion-weighted imaging can show bilateral confluent frontoparietal deep/periventricular lesions, relative subcortical U-fiber sparing, punctate/linear restricted-diffusion foci, callosal thinning, and atrophy; **normal white-matter MRI does not exclude an atypical AARS2-associated ataxia phenotype**. Ovarian and endocrine assessment, ophthalmologic examination, neuropsychological testing, and EEG when seizures are suspected help delineate involvement. Biopsy is not required if the genetic diagnosis is established. (chmiela2024aars2relateddisorder pages 1-4, wade2026theclinicalradiological pages 1-2, kuo2019alanyltrnasynthetase2 pages 3-4, wang2018aars2compoundheterozygous pages 1-2)

**Confirmatory genetics:** Sequence *AARS2* and confirm two pathogenic/likely pathogenic variants **in trans** where relevant. A leukodystrophy or mitochondrial-disease gene panel, whole-exome sequencing, or whole-genome sequencing is appropriate depending on presentation; if sequencing finds only one allele, assess exon-level/whole-gene deletion–duplication. GeneReviews estimates **approximately 98%** of reported pathogenic variants are identifiable by sequence analysis and **approximately 2%** by targeted deletion/duplication analysis; these are literature-derived method proportions, not guaranteed clinical sensitivity. WGS may help resolve structural/noncoding cases; RNA or protein functional studies can assist uncertain splice or missense interpretations, but no disease-specific RNA-seq, metabolomics, proteomics, or liquid-biopsy assay is validated as a stand-alone diagnostic test. Karyotyping, FISH, repeat-expansion analysis, and mtDNA sequencing are **not** tests for identifying the nuclear *AARS2* variants themselves, although other tests may be appropriate for alternative diagnoses. No separate formal diagnostic criteria beyond clinicogenetic confirmation have been established. (chmiela2024aars2relateddisorder pages 1-4, chmiela2024aars2relateddisorder pages 4-6, sommerville2019instabilityofthe pages 7-8)

**Important differentials:** *CSF1R*-related dominant leukoencephalopathy, *DARS2*/other mitochondrial aminoacyl-tRNA synthetase disorders, EIF2B-related vanishing-white-matter disease, *LMNB1*-related adult leukodystrophy, *ABCD1*-related adrenoleukodystrophy, *ARSA*-related metachromatic leukodystrophy, *POLR3A/POLR3B*-related disease, and acquired vascular/infectious/inflammatory/toxic white-matter disorders. Axonal spheroids alone do **not** establish *CSF1R* disease: genetically proven *AARS2* disease can have the same pathological pattern. (chmiela2024aars2relateddisorder pages 8-10, chmiela2024aars2relateddisorder pages 10-12, wang2018aars2compoundheterozygous pages 1-2)

## 11. Outcomes and prognosis

For the 18-person infantile phenotype summarized in GeneReviews, mean age at death was **2.1 months**, and the oldest reported infant died at **11 months**; the major immediate problems were cardiac and respiratory failure. This is a selected published cohort, **not** a population life table. Progressive neurologic disease can culminate in profound dependence and complications of immobility, feeding difficulty, or advanced disability; atypically mild cases limit blanket prognostic claims. No reliable five-/ten-year survival rate, annual mortality incidence, treatment-adjusted life expectancy, disease-specific validated prognostic biomarker, or quantitative quality-of-life outcome has been established. (chmiela2024aars2relateddisorder pages 4-6, chmiela2024aars2relateddisorder pages 6-8, kuo2019alanyltrnasynthetase2 pages 3-4)

## 12. Treatment and real-world implementation

**Current practice is symptom-directed, not curative.** Expert GeneReviews guidance, explicitly based on clinical experience rather than AARS2-specific treatment trials, recommends multidisciplinary pediatric cardiology/neonatal care for cardiomyopathy, assisted ventilation when needed, feeding therapy or tube feeding for persistent dysphagia, and standard antiseizure medicines when indicated. For neurologic disease it proposes rehabilitation/physical and occupational therapy, mobility and contracture prevention, management of parkinsonism with a trial of dopaminergic treatment, possible botulinum toxin for spasticity, psychological/neuropsychological care, and gynecology/endocrinology treatment of hypogonadism; ocular and seizure care follows usual specialty practice. **No AARS2-specific response rate is established for levodopa, botulinum toxin, antiseizure treatment, or hormonal intervention.** Caution is advised with sedatives and antipsychotics because alertness, falls, or extrapyramidal symptoms may worsen. In one published AARS2 brain-biopsy case, high-dose corticosteroids did not improve the disease, illustrating the importance of avoiding an unsupported inflammatory diagnosis. (chmiela2024aars2relateddisorder pages 10-12, chmiela2024aars2relateddisorder pages 12-14, wang2018aars2compoundheterozygous pages 1-2)

**Surveillance:** Infantile cardiac evaluation/ECG/echocardiography as directed by cardiology, with feeding and respiratory review; for neurodegeneration, neurologic and mobility review approximately **every six months**, cognition and psychiatric assessments **every 6–12 months**, plus tailored ovarian/endocrine and ophthalmologic follow-up. These are expert suggestions, **not** tested AARS2-specific outcome-improving intervals. No validated disease-modifying drug, gene replacement/editing, antisense/RNA therapy, transplantation, or AARS2-specific interventional trial with an established NCT identifier was identified. Reports of hematopoietic stem-cell transplantation in **CSF1R** disease must not be transferred to AARS2-RD. The experimental ovarian β-alanine work is a mouse/cell finding rather than a clinical prescription. Formal NCIT intervention CURIEs and AARS2-specific pharmacogenomic rules were not verified. (chmiela2024aars2relateddisorder pages 12-14, chmiela2024aars2relateddisorder pages 10-12, zhang2025aars2catalyzedlactylationinduces pages 5-6)

## 13. Prevention and genetic counseling

There is no demonstrated lifestyle, vaccination, dietary, or drug intervention that prevents disease in an individual inheriting two causal alleles. **Primary reproductive prevention** consists of informed carrier identification and reproductive counseling; when familial variants are known, prenatal and preimplantation genetic testing are possible. **Secondary prevention** is timely recognition and molecular diagnosis, followed by cardiac assessment in infants and neurologic/ovarian surveillance when indicated. **Tertiary prevention** targets avoidable complications through respiratory/cardiac, feeding, rehabilitation, mental-health, and endocrine care. No validated population-wide newborn-screening program or AARS2-specific prophylactic medication was established. (chmiela2024aars2relateddisorder pages 1-4, chmiela2024aars2relateddisorder pages 12-14, chmiela2024aars2relateddisorder pages 14-17)

## 14. Other species and naturally occurring disease

Human AARS2-RD is genetic and **not transmissible or zoonotic**. *Saccharomyces cerevisiae* **ALA1** is a functionally informative ortholog for mitochondrial/cytosolic alanine-tRNA ligase activity; experimental mice and human-derived cultured cells illuminate biological conservation. No convincingly established **naturally occurring veterinary AARS2-RD**, affected animal breed, breed-ontology identifier, or cross-species infectious susceptibility was verified. Species-specific NCBI Taxon identifiers, animal NCBI Gene identifiers, and breed CURIEs were not confirmed and are not invented. (dallabona2014novel(ovario)leukodystrophy pages 3-4, yang2026advancesinresearch pages 11-12, tyynismaa2023diseasemodelsof pages 3-4)

## 15. Model organisms and experimental systems

- **Human cells, direct disease relevance:** Patient fibroblasts and induced neuronal progenitors/neurons have been used to measure AARS2 abundance, mitochondrial translation/respiration, energy compensation, RNA-seq changes, and maturation-dependent vulnerability. Strength: human disease alleles. Limitation: cultured cells and a restricted number of genotypes do not recreate the entire brain/ovary/heart or establish clinical treatment efficacy. (sommerville2019instabilityofthe pages 4-5, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 2-3, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 1-2)
- **Yeast genetic complementation:** Mutant *ALA1* models supported variant effects on respiratory growth; for example, a truncation-equivalent allele failed to rescue glycerol growth and another allele caused temperature-sensitive growth. Strength: functional variant interpretation. Limitation: yeast has no human ovary, myelin, or fetal myocardium. (dallabona2014novel(ovario)leukodystrophy pages 3-4)
- **Mouse induced/genetic models:** Experimental Aars2 proofreading-domain knock-in substitutions caused embryonic lethality when homozygous, while heterozygotes were overtly normal; this probes editing fidelity but is **not** a faithful model of the common human p.Arg592Trp founder allele or of adult white-matter disease. A separate granulosa-cell AARS2-overexpression model accelerated follicle depletion and was used to test lactylation-pathway manipulation, but it does **not** validate treatment of recessive human AARS2 leukoencephalopathy. A 2023 expert review specifically warned that the human p.Arg592Trp allele is not directly conserved for simple modeling in mice. (yang2026advancesinresearch pages 11-12, tyynismaa2023diseasemodelsof pages 3-4, zhang2025aars2catalyzedlactylationinduces pages 3-4)

**Ontology and provenance note.** The two directly checked disease/gene mappings above are MONDO:1060240 (AARS2-related disorder) and HGNC:21022 (AARS2). Other desirable HP, GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon concepts have been supplied as explicit **annotation suggestions in words**, not fabricated CURIEs: their exact identifier/label pairs must be verified against their respective live ontologies before knowledge-base import. Clinical percentages derive from selected **human reports**; respiratory/stress findings derive partly from **human in-vitro cells**; editing and ovarian lactylation findings derive partly from **mouse/yeast models**; causal explanations explicitly marked inferred should not be converted into confirmed human mechanisms. (OpenTargets Search: AARS2-related disorder-AARS2, wang2018aars2compoundheterozygous pages 1-2, chmiela2024aars2relateddisorder pages 4-6, podmanicky2024mitochondrialaminoacyltrnasynthetases pages 1-2)

### Selected dated primary sources and expert synthesis

1. Götz *et al.* **May 2011**, *American Journal of Human Genetics*. Original infantile cardiomyopathy discovery; abstract: “mutations in AARS2 cause perinatal or infantile cardiomyopathy with near-total combined mitochondrial respiratory chain deficiency in the heart.” https://doi.org/10.1016/j.ajhg.2011.04.006. (gotz2011exomesequencingidentifies pages 1-2)
2. Dallabona *et al.* **June 2014**, *Neurology*. Six initial leukodystrophy cases, human genetics and yeast validation. **PMID: 24808023**. https://doi.org/10.1212/WNL.0000000000000497. (dallabona2014novel(ovario)leukodystrophy pages 1-2, chmiela2024aars2relateddisorder pages 14-17)
3. Sommerville *et al.* **2018 online/2019 volume**, *Human Molecular Genetics*. Infantile p.Arg580Trp plus loss-of-function alleles and AARS2 protein instability; abstract: “instability of mt-AlaRS is the biological mechanism underlying the fatal cardiomyopathy phenotype in our patients.” https://doi.org/10.1093/hmg/ddy294. (sommerville2019instabilityofthe pages 4-5, sommerville2019instabilityofthe pages 7-8)
4. Podmanicky *et al.* **17 November 2023 advance publication; 2024 journal volume**, *Human Molecular Genetics*. Patient-derived neuronal disease model and RNA-seq. https://doi.org/10.1093/hmg/ddad196. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 1-2)
5. Mao *et al.* **January 2024**, *Cell Research*. Experimental hypoxia-responsive AARS2 lactyltransferase function, **not proof of the inherited disease mechanism**. https://doi.org/10.1038/s41422-023-00864-6. (mao2024hypoxiainducesmitochondrial pages 1-2)
6. Chmiela and Wszolek, **31 October 2024**, *GeneReviews*, expert disease synthesis, cohort-frequency tables, diagnosis and clinical-care recommendations. https://www.ncbi.nlm.nih.gov/books/ — search within NCBI Bookshelf for “AARS2-Related Disorder.” (chmiela2024aars2relateddisorder pages 1-4, chmiela2024aars2relateddisorder pages 4-6, chmiela2024aars2relateddisorder pages 14-17)
7. Zhang *et al.* **April 2025**, *Cell Death Discovery*. Ovarian granulosa-cell/mouse lactylation study; **preclinical**. https://doi.org/10.1038/s41420-025-02501-0. (zhang2025aars2catalyzedlactylationinduces pages 1-2)
8. Wade *et al.* **26 June 2026**, *Journal of Neurology*. Fifteen new genetically confirmed patients and review of 56 earlier leukoencephalopathy cases; abstract: “genotype–phenotype separation between cardiomyopathy- and leukodystrophy-associated variants may not be absolute.” https://doi.org/10.1007/s00415-026-13964-1. (wade2026theclinicalradiological pages 1-2)

References

1. (chmiela2024aars2relateddisorder pages 1-4): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

2. (wade2026theclinicalradiological pages 1-2): Charles Wade, Anderson Rodrigues Brandão de Paiva, Paulo Ribeiro Nóbrega, Ana C Andorinho de Freitas Ferreira, Ana C Martins Borges, Lecio Figueira Pinto, Paula Brandão, Pedro Maia Nobre Rocha Saffi, Luiz Felipe Vasconcellos, Deborah Moreira Rangel, Paula Camila A. A. P. Matos, André Luiz Santos Pessoa, Emília K. Embiruçu, Katiane Sayão Souza Cabral, Fernando Kok, Rumana Chowdhury, Jessica Roberts, Jeremy Chataway, Frederik Barkhof, Tom Hayton, Matthew E. Adams, and David S. Lynch. The clinical, radiological and genetic spectrum aars2-related leukoencephalopathy: a case series of 15 patients and review of the literature. Journal of Neurology, Jun 2026. URL: https://doi.org/10.1007/s00415-026-13964-1, doi:10.1007/s00415-026-13964-1. This article has 0 citations and is from a domain leading peer-reviewed journal.

3. (OpenTargets Search: AARS2-related disorder-AARS2): Open Targets Query (AARS2-related disorder-AARS2, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

4. (chmiela2024aars2relateddisorder pages 14-17): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

5. (wang2018aars2compoundheterozygous pages 1-2): Danqing Wang, Meng Yu, Wei Zhang, Zhaoxia Wang, and Yun Yuan. Aars2 compound heterozygous variants in a case of adult-onset leukoencephalopathy with axonal spheroids and pigmented glia. Journal of neuropathology and experimental neurology, 77 11:997-1000, Sep 2018. URL: https://doi.org/10.1093/jnen/nly087, doi:10.1093/jnen/nly087. This article has 24 citations and is from a peer-reviewed journal.

6. (kiralyborri2019siblingswithlethal pages 1-2): Catherine Kiraly-Borri, Gareth Jevon, Weizhen Ji, Lauren Jeffries, Jamie-Lee Ricciardi, Monica Konstantino, Kate G. Ackerman, and Saquib A. Lakhani. Siblings with lethal primary pulmonary hypoplasia and compound heterozygous variants in the aars2 gene: further delineation of the phenotypic spectrum. Cold Spring Harbor Molecular Case Studies, 5:a003699, Jun 2019. URL: https://doi.org/10.1101/mcs.a003699, doi:10.1101/mcs.a003699. This article has 18 citations and is from a peer-reviewed journal.

7. (mao2024hypoxiainducesmitochondrial pages 1-2): Yun-Zi Mao, Jiaojiao Zhang, Qian Zhou, Xiadi He, Zhifang Zheng, Yun Wei, Kaiqiang Zhou, Yan Lin, Haowen Yu, Haihui Zhang, Yineng Zhou, Pengcheng Lin, Baixing Wu, Yiyuan Yuan, Jianyuan Zhao, Wei Xu, and Shimin Zhao. Hypoxia induces mitochondrial protein lactylation to limit oxidative phosphorylation. Cell Research, 34:13-30, Jan 2024. URL: https://doi.org/10.1038/s41422-023-00864-6, doi:10.1038/s41422-023-00864-6. This article has 475 citations and is from a domain leading peer-reviewed journal.

8. (chmiela2024aars2relateddisorder pages 4-6): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

9. (chmiela2024aars2relateddisorder media 1af768dc): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

10. (chmiela2024aars2relateddisorder pages 6-8): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

11. (kuo2019alanyltrnasynthetase2 pages 3-4): Molly E. Kuo, Anthony Antonellis, and Vikram G. Shakkottai. Alanyl-trna synthetase 2 (aars2)-related ataxia without leukoencephalopathy. The Cerebellum, 19:154-160, Nov 2019. URL: https://doi.org/10.1007/s12311-019-01080-y, doi:10.1007/s12311-019-01080-y. This article has 29 citations.

12. (sommerville2019instabilityofthe pages 7-8): Ewen W Sommerville, Xiao-Long Zhou, Monika Oláhová, Janda Jenkins, Liliya Euro, Svetlana Konovalova, Taru Hilander, Angela Pyle, Langping He, Sultan Habeebu, Carol Saunders, Anna Kelsey, Andrew A M Morris, Robert McFarland, Anu Suomalainen, Gráinne S Gorman, En-Duo Wang, Isabelle Thiffault, Henna Tyynismaa, and Robert W Taylor. Instability of the mitochondrial alanyl-trna synthetase underlies fatal infantile-onset cardiomyopathy. Human Molecular Genetics, 28:258-268, Oct 2018. URL: https://doi.org/10.1093/hmg/ddy294, doi:10.1093/hmg/ddy294. This article has 44 citations and is from a domain leading peer-reviewed journal.

13. (sommerville2019instabilityofthe pages 4-5): Ewen W Sommerville, Xiao-Long Zhou, Monika Oláhová, Janda Jenkins, Liliya Euro, Svetlana Konovalova, Taru Hilander, Angela Pyle, Langping He, Sultan Habeebu, Carol Saunders, Anna Kelsey, Andrew A M Morris, Robert McFarland, Anu Suomalainen, Gráinne S Gorman, En-Duo Wang, Isabelle Thiffault, Henna Tyynismaa, and Robert W Taylor. Instability of the mitochondrial alanyl-trna synthetase underlies fatal infantile-onset cardiomyopathy. Human Molecular Genetics, 28:258-268, Oct 2018. URL: https://doi.org/10.1093/hmg/ddy294, doi:10.1093/hmg/ddy294. This article has 44 citations and is from a domain leading peer-reviewed journal.

14. (dallabona2014novel(ovario)leukodystrophy pages 3-4): Cristina Dallabona, Daria Diodato, Sietske H. Kevelam, Tobias B. Haack, Lee-Jun Wong, Gajja S. Salomons, Enrico Baruffini, Laura Melchionda, Caterina Mariotti, Tim M. Strom, Thomas Meitinger, Holger Prokisch, Kim Chapman, Alison Colley, Helena Rocha, Katrin Őunap, Raphael Schiffmann, Ettore Salsano, Mario Savoiardo, Eline M. Hamilton, Truus E. M. Abbink, Nicole I. Wolf, Ileana Ferrero, Costanza Lamperti, Massimo Zeviani, Adeline Vanderver, Daniele Ghezzi, and Marjo S. van der Knaap. Novel (ovario) leukodystrophy related to aars2 mutations. Neurology, 82:2063-2071, Jun 2014. URL: https://doi.org/10.1212/wnl.0000000000000497, doi:10.1212/wnl.0000000000000497. This article has 259 citations and is from a highest quality peer-reviewed journal.

15. (chmiela2024aars2relateddisorder pages 8-10): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

16. (chmiela2024aars2relateddisorder pages 10-12): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

17. (gotz2011exomesequencingidentifies pages 1-2): Alexandra Götz, Henna Tyynismaa, Liliya Euro, Pekka Ellonen, Tuulia Hyötyläinen, Tiina Ojala, Riikka H. Hämäläinen, Johanna Tommiska, Taneli Raivio, Matej Oresic, Riitta Karikoski, Outi Tammela, Kalle O.J. Simola, Anders Paetau, Tiina Tyni, and Anu Suomalainen. Exome sequencing identifies mitochondrial alanyl-trna synthetase mutations in infantile mitochondrial cardiomyopathy. American journal of human genetics, 88 5:635-42, May 2011. URL: https://doi.org/10.1016/j.ajhg.2011.04.006, doi:10.1016/j.ajhg.2011.04.006. This article has 333 citations and is from a highest quality peer-reviewed journal.

18. (sommerville2019instabilityofthe pages 5-5): Ewen W Sommerville, Xiao-Long Zhou, Monika Oláhová, Janda Jenkins, Liliya Euro, Svetlana Konovalova, Taru Hilander, Angela Pyle, Langping He, Sultan Habeebu, Carol Saunders, Anna Kelsey, Andrew A M Morris, Robert McFarland, Anu Suomalainen, Gráinne S Gorman, En-Duo Wang, Isabelle Thiffault, Henna Tyynismaa, and Robert W Taylor. Instability of the mitochondrial alanyl-trna synthetase underlies fatal infantile-onset cardiomyopathy. Human Molecular Genetics, 28:258-268, Oct 2018. URL: https://doi.org/10.1093/hmg/ddy294, doi:10.1093/hmg/ddy294. This article has 44 citations and is from a domain leading peer-reviewed journal.

19. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 2-3): Oliver Podmanicky, Fei Gao, Benjamin Munro, Matthew J Jennings, Veronika Boczonadi, Denisa Hathazi, Juliane S Mueller, and Rita Horvath. Mitochondrial aminoacyl-trna synthetases trigger unique compensatory mechanisms in neurons. Human Molecular Genetics, 33:435-447, Nov 2024. URL: https://doi.org/10.1093/hmg/ddad196, doi:10.1093/hmg/ddad196. This article has 22 citations and is from a domain leading peer-reviewed journal.

20. (yang2026advancesinresearch pages 9-11): Zhen-Yu Yang, Wen-Diao Zhang, Fengyi Yu, Xiao-Mei Duan, Miao-Jin Zhou, and Bei-Sha Tang. Advances in research on aars1/aars2-related disorders: a focus on leukodystrophies. Genes, 17:872, Jul 2026. URL: https://doi.org/10.3390/genes17080872, doi:10.3390/genes17080872. This article has 0 citations.

21. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 8-9): Oliver Podmanicky, Fei Gao, Benjamin Munro, Matthew J Jennings, Veronika Boczonadi, Denisa Hathazi, Juliane S Mueller, and Rita Horvath. Mitochondrial aminoacyl-trna synthetases trigger unique compensatory mechanisms in neurons. Human Molecular Genetics, 33:435-447, Nov 2024. URL: https://doi.org/10.1093/hmg/ddad196, doi:10.1093/hmg/ddad196. This article has 22 citations and is from a domain leading peer-reviewed journal.

22. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 5-6): Oliver Podmanicky, Fei Gao, Benjamin Munro, Matthew J Jennings, Veronika Boczonadi, Denisa Hathazi, Juliane S Mueller, and Rita Horvath. Mitochondrial aminoacyl-trna synthetases trigger unique compensatory mechanisms in neurons. Human Molecular Genetics, 33:435-447, Nov 2024. URL: https://doi.org/10.1093/hmg/ddad196, doi:10.1093/hmg/ddad196. This article has 22 citations and is from a domain leading peer-reviewed journal.

23. (podmanicky2024mitochondrialaminoacyltrnasynthetases pages 1-2): Oliver Podmanicky, Fei Gao, Benjamin Munro, Matthew J Jennings, Veronika Boczonadi, Denisa Hathazi, Juliane S Mueller, and Rita Horvath. Mitochondrial aminoacyl-trna synthetases trigger unique compensatory mechanisms in neurons. Human Molecular Genetics, 33:435-447, Nov 2024. URL: https://doi.org/10.1093/hmg/ddad196, doi:10.1093/hmg/ddad196. This article has 22 citations and is from a domain leading peer-reviewed journal.

24. (zhang2025aars2catalyzedlactylationinduces pages 5-6): Zhi-Ling Zhang, Shu-Ting Ren, Wan-Jie Yang, Xiao-Wen Xu, Shi-Min Zhao, Ke-Fei Fang, Yan Lin, Yi-Yuan Yuan, Xiao-Jin Zhang, Yun-Qin Chen, and Wei Xu. Aars2-catalyzed lactylation induces follicle development and premature ovarian insufficiency. Cell Death Discovery, Apr 2025. URL: https://doi.org/10.1038/s41420-025-02501-0, doi:10.1038/s41420-025-02501-0. This article has 40 citations and is from a peer-reviewed journal.

25. (zhang2025aars2catalyzedlactylationinduces pages 3-4): Zhi-Ling Zhang, Shu-Ting Ren, Wan-Jie Yang, Xiao-Wen Xu, Shi-Min Zhao, Ke-Fei Fang, Yan Lin, Yi-Yuan Yuan, Xiao-Jin Zhang, Yun-Qin Chen, and Wei Xu. Aars2-catalyzed lactylation induces follicle development and premature ovarian insufficiency. Cell Death Discovery, Apr 2025. URL: https://doi.org/10.1038/s41420-025-02501-0, doi:10.1038/s41420-025-02501-0. This article has 40 citations and is from a peer-reviewed journal.

26. (zhang2025aars2catalyzedlactylationinduces pages 1-2): Zhi-Ling Zhang, Shu-Ting Ren, Wan-Jie Yang, Xiao-Wen Xu, Shi-Min Zhao, Ke-Fei Fang, Yan Lin, Yi-Yuan Yuan, Xiao-Jin Zhang, Yun-Qin Chen, and Wei Xu. Aars2-catalyzed lactylation induces follicle development and premature ovarian insufficiency. Cell Death Discovery, Apr 2025. URL: https://doi.org/10.1038/s41420-025-02501-0, doi:10.1038/s41420-025-02501-0. This article has 40 citations and is from a peer-reviewed journal.

27. (chmiela2024aars2relateddisorder pages 12-14): T Chmiela and ZK Wszolek. Aars2-related disorder. Unknown journal, 2024.

28. (yang2026advancesinresearch pages 11-12): Zhen-Yu Yang, Wen-Diao Zhang, Fengyi Yu, Xiao-Mei Duan, Miao-Jin Zhou, and Bei-Sha Tang. Advances in research on aars1/aars2-related disorders: a focus on leukodystrophies. Genes, 17:872, Jul 2026. URL: https://doi.org/10.3390/genes17080872, doi:10.3390/genes17080872. This article has 0 citations.

29. (tyynismaa2023diseasemodelsof pages 3-4): Henna Tyynismaa. Disease models of mitochondrial aminoacyl‐<scp>trna</scp> synthetase defects. Journal of Inherited Metabolic Disease, 46:817-823, Jul 2023. URL: https://doi.org/10.1002/jimd.12652, doi:10.1002/jimd.12652. This article has 10 citations and is from a peer-reviewed journal.

30. (dallabona2014novel(ovario)leukodystrophy pages 1-2): Cristina Dallabona, Daria Diodato, Sietske H. Kevelam, Tobias B. Haack, Lee-Jun Wong, Gajja S. Salomons, Enrico Baruffini, Laura Melchionda, Caterina Mariotti, Tim M. Strom, Thomas Meitinger, Holger Prokisch, Kim Chapman, Alison Colley, Helena Rocha, Katrin Őunap, Raphael Schiffmann, Ettore Salsano, Mario Savoiardo, Eline M. Hamilton, Truus E. M. Abbink, Nicole I. Wolf, Ileana Ferrero, Costanza Lamperti, Massimo Zeviani, Adeline Vanderver, Daniele Ghezzi, and Marjo S. van der Knaap. Novel (ovario) leukodystrophy related to aars2 mutations. Neurology, 82:2063-2071, Jun 2014. URL: https://doi.org/10.1212/wnl.0000000000000497, doi:10.1212/wnl.0000000000000497. This article has 259 citations and is from a highest quality peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](AARS2-Related_Disorder-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000023 The requested information regarding the phenotype frequencies of AARS2-related infantile-onset cardiomyopathy (denominator n=18) an](AARS2-Related_Disorder-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 5 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

1 of 2 terms resolved to a current term; the rest could not be looked up either way.