---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.402643'
end_time: '2026-12-08T21:46:45.004422'
duration_seconds: 569.6
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NEUROG3-Related Congenital Diarrhea
  mondo_id: MONDO:0012479
  category: Mendelian
  causal_genes: NEUROG3
  omim_id: OMIM:610370
  synonyms: congenital malabsorptive diarrhea type 4; NEUROG3 congenital diarrhea;
    NEUROG3 congenital diarrhoea; congenital diarrhea caused by mutation in NEUROG3;
    congenital diarrhoea caused by mutation in NEUROG3; congenital malabsorptive diarrhea
    due to paucity of enteroendocrine cells; congenital malabsorptive diarrhoea due
    to paucity of enteroendocrine cells; congenital malabsorptive diarrhoea type 4
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-4-8
  - claude-opus-5-5
  web_search_requests: 7
  num_turns: 18
  total_cost_usd: 1.58769144
  session_id: 4398e79b-c2af-4648-b1d3-109228bddaf2
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 116
  retrieval_calls: 114
  assistant_text_blocks: 3
citation_count: 1
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 26
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 31
  labels_matching: 31
  not_configured: 2
  not_configured_terms:
  - OMIM:610370
  - ORPHA:83620
  service_unreachable: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NEUROG3-Related Congenital Diarrhea
- **MONDO ID:** MONDO:0012479 (if available)
- **Causal gene(s):** NEUROG3
- **OMIM:** OMIM:610370
- **Synonyms:** congenital malabsorptive diarrhea type 4; NEUROG3 congenital diarrhea; NEUROG3 congenital diarrhoea; congenital diarrhea caused by mutation in NEUROG3; congenital diarrhoea caused by mutation in NEUROG3; congenital malabsorptive diarrhea due to paucity of enteroendocrine cells; congenital malabsorptive diarrhoea due to paucity of enteroendocrine cells; congenital malabsorptive diarrhoea type 4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NEUROG3-Related Congenital Diarrhea** covering all of the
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

I'm gathering primary sources. PubMed and PMC pages are blocked by a browser check, so I'm trying Europe PMC's API next.

# NEUROG3-related congenital diarrhea (congenital malabsorptive diarrhea 4; enteric anendocrinosis)

