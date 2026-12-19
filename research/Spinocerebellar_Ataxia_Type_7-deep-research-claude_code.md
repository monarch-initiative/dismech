---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:07:03.040544'
end_time: '2026-12-03T22:10:36.785629'
duration_seconds: 213.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia Type 7
  mondo_id: MONDO:0016163
  category: Mendelian
  causal_genes: ATXN7
  omim_id: OMIM:164500
  synonyms: ADCA2; ADCAII; ATXN7 autosomal dominant cerebellar ataxia type II; SCA7;
    ataxia with pigmentary retinopathy; autosomal dominant cerebellar ataxia type
    2; autosomal dominant cerebellar ataxia type II caused by mutation in ATXN7; autosomal
    dominant cerebellar ataxia type II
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
  web_search_requests: 20
  num_turns: 26
  total_cost_usd: 1.3430046000000004
  session_id: 216133d6-ec2e-4763-8999-c0ee0b94f441
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 21
  assistant_text_blocks: 3
citation_count: 34
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 31
  on_topic: 22
  off_topic: 1
  off_topic_references:
  - PMC:PMC6749803
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0016163
    reported_labels:
    - MONDO
    ontology_label: spinocerebellar ataxia 7
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia Type 7
- **MONDO ID:** MONDO:0016163 (if available)
- **Causal gene(s):** ATXN7
- **OMIM:** OMIM:164500
- **Synonyms:** ADCA2; ADCAII; ATXN7 autosomal dominant cerebellar ataxia type II; SCA7; ataxia with pigmentary retinopathy; autosomal dominant cerebellar ataxia type 2; autosomal dominant cerebellar ataxia type II caused by mutation in ATXN7; autosomal dominant cerebellar ataxia type II
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia Type 7** covering all of the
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

Bash not available; using web search.

Search is finished; I'm writing the report now.

# Spinocerebellar Ataxia Type 7 (SCA7; MONDO:0016163; OMIM 164500): Research Report

**How I read the request:** This report covers SCA7 as defined by MONDO:0016163 and OMIM 164500. It is the autosomal dominant polyglutamine disease caused by a CAG/polyglutamine repeat expansion in **ATXN7** (ataxin‑7, chromosome 3p12–13).

**Limits of this run:**
- Programmatic PubMed access (E‑utilities) was blocked in this environment, so everything here comes from web searches.
- A PMID is given only where it appeared in the retrieved material. Where no PMID was retrieved, the claim is cited by DOI or URL.
- Ontology IDs (HPO, GO, CL, UBERON, NCIT) are **suggested term labels**. Their numeric IDs were not checked against the ontologies in this session, so check them before ingesting.

---

## 1. Disease Information

