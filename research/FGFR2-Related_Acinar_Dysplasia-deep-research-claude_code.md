---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T17:14:30.826833'
end_time: '2026-12-01T17:35:38.652142'
duration_seconds: 1267.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FGFR2-Related Acinar Dysplasia
  mondo_id: MONDO:0600018
  category: Mendelian
  causal_genes: FGFR2
  omim_id: not recorded
  synonyms: FGFR2 acinar dysplasia; FGFR2 related acinar dysplasia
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 17
  num_turns: 47
  total_cost_usd: 3.8100012100000002
  session_id: a6e6c5f4-3c77-4744-bbf4-2b5ec9a4df02
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 195
  retrieval_calls: 192
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 21
  quotes_valid: 12
  quotes_unsupported: 9
  unsupported_quote_references:
  - PMID:31641660
  - PMID:31189067
  - PMC:PMC6888654
  - PMID:38044468
  - PMC:PMC11087193
  - PMID:30930931
  - PMC:PMC6423913
  - PMID:42991514
  - PMID:9784490
  quotes_not_checkable: 2
  relevance_assessed: 42
  on_topic: 12
  off_topic: 2
  off_topic_references:
  - PMID:25772309
  - PMID:36493756
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 8
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0600018
    reported_labels:
    - MONDO
    ontology_label: acinar dysplasia caused by mutation in FGFR2
  - term_id: MONDO:0600016
    reported_labels:
    - acinar dysplasia
    - MONDO (parent)
    ontology_label: acinar dysplasia
  labels_variant: 3
  unresolvable_prefixes:
  - GARD
  - UMLS
  - MGI
  - Chr7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FGFR2-Related Acinar Dysplasia
- **MONDO ID:** MONDO:0600018 (if available)
- **Causal gene(s):** FGFR2
- **OMIM:** not recorded
- **Synonyms:** FGFR2 acinar dysplasia; FGFR2 related acinar dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FGFR2-Related Acinar Dysplasia** covering all of the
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

Still researching: trying an open-access copy of the Barnett 2016 paper for case details, and collecting FGFR2 identifiers and mouse-model evidence at the same time.

Still working: PMC and publisher pages are partly blocked, so I'm trying open repository copies (HAL, PeerJ, Nature) to fill in clinical and cohort details before writing the report.

I have enough sourced material now — writing the report.

**Interpretation note:** The target is MONDO:0600018, *acinar dysplasia caused by mutation in FGFR2*, a gene-specific child of MONDO:0600016 (acinar dysplasia). The literature base for the FGFR2-specific entity is a **single published family** (Barnett et al. 2016), so much of this report necessarily describes the parent disorder (acinar dysplasia) and the FGFR2 gene/pathway biology, with the FGFR2-specific evidence flagged explicitly. Where I could not retrieve a source in this session, I say so rather than filling from memory. Several full texts (Barnett 2016 in *Hum Mutat*; Karolak 2019 in *AJHG*) were blocked by publisher/PMC bot checks in this run; those sections rest on retrieved abstracts and on secondary sources that quote them.

---

# FGFR2-Related Acinar Dysplasia (MONDO:0600018) — Research Report

## 1. Disease Information

**Overview.** FGFR2-related acinar dysplasia is a lethal congenital lung developmental disorder in which the causal gene is **FGFR2** (fibroblast growth factor receptor 2; HGNC:3689; 10q26.13). MONDO defines MONDO:0600018 as "*Any acinar dysplasia in which the cause of the disease is a mutation in the FGFR2 gene*" (EBI OLS4, MONDO ontology record, retrieved this session).

The parent entity, acinar dysplasia (AcDys, MONDO:0600016), is defined in MONDO as "*A lethal, developmental lung malformation resulting in neonatal respiratory insufficiency. … It can be caused by mutations in FGF10, FGFR2 or TBX4*" (OLS4 record; definition citation PMID 31641660). Histologically the lung is arrested at the pseudoglandular stage, so no gas-exchange surface forms: "*Congenital acinar dysplasia is a lethal, developmental lung malformation resulting in neonatal respiratory insufficiency. This entity is characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage of development, resulting in the absence of functional gas exchange*" (Oneto S, Poppiti RJ. *Autops Case Rep* 2019;9(4):e2019119, PMID 31641660, doi:10.4322/acr.2019.119 — full PDF read in this session).

The FGFR2-specific subtype derives from one report: Barnett CP, Nataren NJ, Klingler-Hoffmann M, Schwarz Q, Chong CE, Lee YK, Bruno DL, Lipsett J, McPhee AJ, Schreiber AW, Feng J, Hahn CN, Scott HS. **"Ectrodactyly and Lethal Pulmonary Acinar Dysplasia Associated with Homozygous FGFR2 Mutations Identified by Exome Sequencing."** *Hum Mutat* 2016;37(9):955–963. **PMID 27323706**, doi:10.1002/humu.23032 (bibliographic record and abstract retrieved via Europe PMC and Semantic Scholar in this session). From the abstract: an infant of a consanguineous union had ectrodactyly plus autopsy-confirmed acinar dysplasia, and SNP array + WES identified "*a novel homozygous Fibroblast Growth Factor Receptor 2 (FGFR2) missense mutation (p.R255Q) in the IgIII domain (D3)*". The authors conclude that **homozygous loss-of-function FGFR2 mutations represent a unique syndrome**, distinct from the heterozygous activating FGFR2 mutations of Crouzon/Apert/Pfeiffer syndromes.

**Key identifiers (retrieved).**

| Resource | Identifier | Notes |
|---|---|---|
| MONDO | **MONDO:0600018** | "acinar dysplasia caused by mutation in FGFR2" |
| GARD | **GARD:0026299** | only xref present on the MONDO record |
| MONDO (parent) | MONDO:0600016 | "acinar dysplasia"; xrefs GARD:0026297, MEDGEN:835348, UMLS:C3872820, icd11.foundation:1890124170 |
| Gene | FGFR2 — HGNC:3689; NCBI Gene 2263; Ensembl ENSG00000066468; UniProt P21802; **OMIM 176943** (gene) | HGNC REST, retrieved |
| MANE Select transcript | **NM_000141.5 / ENST00000358487.10** | HGNC REST |
| OMIM (disease) | **none found** for FGFR2-related acinar dysplasia | consistent with the "not recorded" in the brief; the MONDO record carries no OMIM xref |
| Orphanet | **no ORPHA code retrieved** for acinar dysplasia or its FGFR2 subtype | an Orphanet-derived clinical page lists "acinar dysplasia, congenital" under adenomatoid disease of the lung / CPAM type 0, "extremely rare, unknown prevalence" (sites.uclouvain.be anesthesia rare-disease page) — not an ORPHA number |
| ICD-11 | Foundation entity **1890124170** is xref'd from MONDO:0600016 | the WHO ICD API returned HTTP 401 in this session, so the title/MMS code could not be verified |
| MeSH | **no MeSH term identified** for acinar dysplasia in retrieved records | |

**Synonyms.** FGFR2 acinar dysplasia; FGFR2 related acinar dysplasia (both from the MONDO:0600018 record). For the parent disease: AcDys (MONDO abbreviation); "congenital acinar dysplasia"; "acinar aplasia"; "congenital pulmonary airway malformation (CPAM)/cystic pulmonary airway malformation **type 0**" — Vincent et al. state AcDys is "*variably termed in the past as acinar aplasia and cystic pulmonary airway malformation type 0*" (*Am J Respir Crit Care Med* 2019;200(9):1093–1101, PMID 31189067, PMC6888654, full text read).

**Source of information.** Entirely **aggregated disease-level and case-report literature** plus ontology/gene databases. There is no EHR-derived or registry-derived cohort specific to FGFR2 acinar dysplasia. The one relevant prospective resource found on ClinicalTrials.gov is NCT03044769 ("Follow up of Congenital Lung Anomalies (CLA) With Antenatal Diagnosis — a Swiss Multicentric Database"), an observational database listing "Acinar Dysplasia" among its conditions; status UNKNOWN, last verified 2020-04 (ClinicalTrials.gov API v2, retrieved).

---

## 2. Etiology

### Disease causal factors
**Genetic, Mendelian.** For MONDO:0600018 the causal factor is biallelic (homozygous) FGFR2 missense variation. Barnett et al. 2016 (PMID 27323706) report "*a novel homozygous … FGFR2 missense mutation (p.R255Q) in the IgIII domain (D3)*" in an infant with ectrodactyly and autopsy-confirmed AcDys, and state that "*molecular modeling and genetic and functional assays support that this mutation is at least a partial loss-of-function mutation*" that "*contributes to ectrodactyly and acinar dysplasia only in homozygosity*" (abstract, via Europe PMC/Semantic Scholar).

For acinar dysplasia as a class, the dominant genetic contributors are **TBX4** and **FGF10**, with FGFR2 a minority cause. Vincent et al. 2019 (PMID 31189067) report pooled figures: TBX4 variants in "*13 of 29*" genetically assessed newborns with AcDys/CAD/unspecified pulmonary hypoplasia (~45%), and "*FGF10 or FGFR2 abnormalities have been detected in more than 20% (6 of 29)*" — i.e. ~65% overall diagnostic yield across the group. Karolak et al. 2019 (*Am J Hum Genet* 2019;104(2):213–228, PMID 30639323, PMC6369446; abstract retrieved) studied 26 deceased neonates (14 AcDys, 2 CAD, 10 other lethal lung hypoplasia) and found "rare heterozygous deletions or SNVs in TBX4 or FGF10 in 16 of 26 individuals," proposing complex compound inheritance and concluding that the data support "TBX4-FGF10-FGFR2 epithelial-mesenchymal signaling in human lung organogenesis."

