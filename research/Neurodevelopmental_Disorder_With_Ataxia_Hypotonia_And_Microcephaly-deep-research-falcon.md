---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-31T15:51:20.270022'
end_time: '2026-12-31T15:58:02.994640'
duration_seconds: 402.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder With Ataxia, Hypotonia, And Microcephaly
  mondo_id: MONDO:0032816
  category: Mendelian
  causal_genes: SVBP
  omim_id: OMIM:618569
  synonyms: not recorded
provider_config:
  trajectory_id: 13f1fa9a-609c-4b8c-a8a9-4b943b14af2b
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: 13f1fa9a-609c-4b8c-a8a9-4b943b14af2b
trajectory_id: 13f1fa9a-609c-4b8c-a8a9-4b943b14af2b
answer_status: successful
citation_count: 29
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 1
  not_configured_terms:
  - OMIM:618569
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Neurodevelopmental_Disorder_With_Ataxia_Hypotonia_And_Microcephaly-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Neurodevelopmental_Disorder_With_Ataxia_Hypotonia_And_Microcephaly-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000054 Figure 1 b-d shows clinical brain MRI
    sequences (T1, T2, and FLAIR) from three patients (P2, P4, and P6) with a biallelic
    SVBP p.Le'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder With Ataxia, Hypotonia, And Microcephaly
- **MONDO ID:** MONDO:0032816 (if available)
- **Causal gene(s):** SVBP
- **OMIM:** OMIM:618569
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder With Ataxia, Hypotonia, And Microcephaly** covering all of the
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

# SVBP-related neurodevelopmental disorder with ataxia, hypotonia, and microcephaly

**The causal gene is SVBP**, which encodes small vasohibin-binding protein. The specified disorder is a rare, autosomal-recessive neurodevelopmental condition caused by biallelic SVBP variants. Its established features are developmental and intellectual disability, impaired speech and motor development, and commonly microcephaly; hypotonia, ataxia, spasticity, seizures, and structural brain findings vary between individuals and alleles. In particular, a later-described SVBP missense-associated, motor-predominant spastic-paraplegia presentation should not be mistaken for a disorder caused by a different gene. The evidence is predominantly small, aggregated published family series, supplemented by patient-derived cells and experimental models—not a population registry or an individual electronic health record supplied for this report. (OpenTargets Search: neurodevelopmental disorder with ataxia hypotonia and microcephaly-SVBP, pagnamenta2019defectivetubulindetyrosination pages 1-3, pagnamenta2019defectivetubulindetyrosination pages 15-17, launay2025alteredtubulindetyrosination pages 1-2, launay2025alteredtubulindetyrosination pages 8-11)

## 1. Disease information and evidence base

The identifiers supplied for this entry are **MONDO:0032816 (neurodevelopmental disorder with ataxia, hypotonia, and microcephaly)** and **OMIM:618569**. The literature also uses *SVBP-related neurodevelopmental disorder*, the abbreviation **NEDAHM**, and descriptions such as *SVBP-associated complex hereditary spastic paraplegia* for an expanded allelic presentation. **CCDC23** is a former gene name, not a separate demonstrated cause of this condition. Open Targets independently links SVBP to the named neurodevelopmental disorder. A disease-specific Orphanet identifier, MeSH heading, and dedicated ICD-10/ICD-11 code were **not verified** in the retrieved evidence; none should be assigned by analogy to a broader neurologic diagnosis. (OpenTargets Search: neurodevelopmental disorder with ataxia hypotonia and microcephaly-SVBP, pagnamenta2019defectivetubulindetyrosination pages 14-15, rad2024novelbialleleicmissense pages 1-1, launay2025alteredtubulindetyrosination pages 8-11)

**Key primary sources and publication dates:** Iqbal *et al.*, *Genetics in Medicine*, 2019, https://doi.org/10.1038/s41436-018-0415-8; Pagnamenta *et al.*, *Human Molecular Genetics*, 2019, https://doi.org/10.1093/hmg/ddz186; Launay *et al.*, published online in **October 2024** and in *Aging Cell* **2025**, 24:e14355, https://doi.org/10.1111/acel.14355. A fourth source, Rad *et al.* (2024), was retrieved as a **conference poster**, not an independently verified peer-reviewed article. PubMed identifiers were not established from the retrieved records and are therefore not supplied speculatively. (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 1-3, launay2025alteredtubulindetyrosination pages 1-2, rad2024novelbialleleicmissense pages 1-1)

## 2. Etiology, risks, protective factors, and environment

**Cause and inheritance.** The established initiating cause is **germline biallelic SVBP dysfunction**. Homozygous protein-truncating alleles were identified in consanguineous families; unaffected heterozygous parents and segregation support autosomal-recessive inheritance. The truncating proteins fail to support vasohibin-mediated α-tubulin detyrosination. Missense-associated disease has subsequently been described, but its expression differs by allele and cohort. Consanguinity increases the probability of homozygosity in some reported families; it is not necessary for disease, as the northern-Spanish families carrying p.Leu49Pro were reported without parental consanguinity. (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 8-9, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1, pagnamenta2019defectivetubulindetyrosination pages 10-11)

No disease-specific environmental exposure, infection, lifestyle risk factor, protective allele, protective diet, or established gene–environment interaction was identified. Experimental exposure of cultured cells to paclitaxel or parthenolide probes the **microtubule pathway**; it does not show that either exposure causes or prevents the inherited disorder. No established susceptibility loci or clinically validated modifier genes were found. (launay2025alteredtubulindetyrosination pages 6-8, launay2025alteredtubulindetyrosination pages 12-13, landskron2022posttranslationalmodificationof pages 1-3)

## 3. Phenotypes and functional impact

