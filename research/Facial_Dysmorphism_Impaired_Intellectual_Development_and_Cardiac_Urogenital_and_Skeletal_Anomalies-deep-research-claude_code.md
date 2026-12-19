---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T19:31:15.862178'
end_time: '2026-12-05T19:34:57.088568'
duration_seconds: 221.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Facial Dysmorphism, Impaired Intellectual Development, and Cardiac,
    Urogenital, and Skeletal Anomalies
  mondo_id: MONDO:0978296
  category: Mendelian
  causal_genes: LSM1
  omim_id: OMIM:621193
  synonyms: not recorded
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
  web_search_requests: 10
  num_turns: 17
  total_cost_usd: 0.9730309349999999
  session_id: 980580e7-85be-402c-b8e8-8d93c4808523
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 28
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:31010896
  - PMID:36100156
  relevance_assessed: 9
  on_topic: 6
  off_topic: 1
  off_topic_references:
  - PMID:41850747
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 22
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0978296
    reported_labels:
    - MONDO
    ontology_label: FICUS syndrome
  - term_id: HP:0001999
    reported_labels:
    - Abnormal facial shape (general dysmorphism; GestaltMatcher analysis was used
      in the 2025 cohort)
    ontology_label: Abnormal facial shape
  - term_id: UBERON:0000955
    reported_labels:
    - Body systems:** nervous system and brain
    ontology_label: brain
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Facial Dysmorphism, Impaired Intellectual Development, and Cardiac, Urogenital, and Skeletal Anomalies
- **MONDO ID:** MONDO:0978296 (if available)
- **Causal gene(s):** LSM1
- **OMIM:** OMIM:621193
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Facial Dysmorphism, Impaired Intellectual Development, and Cardiac, Urogenital, and Skeletal Anomalies** covering all of the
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

I'm collecting LSM1 sources now. I have both the 2019 and 2025 core papers. Next I'm getting the 2022 missense report and the mouse model data.

# Research report: LSM1-related FICUS syndrome (facial dysmorphism, impaired intellectual development, and cardiac, urogenital and skeletal anomalies)

**Scope:** This report covers the disease with MONDO:0978296 and OMIM:621193, which is caused by biallelic variants in **LSM1** (gene OMIM *607281; NM_014462.3). "FICUS" comes from the initials of the disease name (**F**acial, **I**ntellectual, **C**ardiac, **U**rogenital, **S**keletal).

**Access limits:** PubMed, PMC, OMIM, the CSHL journal site and PanelApp all blocked automated fetching in this session. Every claim below comes from what I could retrieve:
- Europe PMC records for the two key papers;
- search-engine snippets of OMIM, PanelApp, ClinVar Miner, GeneBe, MGI/IMPC and Disease Ontology.

Sections with no retrievable data say so.

**Evidence base:** About 10 affected people from 6 families, described in 3 papers:
- Okur et al. 2019, PMID 31010896;
- Kok Kilic et al. 2022, PMID 36100156;
- Reytan Miron et al. 2025, PMID 40204357.

---

## 1. Disease information