**Important caveat on heterozygous FGFR2 claims.** Szafranski et al. 2024 state in their abstract that TBX4-FGF10-FGFR2-TMEM100 signaling abnormalities occur "*in patients with AcDys due to heterozygous single-nucleotide variants (SNVs) or copy-number variant (CNV) deletions involving TBX4, FGF10, or FGFR2*" (*Pediatr Dev Pathol* 2024;27(3):255–259, PMID 38044468, PMC11087193, full text read). However, the two references cited for the FGF10/FGFR2 claim are Karolak 2019 (TBX4/FGF10) and Wade 2022 (FGF10 deletion) — neither title reports an FGFR2 variant. **I could not retrieve any published patient with a heterozygous FGFR2 SNV or deletion causing acinar dysplasia.** The only documented FGFR2 AcDys genotype remains homozygous p.R255Q.

**Environmental, infectious, mechanistic causes:** none identified. No environmental or infectious etiology has been reported for acinar dysplasia in any source retrieved.

### Risk factors
- **Genetic (causal):** homozygosity for FGFR2 p.R255Q (Barnett 2016). No susceptibility loci, GWAS signals, or modifier genes specific to FGFR2 acinar dysplasia were found; no GWAS Catalog entry was retrieved for this phenotype.
- **Consanguinity** is the principal recognised risk context: the single reported family arose from "*an infant from a consanguineous union*" (Barnett 2016 abstract).
- **Family history.** For acinar dysplasia generally, familial recurrence is documented: DeBoer et al. described identical twins with CPAM type 0 and report "*CPAM type 0's tendency to recur in families is up to 40%*" while noting the true rate is "*hard to assess due to the rarity of the disease*" (*Fetal Pediatr Pathol* 2012;31(4):217–224, PMID 22413819, doi:10.3109/15513815.2011.650284; abstract retrieved). This figure is **not** FGFR2-specific and should be treated cautiously.
- **Sex.** A striking female excess is reported for AcDys/CPAM type 0: "*It has a high prevalence among female newborns (9:1 ratio)*" (Oneto & Poppiti 2019, citing DeBoer 2012). This is for the parent disease; the FGFR2 case's sex is not stated in any abstract I could retrieve. Note Vincent et al. 2019 state for lethal lung developmental disorders generally that "*Males and females are both affected*" with no ratio given — the two statements are in tension and the 9:1 figure rests on a small-case literature.
- **Intrauterine growth restriction** is frequently noted in AcDys cases (IUGR in the Oneto & Poppiti case; IUGR in the Szafranski 2024 twin B). Whether this is a risk factor or a consequence is not established.

**Protective factors.** No genetic or environmental protective factors have been reported. Heterozygous carriers of a loss-of-function FGFR2 allele appear unaffected for lung disease — implied by the conclusion that the variant acts "only in homozygosity" (Barnett 2016) — but this is tolerance, not protection. No gnomAD query could be completed in this session (NCBI/ClinVar endpoints returned bot-challenges), so I cannot state an allele frequency for p.R255Q.

**Gene–environment interactions.** None reported for FGFR2 acinar dysplasia. The nearest analogue is genetic–genetic interaction rather than GxE: Karolak et al. 2019 propose that coding variants in TBX4/FGF10 act together with non-coding hypomorphic variants in a lung-specific enhancer ("complex compound inheritance"), and Wade et al. 2022 attribute "*the variable phenotypic expressivity of FGF10 haploinsufficiency from relatively benign to lethal*" to "*variation at other genetic loci*" (*Eur J Hum Genet* 2022;30(4):480–484, PMID 33967277, abstract retrieved).

---

## 3. Phenotypes

Evidence tiers: **(A)** from the single FGFR2 case (Barnett 2016); **(B)** from acinar dysplasia generally (applies to the FGFR2 form by inference); **(C)** FGFR2 biology/other FGFR2 disease.

| Phenotype | Type | HPO term (verified via OLS4) | Onset | Severity | Course | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Pulmonary hypoplasia | physical/structural | **HP:0002089** Pulmonary hypoplasia | congenital | severe | fixed, non-progressive lesion | obligate in AcDys | B — Oneto 2019 (lung/body weight ratio 0.01; right lung 14 g, left 12 g vs expected 21 g/18 g) |
| Neonatal respiratory distress / failure from birth | clinical sign | **HP:0002643** Neonatal respiratory distress; **HP:0002878** Respiratory failure | minutes after birth | severe, lethal | rapidly fatal | ~100% | B — Vincent 2019: symptom onset <24 h; Oneto 2019: "Respiratory failure was immediately noted" |
| Respiratory insufficiency | clinical sign | **HP:0002093** Respiratory insufficiency | neonatal | severe | — | ~100% | B — MONDO definition; Oneto 2019 |
| Refractory hypoxemia | lab abnormality | **HP:0012418** Hypoxemia | neonatal | severe | unresponsive to therapy | ~100% | B — Vincent 2019: "Despite treatment with inhaled nitric oxide, high-frequency oscillatory ventilation, and extracorporeal membrane oxygenation, hypoxemia remains refractory" |
| Pulmonary arterial hypertension | clinical sign | **HP:0002092** Pulmonary arterial hypertension | neonatal | severe, treatment-refractory | — | **91%** of AcDys cases | B — Vincent 2019 |
| Pneumothorax | clinical sign | **HP:0002107** Pneumothorax | neonatal | moderate–severe | episodic complication | not quantified | B — Oneto 2019 (left-sided, chest tube); Szafranski 2024 (bilateral) |
| Neonatal death | outcome | **HP:0003811** Neonatal death | hours to days | — | — | ~100% in true AcDys | B — Vincent 2019: "newborns with AcDys invariably die within the first hours after birth" |
| **Ectrodactyly / split hand–foot** | physical | **HP:0100257** Ectrodactyly; **HP:0001171** Split hand; **HP:0001839** Split foot | congenital | — | static | 1/1 FGFR2 cases; otherwise absent in AcDys | **A** — Barnett 2016. Vincent 2019 note Barnett's patient as the AcDys case with limb anomaly |
| Intrauterine growth restriction | physical | **HP:0001511** Intrauterine growth retardation | prenatal | variable | — | common; term gestation in 80% of LLDD (Vincent Table 1) | B — Oneto 2019; Szafranski 2024 |
| Narrow chest / small thorax | physical | **HP:0000774** Narrow chest | congenital | mild–moderate | static | not quantified | B — Oneto 2019: chest circumference 28.8 cm vs 33 ± 2.3 cm expected |
| Cardiac malformation | physical | **HP:0001627** Abnormal heart morphology | congenital | variable | — | **22%** of reported LLDD patients | B — Vincent 2019 |
| Renal abnormality | physical | **HP:0000077** Abnormality of the kidney | congenital | variable | — | **13%** of reported LLDD patients | B — Vincent 2019; Gillespie 2004 (PMID 15174801) reported "the first case associated with additional major renal malformations" |
| Abnormal lung morphology (umbrella) | pathology | **HP:0002088** Abnormal lung morphology | congenital | severe | — | 100% | B |

Vincent et al. 2019 Table 1 additionally lists gastrointestinal, urogenital, cardiovascular, **limb**, and cutaneous anomalies as features seen in AcDys.

**Inheritance/onset modifiers (verified HPO):** HP:0000007 Autosomal recessive inheritance; HP:0003577 Congenital onset; HP:0003623 Neonatal onset.

**Not verifiable:** I could not retrieve the Barnett proband's sex, ear findings, exact age at death, or whether other organ systems were involved — the *Hum Mutat* full text was inaccessible (Wiley 403; CORE PDF 403; PubMed cookie wall). One web-search summary attributed small ears/atretic auditory canals and death on day 2 to this case, but a targeted follow-up search could not corroborate it from any retrievable source, so **I do not assert those details**.

**Phenotypes expected to be absent.** Barnett's conclusion that this is a distinct recessive syndrome implies the absence of the craniosynostosis spectrum caused by heterozygous activating FGFR2 variants (Apert/Crouzon/Pfeiffer; Wilkie AO et al. *Nat Genet* 1995;9(2):165–172, PMID 7719344 — "*specific missense substitutions involving adjacent amino acids (Ser252Trp and Pro253Arg) in the linker*" in "*all 40 unrelated cases of Apert syndrome studied*").

**Quality-of-life impact.** Not formally measured, and conventional QoL instruments (EQ-5D, SF-36, PROMIS) are inapplicable: the disease is lethal within hours. No EQ-5D/SF-36/PROMIS data exist for this condition in any source retrieved. The relevant burden is on parents (perinatal bereavement, decisions to redirect care — in Szafranski 2024 the parents elected to redirect care at 4 hours) and on the neonatal ICU course (intubation, chest tubes, iNO, ECMO, chest compressions and vasopressors are described in retrieved case reports). This is a qualitative statement; no instrumented QoL study was found.

---

## 4. Genetic / Molecular Information

**Causal gene.** **FGFR2**, fibroblast growth factor receptor 2 (HGNC:3689; NCBI Gene 2263; Ensembl ENSG00000066468; UniProt **P21802**; OMIM **176943**; cytoband **10q26.13**; MANE Select NM_000141.5/ENST00000358487.10; RefSeq also NM_022976). Previous symbols KGFR, BEK, CFD1, JWS; aliases CEK3, TK14, TK25, ECT1, K-SAM, CD332 (HGNC REST, retrieved).