The strongest **within-study** denominator is Pagnamenta *et al.*’s eight affected people from three families. All eight were described as having moderate-to-profound intellectual disability and delayed speech and gross-motor development. Microcephaly was common, but an exact all-patient percentage was not given. Reported additional findings were coarse facial features **5/8**, mirror movements **4/8**, digital abnormalities **4/8**, seizures **3/8**, and short stature **3/8**. Predominantly lower-limb spasticity and thin corpus callosum/enlarged or abnormal ventricles were also described. These are **case-series fractions, not population frequencies**. In Iqbal *et al.*’s separate four-person cohort, hypotonia and ataxia were prominent; the earlier truncating-allele cohorts should not be assigned identical feature frequencies. (pagnamenta2019defectivetubulindetyrosination pages 15-17, pagnamenta2019defectivetubulindetyrosination pages 9-10)

Onset is typically **neonatal or early childhood**: one child had neonatal hypotonia and walked at three years, while another in the Pagnamenta cohort sat at nine months and walked after age two. Speech can remain limited to single words; impaired walking, spasticity, and contractures can restrict mobility and daily care. A seizure disorder in one reported child resolved in adolescence, so epilepsy is neither obligatory nor invariably progressive. No disease-specific standardized quality-of-life scores were retrieved. (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 4-5, pagnamenta2019defectivetubulindetyrosination pages 6-7)

**Recent phenotypic expansion, with evidence levels kept separate.** A 2024 conference poster reported four Pakistani children with homozygous p.Leu42Pro; all four had global developmental delay, **reported developmental regression**, microcephaly, ataxia, movement disorder, and marked speech impairment. Those **4/4 observations are preliminary**, without the functional validation described in the poster as still needed. Launay *et al.* reported six people from three northern-Spanish families with p.Leu49Pro: early developmental delay was followed by intellectual disability, verbal apraxia, complex spastic paraparesis, and axonal neuropathy. The authors judged their motor-predominant presentation milder than the earlier truncating-allele presentations, but the cohorts are too small for a reliable severity prediction from genotype alone. (launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1, launay2025alteredtubulindetyrosination pages 8-11)

**Phenotype annotation suggestions, pending ontology lookup:** intellectual disability; global developmental delay; delayed speech and language; delayed walking; microcephaly; muscular hypotonia; ataxia; lower-limb spasticity or spastic paraparesis; epilepsy; mirror movements; thin corpus callosum; ventriculomegaly; cerebellar atrophy; and peripheral axonal neuropathy. Specific HP identifiers were not verified in the retrieved material and are deliberately not invented. The clinical effects most directly evidenced are limitations in communication, learning, balance, independent ambulation, and—in more affected people—wheelchair use. (pagnamenta2019defectivetubulindetyrosination pages 4-5, pagnamenta2019defectivetubulindetyrosination pages 15-17, launay2025alteredtubulindetyrosination pages 2-4, launay2025alteredtubulindetyrosination pages 4-6, rad2024novelbialleleicmissense pages 1-1)

## 4. Genetic and molecular information

The following table separates peer-reviewed human cohorts from the preliminary 2024 poster. Shared p.Gln28* alleles and ancestral haplotypes must not be mistaken for proof that the published patients themselves overlap. (pagnamenta2019defectivetubulindetyrosination pages 15-17, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1)

