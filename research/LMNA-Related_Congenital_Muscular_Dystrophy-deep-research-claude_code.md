---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:31:51.272554'
end_time: '2026-12-10T04:37:25.789475'
duration_seconds: 334.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LMNA-Related Congenital Muscular Dystrophy
  mondo_id: MONDO:0013178
  category: Mendelian
  causal_genes: LMNA
  omim_id: OMIM:613205
  synonyms: muscular dystrophy, congenital; L-CMD; LMNA congenital muscular dystrophy;
    congenital muscular dystrophy caused by mutation in LMNA; muscular dystrophy Congenital,
    LMNA-related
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
  - claude-opus-5-5
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 1.00570159
  session_id: 9c7ca9dd-0158-4c82-8fcf-a87200b52240
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 110
  retrieval_calls: 107
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 23
  quotes_valid: 23
  relevance_assessed: 21
  on_topic: 19
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 36
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0013178
    reported_labels:
    - congenital muscular dystrophy due to LMNA mutation
    - "no gene\u2013disease validity curation for L-CMD"
    ontology_label: congenital muscular dystrophy due to LMNA mutation
  - term_id: CL:0000057
    reported_labels:
    - fibroblast; the patient-cell model
    ontology_label: fibroblast
  not_configured: 3
  not_configured_terms:
  - ORPHA:157973
  - DOID:0110640
  - MIM:613205
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LMNA-Related Congenital Muscular Dystrophy
- **MONDO ID:** MONDO:0013178 (if available)
- **Causal gene(s):** LMNA
- **OMIM:** OMIM:613205
- **Synonyms:** muscular dystrophy, congenital; L-CMD; LMNA congenital muscular dystrophy; congenital muscular dystrophy caused by mutation in LMNA; muscular dystrophy Congenital, LMNA-related
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LMNA-Related Congenital Muscular Dystrophy** covering all of the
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

Still researching — pulling the remaining primary sources (mouse model, mechanism, Orphanet/ClinGen IDs, ontology terms) before writing.

# LMNA-Related Congenital Muscular Dystrophy (L-CMD): research report

**Scope and interpretation.** This report covers MONDO:0013178 (congenital muscular dystrophy due to LMNA mutation) / OMIM #613205. The causal gene is ***LMNA*** (HGNC:6636, lamin A/C). It does not cover other LMNA disorders, such as autosomal dominant Emery-Dreifuss muscular dystrophy (EDMD2, MONDO:0021569), LGMD1B, dilated cardiomyopathy 1A, lipodystrophy or progeroid syndromes, except where they bear on how L-CMD is defined.

**How the sources were checked**
- **PubMed:** blocked automated access (browser-check page), as did Orphanet's site. Abstract text therefore came from the Europe PMC REST API.
- **Exact quotes:** quotes in quotation marks marked *[EPMC]* were copied verbatim from Europe PMC abstract records.
- **Paraphrases:** statements marked *[search summary]* come from search-engine summaries of abstracts. They are paraphrases and still need checking against the primary text before any are used as YAML `snippet`s.
- **Ontology terms:** CURIEs were resolved through the EBI OLS4 API in this session.

---

## 1. Disease information