**Pathogenic variant (the defining one).**
- **Protein:** p.Arg255Gln (p.R255Q), located in the **IgIII (D3) immunoglobulin-like domain** of the receptor ectodomain (Barnett 2016 abstract). A secondary source states the residue "*is situated at the D3 domain end of the linker between domains D2 and D3*", in a region that is a hotspot for Crouzon/Apert germline mutations (from a retrieved search summary of structural literature; I could not open the primary structural source, so treat the precise linker positioning as secondary).
- **cDNA:** reported in a retrieved search summary as **c.764G>A**; I was unable to confirm this against the primary paper or ClinVar in this session (both NCBI endpoints returned bot-challenges). **Treat c.764G>A as unconfirmed**; p.R255Q is the form stated in the retrievable abstract.
- **Variant type/class:** missense, germline.
- **Zygosity/origin:** **homozygous germline**, in a consanguineous union — i.e. autosomal recessive, not somatic. No COSMIC/somatic relevance to this disease.
- **ACMG/AMP classification:** **not retrievable.** The ClinVar query was blocked. Genomics England PanelApp lists FGFR2 on 23 panels — none respiratory, pulmonary or ILD-related; the nearest are "Radial dysplasia," "Limb disorders," "Fetal anomalies," and the craniosynostosis panels, with the mode of inheritance recorded almost uniformly as "MONOALLELIC, autosomal or pseudoautosomal" (PanelApp API, retrieved). A retrieved search summary indicated an Australian VCGS panel rates FGFR2 **Amber (moderate evidence)** on a pulmonary fibrosis/ILD panel, citing the single ectrodactyly+AcDys report; the panel page itself returned 403, so this is secondary.
- **Allele frequency:** **not retrieved** (gnomAD/dbSNP not queried successfully). Described as "novel" at publication (Barnett 2016).
- **Functional consequence:** **loss of function (at least partial)** — "*molecular modeling and genetic and functional assays support that this mutation is at least a partial loss-of-function mutation*" (Barnett 2016 abstract). This is the pivotal mechanistic contrast with FGFR2 craniosynostosis syndromes, which are gain-of-function/ligand-independent-activation disorders arising from heterozygous substitutions in the same general D2–D3 region (Wilkie 1995, PMID 7719344). The specific assays and quantitative readouts are in the full text, which I could not access.

**Modifier genes.** None established for FGFR2 acinar dysplasia. The field's working hypothesis for the related genes is that modifiers matter: Karolak 2019 propose coding + non-coding enhancer variant combinations ("complex compound inheritance"), and Wade 2022 invoke "variation at other genetic loci" to explain why FGF10 haploinsufficiency ranges "from relatively benign to lethal." Whether a comparable modifier architecture applies to FGFR2 is untested.

**Epigenetic information.** No DNA methylation, histone-modification or chromatin data specific to FGFR2 acinar dysplasia were retrieved (no ENCODE/Roadmap/DiseaseMeth findings for this entity). **Not available.**

**Chromosomal abnormalities.** No karyotypic abnormality is associated with this disease. FGFR2 does lie within the commonly deleted region of **distal 10q26 deletion syndrome**; Töpfer et al. 2026 (*Front Pediatr* 14:1850899, doi:10.3389/fped.2026.1850899, full text read) describe a 10.77 Mb 10q26.13–q26.3 deletion encompassing FGFR2, EMX2, WDR11, NSMCE4A and EBF3, and note that "*WDR11 and FGFR2 are confirmed to be monoallelically expressed, which may increase the phenotypic impact*" of heterozygous loss. That patient had prolonged respiratory support but **no acinar dysplasia** — the word does not appear in the paper. So: 10q26 deletions remove FGFR2 but have not been shown to cause AcDys.

---

## 5. Environmental Information

- **Environmental factors:** none identified. No CTD/TOXNET/EPA-sourced exposure has been linked to acinar dysplasia.
- **Lifestyle factors:** none identified. Maternal histories in retrieved case reports were unremarkable (a 33-year-old healthy mother in Oneto 2019; maternal Hashimoto thyroiditis on replacement in Szafranski 2024 — incidental, not implicated).
- **Infectious agents:** none. No pathogen has been implicated.

The only non-genetic "exposure" with any causal standing is **consanguinity**, which is a population-genetic rather than environmental factor (see §9).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Homozygous FGFR2 p.R255Q missense substitution in the IgIII (D3) ligand-binding domain** of the receptor ectodomain *leads to* a structurally altered FGFR2 ectodomain. (Demonstrated: variant and domain localisation, Barnett 2016; structural interpretation by molecular modeling in the same paper.)
2. The altered D3 domain *results in* **at least partial loss of FGFR2 function** — stated by the authors as supported by "molecular modeling and genetic and functional assays" (Barnett 2016). *The specific defect — reduced FGF ligand binding vs. impaired receptor dimerisation vs. reduced surface expression — is not resolvable from the retrievable abstract.* Mechanistically, D3 is precisely the domain whose alternatively spliced b/c loops dictate ligand selectivity: "*Unique contacts between divergent regions in FGF10 and two b-specific loops in D3 reveal the structural basis*" for isoform specificity (Yeh BK et al. *PNAS* 2003;100(5):2266–2271, PMID 12591959), and "*FGF7 and FGF10 activate only the b isoform of FGFR2 (FGFR2b)*" (same). **Inferred, not demonstrated for p.R255Q:** that the functional deficit falls on FGF10→FGFR2b signalling.
3. Reduced FGFR2b signalling in **lung distal epithelium** *leads to* failure of the mesenchymal→epithelial FGF10 signal to be received. In the human developing lung, "*FGF10 receptors, FGFR1 and FGFR2, are expressed in both epithelium and mesenchyme … between 11–18 weeks of gestation*", with "*stronger expression of FGFR2 in the distal epithelium as compared to proximal epithelium*" (Danopoulos S, Shiosaki J, Al Alam D. *Front Genet* 2019;10:170, PMID 30930931, PMC6423913 — full text read).
4. Loss of epithelial FGFR2b signalling *results in* **arrest of branching morphogenesis and failure of distal epithelial progenitor maintenance/proliferation, with increased apoptosis.** Mouse evidence: Fgfr2-IIIb null mice "*have severe defects of the limbs, lung and anterior pituitary gland*" and "*The development of these structures appears to initiate, but then fails with the tissues undergoing extensive apoptosis*" (De Moerlooze L et al. *Development* 2000;127(3):483–492, PMID 10631169); Revest JM et al. report "*agenesis of the lungs, anterior pituitary, thyroid, teeth, and limbs*" (*Dev Biol* 2001;231(1):47–62, PMID 11180951); epithelial conditional deletion after bud initiation gives "*small epithelial outgrowths that arose arbitrarily along the main bronchi*" (Abler LL, Mansour SL, Sun X. *Dev Dyn* 2009;238(8):1999–2013, PMID 19618463); a dominant-negative FGFR transgene meant that "*instead of normally developed lungs they had two undifferentiated epithelial tubes*" (Peters K et al. *EMBO J* 1994;13(14):3296–3301, PMID 8045260).
5. Arrested branching *leads to* **developmental arrest of the human lung at the pseudoglandular stage (~8–16 weeks)** — the defining lesion. "*In AcDys, there is a bilateral arrest of lung development between 8 and 16 weeks' gestation during the pseudoglandular phase*" (Oneto & Poppiti 2019). Danopoulos et al. make the inference explicit for FGFR2: the p.R255Q finding "*suggests that FGFR2 signaling plays a key role in the progression of lung development from the pseudoglandular stage onwards*", adding "*it is unclear which FGFR2 ligands are responsible for this effect*."
6. Pseudoglandular arrest *results in* **absent acini and alveoli with retained abundant mesenchyme**: the lung is "*composed predominantly of bronchial and bronchiolar structures embedded in abundant loose mesenchyme*" with "*Acinar structures … essentially absent … and no alveoli*" (Vincent 2019); microscopically "*irregular tubules lined by pseudostratified to simple columnar epithelium with rare alveolar sacs consistent with the late pseudoglandular (pre-acinar) stage of development, hyaline membranes, and abundant septal fibrosis*" (Oneto & Poppiti 2019).
7. Absent acini *lead to* **pulmonary hypoplasia** (lung/body weight ratio <0.012 at ≥28 weeks; 0.01 in the Oneto case; <0.012 in Szafranski 2024) and **no gas-exchange surface**.
8. **Branch A — ventilatory failure:** absence of gas-exchange surface *results in* refractory hypoxemia and hypercapnia from the first minutes of life, unresponsive to ventilation, surfactant, HFOV and ECMO (Vincent 2019).
9. **Branch B — vascular failure:** the arrested parenchyma carries an arrested/abnormal capillary bed, *leading to* severe, treatment-refractory **pulmonary arterial hypertension** (present in 91% of AcDys; Vincent 2019). A candidate molecular mediator on this branch is **TMEM100**: Szafranski 2024 found "markedly decreased TMEM100 in arterial and capillary endothelium" in an AcDys lung with intact CD31, and Karolak et al. (*Am J Respir Cell Mol Biol* 2022;66(6):694–697, PMID 35648090) propose TMEM100 as a mediator downstream of TBX4/FGF10. **Note:** the TMEM100 link is established downstream of TBX4 and (hedged) FGF10; it is **not** demonstrated downstream of FGFR2.
10. Branches A and B converge *leading to* **death within hours of birth** (Vincent 2019: "newborns with AcDys invariably die within the first hours after birth").
11. **Parallel branch — limb:** the same loss of FGFR2b function in the **apical ectodermal ridge** *leads to* **ectrodactyly**. In mouse, Fgfr2 mediates the AER feedback loop: "*Fgfr2(ΔIgIII/ΔIgIII) embryos do not form limb buds*" and "*the expression of Fgf8, an apical ectodermal factor, is absent in the mutant presumptive limb ectoderm*" (Xu X et al. *Development* 1998;125(4):753–765, PMID 9435295); Fgfr2-IIIb is "*required for limb bud maintenance but not for the induction of Fgf8, Fgf10, Msx1, or Bmp4*" and acts "*upstream of Shh and Fgf4*" (Revest 2001). Barnett et al. state that "*Fgfr2 expression in development localized to the affected limbs and organs*" (abstract). The human limb phenotype is thus a partial-LOF counterpart of the mouse null limb agenesis — **inferred**.