| Cohort | Source type | Affected individuals / families | SVBP variant(s) | Reported phenotype | Interpretation and overlap caveat | Source |
|---|---|---:|---|---|---|---|
| Iqbal et al., 2019 | Peer-reviewed primary clinical and functional study | 4 individuals from 2 consanguineous kindreds | Homozygous NM_199342.3:c.82C>T, p.(Gln28*) | Autosomal-recessive intellectual disability, microcephaly, hypotonia, ataxia, and delayed motor and speech development; growth impairment and behavioral problems occurred in some individuals. | The Syrian and Pakistani kindreds shared a 1.8-Mb ancestral haplotype, supporting a founder allele. These were distinct reported families from the Pagnamenta cohort, although both studies identified p.Gln28*. | [DOI: 10.1038/s41436-018-0415-8](https://doi.org/10.1038/s41436-018-0415-8) (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 15-17) |
| Pagnamenta et al., 2019 | Peer-reviewed primary clinical, cellular, and mouse-model study | 8 individuals from 3 consanguineous families | Homozygous NM_199342.4:c.82C>T, p.(Gln28*) in Families 1 and 3; homozygous c.39_42del, p.(Lys13Asnfs*18) in Family 2 | All eight had moderate-to-profound intellectual disability, delayed speech, and delayed gross-motor development; microcephaly was common. MRI showed reduced brain volume, a thin corpus callosum, and abnormal or enlarged ventricles. Variable findings included mirror movements in 4/8, coarse facial features in 5/8, seizures in 3/8, short stature in 3/8, and digital abnormalities in 4/8; lower-limb spasticity was frequent. | Families 1 and 3 shared an approximately 3.9-Mb identity-by-descent interval containing p.Gln28*, consistent with an ancestral allele. The families were reported separately from Iqbal et al.; the shared allele does not imply duplicated patients. | [DOI: 10.1093/hmg/ddz186](https://doi.org/10.1093/hmg/ddz186) (pagnamenta2019defectivetubulindetyrosination pages 1-3, pagnamenta2019defectivetubulindetyrosination pages 15-17, pagnamenta2019defectivetubulindetyrosination pages 9-10, pagnamenta2019defectivetubulindetyrosination pages 8-9) |
| Rad et al., 2024 | Conference poster; preliminary clinical-genomic report | 4 individuals from 2 unrelated Pakistani families | Homozygous NM_199342.4:c.125T>C, p.(Leu42Pro), classified as likely pathogenic by the authors | All four were reported with global developmental delay, developmental regression, microcephaly, ataxia, movement disorder, imbalance, and severe speech impairment; seizures, visual impairment, anemia, growth impairment, and MRI abnormalities were variable. | This report expands the allelic spectrum to a missense change, but functional validation and a peer-reviewed full article were not provided in the retrieved source. No DOI was reported. | (rad2024novelbialleleicmissense pages 1-1) |
| Launay et al., online 2024; print 2025 | Peer-reviewed primary clinical and functional study | 6 individuals from 3 unrelated families from northern Spain | Homozygous NM_199342:c.146T>C, p.(Leu49Pro) | Birth- or childhood-onset neurodevelopmental delay followed by intellectual disability and complex hereditary spastic paraplegia, with verbal apraxia, ataxic-spastic gait or paraparesis, and axonal sensorimotor neuropathy. MRI in three assessed patients showed a thin corpus callosum, cerebellar atrophy, and ventriculomegaly; two had an ear-of-the-lynx sign. | A shared haplotype of at least 2.32 Mb and two heterozygous carriers in gnomAD supported a regional founder allele and recessive inheritance. The authors characterized this missense-associated, motor-predominant presentation as milder than the earlier truncating-variant phenotype; this remains a small-cohort genotype-phenotype observation. | [DOI: 10.1111/acel.14355](https://doi.org/10.1111/acel.14355) (launay2025alteredtubulindetyrosination pages 1-2, launay2025alteredtubulindetyrosination pages 2-4, launay2025alteredtubulindetyrosination pages 4-6, launay2025alteredtubulindetyrosination pages 8-11) |


*Table: Comparison of the four reported SVBP-associated disease cohorts, including cohort size, alleles, phenotypes, evidence type, and founder-allele caveats. The Iqbal and Pagnamenta studies reported distinct families that shared the p.Gln28* allele.*

The truncating alleles **NM_199342.4:c.82C>T, p.(Gln28Ter)** and **c.39_42del, p.(Lys13AsnfsTer18)** were functionally assessed: the resulting proteins were unstable and did not provide normal SVBP support to VASH-mediated detyrosination. For p.Gln28Ter, the authors found **no evidence of nonsense-mediated decay in the tested whole-blood RNA**; protein instability, not demonstrated transcript depletion, underpinned their functional interpretation. The variant was absent from the then-examined gnomAD set of **123,136 exomes and 15,496 genomes** but occurred heterozygously in **one of 7,446** separately studied British Pakistani/Bangladeshi adults; database-specific historical counts must not be presented as current global allele frequencies. (pagnamenta2019defectivetubulindetyrosination pages 7-8, pagnamenta2019defectivetubulindetyrosination pages 10-11)

For **p.Leu49Pro**, the 2024 report found **two heterozygous carriers** in its queried gnomAD data and none in the examined Spanish server of **1,644 unrelated individuals**. The authors identified a shared affected haplotype of at least **2.32 Mb** and segregation consistent with recessive inheritance; patient fibroblasts showed reduced SVBP abundance and detyrosinated tubulin. For **p.Leu42Pro**, the poster assigned *likely pathogenic* using its stated PM2, PP3, and segregation evidence, but did not establish its effect experimentally. No validated dominant-negative or gain-of-function mechanism, somatic disease-causing SVBP mutation, disease-specific epigenetic signature, pathogenic chromosome-scale rearrangement, or penetrance estimate was established by these reports. The chromosomal reference coordinates in the papers use differing genome builds; the transcript and build must be specified before transferring them into a variant database. (launay2025alteredtubulindetyrosination pages 2-4, launay2025alteredtubulindetyrosination pages 4-6, rad2024novelbialleleicmissense pages 1-1)

**Biochemical distinction:** SVBP is an essential **binding partner/chaperone**, whereas **VASH1 and VASH2 are the catalytic detyrosinases** in their respective complexes. Tubulin tyrosine ligase reverses the modification by re-adding terminal tyrosine. Structural analysis of human VASH1–SVBP bound to microtubules showed how VASH1 engages the α-tubulin tail and microtubule lattice; it did not establish that SVBP itself cleaves tubulin. (aillaud2017vasohibinssvbparetubulin pages 1-5, li2020cryoemstructureof pages 1-2, nieuwenhuis2017vasohibinsencodetubulin pages 1-2)

## 5. Environmental and infectious information

This is a **Mendelian genetic disorder**, not a recognized toxin-induced, lifestyle-associated, or infectious syndrome. No pathogen, zoonotic transmission route, dietary causal factor, or validated environmental prevention measure was identified for SVBP-associated disease. An incidental sinus-imaging finding and cancers in a small adult cohort do not establish an infectious or environmental etiology. (pagnamenta2019defectivetubulindetyrosination pages 1-3, rad2024novelbialleleicmissense pages 1-1, launay2025alteredtubulindetyrosination pages 11-12)

## 6. Mechanism and pathophysiology

**Ordered causal chain—established observations distinguished from inference:** (pagnamenta2019defectivetubulindetyrosination pages 1-3, launay2025alteredtubulindetyrosination pages 4-6, pagnamenta2019defectivetubulindetyrosination pages 11-13, launay2025alteredtubulindetyrosination pages 11-12)

1. **Biallelic SVBP truncating variants or a functionally studied destabilizing missense variant lead to** reduced functional SVBP protein; the p.Leu42Pro variant remains functionally untested in the retrieved poster. (launay2025alteredtubulindetyrosination pages 4-6, rad2024novelbialleleicmissense pages 1-1, pagnamenta2019defectivetubulindetyrosination pages 10-11)
2. **Reduced SVBP leads to** less stable/functionally effective VASH1/2–SVBP complex and **results in** reduced VASH-mediated removal of α-tubulin’s terminal tyrosine. This is supported by cellular assays; SVBP is **not** the catalytic enzyme. (launay2025alteredtubulindetyrosination pages 4-6, pagnamenta2019defectivetubulindetyrosination pages 10-11, aillaud2017vasohibinssvbparetubulin pages 1-5)
3. **Impaired detyrosination leads to** an altered tubulin-modification balance and **results in** changed microtubule behavior. Residual detyrosination remains possible through an independent enzyme, MATCAP, so total abolition of brain detyrosination must not be inferred from SVBP loss alone. (pagnamenta2019defectivetubulindetyrosination pages 10-11, pagnamenta2019defectivetubulindetyrosination pages 11-13, landskron2022posttranslationalmodificationof pages 1-3)
4. **Neuronal branch:** altered microtubule modification **leads to** delayed axonal differentiation, shorter axons, and abnormal neurite branching in Svbp-null cultured mouse neurons; these defects **are inferred to contribute to** abnormal brain connections, motor disability, and cognitive impairment in humans. The neuronal-cell-to-human-symptom link is biologically supported but not directly proven in each patient. (pagnamenta2019defectivetubulindetyrosination pages 11-13, pagnamenta2019defectivetubulindetyrosination pages 13-14)
5. **Progenitor/mitotic branch:** altered microtubule dynamics **lead to** disrupted pericentriolar-material trafficking, centrosome cohesion, spindle organization, and cytokinesis in patient fibroblasts and SVBP-deficient HeLa cells. Disturbed neural-progenitor proliferation and polarity **are inferred to contribute to** microcephaly and brain-tract abnormalities; neural-progenitor causality was not directly demonstrated in those patient fibroblasts. (launay2025alteredtubulindetyrosination pages 6-8, launay2025alteredtubulindetyrosination pages 8-11, launay2025alteredtubulindetyrosination pages 11-12, landskron2022posttranslationalmodificationof pages 1-3)
6. **Later cellular branch:** mitotic abnormalities **lead to** chromosome-instability and senescence-associated readouts in studied cells; whether senescence itself **causes** human progressive spasticity or adult malignancy remains a **hypothesis**, not an established clinical mechanism. (launay2025alteredtubulindetyrosination pages 6-8, launay2025alteredtubulindetyrosination pages 8-11, launay2025alteredtubulindetyrosination pages 11-12)

**Quantitative experimental anchors.** Compared with control mouse brain, Svbp-null brain contained **39.9% less detyrosinated tubulin**, **33.0% less Δ2-tubulin**, and **233.4% more tyrosinated tubulin**. At day two in vitro, axon-bearing cultured mouse neurons decreased from **55.8% to 29.7%**, and axon length fell **26.5%**. In the 2024 patient-cell study, the proportion of fibroblasts with centrosomes separated by more than 2 μm rose from **4%** in controls to **over 20%**; the authors reported cytokinesis-failure appearances in **80%** of patient fibroblasts examined and micronuclei in approximately **10%**. Patient peripheral-blood mononuclear-cell **CDKN2A/p16** expression was **3.4 ± 0.1-fold** that of controls. These values are **experimental cell/model measurements**, not affected-person prevalences or validated diagnostic cutoffs. (launay2025alteredtubulindetyrosination pages 6-8, pagnamenta2019defectivetubulindetyrosination pages 10-11, pagnamenta2019defectivetubulindetyrosination pages 11-13, launay2025alteredtubulindetyrosination pages 8-11)

**Recent research context.** Landskron *et al.* (*Science*, 2022, https://doi.org/10.1126/science.abn6020) identified **MATCAP** as an additional detyrosinase and reported viable **Matcap/Svbp double-deficient mice** with microcephaly associated with impaired proliferation during neurogenesis. In a separate **2024 cardiac-model study**, SVBP-deficient human engineered heart tissues had reduced detyrosinated microtubules and altered force and relaxation; this demonstrates tissue-wide relevance of the pathway, **not cardiomyopathy in people with SVBP-related neurodevelopmental disorder**, and the cardiac interventions tested there are not treatments for this disorder. (landskron2022posttranslationalmodificationof pages 1-3, pietsch2024chronicactivationof pages 1-2)

The best-supported pathway designation is the **α-tubulin detyrosination–retyrosination cycle**, with downstream microtubule organization, neuronal polarization/axon development, and cell division. No disease-specific Wnt, MAPK, mTOR, PI3K–AKT, primary metabolic, autoimmune, or epigenetic mechanism was established. IL-6 elevation, DNA-damage markers, and senescence were observed in studied patient cells; they should not be relabeled as a proven systemic inflammatory disease. Research-use transcript measurements and cardiac-model RNA sequencing/proteomics do not constitute a validated human SVBP diagnostic transcriptomic, proteomic, metabolomic, or lipidomic signature. Appropriate **GO process/component and CL cell-type concepts** to map after identifier verification include tubulin detyrosination, microtubule-based transport, axon development, cytokinesis, senescence, microtubule, centrosome, neuron, neural progenitor, and fibroblast; their CURIEs were not confirmed. (pagnamenta2019defectivetubulindetyrosination pages 11-13, launay2025alteredtubulindetyrosination pages 8-11, launay2025alteredtubulindetyrosination pages 11-12, landskron2022posttranslationalmodificationof pages 1-3, pietsch2024chronicactivationof pages 1-2)

## 7. Anatomical structures affected

The **central nervous system** is the main clinically affected system: smaller brain/head size and imaging abnormalities involve cerebral white-matter tracts—particularly the **corpus callosum**—ventricles, and sometimes cerebellum. The 2024 p.Leu49Pro study found callosal thinning, cerebellar atrophy, and ventriculomegaly in **all three individuals whose MRIs were assessed**, with frontal periventricular *“ear of the lynx”* signal in **two of three**; this is a finding among imaged patients, not an all-case frequency. The cropped published MRI illustrates these findings. Peripheral axons are implicated clinically by sensorimotor neuropathy in the p.Leu49Pro cohort. Lower-limb tone, gait, and contractures represent downstream motor-system effects. Neither a consistent left–right predominance nor a primary muscular, cardiac, renal, or endocrine lesion was established in affected humans. (pagnamenta2019defectivetubulindetyrosination pages 4-5, launay2025alteredtubulindetyrosination pages 2-4, pagnamenta2019defectivetubulindetyrosination pages 9-10, launay2024alteredtubulindetyrosination media 7998d20b)

At the tissue/cell level, **cultured mouse hippocampal neurons**, **patient skin fibroblasts**, and **patient peripheral-blood mononuclear cells** provide experimental readouts; they do not prove that all three populations are equally clinically damaged. The implicated subcellular sites are **microtubules, the mitotic spindle, and the centrosome/pericentriolar material**. Brain, corpus callosum, cortex, cerebellum, neuron, and fibroblast are appropriate concepts for subsequent **UBERON/CL/GO component** mapping, but their identifiers were not independently verified here. (launay2025alteredtubulindetyrosination pages 6-8, pagnamenta2019defectivetubulindetyrosination pages 11-13, pagnamenta2019defectivetubulindetyrosination pages 13-14, launay2025alteredtubulindetyrosination pages 8-11)

## 8. Temporal development

Developmental manifestations arise **at birth or in childhood** and persist. The truncating-variant series document delayed early milestones, while some affected people subsequently develop lower-limb spasticity; the p.Leu49Pro series describes childhood neurodevelopmental delay followed by complex spastic paraplegia and neuropathy. The conference-poster p.Leu42Pro series reported regression in four children, but it is insufficient to infer that regression is universal or defines a disease stage. There are **no validated stages, progression rates, remission criteria, or established window for disease-modifying intervention**. Early identification is nevertheless important for developmental and mobility support. (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 4-5, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1)

## 9. Inheritance and population

Reported disease is **autosomal recessive** with documented homozygous alleles. The two 2019 peer-reviewed series described **four individuals/two families** and **eight individuals/three families**, respectively; the 2024/2025 peer-reviewed p.Leu49Pro study added **six individuals/three families**, and the **preliminary poster** described **four individuals/two families**. These are *ascertained case-series counts*, not a denominator suitable for prevalence, incidence, carrier-frequency, penetrance, survival, or sex-ratio estimation. Some p.Gln28Ter families share ancestral haplotypes; the p.Leu49Pro northern-Spanish families share a distinct regional haplotype. Neither establishes a quantified general-population founder frequency. No convincing evidence of genetic anticipation or germline mosaicism was retrieved. Cases in Syrian, Pakistani/South Asian, and Spanish families demonstrate geographically diverse ascertainment, not population-specific risk estimates. (iqbal2019lossoffunction pages 3-4, pagnamenta2019defectivetubulindetyrosination pages 15-17, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1, pagnamenta2019defectivetubulindetyrosination pages 9-10)

## 10. Diagnostics and differential diagnosis

**Clinical recognition:** evaluate early developmental milestones, head growth, cognition, speech, gait and tone, coordination, reflexes, seizures, and—where indicated—peripheral neuropathy. **Brain MRI** can document thin corpus callosum, diminished white-matter bulk, enlarged/irregular ventricles, and cerebellar changes; these are supportive, **not specific diagnostic criteria**. The published p.Leu49Pro MRI is a useful example, but its *ear-of-the-lynx* appearance also occurs in other forms of hereditary spastic paraplegia. Electrodiagnostic studies were used to characterize axonal neuropathy in the expanded motor phenotype. EEG is appropriate to assess clinically suspected seizures, not a demonstrated SVBP-specific biomarker. (pagnamenta2019defectivetubulindetyrosination pages 4-5, launay2025alteredtubulindetyrosination pages 2-4, pagnamenta2019defectivetubulindetyrosination pages 35-35, launay2024alteredtubulindetyrosination media 7998d20b)

**Confirmatory approach:** genomic analysis for **biallelic SVBP variants**, with parental/family segregation and variant interpretation that accounts for phenotype, rarity, inheritance, and functional evidence. The research cohorts obtained diagnoses using linkage/**whole-genome sequencing**, **whole-exome sequencing**, or both; Sanger sequencing was used for segregation. A neurodevelopmental-disorder/ataxia/spastic-paraplegia panel that includes SVBP or targeted SVBP sequencing is a reasonable clinical-laboratory route where available; WES/WGS can help when the presentation is nonspecific or a panel is uninformative. The poster's p.Leu42Pro call illustrates why a proposed missense diagnosis should not be treated as equivalent to experimentally confirmed loss of function without careful review. Chromosomal microarray may investigate a broader unexplained presentation but does not, by itself, confirm a small SVBP sequence variant. No disorder-specific role was established for karyotype, FISH, mitochondrial-DNA assays, repeat-expansion tests, biopsy pathology, routine metabolites, liquid biopsy, or clinical RNA/proteomics testing. (pagnamenta2019defectivetubulindetyrosination pages 7-8, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1, pagnamenta2019defectivetubulindetyrosination pages 10-11, launay2025alteredtubulindetyrosination pages 12-13)

**Differential diagnosis:** other genetic developmental disorders with microcephaly, tubulin-modification disorders, and hereditary spastic paraplegias with thin corpus callosum should be distinguished by molecular testing; overlapping imaging or ataxia alone cannot assign an SVBP diagnosis. No universally accepted disease-specific clinical scoring criteria or screening assay was found. (pagnamenta2019defectivetubulindetyrosination pages 15-17, launay2025alteredtubulindetyrosination pages 8-11, pagnamenta2019defectivetubulindetyrosination pages 17-18)

## 11. Outcome and prognosis

Long-term morbidity can include persistent intellectual and communication disability, impaired balance and walking, spasticity or contractures, epilepsy in a subset, and—in the recently described motor-predominant cohort—neuropathy and wheelchair dependence. **One reported childhood seizure disorder resolved in adolescence.** The p.Leu49Pro report described adult tumors in **three of six** selected patients, including an adenocarcinoma, a tubular adenoma, and breast cancer; a benign adenoma must not be conflated with invasive cancer, and this small uncontrolled observation **does not establish a general SVBP-related cancer risk**. Deaths mentioned in that series do not support a disease-specific mortality rate or life-expectancy estimate. No validated prognostic biomarker, standardized disability or quality-of-life score, 5-/10-year survival figure, or evidence-based recovery probability was found. (pagnamenta2019defectivetubulindetyrosination pages 4-5, launay2025alteredtubulindetyrosination pages 2-4, launay2025alteredtubulindetyrosination pages 4-6, launay2025alteredtubulindetyrosination pages 11-12)

## 12. Treatment and current applications

There is **no established disease-modifying pharmacotherapy, SVBP gene therapy, RNA therapy, cell therapy, immunotherapy, or genotype-directed clinical treatment** in the retrieved evidence. The clinical-trial search did not identify a relevant interventional registration; this is a **search finding, not proof that no trial could exist under a broader diagnosis**. Current real-world use of the findings is primarily **molecular diagnosis and family counseling**, alongside individually tailored developmental and neurologic care. (pagnamenta2019defectivetubulindetyrosination pages 1-3, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1)

A practical **supportive-care strategy**, extrapolated from the documented impairments rather than tested in an SVBP-specific trial, is early physical and occupational therapy for motor function and contracture prevention, speech/communication support, educational accommodations, and management of seizures, spasticity, feeding or nutrition difficulties, and neuropathy **when present**. Botulinum toxin injections to relieve Achilles contractures were documented for one affected individual, **not as evidence of a disease-wide response rate**. Paclitaxel was used on **cultured fibroblasts** to probe tubulin modification, and parthenolide on **control cultured fibroblasts** to perturb detyrosination; neither is a demonstrated treatment for SVBP deficiency. AAV-mediated tubulin-tyrosine-ligase experiments in an unrelated **hypertrophic-cardiomyopathy model** likewise must not be recast as an SVBP-disorder therapy. No treatment-response percentages, comparative adverse-event rates, pharmacogenomic recommendations, or validated combination regimen are available. Appropriate **NCIT intervention concepts** for future mapping include physical therapy, occupational therapy, speech therapy, genetic counseling, and symptom-specific seizure/spasticity management; term identifiers were not verified and are omitted. (pagnamenta2019defectivetubulindetyrosination pages 4-5, launay2025alteredtubulindetyrosination pages 6-8, launay2025alteredtubulindetyrosination pages 12-13, pietsch2024chronicactivationof pages 1-2)

## 13. Prevention and counseling

**Primary prevention of a pathogenic germline allele by lifestyle change or immunization is not available.** After molecular confirmation, **genetic counseling**, parental carrier confirmation, and consideration of reproductive options—including appropriately validated prenatal or preimplantation testing for a known familial variant—are pertinent. Under standard autosomal-recessive inheritance, two confirmed heterozygous carrier parents have a **25% affected-child probability per pregnancy**; this is a Mendelian calculation, **not an observed disease penetrance estimate**. Secondary prevention means timely recognition and developmental support rather than a proven prevention of the molecular defect. Tertiary measures address seizures, mobility decline, contractures, and other individual complications. No SVBP-specific newborn-screening program, prophylactic medication, environmental intervention, or vaccine was identified. (pagnamenta2019defectivetubulindetyrosination pages 8-9, launay2025alteredtubulindetyrosination pages 2-4, rad2024novelbialleleicmissense pages 1-1)

## 14. Other species and natural disease

A **laboratory mouse Svbp knockout** is established, but the retrieved evidence did **not** document a naturally occurring homologous veterinary disorder, an affected breed, a veterinary prevalence, or an animal-to-human transmission mechanism. This inherited disorder is **not zoonotic**. The mouse ortholog and conserved vasohibin–SVBP tubulin-modification pathway permit comparison across species, but NCBI Taxon, NCBI Gene, and breed-ontology identifiers were not verified and are not supplied. (pagnamenta2019defectivetubulindetyrosination pages 10-11, pagnamenta2019defectivetubulindetyrosination pages 13-14, landskron2022posttranslationalmodificationof pages 1-3)

## 15. Model organisms and experimental systems

**Svbp-null mouse:** CRISPR-generated homozygous knockout mice were **viable and fertile**, illustrating a limitation of using survival alone as a disease readout. MRI showed **7.3% lower total brain volume** and reductions of **33.7% in corpus callosum**, **31.7% in fimbria**, and **38.9% in anterior commissure**. They showed altered activity and social behavior, but **no prominent memory defect** in the assays reported. Thus, the model recapitulates brain-size and white-matter abnormalities without duplicating every human cognitive feature. **Matcap/Svbp double-deficient mice** further support the neurogenesis/detyrosination mechanism, but are a more extensive engineered perturbation than a typical patient SVBP genotype. (pagnamenta2019defectivetubulindetyrosination pages 10-11, pagnamenta2019defectivetubulindetyrosination pages 13-14, landskron2022posttranslationalmodificationof pages 1-3)

**Cellular systems:** Svbp-null embryonic mouse hippocampal neurons model altered tubulin modification and axon development; patient-derived skin fibroblasts bearing p.Leu49Pro model protein stability, centrosome/spindle defects, and senescence; SVBP-knockout or knockdown HeLa cells test whether SVBP depletion can reproduce mitotic abnormalities. SVBP-deficient engineered heart tissues provide pathway comparison in another tissue, **not a validated neural model or an observed cardiac phenotype in patients**. No disease-specific zebrafish, fly, nematode, naturally affected breed, patient brain organoid, single-cell atlas, spatial-transcriptomic map, or therapeutic rescue model was established by the reviewed sources. These experiments illustrate a major limitation: **fibroblast and cancer-cell phenotypes cannot automatically be assigned to living human neural progenitors**. (launay2025alteredtubulindetyrosination pages 6-8, pagnamenta2019defectivetubulindetyrosination pages 11-13, launay2025alteredtubulindetyrosination pages 8-11, pietsch2024chronicactivationof pages 1-2)

### Abstract wording and annotation limits

Two exact, short **primary-paper abstract excerpts** capture the evidentiary distinction. Pagnamenta *et al.* describe **“three consanguineous families, each containing multiple individuals with biallelic inactivation of SVBP”** and report a **“7% brain volume decrease”** in knockout mice. Launay *et al.* describe **“a previously unreported biallelic missense variant in SVBP (p.Leu49Pro) in six patients from three unrelated families”** and frame senescence as mechanistic evidence from cells. These are observations from different human cohorts and research models, not population statistics. (pagnamenta2019defectivetubulindetyrosination pages 1-3, launay2025alteredtubulindetyrosination pages 1-2)

**Knowledge-base curation note:** MONDO:0032816 (neurodevelopmental disorder with ataxia, hypotonia, and microcephaly) is supplied as the target identifier. Specific **HP, HGNC, GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon CURIEs**, as well as an independently confirmed Orphanet/ICD mapping and PMIDs, were not exposed by the retrieved sources or dedicated identifier-lookup tools. The concepts above are provided for later ontology mapping; assigning remembered but unverified identifiers would create false precision. The 2024 Rad poster should retain a **preliminary evidence** tag, and cellular or mouse findings should retain their experimental provenance rather than being promoted to proven human clinical manifestations. (OpenTargets Search: neurodevelopmental disorder with ataxia hypotonia and microcephaly-SVBP, rad2024novelbialleleicmissense pages 1-1, pagnamenta2019defectivetubulindetyrosination pages 15-17, pagnamenta2019defectivetubulindetyrosination pages 11-13, landskron2022posttranslationalmodificationof pages 1-3)

References

1. (OpenTargets Search: neurodevelopmental disorder with ataxia hypotonia and microcephaly-SVBP): Open Targets Query (neurodevelopmental disorder with ataxia hypotonia and microcephaly-SVBP, 2 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

2. (pagnamenta2019defectivetubulindetyrosination pages 1-3): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

3. (pagnamenta2019defectivetubulindetyrosination pages 15-17): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

4. (launay2025alteredtubulindetyrosination pages 1-2): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

5. (launay2025alteredtubulindetyrosination pages 8-11): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

6. (pagnamenta2019defectivetubulindetyrosination pages 14-15): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

7. (rad2024novelbialleleicmissense pages 1-1): A Rad, R Kumar, and HM Mustafa. Novel bialleleic missense svbp variant causes neurodevelopmental disorder with microcephaly. Unknown journal, 2024.

8. (iqbal2019lossoffunction pages 3-4): Zafar Iqbal, Hasan Tawamie, Wei Ba, André Reis, Bassam Al Halak, Heinrich Sticht, Steffen Uebe, Nael Nadif Kasri, Sheikh Riazuddin, Hans van Bokhoven, and Rami Abou Jamra. Loss of function of svbp leads to autosomal recessive intellectual disability, microcephaly, ataxia, and hypotonia. Genetics in Medicine, 21:1790-1796, Aug 2019. URL: https://doi.org/10.1038/s41436-018-0415-8, doi:10.1038/s41436-018-0415-8. This article has 48 citations and is from a highest quality peer-reviewed journal.

9. (pagnamenta2019defectivetubulindetyrosination pages 8-9): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

10. (launay2025alteredtubulindetyrosination pages 2-4): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

11. (pagnamenta2019defectivetubulindetyrosination pages 10-11): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

12. (launay2025alteredtubulindetyrosination pages 6-8): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

13. (launay2025alteredtubulindetyrosination pages 12-13): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

14. (landskron2022posttranslationalmodificationof pages 1-3): Lisa Landskron, Jitske Bak, Athanassios Adamopoulos, Konstantina Kaplani, Maria Moraiti, Lisa G. van den Hengel, Ji-Ying Song, Onno B. Bleijerveld, Joppe Nieuwenhuis, Tatjana Heidebrecht, Linda Henneman, Marie-Jo Moutin, Marin Barisic, Stavros Taraviras, Anastassis Perrakis, and Thijn R. Brummelkamp. Posttranslational modification of microtubules by the matcap detyrosinase. May 2022. URL: https://doi.org/10.1126/science.abn6020, doi:10.1126/science.abn6020. This article has 105 citations and is from a highest quality peer-reviewed journal.

15. (pagnamenta2019defectivetubulindetyrosination pages 9-10): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

16. (pagnamenta2019defectivetubulindetyrosination pages 4-5): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

17. (pagnamenta2019defectivetubulindetyrosination pages 6-7): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

18. (launay2025alteredtubulindetyrosination pages 4-6): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

19. (pagnamenta2019defectivetubulindetyrosination pages 7-8): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

20. (aillaud2017vasohibinssvbparetubulin pages 1-5): Chrystelle Aillaud, Christophe Bosc, Leticia Peris, Anouk Bosson, Pierre Heemeryck, Juliette Van Dijk, Julien Le Friec, Benoit Boulan, Frédérique Vossier, Laura E. Sanman, Salahuddin Syed, Neri Amara, Yohann Couté, Laurence Lafanechère, Eric Denarier, Christian Delphin, Laurent Pelletier, Sandrine Humbert, Matthew Bogyo, Annie Andrieux, Krzysztof Rogowski, and Marie-Jo Moutin. Vasohibins/svbp are tubulin carboxypeptidases (tcps) that regulate neuron differentiation. Science, 358:1448-1453, Dec 2017. URL: https://doi.org/10.1126/science.aao4165, doi:10.1126/science.aao4165. This article has 381 citations and is from a highest quality peer-reviewed journal.

21. (li2020cryoemstructureof pages 1-2): Faxiang Li, Yang Li, Xuecheng Ye, Haishan Gao, Zhubing Shi, Xuelian Luo, Luke M Rice, and Hongtao Yu. Cryo-em structure of vash1-svbp bound to microtubules. Aug 2020. URL: https://doi.org/10.7554/elife.58157, doi:10.7554/elife.58157. This article has 47 citations and is from a domain leading peer-reviewed journal.

22. (nieuwenhuis2017vasohibinsencodetubulin pages 1-2): Joppe Nieuwenhuis, Athanassios Adamopoulos, Onno B. Bleijerveld, Abdelghani Mazouzi, Elmer Stickel, Patrick Celie, Maarten Altelaar, Puck Knipscheer, Anastassis Perrakis, Vincent A. Blomen, and Thijn R. Brummelkamp. Vasohibins encode tubulin detyrosinating activity. Science, 358:1453-1456, Dec 2017. URL: https://doi.org/10.1126/science.aao5676, doi:10.1126/science.aao5676. This article has 351 citations and is from a highest quality peer-reviewed journal.

23. (launay2025alteredtubulindetyrosination pages 11-12): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

24. (pagnamenta2019defectivetubulindetyrosination pages 11-13): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

25. (pagnamenta2019defectivetubulindetyrosination pages 13-14): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

26. (pietsch2024chronicactivationof pages 1-2): Niels Pietsch, Christina Y. Chen, Svenja Kupsch, Lucas Bacmeister, Birgit Geertz, Marisol Herrera-Rivero, Bente Siebels, Hannah Voß, Elisabeth Krämer, Ingke Braren, Dirk Westermann, Hartmut Schlüter, Giulia Mearini, Saskia Schlossarek, Jolanda van der Velden, Matthew A. Caporizzo, Diana Lindner, Benjamin L. Prosser, and Lucie Carrier. Chronic activation of tubulin tyrosination improves heart function. Oct 2024. URL: https://doi.org/10.1161/circresaha.124.324387, doi:10.1161/circresaha.124.324387. This article has 46 citations and is from a highest quality peer-reviewed journal.

27. (launay2024alteredtubulindetyrosination media 7998d20b): Nathalie Launay, Maria Espinosa‐Alcantud, Edgard Verdura, Gorka Fernández‐Eulate, Jon Ondaro, Pablo Iruzubieta, Maria Marsal, Agatha Schlüter, Montserrat Ruiz, Stephane Fourcade, Agustí Rodríguez‐Palmero, Miren Zulaica, Andone Sistiaga, Garazi Labayru, Pablo Loza‐Alvarez, Alejandro Vaquero, Adolfo Lopez de Munain, and Aurora Pujol. Altered tubulin detyrosination due to svbp malfunction induces cytokinesis failure and senescence, underlying a complex hereditary spastic paraplegia. Aging Cell, Oct 2024. URL: https://doi.org/10.1111/acel.14355, doi:10.1111/acel.14355. This article has 10 citations and is from a domain leading peer-reviewed journal.

28. (pagnamenta2019defectivetubulindetyrosination pages 35-35): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

29. (pagnamenta2019defectivetubulindetyrosination pages 17-18): Alistair T Pagnamenta, Pierre Heemeryck, Hilary C Martin, Christophe Bosc, Leticia Peris, Ivy Uszynski, Sylvie Gory-Fauré, Simon Couly, Charu Deshpande, Ata Siddiqui, Alaa A Elmonairy, Sandeep Jayawant, Sarada Murthy, Ian Walker, Lucy Loong, Peter Bauer, Frédérique Vossier, Eric Denarier, Tangui Maurice, Emmanuel L Barbier, Jean-Christophe Deloulme, Jenny C Taylor, Edward M Blair, Annie Andrieux, and Marie-Jo Moutin. Defective tubulin detyrosination causes structural brain abnormalities with cognitive deficiency in humans and mice. Human molecular genetics, 28:3391-3405, Jul 2019. URL: https://doi.org/10.1093/hmg/ddz186, doi:10.1093/hmg/ddz186. This article has 81 citations and is from a domain leading peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Neurodevelopmental_Disorder_With_Ataxia_Hypotonia_And_Microcephaly-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000054 Figure 1 b-d shows clinical brain MRI sequences (T1, T2, and FLAIR) from three patients (P2, P4, and P6) with a biallelic SVBP p.Le](Neurodevelopmental_Disorder_With_Ataxia_Hypotonia_And_Microcephaly-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 8 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 0 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618569` (1 mention)

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032816` (2 mentions)

No term could be looked up either way, so nothing here was confirmed or contradicted.