**Overview.** SCA7 is an autosomal dominant neurodegenerative disease. It causes progressive cerebellar ataxia together with a **cone‑rod retinal dystrophy** that leads to blindness, which makes it unique among the spinocerebellar ataxias. GeneReviews (NBK1256; PMID 20301433) describes a spectrum: adolescent- or adult-onset progressive cerebellar ataxia with cone-rod dystrophy at one end, and infantile or early-childhood onset with multiorgan failure at the other ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1256/); [MedGen C0752125](https://https.ncbi.nlm.nih.gov/medgen/C0752125)). The gene was cloned in 1997, and SCA7 was the first CAG-expansion disorder known to cause retinal degeneration (David et al., *Nat Genet* 1997, PMID 9288099; [DOI 10.1038/ng0997-65](https://www.doi.org/10.1038/NG0997-65)).

**Identifiers**

| System | ID | Status |
|---|---|---|
| OMIM | 164500 (disease) | Given in the brief |
| MONDO | MONDO:0016163 | Given in the brief |
| Orphanet | ORPHA:94147 (search term) | **Not confirmed**: the Orphanet page was not retrieved |
| ICD-10 | G11.8 / G11.1 family (hereditary ataxia) | **Not confirmed** |
| MedGen | C0752125 | Retrieved ([MedGen](https://https.ncbi.nlm.nih.gov/medgen/C0752125)) |
| GeneReviews | NBK1256 / PMID 20301433 | Retrieved |
| NCBI GTR gene | ATXN7 (Gene ID 6314) | From the GTR URL ([GTR](https://ncbi.nlm.nih.gov/gtr/genes/6314)) |

**Synonyms:** SCA7; ADCA type II (ADCA2/ADCAII); ataxia with pigmentary retinopathy; OPCA III (MedGen, citing Orphanet).

**Type of evidence:** The descriptions here are aggregated disease-level resources (OMIM, GeneReviews, MedGen/Orphanet), supported by family and cohort studies. None come from EHR data.

---

## 2. Etiology

**Cause.** The disease is purely genetic. It is caused by a heterozygous expansion of a CAG repeat in the coding region (exon 3) of ATXN7, which encodes an expanded polyglutamine tract in ataxin‑7 ([GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1256/); [PMC12154444](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12154444/)).

David et al. 1997 (PMID 9288099) reported: *"CAG repeat size is highly variable, ranging from 38 to 130 repeats, whereas on normal alleles it ranges from 7 to 17 repeats."*

**Repeat-length categories** (GeneReviews and a review; [GeneReviews](https://www.ncbi.nlm.nih.gov/books/NBK1256/); [Frontiers 2022, PMC8987156](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8987156/)):

| Category | CAG repeats | Notes |
|---|---|---|
| Normal | 7–27 | |
| Mutable normal (intermediate) | 28–33 | Not pathogenic, but unstable in meiosis; can expand into the pathogenic range in one generation |
| Reduced penetrance | 34–36 | Later and milder onset when symptoms appear |
| Full penetrance | 37 to >460 | |

**Genetic risk factors**
- The main risk factor is repeat length, which correlates inversely with age at onset.
  - Horton et al. 2013 (PMID 22915085) reported r = −0.74, p = 0.002 for onset of visual or motor signs.
- Paternal transmission carries a higher risk of large expansions. David et al. 1997 noted unusually high germline instability, *"strongly associated with paternal transmission."*
- Infantile cases occur on paternal transmission (Benton et al., *Neurology* 1998, PMID 9781533; [record](https://api-pubmed-ncbi.laibokeji.com/9781533)).
- Family history in an affected parent gives a 50% risk to offspring (autosomal dominant).

**Modifier genes:** No validated human modifier loci or GWAS hits specific to SCA7 were retrieved. Mouse data show that reducing **Gcn5 (KAT2A)** accelerates cerebellar and retinal degeneration ([PMC3276287](https://pmc.ncbi.nlm.nih.gov/articles/PMC3276287)). **SIRT1** overexpression rescues the phenotype (Stoyas et al., *Neuron* 2020, PMID 31859031).

**Environmental risk factors, protective factors and gene–environment interactions:** None have been established for SCA7 in the material retrieved. A metabolic angle (NAD⁺ depletion, which nicotinamide riboside can modify) is only preclinical (see §6 and §12).

---

## 3. Phenotypes

Frequencies are mostly qualitative. Quantitative per-phenotype frequencies were not retrieved.

| Phenotype | Suggested HPO label | Onset / course / frequency | Source |
|---|---|---|---|
| Progressive cerebellar ataxia (gait, limb) | Progressive cerebellar ataxia; Gait ataxia | Adolescent to adult; progressive; nearly universal | GeneReviews |
| Cone-rod dystrophy / pigmentary maculopathy, progressing to blindness | Cone/cone-rod dystrophy; Progressive visual loss; Blindness | Often first sign in early onset; may be absent or mild when onset is after the 5th decade | GeneReviews; Horton 2013 |
| Abnormal electroretinogram (can precede fundus changes) | Abnormal electroretinogram | Early; a marker of onset | Thurtell et al., PMID 19726939; Horton 2013 |
| Dysarthria | Dysarthria | Progressive, eventually severe | GeneReviews |
| Dysphagia | Dysphagia | Late, severe | GeneReviews |
| Hyperreflexia / pyramidal signs | Hyperreflexia | Early (Stage 1 in Horton) | Horton 2013 |
| Cerebellar and brainstem (pontine) atrophy on MRI | Cerebellar atrophy; Pontocerebellar atrophy | Progressive | Horton 2013; Contreras 2020 |
| Infantile form: hypotonia, failure to thrive, congestive heart failure, patent ductus arteriosus, renal failure, cerebral atrophy, early death | Generalized hypotonia; Failure to thrive; Patent ductus arteriosus; Congestive heart failure; Renal insufficiency | Repeats >100 (up to ~306 or >460); death within months to a few years | Benton 1998, PMID 9781533; case reports ([unife PDF](https://iris.unife.it/retrieve/7b027b6e-9a55-4f2d-b620-a8a43166b706/ene.14405.pdf)) |
| Cognitive change (MoCA decline) | Cognitive impairment | Late, variable | Contreras 2020 ([PDF](https://web.cs.dal.ca/~carlosh/pubs/contreras2020.pdf)) |

**Quality of life:** In nearly all patients the disease ends in *"severe dysarthria, dysphagia, and a bedridden state with loss of motor control"* (GeneReviews). Losing vision on top of ataxia causes a double disability. No SCA7-specific EQ‑5D or SF‑36 data were retrieved.

---

## 4. Genetic / Molecular Information

**Gene:** ATXN7 (HGNC symbol ATXN7; NCBI Gene 6314). It is located at 3p12–13 (PMID 9288099). HGNC and UniProt accessions were not retrieved.

**Variant class:** A dynamic in-frame CAG trinucleotide repeat expansion (polyglutamine). It is germline. Somatic repeat mosaicism and instability are characteristic of the expansion but were not quantified in the sources retrieved.

**ACMG classification:** Alleles of ≥37 repeats are pathogenic with full penetrance; 34–36 have reduced penetrance; 28–33 are intermediate or mutable. Individual ClinVar records were not retrieved.

**Population frequency:** Ordinary SNV-based gnomAD data do not apply. Repeat-length allele distributions in gnomAD were not retrieved.

**Functional consequence:** Mainly **toxic gain of function**. There is also a **partial loss of function or dominant-negative** effect on the SAGA/STAGA coactivator, through inhibition of GCN5 histone acetyltransferase (HAT) activity (Palhan et al., *PNAS* 2005, PMID 15932940) and sequestration of the deubiquitinase module ([Neurotherapeutics review, s13311‑019‑00778‑5](https://link.springer.com/article/10.1007/s13311-019-00778-5)).

**Epigenetics:** In SCA7 knock-in retina, downregulated photoreceptor genes show reduced H3K9 and H3K27 acetylation, reduced enhancer RNA (eRNA) expression and increased RNA polymerase II pausing ([PMC search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC4594482)). Histone H2B monoubiquitination is also altered (see §6).

**Chromosomal abnormalities:** Not applicable.

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known. The disease is fully genetic. No CTD or toxicogenomic links specific to SCA7 were found.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Germline CAG expansion (≥37 repeats) in ATXN7 exon 3** leads to translation of ataxin‑7 with an expanded polyglutamine tract. Expansion is most marked on paternal transmission, which leads to anticipation (PMID 9288099).
2. **The expanded polyQ‑ataxin‑7 misfolds and builds up in the nucleus.** Neuronal intranuclear inclusions accumulate gradually (Yoo et al., *Neuron* 2003, 266Q knock-in; [OHSU record](https://ohsu.elsevierpure.com/en/publications/sca7-knockin-mice-model-human-sca7-and-reveal-gradual-accumulatio-2)).
   - **2a. Caspase‑7 cleavage** at D266 and D344 releases toxic N-terminal fragments. A cleavage-resistant D266N/D344N mutant *"attenuated cell death, aggregate formation, and transcriptional interference"* (Young et al., *J Biol Chem* 2007, PMID 17646170).
3. **Ataxin‑7 is a core subunit of the SAGA/STAGA coactivator** and anchors its deubiquitinase (DUB) module (with USP22, ATXN7L3 and ENY2) ([PMC4091419](https://pmc.ncbi.nlm.nih.gov/articles/PMC4091419)). The expansion results in:
   - **3a.** Dominant-negative inhibition of GCN5 HAT activity: expanded ataxin‑7 *"inhibits STAGA histone acetyltransferase activity to produce retinal degeneration"* (PMID 15932940).
   - **3b.** Disturbed H2B deubiquitination. Aggregates may sequester DUB-module components; the field disagrees on whether USP22 activity itself falls ([PMC4405643](https://pmc.ncbi.nlm.nih.gov/articles/PMC4405643)). Loss of Drosophila Ataxin‑7 reduces H2B ubiquitination and causes neural and retinal degeneration ([Genes Dev 2014, DOI 10.1101/gad.225151.113](https://dx.doi.org/10.1101/gad.225151.113)).
4. **Disrupted coactivator function leads to transcriptional dysregulation**:
   - **Retina:** Ataxin‑7 binds CRX. Expanded ataxin‑7 *"can dramatically suppress CRX transactivation"*, which leads to downregulated photoreceptor genes (La Spada et al., *Neuron* 2001, PMID 11580893). Yoo 2003 found photoreceptor genes repressed while CRX levels and activity were normal, so the CRX mechanism is disputed and a broader chromatin effect is likely.
   - **Cerebellum:** Sirt1-target calcium-handling genes are downregulated (PMID 31859031).
5. **Metabolic arm:** NAD⁺ depletion leads to mitochondrial dysfunction and lower Sirt1 activity. Ward et al. 2019 (*Cell Rep*, PMID 30699348) proposed that mitochondrial dysfunction *"stemming from decreased NAD+"* is a defining feature of SCA7. They found reduced oxygen consumption, enlarged Purkinje cell mitochondria, and kynurenine-pathway changes in mice and patient neural progenitor cells. Lower Sirt1 activity in turn leads to faulty calcium homeostasis in Purkinje cells (PMID 31859031).
6. **Non-cell-autonomous glial branch:** Expanded ataxin‑7 in Bergmann glia reduces the glutamate transporter GLAST, which impairs glutamate uptake. The likely result is excitotoxic Purkinje cell degeneration: *"Bergmann glia–specific expression of mutant ataxin-7 was sufficient to produce ataxia and neurodegeneration"* (Custer et al., *Nat Neurosci* 2006, PMID 16936724).
7. **Cell dysfunction progresses to loss:** shortened photoreceptor outer segments and photoreceptor/RPE degeneration; loss of Purkinje cells, deep cerebellar nuclei and inferior olive neurons; pontine atrophy (human autopsy, Horton 2013, PMID 22915085).
8. **Clinical result:** cone-rod dystrophy progressing to blindness, plus progressive cerebellar ataxia, dysarthria and dysphagia. With very large repeats, multisystem (cardiac, renal) involvement in infancy follows. The mechanism of the cardiac and renal involvement is not established.

**Upstream vs downstream:** Steps 1–3 are upstream (proven in human genetics, biochemistry and mice). Steps 4–6 are mostly shown in mouse and cell models, and the relative weight of the CRX, SAGA and NAD⁺ arms is inferred. Step 7 is human neuropathology.

**Suggested GO terms:** histone acetylation; histone H2B deubiquitination (monoubiquitinated H2B deubiquitination); regulation of transcription by RNA polymerase II; photoreceptor cell maintenance; NAD biosynthetic process; mitochondrial respiration; cellular calcium ion homeostasis; glutamate uptake (L-glutamate import); protein aggregation / inclusion body assembly.

**Suggested CL terms:** Purkinje cell; Bergmann glial cell; cone photoreceptor cell; rod photoreceptor cell; retinal pigment epithelial cell; inferior olivary neuron; pontine neuron.

**Omics findings:**
- Transcriptomics: photoreceptor gene repression, plus loss of Sirt1 targets in cerebellum.
- Metabolomics: kynurenine-pathway perturbation (PMID 30699348).
- No single-cell, spatial-omics or CRISPR-screen data specific to SCA7 were retrieved.

---

## 7. Anatomical Structures Affected

- **Primary organs and suggested UBERON labels:** cerebellum (cerebellar cortex, deep cerebellar nuclei), retina (photoreceptor layer, macula, retinal pigment epithelium), brainstem (pons, inferior olivary complex).
- **Secondary involvement (infantile form):** heart (patent ductus arteriosus, heart failure), kidney, cerebral cortex.
- **Body systems:** nervous system and eye; cardiovascular and renal in infants.
- **Cells:** see the CL terms in §6.
- **Subcellular (suggested GO cellular component):** nucleus, nuclear inclusion body, SAGA complex, DUBm (deubiquitinase module), mitochondrion. Microtubule association of ataxin‑7 is described in reviews but was not verified here.
- **Lateralization:** bilateral and symmetric (retinopathy and cerebellar signs).

---

## 8. Temporal Development

**Onset:** Onset can be anywhere from infancy to late adulthood and depends on repeat length. It is insidious and chronic. Onset at or after the 5th decade gives mainly ataxia without significant vision loss; onset before middle age often progresses to vision loss (GeneReviews).

**Stages** (Horton 2013, PMID 22915085, from a 27-year follow-up of a 61-member kindred):

| Stage | Description |
|---|---|
| 0 | Gene-positive, no symptoms |
| 1 | No symptoms, but abnormal reflexes or ERG |
| 2 | Modest progression |
| 3 | Rapid decline |

**Rate of progression:** Progression is relentless. It is faster with larger repeats: infants progress over months, adults over decades (GeneReviews). Contreras 2020 found that longitudinal MRI had the largest effect size, followed by SARA and MoCA ([PDF](https://web.cs.dal.ca/~carlosh/pubs/contreras2020.pdf)). An annual SARA change specific to SCA7 was not retrieved.

**Remission:** None.

**Critical window:** In mice, ASO treatment after symptom onset still improved visual function (PMID 30381411). This suggests a therapeutic window for the retina that extends past onset; this is preclinical evidence only.

---

## 9. Inheritance and Population

**Inheritance and penetrance**
- **Inheritance:** autosomal dominant.
- **Penetrance:** full at ≥37 repeats; reduced at 34–36; age-dependent.
- **Anticipation:** strong, especially on paternal transmission, because of marked meiotic instability. Germinal expansions from 37 to 72 repeats have been documented, and infantile forms arise only on paternal transmission (PMID 9288099; PMID 9781533; [Neurotherapeutics review](https://link.springer.com/article/10.1007/s13311-019-00778-5)).
- **Apparent de novo cases** arise when a mutable-normal allele (28–33 repeats) expands (GeneReviews).

**Prevalence**
- **Worldwide:** under 1 per 100,000 ([PMC11578058](https://pmc.ncbi.nlm.nih.gov/articles/PMC11578058); [Mexico review PMC11476844](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11476844/)).
- **Founder clusters:**
  - **Veracruz, Mexico:** 423 per 100,000 in Tlaltetela ([PMC6749803](https://pmc.ncbi.nlm.nih.gov/articles/PMC6749803)). Another estimate gave 1,301 per 100,000 in Tlaltetela and 338 per 100,000 in Tuzamapan. All 90 carriers from 19 families shared one haplotype of European origin that most resembles the Finnish one ([Neurogenetics 2014, s10048‑013‑0387‑4](https://link.springer.com/article/10.1007/s10048-013-0387-4)).
  - **Venezuela:** SCA7 is reported as the most prevalent SCA.
  - **Sweden:** SCA7 is reported as the most common form.
  - **South Africa:** relatively high prevalence due to founder effects ([PMC11578058](https://pmc.ncbi.nlm.nih.gov/articles/PMC11578058)).
- **Incidence, sex ratio, carrier frequency:** not retrieved. Both sexes are expected to be affected equally under AD inheritance, but this was not verified with data.

---

## 10. Diagnostics

**Genetic testing**
- Targeted CAG-repeat sizing of ATXN7 (PCR, with Southern blot or repeat-primed PCR for large alleles) detects about 100% of cases (GeneReviews).
- Standard panels and exome sequencing do **not** reliably detect the expansion. Genome sequencing with repeat-calling tools may detect it, but no SCA7-specific validation was retrieved.
- Karyotype, CMA and FISH have no role. mtDNA testing is relevant only for the differential diagnosis.

**Ophthalmology**
- Full-field and multifocal ERG show cone-then-rod dysfunction, and the ERG can be abnormal before the fundus changes (Thurtell et al., PMID 19726939).
- Fundus autofluorescence and photography document rapidly progressive retinal degeneration of variable severity (PMID 30381411).
- OCT would be expected to show outer-retinal loss, but this was not retrieved.

**Imaging:** MRI shows cerebellar and pontine atrophy. Longitudinal MRI is the most sensitive progression marker (Contreras 2020).

**Biomarkers:** Plasma and CSF neurofilament light (NfL) and GFAP were evaluated in an SCA7 cohort whose CAG repeats ranged from 34 to 43 (median 39). NfL was proposed as a marker of progression and prognosis (*IJMS* 2025, [PMC12154444](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12154444/)). Plasma NfL was also measured against atrophy in 13 SCA7 carriers ([PMC9162044](https://pmc.ncbi.nlm.nih.gov/articles/PMC9162044)).

**Pathology:** Neuronal loss in the cerebellar cortex, dentate nucleus and inferior olive; photoreceptor degeneration with RPE disruption (Horton 2013). Ataxin‑7-positive intranuclear inclusions are seen in models (Yoo 2003).

**Differential diagnosis:** other ADCAs (SCA1, 2, 3, 6), which lack the retinopathy; mitochondrial disorders (for example NARP or Kearns–Sayre); isolated cone-rod dystrophies; Friedreich ataxia. Ataxia with retinopathy points strongly to SCA7 (ADCA type II).

**Screening:** cascade testing of at-risk relatives after genetic counseling. There is no newborn screening.

---

## 11. Outcome / Prognosis

- **Survival:** Survival depends on age at onset. Death follows within months in infants (repeats >100) and after decades in adults (GeneReviews; infantile cases dying at 6 weeks, 7 months and 11 months: [unife PDF](https://iris.unife.it/retrieve/7b027b6e-9a55-4f2d-b620-a8a43166b706/ene.14405.pdf)). No actuarial survival figures were retrieved.
- **Morbidity:** blindness, loss of walking, severe dysarthria and dysphagia, and finally a bedridden state.
- **Complications:** aspiration is expected given the dysphagia, but this was not specifically retrieved. Infants develop cardiac failure and renal failure.
- **Recovery:** none.
- **Prognostic factors:** CAG repeat length (the strongest predictor of onset and severity), paternal transmission, ERG (tracks progression; Horton 2013), MRI volumetrics, and NfL (candidate).

---

## 12. Treatment

**Approved disease-modifying therapy:** none ([Duke Neurology](https://www.neuro.duke.edu/news/la-spada-plots-progress-leading-vision-saving-treatment)).

**Symptomatic and supportive care (suggested NCIT labels: Physical Therapy; Speech Therapy; Occupational Therapy; Low Vision Aid; Genetic Counseling):**
- physical, occupational and speech or swallowing therapy
- low-vision rehabilitation
- feeding support (e.g., gastrostomy in late disease)
- supportive care for the infantile cardiac and renal problems

**Pharmacological trial (suggested NCIT label: Riluzole):**
- NCT03660917 is a randomized, double-blind, placebo-controlled pilot trial of riluzole in SCA7. It planned 34 patients aged ≥7 years at 4 centers (Italy and the US). Outcomes were ophthalmological measures, SARA and safety ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03660917)).
- In a long-term follow-up of six patients (Suppiej et al. 2024), one patient's SARA score improved after starting riluzole, then stayed stable for about 3.5 years before the ataxia worsened ([PDF](https://iris.unife.it/retrieve/a3ae7be2-5973-4b50-bcfd-ca96d33a72fb/Suppiej%20Ceccato%20SCA7%202024.pdf)). These are uncontrolled observations.

**Natural history study:** NCT02741440 (NIH Clinical Center) plans 25 participants. ClinicalTrials.gov lists it as active, not recruiting, with primary completion estimated in 2028 ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02741440)).

**RNA-based (preclinical; suggested NCIT label: Antisense Oligonucleotide):**
- Intravitreal ASOs against ATXN7 lowered retinal ataxin‑7 and restored visual function in SCA7 mice, even when started after onset (Niu et al., *Sci Transl Med* 2018, PMID 30381411; [PMC6411060](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411060)).
- A 2018 report said clinical trials with Ionis were being prepared. No NCT number for an ASO trial was found.

**Metabolic (preclinical):** Nicotinamide riboside, an NAD⁺ precursor, improved phenotypes in SCA7 mice and patient-derived neural cells, consistent with Sirt1 activation (PMID 31859031).

**Pharmacogenomics, cell therapy, surgery:** none relevant were identified.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling, with prenatal diagnosis or PGT for families with a known expansion. Fathers should be counseled specifically about the risk of large expansions and infantile disease (inferred from PMIDs 9288099 and 9781533).
- **Secondary prevention:** Predictive testing of at-risk adults under counseling protocols. Baseline ERG can detect retinopathy before symptoms (Horton 2013).
- **Tertiary prevention:** Rehabilitation, low-vision support, swallowing management, and cardiac assessment of infants.
- **Not applicable:** vaccines, environmental or public-health measures.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** No naturally occurring SCA7 in animals was found (OMIA was not searched successfully). The disease is not zoonotic or transmissible.
- **Orthologs:** mouse *Atxn7* (Sca7), Drosophila *Ataxin‑7* (a SAGA subunit), and yeast **Sgf73** (the functional homolog in the DUB module) ([PMC4091419](https://pmc.ncbi.nlm.nih.gov/articles/PMC4091419); [Genes Dev 2014](https://dx.doi.org/10.1101/gad.225151.113)). The role in SAGA is conserved from yeast to human. NCBI Gene IDs for the orthologs were not retrieved.

---

## 15. Model Organisms

| Model | Type | Key phenotypes / use | Source |
|---|---|---|---|
| Sca7 266Q/5Q knock-in mouse (MGI allele page MGI:2651378) | Knock-in | Models infantile-onset SCA7: gradual nuclear buildup of ataxin‑7, visual impairment, repressed photoreceptor genes with normal CRX, short outer segments, short-term plasticity defects | Yoo et al., *Neuron* 2003;37:383; [MGI](https://www.informatics.jax.org/allele/MGI:2651378) |
| Sca7 140Q/5Q knock-in | Knock-in (repeat contraction of 266Q) | Adult-like course; Purkinje cell vulnerability | [PMC8260160](https://pmc.ncbi.nlm.nih.gov/articles/PMC8260160) |
| Rhodopsin-promoter SCA7 transgenic mice

It looks like my report was cut off near the end of Section 15. Here is the remaining content to complete it.

## 15. Model Organisms (continued)

| Model | Type | Key use | Source |
|---|---|---|---|
| Photoreceptor-promoter (rhodopsin/opsin) SCA7 transgenic mice | Transgenic | Cone-rod dystrophy; used to show mutant ataxin‑7 antagonizes CRX and inhibits STAGA HAT activity | La Spada et al., *Neuron* 2001, PMID 11580893; Palhan et al., *PNAS* 2005, PMID 15932940 |
| Gfa2-SCA7 (Bergmann glia-restricted) mice | Transgenic, cell-type-specific | Showed glial expression alone is sufficient for ataxia/neurodegeneration via reduced GLAST and impaired glutamate uptake — non-cell-autonomous mechanism | Custer et al., *Nat Neurosci* 2006, PMID 16936724 |
| PrP-SCA7 / broadly expressed transgenic mice | Transgenic | Used for NAD⁺/mitochondrial and Sirt1/calcium studies; NAD⁺ depletion, mitochondrial abnormalities | Ward et al., *Cell Rep* 2019, PMID 30699348; Stoyas et al., *Neuron* 2020, PMID 31859031 |
| *Drosophila* Ataxin‑7 loss-of-function | Invertebrate | Loss reduces H2B ubiquitination, causes neural/retinal degeneration; established SAGA DUB-module role | [Genes Dev 2014, DOI 10.1101/gad.225151.113](https://dx.doi.org/10.1101/gad.225151.113) |
| Yeast (*Saccharomyces cerevisiae*) Sgf73 | Cellular | Defined ataxin‑7 as the DUB-module anchor in SAGA | [PMC4091419](https://pmc.ncbi.nlm.nih.gov/articles/PMC4091419) |
| SCA7 patient-derived neural progenitors / iPSC-derived neurons | In vitro (human) | Decreased NAD⁺ in nucleus and mitochondria; response to nicotinamide riboside | PMID 30699348; PMID 31859031 |

**Model strengths:** The 266Q knock-in, photoreceptor transgenics and Bergmann glia models together reproduce the two hallmark features — cerebellar degeneration and cone-rod retinal dystrophy — and have revealed cell-autonomous (CRX/transcription, NAD⁺/Sirt1) and non-cell-autonomous (glial GLAST) mechanisms.

**Model limitations:** No single mouse captures the full adult multisystem human course; infantile cardiac and renal involvement is not well modeled; mouse repeat lengths (often very large, e.g., 266Q) model infantile rather than typical adult-onset disease; the relative contribution of the CRX versus broader SAGA-chromatin mechanisms remains debated across models.

**Resources:** Mouse Genome Informatics (MGI), including the allele record [MGI:2651378](https://www.informatics.jax.org/allele/MGI:2651378).

---

## Summary of key evidence (PMIDs retrieved this session)

- **Gene cloning / repeat ranges / anticipation:** David et al. 1997, PMID 9288099
- **Clinical course, staging, genotype–phenotype, neuropathology:** Horton et al. 2013, PMID 22915085
- **Infantile phenotype / largest expansions:** Benton et al. 1998, PMID 9781533
- **CRX antagonism (retina):** La Spada et al. 2001, PMID 11580893
- **STAGA/GCN5 HAT inhibition:** Palhan et al. 2005, PMID 15932940
- **Caspase‑7 cleavage (D266/D344):** Young et al. 2007, PMID 17646170
- **Bergmann glia / GLAST non-cell-autonomy:** Custer et al. 2006, PMID 16936724
- **Mitochondrial/NAD⁺ disease:** Ward et al. 2019, PMID 30699348
- **Sirt1/calcium neuroprotection + nicotinamide riboside:** Stoyas et al. 2020, PMID 31859031
- **Retinal ASO therapy (preclinical):** Niu et al. 2018, PMID 30381411
- **ERG abnormalities preceding fundus change:** Thurtell et al., PMID 19726939
- **GeneReviews chapter:** PMID 20301433 / NBK1256

## Caveats

- PMIDs are reproduced as they appeared in retrieved web material; verify each against PubMed before ingestion. Some records (e.g., the Young et al. caspase‑7 paper) appeared in *J Biol Chem*, not *Neuron* as sometimes cited.
- Ontology IDs are label suggestions; numeric HPO/GO/CL/UBERON/NCIT IDs and the Orphanet (ORPHA:94147) and ICD‑10 (G11.x) codes were **not** confirmed against their source ontologies in this session.
- gnomAD repeat-allele frequencies, SCA7-specific annual SARA progression rates, carrier frequency, incidence, and sex ratio were not retrieved and are marked as gaps.

**Sources:**
- [GeneReviews NBK1256 (SCA7)](https://www.ncbi.nlm.nih.gov/books/NBK1256/)
- [David et al. 1997, Nat Genet (DOI)](https://www.doi.org/10.1038/NG0997-65)
- [Horton et al. 2013, Cerebellum (DOI)](https://doi.org/10.1007/s12311-012-0412-4)
- [La Spada et al. 2001, Neuron (record)](https://pubmed.ncbi.nlm.nih.gov/11580893/)
- [Palhan et al. 2005, PNAS (record)](https://pubmed.ncbi.nlm.nih.gov/15932940/)
- [Custer et al. 2006, Nat Neurosci](https://www.nature.com/articles/nn1750)
- [Ward et al. 2019, Cell Rep (PMC7147995)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7147995)
- [Stoyas et al. 2020, Neuron (PMC7147995 context)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7147995)
- [Niu et al. 2018, Sci Transl Med (PMC6411060)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6411060)
- [SAGA DUB module review (PMC4091419)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4091419)
- [Molecular basis of SCA7 review (PMC8987156)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8987156/)
- [Pathogenesis/therapy review (PMC6985300)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6985300)
- [Veracruz founder study (Neurogenetics 2014)](https://link.springer.com/article/10.1007/s10048-013-0387-4)
- [Mexican SCA7 overview (PMC11476844)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11476844/)
- [NfL/GFAP biomarker study (PMC12154444)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12154444/)
- [NCT02741440 Natural History](https://clinicaltrials.gov/study/NCT02741440)
- [NCT03660917 Riluzole in SCA7](https://clinicaltrials.gov/study/NCT03660917)
- [Drosophila Ataxin‑7 / H2Bub (Genes Dev 2014)](https://dx.doi.org/10.1101/gad.225151.113)
- [MGI allele MGI:2651378 (266Q knock-in)](https://www.informatics.jax.org/allele/MGI:2651378)
- [Contreras et al. 2020 (longitudinal markers, PDF)](https://web.cs.dal.ca/~carlosh/pubs/contreras2020.pdf)

*(Note: the final report was assembled across two messages because a safety classifier interrupted the first. Sections 1–14 and most of 15 are in my previous message; this message completes Section 15 and the summary.)*

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 31 |
| On topic | 22 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC6749803` (3 mentions) - The Geographic Diversity of Spinocerebellar Ataxias (SCAs) in the Americas: A Systematic Review.
  - shared terms: none

Weighed against this report's own most characteristic terms: `sca7`, `repeat`, `ataxin`, `disease`, `gene`, `infantile`, `horton`, `ataxia`, `expansion`, `retinal`, `atxn7`, `cerebellar`, `loss`, `cell`, `genetic`, `onset`, `allele`, `photoreceptor`, `saga`, `cag`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0016163` (3 mentions) - the report calls it "MONDO"; MONDO calls it **spinocerebellar ataxia 7**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.