**Upstream vs downstream.** Upstream: TBX4/TBX5 in lung mesenchyme → FGF10 expression. "*Tbx4 and Tbx5 interact with Fgf10 during the process of lung growth and branching*" and "*Mutants deficient in Tbx4 and Tbx5 show severely reduced lung branching at mid-gestation*" (Arora R, Metzger RJ, Papaioannou VE. *PLoS Genet* 2012;8(8):e1002866, PMID 22876201). Vincent 2019 put it directly: "*In the developing lung, Fgf10 function is also dependent on its receptor Fgfr2*", and Fgf10 is "*likely a downstream target of Tbx4*". **FGFR2 is the most downstream node of the TBX4→FGF10→FGFR2 axis**, which is why its biallelic disruption produces the same histological endpoint as TBX4 or FGF10 lesions — the "histopathological continuum" Vincent et al. describe across AcDys/CAD/PH.

### Checklist coverage

- **Molecular pathways.** FGFR signalling (GO:0008543 fibroblast growth factor receptor signaling pathway), canonically through **RAS–MAPK** (GO:0000165 MAPK cascade), PI3K-AKT, PLCγ and STAT. Note that for the lung, downstream pathway specificity in *this* disease is unmeasured; KEGG/Reactome mapping is generic. Mesenchymal–epithelial crosstalk: GO:0060638 mesenchymal-epithelial cell signaling. Developmental processes: GO:0030324 lung development; GO:0060441 epithelial tube branching involved in lung morphogenesis; GO:0048286 lung alveolus development; GO:0060173 limb development; GO:0042733 embryonic digit morphogenesis. (All IDs verified against OLS4 in this session.)
- **Cellular processes.** Failure of distal epithelial progenitor proliferation and maintenance; **apoptosis** (GO:0006915) — the mouse Fgfr2-IIIb null phenotype is explicitly apoptotic (De Moerlooze 2000). Loss of proximal–distal patterning: Abler 2009 report a proximal marker "expanded distally" in both Fgf10 and Fgfr2 conditional mutants.
- **Protein dysfunction.** Partial loss of function of a single-pass receptor tyrosine kinase; lesion in the extracellular D3 ligand-binding Ig domain, not the kinase domain. Molecular function terms: GO:0005007 fibroblast growth factor receptor activity; GO:0017134 fibroblast growth factor binding. Structural resources: UniProt **P21802**; the FGF10:FGFR2b complex structure underpinning D3 specificity is reported in Yeh 2003 (PMID 12591959).
- **Metabolic changes.** None reported. **Not available / likely not applicable.**
- **Immune system involvement.** None reported; this is a developmental, not inflammatory or autoimmune, disorder. Hyaline membranes and septal fibrosis seen at autopsy (Oneto 2019) are secondary to ventilation and the arrested parenchyma, not primary immune pathology.
- **Tissue damage mechanisms.** Primary mechanism is **failed morphogenesis**, not tissue destruction. Secondary injury: barotrauma/pneumothorax, hyaline membrane formation, septal fibrosis, hypoxic–ischemic organ injury (the Oneto case also had intraventricular hemorrhage).
- **Biochemical abnormalities.** Receptor dysfunction (FGFR2b), not enzymatic or channel. FGF–FGFR signalling additionally requires cofactors: "*Interaction of FGF ligands with their signaling receptors is regulated by protein or proteoglycan cofactors*" (Ornitz DM, Itoh N. *WIREs Dev Biol* 2015;4(3):215–266, PMID 25772309) — heparan sulfate (CHEBI:28815) is the canonical cofactor.
- **Epigenetic changes.** None reported. **Not available.**
- **Molecular profiling.** No transcriptomic, proteomic, metabolomic or lipidomic profiling of an FGFR2-mutant acinar dysplasia lung exists in the retrieved literature. The adjacent work is on TBX4/FGF10-deficient lungs: Karolak 2022 (PMID 35648090) performed transcriptome + IHC analyses implicating TMEM100; Bzdęga et al. 2025 (*Am J Med Genet A* 2025;197(8):e64071, PMID 40145339) report four further LLDD neonates (2 ACDMPV, 1 AcDys, 1 PH) with FOXF1 (n=2) or TBX4 (n=2) variants and significantly reduced lung TMEM100, TBX4 and FOXF1 expression — "*Here, we present four new patients with genetically and histopathologically confirmed LLDD*". For normal human reference, a fetal lung single-cell atlas exists (He P et al. *Cell* 2022;185(25):4841–4860.e25, PMID 36493756) but contains no disease samples.
- **Advanced technologies.** No single-cell, spatial-transcriptomic, multi-omic, or CRISPR/RNAi screen data specific to this disease. **Not available.**

---

## 7. Anatomical Structures Affected