**Overview.** Quijano-Roy et al. (2008) first described L-CMD as a distinct congenital muscular dystrophy: "To describe a new entity of congenital muscular dystrophies caused by de novo LMNA mutations." It is caused by heterozygous, usually de novo, *LMNA* variants. Onset is in the first year of life, and the hallmark is weakness of the axial and neck muscles. The phenotype runs from a severe form in which the child never achieves motor milestones, to a "dropped-head" form, to an overlap with early-onset EDMD (Quijano-Roy et al., Ann Neurol 2008, **PMID 18551513** [EPMC]; https://pubmed.ncbi.nlm.nih.gov/18551513/).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0013178 (congenital muscular dystrophy due to LMNA mutation) | OLS4 lookup |
| OMIM | #613205 MUSCULAR DYSTROPHY, CONGENITAL, LMNA-RELATED | OMIM mirror, from search |
| Orphanet | ORPHA:157973 | MedGen cross-reference (https://www.ncbi.nlm.nih.gov/medgen/C2750785). The Orphanet page itself was not retrieved. |
| MedGen/UMLS | C2750785 | MedGen |
| Disease Ontology | DOID:0110640 | MGeND record (https://mgend.ncgm.go.jp/disease/info/DOID:0110640) |
| ICD-10 / ICD-11 / MeSH | **Not retrieved.** Orphanet was blocked by a bot check, so I am not giving codes. | — |

**Synonyms** (MedGen and MedlinePlus, from search results): L-CMD; MDCL; LMNA-related congenital muscular dystrophy; LMNA congenital muscular dystrophy; congenital muscular dystrophy due to LMNA mutation.

**Type of data.** All the information here is aggregated disease-level data: case series, one international retrospective natural-history study, and curated databases. None of it comes from EHR-level data.

---

## 2. Etiology

- **Causal factor (genetic):** heterozygous *LMNA* variants, mostly de novo. In the founding series, "The 15 patients presented with muscle weakness in the first year of life, and all had de novo heterozygous LMNA mutations" (PMID 18551513 [EPMC]).
- **Genetic risk and severity factors:** *LMNA* p.Arg249Trp (c.745C>T) is the most common variant. In the natural-history study it was associated with more severe disease: "Genotype-phenotype analysis showed that the most common mutation, p.Arg249Trp (20%)" (Ben Yaou et al., Brain Commun 2021, **PMID 34240052** [EPMC]; the rest of that sentence, about severity, is from the *[search summary]*).
- **Variable expressivity of one variant:** Mercuri et al. (2004) described five patients with the same exon 6 missense variant whose disease ranged from congenital onset to classic EDMD: "All 5 individuals had muscle involvement, but the onset, severity, distribution of muscle weakness…" (Arch Neurol, **PMID 15148145** [EPMC]). This is evidence for a continuum.
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported. I found no data on modifier genes or protective alleles.

---

## 3. Phenotypes

The HP terms below were verified through OLS4. Frequencies are given only where a retrieved source supports them.

| Phenotype | HP term | Onset / course | Frequency and evidence |
|---|---|---|---|
| Hypotonia at birth or in infancy (floppy infant) | HP:0001290 (Generalized hypotonia) | Neonatal/infantile | All 15 patients in the Polish series: "In all these patients floppy infant syndrome was the first manifestation of the disease" (Jędrzejowska et al., EJPN 2021, **PMID 33940562** [EPMC]) |
| Neck weakness / dropped head | HP:0000467 (Neck muscle weakness); HP:0032988 (Persistent head lag) | Infancy, sometimes after sitting or walking has been gained | Most of the 2008 series *[search summary of PMID 18551513]* |
| Axial weakness | HP:0003327 (Axial muscle weakness) | Infantile | Core feature (PMID 18551513; MedGen/Orphanet summary) |
| Proximal upper-limb weakness | HP:0008997 (Proximal upper limb muscle weakness) | Infantile | Orphanet summary via MedGen *[search summary]* |
| Delayed or absent motor milestones | HP:0002194 (Delayed gross motor development) | Infantile | Severe subgroup never gains head control (Murofushi et al. 2022, **PMID 35729056** [EPMC]: "did not achieve head control and experienced facial muscle weakness") |
| Loss of ambulation | HP:0002505 (Loss of ambulation) | Childhood | 66.9% walked independently, and 85% of those lost walking (PMID 34240052 [EPMC]); "Progression of muscle weakness is fast, leading to early immobilization" (PMID 33940562 [EPMC]) |
| Rigid spine | HP:0003306 (Spinal rigidity) | Childhood | Orphanet summary *[search summary]* |
| Hyperlordosis / scoliosis | HP:0003307 (Hyperlordosis); HP:0002650 (Scoliosis) | Childhood | Orthopaedic involvement noted in PMID 34240052 *[search summary]*. No frequency retrieved. |
| Joint contractures, including ankles/Achilles tendons | HP:0034392 (Joint contracture); HP:0001771 (Achilles tendon contracture) | Childhood | Orphanet summary *[search summary]*. No frequency retrieved. |
| Restrictive respiratory failure / nocturnal hypoventilation | HP:0002091 (Restrictive ventilatory defect); HP:0002093 (Respiratory insufficiency); HP:0002877 (Nocturnal hypoventilation) | First decade | Respiratory interventions mostly in the first decade (PMID 34240052 *[search summary]*) |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | Infancy and first decade | GI interventions mostly in the first decade (PMID 34240052 *[search summary]*) |
| Raised CK | HP:0003236 (Elevated circulating creatine kinase activity) | — | "Serum creatine kinase may be high (~1000IU/l)" (PMID 33940562 [EPMC]) |
| Arrhythmias | HP:0011675 (Arrhythmia); HP:0001678 (Atrioventricular block); HP:0005110 (Atrial fibrillation); HP:0004756 (Ventricular tachycardia) | Later childhood | "Cardiac arrhythmias were observed in four of the oldest patients but were symptomatic only in one" (PMID 18551513 [EPMC]); 20% malignant arrhythmias in a mixed pediatric LMNA cohort (PMID 36968203) |
| Dilated cardiomyopathy | HP:0001644 (Dilated cardiomyopathy) | Later childhood | DCM at 7 years in the severe case (PMID 35729056 [EPMC]) |
| Sudden cardiac death | HP:0001645 (Sudden cardiac death) | Childhood | "he died suddenly at 9 years" (PMID 35729056 [EPMC]); deaths in MZ twins (PMID 38892025) |
| Dystrophic biopsy | HP:0003560 (Muscular dystrophy); HP:0003557 (Increased variability in muscle fiber diameter) | — | Implied by classification as a CMD. I did not retrieve histological detail. |
| Ischemic stroke (rare, likely cardioembolic) | No HP term looked up | 7 years | Single case (PMID 35729056 [EPMC]). The cardioembolic cause is my inference. |

**Quality of life.** I retrieved no EQ-5D, SF-36 or PROMIS data specific to L-CMD.

---

## 4. Genetic and molecular information

- **Gene:** *LMNA* (HGNC:6636), on chromosome 1q22 (Disease Ontology definition via MGeND). It encodes lamins A and C, which are type V intermediate filaments of the nuclear lamina.
- **Variant spectrum:** mostly heterozygous de novo missense variants and in-frame deletions. Examples:
  - p.Lys32del (ΔK32): modelled in mouse (PMID 22090424).
  - p.Arg249Trp (c.745C>T): the most common, at 20% (PMID 34240052).
  - p.Asn39His (c.115A>C): "A novel heterozygous missense mutation, c.115A>C (p.Asn39His)" in a Japanese patient (Ishiyama et al., Hum Genome Var 2018, **PMID 30083363** [EPMC]).
  - p.Glu358Lys (c.1072G>A): "A de novo missense c.1072G>A (p.E358K) variant was detected in the LMNA gene by trio-WES" (Tang et al. 2021, **PMID 34487530** [EPMC]).
- **Functional class:** dominant-negative or assembly defects rather than haploinsufficiency (inferred from the model data in §6). Supporting evidence:
  - Bertrand et al. (2020) report "increased nucleoplasmic Lamin A/C in L-CMD patient fibroblasts and mouse myoblasts" (Cells, **PMID 32244403** [EPMC]).
  - Harvey et al. (2026) propose that "wild-type Lamin A/C may recruit p.R249W Lamin A/C to the nuclear membrane" (**PMID 42505384** [EPMC]).
- **ClinGen (structured database):** there is **no gene–disease validity curation for L-CMD** (MONDO:0013178). The ClinGen *LMNA* page (https://search.clinicalgenome.org/kb/genes/HGNC:6636, retrieved this session) lists:
  - DCM 1A: Definitive.
  - Lipodystrophy: Definitive.
  - ARVC: Limited.
  - The DCM curation lists MIM:613205 among its **excluded** phenotypes. That is an explicit split decision.
  - The page also shows a haploinsufficiency score of 3. That applies to the gene's cardiac phenotype, not to L-CMD.
- **ClinVar variant classifications, gnomAD allele frequencies:** not retrieved. Because the variants are mostly de novo dominant, carrier frequency does not apply.
- **Somatic vs germline:** germline. Parental somatic or gonadal mosaicism is a counselling issue, but I retrieved no L-CMD-specific mosaicism data.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported or retrieved.

---

## 5. Environmental information

None known. No toxin, lifestyle or infectious factors are reported, so this section does not apply.

---

## 6. Mechanism and pathophysiology

**Causal chain** (evidence type in brackets):

1. A heterozygous *LMNA* missense or in-frame variant (e.g., ΔK32, R249W) produces a mutant lamin A/C that **leads to** defective lamin assembly at the nuclear lamina. Mutant protein stays in nucleoplasmic foci instead of moving to the nuclear rim (PMID 22090424, PMID 32244403) [mouse, patient cells].
2. The assembly defect **results in** loss of nuclear lamina integrity and abnormal nuclear shape: "Abnormal nuclear morphology indicates loss of nuclear lamina integrity as a common feature of L-CMD" (Storey et al., NMD 2024, **PMID 38554696** [EPMC]) [human myoblasts/myotubes].
3. The weakened lamina **leads to** defective nuclear mechanosensing in muscle precursors (CL:0000056 myoblast; CL:0000594 skeletal muscle satellite cell). Mutant myoblasts "did not align along the gel axis," with "enhanced activation of the yes-associated protein (YAP) signaling pathway" (Bertrand et al., J Cell Sci 2014, **PMID 24806962** [EPMC]) [in vitro].
   - 3a. The underlying mechanism is greater YAP nuclear import: "L-CMD mutations increased YAP nuclear localization via an increased nuclear import" (Owens et al., Cells 2020, **PMID 32231000** [EPMC]) [in vitro].
4. The mechanosensing and transcriptional changes **result in** delayed striated-muscle maturation. Lmna^ΔK32/ΔK32 mice show "striated muscle maturation delay and metabolic defects" (PMID 22090424 [EPMC]) [mouse].
   - **Metabolic branch:** ΔK32 lamin altered SREBP-1 activity in liver and during adipocyte differentiation, leading to reduced fat and hypoglycaemia in the mouse *[search summary of PMID 22090424]*. Its relevance to patients is unproven; the authors say patients "should be investigated for putative metabolic disorders."
5. Impaired muscle development and maintenance **leads to** congenital or infantile axial and neck weakness. This then progresses to loss of ambulation, rigid spine and contractures, and restrictive respiratory failure (PMID 34240052) [human]. The link from step 4 to step 5 is inferred, not directly demonstrated.
6. **Cardiac branch:** lamina dysfunction in cardiomyocytes (CL:0000746 cardiac muscle cell) **leads to** conduction disease, arrhythmias and DCM, followed by sudden death (PMID 36968203, PMID 35729056) [human]. The cardiomyocyte mechanism is extrapolated from wider LMNA biology; I did not retrieve an L-CMD-specific cardiac mechanism paper.

**Supporting detail**
- **Proteomics:** "124 and 228 differentially abundant proteins were detected in L-CMD myoblasts and myotubes, respectively". Emerin mislocalisation "was restricted to R249W cells" (PMID 38554696 [EPMC]).
- **GO terms:** GO:0005652 (nuclear lamina); GO:0005635 (nuclear envelope); GO:0005882 (intermediate filament); GO:0006998 (nuclear envelope organization); GO:0071260 (cellular response to mechanical stimulus); GO:0035329 (hippo signaling); GO:0042692 (muscle cell differentiation); GO:0007519 (skeletal muscle tissue development).
- **CL terms:** CL:0008002 (skeletal muscle fiber); CL:0000594 (skeletal muscle satellite cell); CL:0000056 (myoblast); CL:0000746 (cardiac muscle cell); CL:0000057 (fibroblast; the patient-cell model).
- **Immune, transcriptomic (GEO), single-cell and spatial data:** none retrieved.

---

## 7. Anatomical structures

- **Primary:**
  - UBERON:0001134 (skeletal muscle tissue)
  - UBERON:0013700 (axial musculature)
  - UBERON:0002377 (muscle of neck)
- **Secondary:**
  - UBERON:0001103 (diaphragm), through respiratory failure; diaphragm involvement is inferred.
  - UBERON:0000948 (heart).
  - Spine and joints. I did not find a UBERON term for "spinal column" through OLS.
- **Subcellular:** nuclear lamina and nuclear envelope (the GO terms in §6).
- **Laterality:** bilateral and symmetric. This is inferred; I did not find a source stating it.

---

## 8. Temporal development

- **Onset:** congenital or infantile. HP:0003577 (Congenital onset) applies to the severe form and HP:0003593 (Infantile onset) to the dropped-head form. "Muscle weakness in the first year of life" (PMID 18551513). The natural-history study's median onset of 0.9 years in 151 patients is from the *[search summary of PMID 34240052]*.
- **Sequence of involvement:** motor first, then respiratory, orthopaedic, cardiac and gastrointestinal. Abstract fragment: "confirms the progressive nature of the disorder, initially involving motor symptoms" (PMID 34240052; snippet). Respiratory and GI interventions mostly fall in the first decade, and cardiac interventions come later. Ages at gaining and losing ambulation are associated with the ages of the first respiratory intervention and first cardiac symptoms *[search summary]*.
- **Course:** progressive and lifelong. No remission occurs.
- **Critical periods:**
  - Respiratory surveillance through the first decade.
  - Arrhythmia surveillance from early childhood, even before DCM appears. Cesar et al. report that life-threatening arrhythmias without DCM appear earlier in L-CMD *[search summary of PMID 36968203]*.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Almost all cases are de novo (PMID 18551513).
- **Penetrance:** presumed high for de novo L-CMD variants. I retrieved no formal estimate.
- **Expressivity:** variable, including within a single variant (PMID 15148145).
- **Anticipation, founder effects, role of consanguinity:** none reported.
- **Prevalence:** no population figure retrieved. A GHR/MedlinePlus summary says roughly 50 affected individuals had been described at the time it was written *[search summary; secondary source, probably outdated]*. The 2021 natural-history study alone included 151 patients.
- **Geography:** cohorts span Europe, the Americas, Japan, China and Poland (PMIDs 34240052, 30083363, 34487530, 33940562). No regional enrichment has been reported.
- **Sex ratio:** not retrieved.

---

## 10. Diagnostics

- **Laboratory:** CK is moderately raised (~1000 IU/L; PMID 33940562).
- **Muscle biopsy:** dystrophic. Histological specifics were not retrieved.
- **Muscle MRI:** I did not retrieve an L-CMD imaging paper, so I am not describing a pattern.
- **Cardiac work-up:** ECG, echocardiography and electrophysiology study, with an implantable loop recorder for long-term monitoring. This is the protocol used in the 28-child cohort of Cesar et al. (Front Cell Dev Biol 2023, **PMID 36968203**). The authors write: "No consensus exists on cardiovascular management in pediatric laminopathies" [EPMC].
- **Genetic testing:**
  - Single-gene *LMNA* sequencing, a neuromuscular/CMD panel, or trio exome sequencing (trio-WES established de novo status in PMID 34487530).
  - Parental testing supports pathogenicity (ACMG PS2).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis (from general knowledge; not retrieved in this session):**
  - SELENON-related myopathy and other rigid-spine myopathies.
  - Collagen VI-related dystrophy.
  - Dystroglycanopathies and LAMA2-related muscular dystrophy.
  - SMA.
  - Early-onset EDMD (EMD, FHL1).
  
  The overlap with early-onset EDMD2 is a lump/split boundary. MONDO and OMIM keep L-CMD separate, but the clinical data describe a continuum (PMIDs 15148145, 32244403).
- **Screening:** no newborn screening. Cascade testing applies to parents (for mosaicism) and to offspring of affected adults.

---

## 11. Outcome and prognosis

- **Mortality:** deaths in childhood are driven by respiratory failure and by arrhythmia leading to sudden death (PMIDs 35729056 and 38892025). Age at death was significantly lower in patients who never walked independently *[search summary of PMID 34240052]*. I retrieved no survival curves.
- **Prognostic factors:**
  - Never achieving independent ambulation.
  - The p.Arg249Trp genotype (PMID 34240052).
  - In the mixed pediatric LMNA cohort, early-onset EDMD was associated with DCM: "Patients diagnosed with early-onset EDMD are at higher risk of DCM" (PMID 36968203 [EPMC]).
- **Morbidity:** loss of ambulation in 85% of those who walked, plus ventilator dependence and orthopaedic deformity.

---

## 12. Treatment

No disease-modifying therapy is approved. Care is supportive:

- **Respiratory:** NCIT:C171457 (Non-Invasive Mechanical Ventilation) for restrictive failure and nocturnal hypoventilation.
- **Cardiac:**
  - NCIT:C93238 (Implantable Cardioverter-Defibrillator). Five children in the Cesar cohort received ICDs, four of whom also had DCM *[search summary of PMID 36968203]*.
  - Twin case report: "Children face a heightened risk of malignant arrhythmias" (Martínez Olorón et al., IJMS 2024, **PMID 38892025** [EPMC]).
- **Orthopaedic:** NCIT:C157986 (Spinal Fusion) for scoliosis; no L-CMD outcome data were retrieved.
- **Rehabilitation:** NCIT:C15302 (Physical Therapy). Evidence is a single case report: "early, continuous, and systematic motor rehabilitation training proved to be conducive to the development of motor function in this L-CMD child" (Liu et al. 2026, **PMID 42444234** [EPMC]).
- **Nutrition:** GI/feeding interventions are needed in the first decade (PMID 34240052).
- **Experimental (preclinical only):**
  - CRISPR targeting of c.745C>T in R249W mice "resulting in a significant 24.3% extension of their median survival" (Gómez-Domínguez et al., Mol Ther Adv 2026, **PMID 42460417** [EPMC]).
  - Adenine base editing of R249W: a bioRxiv **preprint** (Europe PMC PPR1292006). Not peer-reviewed.
- **Trials:** no L-CMD-specific interventional trial was found. Related records:
  - NCT03439514: ARRY-371797 for LMNA-related DCM in adults. Terminated for futility; not L-CMD.
  - NCT03058185: French laminopathy observatory (observational; status taken from a summary, not read verbatim).
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** not applicable, because the variants are de novo.
- **Reproductive and genetic counselling:**
  - NCIT:C15240 (Genetic Counseling).
  - The recurrence risk for unaffected parents is low but above zero because of possible germline mosaicism. This is general principle; I retrieved no L-CMD mosaicism data.
  - Affected individuals have a 50% transmission risk.
  - Prenatal testing and PGT are possible once the variant is known.
- **Tertiary prevention:**
  - Early, serial cardiac rhythm surveillance; loop recorder; low threshold for ICD (PMIDs 36968203, 38892025).
  - Respiratory monitoring.
  - Screening for metabolic disorders, suggested by the mouse data only (PMID 22090424).
  - There is no consensus pediatric guideline: "Specific clinical guidelines for children are needed to prevent sudden death" (PMID 36968203 [EPMC]).

---

## 14. Other species

No naturally occurring L-CMD equivalent was retrieved. OMIA was not searched successfully. The human disease is NCBITaxon:9606 (Homo sapiens).

---

## 15. Model organisms

| Model | Recapitulation | Source |
|---|---|---|
| **Lmna^ΔK32 knock-in mouse** (NCBITaxon:10090 Mus musculus) | Homozygotes have delayed muscle maturation, metabolic defects (reduced fat, hypoglycaemia) and early death. Mutant lamin stays in nucleoplasmic foci. **Limitation:** the phenotype is in homozygotes, whereas the human disease is heterozygous. | PMID 22090424 |
| **Lmna R249W mouse** | Homozygous mice have shortened survival, which CRISPR editing partly rescued | PMID 42460417 |
| **Immortalised patient myoblasts** | Nuclear deformity, YAP mechanosensing defects, proteomic changes | PMIDs 24806962, 32231000, 38554696 |
| **Patient fibroblasts** | Nuclear deformity; lamin A/C enriched at the nuclear ends (R249W) | PMIDs 42505384, 32244403 |
| **iPSC-derived models** | Humanised, tissue-specific modelling. The authors write: "L-CMD research is hindered by a lack of humanized, tissue-specific models that accurately recapitulate disease phenotypes." | Moore et al., Mol Ther 2026, **PMID 42619265** [EPMC] |

The MGI/IMSR allele IDs for these mice were not retrieved.

---

## Not retrieved
- ICD-10/11 and MeSH codes, and Orphanet prevalence and onset classes (Orphanet blocked automated access).
- ClinVar and gnomAD variant-level data, OMIA, and GEO/omics datasets.
- Verbatim abstract text for the *[search summary]* statements, notably the 151-patient cohort size, median onset of 0.9 years, and the R249W severity association in PMID 34240052.

**Curation note:** ClinGen has no validity assertion for *LMNA* and L-CMD, and its DCM curation explicitly excludes MIM:613205. There is therefore no CGGV identifier to cite for this disease, and the gene–disease link rests on primary literature (PMID 18551513).

---

## Sources
- Quijano-Roy 2008, PMID 18551513 — https://pubmed.ncbi.nlm.nih.gov/18551513/
- Bertrand 2012, PMID 22090424 — https://fis.uke.de/portal/en/publications/delk32lamin-ac-has-abnormal-location-and-induces-incomplete-tissue-maturation-and-severe-metabolic-defects-leading-to-premature-death(98408c81-c517-440b-934e-9f20343a4808).html
- Ben Yaou 2021, PMID 34240052 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8260964/
- Cesar 2023, PMID 36968203 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10036759/
- Martínez Olorón 2024, PMID 38892025 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11171958/
- Bertrand 2014, PMID 24806962 — https://www.hal.inserm.fr/inserm-02426468
- Owens 2020, PMID 32231000; Bertrand 2020, PMID 32244403; Storey 2024, PMID 38554696; Murofushi 2022, PMID 35729056; Jędrzejowska 2021, PMID 33940562; Ishiyama 2018, PMID 30083363; Tang 2021, PMID 34487530; Mercuri 2004, PMID 15148145; Gómez-Domínguez 2026, PMID 42460417; Harvey 2026, PMID 42505384; Moore 2026, PMID 42619265; Liu 2026, PMID 42444234 — all via the Europe PMC REST API (https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- MedGen C2750785 — https://www.ncbi.nlm.nih.gov/medgen/C2750785
- MedlinePlus — https://medlineplus.gov/genetics/condition/lmna-related-congenital-muscular-dystrophy
- ClinGen LMNA — https://search.clinicalgenome.org/kb/genes/HGNC:6636
- ClinicalTrials.gov API v2 — https://clinicaltrials.gov/api/v2/studies
- EBI OLS4 — https://www.ebi.ac.uk/ols4/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 23 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 21 |
| On topic | 19 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 38 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013178` (3 mentions) - the report calls it "congenital muscular dystrophy due to LMNA mutation", "no gene–disease validity curation for L-CMD"; MONDO calls it **congenital muscular dystrophy due to LMNA mutation**
- `CL:0000057` (1 mention) - the report calls it "fibroblast; the patient-cell model"; CL calls it **fibroblast**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0013178` - called "congenital muscular dystrophy due to LMNA mutation", "no gene–disease validity curation for L-CMD"
- `HGNC:6636` - called "LMNA", "Gene:** *LMNA"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:157973` (1 mention), reported as "Orphanet"
- `DOID:0110640` (3 mentions), reported as "Disease Ontology"
- `MIM:613205` (2 mentions)