**Scope and method.** This report covers MONDO:0012479 (congenital malabsorptive diarrhea 4), caused by biallelic variants in **NEUROG3** (HGNC:13806, neurogenin 3; gene MIM 604882; disease OMIM:610370). It does not cover the other numbered congenital diarrheas (types 1–3 and 5 onward), which involve different genes. PubMed and PMC pages were blocked by a browser check, so abstracts were read through the Europe PMC REST API (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`). Ontology IDs were checked in EBI OLS4 and the HGNC REST service.

Quotes are short excerpts from the abstracts, capped at about 125 characters by the retrieval tool. A few records were seen only as tool summaries, not as verbatim abstract text. These are marked **[summary-level]** and should be checked before they are used as evidence. The evidence type is labelled throughout: human clinical, mouse, in vitro, or organoid.

---

## 1. Disease information

**Overview.** This is a very rare autosomal recessive congenital enteropathy. Loss of NEUROG3 function prevents intestinal enteroendocrine cells (EECs) from forming ("enteric anendocrinosis"). The result is severe malabsorptive diarrhea from birth or the first weeks of life, usually needing parenteral nutrition (PN). Most patients also develop insulin-dependent diabetes, at an age that ranges from the neonatal period to adulthood. Some have other endocrine features: hypogonadotropic hypogonadism, short stature, and multiple pituitary hormone deficiencies.

- The founding report (Wang et al., *N Engl J Med* 2006, **PMID 16855267**) studied three unrelated patients. The authors state: "We identified two homozygous mutations in NEUROG3, both of which rendered the NEUROG3 protein unable to activate NEUROD1". They conclude that the disorder "is caused by loss-of-function mutations in NEUROG3."

**Identifiers.** All are taken from the OLS4 MONDO record unless stated.

| Resource | ID |
|---|---|
| MONDO | MONDO:0012479 (congenital malabsorptive diarrhea 4) |
| OMIM (phenotype) | 610370 |
| OMIM (gene) | 604882 (NEUROG3) |
| Orphanet | ORPHA:83620 |
| MeSH | C563673 |
| UMLS / MedGen | C1835888 / 372151 |
| DOID | 0060779 |
| GARD | 0016729 |
| SNOMED CT | 722392003 |
| ICD-11 foundation | 302560695 |
| ICD-10 | No specific code was retrieved. It is likely coded under nonspecific malabsorption codes; this is unverified. |

**Synonyms.** MONDO lists: congenital malabsorptive diarrhea type 4; NEUROG3 congenital diarrhea/diarrhoea; congenital diarrhea caused by mutation in NEUROG3; congenital malabsorptive diarrhea due to paucity of enteroendocrine cells; **enteric anendocrinosis**; DIAR4. The literature also uses enteroendocrine cell dysgenesis (Cortina 2007, PMID 17258790 [summary-level]), NEUROG3-associated enteric endocrinopathy (PMID 37168762), and NEUROG3-associated syndrome (PMID 36149814).

**Data source type.** Everything here is aggregated from single case reports and small case series, about 10–20 published patients. There are no EHR cohorts or registries.

---

## 2. Etiology

- **Cause.** Biallelic (homozygous or compound heterozygous) loss-of-function or hypomorphic germline variants in NEUROG3. The disease is monogenic.
- **Genetic risk factors.** The main risk factor is parental consanguinity. Many reported patients come from populations where consanguineous marriage is common (for example Turkish and Thai cases), but no abstract that was retrieved states consanguinity rates. Heterozygous carrier parents are unaffected; for example, in PMID 21378176 each variant was "inherited from an unaffected parent".
- **Environmental risk factors.** None are known for disease occurrence. Enteral feeding brings out the diarrhea.
- **Protective factors.** None are known. Hypomorphic alleles may give milder or later pancreatic disease (Zhang 2019, PMID 31178402, discussed in §4). The authors of the delayed-onset diabetes cases suggest that NEUROG3-independent pathways can partly rescue islet development (PMID 31805014).
- **Gene–environment interaction.** No data. One report describes **coeliac disease** arising in a NEUROG3 patient after enteral autonomy, causing "acute intestinal failure (IF) characterised by high stool output and metabolic acidosis". A gluten-free diet led "to clinical recovery and PN cessation" (Lai et al., *JPGN Rep* 2026, **PMID 43054394**). This shows that an added dietary or immune trigger can make the fragile intestinal adaptation fail again.

---

## 3. Phenotypes

| Phenotype | HPO | Onset | Frequency and severity | Key source |
|---|---|---|---|---|
| Chronic malabsorptive diarrhea | HP:0002028 (Chronic diarrhea); HP:0002024 (Malabsorption) | Neonatal, from birth to the first weeks | Present in essentially all patients; severe | Wang 2006 (PMID 16855267); Germán-Díaz 2017 (PMID 28724572): "severe malabsorptive diarrhea from birth" |
| Intractable diarrhea needing PN | HP:0002041 (Intractable diarrhea) | Neonatal | Most patients; reviews describe intestinal failure "from birth or within the first few weeks" | PMID 37168762, 28724572 |
| Dehydration and electrolyte derangement | HP:0001944 (Dehydration) | Neonatal | Common | PMID 37168762 ("electrolyte derangement") |
| Metabolic acidosis | HP:0001942 (Metabolic acidosis) | Neonatal or during relapses | Reported | PMID 43054394 |
| Failure to thrive and malnutrition | HP:0001508 (Failure to thrive) | Infancy | Common | PMID 37168762, 21490072 ("poor growth") |
| Diabetes mellitus, insulin-dependent | HP:0000819 (Diabetes mellitus); HP:0000857 (Neonatal insulin-dependent diabetes mellitus) for neonatal cases | Varies: neonatal (PMID 21378176, 37168762), by 5 months (PMID 21490072), middle childhood (PMID 31805014), 11 years (PMID 28724572), up to 24 years (case in PMID 27533310, per secondary summary) | Most patients eventually, but onset varies widely | — |
| Hyperglycemia | HP:0003074 (Hyperglycemia) | — | — | PMID 21490072 ("blood glucose levels were persistently elevated by 5 months of age") |
| Short stature | HP:0004322 (Short stature) | Childhood | All 4 patients in PMID 27533310; also PMID 36149814 | Rubio-Cabezas 2016 |
| Hypogonadotropic hypogonadism and delayed puberty | HP:0000044 (Hypogonadotropic hypogonadism); HP:0000823 (Delayed puberty) | Adolescence | 4/4 in PMID 27533310: "failed to develop secondary sexual characteristics at an appropriate age" | — |
| Pituitary hypoplasia with multiple pituitary hormone deficiencies | No term looked up | Childhood | 3/3 Thai patients (PMID 36149814) | Wejaphikul 2022 |
| Proximal renal tubulopathy | No HP term confirmed. HP:0002909 (Generalized aminoaciduria) may apply but was not reported specifically. | — | 2/3 (PMID 36149814) | — |
| Small for gestational age | Not looked up | Birth | 1 case (PMID 21490072) | — |
| Neurointestinal dysplasia | Not looked up | — | 1 family (PMID 28940958) [summary-level] | — |
| PN-related complications | Cholestasis HP:0001396 is a plausible term | — | Not quantified in retrieved abstracts | — |

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. The disease burden is driven by long-term central-line PN, frequent hospital stays, insulin therapy, and pubertal failure needing hormone replacement (PMID 27533310, 28724572).

---

## 4. Genetic and molecular information

**Gene.** NEUROG3, HGNC:13806, chromosome 10q22.1. Entrez 50674; Ensembl ENSG00000122859; UniProt Q9Y4Z2. It encodes a class II basic helix-loop-helix (bHLH) transcription factor that binds E-box DNA motifs. Suggested GO terms: GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific), GO:0070888 (E-box binding), GO:0005634 (nucleus).

**Reported pathogenic variants** (all biallelic and germline):

| Variant | Type | Zygosity | Phenotype | Source |
|---|---|---|---|---|
| Two homozygous missense variants (names not in the retrieved abstract) | Missense in the bHLH domain; unable to bind E-box or activate NEUROD1 | Homozygous | Congenital malabsorptive diarrhea (CMD), few chromogranin A-positive EECs | Wang 2006, PMID 16855267 |
| c.82G>T (p.E28X) + c.404T>C (p.L135P) | Nonsense + missense | Compound heterozygous | Permanent neonatal diabetes and enteric anendocrinosis; "the mutant isoforms are biologically inactive" | Rubio-Cabezas 2011, PMID 21378176 |
| E123X | Nonsense in helix II | Biallelic | Neonatal diabetes and CMD; "complete absence of neuroendocrine cells" | Pinney 2011, PMID 21490072 |
| p.Q4* | Nonsense | Homozygous | Neonatal diabetes, neurointestinal syndrome | Hancili 2018, PMID 28940958 [summary-level] |
| c.413C>G (p.Thr138Arg) | Missense | Homozygous | Enteric anendocrinosis; molecular dynamics predicts reduced DNA binding | Azab 2020, PMID 32574610 |
| c.371C>G (p.Thr124Arg); c.284G>C (p.Arg95Pro) | Missense | Homozygous | NEUROG3 syndrome with pituitary and renal involvement; "impaired transcriptional activity" | Wejaphikul 2022, PMID 36149814 |
| Two biallelic null variants (names not in abstract) | Null | Biallelic | Delayed-onset permanent insulin-dependent diabetes | Solorzano-Vargas 2020, PMID 31805014 |
| S171fsX68 | Frameshift | — | "Reduced activity in the pancreas but largely null in the intestine" | Zhang 2019, PMID 31178402 |

- **ACMG classification, ClinVar and gnomAD.** ClinVar and gnomAD could not be reached in this session. The ClinVar classifications and population allele frequencies of these variants were not retrieved. Each variant is described as private or rare in the original reports.
- **Functional consequence.** Loss of function (null or hypomorphic). Zhang et al. (Developmental Cell 2019) tested patient alleles in human pluripotent stem cell (hPSC)-derived pancreas and intestinal organoids. They found "Most disease-associated alleles had hypomorphic or null phenotype in both tissues". They also found "NEUROG3 was highly unstable in the intestinal epithelium". This helps explain why the intestine is affected more consistently than the pancreas.
- **Dosage sensitivity in mouse.** Heterozygous mice show "a 63% decrease in EEC numbers", while "deletion of both Neurog3 alleles resulted in the total absence of EECs" (Li 2021, PMID 32822913). Human heterozygous carriers are reported as unaffected.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None have been identified. Reviews speculate that modifiers explain the variable diabetes onset, but no modifier gene has been shown.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Enteral nutrients bring out the osmotic and malabsorptive diarrhea. Gluten, in a patient who also has coeliac disease, triggered a relapse (PMID 43054394).

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic NEUROG3 loss-of-function or hypomorphic variants **lead to** a bHLH protein that cannot bind E-box DNA or transactivate targets such as NEUROD1. *Shown in vitro and in Xenopus (PMID 16855267), in chick endoderm (PMID 21378176), and in hPSC organoids (PMID 31178402).*
2. Loss of NEUROG3 activity in intestinal secretory progenitors **results in** failure of endocrine fate commitment (GO:0035883, enteroendocrine cell differentiation; GO:0045165, cell fate commitment). Progenitors that would have become endocrine instead take a goblet-cell fate. *Shown in mouse (PMID 32822913; Jenny 2002, PMID 12456641: "ngn3 is strictly required for endocrine cell fate specification in multipotent intestinal progenitor cells").*
3. This **leads to** absent or nearly absent intestinal EECs (CL:0000164, enteroendocrine cell) in the small intestine and colon. Paneth, goblet and absorptive cells remain present in normal numbers. *Shown in patient biopsies (PMID 16855267, 21378176, 21490072, 37168762).*
4. Loss of EECs **results in** missing gut hormones, including GLP-1 (reduced in PMID 37168762), GIP, CCK, secretin, PYY, serotonin and GLP-2. *The specific hormone deficits are inferred from EEC loss. GLP-1-cell reduction was shown directly.*
5. Missing hormonal control of digestion, motility and nutrient absorption **leads to** impaired nutrient absorption (GO:0050892, intestinal absorption), especially lipid absorption, and an altered crypt compartment. *Shown in an intestine-specific mouse knockout: "impaired lipid absorption", an enlarged proliferative crypt compartment, and accelerated cell turnover (Mellitzer 2010, PMID 20364088). In humans this step is inferred.*
6. Malabsorption **results in** osmotic and malabsorptive diarrhea, dehydration, metabolic acidosis and failure to thrive, which in turn lead to intestinal failure and PN dependence.
   - **Branch A (pancreas).** Loss of NEUROG3 in pancreatic progenitors impairs endocrine pancreas development (GO:0031018; GO:0003309, type B pancreatic cell differentiation). This reduces β-cell (CL:0000169) mass and leads to insulin-dependent diabetes. In mice this is complete: "Mice lacking ngn3 function fail to generate any pancreatic endocrine cells and die postnatally from diabetes" (Gradwohl 2000, PMID 10677506). In humans it is incomplete and variable. Diabetes onset ranges from neonatal to the third decade, even with null alleles (PMID 31805014). This suggests NEUROG3-independent or compensatory islet formation in humans. The compensation is inferred, not mechanistically shown.
   - **Branch B (hypothalamic–pituitary axis).** NEUROG3 deficiency is associated with hypogonadotropic hypogonadism and short stature (PMID 27533310), and with pituitary hypoplasia and multiple hormone deficiencies (PMID 36149814). The mechanism is unknown. It is inferred to reflect a role for NEUROG3 in neuroendocrine development of the hypothalamus or pituitary.
   - **Branch C (kidney).** Proximal renal tubulopathy has been reported (PMID 36149814). The mechanism is unknown.

**Other checklist items**

- **Pathways.** NEUROG3 sits downstream of Notch-mediated lateral inhibition (GO:0007219, Notch signaling pathway) in secretory progenitor choice. This is supported indirectly in mouse (PMID 38227487, a diet and Notch–Ngn3 study). Its targets include NEUROD1 (PMID 16855267).
- **Immune involvement.** None is primary. Coeliac disease and autoimmune thyroid disease occurred in one patient (PMID 43054394).
- **Molecular profiling, single-cell and CRISPR data.** No patient transcriptomic, proteomic or metabolomic datasets were found. Fetal human gut single-cell atlases map cell types relevant to rare developmental intestinal disorders (Fawkner-Corbett 2021, PMID 33406409). NEUROG3-null human embryonic stem cell lines, made by gene editing, are the main functional genomics tool (PMID 31178402).

**Suggested terms**

- GO: GO:0035883, GO:0060575 (intestinal epithelial cell differentiation), GO:0031018, GO:0003309, GO:0046879 (hormone secretion), GO:0050892, GO:0006357 (regulation of transcription by RNA polymerase II).
- CL: CL:0000164, CL:0000169, CL:0000171 (pancreatic A cell), CL:0000160 (goblet cell), CL:0000510 (paneth cell), CL:0019033 (enterocyte), CL:0002250 (intestinal crypt stem cell).

---

## 7. Anatomical structures affected

- **Primary site.** The small intestine, UBERON:0002108 (small intestine), including UBERON:0002114 (duodenum), UBERON:0002115 (jejunum) and UBERON:0002116 (ileum). The colon, UBERON:0001155 (colon), shows EEC loss (Ohsie 2009, PMID 19297006 [summary-level]). The affected tissue is the mucosal epithelium, UBERON:0001242 (intestinal mucosa).
- **Stomach.** UBERON:0000945 (stomach) is only partly affected. In mouse, "gastric endocrine development is both ngn3 dependent and independent" (PMID 12456641).
- **Secondary sites.**
  - Pancreas and islets: UBERON:0001264 (pancreas), UBERON:0000006 (islet of Langerhans).
  - Pituitary: UBERON:0000007 (pituitary gland).
  - Gonads, through secondary failure: UBERON:0000991 (gonad).
  - Kidney: proximal tubule involvement, reported once.
  - Liver: PN-associated injury is plausible but not quantified.
- **Body systems.** Digestive and endocrine.
- **Cells.** Absent EECs (CL:0000164); reduced β-cells (CL:0000169); goblet, Paneth and enterocyte populations preserved.
- **Subcellular.** NEUROG3 acts in the nucleus (GO:0005634).
- **Lateralization.** Not applicable; the disease is systemic and bilateral.

---

## 8. Temporal development

- **Onset.** Congenital or neonatal (HP:0003577, Congenital onset; HP:0003623, Neonatal onset). Diarrhea starts once enteral feeding begins. Diabetes onset ranges from the neonatal period through infancy and childhood (HP:0003593, Infantile onset; HP:0011463, Childhood onset) to young adulthood.
- **Course.** Chronic and lifelong.
  - The intestinal disease can partly improve over time. One patient reached "enteral autonomy by 2.5 years old" (PMID 43054394). Others stay PN-dependent into adolescence (16-year-old in PMID 28724572).
  - The endocrine disease progresses: diabetes appears later, and pubertal failure shows in adolescence.
- **Critical periods.**
  - The neonatal period, for fluid and electrolyte management and for starting PN.
  - Ongoing diabetes surveillance in patients without diabetes, because onset can be delayed (PMID 31805014).
  - Peripubertal endocrine assessment (PMID 27533310).

---

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive (HP:0000007, Autosomal recessive inheritance). Penetrance of the intestinal phenotype appears complete in biallelic patients. Expressivity of the diabetes and endocrine features is variable.
- **Anticipation and mosaicism.** Not applicable; none reported.
- **Prevalence.** Extremely rare.
  - Case counts over time: 9 prior cases by 2017 (PMID 28724572: "only 9 cases of recessively inherited NEUROG3 mutations have been reported in the literature to date"); a "seventh case" in 2013 (PMID 24134759); about 10 homozygous patients by 2022 (PMID 37168762).
  - A secondary teaching source gives prevalence below 1 in 1,000,000. This was not verified on Orphanet.
- **Populations.** Reported patients include Turkish (Sayar 2013; Hancili 2018 [summary-level]), Thai (PMID 36149814), Jordanian (Azab 2020, Eur J Med Genet; the authors' affiliation is inferred, not stated in the abstract), European and North American patients. No founder variant has been described.
- **Sex ratio.** Both sexes are affected (2 male and 2 female in PMID 27533310).
- **Carrier frequency.** Not available; gnomAD was not retrieved.

---

## 10. Diagnostics

**Histopathology** (the key test).

- Small-bowel or colonic biopsy looks broadly normal on routine stains, apart from possible mild changes.
- Immunohistochemistry for **chromogranin A** shows absent or very sparse EECs:
  - "Immunostaining of a small intestine biopsy for chromogranin A demonstrated complete absence of neuroendocrine cells" (PMID 21490072).
  - Sayar 2013 (*J Pediatr Gastroenterol Nutr* letter, PMID 24084374) is titled "Chromogranin-A staining reveals enteric anendocrinosis in unexplained congenital diarrhea".
- Other markers include serotonin, synaptophysin and hormone-specific stains such as GLP-1 (PMID 37168762).

**Laboratory tests.**

- Stool studies show an osmotic or malabsorptive pattern; the diarrhea responds to fasting.
- Electrolytes and acid–base status.
- Glucose, HbA1c and C-peptide, monitored over the long term.
- Anterior pituitary hormones (LH, FSH, GH axis, TSH) and IGF-1.
- Renal tubular markers (PMID 36149814).

**Genetic testing.**

- NEUROG3 sequencing, either alone or as part of a congenital diarrhea/enteropathy panel or a neonatal diabetes panel. One diagnosis was made through a neonatal diabetes panel sent at 4 weeks (PMID 37168762).
- Exome sequencing is effective; for example, Azab 2020 (PMID 32574610) found the variant by exome.
- NEUROG3 is a small single-exon coding gene, so sequencing is straightforward.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing have no role.

**Differential diagnosis.**

- Other congenital diarrheas and enteropathies:
  - Microvillus inclusion disease (MYO5B) and tufting enteropathy (EPCAM): distinguished by histology or electron microscopy.
  - PCSK1 deficiency: another enteroendocrine-hormone disorder, with endocrinopathies but EECs present.
  - Glucose–galactose malabsorption, and congenital chloride or sodium diarrhea.
  - DGAT1 deficiency.
- Autoimmune polyendocrine syndrome type 1, which can also show EEC loss (Ohsie 2009 [summary-level]).
- Other syndromic forms of neonatal diabetes with diarrhea: IPEX (FOXP3), and RFX6 (Mitchell–Riley syndrome; Smith 2010, PMID 20148032).

**Screening.** There is no newborn screening. Cascade carrier testing and prenatal or preimplantation genetic testing are possible once the familial variants are known.

---

## 11. Outcome and prognosis

- **Survival.** No survival statistics exist. Patients have survived into adolescence and adulthood: a 16-year-old (PMID 28724572), and gonadal failure followed "into the third decade" (PMID 27533310). Mortality risk comes mainly from PN complications such as line sepsis and liver disease, and from dehydration. These were not quantified in the retrieved sources.
- **Morbidity.** Long-term PN dependence, insulin-dependent diabetes, short stature, hypogonadism, pituitary insufficiency and renal tubulopathy.
- **Recovery potential.** Some patients improve their intestinal adaptation and come off PN, reaching enteral autonomy by 2.5 years in PMID 43054394. Diabetes is permanent once it appears.
- **Prognostic factors.** None have been validated. Hypomorphic versus null alleles may affect pancreatic involvement (PMID 31178402). However, null alleles can still give delayed-onset diabetes (PMID 31805014), so genotype–phenotype prediction is unreliable.

---

## 12. Treatment

There is no disease-specific therapy. Management is supportive and multidisciplinary.

| Intervention | NCIT | Notes and evidence |
|---|---|---|
| Parenteral nutrition | NCIT:C29484 (Total Parenteral Nutrition) | Mainstay. Started "at 3 months of age for nutritional and hydration support" in PMID 37168762; long-term in PMID 28724572 and 43054394. |
| Enteral feeding with specialized or elemental formulas | No NCIT term found | Supportive. Diarrhea is reported to persist despite formula changes. |
| Insulin | NCIT:C2271 (Insulin); CHEBI:145810 (insulin) | For diabetes; long-acting insulin was used in PMID 37168762. |
| Sex hormone replacement | NCIT:C15599 (Hormone Replacement Therapy); NCIT:C2299 (Testosterone); CHEBI:17347 (testosterone); CHEBI:23965 (estradiol) | "replacement therapy with sex hormones was started" (PMID 27533310). |
| Pituitary hormone replacement (e.g., GH, thyroxine) | Not looked up | For the multiple pituitary hormone deficiencies in PMID 36149814; details are not in the abstract. |
| Gluten-free diet, if coeliac disease coexists | Not looked up | Led to PN cessation (PMID 43054394). |
| Intestinal rehabilitation program | NCIT:C157887 (Intestinal Rehabilitation and Transplant), an approximate match | Standard care for intestinal failure. No NEUROG3-specific outcomes were retrieved. |

- **GLP-2 analogues (teduglutide).** Searches found no published use in this disease. The rationale, replacing missing EEC hormones such as GLP-2, is inferred only.
- **Gene therapy, cell therapy and clinical trials.** None were found. ClinicalTrials.gov was not reachable directly, and searches found no NCT records. Organoid systems that make functional human EECs (Sinagoga 2018, PMID 30143540) are a preclinical step toward future cell or tissue replacement. That application is speculative.
- **Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- **Primary prevention.** Genetic counseling for carrier parents: 25% recurrence risk per pregnancy. Prenatal or preimplantation testing is available once the familial variants are known. Consanguinity is relevant to counseling.
- **Secondary prevention.**
  - Early genetic diagnosis in neonates with intractable diarrhea and/or neonatal diabetes.
  - Chromogranin A staining of biopsies in any unexplained congenital diarrhea.
- **Tertiary prevention.**
  - Central-line care to prevent sepsis, and monitoring for PN-associated liver disease.
  - Lifelong glucose surveillance in patients without diabetes (PMID 31805014).
  - Growth and pubertal monitoring (PMID 27533310).
  - Pituitary and renal tubular assessment (PMID 36149814).
  - Considering coeliac disease if a patient who had reached enteral autonomy relapses (PMID 43054394).
- **Vaccines and public-health measures.** Not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease.** No naturally occurring NEUROG3 disease in domestic or wild animals was found. OMIA was not queried successfully.
- **Orthologs and evolutionary conservation.** Neurog3 function is conserved across vertebrates. Mouse (NCBITaxon:10090, *Mus musculus*) Neurog3 is required for intestinal and pancreatic endocrine cells (PMID 10677506, 12456641). Patient-variant testing has used *Xenopus laevis* (NCBITaxon:8355; PMID 16855267) and chick endoderm (*Gallus gallus*, NCBITaxon:9031; PMID 21378176).
- **Species differences.** Mouse null mutants lack all pancreatic endocrine cells. Humans with null alleles can form functional islets for years (PMID 31805014; Rubio-Cabezas 2014 *Diabetologia* letter, PMID 25120094, "Neurogenin 3 is important but not essential for pancreatic islet development in humans").
- **Zoonotic potential.** Not applicable.

---

## 15. Model organisms

| Model | Type | Recapitulation | Source |
|---|---|---|---|
| Neurog3−/− mouse (germline) | Knockout | Recapitulates loss of intestinal EECs: "fail to generate any intestinal endocrine cells". Also has total pancreatic endocrine agenesis and lethal neonatal diabetes, which is more severe than in humans. Gastric G and D cells are impaired, while EC, ECL and X/A cells remain. | PMID 10677506, 12456641 |
| Intestine-specific Neurog3 conditional knockout (Villin-Cre) | Conditional KO | Recapitulates the intestinal disease best. No EECs; high mortality around weaning; survivors are smaller with "soft stool, impaired lipid absorption and glucose homeostasis"; enlarged crypt compartment; goblet and Paneth cells unchanged. | Mellitzer 2010, PMID 20364088 |

Continuing from the model-organism section:

| Neurog3 heterozygous / dosage mouse (Neurog3+/−EGFP) | Dosage model | Shows gene-dosage sensitivity: "a 63% decrease in EEC numbers" in heterozygotes and total EEC absence in nulls, with some progenitors diverted to goblet fate. | Li 2021, PMID 32822913 |
| NEUROG3−/− human embryonic stem cells → intestinal and pancreatic organoids | In vitro / organoid | Patient alleles tested on a null background; most alleles hypomorphic or null; NEUROG3 especially unstable in intestinal epithelium. Captures the human-specific intestine-vs-pancreas difference. | Zhang 2019, PMID 31178402 |
| Doxycycline-inducible NEUROG3 human enteroids / hPSC organoids | In vitro / organoid | Models the opposite direction — restoring NEUROG3 induces EECs ("up to 25% EECs in the epithelium"; dose-dependent rise in ChgA+ and serotonin+ cells). Useful for rescue and hormone-secretion studies. | Sinagoga 2018, PMID 30143540; Chang-Graham 2019, PMID 31029854 |

**Genetic model types available.** Germline knockout, intestine-specific conditional knockout, heterozygous dosage/reporter alleles (mouse); gene-edited NEUROG3-null hPSC lines and inducible-expression organoids (human in vitro). No knock-in of specific human missense alleles in mouse was retrieved.

**Model limitations.** The germline mouse null dies neonatally from diabetes, so it cannot model the milder, variable human pancreatic phenotype or long-term survival; it also does not reproduce the human hypogonadotropic hypogonadism, pituitary and renal features. Human organoids model EEC biology and allele function but lack the whole-organism nutritional, growth and endocrine context.

**Applications.** Intestinal conditional knockout and organoids are used to study EEC development, gut-hormone secretion, lipid absorption and progenitor fate; inducible organoids are a platform for EEC generation and potential future cell-replacement work.

**Resources.** MGI (mouse), and the published hPSC/organoid lines from the groups above. These databases were not queried directly in this session.

---

## Key references (PMIDs verified via Europe PMC this session)

- **16855267** — Wang J et al. Mutant neurogenin-3 in congenital malabsorptive diarrhea. *N Engl J Med* 2006.
- **21378176** — Rubio-Cabezas O et al. Permanent neonatal diabetes and enteric anendocrinosis with biallelic NEUROG3 mutations. *Diabetes* 2011.
- **21490072** — Pinney SE et al. Neonatal diabetes and congenital malabsorptive diarrhea from a novel NEUROG3 mutation. *J Clin Endocrinol Metab* 2011.
- **25120094** — Rubio-Cabezas O et al. Neurogenin 3 is important but not essential for human islet development (Letter). *Diabetologia* 2014.
- **27533310** — Rubio-Cabezas O et al. Hypogonadotropic hypogonadism and short stature in NEUROG3 deficiency. *J Clin Endocrinol Metab* 2016.
- **28724572** — Germán-Díaz M et al. New case of congenital malabsorptive diarrhea and diabetes from mutant neurogenin-3. *Pediatrics* 2017.
- **28940958** — Hancili S et al. Novel NEUROG3 mutation in neonatal diabetes with neuro-intestinal syndrome. *Pediatr Diabetes* 2018. [summary-level]
- **31805014** — Solorzano-Vargas RS et al. Null NEUROG3 mutations and delayed-onset diabetes. *JCI Insight* 2020.
- **32574610** — Azab B et al. Enteric anendocrinosis from a novel NEUROG3 variant. *Eur J Med Genet* 2020.
- **36149814** — Wejaphikul K et al. Novel variants and phenotypes in NEUROG3-associated syndrome. *J Clin Endocrinol Metab* 2022.
- **37168762** — Francis KL et al. Neurogenin-3 enteric endocrinopathy. *JPGN Rep* 2022.
- **43054394** — Lai TC et al. Coeliac crisis in NEUROG3 congenital enteropathy. *JPGN Rep* 2026.
- **24134759** — Sayar E et al. Extremely rare cause of congenital diarrhea: enteric anendocrinosis. *Pediatr Int* 2013.
- **24084374** — Sayar E et al. Chromogranin-A staining reveals enteric anendocrinosis. *J Pediatr Gastroenterol Nutr* 2013.
- **19297006** — Ohsie S et al. Paucity of colonic enteroendocrine/enterochromaffin cells in chronic unexplained diarrhea. *Hum Pathol* 2009. [summary-level]
- **17258790** — Cortina G et al. Enteroendocrine cell dysgenesis and malabsorption. *Hum Pathol* 2007. [summary-level]
- **Mechanism/models:** **10677506** (Gradwohl 2000, *PNAS*), **12456641** (Jenny 2002, *EMBO J*), **20364088** (Mellitzer 2010, *J Clin Invest*), **32822913** (Li 2021, *Cell Mol Gastroenterol Hepatol*), **31178402** (Zhang 2019, *Dev Cell*), **30143540** (Sinagoga 2018, *Development*), **31029854** (Chang-Graham 2019, *Cell Mol Gastroenterol Hepatol*), **21151107** (Spence 2011, *Nature*).
- **Context:** **20148032** (Smith 2010, *Nature*, RFX6), **33406409** (Fawkner-Corbett 2021, *Cell*, fetal gut single-cell atlas).

**Caveats.** Records marked [summary-level] were read only as tool summaries, not verbatim abstracts, and should be re-verified. ClinVar, gnomAD, OMIM, Orphanet and ClinicalTrials.gov were not reachable directly this session, so variant classifications, population frequencies, the official prevalence figure, and trial listings could not be confirmed and are noted as unverified where used. All ontology IDs were looked up live in OLS4 / HGNC; where no reliable term existed (e.g., CL "L cell", HP "Watery diarrhea", NCIT "Enteral Nutrition"), the concept was left without a term rather than guessed.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 26 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 31 |
| Terms named correctly | 31 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610370` (1 mention)
- `ORPHA:83620` (1 mention), reported as "Orphanet"

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0004322` (1 mention)

60 of 64 terms resolved to a current term; the rest could not be looked up either way.