**Organ level.**
- **Primary: lung** (UBERON:0002048), bilateral and diffuse — "*a rare developmental abnormality of the lungs characterized by diffuse, bilateral defects of the pulmonary acini*" (Oneto & Poppiti 2019). The affected substructure is the **pulmonary acinus** (UBERON:0008874), which fails to form; **alveolus of lung** (UBERON:0002299) is absent; **bronchiole** (UBERON:0002186) and bronchial structures are present but malformed/irregular, with immature cartilage around bronchial-like structures (Oneto 2019).
- **Primary (FGFR2-specific): limbs** — hand/**manus** (UBERON:0002398) and foot/**pes** (UBERON:0002387), affected by ectrodactyly (Barnett 2016). This limb involvement is what distinguishes the FGFR2 form from TBX4/FGF10 AcDys; Vincent et al. recommend FGFR2 screening specifically "*In cases of syndromic LLDD with coexisting limb abnormalities*."
- **Secondary: pulmonary vasculature** (**pulmonary artery**, UBERON:0002012) — pulmonary arterial hypertension in 91% (Vincent 2019); right heart strain follows.
- **Secondary (in AcDys generally): heart** (22%) and **kidney** (13%) anomalies (Vincent 2019); renal malformation specifically reported by Gillespie 2004 (PMID 15174801).
- **Body systems:** respiratory (primary), cardiovascular (pulmonary circulation, secondary), musculoskeletal/limb (FGFR2-specific), with renal and gastrointestinal involvement in a minority.

**Tissue and cell level.**
- **Distal lung epithelium** — the cell compartment that expresses FGFR2 most strongly in the human fetal lung ("*stronger expression of FGFR2 in the distal epithelium*", Danopoulos 2019). CL: **CL:0000082** epithelial cell of lung. Differentiated alveolar epithelium never forms: **CL:0002062** pulmonary alveolar type 1 cell (= type I pneumocyte) and **CL:0002063** pulmonary alveolar type 2 cell (= type II pneumocyte) are absent/not generated.
- **Lung mesenchyme** — retained in excess ("abundant loose mesenchyme", Vincent 2019); the source compartment of FGF10. CL: **CL:0008019** mesenchymal cell; **CL:0002553** fibroblast of lung.
- **Pulmonary endothelium** — **CL:1001567** lung endothelial cell, **CL:4028001** pulmonary capillary endothelial cell; implicated via diminished TMEM100 staining in arterial and capillary endothelium in AcDys (Szafranski 2024), though that case was TBX4-mutant.
- **Apical ectodermal ridge** (UBERON:0004356) — the limb signalling centre where Fgfr2b is required for maintenance (Xu 1998; Revest 2001). Inferred site of the ectrodactyly lesion.
- (All CL/UBERON IDs verified against OLS4 in this session.)

**Subcellular level.** FGFR2 is a single-pass transmembrane receptor at the **plasma membrane** (GO:0005886); the mutated IgIII/D3 domain faces the extracellular space. No mitochondrial, lysosomal or nuclear compartment pathology is reported.

**Localization and lateralization.** **Bilateral and diffuse** in the lung — the defect is global to both lungs, not focal or lobar, which distinguishes AcDys from focal CPAM lesions. Limb involvement in the single FGFR2 case was described as ectrodactyly without a stated laterality in retrievable sources; one web summary reported both hands and feet, which I could not corroborate from a primary source.

---

## 8. Temporal Development

**Onset.**
- **Biological onset: embryonic/fetal**, at the pseudoglandular stage — "*bilateral arrest of lung development between 8 and 16 weeks' gestation*" (Oneto & Poppiti 2019). The lesion is complete long before birth.
- **Clinical onset: congenital/neonatal, acute, within minutes of birth.** Vincent 2019: symptom onset <24 h; Oneto 2019: "Respiratory failure was immediately noted." HPO: HP:0003577 Congenital onset; HP:0003623 Neonatal onset.
- Most affected infants are born at term — "full term 80%" of LLDD (Vincent 2019, Table 1) — frequently with IUGR.

**Progression.**
- **Stages:** there is no staging system. Practically the course is: (i) immediate postnatal respiratory failure; (ii) escalation (intubation, surfactant, HFOV, iNO, ECMO) with no sustained response; (iii) refractory hypoxemia with PAH; (iv) death or redirection of care.
- **Rate: rapid, hours.** "*newborns with AcDys invariably die within the first hours after birth*" (Vincent 2019). Documented examples: death at 4 hours (Szafranski 2024); "shortly after birth" (Oneto 2019); "death in the first few hours of life" (Gillespie 2004).
- **Course: fixed structural lesion with acute lethal decompensation** — not episodic, relapsing or progressive in the degenerative sense. The lung cannot improve because the developmental window has closed.
- **Duration: self-limited by death**; no chronic phase.
- **Apparent exceptions.** Vincent 2019 note three infants who survived several weeks (19 days, 20 days, 3 months) on ventilation and three alive at 6, 15 and 26 months — but these "*were classified as CAD or incomplete AcDys*", i.e. longer survival argues for a less complete arrest or a different diagnosis. Langenstroer et al. (*AJP Rep* 2013;3(1):9–12, PMID 23943701) report "*a male infant who lived 20 days with intensive support*". DeBoer 2012: one twin "*expired several hours after birth, and twin B was sustained by … (ECMO) support*".

**Patterns.**
- **Remission:** none. No spontaneous or treatment-induced remission has been reported.
- **Critical periods:** the only window of biological opportunity is **weeks 8–16 of gestation** (pseudoglandular branching), which is inaccessible to any current intervention. The actionable windows are therefore informational, not therapeutic: prenatal/preconception genetic counselling and testing in a known family, and rapid postnatal genomic diagnosis to inform goals-of-care decisions.

---

## 9. Inheritance and Population

**Epidemiology.**
- **Prevalence/incidence: unknown.** "*The incidence of congenital acinar dysplasia is unknown and underreported, as the only definitive method of diagnosing AcDys is by autopsy*" (Oneto & Poppiti 2019). The Orphanet-derived description of the parent entity reads "extremely rare with unknown prevalence."
- **Case counts.** Vincent et al. 2019 trace the literature: first described by Rutledge & Jensen 1986 (*Hum Pathol* 1986;17(12):1290–1293, PMID 3793091 — "*deranged air spaces lined by ciliated bronchial epithelium, without development of alveoli*"), **18 cases through 2016**, then 26 further individuals in the Karolak 2019 cohort (14 AcDys, 2 CAD, 10 other PH).
- **FGFR2-specific: a single published patient worldwide** (Barnett 2016). No second family has been reported; targeted searches for 2023–2026 FGFR2 AcDys cases returned none.

**Genetic parameters (FGFR2 form).**
- **Inheritance pattern: autosomal recessive.** The variant "*contributes to ectrodactyly and acinar dysplasia only in homozygosity*" (Barnett 2016). Vincent et al.'s Table 1 likewise records FGFR2 (and FGF10) under a recessive mode for AcDys — in contrast to the monoallelic mode under which FGFR2 appears on every Genomics England panel (craniosynostosis, limb, fetal anomalies), which reflects the activating-variant syndromes.
- **Penetrance:** presumed complete in homozygotes (1/1 reported), but **uninformative from n=1**. Heterozygotes (obligate carrier parents in a consanguineous union) were not reported to have lung disease.
- **Expressivity:** cannot be assessed from a single case.
- **Genetic anticipation:** not applicable (no repeat expansion).
- **Germline mosaicism:** not reported.
- **Founder effects:** none known; the variant was novel at publication.
- **Consanguinity:** **central to the only reported case** — a consanguineous union (Barnett 2016). This is the expected ascertainment context for a rare recessive LOF allele.
- **Carrier frequency:** **not retrievable** (no gnomAD figure obtained in this session).
- For the **parent disease**, inheritance is genetically heterogeneous: TBX4/FGF10-related AcDys involves heterozygous coding variants, often with a second non-coding hypomorphic enhancer variant in trans ("complex compound inheritance", Karolak 2019), and de novo events occur (Szafranski 2024: TBX4 c.728A>C p.Asn243Thr "*arose de novo on paternal chromosome 17*"). Familial recurrence of AcDys is documented (DeBoer 2012, identical twins plus an earlier affected sibling; recurrence "up to 40%" in that report, with the authors suggesting autosomal recessive inheritance).

**Population demographics.**
- **Ethnic/geographic distribution:** no population clustering reported for FGFR2 acinar dysplasia. Cases of AcDys generally are reported from North America, Europe and Australasia; the Karolak 2019 cohort was multinational.
- **Variant geography:** p.R255Q has been reported once; no geographic distribution can be stated.
- **Sex ratio:** for AcDys/CPAM type 0, "*It has a high prevalence among female newborns (9:1 ratio)*" (Oneto & Poppiti 2019, citing DeBoer 2012). This conflicts with Vincent 2019's "*Males and females are both affected*". A targeted Europe PMC search for sex-distribution statements in acinar dysplasia returned no further supporting data. The 9:1 figure should be regarded as **low-confidence, derived from a small historical case series**, and there is no sex-ratio information for the FGFR2 subtype.
- **Age distribution:** uniformly neonatal; essentially all affected individuals present and die in the newborn period.

---

## 10. Diagnostics

**The central diagnostic fact:** AcDys is a **histopathological diagnosis, usually post-mortem**, with genetics as confirmation and counselling tool. "*the only definitive method of diagnosing AcDys is by autopsy*" and "*There are no specific prenatal tests, including fetal karyotype and imaging studies, which can help with the diagnosis*" (Oneto & Poppiti 2019). "*The diagnosis of acinar dysplasia was unexpectedly made at autopsy*" (Gillespie 2004).

**Clinical tests.**
- *Laboratory:* no specific blood/urine test exists. Arterial blood gases document severe refractory hypoxemia/hypercapnia (HP:0012418 Hypoxemia). No diagnostic enzyme assay. No LOINC-coded disease-specific test.
- *Biomarkers:* **none validated.** No FDA/BEST biomarker exists. **TMEM100** immunohistochemistry on lung tissue is an emerging research-grade tissue marker in LLDD (Szafranski 2024; Bzdęga 2025, PMID 40145339) — it is diminished in TBX4/FGF10/FOXF1-related LLDD lungs; it has not been assessed in FGFR2-mutant lung.
- *Imaging:* chest radiography shows small lungs/diffuse opacification and complications (pneumothorax) but is not diagnostic; echocardiography documents pulmonary hypertension and excludes structural heart disease. No RadLex-coded specific sign. Antenatal imaging is explicitly unhelpful (Oneto 2019).
- *Functional/electrophysiology:* not applicable.
- *Biopsy/pathology — the diagnostic test.* Vincent et al. give practical guidance: "*An adequate-sized biopsy should be obtained, from two separate sites if possible, and inflated with formalin*", warning that shallow biopsies miss airways and that "*Seemingly negative biopsies have been found to have ACDMPV at autopsy*". Diagnostic microscopic features: predominance of bronchial/bronchiolar structures in abundant loose mesenchyme; acinar structures essentially absent and no alveoli (Vincent 2019); "*irregular tubules lined by pseudostratified to simple columnar epithelium with rare alveolar sacs consistent with the late pseudoglandular (pre-acinar) stage*", with hyaline membranes, septal fibrosis, immature peribronchial cartilage, appropriate accompanying vessels and normal lymphatics (Oneto & Poppiti 2019). Gross: small, firm, hypoplastic lungs; lung-to-body-weight ratio **<0.012** at ≥28 weeks' gestation (**<0.015** below 28 weeks), a criterion that is "*not reliable*" when edema or hemorrhage is present (Vincent 2019).

**Genetic testing.**
- *Recommended approach (Vincent 2019 algorithm for AcDys/CAD/unspecified PH, since "features often overlap considerably"):* **array CGH** for TBX4 (17q23.2) and FGF10 (5p12) CNVs → **trio exome sequencing or an NGS panel** → **WGS** to capture the ~200-kb lung-specific enhancer upstream of TBX4. Sanger sequencing plus array CGH of TBX4 if there is a family history of PAH; FGF10 coding analysis if there is a family history of LADD or ALSG. **And specifically for this disease: "*In cases of syndromic LLDD with coexisting limb abnormalities, we recommend screening FGFR2 using targeted methods*."** Turnaround "*between a few days and a few weeks*"; variants interpreted per **ACMG/AMP**.
- *Sample:* "*fresh blood sample*" is optimal; biopsy or autopsy tissue is usable, and "*fresh-frozen tissue provides better quality of nucleic acids*" (Vincent 2019). This matters because the diagnosis is often made after death.
- *WGS utility:* high — it captures coding variants, CNVs and the non-coding enhancer variants central to the complex-compound-inheritance model (Karolak 2019; Vincent 2019).
- *WES utility:* high and historically decisive — WES plus SNP array identified the FGFR2 variant in the index case (Barnett 2016). Trio design is preferred to detect de novo events (cf. Szafranski 2024).
- *Gene panels:* AcDys-relevant content is TBX4, FGF10, FGFR2, FOXF1 (for ACDMPV), plus surfactant genes and NKX2-1 for differentials. **Caution:** FGFR2 is **not** on any Genomics England respiratory/ILD panel (23 FGFR2 panel entries checked; none pulmonary — PanelApp API, retrieved), so a standard UK-style ILD panel will not cover it. A secondary source indicates an Australian ILD/pulmonary fibrosis panel includes FGFR2 at **Amber/moderate** evidence on the strength of the single Barnett report.
- *Single-gene testing:* targeted FGFR2 sequencing is appropriate when AcDys coexists with limb anomalies (Vincent 2019), and for cascade/carrier testing in a family with a known variant.
- *CMA:* indicated — detects TBX4/FGF10 deletions and would detect a 10q26 deletion encompassing FGFR2.
- *Karyotype:* low yield; "fetal karyotype" explicitly unhelpful for diagnosis (Oneto 2019). *FISH:* only for confirming a known CNV. *mtDNA testing, repeat-expansion testing:* not applicable.

**Omics-based diagnostics.** None clinically validated. Research-level: lung tissue transcriptomics + IHC (TMEM100) in LLDD (Karolak 2022; Bzdęga 2025). No proteomic, metabolomic, epigenomic or liquid-biopsy test exists for this disease.

**Clinical criteria and differential diagnosis.** There are no society diagnostic criteria, no DSM/ICD operational definition. AcDys is "*a diagnosis of exclusion from other diffuse embryologic lung abnormalities with identical clinical presentations that are, however, histopathologically distinct*" (Oneto & Poppiti 2019). The differential, with distinguishing features:

| Condition | Distinguishing feature |
|---|---|
| **ACDMPV** (alveolar capillary dysplasia with misalignment of pulmonary veins; FOXF1, 16q24.1) | thickened septa **without capillaries**, thick-walled pulmonary veins accompanying arteries, dilated lymphatics; arrest at canalicular stage (18–24 wks). FOXF1 explains ~90% of molecularly tested cases (Vincent 2019) |
| **Congenital alveolar dysplasia (CAD)** | canalicular-stage arrest; thickened septa **without mature collagen and very large capillaries**; lung weight normal or increased from congestion; death over weeks–months rather than hours (Oneto 2019; Vincent 2019) |
| **Primary/secondary pulmonary hypoplasia** | low lung/body weight ratio without the pseudoglandular architectural arrest; often with oligohydramnios/CDH |
| **CPAM types 1–4** | focal/cystic lesions, not diffuse bilateral arrest; type 1 associated with **KRAS** mutations (Nelson ND et al. *Mod Pathol* 2022, PMID 35794233; Windrich J et al. *Am J Respir Crit Care Med* 2024, PMID 38377348) |
| **Surfactant dysfunction disorders** (SFTPB, SFTPC, ABCA3) and **NKX2-1**-related ultra-severe chILD | different histology; NKX2-1 variants in ultra-severe chILD reported by Soreze YD et al. 2025 (PMID 41417852) |
| **PPHN / other causes of neonatal hypoxemic respiratory failure** | normal lung architecture; see Wambach JA, Cole FS, Nogee LM, *Clin Perinatol* 2026;53(2):381–401 (PMID 42276726) on distinguishing common from rare genetic causes and the "*timing of genetic testing*" |

Crucially, "*Clinically, however, it is not possible to differentiate these disorders from AcDys*" (Oneto & Poppiti 2019) — histology is obligatory.

**Screening.** No newborn screening (the disease declares itself at birth and is untreatable). No population carrier screening. **Cascade/targeted family testing** is the applicable modality: once a familial FGFR2 variant is known, carrier testing of parents and at-risk relatives and prenatal/preimplantation testing become possible (see §13).

**NCIT terms (verified via OLS4):** NCIT:C25153 Autopsy; NCIT:C51748 Lung Biopsy; NCIT:C101295 Whole Exome Sequencing; NCIT:C101294 Whole Genome Sequencing.

---

## 11. Outcome / Prognosis

**Survival and mortality.** Uniformly fatal in the neonatal period. "*newborns with AcDys invariably die within the first hours after birth*" (Vincent 2019); "*The prognosis is fatal with most babies dying within hours or days of birth from refractory respiratory insufficiency*" (Oneto & Poppiti 2019); the condition is "*a malformation of the lungs resulting in respiratory insufficiency incompatible with life*" (Oneto & Poppiti 2019). Documented survival times in retrieved reports: ~4 hours (Szafranski 2024), "shortly after birth" (Oneto 2019), hours (Gillespie 2004), 20 days with intensive support (Langenstroer 2013), and in DeBoer's twins one died within hours while the co-twin was sustained on ECMO. Longer survivors in Vincent's series (19 d, 20 d, 3 mo; and three alive at 6, 15, 26 months) were reclassified as CAD or incomplete AcDys. **5-year and 10-year survival: effectively 0%** for complete AcDys; no actuarial life-expectancy data exist. Disease-specific mortality is ~100% and is directly attributable to the lung lesion.

**Morbidity and function.** Not meaningfully measurable given the time course. No GBD estimate, no ICF disability coding, no EQ-5D/SF-36/PROMIS data exist for this disease. The morbidity that is documented is intensive and short: intubation from birth, high mean airway pressure and FiO₂ 1.0, surfactant, bilateral pneumothorax evacuation, chest compressions, epinephrine, vasopressors, iNO, prostaglandin E trial and pericardiocentesis in a four-hour life (Szafranski 2024).

**Complications.** Pneumothorax/air leak; refractory pulmonary arterial hypertension (91%; Vincent 2019); right heart failure; hypoxic end-organ injury (intraventricular hemorrhage in Oneto 2019); ECMO-associated complications in those cannulated.

**Recovery potential.** **None.** The lesion is a completed failure of organogenesis; no treatment can generate acini postnatally.

**Prognostic factors.** The only meaningful prognostic discriminator identified in the literature is **the completeness of the developmental arrest**: true/complete AcDys dies in hours, whereas "incomplete AcDys" or CAD may survive weeks to months (Vincent 2019). Presence of PAH and its refractoriness track with early death. No molecular prognostic biomarker exists; whether FGFR2 genotype confers a different course from TBX4/FGF10 genotype is **unknown** (n=1).

---

## 12. Treatment

**There is no disease-modifying treatment, and no therapy alters survival.** "*There is no cure and clinical treatment is supportive until death of the infant*" (Langenstroer 2013, PMID 23943701). Vincent et al. state the core clinical reality: "*Despite treatment with inhaled nitric oxide, high-frequency oscillatory ventilation, and extracorporeal membrane oxygenation, hypoxemia remains refractory.*" Oneto & Poppiti add that AcDys "*should be suspected in neonates with severe respiratory distress who do not respond to supportive treatment with mechanical ventilation and extracorporeal membrane oxygenation (ECMO)*" — i.e. treatment failure is itself a diagnostic clue.

**Pharmacotherapy (all supportive/ineffective for the underlying lesion).**
- **Exogenous surfactant** — given empirically for neonatal respiratory failure; no benefit in AcDys (early surfactant given in Szafranski 2024; death at 4 h). NCIT: no clean therapy term retrieved (searching "Pulmonary Surfactant" in NCIT returns surfactant *proteins*, e.g. NCIT:C189755, not the therapeutic).
- **Inhaled nitric oxide** — pulmonary vasodilator for the PAH component; ineffective (Vincent 2019; used in Szafranski 2024). CHEBI:16480 nitric oxide; NCIT:C695 Nitric Oxide.
- **Prostaglandin E** — trialled in Szafranski 2024 without benefit.
- **Vasopressors, epinephrine, bicarbonate, calcium gluconate** — resuscitative (Szafranski 2024).
- **Antibiotics** — empirical for presumed sepsis in the undifferentiated neonate.
- **Pharmacogenomics:** not applicable; no PharmGKB/CPIC guidance pertains.

**Advanced therapeutics.** No gene therapy, cell therapy, RNA-based therapy, targeted therapy or immunotherapy exists or is in trial for this disease. Conceptually, a loss-of-function receptor defect whose critical window closed at ~16 weeks' gestation is not a plausible postnatal gene-therapy target; any future approach would have to be prenatal. No relevant NCT records were found (ClinicalTrials.gov API: "lethal lung developmental disorder" → 0 studies; "acinar dysplasia" → 1 observational database, NCT03044769, status UNKNOWN).

Of note for FGFR2 pharmacology generally: small-molecule **FGFR inhibitors** exist (oncology), but they are irrelevant here and directionally wrong — this disease is caused by *reduced* FGFR2 signalling.

**Surgical and interventional.** Chest tube placement for pneumothorax (Oneto 2019); ECMO cannulation (DeBoer 2012; Vincent 2019) — NCIT:C171507 Extracorporeal Membrane Oxygenation; mechanical ventilation including HFOV — NCIT:C70909 Mechanical Ventilation. **Lung transplantation** (NCIT:C15274) is not described as an option in any retrieved source for AcDys; the practical barriers (hours-long survival window, neonatal donor scarcity) are self-evident, and Vincent et al. do not mention it.

**Supportive and rehabilitative.** The realistic standard of care is **comprehensive supportive/palliative neonatal care with early goals-of-care discussion** once histology or genetics establishes the diagnosis — in Szafranski 2024 the parents elected to redirect care at four hours. Rehabilitation is not applicable. NCIT:C15292 Palliative Therapy (exact synonym "palliative care").

**Treatment outcomes.** Response rate to all modalities: effectively **0%** for survival. Adverse events are those of maximal neonatal intensive care (barotrauma/air leak, ECMO-associated bleeding and thrombosis); no disease-specific FAERS signal applies.

**Treatment strategy / algorithms.** No guideline-endorsed treatment algorithm exists. The de facto pathway is: resuscitate and stabilise → escalate (HFOV, iNO, consider ECMO) → **diagnose** (lung biopsy or autopsy histology plus rapid trio genome/exome and array CGH) → **reframe to palliative care and genetic counselling** when AcDys is confirmed. Oneto & Poppiti note there are "*no evidence-based management protocols for following pregnancies*". Personalised/genotype-guided therapy does not exist for this disease; genotype's value is prognostic and reproductive, not therapeutic.

---

## 13. Prevention

**Primary prevention.** No vaccination, no modifiable risk factor, no behavioural or environmental intervention. The only primary-prevention levers are **reproductive**: in a family with an identified biallelic FGFR2 variant, carrier identification plus prenatal diagnosis or preimplantation genetic testing can prevent recurrence. Note the precedent in the sister disease: in a TBX4 family, "*Preimplantation genetic testing detected the variant in 7 of 10 embryos*" (Thiruvenkataramani RP et al. *Front Pediatr* 2026;14:1816836, PMID 42991514) — demonstrating that PGT is operationally used in this disease group. (NCIT returned no term for "Preimplantation Genetic Diagnosis/Testing" in this session.)

Where consanguineous union is the risk context, **community genetics and premarital/preconception counselling** are the generic public-health analogues, though no AcDys-specific program exists.

**Secondary prevention (early detection).** Essentially unavailable: "*There are no definitive diagnostic tests which can be done prenatally*" and no antenatal imaging or karyotype test helps (Oneto & Poppiti 2019). In a family with a known variant, **targeted prenatal molecular testing (CVS/amniocentesis)** is the exception that works. Rapid postnatal genomic testing is "secondary prevention" only in the sense of preventing futile escalation and enabling timely palliative care.

**Tertiary prevention.** Limited to avoiding iatrogenic harm and futile intensive care once the diagnosis is secure, and to managing air leak and PAH symptomatically.

**Immunization.** Not applicable.

**Screening programs.** No newborn screening (untreatable, lethal before any screening result could return); no population carrier screening. **Cascade testing** of relatives is appropriate after a familial variant is identified.

**Risk stratification.** Family history of AcDys/LLDD, consanguinity, and a prior affected pregnancy define the high-risk group. DeBoer et al.'s observation of recurrence "up to 40%" in CPAM type 0 families (PMID 22413819) and their suggestion of autosomal recessive inheritance argue for treating any recurrence as potentially Mendelian and testing accordingly.

**Counselling.** **Genetic counselling** (NCIT:C15240) is the single most valuable intervention available to these families. Content: for a confirmed homozygous FGFR2 variant in a consanguineous couple, autosomal recessive inheritance with a **25% recurrence risk** per pregnancy (this figure follows from the recessive model stated by Barnett 2016; I could not retrieve a counselling statement in the paper itself), carrier status of both parents, availability of prenatal diagnosis and PGT, and the uniformly lethal prognosis. Counsel explicitly that heterozygous carriers are not expected to have lung disease, and that the family's risk architecture differs fundamentally from the dominant FGFR2 craniosynostosis syndromes. Where the diagnosis is AcDys without a molecular cause, counselling must convey uncertainty: "*The recurrence risk is unknown, and there are no evidence-based management protocols for following pregnancies*" (Oneto & Poppiti 2019).

**Public health and prophylaxis.** No public health, environmental or prophylactic intervention applies.

---

## 14. Other Species / Natural Disease

- **Taxonomy.** Human disease: *Homo sapiens* (**NCBITaxon:9606**). Experimental species: *Mus musculus* (**NCBITaxon:10090**), *Danio rerio* (**NCBITaxon:7955**). (IDs verified via OLS4.)
- **Orthologous gene.** Mouse **Fgfr2**, **MGI:95523**, NCBI Gene **14183**, chromosome 7 (Chr7:129,764,181–129,868,538, minus strand, GRCm39; 73.19 cM) — MGI record retrieved. MGI records "406 phenotypes from 29 alleles in 38 genetic backgrounds" and 77 total mutations/alleles, with the summary: "*Mice homozygous for null mutations die as embryos. Isoform IIIb deficient mutants die at birth with defects in multiple organs and tissues. Isoform IIIc deficient mutants have defects in osteoblast and chondrocyte lineages, producing dwarfism.*"
- **Breed (VBO).** Not applicable — no breed-associated form identified.
- **Naturally occurring disease in other species.** **No naturally occurring FGFR2-related acinar dysplasia has been reported in any non-human species.** A Europe PMC search for acinar dysplasia with animal terms returned 81 loosely-matching hits, of which only one described a non-human case: a 2026 report of "Developmental lung disease with associated pulmonary hypertension in a Sphynx kitten" (*Felis catus*, **NCBITaxon:9685**; PMID 42851581), in which "*Histopathological findings were most consistent with DLD with diffuse acinar underdevelopment*". That report does not use the term acinar dysplasia and no genetic cause is attributed; it is a **phenotypic analogue, not an established animal homologue**. No OMIA entry for acinar dysplasia was retrieved.
- **Veterinary relevance.** Negligible — no recognised veterinary disease burden.
- **Comparative biology.** The *pathway* is deeply conserved, and that is where the comparative value lies. Fgf10/Fgfr2b loss causes lung agenesis in mouse (see §15), a far more severe phenotype than the human pseudoglandular arrest — consistent with the human variant being a **partial** rather than complete LOF, and with genuine species differences. Danopoulos et al. document several: "*Unlike mouse where Fgf10 expression increases during the pseudoglandular stage, in humans, FGF10 expression was stable in the pseudoglandular stage and increased significantly in the canalicular stage*"; in mouse "*Fgf10 is highly expressed in the mesenchyme adjacent to the epithelial tips*" whereas in humans "*FGF10+ cells are found dispersed throughout the mesenchyme*"; human distal tips carry SOX2/SOX9 double-positive progenitors absent in mouse; and FGF10 "*induces distal bud cysting and inhibits branching in human lung explants*". They conclude "*it is still unclear whether another FGF ligand or a combination of ligands plays the role in human lung branching that FGF10 plays in mouse lung branching*" — a direct caution against reading mouse Fgfr2 phenotypes as a one-to-one model of the human disease. Deeper conservation: Fgf10 "*exhibits striking functional similarity to Drosophila branchless*" (Min H et al. *Genes Dev* 1998;12(20):3156–3161, PMID 9784490).
- **Transmission / zoonosis.** Not applicable — non-infectious Mendelian disorder.

---

## 15. Model Organisms

**No model has been made of the human FGFR2 p.R255Q allele.** There is no published knock-in mouse, zebrafish, organoid or iPSC model of FGFR2-related acinar dysplasia. What exists is a mature set of **mouse Fgfr2/Fgf10 pathway models** that establish the mechanism, and whose phenotypes bracket the human disease.

| Model | Allele type | Lung phenotype | Limb phenotype | Reference |
|---|---|---|---|---|
| **Fgfr2 null** | constitutive KO | embryonic lethal before lung formation — "*Homozygous mutant embryos died a few hours after implantation*" | n/a | Arman E et al. *PNAS* 1998;95(9):5082–5087, **PMID 9560232** |
| **Fgfr2-IIIb (FGFR2b) null** | isoform-specific KO | **lung agenesis**; mice "*have severe defects of the limbs, lung and anterior pituitary gland*"; "*The development of these structures appears to initiate, but then fails with the tissues undergoing extensive apoptosis*"; also salivary gland, inner ear, teeth, skin, skull defects | severe limb defects | De Moerlooze L et al. *Development* 2000;127(3):483–492, **PMID 10631169** |
| **FgfR2-IIIb⁻/⁻lacZ** | isoform-specific KO | "*agenesis of the lungs, anterior pituitary, thyroid, teeth, and limbs*"; dysgenesis of kidney, salivary, adrenal, thymus, pancreas, skin, otic vesicle, stomach, hair follicles | limb agenesis; acts "*upstream of Shh and Fgf4*", required for bud maintenance not induction | Revest JM et al. *Dev Biol* 2001;231(1):47–62, **PMID 11180951** |
| **Fgfr2 ΔIgIII** | Ig-domain deletion (directly relevant — the domain mutated in the patient) | — | "*Fgfr2(ΔIgIII/ΔIgIII) embryos do not form limb buds*"; "*the expression of Fgf8 … is absent in the mutant presumptive limb ectoderm*" | Xu X et al. *Development* 1998;125(4):753–765, **PMID 9435295** |
| **Dominant-negative FGFR transgenic (lung-targeted)** | transgenic | "*instead of normally developed lungs they had two undifferentiated epithelial tubes*"; "*the dominant negative FGF receptor completely blocked airway branching and epithelial differentiation*" | n/a | Peters K et al. *EMBO J* 1994;13(14):3296–3301, **PMID 8045260** |
| **Conditional epithelial Fgfr2 deletion (after bud initiation)** | conditional KO | disrupted lobe organisation, "*small epithelial outgrowths that arose arbitrarily along the main bronchi*"; increased cell death; proximal marker expanded distally | n/a | Abler LL, Mansour SL, Sun X. *Dev Dyn* 2009;238(8):1999–2013, **PMID 19618463** |
| **Conditional mesenchymal Fgf10 deletion** | conditional KO | "*Inactivation of Fgf10 in lung mesenchyme resulted in smaller lobes with a reduced number of branches*" | n/a | Abler 2009, PMID 19618463 |
| **Fgf10 null** | constitutive KO | "*Fgf10-/- mice died at birth due to the lack of lung development*" | "*complete truncation of the fore- and hindlimbs*" | Sekine K et al. *Nat Genet* 1999;21(1):138–141, **PMID 9916808** |
| **Fgf-10 null (independent)** | constitutive KO | "*perinatal lethality associated with complete absence of lungs*" | "*Limb bud initiation was abolished*" | Min H et al. *Genes Dev* 1998;12(20):3156–3161, **PMID 9784490** |
| **Postnatal FGFR inhibition (inducible dominant-negative)** | inducible transgenic | "*activation of the transgene in the postnatal period did not alter alveolarization, lung size, or histology*", whereas prenatal inhibition caused emphysema — defines the prenatal critical window | n/a | Hokuto I, Perl AK, Whitsett JA. *J Biol Chem* 2003;278(1):415–421, **PMID 12399466** |
| **Tbx4/Tbx5 compound mutants** | conditional KO | "*Mutants deficient in Tbx4 and Tbx5 show severely reduced lung branching at mid-gestation*"; "*Tbx4 and Tbx5 interact with Fgf10*" | n/a | Arora R, Metzger RJ, Papaioannou VE. *PLoS Genet* 2012;8(8):e1002866, **PMID 22876201** |

**Phenotype recapitulation.** The mouse models reproduce the *mechanism* (epithelial FGFR2b signal required for branching; apoptosis of the arrested epithelium; parallel limb requirement via the AER) but **over-shoot the human phenotype**: null alleles give lung and limb *agenesis*, whereas the human homozygous missense partial-LOF gives pseudoglandular arrest with ectrodactyly. The combination of lung + limb defects in the same Fgfr2-IIIb animals is a striking match for the human lung + ectrodactyly syndrome and is probably the strongest supporting evidence for causality beyond the index family. The conditional post-initiation deletions (Abler 2009) are the closest phenocopy of a hypomorphic human allele.

**Limitations.** (i) No p.R255Q knock-in exists, so allele-specific severity is untested. (ii) Mouse–human divergence in FGF10/FGFR2 lung biology is substantial and documented (Danopoulos 2019 — timing of FGF10 expression, mesenchymal distribution, SOX2/SOX9 tip progenitors, opposite effect of FGF10 on human explants). (iii) Constitutive nulls die too early (Fgfr2 null dies at implantation) to model the lung lesion. (iv) Pulmonary hypertension and the TMEM100 endothelial axis are not addressed by any Fgfr2 model retrieved. (v) **No zebrafish, Drosophila, C. elegans, organoid, iPSC or cell-line model of this disease was identified.**

**Research applications.** These models support study of branching morphogenesis, proximal–distal patterning, epithelial progenitor maintenance, AER maintenance, and the prenatal critical window for FGFR signalling (Hokuto 2003). Human-side resources that could be leveraged: the human fetal lung cell atlas (He P et al. *Cell* 2022;185(25):4841–4860.e25, **PMID 36493756**) for cell-type-resolved FGFR2 expression, and human fetal lung explants/organoids (used in Danopoulos 2019).

**Resources.** MGI (Fgfr2 = **MGI:95523**, 29 alleles with phenotype data, 77 mutations/alleles total); IMPC/KOMP/IMSR for allele availability (not queried in this session); Alliance of Genome Resources for orthology. No AcDys-specific model repository exists.

---

## Evidence Summary and Confidence Assessment

| Claim | Evidence type | Strength |
|---|---|---|
| FGFR2 homozygous p.R255Q causes acinar dysplasia + ectrodactyly | Human clinical, **n=1 family**, WES + SNP array + functional assays (Barnett 2016, PMID 27323706) | **Moderate** — single report; independently cited as the basis for the FGFR2–AcDys link by Vincent 2019 (PMID 31189067) and Danopoulos 2019 (PMID 30930931); rated Amber/moderate on at least one diagnostic panel |
| Mechanism is partial loss of FGFR2 function, recessive | Human functional + computational (Barnett 2016 abstract) | **Moderate**; assay detail unverified (full text inaccessible this session) |
| FGFR2b signalling is required for lung branching and limb maintenance | Model organism (mouse), multiple independent alleles | **Strong** (PMIDs 10631169, 11180951, 9435295, 8045260, 19618463, 9916808, 9784490) |
| AcDys = pseudoglandular arrest, lethal within hours, PAH in 91% | Human clinical/pathology, case series + review | **Strong** (PMIDs 31189067, 31641660) |
| Heterozygous FGFR2 SNVs/CNVs cause AcDys | Asserted in a review abstract (PMID 38044468) but citations do not support it; no such patient retrieved | **Weak / unsubstantiated** |
| Female predominance 9:1 in AcDys | Single small case series (PMID 22413819) quoted in a case report (PMID 31641660); contradicted by PMID 31189067 | **Weak** |
| TMEM100 involvement | Human tissue transcriptomics/IHC, but in TBX4/FGF10/FOXF1 cases, **not FGFR2** | **Moderate for the pathway, absent for FGFR2** |

### Retrieval gaps in this session (stated rather than filled)
Full texts of Barnett 2016 (*Hum Mutat*; Wiley 403, CORE 403, PubMed cookie wall) and Karolak 2019 (*AJHG*; PMC reCAPTCHA, Cell 403, HAL bot-block, Europe PMC fullTextXML HTTP 500) could not be opened, so: the proband's sex, age at death, full malformation list, parental genotypes, the cDNA/genomic variant coordinates, in-silico scores, allele frequency, and the identity and results of the functional assays are **not reported here**. ClinVar and gnomAD could not be queried (NCBI bot-challenge), so no ACMG/AMP classification or population frequency is given. The WHO ICD-11 API returned 401, so the ICD-11 title/MMS code behind foundation entity 1890124170 is unverified. No Orphanet ORPHA code for acinar dysplasia was retrieved.

---

### Sources

- [Barnett et al. 2016, Hum Mutat (PMID 27323706)](https://doi.org/10.1002/humu.23032) · [Karolak et al. 2019, AJHG (PMID 30639323)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6369446) · [Vincent et al. 2019, AJRCCM (PMID 31189067)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6888654/) · [Oneto & Poppiti 2019, Autops Case Rep (PMID 31641660)](https://www.autopsyandcasereports.org/article/doi/10.4322/acr.2019.119) · [Szafranski et al. 2024, Pediatr Dev Pathol (PMID 38044468)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11087193/) · [Danopoulos et al. 2019, Front Genet (PMID 30930931)](https://www.frontiersin.org/articles/10.3389/fgene.2019.00170/full) · [Wade et al. 2022, EJHG (PMID 33967277)](https://www.nature.com/articles/s41431-021-00902-0) · [Töpfer et al. 2026, Front Pediatr](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2026.1850899/xml) · [NORD/MONDO acinar dysplasia](https://rarediseases.org/mondo-disease/acinar-dysplasia/) · [EBI OLS4 (MONDO/HP/GO/CL/UBERON/NCIT/CHEBI/NCBITaxon)](https://www.ebi.ac.uk/ols4) · [HGNC REST (FGFR2)](https://rest.genenames.org/fetch/symbol/FGFR2) · [MGI Fgfr2 MGI:95523](https://www.informatics.jax.org/marker/MGI:95523) · [Genomics England PanelApp FGFR2](https://panelapp.genomicsengland.co.uk/api/v1/genes/FGFR2/) · [ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.cond=acinar%20dysplasia) · Europe PMC REST (bibliographic verification for PMIDs 9560232, 10631169, 11180951, 9435295, 8045260, 19618463, 9916808, 9784490, 12399466, 22876201, 12591959, 25772309, 7719344, 3793091, 22413819, 23943701, 15174801, 35648090, 36493756, 40145339, 42276726, 42991514, 42851581)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 21 |
| Quoted claims found in source | 12 |
| Quoted claims **not** found in source | 9 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 42 |
| On topic | 12 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

8 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31641660`: "*A lethal, developmental lung malformation resulting in neonatal respiratory insufficiency. … It can be caused by mutations in FGF10, FGFR2 or TBX4*"
  - closest text in source: "Congenital acinar dysplasia is a lethal, developmental lung malformation resulting in neonatal respiratory insufficiency"
- `PMID:31189067` *(abstract only)*: "*variably termed in the past as acinar aplasia and cystic pulmonary airway malformation type 0*"
  - closest text in source: "On the basis of histopathological appearance at lung biopsy or autopsy, they have been termed: alveolar capillary dysplasia with misalignment of the pulmonary veins, acinar dysplasia, congenital alveolar dysplasia, and other unspecified primary pulmonary hypoplasias"
- `PMC:PMC6888654` *(abstract only)*: "*variably termed in the past as acinar aplasia and cystic pulmonary airway malformation type 0*"
  - closest text in source: "On the basis of histopathological appearance at lung biopsy or autopsy, they have been termed: alveolar capillary dysplasia with misalignment of the pulmonary veins, acinar dysplasia, congenital alveolar dysplasia, and other unspecified primary pulmonary hypoplasias"
- `PMID:38044468` *(abstract only)*: "*in patients with AcDys due to heterozygous single-nucleotide variants (SNVs) or copy-number variant (CNV) deletions involving TBX4, FGF10, or FGFR2*"
  - closest text in source: "Recently, abnormalities of TBX4-FGF10-FGFR2-TMEM100 signaling regulating lung development have been reported in patients with AcDys due to heterozygous single-nucleotide variants or copy-number variant deletions involving TBX4, FGF10, or FGFR2"
- `PMC:PMC11087193` *(abstract only)*: "*in patients with AcDys due to heterozygous single-nucleotide variants (SNVs) or copy-number variant (CNV) deletions involving TBX4, FGF10, or FGFR2*"
  - closest text in source: "Recently, abnormalities of TBX4-FGF10-FGFR2-TMEM100 signaling regulating lung development have been reported in patients with AcDys due to heterozygous single-nucleotide variants or copy-number variant deletions involving TBX4, FGF10, or FGFR2"
- `PMID:30930931` *(abstract only)*: "*stronger expression of FGFR2 in the distal epithelium as compared to proximal epithelium*"
  - Text part not found as substring: '*stronger expression of FGFR2 in the distal epithelium as compared to proximal epithelium*' (note: only abstract available for PMID:30930931, full text may contain this excerpt)
- `PMC:PMC6423913` *(abstract only)*: "*stronger expression of FGFR2 in the distal epithelium as compared to proximal epithelium*"
  - Text part not found as substring: '*stronger expression of FGFR2 in the distal epithelium as compared to proximal epithelium*' (note: only abstract available for PMID:30930931, full text may contain this excerpt)
- `PMID:42991514` *(abstract only)*: "*Preimplantation genetic testing detected the variant in 7 of 10 embryos*"
  - closest text in source: "Preimplantation genetic testing detected the variant in seven of 10 embryos"
- `PMID:9784490` *(abstract only)*: "*exhibits striking functional similarity to Drosophila branchless*"
  - closest text in source: "The pulmonary phenotype of Fgf-10(-/-) mice is strikingly similar to that of the Drosophila mutant branchless, an Fgf homolog."

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:25772309` (1 mention) - The Fibroblast Growth Factor signaling pathway.
  - shared terms: none
- `PMID:36493756` (2 mentions) - A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates.
  - shared terms: lung

Weighed against this report's own most characteristic terms: `fgfr2`, `acinar`, `lung`, `dysplasia`, `acdy`, `oneto`, `fgf10`, `vincent`, `barnett`, `disease`, `tbx4`, `pulmonary`, `szafranski`, `variant`, `poppiti`, `genetic`, `session`, `limb`, `type`, `lethal`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.4322/acr.2019.119`: "*Congenital acinar dysplasia is a lethal, developmental lung malformation resulting in neonatal respiratory insufficiency. This entity is characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage of development, resulting in the absence of functional gas exchange*"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.3109/15513815.2011.650284`: "*hard to assess due to the rarity of the disease*"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 13 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0600018` (6 mentions) - the report calls it "MONDO"; MONDO calls it **acinar dysplasia caused by mutation in FGFR2**
- `MONDO:0600016` (4 mentions) - the report calls it "acinar dysplasia", "MONDO (parent)"; MONDO calls it **acinar dysplasia**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006915` (1 mention) - the report calls it "apoptosis"; GO calls it **apoptotic process**, and lists "apoptosis" among its other names
- `UBERON:0002048` (1 mention) - the report calls it "Primary: lung"; UBERON calls it **lung**
- `NCIT:C15240` (1 mention) - the report calls it "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0600016` - called "acinar dysplasia", "MONDO (parent)"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`, `UMLS`, `MGI`, `Chr7`.