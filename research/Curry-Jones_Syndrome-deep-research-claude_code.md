---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-28T22:56:20.707910'
end_time: '2026-12-28T23:12:55.401781'
duration_seconds: 994.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Curry-Jones Syndrome
  mondo_id: MONDO:0011134
  category: Mendelian
  causal_genes: SMO
  omim_id: OMIM:601707
  synonyms: Curry-Jones syndrome, somatic mosaic; corpus callosum agenesis-polysyndactyly
    syndrome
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 30
  total_cost_usd: 3.5139378250000006
  session_id: a5d22cc3-cf61-4575-9a3c-d518221b33bb
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Write
  tool_calls: 240
  retrieval_calls: 238
  assistant_text_blocks: 5
citation_count: 37
reference_validation:
  total_references: 99
  verified: 94
  not_found: 5
  unverifiable: 0
  confabulation_rate: 0.051
  quotes_checked: 13
  quotes_valid: 8
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:27236920
  quotes_not_checkable: 1
  relevance_assessed: 94
  on_topic: 20
  off_topic: 8
  off_topic_references:
  - PMC:PMC13230558
  - PMC:PMC12151239
  - PMC:PMC8306115
  - PMC:PMC9068835
  - PMC:PMC5941489
  - PMC:PMC8122153
  - PMC:PMC8302742
  - PMC:PMC6787759
  unresolved_references:
  - PMC:PMC12012111
  - PMC:PMC9325487
  - PMC:PMC7004061
  - PMC:PMC7171178
  - PMC:PMC10772074
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 144
  verified: 100
  not_found: 0
  obsolete: 0
  unverifiable: 39
  confabulation_rate: 0.0
  labels_checked: 99
  labels_matching: 98
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:1030005
    reported_labels:
    - mosaic SMO syndrome
    - OLS4
    ontology_label: mosaic SMO syndrome
  not_configured: 5
  not_configured_terms:
  - OMIM:601707
  - ORPHA:1553
  - MGI:108075
  - Orphanet:1553
  - OMIM:601500
  service_unreachable: 38
  obsolescence_unchecked: 35
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Curry-Jones Syndrome
- **MONDO ID:** MONDO:0011134 (if available)
- **Causal gene(s):** SMO
- **OMIM:** OMIM:601707
- **Synonyms:** Curry-Jones syndrome, somatic mosaic; corpus callosum agenesis-polysyndactyly syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Curry-Jones Syndrome** covering all of the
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

Shell network access needs approval, which isn't available here, so I'll use web search and the page-fetch tool.

Europe PMC returned 79 records, but its `hitCount` says 80, so one record is unaccounted for. The PubMed search lists 10 PMIDs, all of which are already in the Europe PMC set, so it adds none.

**Europe PMC** (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Curry-Jones%20syndrome%22&format=json&pageSize=100&resultType=lite`)

The first fetch was cut off partway, and the rest came from a second read at a later offset. Both are verbatim JSON, so no rows rest on a summary. Titles longer than about 110 characters are truncated with "…".

| # | PMID | PMCID | OA | Year | Title | First author | Journal |
|---|---|---|---|---|---|---|---|
| 1 | 42650885 | PMC13510475 | Y | 2026 | "Characterization of Ocular Developmental Disorders in the Israeli Population: Genotype-Phenotype…" | Rabinovich Y | Biomolecules |
| 2 | 41566980 | PMC12877413 | Y | 2026 | "Happle-Tinschert syndrome in an infant: clinical, radiologic and genetic correlation." | Rodríguez-Sanchez B | Clin Exp Pediatr |
| 3 | 41935204 | PMC13230558 | Y | 2026 | "A neural-symbolic AI agent system for biomedical concept mapping." | Zhang G | NPJ Digit Med |
| 4 | – | PMC11183848 | Y | 2024 | "MDB-24. SHH MEDULLOBLASTOMA WITH SMO MUTATION BEFORE THE AGE OF 5YEARS OLD" | – | Neuro Oncol |
| 5 | 41210224 | PMC12594522 | Y | 2025 | "Towards a WHO classification of genetic tumour syndromes." | Siebert R | Med Genet |
| 6 | – | PMC11183452 | Y | 2024 | "MDB-22. DECIPHERING MEDULLOBLASTOMA'S MOSAIC: UNVEILING SUBGROUP CLASSIFICATION…" | – | Neuro Oncol |
| 7 | 40428427 | PMC12111686 | Y | 2025 | "Multimorbidity Through the Lens of the Eye: Pathogenic Variants for Multiple Systemic Disorders…" | Berry V | Genes (Basel) |
| 8 | – | PMC11183693 | Y | 2024 | "MDB-23. MULTICENTRE EVALUATION OF THE MANAGEMENT OF CHILDREN WITH HIGH RISK MEDULLOBLASTOMA…" | – | Neuro Oncol |
| 9 | 41496737 | PMC13075645 | N | 2026 | "Decoding Genetic Disease Through the Skin: Lessons From the UDN." | Sivadas A | Int J Dermatol |
| 10 | 31825089 | – | N | 2020 | "Occurrence and characterization of medulloblastoma in a patient with Curry-Jones syndrome." | Porath B | Clin Genet |
| 11 | 34884862 | PMC8657641 | Y | 2021 | "Molecular Bases of Human Malformation Syndromes Involving the SHH Pathway: GLIA/R Balance and…" | Niida Y | Int J Mol Sci |
| 12 | 41815173 | PMC12971585 | Y | 2026 | "Exploring the lactate-metabolism related characteristics during the development of medulloblastoma…" | Wang C | Transl Cancer Res |
| 13 | 31120550 | PMC6972552 | Y | 2020 | "Happle-Tinschert, Curry-Jones and segmental basal cell naevus syndromes, overlapping disorders…" | Lovgren ML | Br J Dermatol |
| 14 | – | PMC11183552 | Y | 2024 | "MDB-21. MYC-DRIVEN RECURRENT MEDULLOBLASTOMA AND CD74: TARGETING THE NEXUS FOR EFFECTIVE TREATMENT" | – | Neuro Oncol |
| 15 | 40496713 | PMC12151239 | Y | 2025 | "The ClinGen Syndromic Disorders Gene Curation Expert Panel: Assessing the clinical validity of…" | Broeren EC | Genet Med Open |
| 16 | 41635405 | PMC12861904 | Y | 2025 | "Metastatic extra-axial medulloblastoma involving the trigeminal nerve: a rare prognostic entity…" | D'Antonio F | Front Oncol |
| 17 | – | PMC11183991 | Y | 2024 | "MDB-25. ESTABLISHING A NOVEL CEREBELLAR ORGANOID MODEL FOR INVESTIGATING HEREDITARY…" | – | Neuro Oncol |
| 18 | 40657133 | PMC12246549 | N | 2024 | "A Novel Variant in the Cyto-Tail of SMO Gene Underlying Isolated Postaxial Polydactyly." | Javed Khan M | Mol Syndromol |
| 19 | 28386950 | PMC5933242 | Y | 2017 | "Gastrointestinal disorders in Curry-Jones syndrome: Clinical and molecular insights from an affected newborn." | Wigby K | Am J Med Genet A |
| 20 | 42304730 | PMC13431718 | Y | 2026 | "The WHO Classification of Genetic Tumour Syndromes: Considerations for Genetics." | Cree IA | Clin Genet |
| 21 | 27484736 | – | N | 2016 | "Happle-Tinschert syndrome can be caused by a mosaic SMO mutation and is suggested to be…" | Happle R | Br J Dermatol |
| 22 | 27534807 | – | N | 2016 | "Happle-Tinschert syndrome can be caused by a mosaic SMO mutation…: reply from the authors." | Khamaysi Z | Br J Dermatol |
| 23 | 42275746 | PMC13276587 | Y | 2026 | "Effects of Smoothened Agonist Exposure on Murine Craniofacial Development." | Mao C | Int Dent J |
| 24 | 40258920 | PMC12012111 | Y | 2025 | "Genome-wide association analysis reveals insights into the genetic architecture of mesenteric torsion in pigs." | Padilha SF | Sci Rep |
| 25 | 35506549 | PMC9325487 | Y | 2022 | "Lessons learnt from prenatal exome sequencing." | Chandler NJ | Prenat Diagn |
| 26 | 31793173 | PMC7307637 | N | 2020 | "A case report of a novel germline GNAS mutation in sonic hedgehog activated medulloblastoma." | Crane JN | Pediatr Blood Cancer |
| 27 | 34804689 | PMC8592800 | Y | 2021 | "Unilateral Anophthalmic Socket Reconstruction With Dermis Fat Graft." | Alkhairy S | Cureus |
| 28 | 42117501 | PMC13245920 | Y | 2026 | "Roles of sonic hedgehog signaling in retinal patterning and neurogenesis during mammalian eye development." | Krueger MR | Development |
| 29 | 42553286 | PMC13433868 | Y | 2026 | "Lipid ciliology: specialized ciliary membrane lipids in physiology and disease." | Hasan A | Front Cell Dev Biol |
| 30 | 33846763 | PMC9364259 | Y | 2021 | "A Novel Case of Gorlin Syndrome Mosaicism Involving an SMO Gene Mutation: Clinical, Histological…" | Ighilahriz M | Acta Derm Venereol |
| 31 | 40038803 | PMC11881466 | Y | 2025 | "Management of anophthalmia, microphthalmia and coloboma in the newborn, shared care…" | Russo M | Ital J Pediatr |
| 32 | 40857061 | PMC12379553 | Y | 2025 | "Hedgehog Signalling in Osteogenesis and Bone Metabolism: Molecular Mechanisms, Regulatory…" | Njie R | J Cell Mol Med |
| 33 | 31525256 | PMC7004061 | Y | 2020 | "Using linkage studies combined with whole-exome sequencing to identify novel candidate genes…" | Toma C | Int J Cancer |
| 34 | 35812756 | PMC9257524 | Y | 2022 | "Case Report: Prenatal Diagnosis of Postaxial Polydactyly With Bi-Allelic Variants in Smoothened (SMO)." | Fan L | Front Genet |
| 35 | 27236920 | PMC4908219 | N | 2016 | "A Recurrent Mosaic Mutation in SMO, Encoding the Hedgehog Signal Transducer Smoothened…" | Twigg SRF | Am J Hum Genet |
| 36 | 32422520 | PMC7666655 | N | 2020 | "Somatic variants in epilepsy - advancing gene discovery and disease mechanisms." | Heinzen EL | Curr Opin Genet Dev |
| 37 | 35972041 | PMC9669121 | N | 2022 | "Segmental basaloid follicular hamartomas derive from a post-zygotic SMO p.L412F pathogenic variant…" | Atzmony L | Am J Med Genet A |
| 38 | 41888819 | PMC13141527 | Y | 2026 | "Challenging interpretation of low-level PTCH1 mosaicism in patients with clinically diagnosed Gorlin syndrome…" | Dwarte TM | Hered Cancer Clin Pract |
| 39 | 34356089 | PMC8306115 | Y | 2021 | "Ciliary Signalling and Mechanotransduction in the Pathophysiology of Craniosynostosis." | Tiberio F | Genes (Basel) |
| 40 | 18798318 | – | N | 2008 | "Two new patients with Curry-Jones syndrome with trichoblastoma and medulloblastoma suggest an etiologic role…" | Grange DK | Am J Med Genet A |
| 41 | 31585106 | PMC6817554 | N | 2019 | "Diagnostic Utility of Next-Generation Sequencing for Disorders of Somatic Mosaicism: A Five-Year…" | McNulty SN | Am J Hum Genet |
| 42 | 41000054 | PMC12579929 | Y | 2025 | "Differential regulation of coronal and lambdoid suture patency by PTHLH and HHIP activity in mice." | Saturne MD | Development |
| 43 | 36600598 | PMC10257119 | N | 2023 | "Interpreting the molecular mechanisms of disease variants in human transmembrane proteins." | Tiemann JKS | Biophys J |
| 44 | 16531740 | – | N | 2006 | "Mild case of Curry-Jones syndrome." | Thomas ER | Clin Dysmorphol |
| 45 | 28914635 | PMC5681249 | N | 2017 | "Clinical genetics of craniosynostosis." | Wilkie AOM | Curr Opin Pediatr |
| 46 | 31799776 | PMC8018047 | N | 2020 | "Medulloblastoma genomics in the modern molecular era." | Kumar R | Brain Pathol |
| 47 | 30976276 | PMC6422124 | N | 2019 | "Genetic Causes of Craniosynostosis: An Update." | Goos JAC | Mol Syndromol |
| 48 | 37577930 | PMC10481947 | Y | 2023 | "Disrupting Hedgehog signaling in melanocytes by SUFU knockout leads to ocular melanocytosis…" | Wang W | Dis Model Mech |
| 49 | 25814737 | PMC4372941 | Y | 2015 | "Fruit and food eponyms in dermatology." | Jindal N | Indian J Dermatol |
| 50 | 34298625 | PMC8304605 | Y | 2021 | "Hedgehog/GLI Signaling Pathway: Transduction, Regulation, and Implications for Disease." | Sigafoos AN | Cancers (Basel) |
| 51 | 34195095 | PMC8236857 | Y | 2021 | "Biological Role of MYCN in Medulloblastoma: Novel Therapeutic Opportunities and Challenges Ahead." | Shrestha S | Front Oncol |
| 52 | 34740920 | PMC9068835 | N | 2022 | "Lessons learnt from multifaceted diagnostic approaches to the first 150 families in Victoria's…" | Cloney T | J Med Genet |
| 53 | 7606318 | – | N | 1995 | "Craniofacial abnormalities, agenesis of the corpus callosum, polysyndactyly and abnormal skin…" | Temple IK | Clin Dysmorphol |
| 54 | 30073412 | PMC6710239 | Y | 2019 | "The hedgehog pathway and ocular developmental anomalies." | Cavodeassi F | Hum Genet |
| 55 | 29739404 | PMC5941489 | Y | 2018 | "A child with multiple congenital anomalies due to partial trisomy 7q22.1 → qter…" | Paththinige CS | BMC Med Genomics |
| 56 | 31555730 | PMC6750913 | Y | 2019 | "Structural basis of sterol recognition by human hedgehog receptor PTCH1." | Qi C | Sci Adv |
| 57 | 24477430 | PMC4032094 | N | 2014 | "Clinical, genetic and imaging findings identify new causes for corpus callosum development syndromes." | Edwards TJ | Brain |
| 58 | 32864857 | PMC7579688 | Y | 2020 | "Identification of novel candidate pathogenic genes in pituitary stalk interruption syndrome…" | Fang X | J Cell Mol Med |
| 59 | 31639285 | PMC7346528 | N | 2019 | "Mutations in the sonic hedgehog pathway cause macrocephaly-associated conditions due to crosstalk…" | Klein SD | Am J Med Genet A |
| 60 | 34278440 | PMC8354309 | Y | 2021 | "Clinical and genetic heterogeneity of primary ciliopathies (Review)." | Focșa IO | Int J Mol Med |
| 61 | 37072495 | PMC7615029 | Y | 2023 | "Primary cilia as dynamic and diverse signalling hubs in development and disease." | Mill P | Nat Rev Genet |
| 62 | 32413283 | PMC7273534 | N | 2020 | "Bi-allelic Variations of SMO in Humans Cause a Broad Spectrum of Developmental Anomalies…" | Le TL | Am J Hum Genet |
| 63 | 31781166 | PMC6856222 | Y | 2019 | "Hedgehog Signal and Genetic Disorders." | Sasai N | Front Genet |
| 64 | 31896778 | PMC7171178 | N | 2020 | "CUGC for syndromic microphthalmia including next-generation sequencing-based approaches." | Eintracht J | Eur J Hum Genet |
| 65 | 36457847 | PMC9707069 | Y | 2022 | "From mesenchymal niches to engineered in vitro model systems: Exploring and exploiting…" | Ghuloum FI | Mater Today Bio |
| 66 | 3144990 | – | N | 1988 | "Craniosynostosis update 1987." | Cohen MM | Am J Med Genet Suppl |
| 67 | 29178821 | PMC8026264 | N | 2017 | "Mosaicism in Cutaneous Disorders." | Lim YH | Annu Rev Genet |
| 68 | 33975254 | PMC8122153 | Y | 2021 | "Genetics and therapy for pediatric eye diseases." | Chen HY | EBioMedicine |
| 69 | 32032630 | PMC7310839 | N | 2020 | "Genetics of syndromic ocular coloboma: CHARGE and COACH syndromes." | George A | Exp Eye Res |
| 70 | 28965847 | PMC5630196 | N | 2017 | "Hypomorphic Recessive Variants in SUFU Impair the Sonic Hedgehog Pathway and Cause Joubert…" | De Mori R | Am J Hum Genet |
| 71 | 33746210 | PMC8302742 | Y | 2021 | "Ocular coloboma-a comprehensive review for the clinician." | Lingam G | Eye (Lond) |
| 72 | 30976277 | PMC6422139 | N | 2019 | "Structural Genome Variations Related to Craniosynostosis." | Poot M | Mol Syndromol |
| 73 | 33194750 | PMC7656777 | Y | 2020 | "Genetic Predisposition to Solid Pediatric Cancers." | Capasso M | Front Oncol |
| 74 | 36779427 | PMC10081954 | N | 2023 | "Nosology of genetic skeletal disorders: 2023 revision." | Unger S | Am J Med Genet A |
| 75 | 31416264 | PMC6787759 | Y | 2019 | "The Molecular Basis of Human Anophthalmia and Microphthalmia." | Harding P | J Dev Biol |
| 76 | 30902259 | PMC6800124 | N | 2019 | "Development of the axial skeleton and intervertebral disc." | Williams S | Curr Top Dev Biol |
| 77 | 15591273 | PMC1735648 | N | 2004 | "Ocular coloboma: a reassessment in the age of molecular neuroscience." | Gregory-Evans CY | J Med Genet |
| 78 | – | PMC10772074 | N | 2024 | "Abstracts from the 56th European Society of Human Genetics (ESHG) Conference: Hybrid Posters" | – | Eur J Hum Genet |
| 79 | 30240102 | PMC7167781 | N | 2018 | "Abstracts from the 50th Congress of the International Society of Paediatric Oncology (SIOP)…" | – | Pediatr Blood Cancer |

Notes on the Europe PMC list:
- Rows 4, 6, 8, 14, 17 and 78 have no PMID. Rows 10, 21, 22, 40, 44, 53 and 66 have no PMCID.
- Row 79 is PMID 30240102. Its authorString is absent, so the first-author column is blank.
- The `hitCount` of 80 does not match the 79 records returned. The page was requested with `pageSize=100`, so the gap is unexplained.

**PubMed** (`https://pubmed.ncbi.nlm.nih.gov/?term=%22Curry-Jones+syndrome%22&size=100`)

The page shows 10 results on a single page: 3144990, 16531740, 18798318, 31825089, 28386950, 27484736, 27534807, 27236920, 31120550, 7606318. All 10 are already in the Europe PMC list (rows 66, 44, 40, 10, 19, 21, 22, 35, 13 and 53). The PubMed timeline table sums to 12, not 10, so that part of the page is internally inconsistent.

# Curry-Jones Syndrome (MONDO:0011134; OMIM 601707): Disease Characteristics Report

**Causal gene:** *SMO*, HGNC:11119 (SMO), encoding smoothened. The established cause is one recurrent **postzygotic (mosaic) activating missense variant, c.1234C>T, p.Leu412Phe** (Twigg 2016, primary literature, [PMID 27236920](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908219/)).

**Scope and source notes**
- I treat Curry-Jones syndrome (CJS) as a mosaic germ-layer-spanning syndrome. Tumours arising in it (medulloblastoma, trichoblastoma, smooth muscle hamartoma) are manifestations, not the disease entity.
- **Full text read directly:** Twigg 2016 and Lovgren 2020.
- **Read through a page-fetch tool that relays content:** Wigby 2017 full text, the other abstracts and the database records. Check those quotes against the source before using them as `snippet` values.
- **Not retrievable:** the OMIM and Orphanet web pages. Orphanet data came from its API. PMID 31825089 (Porath) has no abstract, only a one-line summary.
- Evidence is almost entirely case reports and one 10-person series. Recent (2023-2026) literature specific to CJS is sparse.

## Points needing a curation decision

1. **Lump or split.** MONDO places CJS under both MONDO:1030005 (mosaic SMO syndrome) and MONDO:0015338 (syndromic craniosynostosis) ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0011134); superclasses read from a relayed summary).
   - MONDO:1030006 (Happle-Tinschert syndrome) is caused by the same variant.
   - ClinGen curated the lumped entity, not CJS alone.
   - I recommend keeping CJS as its own entry and linking it to the parent and to Happle-Tinschert syndrome.