**Overview.** OMIM and the Disease Ontology describe this as an autosomal recessive intellectual developmental disorder. It has dysmorphic facial features and involvement of the heart and blood vessels, urogenital tract, skeleton, gut and eyes, and is caused by biallelic LSM1 variants ([DO DOID:0070793](https://disease-ontology.org/term/DOID:0070793/owl); [MGI OMIM:621193](https://www.informatics.jax.org/disease/OMIM:621193)).

The 2025 cohort paper concludes that its data establish "LSM1, and specifically the c.231+4A>C homozygous variant, as causative for a novel autosomal recessive syndromic neurodevelopmental disorder" (PMID 40204357; [PubMed](https://pubmed.ncbi.nlm.nih.gov/40204357/)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0978296 |
| OMIM (phenotype) | 621193 |
| OMIM (gene) | 607281 (LSM1) ([OMIM](https://omim.org/entry/607281)) |
| Disease Ontology | DOID:0070793 ([DO](https://disease-ontology.org/term/DOID:0070793/owl)) |
| Orphanet | Not found / not retrieved |
| ICD-10 / ICD-11 | No specific code; falls under general syndromic intellectual disability or multiple congenital anomaly codes, such as ICD-10 Q87.8 or F79 (my inference) |
| MeSH | No specific heading |

**Synonyms**
- FICUS syndrome ([GeneCards](https://www.genecards.org/card/LSM1); [MGI](https://www.informatics.jax.org/disease/OMIM:621193))
- Neurodevelopmental disorder, LSM1-related (PanelApp Australia and Genomics England; [PanelApp AU](https://panelapp-aus.org/panels/137/gene/LSM1/))

**Source of the data.** Everything comes from individual patients in published case reports and a small cohort. There are no registry or EHR data.

## 2. Etiology

**Cause.** The disease is caused by germline biallelic (homozygous) LSM1 variants that lead to loss of function. Two variants have been reported:

1. **NM_014462.3:c.231+4A>C**, a non-canonical splice-donor variant in intron 3 (rs775468919).
   - It was first found by whole-genome sequencing in two siblings. Their parents were unrelated and of Ashkenazi Jewish ancestry. The variant "segregated with the phenotype in the family" (Okur et al., *Cold Spring Harb Mol Case Stud* 2019; 5(3):a004101; PMID 31010896; doi:10.1101/mcs.a004101; [PMC6549555](https://pmc.ncbi.nlm.nih.gov/articles/PMC6549555)).
   - The 2025 cohort found it homozygous again in 6 patients from 4 families, 3 of them consanguineous, from Muslim Arab and Ashkenazi Jewish populations. Haplotype analysis showed it is a recurrent **hotspot** variant rather than a single founder allele (PMID 40204357).
2. **c.118A>T, p.Asn40Tyr (N40Y)**, a homozygous missense variant found in two siblings (Kok Kilic G, Işık E, Alpay O, Özkınay F et al., Ege University; *Eur J Med Genet* 2022; 65(11):104610; PMID 36100156; [BVS record](https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-36100156); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1769721222001914)).

**Risk factors**
- **Genetic:** Having both parents carry an LSM1 pathogenic allele. Consanguinity raises the risk (3 of 4 families in the 2025 cohort).
- **Carrier frequency:** c.231+4A>C is found on 0.190% (19/10,022) of Ashkenazi Jewish chromosomes in gnomAD, against about 0.0026% overall (4/152,210 alleles in gnomAD v3 genomes), per GeneBe ([GeneBe rs775468919](https://genebe.net/variant/hg38/rs775468919)). That implies an Ashkenazi carrier frequency of roughly 1 in 260, which is my calculation.
- **Environmental:** None known.

**Protective factors and gene–environment interactions.** None reported.

## 3. Phenotypes

**Sources.**
- **2019 siblings:** The two siblings, aged 6 and 13, had "global developmental delay, multiple congenital anomalies including cardiac, genitourinary, and skeletal systems, and abnormal eye movements" (PMID 31010896). The phenotype list comes from Table 1 of PMC6549555 as summarised by the search engine.
- **ClinVar submission:** A ClinVar submission for LSM1 lists a combined phenotype set ([ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Cryptorchidism%3B%20Triphalangeal%20thumb%3B%20Inguinal%20hernia%3B%20Feeding%20difficulties%3B%20Hemivertebrae%3B%20Constipation%3B%20Oligohydramnios%3B%20Hydroureter%3B%20Abnormal%20facial%20shape%3B%20Penile%20hypospadias%3B%20Strabismus%3B%20Intellectual%20disability%3B%20Generalized%20hypotonia%3B%20Mitral%20stenosis%3B%20Fetal%20pyelectasis%3B%20Patent%20ductus%20arteriosus%20after%20premature%20birth%3B%20Perimembranous%20ventricular%20septal%20defect%3B%20Neurodevelopmental%20delay%3B%20Bicuspid%20aortic%20valve/gene/LSM1)).
- **2022 siblings:** They had "dysmorphic facial features, global developmental delay/intellectual disability and multisystemic involvement, including urological, cardiac and skeletal manifestations" (PMID 36100156, as summarised).
- **Frequencies:** I could not retrieve per-feature frequencies for the 2025 cohort.

| Domain | Phenotype | Suggested HPO | Source / frequency |
|---|---|---|---|
| Neuro | Global developmental delay (moderate in the 2019 siblings) | HP:0001263 | All reported patients |
| Neuro | Intellectual disability | HP:0001249 | Most; core feature in the OMIM name |
| Neuro | Generalized hypotonia | HP:0001290 | ClinVar phenotype list |
| Eye | Abnormal eye movements | HP:0000496 | 2019 siblings |
| Eye | Strabismus | HP:0000486 | ClinVar list |
| Face | Frontal bossing | HP:0002007 | 2019 Table 1 |
| Face | Hypertelorism | HP:0000316 | 2019 Table 1 |
| Face | Micrognathia | HP:0000347 | 2019 Table 1 |
| Face | Cupped ear | HP:0000378 | 2019 Table 1 |
| Face | Facial asymmetry | HP:0000324 | 2019 Table 1 |
| Face | Abnormal facial shape (general dysmorphism; GestaltMatcher analysis was used in the 2025 cohort) | HP:0001999 | All reported cohorts |
| Cardiac | Perimembranous ventricular septal defect | HP:0011682 | 2019 / ClinVar |
| Cardiac | Atrial septal defect | HP:0001631 | 2019 |
| Cardiac | Patent ductus arteriosus | HP:0001643 | 2019 / ClinVar |
| Cardiac | Bicuspid aortic valve | HP:0001647 | 2019 / ClinVar |
| Cardiac | Mitral stenosis | HP:0001718 | ClinVar list |
| Urogenital | Hydronephrosis (fetal pyelectasis) | HP:0000126 / HP:0010945 | 2019 / ClinVar |
| Urogenital | Hydroureter | HP:0000072 | 2019 / ClinVar |
| Urogenital | Bilateral cryptorchidism | HP:0008689 | 2019 / ClinVar |
| Urogenital | Penile hypospadias | HP:0003244 | ClinVar list |
| Skeletal | Lumbar hemivertebrae | HP:0002937 | 2019 |
| Skeletal | Triphalangeal thumb | HP:0001199 | 2019 / ClinVar |
| GI | Feeding difficulties | HP:0011968 | ClinVar list |
| GI | Constipation | HP:0002019 | ClinVar list |
| GI | Inguinal hernia | HP:0000023 | ClinVar list |
| Prenatal | Oligohydramnios | HP:0001562 | ClinVar list |

**Onset, course and quality of life**
- **Onset:** Congenital, with prenatal signs such as oligohydramnios and fetal pyelectasis.
- **Course:** No progression has been described; the picture is of a static developmental disorder.
- **Quality of life:** No data. The burden is expected to come from intellectual disability and from surgery for heart and urogenital anomalies.

## 4. Genetic and molecular information

**The gene**
- LSM1, "LSM1 homolog, mRNA degradation associated"; OMIM *607281; transcript NM_014462.3.
- Its protein is a subunit of the cytoplasmic LSM1–7 complex, "involved in mRNA stabilisation as well as degradation" ([GeneCards](https://www.genecards.org/card/LSM1)).
- HGNC ID (not retrieved; to verify): HGNC:20472.

**Variants**

| Variant | Type | Effect | Classification | Population frequency |
|---|---|---|---|---|
| c.231+4A>C (rs775468919) | Non-canonical splice donor | Exon 3 skipping; "negligible wild-type LSM1 mRNA expression" (PMID 40204357); predicted truncated protein of about 44 amino acids instead of 133 | ClinVar VUS (Chung lab, Variation ID 623485, per [GeneBe](https://genebe.net/variant/hg38/rs775468919)); GeneBe's automated call says likely benign, which conflicts with the disease evidence | Ashkenazi Jewish 0.19%; overall ~2.6×10⁻⁵ |
| c.118A>T, p.Asn40Tyr | Missense | Not determined; presumably reduces function | ClinVar likely pathogenic (Ege University); a comment also mentions an ACMG VUS call ([ClinVar VCV001691228](https://www.ncbi.nlm.nih.gov/clinvar/variation/1691228/)) | Not retrieved |

**Origin and functional class.** All variants are germline. The mechanism is loss of function, probably hypomorphic. In the 2019 study, "expression studies revealed absence of expression of the canonical isoform in the affected individuals" (PMID 31010896). PanelApp notes there are no biallelic LoF variants in gnomAD v4, suggesting complete loss of LSM1 may not be viable in humans ([PanelApp AU](https://panelapp-aus.org/panels/137/gene/LSM1/)).

**Curation status**
- PanelApp Australia: Green (high evidence). It summarises "10 affected individuals from 6 families" across 3 papers.
- Genomics England intellectual disability panel: Amber (January 2026), noting six unrelated families, five with c.231+4A>C and one with p.Asn40Tyr ([GE PanelApp activity](https://panelapp.genomicsengland.co.uk/panels/activity/?panel=285)).

**Other categories**
- Modifier genes, epigenetics and chromosomal abnormalities: none reported.
- Somatic note, unrelated to this disease: an LSM1–FGFR1 fusion has been reported in a sarcoma (PMID 41850747, unverified).

## 5. Environmental information

No environmental, lifestyle or infectious factors apply. This is a purely genetic disorder.

## 6. Mechanism and pathophysiology

**Causal chain**
1. A homozygous LSM1 c.231+4A>C variant weakens the exon 3 splice donor, which **leads to** exon 3 skipping (shown by RT-qPCR; PMID 40204357, 31010896).
2. Exon skipping **results in** near-absence of canonical LSM1 mRNA and a predicted truncated, non-functional protein. Loss of mRNA is shown; the protein effect is inferred. The p.Asn40Tyr route is inferred to reduce LSM1 function and has not been tested.
3. Loss of LSM1 **is expected to** prevent assembly of a functional cytoplasmic LSM1–7 heptameric ring, the partner of PAT1B. This step is inferred from yeast and structural work. The yeast Lsm1–7 ring has Lsm1-2-3-6-5-7-4 topology, with the Lsm1 C-terminal extension plugging the channel ([Cell Res 2013](https://www.nature.com/articles/cr2013152); Bouveret et al. 2000, PMID 10747033).
4. Loss of the LSM1–7–PAT1 complex **is expected to** impair 3′-end recognition of deadenylated or oligouridylated mRNAs, and with it activation of DCP1/DCP2 decapping. That would slow 5′→3′ mRNA decay and P-body–linked mRNA turnover. This is inferred: in yeast, accumulating mRNAs stay capped when Lsm1 is lost.
5. Disturbed cytoplasmic mRNA turnover **is hypothesised to** deregulate developmental gene-expression programs in many tissues. This step has not been demonstrated.
6. The downstream manifestations branch:
   - (a) brain development, giving developmental delay and intellectual disability;
   - (b) heart development, giving septal and valve defects;
   - (c) urogenital development, giving hydronephrosis and cryptorchidism;
   - (d) axial and limb skeleton, giving hemivertebrae and triphalangeal thumb;
   - (e) eye, giving abnormal eye movements and strabismus.
   
   The partial overlap with knockout mice supports this branching: "The Lsm1 knockout mice have a partially overlapping phenotype that affects the brain, heart, and eye" (PMID 31010896).

**Suggested terms**
- **GO biological process:** nuclear-transcribed mRNA catabolic process (GO:0000956); deadenylation-dependent decapping of nuclear-transcribed mRNA (GO:0000290); mRNA catabolic process (GO:0006402).
- **GO cellular component:** cytoplasmic LSm1–7–Pat1 complex / Lsm1-7-Pat1 complex (GO:1990726); P-body (GO:0000932); cytoplasm (GO:0005737).
- **Cell types (CL, inferred):** neural progenitor cell (CL:0011020); cardiomyocyte (CL:0000746); chondrocyte (CL:0000138).
- **Not reported:** metabolic, immune and omics data (transcriptomics, proteomics), and single-cell or functional-screen data.

## 7. Anatomical structures affected

- **Body systems:** nervous system and brain (UBERON:0000955), heart (UBERON:0000948), interventricular and interatrial septum, aortic valve (UBERON:0002137), ductus arteriosus (UBERON:0002079), kidney and ureter (UBERON:0002113, UBERON:0000056), testis (UBERON:0000473), penis/urethra, vertebral column (UBERON:0001130), thumb (UBERON:0001463), eye and extraocular muscles (UBERON:0000970), face (UBERON:0001456).
- **Laterality:** Cryptorchidism was bilateral in the 2019 siblings. Facial asymmetry was also reported.
- **Subcellular level:** cytoplasm and P-bodies (see the GO terms above).

## 8. Temporal development

- **Onset:** Congenital or prenatal; malformations are present at birth.
- **Course:** Neurodevelopmental impairment is apparent in infancy and lifelong. No regression has been reported.
- **Disease stages and remission:** Not applicable.
- **Critical period:** Embryogenesis (organogenesis). Early developmental intervention in childhood is a window of opportunity, though this is general practice rather than disease-specific evidence.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (OMIM; PMID 40204357).
- **Prevalence:** Unknown and extremely rare; about 10 patients have been reported worldwide.
- **Populations affected:** Ashkenazi Jewish (2019 family; a carrier frequency of about 0.19% per allele) and Muslim Arab (the 2025 cohort, largely consanguineous). The p.Asn40Tyr family was reported from Turkey (Ege University), though ancestry was not confirmed in the retrieved text.
- **Consanguinity:** Important; 3 of 4 families in 2025 were consanguineous. It was absent in the 2019 Ashkenazi family.
- **Penetrance and expressivity:** Penetrance appears complete in homozygotes. Expressivity is variable: different organ systems are involved in different patients.
- **Other:** No data on anticipation, germline mosaicism or sex ratio. Both reported sibling pairs included males with genital anomalies, but this does not establish a sex ratio.

## 10. Diagnostics

- **Recommended testing:** Exome or genome sequencing for a child with developmental delay and multiple congenital anomalies. This is how all cases were found: WGS in 2019, ES in 2022 and 2025.
- **Pitfall:** c.231+4A>C lies outside the canonical ±1/2 splice positions and can be filtered out or classified as a VUS. RNA studies (RT-PCR or RT-qPCR showing exon 3 skipping) can support classification.
- **Facial analysis:** GestaltMatcher facial-similarity analysis was used to support a recognisable gestalt (PMID 40204357).
- **Targeted testing:** Testing for c.231+4A>C is reasonable in Ashkenazi Jewish or Muslim Arab families once the variant is known.
- **Gene panels:** LSM1 is on PanelApp intellectual disability panels.
- **Clinical work-up (by phenotype, not disease-specific):** echocardiography, renal and bladder ultrasound, spine radiographs, ophthalmologic examination, and brain MRI if indicated.
- **Not useful:** CMA, karyotype, FISH, mtDNA and repeat testing do not detect this disease. CMA still helps exclude other causes.
- **Differential diagnosis (my reasoning, not from a retrieved source):**
  - VACTERL association: vertebral, cardiac and renal anomalies, but no intellectual disability.
  - 22q11.2 deletion.
  - Townes–Brocks and Holt–Oram (triphalangeal thumb plus heart defect).
  - Other LSM-complex and mRNA-decay disorders, such as LSM7-related leukodystrophy (PMID 39420558).
- **Screening:** No newborn screening. Ashkenazi carrier screening panels could add the variant, but no such recommendation has been retrieved.

## 11. Outcome and prognosis

- **Survival:** No data on survival or life expectancy. The oldest reported patient was 13 years old in 2019 (PMID 31010896).
- **Main sources of morbidity:** Intellectual disability, and complications of the heart and urinary-tract anomalies.
- **Prognostic factors and biomarkers:** None identified.

## 12. Treatment

There is no disease-specific therapy, and no clinical trials were found. Management is supportive and follows the patient's anomalies (NCIT terms suggested):
- Cardiac surgical repair of VSD/ASD/PDA (NCIT C15329, Surgical Procedure).
- Urologic surgery: orchiopexy and hypospadias repair.
- Developmental, physical, occupational and speech therapy (NCIT C15318 Physical Therapy; C17004 Speech Therapy).
- Feeding support.
- Management of constipation.
- Ophthalmology follow-up for strabismus.

Gene, RNA and cell therapy have not been explored. A splice-modulating antisense oligonucleotide could in principle target c.231+4A>C, but this is speculative.

## 13. Prevention

- **Genetic counselling:** 25% recurrence risk for carrier parents.
- **Testing options:** Carrier testing of relatives, prenatal diagnosis and PGT-M once the familial variants are known.
- **Targeted carrier screening:** Possibly relevant for Ashkenazi Jewish and consanguineous Arab communities, given the hotspot variant.
- **Tertiary prevention:** Early cardiac and renal surveillance to prevent complications.
- **Not applicable:** Vaccines, behavioural measures and environmental measures.

## 14. Other species / natural disease

- **Naturally occurring disease:** No animal cases found (OMIA not checked successfully).
- **Orthologs:** Mouse *Lsm1* (MGI:1914457). LSM1 is conserved down to yeast (*S. cerevisiae* LSM1). The Lsm1–7–Pat1 decapping-activation mechanism is conserved across eukaryotes (PMID 10747033; [Cell Res 2013](https://www.nature.com/articles/cr2013152)).
- **Zoonotic potential:** Not applicable.

## 15. Model organisms

- **Mouse:** IMPC tested an *Lsm1* knockout, the Lsm1^tm1b(EUCOMM)Hmgu deletion allele on a C57BL/6N background ([IMPC](https://mousephenotype.org/data/genes/MGI:1914457); [MGI phenotypes](https://www.informatics.jax.org/marker/phenotypes/MGI:1914457)).
  - **Viability:** preweaning lethality with incomplete penetrance.
  - **Systems significantly affected:** eye, behaviour/neurological, mortality, metabolism, hearing and cardiovascular.
  - **Findings:** cataract and abnormal lens morphology; dilated aorta; thick ventricular wall; increased heart-rate variability; hyperactivity or decreased locomotor activity; abnormal auditory brainstem response.
  - **Recapitulation:** Neurobehavioural, cardiovascular and eye involvement only partly matches the human disease. Urogenital and skeletal malformations were not reported.
  - **Limitations:** A complete null may be more severe than the human hypomorphic splice allele. No knock-in of c.231+4A>C exists.
- **Yeast:** *S. cerevisiae lsm1Δ* is the classic model for decapping defects (PMID 10747033). It is useful for studying the mechanism, but not for developmental phenotypes.
- **Zebrafish, fly, iPSC or organoid models:** None reported for this disease.

---

## Key evidence quotes
- PMID 31010896: "The Lsm1 knockout mice have a partially overlapping phenotype that affects the brain, heart, and eye."
- PMID 31010896: "Expression studies revealed absence of expression of the canonical isoform in the affected individuals."
- PMID 40204357: the c.231+4A>C variant causes exon 3 skipping with "negligible wild-type LSM1 mRNA expression".
- PMID 40204357: the authors establish "LSM1, and specifically the c.231+4A>C homozygous variant, as causative for a novel autosomal recessive syndromic neurodevelopmental disorder".

## Gaps
- Cohort-level phenotype frequencies (2025 full text)
- Full Kok Kilic 2022 phenotype details
- The current ClinVar classification of c.231+4A>C
- An Orphanet ID
- An unidentified *Human Genetics* 2026 article (doi:10.1007/s00439-026-02843-4) that came up in a search on this topic; I could not retrieve it.

## Sources
- [Okur et al. 2019, PMC6549555](https://pmc.ncbi.nlm.nih.gov/articles/PMC6549555) · [Okur et al. 2019, DOI](https://www.doi.org/10.1101/mcs.a004101)
- [Reytan Miron et al. 2025, PubMed 40204357](https://pubmed.ncbi.nlm.nih.gov/40204357/)
- [Kok Kilic et al. 2022, BVS record (PMID 36100156)](https://pesquisa.bvsalud.org/brasil/resource/pt/mdl-36100156) · [Kok Kilic et al. 2022, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1769721222001914)
- [OMIM 607281](https://omim.org/entry/607281) · [MGI OMIM:621193](https://www.informatics.jax.org/disease/OMIM:621193) · [Disease Ontology DOID:0070793](https://disease-ontology.org/term/DOID:0070793/owl)
- [PanelApp Australia](https://panelapp-aus.org/panels/137/gene/LSM1/) · [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/activity/?panel=285)
- [ClinVar VCV001691228](https://www.ncbi.nlm.nih.gov/clinvar/variation/1691228/) · [ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_014462.3%28LSM1%29%3Ac.231%2B4A%3EC) · [GeneBe rs775468919](https://genebe.net/variant/hg38/rs775468919)
- [GeneCards LSM1](https://www.genecards.org/card/LSM1)
- [IMPC Lsm1](https://mousephenotype.org/data/genes/MGI:1914457) · [MGI Lsm1 phenotypes](https://www.informatics.jax.org/marker/phenotypes/MGI:1914457)
- [Cell Research 2013, Lsm1–7–Pat1 structure](https://www.nature.com/articles/cr2013152) · [Bouveret et al. 2000, PMID 10747033](https://pubmed.ncbi.nlm.nih.gov/10747033/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31010896` *(abstract only)*: "global developmental delay, multiple congenital anomalies including cardiac, genitourinary, and skeletal systems, and abnormal eye movements"
  - closest text in source: "Two siblings, one male and one female, ages 6 and 13 yr old, have similar clinical features of global developmental delay, multiple congenital anomalies affecting the cardiac, genitourinary, and skeletal systems, and abnormal eye movements"
- `PMID:36100156` *(abstract only)*: "dysmorphic facial features, global developmental delay/intellectual disability and multisystemic involvement, including urological, cardiac and skeletal manifestations"
  - closest text in source: "We hereby present two similarly affected siblings with neurodevelopmental delay"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:41850747` (1 mention) - Comprehensive Multiplatform Tyrosine Kinase Profiling Reveals Novel Actionable FGFR Aberrations across Sarcomas Affecting the Young.
  - shared terms: patient

Weighed against this report's own most characteristic terms: `lsm1`, `disease`, `phenotype`, `variant`, `developmental`, `intellectual`, `heart`, `disability`, `anomalie`, `affected`, `gene`, `patient`, `cardiac`, `eye`, `panelapp`, `ashkenazi`, `urogenital`, `found`, `disorder`, `facial`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 28 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0978296` (2 mentions) - the report calls it "MONDO"; MONDO calls it **FICUS syndrome**
- `HP:0001999` (1 mention) - the report calls it "Abnormal facial shape (general dysmorphism; GestaltMatcher analysis was used in the 2025 cohort)"; HP calls it **Abnormal facial shape**
- `UBERON:0000955` (1 mention) - the report calls it "Body systems:** nervous system and brain"; UBERON calls it **brain**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001263` (1 mention) - the report calls it "Global developmental delay (moderate in the 2019 siblings)"; HP calls it **Global developmental delay**
- `HP:0002937` (1 mention) - the report calls it "Lumbar hemivertebrae"; HP calls it **Hemivertebrae**
- `GO:0000956` (1 mention) - the report calls it "GO biological process:** nuclear-transcribed mRNA catabolic process"; GO calls it **nuclear-transcribed mRNA catabolic process**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:1914457` - called "Lsm1", "Orthologs:** Mouse *Lsm1"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.