2. **HPO annotation problem.** The OMIM:601707 annotations list HP:0025770 (2-3 finger osseus syndactyly) at 8/10 ([JAX](https://ontology.jax.org/api/network/annotation/OMIM:601707)). The cited source, Twigg Table 1, heads that column "Cutaneous Syndactyly". HP:0006101 (Finger syndactyly) fits better.
3. **Vismodegib evidence conflicts** for p.Leu412Phe (see Treatment).
4. **"Autosomal dominant" on ClinGen's record** should not be read as familial transmission. All reported cases are sporadic and mosaic.

---

## 1. Disease Information

CJS is a rare, sporadic, congenital multisystem disorder. Twigg 2016 defines it as "a multisystem disorder characterized by patchy skin lesions, polysyndactyly, diverse cerebral malformations, unicoronal craniosynostosis, iris colobomas, microphthalmia, and intestinal malrotation with myofibromas or hamartomas" ([PMID 27236920](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908219/)).

Cynthia Curry and Marilyn Jones presented the first two patients in 1987. Temple et al. published the first formal description in 1995 (history per PMID 27236920; Temple is [PMID 7606318](https://pubmed.ncbi.nlm.nih.gov/7606318/)).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0011134 (Curry-Jones syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0011134) |
| OMIM / Orphanet | 601707 / ORPHA:1553 | same |
| ICD-10 | Q87.0 (ORPHA term is narrower than the code) | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/1553?lang=en) |
| ICD-11 | Not found in the sources retrieved | – |
| MeSH | C536735 (supplementary concept labelled "Winter Shortland Temple syndrome", with CJS as a synonym) | [OLS](https://www.ebi.ac.uk/ols4/api/search?q=curry-jones&rows=20) |
| NCIT | NCIT:C220688 (SMO-Related Curry-Jones Syndrome) | same |
| Other | UMLS C0795915; GARD 0005584; SNOMED CT 720819006 | same |

**Synonyms:** CRJS; Curry-Jones syndrome, somatic mosaic; corpus callosum agenesis-polysyndactyly syndrome (OLS/MONDO).

**Data basis:** published individual patients, aggregated into disease-level resources. No EHR-derived cohort was found.

**Classification update:** a 2025 overview of the beta-version WHO Classification of Genetic Tumour Syndromes lists "SMO-related Curry-Jones syndrome" under hedgehog signalling ([PMID 41210224](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594522/), review).

## 2. Etiology

**Cause.** Mosaic *SMO* c.1234C>T was found in 8 of 10 clinically diagnosed people. The other two (subjects 4 and 9) had only blood and saliva available and remain indeterminate, not proven negative (PMID 27236920).

**Risk factors**
- Genetic: none beyond the variant. No susceptibility locus or modifier gene was found.
- Environmental, parental age, family history: no association was found in the literature retrieved.
- The variant does not lie in a CpG dinucleotide, so "intrinsic hypermutability is not predicted" (paraphrase of PMID 27236920).

**Protective factors and gene-environment interactions:** no data found.

**Variant burden as a severity determinant.** Lovgren et al. attribute the heterogeneity to "timing of the mutation, tissue distribution and the consequent mutant load" ([PMID 31120550](https://doi.org/10.1111/bjd.18150)). This is author interpretation, not a tested correlation.

## 3. Phenotypes

Counts are **my tally from Twigg 2016 Table 1** (n = 10; 8 *SMO*-positive). A few differ from HPO's figures, as noted. Percentages from ten selected patients are imprecise.

| Phenotype | HPO term | Count | Notes |
|---|---|---|---|
| Linear or patchy skin lesions | HP:0007535 (Hypopigmented streaks); HP:0004334 (Dermal atrophy) | 10/10 any skin lesion | May evolve after birth |
| Cutaneous syndactyly, hands and/or feet | HP:0006101 (Finger syndactyly); HP:0001770 (Toe syndactyly) | 10/10 | Fingers 9/10, toes 5/10 |
| Preaxial foot polydactyly or duplicated hallux | HP:0001841 (Preaxial foot polydactyly); HP:0010066 (Duplication of phalanx of hallux) | 9/10 | The tenth had broad halluces; HPO lists 3/10 for HP:0001841 alone |
| Broad, duplicated or accessory thumb | HP:0011304 (Broad thumb); HP:0009942 (Duplication of thumb phalanx) | 7/10 | |
| Any gastrointestinal abnormality | see rows below | 9/10 | |
| Ectopic or abnormal hair growth | HP:0009889 (Localized hirsutism) | 8/10 | Often near the eyes |
| Developmental delay or intellectual disability | HP:0001263 (Global developmental delay); HP:0001256 (Mild intellectual disability) | 8/10 | Mostly mild |
| Callosal agenesis, partial or complete | HP:0001274 (Agenesis of corpus callosum); HP:0001338 (Partial agenesis of the corpus callosum) | 7/10 | |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | 6/10 | |
| Coronal craniosynostosis | HP:0011315 (Unicoronal synostosis); HP:0011318 (Bicoronal synostosis) | 6/10 | 5 unicoronal, 1 bicoronal; HPO lists 4/10 unicoronal |
| Smooth muscle hamartoma or myofibroma of bowel/mesentery | HP:0034793 (Small intestinal hamartoma), partial fit | 5/10 | 7/11 in Wigby's table |
| Iris or colobomatous defect | HP:0000612 (Iris coloboma) | 4/10 | Includes "colobomatous microphthalmia" |
| Intestinal malrotation | HP:0002566 (Intestinal malrotation) | 4/10 | 5/11 in Wigby's table |
| Hemimegalencephaly | HP:0007206 (Hemimegalencephaly) | 3/10 | |
| Facial asymmetry | HP:0000324 (Facial asymmetry) | 3/10 | |
| Chronic constipation | HP:0012450 (Chronic constipation) | 3/10 | |
| Lip pits | HP:0100267 (Lip pit) | 3/10 | HPO lists 2/10 |
| Intestinal pseudo-obstruction | HP:0004389 (Intestinal pseudo-obstruction) | 2/10 | |
| Microphthalmia | HP:0000568 (Microphthalmia) | 2/10 | Wigby also reports it in Twigg subject 10 |
| Polymicrogyria; Chiari I | HP:0002126 (Polymicrogyria); HP:0007099 (Chiari type I malformation) | 2/10 each | |
| Medulloblastoma | HP:0002885 (Medulloblastoma) | 1/10 | Further cases below |
| Trichoblastoma | No HPO term found; NCIT:C27132 (Trichoblastoma) | 1/10 | HP:0012842 (Skin appendage neoplasm) is a broader option |

**Single-patient findings** (PMID 27236920):
- HP:0010603 (Odontogenic keratocysts of the jaw), HP:0010815 (Nevus sebaceous), HP:0002436 (Occipital meningocele)
- HP:0001250 (Seizure), HP:0000175 (Cleft palate), HP:0000677 (Oligodontia)
- HP:0008007 (Primary congenital glaucoma), HP:0000126 (Hydronephrosis), HP:0002650 (Scoliosis), HP:0100559 (Lower limb asymmetry)

**Onset, severity and progression**
- Onset is congenital (10/10 in HPO; Orphanet lists neonatal onset).
- Structural malformations are fixed. Skin lesions can appear later: in one child the streaks were "not visible at birth but had developed by the age of 6 months" (PMID 27236920, Figure 1).
- Gastrointestinal symptoms commonly recur. In Wigby's table all 7 patients who had surgery had recurrence ([PMID 28386950](https://pmc.ncbi.nlm.nih.gov/articles/PMC5933242/)).
- Severity varies widely. One patient had only polysyndactyly and skin changes, without craniosynostosis, bowel problems or delay ([PMID 16531740](https://pubmed.ncbi.nlm.nih.gov/16531740/)).

**Quality of life:** no EQ-5D, SF-36, PedsQL or similar data were found. Wigby et al. identify gastrointestinal features as a major cause of morbidity.

## 4. Genetic and Molecular Information

**Gene:** *SMO*, HGNC:11119, OMIM 601500, NCBI Gene 6608, UniProt Q99835, 7q32.1 ([HGNC](https://rest.genenames.org/fetch/symbol/SMO)).

**Variant**

| Attribute | Value | Source |
|---|---|---|
| HGVS | NM_005631.5:c.1234C>T (p.Leu412Phe) | [ClinVar VCV000245609](https://www.ncbi.nlm.nih.gov/clinvar/variation/245609/) |
| GRCh38; dbSNP | chr7:129206557 C>T; rs879255280 | same |
| ClinVar germline classification | Pathogenic/Likely pathogenic; multiple submitters, no conflicts; evaluated 2025-10-08 | same |
| ClinVar oncogenicity | Oncogenic (meningioma); single submitter | same |
| Type and effect | Missense, gain of function | PMID 27236920 |
| Origin | Postzygotic mosaic | PMID 27236920 |
| CADD phred | 24.9 (computational) | [MyVariant.info](https://myvariant.info/v1/variant/chr7:g.128846398C%3ET) |
| Population frequency | **Not established here.** MyVariant returned no gnomAD field; gnomAD was not queried directly | – |

**Gene-disease validity:** ClinGen rates *SMO* **Definitive** for mosaic SMO syndrome (Craniofacial Malformations GCEP, 2023-11-16), with CJS included in the lumped entity ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11119)).

**Mutant allele fraction by tissue**

| Tissue | Allele fraction | Source |
|---|---|---|
| Blood (3 mutation-positive people) | 0.03-0.5%, below the 1% clinical threshold | PMID 27236920 |
| Saliva (4 mutation-positive people) | mean 3.6%, range 0.11-7.1% | PMID 27236920 |
| Medulloblastoma | 43% | PMID 27236920 |
| Occipital meningocele | 20% | PMID 27236920 |
| Abdominal smooth muscle tumour | 35-37% | PMID 27236920 |
| Colon and cecum with hamartomatous nodules | 8-9% | PMID 27236920 |
| Affected epidermis / dermal fibroblasts (newborn) | 34.7% / 16.2% | PMID 28386950 |
| Intestinal hamartoma (same newborn) | 25.6% | PMID 28386950 |
| Medulloblastoma / blood (second patient) | 45.7% / 0.68% | PMID 31120550 |

**Other *SMO* variants: do not conflate**
- Bi-allelic *loss-of-function* *SMO* variants cause a separate recessive disorder with developmental anomalies ([PMID 32413283](https://pubmed.ncbi.nlm.nih.gov/32413283/)). ClinGen rates it Moderate.
- A 2026 Israeli ocular cohort assigned CJS to a proband with heterozygous *SMO* p.Asn476Ser, inherited from a reportedly unaffected parent and classed as a VUS ([PMID 42650885](https://pmc.ncbi.nlm.nih.gov/articles/PMC13510475/); details from a relayed summary). I would not use it as causal evidence for CJS.

**Modifier genes, epigenetic changes, recurrent chromosomal abnormalities:** none found. Karyotype, *GLI3* and *PTCH1* testing were normal in Grange's two patients ([PMID 18798318](https://pubmed.ncbi.nlm.nih.gov/18798318/)).

## 5. Environmental Information

No environmental, lifestyle or infectious contributor was found. The mechanism requires none.

## 6. Mechanism and Pathophysiology

### Causal chain

1. A postzygotic *SMO* c.1234C>T change occurs early in embryogenesis and **results in** a mosaic embryo. *Early timing is inferred* from widespread mosaicism (PMID 27236920).
2. p.Leu412Phe alters transmembrane helix 5 in a pivot region and **leads to** constitutive SMO activation without ligand. *Demonstrated in vitro* in *Smo*-/- mouse fibroblasts (cited in PMID 27236920). Sweeney et al. state it "is an activating mutation" ([PMID 24859340](https://pubmed.ncbi.nlm.nih.gov/24859340/)).
3. Active SMO **causes** loss of GLI2/GLI3 repressor processing and nuclear entry of activated GLI proteins, which **results in** ligand-independent hedgehog target transcription. *This is established pathway biology* (reviewed in PMID 27236920). It has not been measured directly in CJS tissue in the sources retrieved.
4. Excess signalling in mutant clones **disrupts** patterning and **increases** proliferation. The mechanism then branches:
   - **4a. Limb bud →** preaxial polydactyly and syndactyly. *Inferred* from hedgehog-pathway limb disorders such as Greig and Carpenter syndromes.
   - **4b. Cranial sutures →** coronal synostosis and facial asymmetry. *Inferred* from Carpenter and Philadelphia craniosynostosis.
   - **4c. Forebrain and eye →** callosal agenesis, hemimegalencephaly, polymicrogyria and coloboma. *Inferred*; overlap with PI3K-AKT-mTOR mosaic disorders suggests, but does not prove, pathway cross-talk.
   - **4d. Gut mesenchyme and enteric nervous system →** malrotation, dysmotility and smooth muscle hamartomas containing ganglion cells. The variant is *demonstrated in lesional tissue*; the developmental steps are *inferred* from mouse data.
   - **4e. Epidermis and hair follicle →** blaschkoid lesions, ectopic hair and trichoblastoma. The variant is *demonstrated in affected skin*.
   - **4f. Cerebellum →** SHH-type medulloblastoma. The variant is *demonstrated in tumour* at 43-46%, which is compatible with a heterozygous clonal event. The granule-cell precursor origin is *inferred* for CJS.
5. Cell-type-dependent selection **shapes** the picture over time. Twigg et al. propose negative selection in blood and evolving skin lesions, and positive selection in tumours. *Author hypothesis.*

**Constitutional lethality.** The finding that all eight mutation-positive people were mosaic "might indicate that constitutional mutations are not compatible with life" (PMID 27236920). This remains a hypothesis.

### Ontology annotations

- **Processes:** GO:0007224 (smoothened signaling pathway); GO:0045880 (positive regulation of smoothened signaling pathway); GO:0042733 (embryonic digit morphogenesis); GO:0060363 (cranial suture morphogenesis); GO:0048565 (digestive tract development); GO:0048484 (enteric nervous system development); GO:0022038 (corpus callosum development); GO:0021924 (cell proliferation in external granule layer)
- **Cells:** CL:0000312 (keratinocyte); CL:0002620 (skin fibroblast); CL:0002504 (enteric smooth muscle cell); CL:0007011 (enteric neuron); CL:0002362 (cerebellar granule cell precursor); CL:0000062 (osteoblast). Only skin cells and lesional tissue have direct variant evidence.

### Checklist items without data

No CJS-specific transcriptomic, proteomic, metabolomic, single-cell, spatial or functional-screen data were found. No metabolic or primary immune abnormality is described.

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Organs | UBERON:0002097 (skin of body); UBERON:0000160 (intestine); UBERON:0002095 (mesentery); UBERON:0002336 (corpus callosum); UBERON:0002037 (cerebellum); UBERON:0001769 (iris) |
| Skeletal | UBERON:0002489 (coronal suture); UBERON:0001463 (manual digit 1); UBERON:0003631 (pedal digit 1) |
| Subcellular | GO:0060170 (ciliary membrane); GO:0005929 (cilium), inferred from normal SMO biology |

**Lateralization:** craniofacial, brain and skin findings are typically asymmetric. Hallux and thumb anomalies were often bilateral (PMID 27236920).

## 8. Temporal Development

- **Onset:** congenital. Gastrointestinal onset was before 30 days in 4 of 11 patients (Wigby Table 1).
- **Course:** lifelong. Malformations are static, bowel dysfunction is recurrent, and skin and tumour manifestations emerge over time. There is no formal staging, and no remission is described.
- **Critical windows:** embryogenesis for malformation; the neonatal period for obstruction; early childhood for medulloblastoma, which was found at 17 months (PMID 27236920) and 2 years (PMID 31120550).

## 9. Inheritance and Population

- **Prevalence:** below 1 in 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/1553)). Incidence is not known.
- **Reported cases:** Lovgren et al. counted 13 since 1995, before adding their own patient (PMID 31120550). Later reports add at least one patient with medulloblastoma ([PMID 31825089](https://pubmed.ncbi.nlm.nih.gov/31825089/)) and one in a French series ([MDB-24 abstract, 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11183848/)). Overlap between reports cannot be excluded.
- **Inheritance:** sporadic, HP:0001442 (Typified by somatic mosaicism). Orphanet lists inheritance as "Not applicable". No familial recurrence was found.
- **Penetrance and expressivity:** penetrance cannot be defined for a mosaic variant. Expressivity is highly variable.
- **Sex ratio:** 7 male and 4 female among 11 patients (PMID 28386950), too few to infer a bias.
- **Anticipation, founder effect, carrier frequency, consanguinity, ethnic enrichment:** not applicable or no evidence.

## 10. Diagnostics

**Clinical criteria:** no validated or consensus criteria were found. Diagnosis rests on the pattern of blaschkoid skin lesions, preaxial polysyndactyly and variable cranial, brain, eye and gut anomalies.

**Genetic testing**
1. **Sample affected tissue first.** The authors conclude that the best strategy "is to sample affected skin and tissue from internal organs if available" (PMID 27236920).
2. **Use deep sequencing** covering *SMO* codon 412: NCIT:C101293 (Next Generation Sequencing).
3. **Do not rely on negative blood testing.** Saliva is better but always had a lower level than another tissue.
4. **Exome sequencing at standard depth can miss it.** The variant caller missed a 5% allele (2 of 40 reads) in one patient.
5. **Use archived tumour or bowel specimens** when skin biopsy is not possible.
6. Microarray and karyotype help exclude alternatives and have been normal in tested patients.

**Baseline evaluation.** Wigby et al. advise "thorough evaluation" at diagnosis, including:
- A contrast study for malrotation, and abdominal/pelvic MRI.
- Barium enema, rectal suction biopsy and possibly manometry for constipation or delayed meconium.
- Early nutrition assessment (PMID 28386950).

Brain MRI, NCIT:C16809 (Magnetic Resonance Imaging), craniofacial CT and an eye examination follow from the phenotype. That extension is my inference, not a published protocol.

**Histopathology**
- Bowel nodules: disorganized mature smooth muscle bundles with nerve fibres and ganglion cells (PMID 27236920).
- Skin: nevus sebaceus or trichoblastoma in single patients, or nonspecific.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:1030006 (Happle-Tinschert syndrome) | Same variant; basaloid follicular hamartomas are the histological hallmark. A 2026 infant had 23% in skin and none in blood ([PMID 41566980](https://pmc.ncbi.nlm.nih.gov/articles/PMC12877413/)) |
| Isolated segmental basaloid follicular hamartoma | Same variant, skin only; one of two patients developed a basal cell carcinoma in the field ([PMID 35972041](https://pmc.ncbi.nlm.nih.gov/articles/PMC9669121/)) |
| Segmental basal cell nevus (Gorlin) syndrome | Mosaic *SMO* or *PTCH1*; basal cell carcinomas ([PMID 26822128](https://pubmed.ncbi.nlm.nih.gov/26822128/)) |
| MONDO:0007187 (nevoid basal cell carcinoma syndrome) | Usually heterozygous *PTCH1* (PMID 31120550) |
| MONDO:0008287 (Greig cephalopolysyndactyly syndrome) | Constitutional *GLI3* (PMID 27236920) |
| MONDO:0019012 (Carpenter syndrome) | *RAB23* (PMID 27236920) |
| MONDO:0008708 (acrocallosal syndrome) | *KIF7* (PMID 27236920) |
| PI3K-AKT-mTOR mosaic overgrowth | Overlapping hemimegalencephaly (PMID 27236920) |

The Happle-Tinschert boundary is porous. Lovgren's case 1 had basaloid follicular hamartomas *and* intractable constipation, and the authors propose the unifying term "mosaic hedgehog spectrum".

**Screening:** newborn, carrier and cascade screening do not apply to a postzygotic variant.

## 11. Outcome and Prognosis

- **Survival:** no survival rates or life expectancy data exist. One documented infant went home on hospice care at 9 months and died, after refractory feeding failure and colonic pseudo-obstruction. No cause of death was given (PMID 28386950).
- **Gastrointestinal prognosis** "is guarded as symptoms often recur or persist despite surgical intervention" (PMID 28386950).
- **Neurodevelopment:** delay in 8/10, mostly mild; two were developmentally normal (PMID 27236920).
- **Medulloblastoma:** favourable in the few reported.
  - One patient was "treated successfully by surgical resection, chemotherapy, and radiotherapy" (PMID 27236920).
  - Another was successfully treated at 2 years and followed to age 12 (PMID 31120550).
  - In the French series, all six children with *SMO*-mutant tumours, one with CJS, were alive in remission after chemotherapy without radiotherapy, at a median 3.9 years (MDB-24, conference abstract).
- **Complications:** obstruction, volvulus requiring subtotal colectomy, gastrointestinal bleeding, malnutrition.
- **Prognostic factors:** none validated. Mutant burden along the bowel is a plausible but untested predictor.

## 12. Treatment

There are no approved therapies and no published CJS guideline. A ClinicalTrials.gov query for "Curry-Jones" [returned zero studies](https://clinicaltrials.gov/api/v2/studies?query.cond=Curry-Jones&pageSize=10&fields=NCTId,BriefTitle,OverallStatus).

**Surgical and supportive care**

| Intervention | NCIT term | Evidence in CJS |
|---|---|---|
| Correction of malrotation | NCIT:C168307 (Ladd Procedure) | Case report; symptoms persisted |
| Bowel resection | NCIT:C15209 (Colectomy) | One subtotal colectomy for volvulus/obstipation |
| Feeding access | NCIT:C52006 (Gastrostomy) | Case report |
| Diversion | NCIT:C15257 (Ileostomy) | Recommended once; declined |
| Constipation | NCIT:C29697 (Laxative) | High-dose laxatives failed in Lovgren case 1 (Happle-Tinschert/CJS overlap) |
| Tumour resection | NCIT:C164212 (Tumor Resection) | Medulloblastoma |
| Adjuvant therapy | NCIT:C15632 (Chemotherapy); NCIT:C15313 (Radiation Therapy) | Medulloblastoma, single patients |
| Limb repair | NCIT:C25351 (Reconstructive Surgery) | Syndactyly reconstruction reported; no outcome series |

No CJS-specific outcome data were found for craniosynostosis surgery or rehabilitation.

**Targeted therapy: hedgehog inhibition**
- **No CJS patient treated with a hedgehog inhibitor was found.** The rationale is extrapolated.
- **For:** a patient with segmental basal cell nevus syndrome and the same variant "responded to vismodegib therapy" (PMID 26822128). Twigg reports that 4 months of treatment stopped new lesions and shrank some carcinomas. Drug: CHEBI:66903 (vismodegib); NCIT:C74038 (Vismodegib).
- **Against:** Twigg cites tumour studies suggesting that p.Leu412Phe "confers resistance to vismodegib". Atwood et al. found *SMO* mutations in 22 of 44 resistant basal cell carcinomas, including constitutively active variants ([PMID 25759020](https://pubmed.ncbi.nlm.nih.gov/25759020/)).
- **Alternatives downstream of SMO:** CHEBI:759843 (arsenic trioxide) inhibited the p.Leu412Phe effect in vitro (PMID 24859340). GLI2 and aPKC inhibitors were active against resistant *SMO* variants (PMID 25759020). Both are preclinical here.
- **Paediatric safety:** three children on vismodegib for medulloblastoma developed widespread growth plate fusions that persisted after stopping, with profound short stature. Fusions followed prolonged exposure of more than 140 days ([PMID 29050204](https://pubmed.ncbi.nlm.nih.gov/29050204/)). This weighs heavily against long-term use before skeletal maturity.
- In mice, intraventricular vismodegib avoided the bone toxicity of systemic dosing ([PMID 37767814](https://pubmed.ncbi.nlm.nih.gov/37767814/)).

**Gene, cell, RNA and immune therapies; pharmacogenomics:** nothing CJS-specific found.

## 13. Prevention

- **Primary prevention:** none known; the variant arises after fertilization.
- **Secondary prevention:** no consensus tumour surveillance protocol was found. Early medulloblastomas, one found incidentally on MRI at 17 months, make early-childhood neuroimaging worth discussing. *This is my inference, not a guideline.* For segmental *SMO* skin disease, authors advise regular monitoring for "new or changing skin lesions" (PMID 35972041).
- **Reverse testing:** in very young children with SHH medulloblastoma and an *SMO* variant, "an underlying mosaicism must be sought" (MDB-24 abstract).
- **Tertiary prevention:** caregiver education on early signs of obstruction, early nutrition input and coordinated multidisciplinary care (PMID 28386950).
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).
  - Recurrence risk for parents is expected to be very low, inferred from the postzygotic origin and absence of familial cases.
  - Offspring risk is unquantified. Gonadal mosaicism has not been studied, and constitutional transmission may be lethal.
- **Prenatal:** in one case ultrasound showed absent cavum septum pellucidum, pyelectasis and possible holoprosencephaly (PMID 28386950). Prenatal molecular exclusion would be unreliable with tissue-limited mosaicism (inference).
- **Immunization, behavioural and public health measures:** no disease-specific role.

## 14. Other Species and Natural Disease

- OMIA has no phene record for *SMO* ([search](https://omia.org/results?gb_species_id=&search_type=advanced&symbol=SMO)). No naturally occurring animal counterpart, breed predisposition or zoonotic aspect was found.
- **Mouse orthologue:** *Smo*, NCBI Gene 319757, MGI:108075, NCBITaxon:10090 (Mus musculus).
- **Conservation:** mouse *Shh* and *Ihh* mutants show that "Hedgehog signals are essential for organogenesis of the mammalian gastrointestinal tract" ([PMID 10821773](https://pubmed.ncbi.nlm.nih.gov/10821773/)).

## 15. Model Organisms

**No p.Leu412Phe animal model of CJS was found.** The following are pathway surrogates.

| Model | Finding | Relevance and limits |
|---|---|---|
| Mouse, inducible R26-SmoM2 ([PMID 17047082](https://pubmed.ncbi.nlm.nih.gov/17047082/)) | "All mice exhibited rhabdomyosarcoma and basal cell carcinoma; 40% also developed medulloblastoma" | Captures tumour risk. Different allele (p.Trp535Leu) and postnatal induction, so malformations are not modelled |
| Mouse, smoothened agonist exposure ([PMID 42275746](https://pmc.ncbi.nlm.nih.gov/articles/PMC13276587/), 2026) | Cleft lip induced; critical window E9.5-E10.5 | Shows timing sensitivity. Global and transient, not mosaic |
| Mouse, neural crest loss of hedgehog response ([PMID 15107405](https://pubmed.ncbi.nlm.nih.gov/15107405/)) | Facial truncation | Loss of function, opposite direction to CJS |
| *Xenopus*, SmoM2 expression ([PMID 11133163](https://pubmed.ncbi.nlm.nih.gov/11133163/)) | Intestine fails to lengthen and coil; increased mesenchymal cells, reduced smooth muscle actin | Closest support for gut malformation. Reduced actin does not match the mature smooth muscle of CJS hamartomas |
| *Smo*-/- mouse fibroblasts with p.Leu412Ph

I have gathered sufficient primary-source material. Writing the report now.

The file write wasn't permitted, so I'll deliver the report inline.

---

# Curry–Jones Syndrome — Disease Characteristics Research Report

**Target:** Curry–Jones syndrome (CJS) · `MONDO:0011134 (Curry-Jones syndrome)` · causal gene **SMO** (`HGNC:11119`, smoothened, frizzled class receptor) · `OMIM:601707` · `Orphanet:1553`

**Interpretation / scope note.** This report concerns the **mosaic SMO-related multisystem disorder** Curry–Jones syndrome, caused by the recurrent post-zygotic activating variant **SMO c.1234C>T (p.Leu412Phe)**. The synonym "corpus callosum agenesis-polysyndactyly syndrome" refers to this same entity. Note the gene-identifier collision the template warns about: the disease OMIM number is `601707`, but the *SMO* **gene** OMIM number is `601500` (confirmed via HGNC). CJS is **not** a germline Mendelian disorder in the usual sense — it is a disorder of **somatic mosaicism**, and the same variant confined to a restricted tissue field produces overlapping conditions (Happle–Tinschert syndrome, segmental basal cell naevus syndrome, segmental basaloid follicular hamartoma). I keep the germline-syndrome vs somatic-tumour distinction explicit throughout.

**Evidence base.** CJS is vanishingly rare (~13 published cases as of 2020). The load-bearing primary sources are **Twigg et al. 2016, Am J Hum Genet** (PMID 27236920 / PMC4908219, CC-BY — full text read directly), **Wigby et al. 2017, Am J Med Genet A** (PMID 28386950 / PMC5933242, CC-BY — read via NCBI eutils), and **Lovgren et al. 2020, Br J Dermatol** (PMID 31120550 / PMC6972552, CC-BY — read), plus the older clinical reports and structured databases (MONDO/ORDO/OMIM via OLS4 and Orphadata, ClinVar, ClinGen, HGNC). Source class is flagged per claim. Several publisher HTML pages (OMIM, Orphanet, Cell/AJHG) were bot-blocked and reached instead through CC-BY mirrors or structured APIs retrieved this session.

---

## 1. Disease Information

**Overview.** CJS is a rare sporadic multisystem disorder of somatic mosaicism. Twigg et al. (abstract, verbatim): *"a multisystem disorder characterized by patchy skin lesions, polysyndactyly, diverse cerebral malformations, unicoronal craniosynostosis, iris colobomas, microphthalmia, and intestinal malrotation with myofibromas or hamartomas"* (PMID 27236920). First presented in abstract form by Cynthia Curry and Marilyn Jones (1987 David W. Smith Workshop); first formal publication Temple et al. 1995 (*"Five children are described with a striking, asymmetric facial appearance, craniosynostosis"* — PMID 7606318).

**Key identifiers** (OLS4 / Orphadata / HGNC, structured databases, retrieved this session):
- `MONDO:0011134 (Curry-Jones syndrome)`
- `OMIM:601707` (disease; gene *SMO* = `OMIM:601500`)
- `Orphanet:1553`; ICD-10 **Q87.0** (Orphanet mapping, relation "narrower-than"; **no ICD-11 code** present in Orphanet cross-references)
- MeSH **C536735** (under label "Winter Shortland Temple syndrome"); MedGen/UMLS **C0795915**; GARD 5584; SNOMED CT **720819006**
- Superclasses (Monarch API): `MONDO:0015338 (syndromic craniosynostosis)` and `MONDO:1030005 (mosaic SMO syndrome)`. NCIt: NCIT:C220688 "SMO-Related Curry-Jones Syndrome."

**Synonyms** (OLS4 MONDO): "Curry-Jones syndrome, somatic mosaic"; "corpus callosum agenesis-polysyndactyly syndrome"; abbreviation **CRJS**; MedGen "Craniofacial malformations, asymmetric, with polysyndactyly and abnormal skin and gut development."

**Source of information.** A mix of aggregated disease-level resources (MONDO, Orphanet, OMIM, ClinVar) and individual-patient primary literature; the entire base is ~13 individually reported patients, so phenotype frequencies are small-case-series (EHR-type) data, not registries.

---

## 2. Etiology

**Primary cause (genetic).** A **recurrent post-zygotic (somatic mosaic) activating variant** in *SMO*: **NM_005631.5:c.1234C>T, p.(Leu412Phe)** (ClinVar VCV000245609; dbSNP rs879255280; GRCh38 NC_000007.14:g.129206557C>T, 7q32.1). Twigg et al. found it in **eight of ten** CJS individuals (*"We identified eight mutation-positive individuals (two of whom had not been reported previously)"* — PMID 27236920). Source: **primary literature + structured database**. The two mutation-negative subjects had no alternative *SMO* coding variant; the authors could not exclude that affected-tissue testing would reveal the canonical variant. So p.Leu412Phe is the **major**, not necessarily sole, cause.

**Risk factors.**
- *Genetic:* a sporadic post-zygotic single-nucleotide substitution; **no inherited susceptibility allele, no modifier gene, no familial recurrence**. Orphanet inheritance = "Not applicable." Twigg argues constitutional (germline) p.Leu412Phe is likely **incompatible with life**: *"The finding that all eight mutation-positive individuals are mosaic might indicate that constitutional mutations are not compatible with life, as is true for several other sporadic autosomal disorders."*
- *Environmental / demographic:* **None identified** — no parental-age, teratogen, sex, consanguinity, or geographic effect. Wigby's affected newborn's mother had routine prenatal care, no notable exposures.

**Protective factors.** None known. Not applicable to a sporadic somatic-mutation disorder.

**Gene–environment interactions.** None documented. Phenotypic variability is attributed to **mutational timing, tissue distribution, and mutant allele burden** (Lovgren 2020: *"The phenotypic heterogeneity, despite a shared molecular basis, is likely due to timing of the mutation, tissue distribution and the consequent mutant load"*).

---

## 3. Phenotypes

Frequencies are small-case-series estimates. JAX/HPOA annotations for `OMIM:601707` encode counts as n/10 (the Twigg cohort); I report those and flag them. Source class: **primary literature**, aggregated by **HPO annotation database**.

### Craniofacial / skull
- **Craniosynostosis** `HP:0001363 (Craniosynostosis)` — characteristically **unicoronal** `HP:0011315 (Unicoronal synostosis)` (4/10), also bicoronal `HP:0011318 (Bicoronal synostosis)` (1/10); congenital.
- **Facial asymmetry** `HP:0000324 (Facial asymmetry)` (3/10; "very frequent") — the single most striking sign.
- **Frontal bossing** `HP:0002007 (Frontal bossing)`; Wormian bones `HP:0002645 (Wormian bones)` (1/10); high anterior hairline `HP:0009890 (High anterior hairline)` (1/10); large anterior fontanelle.
- **Hypertelorism** `HP:0000316 (Hypertelorism)` ("very frequent").
- **Lip pit** `HP:0100267 (Lip pit)` (2/10); cleft palate `HP:0000175 (Cleft palate)`.
- **Dental:** oligodontia `HP:0000677 (Oligodontia)`, fused central incisor, retained primary dentition/double tooth rows; odontogenic keratocysts `HP:0010603 (Odontogenic keratocysts of the jaw)`.

### Limb / skeletal (near-universal)
- **Preaxial polydactyly** — hand `HP:0001177 (Preaxial hand polydactyly)`, foot `HP:0001841 (Preaxial foot polydactyly)` (3/10); thumb-phalanx duplication `HP:0009942 (Duplication of thumb phalanx)` (3/10); **hallux duplication** `HP:0010066 (Duplication of phalanx of hallux)`; triphalangeal/trifid hallux `HP:0032612 (Triphalangeal hallux)`; broad thumb `HP:0011304 (Broad thumb)` (2/10); broad hallux `HP:0010055 (Broad hallux)`.
- **Syndactyly** — cutaneous and osseous; finger `HP:0006101 (Finger syndactyly)` ("very frequent"), toe `HP:0001770 (Toe syndactyly)`, `HP:0009779 (3-4 toe syndactyly)`.
- **Lower-limb asymmetry** `HP:0100559 (Lower limb asymmetry)`; scoliosis `HP:0002650 (Scoliosis)`.

### Skin, hair, nails (near-universal; the clue to mosaicism)
- **Blaschko-linear hypopigmented streaks** `HP:0007535 (Hypopigmented streaks)` ("very frequent"); hyperpigmented streaks `HP:0007572 (Hyperpigmented streaks)`; `HP:0005593 (Macular hypopigmented whorls, streaks, and patches)`. "Pearly white" areas that scar/atrophy; may appear postnatally (Twigg: hypopigmentation "not visible at birth but had developed by the age of 6 months").
- **Cutaneous atrophy/aplasia** `HP:0008065 (Aplasia/Hypoplasia of the skin)`; atrophic scars `HP:0001075 (Atrophic scars)`; dermal atrophy `HP:0004334 (Dermal atrophy)`.
- **Ectopic hair / localized hirsutism** `HP:0009889 (Localized hirsutism)`; `HP:0000998 (Hypertrichosis)` ("frequent").
- **Palmoplantar pits** `HP:0010610 (Palmar pits)`; **nevus sebaceus** `HP:0010815 (Nevus sebaceous)` (1/10); basaloid follicular hamartomas (can be missed in CJS — Lovgren 2020).

### Eye
- **Iris coloboma** `HP:0000612 (Iris coloboma)` (4/10); optic-disc coloboma `HP:0000588 (Optic disc coloboma)`.
- **Microphthalmia** `HP:0000568 (Microphthalmia)` (2/10, "frequent"); congenital glaucoma `HP:0008007 (Primary congenital glaucoma)`; corneal clouding `HP:0007957 (Corneal opacity)`; amblyopia `HP:0000646 (Amblyopia)` (1/10); blepharophimosis `HP:0000581 (Blepharophimosis)`.

### Central nervous system
- **Agenesis of corpus callosum** `HP:0001274 (Agenesis of corpus callosum)` (7/10), partial `HP:0001338 (Partial agenesis of the corpus callosum)`.
- **Hemimegalencephaly** `HP:0007206 (Hemimegalencephaly)` (3/10); megalencephaly `HP:0001355 (Megalencephaly)`; polymicrogyria `HP:0002126 (Polymicrogyria)` (2/10); cortical dysplasia `HP:0002539 (Cortical dysplasia)`; `HP:0002536 (Abnormal cortical gyration)`.
- **Ventriculomegaly** `HP:0002119 (Ventriculomegaly)` (6/10); Chiari I `HP:0007099 (Chiari type I malformation)` (2/10); occipital meningocele `HP:0002436 (Occipital meningocele)` (1/10); lipomyelomeningocele `HP:0025480 (Lipomyelomeningocele)` (1/10).
- **Global developmental delay** `HP:0001263 (Global developmental delay)` (8/10); mild intellectual disability `HP:0001256 (Mild intellectual disability)` (variable — *"Developmental delay occurs in half of the reported patients,"* Thomas 2006); seizure `HP:0001250 (Seizure)`.

### Gastrointestinal (major morbidity/mortality driver)
- **Intestinal malrotation** `HP:0002566 (Intestinal malrotation)` (4/10); volvulus `HP:0002580 (Volvulus)`; intestinal duplication `HP:0100668 (Intestinal duplication)`.
- **Pseudo-obstruction** `HP:0004389 (Intestinal pseudo-obstruction)` (2/10); chronic constipation `HP:0012450 (Chronic constipation)` (3/10, often intractable); anal stenosis `HP:0002025 (Anal stenosis)`; GI hemorrhage `HP:0002239 (Gastrointestinal hemorrhage)` (massive, Temple case 4).
- **Smooth-muscle hamartomas / myofibromas** of bowel and mesentery; esophageal dysmotility (no exact HP term; closest `HP:0031857 (Ineffective esophageal peristalsis)`).

### Other
- Hydronephrosis `HP:0000126 (Hydronephrosis)`; cryptorchidism `HP:0000028 (Cryptorchidism)`; failure to thrive `HP:0001508 (Failure to thrive)` / short stature `HP:0004322 (Short stature)`.

**Clinical course:** `HP:0003577 (Congenital onset)` (10/10); inheritance `HP:0001442 (Typified by somatic mosaicism)`.

**Quality-of-life impact (per-phenotype).** No formal QoL instrument data exist (literature is case reports). Qualitatively: GI disease dominates morbidity/mortality (recurrent surgery, parenteral-nutrition dependence, failure to thrive, one infant death — Wigby 2017); craniosynostosis and limb anomalies drive surgical burden; developmental delay affects a substantial minority; skin/eye findings affect appearance and vision.

---

## 4. Genetic / Molecular Information

**Causal gene.** *SMO* (smoothened, frizzled class receptor): `HGNC:11119`; NCBI Gene 6608; Ensembl ENSG00000128602; UniProt Q99835; `OMIM:601500`; MANE NM_005631.5 / ENST00000249373.8; locus **7q32.1**. A seven-transmembrane frizzled-class GPCR transducing Hedgehog signalling. Source: **HGNC**.

**Pathogenic variant.**
- **NM_005631.5:c.1234C>T, p.(Leu412Phe)** — missense. ClinVar **VCV000245609** (rs879255280; ClinGen CA10584652); GRCh38 chr7:g.129206557C>T; CADD phred 24.9 (myVariant.info).
- **ClinVar classifications (multi-context, this session):**
  - *Germline:* **Pathogenic/Likely pathogenic**, 2025-10-08, "criteria provided, multiple submitters, no conflicts"; conditions "SMO-related disorder," "Curry Jones syndrome."
  - *Oncogenicity:* **Oncogenic**, 2025-03-30; Meningioma.
  - *Somatic clinical impact:* **Tier II – Potential**, 2023-09-28; Medulloblastoma, WNT-activated.
  - (The germline/oncogenic/somatic trio captures the syndrome-vs-tumour duality in one record.)
- **Type/class:** missense, **gain of function** (constitutive receptor activation). Leu412 lies in **transmembrane helix 5**, a "pivot region" mediating activating conformational change (analogy to β2-adrenergic receptor; Twigg).
- **Functional consequence:** GOF — *"this substitution has been shown to activate SMO in the absence of Hh signaling"* (Twigg abstract); constitutive activation in Smo⁻/⁻ MEFs and increased proliferation in ameloblast-lineage cells (Sweeney 2014, PMID 24859340: *"a frequently occurring SMO alteration encoding p.Leu412Phe is an activating mutation"*).
- **Population frequency:** **Absent** from controls — myVariant.info returned no gnomAD frequency; Twigg confirmed absence from ExAC/ESP. Consistent with a somatic/constitutionally-lethal variant.
- **Somatic vs germline:** exclusively **somatic/mosaic** in CJS; recurrent oncogenic hotspot (COSMIC COSM216037).

**Tissue mosaicism (quantitative — Twigg 2016, the key dataset; 37 samples, 10 subjects):**
- Mutant allele **substantially <50%** in all but one sample, confirming mosaicism.
- Highest in affected/internal tissues: occipital meningocele **20%**, cerebellar medulloblastoma **43%** (subject 5); abdominal smooth-muscle tumour **35–37%** (subject 6).
- **Blood unreliable:** *"levels of c.1234T ranged from 0.03% to 0.5%, which we believe is below the threshold for clinical diagnosis (1%)."* **Saliva** better (mean 3.6%, range 0.11–7.1%).
- Diagnostic lesson: *"the optimum strategy for detecting mosaic mutations in CJS is to sample affected skin and tissue from internal organs if available."*

Corroborating fractions (primary literature): Wigby 2017 — affected epidermis **34.7%**, dermis **16.2%**, intestinal hamartoma **25.6%**; Lovgren 2020 — case 1 hyper-/hypopigmented skin **2.2%/2.9%** (low, attributed to sampling dermal fibroblasts vs epidermal lesion), case 2 medulloblastoma **45.7%**, blood 0.68%; Rodríguez-Sánchez 2026 (HTS) — skin **23%**, blood absent.

**Modifier genes:** none. **Epigenetics:** no CJS-specific data (tumour-level medulloblastoma methylation subgroups exist but are not germline-disease data). **Chromosomal abnormalities:** none causal — karyotype and microarray **normal** (Grange 2008; Wigby 2017: 46,XX, no pathogenic CNV).

---

## 5. Environmental Information

**Environmental factors / toxins / radiation / occupational:** **None implicated.** **Lifestyle:** not applicable (congenital, no behavioural contribution). **Infectious agents:** not applicable. Source: **absence of evidence across primary literature and Orphanet**.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. In **early embryogenesis**, a **post-zygotic C>T substitution** at *SMO* c.1234 yields **p.Leu412Phe** in a cell subset → **somatic mosaicism** (demonstrated: variable allele fractions across tissues). *Branch point:* the **timing and lineage** of this event set which tissues carry the mutation and at what burden — determining multisystem CJS vs restricted phenotypes (Happle–Tinschert, segmental BCNS, isolated basaloid follicular hamartoma).
2. Mutant Leu412Phe in **TM helix 5 locks SMO in an active conformation**, signalling **independently of Hedgehog ligand and of PTCH1 de-repression** → **constitutive Hedgehog-pathway activation** `GO:0045880 (positive regulation of smoothened signaling pathway)`. *Demonstrated* in Smo⁻/⁻ MEFs and ameloblast cells (Twigg; Sweeney 2014).
3. Constitutively active SMO at the **primary cilium** `GO:0060170 (ciliary membrane)` / `GO:0005929 (cilium)` **drives GLI2/GLI3 processing toward activator forms** → **excess GLI-mediated transcription** `GO:0007224 (smoothened signaling pathway)`. (Pathway mechanism demonstrated generally; **inferred** for CJS tissues.)
4. Excess Hh/GLI output perturbs morphogenesis **dose- and cell-type-dependently**, giving the branched phenotype:
   - **Limb bud** `UBERON:0004347 (limb bud)` `GO:0030326 (embryonic limb morphogenesis)` → **preaxial polydactyly/syndactyly**.
   - **Cranial sutures** `UBERON:0002489 (coronal suture)` `GO:0060363 (cranial suture morphogenesis)` → **unicoronal craniosynostosis**.
   - **Forebrain/corpus callosum** `UBERON:0002336 (corpus callosum)` `GO:0022038 (corpus callosum development)` → **callosal agenesis, hemimegalencephaly, polymicrogyria** (overlap with PI3K-AKT-mTOR mosaic brain overgrowth, per Twigg).
   - **Neural crest-derived facial primordia** `CL:0011012 (neural crest cell)` → **facial asymmetry/dysmorphism** (Jeong 2004, PMID 15107405: *"Hh signaling in NCCs is essential for normal patterning and growth of the face"*).
   - **Gut mesenchyme** `UBERON:0000160 (intestine)` `GO:0048565 (digestive tract development)` → **malrotation, smooth-muscle hamartomas/myofibromas, dysmotility**. Twigg: bowel abnormalities *"are consistent with the documented role of murine SHH and IHH, produced by the endodermal epithelium, as primary factors in the patterning and organogenesis of the gut."* Supported by Shh⁻/⁻ malrotation (Ramalho-Santos 2000, PMID 10821773) and gut-mesenchyme Smo loss reducing smooth muscle/enteric neurons.
   - **Eye** `UBERON:0001769 (iris)` `GO:0043010 (camera-type eye development)` → **coloboma, microphthalmia**.
   - **Skin** `UBERON:0002097 (skin of body)` → Blaschko-linear pigmentary lesions, atrophy, ectopic hair, basaloid follicular proliferations.
5. Where constitutive Hh confers **proliferative/survival advantage**, the same lesion is an **oncogenic driver** → benign (smooth-muscle hamartoma/myofibroma, trichoblastoma, basaloid follicular hamartoma, nevus sebaceus, odontogenic keratocyst) and malignant (**desmoplastic/SHH-activated medulloblastoma** `HP:0002885 (Medulloblastoma)`) neoplasia. The identical p.L412F is a recurrent somatic driver in sporadic medulloblastoma, basal cell carcinoma, ameloblastoma, and meningioma.
6. **Selection shapes the mosaic** (Twigg, partly **inferred**): the variant has *"a spectrum of negative and positive selective consequences… depending on cell type, which most likely explains the apparent evolution of skin lesions and low mutation levels in blood (negative selection) and the predisposition to tumorigenesis (positive selection)."*

### Category checklist
- **Molecular pathways:** Hedgehog–PTCH1–SMO–GLI (`GO:0007224`); cross-talk with **PI3K-AKT-mTOR/PKA** can independently activate GLI (relevant to downstream therapy).
- **Cellular processes:** increased proliferation `GO:0008283`; dysregulated differentiation (reduced smooth-muscle-actin differentiation in Hh-overactive gut mesenchyme — Zhang 2001, PMID 11133163: *"increased cell numbers and attenuated expression of the differentiation marker smooth muscle actin"*).
- **Protein dysfunction:** constitutive GPCR activation (GOF), conformational "locking" at TM5; no misfolding/aggregation.
- **Immune/metabolic:** not involved.
- **Tissue damage:** developmental malformation + neoplastic proliferation, not degenerative injury; GI dysmotility from combined structural + enteric-nervous-system `GO:0048484 (enteric nervous system development)` disruption.

### Cell types / compartments (CL, GO)
Keratinocytes `CL:0000312 (keratinocyte)` and skin fibroblasts (closest `CL:0002620 "skin fibroblast"`); enteric smooth-muscle cells `CL:0002504 (enteric smooth muscle cell)` `GO:0035645 (enteric smooth muscle cell differentiation)` and enteric neurons `CL:0007011 (enteric neuron)`; cerebellar granule-cell precursors `CL:0002362 (cerebellar granule cell precursor)` `GO:0021924 (cell proliferation in external granule layer)`; neural crest cells `CL:0011012 (neural crest cell)`; osteoblasts `CL:0000062 (osteoblast)` `GO:0001503 (ossification)`; hair-follicle cells `CL:0002559 (hair follicle cell)`. Subcellular: **primary cilium/ciliary membrane** `GO:0060170 (ciliary membrane)`.

**Omics profiling:** no dedicated CJS transcriptomic/proteomic/metabolomic studies; functional genomics limited to activating-mutation assays. Chemical entities (therapeutics): `CHEBI:66903 (vismodegib)`, `CHEBI:90863 (sonidegib)`, `CHEBI:759843 (arsenic trioxide)`.

---

## 7. Anatomical Structures Affected

**Organ/system (primary):** integument `UBERON:0002097 (skin of body)`; skeleton (digits `UBERON:0001463 (manual digit 1)`, `UBERON:0003631 (pedal digit 1)`; cranial sutures `UBERON:0002489 (coronal suture)`); **CNS** (corpus callosum `UBERON:0002336`, cortex, cerebellum `UBERON:0002037 (cerebellum)`, ventricles); **eye** (iris `UBERON:0001769`); **GI tract** (intestine `UBERON:0000160`, mesentery `UBERON:0002095 (mesentery)`, esophagus, anus). **Secondary:** genitourinary (hydronephrosis), growth.

**Tissue/cell:** epidermal keratinocytes, dermal fibroblasts; visceral/enteric smooth muscle and ganglia; cerebellar granule precursors; neural-crest derivatives; hair-follicle epithelium; cranial osteoblasts.

**Subcellular:** primary cilium/ciliary membrane `GO:0060170`; plasma membrane (7-TM receptor).

**Localization / lateralization:** characteristically **asymmetric / segmental / unilateral**, reflecting mosaic origin — unicoronal synostosis, unilateral hemimegalencephaly, Blaschko-linear skin, asymmetric limb/eye findings. The asymmetry is itself a diagnostic clue to mosaicism.

---

## 8. Temporal Development

**Onset:** **congenital** (`HP:0003577` 10/10; Orphanet "Neonatal"). Some features prenatally detectable (absent cavum septum pellucidum, pyelectasis — Wigby). Some skin lesions **evolve postnatally** (hypopigmentation by ~6 months). **Pattern:** congenital non-progressive malformation with superimposed **later neoplastic** events (medulloblastoma incidentally at 17 months in one Twigg subject; age 2 in Lovgren case 2).

**Progression:** malformations **static**; GI disease **recurrent/relapsing**; tumour risk **lifelong**. No syndrome staging system; medulloblastomas staged by standard CNS-tumour criteria.

**Course/duration:** lifelong; ranges from **mild** (Thomas 2006 — polysyndactyly + skin only) to **severe/fatal in infancy** (Wigby — infant died ~9 months on hospice).

**Remission:** N/A for malformations; tumours can achieve treatment-induced remission (desmoplastic medulloblastoma *"treated successfully by surgical resection, chemotherapy, and radiotherapy"*).

**Critical periods:** the **embryonic window** of the post-zygotic mutation determines tissue distribution/burden (chief severity determinant); Hh-dependent morphogenesis windows (limb, suture, gut, neural crest) are the vulnerable periods (cf. SAG-induced cleft lip window E9.5–E10.5, Mao 2026, PMID 42275746).

---

## 9. Inheritance and Population

**Epidemiology:** Orphanet point prevalence **"<1/1,000,000"** (validated); validated "Case(s)" entry (count 9, sourced to PMID 18798318). Lovgren 2020: *"Since 1995, 13 cases of CJS have been reported."* **Incidence** not established.

**Genetic etiology:**
- **Inheritance:** **somatic mosaic/sporadic**, not Mendelian. Orphanet "Not applicable"; HPO `HP:0001442 (Typified by somatic mosaicism)`. The grouping "mosaic SMO syndrome" (`MONDO:1030005`) is curated "AD" for convenience, but constitutional heterozygosity is presumed **lethal**.
- **Penetrance/expressivity:** **highly variable expressivity** governed by mosaic burden/timing; penetrance is not meaningful for a somatic driver.
- **Anticipation:** N/A. **Recurrence risk:** effectively **negligible** (post-zygotic; parental blood negative); no germline/gonadal mosaicism observed.
- **Founder effect/consanguinity/carrier frequency:** N/A (no inherited allele; Lovgren case 1's consanguinity was coincidental, variant somatic).

**Population demographics:** no ethnic predilection (European, Hispanic-Samoan, Pakistani, Slovak patients) — **worldwide** sporadic de novo event. **Sex ratio:** no established bias (Twigg ~balanced; Wigby series 7 M:4 F). **Age:** congenital/pediatric onset; the segmental/oligosymptomatic end reaches adulthood (52-year-old in segmental-BFH report).

---

## 10. Diagnostics

**Clinical/lab:** no disease-specific serum biomarker; diagnosis is **clinical + molecular**.
- **Imaging:** skull radiograph/CT (unicoronal synostosis); brain **MRI** `NCIT:C16809 (Magnetic Resonance Imaging)` (callosal agenesis, hemimegalencephaly, polymicrogyria, ventriculomegaly, Chiari I, meningocele); contrast GI / MR enterography (malrotation, duplication, pseudo-obstruction); renal US. Wigby recommends a **contrast study to exclude malrotation** and abdominal MRI in newly diagnosed patients.
- **Histopathology:** skin biopsy `NCIT:C51692 (Skin Biopsy)` (nevus sebaceus, trichoblastoma `NCIT:C27132 (Trichoblastoma)`, basaloid follicular hamartoma); bowel/mesenteric nodules show *"bundles of smooth muscle with associated ganglion cells"* (Wigby); rectal suction biopsy to **exclude Hirschsprung** (ganglion cells present in CJS).

**Genetic testing (definitive):**
- Targeted detection of the mosaic *SMO* c.1234C>T by **deep/NGS** `NCIT:C101293 (Next Generation Sequencing)` of **affected tissue** — standard-depth blood sequencing **misses** the low-level mosaic. Twigg: sample **affected skin + internal-organ/FFPE tissue**; **saliva** beats blood (mean 3.6% vs 0.03–0.5%).
- **WES/WGS:** CJS was *discovered* by WES with an allele-fraction/somatic comparison (MiG tool); standard-depth blood WES/WGS is typically **falsely negative** — prefer high-depth targeted resequencing of exon 6.
- **Microarray/karyotype/FISH:** **normal** in CJS (used only to exclude differentials). Mitochondrial/repeat-expansion testing: N/A.

**Clinical criteria / differential:** no consensus criteria. Differential = the **mosaic Hedgehog spectrum** (Lovgren 2020): **Happle–Tinschert syndrome** `MONDO:1030006` (same variant; hallmark basaloid follicular hamartomas), **segmental/mosaic basal cell naevus (Gorlin) syndrome** `MONDO:0007187` (SMO or mosaic PTCH1), **isolated segmental basaloid follicular hamartoma**; plus **Greig cephalopolysyndactyly** `MONDO:0008287` (GLI3), **acrocallosal syndrome** `MONDO:0008708`, **Carpenter syndrome** `MONDO:0019012` (RAB23), **bi-allelic recessive SMO/hypothalamic-hamartoma disorder** (Le 2020, PMID 32413283, *"bi-allelic loss-of-function variations in SMO in seven individuals"* — mechanistically opposite), and PI3K-AKT-mTOR overgrowth/hemimegalencephaly disorders. **Key discriminator:** mosaic SMO p.L412F in affected tissue.

**Screening:** no population/newborn screening (too rare, somatic); for diagnosed individuals, **surveillance** (see §13).

---

## 11. Outcome / Prognosis

**Survival/mortality:** no formal statistics. Outcome is **bimodal** — many survive into adulthood with manageable malformations, but **GI disease is the principal cause of serious morbidity and can be fatal in infancy** (Wigby: newborn with malrotation/duplication, intractable pseudo-obstruction, failure to thrive [weight z = −3.32 at 8 months], declined ileostomy, **discharged to hospice and died**; cause not stated).

**Morbidity/function:** recurrent GI surgery and dysmotility/parenteral-nutrition dependence; craniosynostosis and limb surgery; variable developmental delay; visual impairment. No standardized disability/QoL metrics.

**Complications:** volvulus, pseudo-obstruction, massive GI hemorrhage, bowel perforation (segmental-BCNS overlap case), hydronephrosis, and **neoplasia** (benign tumours above; malignant desmoplastic/SHH medulloblastoma; BCC/ameloblastoma in the broader L412F spectrum). CJS medulloblastomas have been treated successfully; a 6-patient SHH-MB-with-somatic-SMO cohort (one with CJS) were all alive in complete remission at median 3.9 years, treated with chemotherapy and **no radiotherapy** (MDB-24 abstract, Neuro-Oncol 2024).

**Prognostic factors:** mutant allele burden/distribution; GI-malformation severity; CNS-malformation severity; tumour development. Wigby: GI prognosis *"is guarded as symptoms often recur or persist despite surgical intervention."* No validated prognostic biomarker.

---

## 12. Treatment

Management is **symptomatic, surgical, and surveillance-based**; **no approved disease-modifying therapy**, and **no CJS-specific trial** (ClinicalTrials.gov returned **0 studies** for "Curry-Jones" this session).

**Surgical/interventional (mainstay):** craniosynostosis repair / craniofacial reconstruction (`NCIT:C25351 (Reconstructive Surgery)` / `NCIT:C15329 (Surgical Procedure)`; no exact "craniofacial surgery" NCIT term); **Ladd procedure** `NCIT:C168307 (Ladd Procedure)` for malrotation; resection of smooth-muscle hamartomas/leiomyomas `NCIT:C164212 (Tumor Resection)`; subtotal **colectomy** `NCIT:C15209 (Colectomy)` for volvulus/obstipation; **gastrostomy** `NCIT:C52006 (Gastrostomy)`, consideration of **ileostomy** `NCIT:C15257 (Ileostomy)`; polydactyly/syndactyly correction; orthopedic limb-length correction.

**Supportive/rehabilitative:** enteral and **parenteral nutrition** (closest `NCIT:C29484 (Total Parenteral Nutrition)`); laxatives/rectal washouts `NCIT:C29697 (Laxative)`; developmental/physical/occupational therapy `NCIT:C15302 (Physical Therapy)`; **hospice/palliative care** `NCIT:C15252 (Hospice Care)`.

**Oncologic:** medulloblastoma — resection, **chemotherapy** `NCIT:C15632 (Chemotherapy)` ± **radiotherapy** `NCIT:C15313 (Radiation Therapy)`.

**Targeted/experimental — Hedgehog inhibition (rational, not established for CJS):**
- Twigg flagged the rationale: p.L412F constitutively activates SMO, *"This raises therapeutic possibilities for using recently generated Hh-pathway inhibitors."*
- **Vismodegib** `CHEBI:66903` / `NCIT:C74038 (Vismodegib)`: in a **segmental BCNS** case with identical p.L412F, *"the patient responded to vismodegib therapy"* (Khamaysi 2016, PMID 26822128); Twigg cites 4-month vismodegib causing *"cessation of the appearance of new lesions and shrinkage of some existing BCCs."* **Caveats:** (i) some data show p.L412F **confers vismodegib resistance** (Atwood 2015, PMID 25759020 — SMO mutations in 50% of resistant BCCs); (ii) SMO inhibitors cause **irreversible premature growth-plate fusion and short stature in children** after prolonged exposure (>140 days) (Robinson 2017, PMID 29050204) — a major pediatric limitation.
- **Downstream alternatives** (Twigg): **arsenic trioxide** `CHEBI:759843` (GLI inhibitor; inhibits L412F activation — Sweeney 2014), other GLI inhibitors, or **PI3K-AKT-mTOR inhibitors**. **Sonidegib** `CHEBI:90863` — approved SMO inhibitor, but **no reported CJS use**.
- All targeted use is anecdotal/extrapolated — leads, not standard of care.

**Pharmacogenomics:** tumour SMO genotype predicts SMO-inhibitor response (PTCH1-mutant responsive vs SUFU-mutant/MYCN-amplified resistant — Kool 2014, PMID 24651015); L412F may itself be a resistance allele.

---

## 13. Prevention

- **Primary:** **none possible** — sporadic embryonic mutation, no modifiable trigger.
- **Secondary / surveillance (the actionable level):** no formal guideline, but reported recommendations: **GI vigilance** in infants (contrast study to exclude malrotation, abdominal MRI, early surgical consult, caregiver education, nutrition monitoring — Wigby 2017); **tumour surveillance** given medulloblastoma/trichoblastoma/BCC/keratocyst/smooth-muscle-tumour risk, including monitoring new/changing skin lesions (Lovgren 2020; Atzmony 2022: *"patients should be monitored regularly for new or changing skin lesions"*). No validated imaging-surveillance protocol published.
- **Tertiary:** complication management (nutrition, obstruction, hydrocephalus, visual rehabilitation).
- **Immunization/public-health/environmental/prophylaxis:** N/A.
- **Genetic counseling** `NCIT:C15240 (Genetic Counseling)`: reassure **negligible recurrence risk** (post-zygotic, parental blood negative) and negligible offspring risk; counsel that the variant is typically **undetectable in blood**, so **tissue testing** is required. Prenatal/PGT not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy/orthologue:** Mouse **Smo** (*Mus musculus* `NCBITaxon:10090 (Mus musculus)`): NCBI Gene **319757**, MGI:108075, chromosome 6, orthologous to human *SMO*.
- **Natural disease:** **None** — OMIA returned **"No phene records found"** for SMO; no naturally occurring animal counterpart. Not a veterinary or zoonotic entity.
- **Comparative biology:** Hedgehog–Smoothened signalling is **deeply conserved** across vertebrates (and invertebrates), so disease *mechanisms* are conserved even though the mosaic human syndrome has no natural animal analogue.

---

## 15. Model Organisms

No model engineered specifically for CJS (no mosaic Smo-L412F mouse found). Relevant models address the pathway and the recurrent mutation. Source: **model-organism literature**.

- **Smo⁻/⁻ MEFs + mutant SMO** (key **in-vitro** functional model): p.L412F → constitutive ligand-independent Hh activation and increased proliferation (Twigg 2016; Sweeney 2014, PMID 24859340). *Limitation:* cellular, not organismal.
- **R26-SmoM2 conditional constitutively-active Smoothened mouse** (SmoM2 = mouse Trp535Leu): with CreER/sporadic activation, *"All mice exhibited rhabdomyosarcoma and basal cell carcinoma; 40% also developed medulloblastoma"* (Mao 2006, PMID 17047082); Math1-Cre;SmoM2 reliably gives medulloblastoma. *Limitation:* models tumour predisposition, uses W535L not L412F, no CJS malformations.
- **Developmental Hh-gain/loss models** supporting the malformation mechanism: neural-crest Hh ablation → facial defects (Jeong 2004, PMID 15107405); Shh⁻/⁻ → GI malrotation/duodenal stenosis (Ramalho-Santos 2000, PMID 10821773); constitutive Hh in gut mesenchyme → failed smooth-muscle differentiation (Zhang 2001, PMID 11133163); SAG exposure → cleft lip (Mao 2026, PMID 42275746).
- **Phenotype recapitulation:** partial and axis-specific; **no single model reproduces the integrated mosaic multisystem picture**, largely because constitutional SMO activation is embryonic-lethal (the same reason the human disease is only ever mosaic).
- **Resources:** MGI (MGI:108075); SmoM2 (Gt(ROSA)26Sor-SmoM2) conditional allele is a standard IMSR/Jackson reagent.

---

## Key references (retrieved and read this session)

- **Twigg SRF, et al.** A Recurrent Mosaic Mutation in SMO… Is the Major Cause of Curry-Jones Syndrome. *Am J Hum Genet.* 2016;98(6):1256-1265. **PMID 27236920**, PMC4908219, doi:10.1016/j.ajhg.2016.04.007. *(CC-BY full text read.)*
- **Wigby K, et al.** Gastrointestinal disorders in Curry-Jones syndrome… *Am J Med Genet A.* 2017;173(6):1586-1592. **PMID 28386950**, PMC5933242. *(CC-BY full text read.)*
- **Lovgren M-L, et al.** Happle-Tinschert, Curry-Jones and segmental basal cell naevus syndromes… the mosaic hedgehog spectrum. *Br J Dermatol.* 2020;182(1):212-217. **PMID 31120550**, PMC6972552. *(CC-BY full text read.)*
- **Grange DK, et al.** Two new patients with Curry-Jones syndrome with trichoblastoma and medulloblastoma… *Am J Med Genet A.* 2008;146A(20):2589-2597. **PMID 18798318**.
- **Temple IK, et al.** …the Curry Jones syndrome. *Clin Dysmorphol.* 1995;4(2):116-129. **PMID 7606318**.
- **Thomas ER, et al.** Mild case of Curry-Jones syndrome. *Clin Dysmorphol.* 2006;15(2):115-117. **PMID 16531740**.
- **Porath B, et al.** …medulloblastoma in a patient with Curry-Jones syndrome. *Clin Genet.* 2020;97(4):670-671. **PMID 31825089**.
- **Khamaysi Z, et al.** Segmental basal cell naevus syndrome caused by an activating mutation in smoothened. *Br J Dermatol.* 2016;175(1):178-181. **PMID 26822128**.
- **Zenker M, et al.** A postzygotic SMO mutation caused the original case of Happle-Tinschert syndrome. *Acta Derm Venereol.* 2018;98(5):534-535. **PMID 29335739**.
- **Atzmony L, et al.** Segmental basaloid follicular hamartomas derive from a post-zygotic SMO p.L412F variant… *Am J Med Genet A.* 2022;188(12):3525-3530. **PMID 35972041**, PMC9669121.
- **Le TL, et al.** Bi-allelic Variations of SMO… *Am J Hum Genet.* 2020;106(6):779-792. **PMID 32413283** (distinct recessive disorder — differential).
- **Sweeney RT, et al.** Recurrent SMO and BRAF mutations in ameloblastomas. *Nat Genet.* 2014;46(7):722-725. **PMID 24859340**.
- **Atwood SX, et al.** Smoothened variants explain the majority of drug resistance in BCC. *Cancer Cell.* 2015;27(3):342-353. **PMID 25759020**.
- **Mao J, et al.** A novel somatic mouse model… Hedgehog pathway. *Cancer Res.* 2006;66(20):10171-10178. **PMID 17047082**.
- **Robinson GW, et al.** Vismodegib growth-plate fusions in children. *Oncotarget.* 2017;8(41):69295-69302. **PMID 29050204**.
- Structured databases (this session): MONDO:0011134 / MONDO:1030005 (OLS4); Orphanet 1553 (Orphadata — prevalence, Neonatal onset, ICD-10 Q87.0); ClinVar VCV000245609; HGNC:11119; ClinGen SMO curation (**mosaic SMO syndrome — Definitive**, Craniofacial Malformations GCEP, 2023-11-16); OMIA (no SMO entry); ClinicalTrials.gov (0 trials).

### Data gaps / caveats
- Frequencies rest on **≤13 patients**; the n/10 HPO annotations derive from the single Twigg cohort — treat percentages as indicative.
- OMIM and Orphanet **HTML were bot-blocked**; disease-level facts came from OLS4/Orphadata mirrors and CC-BY literature.
- **No ICD-11 code** retrievable from Orphanet cross-references.
- **No gnomAD frequency** record for the variant (consistent with absence in controls).
- **No HPO term** exists for *trichoblastoma*, *basaloid follicular hamartoma*, or *small-intestinal leiomyoma* — captured via parent terms (`HP:0012842 (Skin appendage neoplasm)`, `HP:0034793 (Small intestinal hamartoma)`) or descriptively.
- Hh-inhibitor efficacy in CJS/L412F is **contradictory** (response vs resistance) and anecdotal — explicitly a lead, not established therapy.

---

A quick note on two things worth flagging for the KB, since they bear on your lump/split and germline/somatic practices: (1) ClinVar now carries this single variant under **three separate interpretive frames** (germline P/LP for CJS, Oncogenic for meningioma, Tier II somatic for WNT-medulloblastoma) — the medulloblastoma condition label there is "WNT-activated," which is almost certainly a submitter mislabel given CJS/SMO tumours are SHH-driven; I'd treat that condition annotation as suspect rather than importing it. (2) MONDO models CJS as a child of both `MONDO:0015338 (syndromic craniosynostosis)` and the grouping `MONDO:1030005 (mosaic SMO syndrome)`, the latter also parenting Happle–Tinschert — a genuine split-vs-lump decision point if you curate the spectrum as one module or several.

I could not write the report to disk (write permission wasn't granted), so it's delivered inline above. If you'd like it as a file in the working directory, re-run with write access and I'll save it.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 99 |
| Resolved | 94 |
| Unresolved (possible confabulation) | 5 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 94 |
| On topic | 20 |
| Off topic | 8 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC12012111` (1 mention) - Identifier did not resolve to a record
- `PMC:PMC9325487` (1 mention) - Identifier did not resolve to a record
- `PMC:PMC7004061` (1 mention) - Identifier did not resolve to a record
- `PMC:PMC7171178` (1 mention) - Identifier did not resolve to a record
- `PMC:PMC10772074` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27236920` *(abstract only)*: "intrinsic hypermutability is not predicted"
  - Text part not found as substring: 'intrinsic hypermutability is not predicted' (note: only abstract available for PMID:27236920, full text may contain this excerpt)
- `PMID:27236920` *(abstract only)*: "not visible at birth but had developed by the age of 6 months"
  - Text part not found as substring: 'not visible at birth but had developed by the age of 6 months' (note: only abstract available for PMID:27236920, full text may contain this excerpt)
- `PMID:27236920` *(abstract only)*: "might indicate that constitutional mutations are not compatible with life"
  - closest text in source: "Somatic SMO mutations that result in constitutive activation have been described in several tumors, including medulloblastoma, ameloblastoma, and basal cell carcinoma"
- `PMID:27236920` *(abstract only)*: "is to sample affected skin and tissue from internal organs if available"
  - closest text in source: "Cerebellar medulloblastoma has been described in a single affected individual; in another, biopsy of skin lesions showed features of trichoblastoma"
- `PMID:27236920` *(abstract only)*: "treated successfully by surgical resection, chemotherapy, and radiotherapy"
  - Text part not found as substring: 'treated successfully by surgical resection, chemotherapy, and radiotherapy' (note: only abstract available for PMID:27236920, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC13230558` (1 mention) - A neural-symbolic AI agent system for biomedical concept mapping.
  - shared terms: none
- `PMC:PMC12151239` (1 mention) - The ClinGen Syndromic Disorders Gene Curation Expert Panel: Assessing the clinical validity of 111 gene-disease relationships.
  - shared terms: syndrome
- `PMC:PMC8306115` (1 mention) - Ciliary Signalling and Mechanotransduction in the Pathophysiology of Craniosynostosis.
  - shared terms: primary
- `PMC:PMC9068835` (1 mention) - Lessons learnt from multifaceted diagnostic approaches to the first 150 families in Victoria's Undiagnosed Diseases Program.
  - shared terms: none
- `PMC:PMC5941489` (1 mention) - A child with multiple congenital anomalies due to partial trisomy 7q22.1 → qter resulting from a maternally inherited balanced translocation: a case report and review of literature.
  - shared terms: patient
- `PMC:PMC8122153` (1 mention) - Genetics and therapy for pediatric eye diseases.
  - shared terms: cell
- `PMC:PMC8302742` (1 mention) - Ocular coloboma-a comprehensive review for the clinician.
  - shared terms: none
- `PMC:PMC6787759` (1 mention) - The Molecular Basis of Human Anophthalmia and Microphthalmia.
  - shared terms: cell

Weighed against this report's own most characteristic terms: `smo`, `variant`, `medulloblastoma`, `cjs`, `mosaic`, `twigg`, `patient`, `tumour`, `skin`, `syndrome`, `cell`, `hedgehog`, `wigby`, `found`, `tissue`, `lovgren`, `primary`, `mutation`, `malrotation`, `recurrent`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1111/bjd.18150`: "timing of the mutation, tissue distribution and the consequent mutant load"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 144 |
| Resolved | 100 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 39 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 99 |
| Terms named correctly | 98 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:1030005` (5 mentions) - the report calls it "mosaic SMO syndrome", "OLS4"; MONDO calls it **mosaic SMO syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:1030005` - called "mosaic SMO syndrome", "OLS4"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:601707` (6 mentions)
- `ORPHA:1553` (1 mention)
- `MGI:108075` (3 mentions), reported as "Resources:** MGI"
- `Orphanet:1553` (2 mentions)
- `OMIM:601500` (2 mentions)

### Terms the ontology service could not be reached for

38 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0011134` (9 mentions)
- `HP:0001841` (3 mentions)
- `HP:0010066` (2 mentions)
- `HP:0009942` (2 mentions)
- `HP:0001263` (2 mentions)
- `HP:0001274` (2 mentions)
- `HP:0002119` (2 mentions)
- `HP:0011315` (2 mentions)
- `HP:0000612` (2 mentions)
- `HP:0000324` (2 mentions)
- `HP:0010603` (2 mentions)
- `HP:0002436` (2 mentions)
- `HP:0001250` (2 mentions)
- `HP:0000126` (2 mentions)
- `GO:0042733` (1 mention)
- `GO:0048565` (2 mentions)
- `GO:0021924` (2 mentions)
- `CL:0000312` (2 mentions)
- `UBERON:0002097` (3 mentions)
- `UBERON:0002095` (2 mentions)
- `UBERON:0002336` (3 mentions)
- `NCIT:C25351` (2 mentions)
- `CHEBI:759843` (3 mentions)
- `NCIT:C15240` (2 mentions)
- `HP:0001177` (1 mention)
- `HP:0001075` (1 mention)
- `HP:0010610` (1 mention)
- `HP:0000588` (1 mention)
- `HP:0007957` (1 mention)
- `HP:0000581` (1 mention)
- `HP:0001355` (1 mention)
- `HP:0002539` (1 mention)
- `HP:0002580` (1 mention)
- `HP:0100668` (1 mention)
- `HP:0000028` (1 mention)
- `UBERON:0004347` (1 mention)
- `CL:0002559` (1 mention)
- `CHEBI:90863` (2 mentions)

### Terms whose obsolescence could not be checked

35 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:1030006` (3 mentions)
- `HP:0007535` (2 mentions)
- `HP:0001338` (2 mentions)
- `HP:0011318` (2 mentions)
- `HP:0012450` (2 mentions)
- `HP:0000568` (2 mentions)
- `HP:0002885` (2 mentions)
- `HP:0012842` (2 mentions)
- `HP:0010815` (2 mentions)
- `GO:0007224` (3 mentions)
- `GO:0048484` (2 mentions)
- `CL:0007011` (2 mentions)
- `UBERON:0000160` (3 mentions)
- `UBERON:0002037` (2 mentions)
- `UBERON:0001463` (2 mentions)
- `GO:0005929` (2 mentions)
- `HP:0001442` (3 mentions)
- `MONDO:0008287` (2 mentions)
- `HP:0001363` (1 mention)
- `HP:0002645` (1 mention)
- `HP:0000316` (1 mention)
- `HP:0032612` (1 mention)
- `HP:0010055` (1 mention)
- `HP:0007572` (1 mention)
- `HP:0005593` (1 mention)
- `HP:0008065` (1 mention)
- `HP:0025480` (1 mention)
- `HP:0002025` (1 mention)
- `HP:0001508` (1 mention)
- `HP:0004322` (1 mention)
- `GO:0030326` (1 mention)
- `GO:0043010` (1 mention)
- `NCIT:C51692` (1 mention)
- `NCIT:C15329` (1 mention)
- `NCIT:C15252` (1 mention)