---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T12:06:27.884545'
end_time: '2026-12-03T12:15:15.161949'
duration_seconds: 527.28
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Human Herpesvirus 8 Infection
  mondo_id: MONDO:0005187
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: HHV8 infection; Human Herpes Virus 8 infection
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
  web_search_requests: 19
  num_turns: 26
  total_cost_usd: 2.4217840500000003
  session_id: b1d32765-46fa-4c86-ad95-cdc3085747ae
  stop_reason: end_turn
  tool_calls: 24
  retrieval_calls: 24
  assistant_text_blocks: 1
citation_count: 89
reference_validation:
  total_references: 58
  verified: 58
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 43
  quotes_valid: 6
  quotes_unsupported: 37
  unsupported_quote_references:
  - PMID:7997879
  - PMID:35085400
  - PMC:PMC8263487
  - PMC:PMC2499990
  - PMC:PMC6473499
  - PMC:PMC7911267
  - PMC:PMC7551196
  - PMC:PMC5487577
  - PMC:PMC7829929
  - PMC:PMC6893419
  - PMC:PMC4628858
  - PMC:PMC6532075
  - PMC:PMC4246215
  - PMC:PMC5911708
  - PMC:PMC4256906
  - PMC:PMC6164965
  - PMC:PMC2681582
  - PMC:PMC96171
  - PMC:PMC6090874
  - PMC:PMC11680326
  - PMC:PMC5423846
  - PMC:PMC6311702
  - PMID:34862247
  - PMID:25331113
  - PMC:PMC7993110
  - PMC:PMC6876619
  - PMID:26476352
  - DOI:10.1007/s11262-024-02054-x
  - PMC:PMC10978641
  quotes_not_checkable: 3
  relevance_assessed: 58
  on_topic: 32
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 53
  not_found: 1
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.018
  labels_checked: 8
  labels_matching: 6
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C1702
    reported_labels:
    - verify
    ontology_label: Rituximab
  labels_variant: 1
  unresolved_terms:
  - HP:0007498
  obsolete_terms:
  - term_id: GO:0051092
    ontology_label: obsolete positive regulation of NF-kappaB transcription factor
      activity
  service_unreachable: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Human Herpesvirus 8 Infection
- **MONDO ID:** MONDO:0005187 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** HHV8 infection; Human Herpes Virus 8 infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Human Herpesvirus 8 Infection** covering all of the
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

**Interpretation note:** MONDO:0005187 ("human herpesvirus 8 infection") is an **infectious disease, not a Mendelian disorder** — the template's "causal gene(s): not recorded" is correct, and there is **no human causal gene**. The causal agent is a virus, *Human gammaherpesvirus 8* (HHV-8 / Kaposi sarcoma–associated herpesvirus, KSHV), whose own genes (notably *ORF73*/LANA, *ORF72*/vCyclin, *ORF71*/vFLIP, *ORF74*/vGPCR, *K2*/vIL-6, *K1*, *K15*) are the oncogenic drivers. I therefore treat "the disease" as the infection plus its clinical spectrum (Kaposi sarcoma, primary effusion lymphoma, KSHV-MCD, KICS, germinotropic lymphoproliferative disorder), and report human genetic content as **host susceptibility** rather than causality. Sections where retrieval was thin are marked explicitly rather than filled from memory.

---

# Human Herpesvirus 8 Infection (MONDO:0005187)

## 1. Disease Information

**Overview.** HHV-8 infection is a lifelong infection by a gammaherpesvirus that establishes latency and, under conditions of immune dysregulation, drives a group of endothelial and B-lymphoid proliferative diseases. The virus was discovered in 1994 by Chang, Cesarman, Moore and colleagues using representational difference analysis on AIDS-associated Kaposi sarcoma (KS) tissue versus normal tissue from the same patient; the recovered sequences were present in **93% of 27 KS tissue samples**, absent from non-AIDS patient tissue, and present in 15% of non-KS tissue from AIDS patients, and resembled but differed from capsid and tegument genes of herpesvirus saimiri and Epstein–Barr virus — leading the authors to conclude they "likely represent a new human herpesvirus" (*Science* 1994;266:1865–1869; **PMID 7997879**) ([Weill Cornell record](https://vivo.weill.cornell.edu/display/pubid7997879), [Weill Cornell Pathology](https://pathology.weill.cornell.edu/research/publications/identification-herpesvirus-dna-sequences-aids-associated-kaposis-sarcoma)).

**Identifiers (retrieved).**
- **MONDO:0005187** — "human herpesvirus 8 infection," defined as an infectious process caused by human herpesvirus 8, associated with Kaposi sarcoma; parent class **MONDO:0005794** (Herpesviridae infectious disease); cross-referenced to **MeSH D006566** (Herpesviridae infections) plus UMLS/NCIT/MedGen codes ([MONDO node, SAIL Concept Library API](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005187/)).
- **MeSH D019288** — "Herpesvirus 8, Human," a species in genus *Rhadinovirus*, subfamily *Gammaherpesvirinae*, isolated from patients with AIDS-related and classical Kaposi sarcoma ([MeSH browser](https://meshb.nlm.nih.gov/record/ui?ui=D019288)).
- **Not retrieved / unverifiable:** I could **not** confirm the MeSH ID D000074305 suggested in some mappings; it returned no record. OMIM, Orphanet and ICD-10/ICD-11 codes for this entity were **not retrieved in this session** and I will not state them from memory. (Clinical guidance exists as "Human Herpesvirus-8 Disease" in the NIH HIV opportunistic-infection guidelines, [clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786).)

**Synonyms (retrieved/standard usage in sources):** HHV-8 infection; human herpesvirus 8 infection; Kaposi sarcoma–associated herpesvirus (KSHV) infection; HHV-8 disease; KSHV-associated diseases (KAD) ([PMC7993110](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993110)).

**Information provenance.** Content below is overwhelmingly **aggregated disease-level** (systematic reviews, serosurveys, registries, GLOBOCAN, CDC surveillance, clinical trials), not individual-patient EHR data. The two individual-level-ish sources are the CDC transplant transmission surveillance reports and small prospective clinical cohorts (e.g., the 10-patient KICS series).

---

## 2. Etiology

### Causal factor (infectious)
The sole necessary cause is infection with HHV-8/KSHV, a *Gammaherpesvirinae*, genus *Rhadinovirus* ([MeSH D019288](https://meshb.nlm.nih.gov/record/ui?ui=D019288)). Infection alone is insufficient for disease: most seropositive people never develop KS, and disease emergence requires immune dysregulation (HIV, iatrogenic immunosuppression, aging).

### Risk factors — environmental/acquired
- **HIV co-infection.** A cited analysis found a **threefold increased risk of HHV-8 seropositivity in HIV-infected versus HIV-uninfected individuals** ([HHV-8 seroprevalence and genotype distribution in Africa, 1998–2017; PMID 30150604](https://pubmed.ncbi.nlm.nih.gov/30150604/), [full text PMC6164965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6164965/)). HIV is also the dominant modifier of progression to KS: KS was estimated at **24,500 HIV-attributable cases with a 70.6% attributable fraction** worldwide ([IARC global HIV-attributable cancer analysis, PMC12368413](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12368413/)).
- **Residence/origin in endemic regions**; **men who have sex with men**; **migrants from endemic regions** all show elevated prevalence outside endemic areas ([PMID 30150604](https://pubmed.ncbi.nlm.nih.gov/30150604/)).
- **Saliva exposure in childhood** — in general populations transmission is mainly in childhood, "with saliva being considered the most important vehicle of transmission," and infectious KSHV is demonstrable in saliva of KS patients ([Epidemiology and Transmission of KSHV, PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)).
- **Sexual contact** predominates in low-prevalence countries, though sources caution that "kissing and salivary exchange during hetero and homosexual contact is common," confounding separation of oral from sexual routes ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)).
- **Solid organ transplantation / iatrogenic immunosuppression.** CDC received **46 reports (2021–2025) of transplant recipients with suspected donor-derived KSHV complications, ~sixfold more than the prior five years**; 185 organs from those 46 deceased donors went to 153 recipients, and post-transplant KSHV infection was identified in **74 (48%)** ([CDC MMWR 2026;75(8), mm7508a1](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)). CDC flags donor **nonmedical drug use**, and infection in a co-recipient from the same donor, as risk signals.
- **Age and sex.** Seroprevalence rises from childhood to adulthood in African regions ([PMID 30150604](https://pubmed.ncbi.nlm.nih.gov/30150604/)); KS is the **5th most frequent cancer in males in sub-Saharan Africa (~16,982 new male cases, 2022)** ([GLOBOCAN 2022 SSA fact sheet](https://gco.iarc.who.int/media/globocan/factsheets/populations/963-sub-saharan-africa-fact-sheet.pdf)), indicating male predominance.

### Risk factors — host genetic (susceptibility, not causality)
- **HLA-B/C region.** The first GWAS for KSHV-associated traits (**4,365 individuals, Uganda**) found associations with **KSHV antibody response in the HLA-B/C region**; the authors noted no prior GWAS for KSHV-associated traits existed (*Nat Commun* 2020; **PMID 32737300**) ([PubMed](https://www.pubmed.gov/32737300/), [full text PDF](https://discovery-pp.ucl.ac.uk/10106849/1/s41467-020-17696-2.pdf)).
- **KIR–HLA class I combinations.** In people with HIV in Xinjiang, specific HLA class I variants and KIR genotypes were linked to KSHV infection and replication, supporting an NK-cell-mediated control model ([PMC10456215](https://pmc.ncbi.nlm.nih.gov/articles/PMC10456215)). Earlier work reported **KIR2DS1 with HLA-C2** common in Italian classic KS, and suggested **KIR3DS1 binding HLA-B Bw4-80I plus homozygous HLA-C1 "might prevent KSHV infection"** ([PMC4174341](https://pmc.ncbi.nlm.nih.gov/articles/PMC4174341)) — i.e., a candidate **protective** genotype.
- **HLA class II / antigen presentation.** A nested case-control study in the Multicenter AIDS Cohort Study reported "HLA-B-independent associations of HIV-KS with a variant HLA-DMB and linked TAP1 gene variants" ([*Genes Immun*, doi:10.1038/gene.2014.42](https://dx.doi.org/10.1038/gene.2014.42)).
- **Innate sensing — MAVS.** A two-phase GWAS in children with perinatal HIV found a **missense MAVS variant with suggestive association to KS (OR 3.8)**, not confirmed at genome-wide significance in adults; the authors proposed the **RIG-I/MAVS pathway** as a host-risk candidate ([PMC8047912](https://pmc.ncbi.nlm.nih.gov/articles/PMC8047912)).

**Caveat carried by the sources:** HLA/KIR findings are "suggestive and not yet replicated across populations"; many earlier studies used lenient significance thresholds without multiple-testing correction, as the Ugandan GWAS authors specifically flagged.

### Protective factors
- **Antiretroviral therapy (population level).** An unweighted average **27% decline in KS incidence between 2000–2010 and 2011–2016** was reported in sub-Saharan Africa, though with "limited evidence of a decline after antiretroviral therapy rollout in SSA" ([Burden of Kaposi sarcoma according to HIV status, PMID 35085400](https://pubmed.ncbi.nlm.nih.gov/35085400/); [full text PDF](https://eprints.whiterose.ac.uk/186693/1/1_s2.0_S1877782122000728_main.pdf)).
- **Reduction of iatrogenic immunosuppression**: post-transplant lesions "commonly occur within the first several months of immunosuppression therapy and regress with changes or reductions in immunosuppression" ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)).
- **Genetic:** the candidate KIR3DS1/HLA-B Bw4-80I/HLA-C1 combination above ([PMC4174341](https://pmc.ncbi.nlm.nih.gov/articles/PMC4174341)).
- **Not retrieved:** dietary or nutritional protective factors; gnomAD-based protective allele data for this condition. No GWAS Catalog/gnomAD queries were performed in this session.

### Gene–environment interaction
The clearest retrieved GxE axis is **host immunogenetics × immunosuppression**: KIR/HLA genotype modulates NK control of KSHV replication specifically in HIV-infected hosts ([PMC10456215](https://pmc.ncbi.nlm.nih.gov/articles/PMC10456215)), and the MAVS/RIG-I association was detected specifically in perinatally HIV-infected children ([PMC8047912](https://pmc.ncbi.nlm.nih.gov/articles/PMC8047912)). A second axis is **viral genotype × geography/ethnicity** (see §4). I retrieved no CTD/PheGenI formal GxE records for this disease.

---

## 3. Phenotypes

> Frequencies below are as reported in the retrieved sources. HPO terms are **suggestions** based on standard HPO labels for these clinical features; I did not query the HPO browser in this session, so treat the HP IDs as proposed mappings requiring validation.

### A. Primary infection (immunocompetent host)
| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO |
|---|---|---|---|---|---|
| Febrile craniocaudal maculopapular rash | Clinical sign | Childhood | Mild, self-limited | **5/6 suspected primary infections vs 10/75 controls, P<0.001** (*JAMA* 2002; **PMID 11886321**) | Maculopapular exanthem (HP:0007498); Fever (HP:0001945) |
| Mild upper respiratory symptoms | Symptom | Childhood | Mild | "mononucleosis-like illness consisting of fever, mild upper respiratory symptoms, and a maculopapular rash" ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)) | Recurrent upper respiratory tract infections (HP:0002788) |
| Asymptomatic infection | — | Any | — | The usual outcome in immunocompetent children ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)) | — |
| Fever + lymphadenopathy + splenomegaly (disseminated primary infection) | Signs | Any | Severe | "occurs mainly in immunocompromised patients" ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)) | Lymphadenopathy (HP:0002716); Splenomegaly (HP:0001744) |

The JAMA rash association rests on only six suspected primary cases and should be treated as **preliminary** ([PMID 11886321](https://pubmed.ncbi.nlm.nih.gov/11886321/)).

### B. Kaposi sarcoma
- Cutaneous patch/plaque/nodular lesions; "all early stage KS including patch and plaque were cutaneous and HHV-8 LANA+" ([PMC2499990](https://pmc.ncbi.nlm.nih.gov/articles/PMC2499990)). Suggested HPO: Neoplasm of the skin (HP:0008069), Cutaneous nodule-equivalent terms; Kaposi sarcoma itself maps best to a MONDO/NCIT term rather than HPO.
- **Pediatric KS has a distinct presentation with "a tendency for primary lymph node involvement"** ([PMC6010155](https://pmc.ncbi.nlm.nih.gov/articles/PMC6010155)) — HPO: Lymphadenopathy (HP:0002716).
- Progression: episodic/progressive, modulated by immune status; lesions can regress with reduced immunosuppression ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)).
- **Quality-of-life instruments specific to KS were not retrieved** in this session (no EQ-5D/SF-36/PROMIS KS data found).

### C. KSHV-associated multicentric Castleman disease (KSHV-MCD)
Characterized by **flares of inflammatory symptoms, edema, cytopenias, lymphadenopathy and splenomegaly**, with high mortality if untreated, mostly in people with HIV; concurrent KS is common ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMC5726416](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726416)). Course: **relapsing/flaring**. Suggested HPO: Lymphadenopathy (HP:0002716), Splenomegaly (HP:0001744), Edema (HP:0000969), Anemia (HP:0001903), Thrombocytopenia (HP:0001873), Fever (HP:0001945), Elevated C-reactive protein level (HP:0011227).

### D. KSHV inflammatory cytokine syndrome (KICS)
From a prospective series of 10 patients (all HIV-infected males; all with KS; 2 with PEL) ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/), [PMC4772848](https://pmc.ncbi.nlm.nih.gov/articles/PMC4772848)):

| Phenotype | Type | Frequency in series | Suggested HPO |
|---|---|---|---|
| Anemia | Lab | 10/10 | HP:0001903 |
| Hypoalbuminemia | Lab | 10/10 | HP:0003073 |
| Thrombocytopenia | Lab | 6/10 | HP:0001873 |
| GI disturbance, edema, respiratory symptoms, effusions | Symptoms/radiographic | Most common presenting features | HP:0011024; HP:0000969; HP:0002795; HP:0002202/HP:0001362 |
| Hyponatremia | Lab | In case definition | HP:0002902 |
| Fever, fatigue, cachexia | Symptoms | In case definition | HP:0001945; HP:0012378; HP:0004326 |
| Arthralgia, myalgia, altered mental state, neuropathy | Symptoms | Added in expanded definition | HP:0002829; HP:0003326; HP:0011446; HP:0009830 |

Severity: **severe; 6/10 died, median survival 13.6 months from KICS diagnosis** ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)).

### E. Primary effusion lymphoma (PEL)
"Lymphomatous growth in a liquid phase in body cavities, without associated extra-cavitary tumor masses" ([PMC6473499](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473499)); aggressive, poor prognosis, **median overall survival 22 months in treated patients** ([PMC6311702](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311702)). Suggested HPO: Pleural effusion (HP:0002202), Ascites (HP:0001541), Pericardial effusion (HP:0001698).

### F. KSHV/HHV8-positive germinotropic lymphoproliferative disorder (GLPD)
"Localized and sometimes multifocal lymph node involvement in otherwise healthy individuals"; mainly in **immunocompetent** hosts ([SEER Hematopoietic tool entry](https://seer.cancer.gov/seertools/hemelymph/5a7d9f261ef55751804cbb20/), [PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)). Suggested HPO: Lymphadenopathy (HP:0002716).

---

## 4. Genetic / Molecular Information

**Human causal genes: none.** This is an infectious disease; there is no ClinVar/HGMD pathogenic-variant landscape, no inheritance pattern, no carrier frequency, no germline mosaicism, and no chromosomal abnormality as the primary lesion. ACMG/AMP variant classification, gnomAD allele frequencies, COSMIC somatic catalogues and chromosomal microarray findings are **not applicable** to the etiology (though they apply to the derived neoplasms generally — I retrieved no KS/PEL-specific somatic mutation catalogue in this session).

**Viral genome.** Retrieved sources disagree on size and ORF count: one review describes a **~140-kbp double-stranded DNA genome with at least 81 ORFs**, another "approximately 90 identified open reading frames," with **K1–K15 unique to KSHV** at the time of first sequencing ([PMC11950004](https://pmc.ncbi.nlm.nih.gov/articles/PMC11950004), [PMC7911267](https://pmc.ncbi.nlm.nih.gov/articles/PMC7911267)). The commonly quoted ~165–170 kb figure for the full reference sequence **did not appear in retrieved sources**, so I do not assert it.

**Viral genotypes (the functional analogue of "pathogenic variants" here).** K1-gene phylogeny divides KSHV into **six main subtypes A–F** (A–C most prevalent worldwide), with a seventh subtype **Z** described by some sources ([PMC7911267](https://pmc.ncbi.nlm.nih.gov/articles/PMC7911267), [Arch Virol 2025](https://link.springer.com/article/10.1007/s00705-025-06259-9)):

| Genotype | Geographic/ethnic distribution |
|---|---|
| A1–A4, C | Europe, North Africa, Asia |
| B, clade A5 | Predominant in sub-Saharan Africa |
| D | Pacific region populations |
| E | Reported exclusively among Amerindians |
| F | Sporadic; identified in Uganda; 1/31 strains in a Gabon series |

Distribution "varies according to geography and ethnicity, which appears to be attributable to human migrations" ([PMC7911267](https://pmc.ncbi.nlm.nih.gov/articles/PMC7911267)); genotype–clinical-type association has been examined directly ([PMC12066305](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12066305/), [PMC4276930](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4276930/)).

**Key viral genes and functional consequences (gain-of-function mimicry of host pathways).**
- **ORF73/LANA** — tethers the latent episome to host chromosomes, ensuring genome maintenance and partitioning during cell division; facilitates heterochromatinization of the viral genome; **globally silences lytic gene expression via recruitment of PRC2 to viral DNA** ([*Curr Clin Microbiol Rep* 2024, PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057)).
- **ORF72/vCyclin** — cyclin D homolog; "binds cyclin-dependent kinase 6 to phosphorylate retinoblastoma and other targets, driving cell cycle progression" ([PMC7551196](https://pmc.ncbi.nlm.nih.gov/articles/PMC7551196)).
- **ORF71/vFLIP** — in the latency locus with LANA/vCyclin/K12-kaposin plus a viral miRNA cluster; FLICE-inhibitory homolog (anti-apoptotic) ([PMC7551196](https://pmc.ncbi.nlm.nih.gov/articles/PMC7551196)).
- **ORF74/vGPCR, K1, K15, K2/vIL-6** — "activate the PI3Kγ/AKT, MAPK, JAK/STAT, NF-κB, MEK/ERK/JNK signaling pathways for infected cells to secrete a number of cytokines and chemokines, such as IL-6/8/10/1β, GM-CSF and VEGF" ([PMC5487577](https://pmc.ncbi.nlm.nih.gov/articles/PMC5487577)).
- **K2/vIL-6** — human IL-6 homolog, mainly expressed during lytic replication but also at low levels in latency (together with K1 and K15) ([*Viruses* 2024, 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)).

**Epigenetics.** Viral-genome epigenetic control is central: LANA-driven heterochromatinization and PRC2 recruitment establish latency ([PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057)). On the host side, a November 2024 review reports **vIL-6 upregulating DNMT1** and **vGPCR interacting with HIF1α under hypoxia** ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)). I retrieved no ENCODE/Roadmap/DiseaseMeth host methylation datasets specific to this disease.

**Modifier genes (host).** See §2: HLA-B/C, HLA-DMB, TAP1, KIR2DS1/KIR3DS1, MAVS.

---

## 5. Environmental Information

- **Infectious agent:** *Human gammaherpesvirus 8* (HHV-8/KSHV), *Gammaherpesvirinae*, genus *Rhadinovirus* ([MeSH D019288](https://meshb.nlm.nih.gov/record/ui?ui=D019288)). NCBI Taxonomy ID was **not retrieved in this session**.
- **Co-infecting agent of major consequence:** HIV-1 ([PMID 30150604](https://pubmed.ncbi.nlm.nih.gov/30150604/), [PMC12368413](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12368413/)). EBV co-infection appears in GLPD and in high-grade progression of GLPD ([PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).
- **Transmission vehicles:** saliva (dominant in general populations and childhood transmission); sexual contact (low-prevalence countries); transplanted organs/allograft-harbored cells ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/), [CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)).
- **Lifestyle factors:** the only lifestyle-adjacent factor retrieved is **donor nonmedical drug use** as a CDC risk signal for donor-derived transmission ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)). **No toxin, radiation, pollution or occupational exposure associations were retrieved**; I did not query CTD/EPA, and I will not assert such links.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Shared upstream steps (all KSHV diseases):**

1. **Exposure** to KSHV in saliva (childhood/community), by sexual contact, or via a transplanted organ **leads to** virion contact with mucosal and vascular target cells ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/), [CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)).
2. **Attachment via heparan sulfate** on the target cell **results in** low-affinity tethering, which **leads to** sequential engagement of entry receptors: in endothelial cells, "temporal interactions with integrins (α3β1, αVβ3, and αVβ5) and the transporter xCT molecule" ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/), [PMC6893419](https://pmc.ncbi.nlm.nih.gov/articles/PMC6893419)).
3. **gH-gL engagement of EphA2 leads to** EphA2 phosphorylation and endocytosis — "a major pathway of KSHV entry"; deletion of the EphA2 gene "essentially abolished KSHV infection of mouse endothelial cells" ([*Nat Med*, Hahn et al.](https://www.nature.com/articles/nm.2805)). **Branch:** in myeloid DCs, macrophages and activated B cells, **DC-SIGN-mediated endocytosis** is the entry route instead ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)). Broad tropism is "owed to the number of different entry receptors it can potentially utilize."
4. **Nuclear delivery of the genome leads to** latency establishment: **LANA tethers** the episome to host chromosomes for maintenance and partitioning, **facilitates heterochromatinization**, and **recruits PRC2 to silence lytic genes** ([PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057)). This **results in** lifelong persistence with low antigen display.
5. **Expression of the latency locus (LANA, vCyclin, vFLIP, kaposin, viral miRNAs) results in** coupled proliferation and apoptosis resistance: **vCyclin binds CDK6 and phosphorylates Rb, driving cell cycle progression** ([PMC7551196](https://pmc.ncbi.nlm.nih.gov/articles/PMC7551196)); vFLIP blocks death signaling (inferred from its FLIP-homolog designation in the same locus — mechanistic detail not separately retrieved here).
6. **Loss of immune control** — HIV-induced CD4 depletion, iatrogenic immunosuppression, or (candidate) unfavorable KIR/HLA genotype limiting NK control ([PMC10456215](https://pmc.ncbi.nlm.nih.gov/articles/PMC10456215)) — **leads to** increased lytic reactivation and expansion of infected cells.

**Branch A → Kaposi sarcoma:**

7. Lytic/lytic-induced gene products, principally **vGPCR (ORF74) with K1, K15 and vIL-6, activate PI3Kγ/AKT, MAPK, JAK/STAT, NF-κB and MEK/ERK/JNK**, which **results in** secretion of IL-6, IL-8, IL-10, IL-1β, GM-CSF and **VEGF** ([PMC5487577](https://pmc.ncbi.nlm.nih.gov/articles/PMC5487577)).
8. That secretome **leads to** a paracrine angiogenic–inflammatory lesion microenvironment; **vGPCR interaction with HIF1α under hypoxia** amplifies the angiogenic arm ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)).
9. This **results in** the spindle-cell, slit-like-vascular, extravasated-erythrocyte lesion recognized clinically as KS, LANA-positive by immunohistochemistry even at patch/plaque stage ([PMC2499990](https://pmc.ncbi.nlm.nih.gov/articles/PMC2499990)). **The specific step by which KSHV reprograms blood-vascular toward lymphatic endothelial identity to produce the spindle cell is widely described in the field but was NOT retrieved in this session** — I flag it as unsupported here rather than assert it.
10. Causal sufficiency of step 7 is supported in vivo: **vGPCR-transgenic mice develop KS-like lesions**, and recombinant MHV68 carrying kGPCR "induced tumors in mice that exhibited angiogenic and inflammatory features shared with human Kaposi's sarcoma" ([PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858), [PMC6532075](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075)).

**Branch B → KSHV-MCD and KICS (cytokine-driven, non-neoplastic-dominant):**

7′. Lytic reactivation in infected **plasmablasts/B cells leads to** high-level **vIL-6** plus host IL-6 production ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)).
8′. vIL-6/hIL-6 signaling **results in** systemic inflammation: elevated CRP, hypoalbuminemia, anemia, thrombocytopenia, hyponatremia, edema, effusions, fever ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/), [PMC5572060 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060/table/T1)).
9′. With nodal plasmablastic proliferation this **leads to** KSHV-MCD; **without** diagnostic MCD on nodal/marrow/splenic pathology, the same cytokine physiology plus **PBMC KSHV viral load ≥100 copies/10⁶ cells** defines **KICS** ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060), [PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)).

**Branch C → PEL / extracavitary PEL / HHV8+ DLBCL-NOS / GLPD:**

7″. Latent infection of B cells (entered via **DC-SIGN** ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/))) with latency-locus-driven proliferation **leads to** clonal lymphoid expansion; EBV co-infection frequently participates ([PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).
8″. This **results in** body-cavity effusion lymphoma (PEL), extracavitary masses (ECPEL/HHV8+ DLBCL-NOS), or germinotropic nodal proliferation (GLPD) — entities with acknowledged diagnostic gray zones ([*Virchows Arch* 2023](https://link.springer.com/article/10.1007/s00428-023-03599-2), [PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).

### Category checklist against the chain
- **Molecular pathways:** PI3Kγ/AKT, MAPK, MEK/ERK/JNK, JAK/STAT, NF-κB ([PMC5487577](https://pmc.ncbi.nlm.nih.gov/articles/PMC5487577)); CDK6–Rb ([PMC7551196](https://pmc.ncbi.nlm.nih.gov/articles/PMC7551196)); HIF1α/hypoxia ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)); RIG-I/MAVS innate sensing as host-risk pathway ([PMC8047912](https://pmc.ncbi.nlm.nih.gov/articles/PMC8047912)). Suggested GO: *positive regulation of NF-κB transcription factor activity* (GO:0051092); *JAK-STAT signal transduction* (GO:0007259); *angiogenesis* (GO:0001525); *cell cycle G1/S phase transition* (GO:0044843); *viral latency* / *maintenance of latency* (GO:0019042 viral latency); *receptor-mediated endocytosis* (GO:0006898).
- **Cellular processes:** receptor-mediated endocytosis (entry), episome tethering/partitioning at mitosis, lytic-vs-latent switch, apoptosis evasion, cell-cycle dysregulation, chronic inflammation, angiogenesis.
- **Protein dysfunction:** gain-of-function **mimicry** (vIL-6 ≈ hIL-6; vCyclin ≈ cyclin D; vGPCR constitutive-signaling chemokine-receptor homolog; vFLIP ≈ cFLIP) rather than host-protein misfolding. No PDB/AlphaFold structural specifics were retrieved in this session.
- **Metabolic changes:** the **xCT transporter (SLC7A11) participation in endothelial entry** is the only metabolic-transport element retrieved ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)). **No KSHV metabolomic/lipidomic reprogramming data were retrieved** — not asserted.
- **Immune involvement:** acquired immunodeficiency as permissive condition; NK/KIR-HLA control; PRC2-mediated viral immune-evasion-by-silencing; IL-6-axis hyperinflammation.
- **Tissue damage mechanisms:** vascular proliferation with hemorrhage/edema and effusion accumulation (inferred from the clinical phenotype and KICS/PEL effusion findings; a dedicated oxidative-stress/fibrosis mechanism was not retrieved).
- **Molecular profiling (transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, multi-omics, CRISPR screens):** **not retrieved in this session.** GEO/PRIDE/DepMap/HCA were not queried. I decline to populate these from memory.

---

## 7. Anatomical Structures Affected

**Organ level — primary:** skin (KS); oral cavity/oral mucosa (viral shedding site and KS site) ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)); lymph nodes (KSHV-MCD, GLPD, pediatric KS) ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMC6010155](https://pmc.ncbi.nlm.nih.gov/articles/PMC6010155)); spleen (splenomegaly in MCD; MCD exclusion requires splenic/marrow/nodal pathology in the KICS definition) ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)); serous body cavities — pleural, peritoneal, pericardial (PEL; KICS effusions) ([PMC6473499](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473499), [PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)); bone marrow (cytopenias; MCD exclusion sampling); transplanted allograft ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)).

**Secondary/system involvement:** gastrointestinal tract (GI disturbance in KICS), respiratory system (respiratory symptoms, effusions), hematopoietic/immune system (anemia, thrombocytopenia), nervous system (altered mental state, neuropathy in the expanded KICS definition), lymphatic/vascular system throughout ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/), [PMC5572060 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060/table/T1)).

Suggested UBERON: skin of body (UBERON:0002097); oral cavity (UBERON:0000167); lymph node (UBERON:0000029); spleen (UBERON:0002106); pleural cavity (UBERON:0002402); peritoneal cavity (UBERON:0002358); pericardial cavity (UBERON:0002409); bone marrow (UBERON:0002371); blood vessel (UBERON:0001981).

**Tissue and cell level.** Target/affected cells retrieved: **endothelial cells** (EphA2/integrin/xCT entry; vGPCR-transgenic lesions arise in the endothelial compartment) ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/), [PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858)); **B lymphocytes** — "the major target" in humanized-mouse work, and infected via DC-SIGN as activated B cells ([PMC10978641](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978641), [PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)); **myeloid dendritic cells and macrophages** ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)); **epithelial cells and fibroblasts** (neutralization assays used epithelial, endothelial, fibroblast and B cell lines) ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)); **PBMCs** (viral-load compartment in the KICS definition). Suggested CL: endothelial cell (CL:0000115); B cell (CL:0000236); plasmablast (CL:0000980); myeloid dendritic cell (CL:0000782); macrophage (CL:0000235); epithelial cell (CL:0000066); fibroblast (CL:0000057); peripheral blood mononuclear cell (CL:2000001).

**Subcellular level.** Nucleus — site of episome tethering to host chromosomes and of LANA nuclear antigen detection by IFA/IHC ([PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057), [PMC86757](https://pmc.ncbi.nlm.nih.gov/articles/PMC86757)); endosome — EphA2- and DC-SIGN-mediated endocytic entry ([nm.2805](https://www.nature.com/articles/nm.2805), [PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)); plasma membrane — receptor engagement. Suggested GO CC: nucleus (GO:0005634); chromatin (GO:0000785); endosome (GO:0005768); plasma membrane (GO:0005886); host cell nucleus (GO:0042025).

**Lateralization.** Not applicable as a disease-defining feature; KS is typically **multifocal/bilateral** in distribution, but I retrieved no formal laterality data.

---

## 8. Temporal Development

**Onset.** Infection onset is **typically childhood in intermediate- and high-seroprevalence regions and adulthood in low-prevalence regions**: "KSHV is transmitted via nonsexual routes during childhood in regions with intermediate and high seroprevalence, and mainly via sexual contact during adulthood in countries with low seroprevalence" ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)). Primary infection is acute and usually self-limited ([PMID 11886321](https://pubmed.ncbi.nlm.nih.gov/11886321/)). **Disease** onset is adult in most settings but pediatric KS exists with distinct nodal presentation ([PMC6010155](https://pmc.ncbi.nlm.nih.gov/articles/PMC6010155)).

**Duration.** The infection is **chronic and lifelong** (latency with episome maintenance through cell division, [PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057)); the acute primary illness is **self-limited** ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)).

**Progression and staging (KS).** The **ACTG TIS** system (Tumor, Immune status, Systemic illness) is the retrieved staging framework: "The ACTG TIS classification predicts survival in patients with AIDS-associated KS; CD4 count and tumor stage provide the most predictive information" ([PMC5911708 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911708/table/T2)). Its performance in the ART era is **contested**: a 2003 Italian cohort of 211 patients found only the T1+S1 combination identified unfavorable prognosis and that "CD4 level does not seem to provide prognostic information," concluding the original system "needs refinement in the HAART era" ([air.unimi.it/handle/2434/5692](https://air.unimi.it/handle/2434/5692)). A 2021 East African study found "T1 staging insufficiently captures clinical heterogeneity of advanced KS" (82% of its sample was T1) ([PMC8112720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112720)). WHO guidance notes the original criteria "may not sufficiently reflect the significant impact of ART on the prognostic importance of these three criteria" ([WHO HIV/KS guidance ch.4](https://https.ncbi.nlm.nih.gov/books/n/whohivskor/ch4)).

**Course patterns.**
- KSHV-MCD: **relapsing/flaring** — "flares of inflammatory symptoms" ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906)); recurrent flares after R-Dox responded to further R-Dox ([abstract, Infect Agent Cancer 5(S1):A72](https://infectagentscancer.biomedcentral.com/articles/10.1186/1750-9378-5-S1-A72)).
- KICS: **progressive, often fatal** (6/10 died, median 13.6 months) ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)).
- PEL: **aggressive** (median OS 22 months treated) ([PMC6311702](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311702)).
- GLPD: usually indolent/localized, but progression to high-grade EBV+/HHV8+ lymphoma is documented, and a recent case began as GLPD then became clonally related aggressive plasmablastic LPD ([PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).

**Remission.** Treatment-induced: **95% symptom resolution with weekly rituximab in 21 patients with symptomatic KSHV-MCD** ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906)). Immunosuppression-reduction-induced regression in transplant KS ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)).

**Critical periods.** Two retrieved windows: (i) **childhood**, when most transmission occurs in endemic regions ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)); (ii) the **first several months of immunosuppressive therapy** post-transplant, when lesions commonly appear ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)) — matched by CDC's finding that post-transplant KSHV infection occurred in 48% of recipients from implicated donors ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)).

---

## 9. Inheritance and Population

**Inheritance: not applicable** (infectious etiology). Penetrance, expressivity, anticipation, germline mosaicism, consanguinity and carrier frequency are **not applicable** to the causal agent; host susceptibility is **multifactorial/polygenic** (HLA-B/C, HLA-DMB/TAP1, KIR, MAVS — §2).

**Seroprevalence (geographic tiers).** Low **(<5%)** in North America, much of Europe and Asia; intermediate **(5–20%)** in the Mediterranean, Eastern Europe, Caribbean and Middle East; high **(>50%)** in much of Africa and parts of the Brazilian Amazon ([PMC3933043](https://pmc.ncbi.nlm.nih.gov/articles/PMC3933043)). Another review gives **20–80% in adults in African and Mediterranean regions** ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)). Africa-wide systematic review (1998–2017) found **47% of African countries had no HHV-8 data at all**, and that seroprevalence increases from childhood to adulthood ([PMID 30150604](https://pubmed.ncbi.nlm.nih.gov/30150604/)).

**Measurement caveat.** "There is no true gold standard for diagnosis," and serology "is the method of choice for measuring population prevalence, since viral DNA is not detectable in all infected people" ([PMC6164965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6164965/), [PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)). Prevalence estimates are therefore assay-dependent.

**Incidence of the major sequela (KS).**
- **2022, HIV-attributable:** 24,500 KS cases globally; attributable fraction 70.6%; KS was the second-largest HIV-attributable cancer after cervical cancer; **70% of the 81,300 global HIV-attributable cancer cases occurred in Africa, ~35% of those being KS** ([PMC12368413](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12368413/), [IARC news](https://www.iarc.who.int/news-events/global-burden-of-cancer-attributable-to-hiv-a-worldwide-incidence-analysis)).
- **2020, sub-Saharan Africa:** **19,560 HIV-attributable KS cases, ~80% of the worldwide burden**; incidence highest in **Southern Africa at 6.0 per 100,000** and **Eastern Africa at 3.4 per 100,000** ([PMID 35085400](https://pubmed.ncbi.nlm.nih.gov/35085400/)).
- **GLOBOCAN 2022, SSA:** KS is the **5th most frequent cancer in males, ~16,982 new male cases** ([GLOBOCAN SSA fact sheet](https://gco.iarc.who.int/media/globocan/factsheets/populations/963-sub-saharan-africa-fact-sheet.pdf); comparable female figure not shown in the retrieved snippet).
- **Trend:** rapid rise with the HIV epidemic peaking pre-ART-rollout; ~27% unweighted average decline between 2000–2010 and 2011–2016 ([PMID 35085400](https://pubmed.ncbi.nlm.nih.gov/35085400/)).

**Incidence of KSHV-MCD and KICS: unknown.** "KSHV-MCD incidence is unknown" and the disease "is probably underdiagnosed" ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906)).

**Sex ratio.** Male predominance for KS in SSA (5th most frequent in males, [GLOBOCAN](https://gco.iarc.who.int/media/globocan/factsheets/populations/963-sub-saharan-africa-fact-sheet.pdf)); in the prospective KICS series **all 10 patients were HIV-infected males** ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)). A precise numeric male:female ratio was not retrieved.

**Geographic distribution of viral variants:** see the A–F genotype table in §4 ([PMC7911267](https://pmc.ncbi.nlm.nih.gov/articles/PMC7911267)).

---

## 10. Diagnostics

### Serology
Two assay families are used: **IFA** against lytic (Rlyt) or latent (LLANA) antigens, and **ELISA**. A multicentre Europe/Uganda study with multiple and novel assays found two IFAs and two ELISAs "performed well enough for managing at-risk individuals" ([Univ. of Edinburgh record](https://www.research.ed.ac.uk/en/publications/kaposis-sarcoma-associated-herpesvirus-serology-in-europe-and-uga/); [Infect Agent Cancer 3:10](https://link.springer.com/article/10.1186/1750-9378-3-10)). Historical performance from a Tanzanian cohort: **IFA sensitivity 98.6%, PPV 93.5%, specificity 16.7%; ELISA sensitivity 93.5%, PPV 98.6%, specificity 50.0%**, with **7.6% (6/79) ELISA/IFA-discordant specimens** ([Infect Agent Cancer 3:10](https://infectagentscancer.biomedcentral.com/track/pdf/10.1186/1750-9378-3-10)). LANA-1 IgG is typically detected by IFA on the HHV-8-infected **BC-3** cell line; IFA "can clearly visualize latent (LANA) as well as lytic antibody reactivity allowing quantification of both" ([PMC2681582](https://pmc.ncbi.nlm.nih.gov/articles/PMC2681582), [PMC96171](https://pmc.ncbi.nlm.nih.gov/articles/PMC96171)). A recurring limitation is **the lack of gold-standard reference sera**, preventing direct cross-assay comparison ([PMC86757](https://pmc.ncbi.nlm.nih.gov/articles/PMC86757)). Antibody titers can also **fall after primary infection**, making single-timepoint serodiagnosis unreliable; seroconversion studies therefore use serial samples, e.g. a Ugandan study defining seroconversion age as "the midpoint between the last seronegative and the first seropositive specimen" ([PMC6090874](https://pmc.ncbi.nlm.nih.gov/articles/PMC6090874)).

Suggested LOINC/SNOMED mapping would be needed; **I did not query LOINC in this session** and offer no LOINC codes.

### Molecular (PCR / viral load)
PCR detects HHV-8 DNA in almost all KS lesions, **but blood-based PCR is insensitive**: "viral DNA loads in peripheral blood mononuclear cells are frequently not high enough to be detected," and in one study PBMC PCR was positive in fewer than half of current-KS and later-KS patients ([PMC2681582](https://pmc.ncbi.nlm.nih.gov/articles/PMC2681582)). Retrieved sources **conflict**: one review asserts "molecular biological assays are an absolute requirement for both the diagnosis and the follow-up of HHV-8 infection" ([Eur J Clin Microbiol Infect Dis](https://link.springer.com/article/10.1007/s10096-002-0836-8)), which is in tension with the sensitivity data above; the role of blood PCR remains debated. Where viral load **is** formally required is the **KICS case definition: PBMC KSHV ≥100 copies/10⁶ cells** ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)).

### Histopathology / immunohistochemistry
**LANA immunohistochemistry on tissue is the confirmatory test**; in one series "all early stage KS including patch and plaque were cutaneous and HHV-8 LANA+," and serology can assist in borderline lesions ([PMC2499990](https://pmc.ncbi.nlm.nih.gov/articles/PMC2499990)). For KICS, **pathologic assessment of a lymph node, bone marrow, or spleen is mandatory to exclude KSHV-MCD** ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)).

### Clinical criteria — KICS (retrieved case definition)
Requires **all** of: (1) ≥2 clinical manifestations drawn from ≥2 categories (symptoms / laboratory abnormalities / radiographic abnormalities); (2) evidence of systemic inflammation (elevated CRP); (3) evidence of KSHV lytic activity (PBMC KSHV ≥100 copies/10⁶ cells); (4) absence of KSHV-MCD on pathology; and exclusion of alternate causes such as intercurrent infection ([PMC5572060 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060/table/T1), [PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)). An **adapted case definition for resource-constrained settings** has been proposed, because "obtaining many of the investigations necessary for the case definition proves challenging or even impossible in many resource-constrained settings" ([PMC11680326](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11680326/)).

### Classification criteria — lymphoid entities
WHO 5th edition (2024) places **KSHV/HHV8-positive germinotropic lymphoproliferative disorder** among mature B-cell neoplasms ([SEER Hematopoietic tool](https://seer.cancer.gov/seertools/hemelymph/5a7d9f261ef55751804cbb20/)); the 2016 WHO update first recognized HHV-8-positive GLPD "as a newly classified entity within the category of HHV-8-associated LPDs" ([PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).

### Differential diagnosis (retrieved)
- **KICS vs KSHV-MCD** — distinguished only by nodal/marrow/splenic pathology ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)).
- **KICS vs intercurrent infection** — explicit exclusion in the case definition.
- **Extracavitary PEL vs HHV8-positive DLBCL-NOS** — an acknowledged diagnostic challenge ([*Virchows Arch* 2023](https://link.springer.com/article/10.1007/s00428-023-03599-2)).
- **GLPD vs the other HHV8 LPDs** — GLPD develops "mainly in HHV-8-infected immunocompetent hosts," whereas the other entities occur at higher frequency in HIV-1-infected individuals ([PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).

### Genetic testing
**Not applicable** for diagnosis. WGS, WES, gene panels, single-gene testing, CMA, karyotyping, FISH, mtDNA testing and repeat-expansion testing have no established role in diagnosing HHV-8 infection, and none was retrieved. Host HLA/KIR genotyping remains a **research** tool ([PMC10456215](https://pmc.ncbi.nlm.nih.gov/articles/PMC10456215), [PMID 32737300](https://www.pubmed.gov/32737300/)).

### Omics-based diagnostics
**None retrieved** for this disease (no RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic retrieved in this session). Not asserted.

### Screening
- **Transplant setting:** CDC advises clinicians to "maintain a high index of suspicion for KSHV in transplant recipients, particularly when donors have risk factors including nonmedical drug use, or when another recipient from the same donor is found to be infected" ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)).
- **Imaging/functional tests, electrophysiology:** no HHV-8-specific role retrieved. Radiographic abnormalities (effusions) enter the KICS definition as a manifestation category rather than as a specific modality recommendation ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)).
- **Newborn/carrier/cascade genetic screening:** not applicable.

---

## 11. Outcome / Prognosis

| Entity | Retrieved outcome |
|---|---|
| Asymptomatic infection | Lifelong latency, no disease in most hosts ([PMC12327057](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057)) |
| Primary infection (immunocompetent child) | Self-limited; full recovery ([clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)) |
| KS, advanced, East Africa | **1-year mortality 21–35%** ([PMC8112720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112720)) |
| KS, Uganda (regional) | **5-year survival <10% in some regions**, possibly reflecting ART access differences ([PMC8112720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112720)) |
| PEL (treated) | **Median overall survival 22 months**; "aggressive HIV-associated lymphoma with a relatively poor prognosis in the era of effective HIV therapy" ([PMC6311702](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311702), [PMC6473499](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473499)) |
| KICS | **6/10 died; median survival 13.6 months from diagnosis** ([PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/)) |
| KSHV-MCD, untreated | High mortality ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906)) |
| KSHV-MCD, treated | "Excellent prognosis with appropriate treatment"; 95% symptom resolution with weekly rituximab (n=21) ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMC7993110](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993110)) |
| Donor-derived transplant KSHV | In earlier clusters, **4/14 (29%) of recipients who developed donor-derived infection died** ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)) |
| Post-transplant KS | Lesions "regress with changes or reductions in immunosuppression" — recovery potential good ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)) |

**Prognostic factors (KS).** ACTG TIS: **tumor stage and CD4 count most predictive** in the pre-/early-ART validation ([PMC5911708 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911708/table/T2)); in the HAART-era Italian cohort only **T1 + S1 combined** identified unfavorable prognosis and **CD4 lost prognostic value** ([air.unimi.it](https://air.unimi.it/handle/2434/5692)). T1 staging poorly discriminates advanced KS in East Africa ([PMC8112720](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112720)). "The impact of antiretroviral therapy on survival in KS requires continued assessment" ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)).

**Prognostic biomarkers.** The retrieved candidates are **KSHV viral load, vIL-6 and human IL-6**, elevated in KICS ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)), and **CRP** as the inflammation marker in the case definition ([PMC5572060](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060)). No FDA-qualified biomarker for this disease was retrieved.

**Complications.** Concurrent KS in KSHV-MCD (common), KS flare on rituximab (below), effusions, cytopenias, organ dysfunction in KICS, and progression of GLPD to high-grade lymphoma ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMID 26658701](https://pubmed.ncbi.nlm.nih.gov/26658701/), [PMC5423846](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846)).

**Morbidity / disability / quality-of-life instruments: not retrieved.** No GBD DALY figures, ICF data, or EQ-5D/SF-36/PROMIS results specific to HHV-8 disease were obtained in this session. I decline to estimate them.

---

## 12. Treatment

> **No specific anti-HHV-8 antiviral is approved for the infection itself** in the retrieved sources; treatment targets the disease manifestation. Suggested NCIT terms are proposed mappings for standard agents and were not verified against the NCI Thesaurus in this session.

### Kaposi sarcoma
- **Antiretroviral therapy** is foundational; ART plus chemotherapy is the retrieved framework ([PMC8898289](https://pmc.ncbi.nlm.nih.gov/articles/PMC8898289), [WHO guidance ch.4](https://https.ncbi.nlm.nih.gov/books/n/whohivskor/ch4)).
- **Liposomal doxorubicin** and **paclitaxel** are named as the standard chemotherapy options ([PMC8898289](https://pmc.ncbi.nlm.nih.gov/articles/PMC8898289)). Suggested NCIT: pegylated liposomal doxorubicin hydrochloride (NCIT:C1057-class term), paclitaxel (NCIT:C1411). *IDs require verification.*
- **Pomalidomide (Pomalyst)** — immunomodulatory agent; **FDA accelerated approval 14 May 2020** for AIDS-related KS after failure of HIV therapy and for KS in HIV-negative adults; the first new KS treatment in ~20 years. Basis: single-arm open-label NCI trial **12-C-0047**, n=28 (18 HIV-positive), primary endpoint ORR: **67% in HIV-positive, 80% in HIV-negative** per FDA; overall **71%** with median response duration **12.1 months** per secondary reporting; also reported as *Clin Cancer Res* 2022;28(5):840–850, **PMID 34862247**, concluding pomalidomide "is a safe and active chemotherapy-sparing agent for KS with or without HIV" ([FDA](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-pomalidomide-kaposi-sarcoma), [ASCO Post](https://ascopost.com/articles/2020/06-june/pomalidomide-for-treatment-of-kaposi-sarcoma/), [Healio](https://www.healio.com/news/hematology-oncology/20200610/fda-approves-pomalyst-as-first-new-kaposi-sarcoma-treatment-in-20-years), [PubMed](https://pubmed.ncbi.nlm.nih.gov/34862247/)). Granted **breakthrough therapy designation and priority review**; approval is **accelerated**, so "continued approval may depend on confirmatory trials showing clinical benefit" ([ESMO](https://esmo.org/oncology-news/fda-grants-accelerated-approval-to-pomalidomide-for-kaposi-sarcoma), [ONS](https://www.ons.org/publications-research/voice/news-views/05-2020/fda-grants-accelerated-approval-pomalidomide-kaposi)).
  - **Adverse events/safety:** boxed warnings for **embryofetal toxicity** and **venous and arterial thromboembolism**; dispensed only through the restricted **Pomalyst REMS** program; HIV-positive patients should remain on ART ([ASCO Post](https://ascopost.com/articles/2020/06-june/pomalidomide-for-treatment-of-kaposi-sarcoma/), [FDA](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-pomalidomide-kaposi-sarcoma)).
  - **Sub-Saharan Africa phase II (NCT03601806):** pomalidomide monotherapy, **n=26, ORR 0.577 (95% CI 0.369–0.766), complete response rate 0** ([ClinicalTrials.gov NCT03601806](https://clinicaltrials.gov/study/NCT03601806)).
- **Reduction of immunosuppression** in transplant-associated KS, with documented regression ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)).

### KSHV-MCD
- **Weekly rituximab** — in 21 patients with symptomatic KSHV-MCD, **95% had resolution of symptoms**; recommended for mild disease ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMC5726416 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726416/table/T1)). Suggested NCIT: rituximab (NCIT:C1702 — verify).
- **Key toxicity:** "rituximab is associated with worsening of KS in 35% to 67% of individuals with concurrent KSHV-MCD and KS" ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906)).
- **Rituximab + liposomal doxorubicin (R-Dox)** — developed for that reason; "rituximab plus liposomal doxorubicin is active and tolerated in patients with symptomatic KSHV-associated multicentric Castleman disease" (*Blood* 2014; **PMID 25331113**) ([PubMed](https://pubmed.ncbi.nlm.nih.gov/25331113/)); in a related report **8/12 (67%) remained symptom free**, 3 had recurrent flares responsive to further R-Dox ([Infect Agent Cancer 5(S1):A72](https://infectagentscancer.biomedcentral.com/articles/10.1186/1750-9378-5-S1-A72)).
- **Rituximab + etoposide** for aggressive disease; **high-dose zidovudine plus valganciclovir** for mild disease with concurrent KS or rituximab allergy ([PMC5726416 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726416/table/T1)).
- **There is no FDA-approved therapy for KSHV-MCD** ([PMC7993110](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993110)).

### PEL
**No standard regimen was retrieved.** Rituximab appears in the retrieved sources mainly for KSHV-MCD and KICS, not as a PEL standard ([PMC6473499](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473499), [PMC6311702](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311702)). I do not fill this gap from memory.

### KICS
No approved therapy retrieved; management has been described alongside the adapted case definition for resource-limited settings ([PMC11680326](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11680326/)). The vIL-6/hIL-6 axis is the mechanistic rationale for IL-6-directed and rituximab-based approaches ([*Viruses* 16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)).

### Experimental (with NCT identifiers)
- **NCT02659930** — pomalidomide + liposomal doxorubicin in advanced/refractory KS inadequately responsive to liposomal doxorubicin, paclitaxel or other systemic chemotherapy; phase 1; status **active, not recruiting**; **no response rate reported** in retrieved records ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02659930), [NCI-2018-02795](https://www.cancer.gov/clinicaltrials/NCI-2018-02795)).
- **NCT04577755** — pomalidomide treatment in patients with Kaposi sarcoma ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT04577755)).
- **NCT03601806** — pomalidomide in KS with HIV (SSA; results above) ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT03601806)).

### Treatment strategy, personalized medicine, pharmacogenomics
- Across HIV status, "those with and without HIV who have KAD undergo the same diagnostic procedures and have similar treatment options" ([PMC7993110](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993110)).
- A documented decision axis: in KSHV-MCD with concurrent KS, prefer R-Dox over rituximab monotherapy to avoid KS flare ([PMC4256906](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906), [PMID 25331113](https://pubmed.ncbi.nlm.nih.gov/25331113/)).
- **Pharmacogenomics (PharmGKB/CPIC), gene therapy, cell therapy (CAR-T), RNA-based therapy, checkpoint inhibition, surgical intervention, rehabilitation protocols: none retrieved** for this disease in this session. Not asserted.

---

## 13. Prevention

**Primary prevention**
- **No licensed prophylactic KSHV vaccine exists** ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)). Preclinical candidates:
  - **Multivalent virus-like particles** carrying gpK8.1, gB and gH/gL: "wild-type New Zealand white rabbits immunized with adjuvanted-KSHV-LPs elicited strong nAbs that prevented in vitro KSHV infection" of epithelial, endothelial, fibroblast and B cell lines (*Vaccine* 2019) ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)); a related patent claims multivalent KSHV-like particles ([US 12,156,911](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12156911)).
  - **gH/gL** is "the predominant antigenic determinant of KSHV-specific nAbs" ([PMC7150787](https://pmc.ncbi.nlm.nih.gov/articles/PMC7150787)).
  - **K8.1 platforms (December 2024, mBio):** an mRNA-LNP and a ferritin nanoparticle, plus a **chimeric MHV68-K8.1 surrogate challenge model**, described by the authors as "a potential blueprint for future KSHV vaccine development" ([PMC11633179](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11633179/), [DOAJ listing](https://doaj.org/article/5b2871d55b9b4da8a66d7a97ca8281db)).
  - **Principal obstacle:** "one of the most challenging barriers is a deficiency of animal models, due to the highly restricted tropism of KSHV" ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)). All current data are **animal-stage**; no human trials were retrieved.
- **ART scale-up** functions as population-level primary prevention of the KS manifestation (27% average incidence decline 2000–2010 → 2011–2016, with the caveat of "limited evidence of a decline after antiretroviral therapy rollout in SSA") ([PMID 35085400](https://pubmed.ncbi.nlm.nih.gov/35085400/)).
- **Transplant-related prevention:** CDC's surveillance findings and risk-factor guidance (donor nonmedical drug use; infection in a co-recipient) support donor risk assessment and recipient vigilance ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)). A formal universal donor-screening recommendation was **not retrieved**.

**Secondary prevention / early detection.** LANA IHC on early patch/plaque cutaneous lesions, with serology to support borderline cases, enables early KS confirmation ([PMC2499990](https://pmc.ncbi.nlm.nih.gov/articles/PMC2499990)). The adapted KICS case definition is designed to improve earlier recognition in resource-limited settings ([PMC11680326](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11680326/)).

**Tertiary prevention.** Sustained ART; reduction of immunosuppression in transplant KS ([PMC8263487](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)); R-Dox instead of rituximab monotherapy in MCD with concurrent KS to prevent KS flare ([PMID 25331113](https://pubmed.ncbi.nlm.nih.gov/25331113/)).

**Genetic counseling, carrier screening, PGD/prenatal testing: not applicable.**

**Behavioral interventions and public-health/environmental interventions:** beyond ART access and transplant-donor vigilance, **no specific behavioral intervention evidence (e.g., saliva-exposure reduction trials) was retrieved**. Given the dominance of childhood salivary transmission in endemic regions ([PMC4246215](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)), this is a plausible target but I found no intervention study to cite.

**Prophylaxis.** **High-dose zidovudine plus valganciclovir** appears as a KSHV-MCD *treatment* option for mild disease ([PMC5726416 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726416/table/T1)); I retrieved **no** evidence for antiviral prophylaxis to prevent HHV-8 acquisition or disease onset.

---

## 14. Other Species / Natural Disease

**Taxonomy.** HHV-8 is a *Rhadinovirus* in *Gammaherpesvirinae* ([MeSH D019288](https://meshb.nlm.nih.gov/record/ui?ui=D019288)). **NCBI Taxon IDs were not retrieved in this session** for HHV-8, *Macaca mulatta*, or murid herpesvirus 68; I do not state them.

**Natural disease in other species.** The closest natural analogue retrieved is **rhesus rhadinovirus (RRV)** in rhesus macaques: RRV "is a close relative of KSHV," and "RRV has been shown to induce KS-like lesions in rhesus macaques upon co-infection with simian immunodeficiency virus (SIV)" ([PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858); see also [PMID 26476352](https://pubmed.ncbi.nlm.nih.gov/26476352/)). **Murid herpesvirus 68 (MHV68)** is the natural murine gammaherpesvirus used as a surrogate ([PMC6532075](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075)).

**Comparative biology.** Functional conservation across rhadinoviruses is demonstrated by **chimera complementation**: "Glycoproteins gM and gN are indispensable factors for rhesus macaque rhadinovirus replication and spread but can be reconstituted by KSHV chimeras" ([PMC11915806](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11915806/)). Likewise a **chimeric MHV68 expressing KSHV K8.1** serves as a challenge model ([PMC11633179](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11633179/)), and **MHV68 carrying kGPCR** reproduces angiogenic/inflammatory tumor features "shared with human Kaposi's sarcoma" ([PMC6532075](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075)). Divergence is the limiting factor: mouse models are constrained by "the relatively low sequence homology and the physiological differences between mice and humans" ([PMC6532075](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075)).

**Breed (VBO), orthologous host genes with NCBI Gene IDs, OMIA entries, VetCompass data:** **not retrieved / not applicable** — HHV-8 has no recognized natural companion-animal or livestock disease in the retrieved sources, and no breed predisposition exists for a human-restricted virus.

**Zoonotic potential / cross-species susceptibility.** No zoonotic reservoir was retrieved; the retrieved literature instead emphasizes that KSHV has "highly restricted tropism," which is precisely why animal models are scarce ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)). Cross-species susceptibility is achieved **experimentally**, by humanizing the host or chimerizing the virus, not naturally.

---

## 15. Model Organisms

**Overall assessment from the sources: no fully faithful animal model exists.** Reviews argue that "transgenic mice, homologous animal herpesviruses, and tumorgraft and humanized mouse models all complement each other in the study of viral pathogenesis" ([PMID 26476352](https://pubmed.ncbi.nlm.nih.gov/26476352/), [PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858)), and a 2024 review states that "pre-clinical development of a low-cost small animal model is needed" ([*Virus Genes* 2024](https://link.springer.com/article/10.1007/s11262-024-02054-x)).

| Model | Type | Phenotype recapitulation | Limitations |
|---|---|---|---|
| **RRV + SIV in rhesus macaques** | Mammalian, homologous natural virus | **KS-like lesions** in co-infected animals ([PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858)) | "The overwhelming cost of NHP studies impedes the development of therapeutics and prophylactics targeting KSHV"; virus is RRV, not KSHV |
| **Humanized mice** | Mammalian, human-cell reconstituted | Supports **actual KSHV infection**: "As human B cells, the major target of both EBV and KSHV, are reconstituted in humanized mice, they can be infected parenterally with both viruses and recapitulate persistent infection, immune responses, and pathogenesis" ([PMC10978641](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978641)) | "Models of primary KSHV infection are limited to humanized mouse models" — i.e., the only route for early-infection work; incomplete human immune reconstitution |
| **vGPCR-transgenic mice** | Mammalian, single-viral-gene transgenic | **KS-like lesions**, endothelial; onset ~1–12 months, incidence 25–100% depending on strain/promoter ([PMC4628858](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858)) | Single viral protein only — "cannot capture the full viral infection cycle" |
| **Recombinant MHV68 expressing kGPCR** | Mammalian, chimeric surrogate virus | Tumors "exhibited angiogenic and inflammatory features shared with human Kaposi's sarcoma" ([PMC6532075](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075)) | Low sequence homology; mouse–human physiological differences |
| **Chimeric MHV68-K8.1** | Chimeric surrogate challenge model | Enables **vaccine efficacy testing** against a KSHV antigen in vivo ([PMC11633179](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11633179/)) | Surrogate antigen-level challenge, not KSHV disease |
| **Cell lines** | In vitro | **BC-3** (HHV-8-infected PEL line) used for LANA IFA serology ([PMC2681582](https://pmc.ncbi.nlm.nih.gov/articles/PMC2681582)); **BJAB** B-cell infection required heparan sulfate and Eph receptor interactions ([PMC7829929](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/)); epithelial, endothelial, fibroblast and B cell lines used in neutralization assays ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)) | No in vivo microenvironment |
| **Rabbit (immunogenicity)** | Mammalian, non-infection | Neutralizing-antibody readout for VLP vaccines ([PMC6876619](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619)) | Not an infection or disease model |
| **EphA2-null mouse endothelial cells** | In vitro / genetic | Gene deletion "essentially abolished KSHV infection of mouse endothelial cells" — entry-mechanism model ([nm.2805](https://www.nature.com/articles/nm.2805)) | Entry only |

**Research applications retrieved:** primary infection and persistence (humanized mice); KS-like tumorigenesis and vGPCR-driven angiogenesis (transgenic/MHV68-kGPCR); vaccine immunogenicity and challenge (VLP in rabbits, chimeric MHV68-K8.1); entry receptor dissection (EphA2 knockout, BJAB, endothelial cells); serodiagnostic assay substrate (BC-3).

**Resources.** I did not query MGI, IMPC, KOMP, IMSR, RGD, ZFIN, FlyBase, WormBase, Cellosaurus or ATCC in this session, so **no model-repository accession numbers are provided.** No zebrafish, *Drosophila*, *C. elegans*, yeast, organoid or iPSC model of HHV-8 infection was retrieved — consistent with the virus's restricted human tropism.

---

## Coverage gaps (explicit)

Retrieval in this session did **not** support, and I therefore did not write: OMIM/Orphanet/ICD-10/ICD-11 codes for MONDO:0005187; validated HPO/LOINC/NCIT/UBERON/CL/GO accession numbers (all ontology IDs above are **proposed mappings**, not retrieved records); host transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial or CRISPR-screen data; KS/PEL somatic mutation catalogues; disease-specific quality-of-life or GBD DALY data; a PEL standard-of-care regimen; KS-IRIS/immune-reconstitution flare data; NCBI Taxonomy IDs; and OMIA/VBO veterinary records. The reported conflicts — KSHV genome size (~140 kbp vs ~165 kb) and ORF count (≥81 vs ~90), ACTG TIS prognostic validity pre- vs post-ART, and the role of blood PCR in diagnosis — are left as conflicts rather than resolved, because the retrieved sources disagree.

---

## Sources

- [Chang et al. 1994, *Science* (PMID 7997879) — Weill Cornell record](https://vivo.weill.cornell.edu/display/pubid7997879) · [Weill Cornell Pathology](https://pathology.weill.cornell.edu/research/publications/identification-herpesvirus-dna-sequences-aids-associated-kaposis-sarcoma) · [BVS record](https://pesquisa.bvsalud.org/paraguay/resource/es/mdl-7997879)
- [MONDO:0005187 node (SAIL Concept Library API)](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005187/)
- [MeSH D019288 — Herpesvirus 8, Human](https://meshb.nlm.nih.gov/record/ui?ui=D019288)
- [Human Herpesvirus-8 Disease — clinicalinfo.hiv.gov](https://clinicalinfo.hiv.gov/en/node/12786)
- [HHV-8 Seroprevalence and Genotype Distribution in Africa, 1998–2017 (PMID 30150604)](https://pubmed.ncbi.nlm.nih.gov/30150604/) · [full text PMC6164965](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6164965/)
- [HHV-8 seroprevalence: a global view (PMC3933043)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3933043)
- [Epidemiology and Transmission of KSHV (PMC4246215)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4246215/)
- [Burden of Kaposi sarcoma according to HIV status (PMID 35085400)](https://pubmed.ncbi.nlm.nih.gov/35085400/) · [full text PDF](https://eprints.whiterose.ac.uk/186693/1/1_s2.0_S1877782122000728_main.pdf)
- [Global burden of cancer attributable to HIV (PMC12368413)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12368413/) · [IARC news release](https://www.iarc.who.int/news-events/global-burden-of-cancer-attributable-to-hiv-a-worldwide-incidence-analysis)
- [GLOBOCAN 2022 sub-Saharan Africa fact sheet](https://gco.iarc.who.int/media/globocan/factsheets/populations/963-sub-saharan-africa-fact-sheet.pdf)
- [CDC MMWR 2026;75(8) — donor-derived KSHV in transplant recipients](https://www.cdc.gov/mmwr/volumes/75/wr/mm7508a1.htm)
- [Primary human herpesvirus 8 infection in immunocompetent children, *JAMA* 2002 (PMID 11886321)](https://pubmed.ncbi.nlm.nih.gov/11886321/)
- [KSHV seroconversion methodology, Uganda (PMC6090874)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6090874)
- [Pediatric Kaposi sarcoma presentation (PMC6010155)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6010155)
- [KSHV-MCD review (PMC4256906)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4256906) · [management table (PMC5726416)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5726416/table/T1) · [KAD overview (PMC7993110)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7993110)
- [Rituximab plus liposomal doxorubicin in KSHV-MCD, *Blood* (PMID 25331113)](https://pubmed.ncbi.nlm.nih.gov/25331113/) · [R-Dox abstract](https://infectagentscancer.biomedcentral.com/articles/10.1186/1750-9378-5-S1-A72)
- [PEL features (PMC6473499)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6473499) · [PEL survival (PMC6311702)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6311702)
- [KICS clinical features and outcomes (PMID 26658701)](https://pubmed.ncbi.nlm.nih.gov/26658701/) · [case definition table (PMC5572060)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572060/table/T1) · [PMC4772848](https://pmc.ncbi.nlm.nih.gov/articles/PMC4772848) · [adapted definition for resource-constrained settings (PMC11680326)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11680326/)
- [WHO 5th ed. GLPD entry (SEER Hematopoietic tool)](https://seer.cancer.gov/seertools/hemelymph/5a7d9f261ef55751804cbb20/) · [HHV-8 LPD spectrum (PMC5423846)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5423846) · [ECPEL vs HHV8+ DLBCL (*Virchows Arch* 2023)](https://link.springer.com/article/10.1007/s00428-023-03599-2)
- [LANA and latency establishment (PMC12327057)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327057) · [latency locus / vCyclin (PMC7551196)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7551196) · [vGPCR/K1/K15/vIL-6 signaling (PMC5487577)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5487577) · [vIL-6 and epigenetic control, *Viruses* 2024;16(12):1870](https://www.mdpi.com/1999-4915/16/12/1870/xml)
- [Cellular Receptors Involved in KSHV Infection (PMC7829929)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7829929/) · [receptor table (PMC6893419)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6893419) · [EphA2 as entry receptor, *Nat Med*](https://www.nature.com/articles/nm.2805)
- [KSHV genome and ORFs (PMC11950004)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11950004) · [K1 genotype distribution (PMC7911267)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7911267) · [*Arch Virol* 2025](https://link.springer.com/article/10.1007/s00705-025-06259-9) · [Xinjiang genotyping (PMC4276930)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4276930/) · [genotype–clinical type (PMC12066305)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12066305/)
- [KIR/HLA-I and KSHV infection (PMC10456215)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10456215) · [KIR2DS1/KIR3DS1 in classic KS (PMC4174341)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4174341) · [HLA-DMB/TAP1 in HIV-KS (*Genes Immun*)](https://dx.doi.org/10.1038/gene.2014.42) · [Uganda KSHV GWAS (PMID 32737300)](https://www.pubmed.gov/32737300/) · [PDF](https://discovery-pp.ucl.ac.uk/10106849/1/s41467-020-17696-2.pdf) · [MAVS variant and KS (PMC8047912)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8047912)
- [HHV-8 serology assay comparison (*Infect Agent Cancer* 3:10)](https://link.springer.com/article/10.1186/1750-9378-3-10) · [PDF](https://infectagentscancer.biomedcentral.com/track/pdf/10.1186/1750-9378-3-10) · [multicentre Europe/Uganda serology study](https://www.research.ed.ac.uk/en/publications/kaposis-sarcoma-associated-herpesvirus-serology-in-europe-and-uga/) · [reference-serum limitation (PMC86757)](https://pmc.ncbi.nlm.nih.gov/articles/PMC86757) · [PBMC PCR sensitivity (PMC2681582)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2681582) · [LANA IFA (PMC96171)](https://pmc.ncbi.nlm.nih.gov/articles/PMC96171) · [LANA IHC in early KS (PMC2499990)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2499990) · [molecular assay requirement claim](https://link.springer.com/article/10.1007/s10096-002-0836-8)
- [ACTG TIS validation (PMC5911708)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5911708/table/T2) · [HAART-era TIS refinement](https://air.unimi.it/handle/2434/5692) · [T1 heterogeneity in East Africa (PMC8112720)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8112720) · [WHO KS guidance ch.4](https://https.ncbi.nlm.nih.gov/books/n/whohivskor/ch4) · [KS and immunosuppression/ART (PMC8263487)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8263487)
- [FDA accelerated approval of pomalidomide for KS](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-pomalidomide-kaposi-sarcoma) · [ASCO Post](https://ascopost.com/articles/2020/06-june/pomalidomide-for-treatment-of-kaposi-sarcoma/) · [Healio](https://www.healio.com/news/hematology-oncology/20200610/fda-approves-pomalyst-as-first-new-kaposi-sarcoma-treatment-in-20-years) · [ONS](https://www.ons.org/publications-research/voice/news-views/05-2020/fda-grants-accelerated-approval-pomalidomide-kaposi) · [ESMO](https://esmo.org/oncology-news/fda-grants-accelerated-approval-to-pomalidomide-for-kaposi-sarcoma) · [NCI CCR](https://ccr.cancer.gov/news/article/fda-approves-pomalidomide-for-aids-related-kaposi-sarcoma) · [*Clin Cancer Res* 2022 (PMID 34862247)](https://pubmed.ncbi.nlm.nih.gov/34862247/) · [NCT02659930](https://clinicaltrials.gov/study/NCT02659930) · [NCT03601806](https://clinicaltrials.gov/study/NCT03601806) · [NCT04577755](https://clinicaltrials.gov/study/NCT04577755) · [KS therapy overview (PMC8898289)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8898289)
- [KSHV VLP vaccine and animal-model barrier (PMC6876619)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6876619) · [gH/gL as dominant nAb target (PMC7150787)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7150787) · [K8.1 mRNA-LNP/ferritin and chimeric MHV68-K8.1, *mBio* 2024 (PMC11633179)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11633179/) · [multivalent KSHV-LP patent](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12156911)
- [Animal models of KSHV, incl. RRV and vGPCR transgenics (PMC4628858)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628858) · [Animal models of tumorigenic herpesviruses—an update (PMID 26476352)](https://pubmed.ncbi.nlm.nih.gov/26476352/) · [humanized mice (PMC10978641)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10978641) · [MHV68-kGPCR (PMC6532075)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6532075) · [low-cost small-animal model need, *Virus Genes* 2024](https://link.springer.com/article/10.1007/s11262-024-02054-x) · [RRV gM/gN reconstituted by KSHV chimeras (PMC11915806)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11915806/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 58 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 43 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 37 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 58 |
| On topic | 32 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

36 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:7997879` *(abstract only)*: "likely represent a new human herpesvirus"
  - closest text in source: "These KS-associated herpesvirus-like (KSHV) sequences appear to define a new human herpesvirus."
- `PMID:35085400` *(abstract only)*: "limited evidence of a decline after antiretroviral therapy rollout in SSA"
  - closest text in source: "This first systematic effort to produce a global picture of KS burden stratified by HIV status highlights the continuing important burden of HIV-attributable KS in SSA, even in the era of combined antiretroviral therapy."
- `PMC:PMC8263487` *(abstract only)*: "commonly occur within the first several months of immunosuppression therapy and regress with changes or reductions in immunosuppression"
  - closest text in source: "RESULTS: We performed rapid case ascertainment within 1 month for 241 adults newly diagnosed with KS out of 389 adult patients with suspected KS"
- `PMC:PMC2499990` *(abstract only)*: "all early stage KS including patch and plaque were cutaneous and HHV-8 LANA+"
  - closest text in source: "All HHV-8 seronegative KS cases were nodular stage whereas both sera and corresponding biopsies from early stage KS were HHV-8+"
- `PMC:PMC6473499` *(abstract only)*: "Lymphomatous growth in a liquid phase in body cavities, without associated extra-cavitary tumor masses"
  - closest text in source: "EBV-positive tumor status was associated with improved survival (hazard ratio, 0.27; P = .038), and elevated IL-6 level was associated with inferior survival (hazard ratio, 6.1; P = .024)"
- `PMC:PMC7911267` *(abstract only)*: "varies according to geography and ethnicity, which appears to be attributable to human migrations"
  - closest text in source: "Human herpesvirus 8 (HHV-8) is the etiological agent of all forms of Kaposi's sarcoma (KS)"
- `PMC:PMC7551196` *(abstract only)*: "binds cyclin-dependent kinase 6 to phosphorylate retinoblastoma and other targets, driving cell cycle progression"
  - closest text in source: "This review presents the current understanding of how the transition between the phases of the KSHV life cycle is regulated, how the various phases contribute to KSHV pathogenesis, and how the viral life cycle can be exploited as a therapeutic target."
- `PMC:PMC5487577` *(abstract only)*: "activate the PI3Kγ/AKT, MAPK, JAK/STAT, NF-κB, MEK/ERK/JNK signaling pathways for infected cells to secrete a number of cytokines and chemokines, such as IL-6/8/10/1β, GM-CSF and VEGF"
  - Text part not found as substring: 'activate the PI3Kγ/AKT, MAPK, JAK/STAT, NF-κB, MEK/ERK/JNK signaling pathways for infected cells to secrete a number of cytokines and chemokines, such as IL-6/8/10/1β, GM-CSF and VEGF' (note: only abstract available for PMID:28446671, full text may contain this excerpt)
- `PMC:PMC7829929` *(abstract only)*: "temporal interactions with integrins (α3β1, αVβ3, and αVβ5) and the transporter xCT molecule"
  - closest text in source: "Receptors for KSHV include heparan sulphate proteoglycans (HSPGs), several integrins and Eph receptors, cystine/glutamate antiporter (xCT) and Dendritic Cell-Specific Intercellular adhesion molecule-3-grabbing non-integrin (DC-SIGN)"
- `PMC:PMC6893419` *(abstract only)*: "temporal interactions with integrins (α3β1, αVβ3, and αVβ5) and the transporter xCT molecule"
  - closest text in source: "For herpesvirus entry, it is usual that a collective of glycoproteins is involved in attachment to the cell surface, specific interactions then take place between viral glycoproteins and host cell receptors, and then molecular interactions and triggers occur, ultimately leading to viral envelope fusion with the host cell membrane"
- `PMC:PMC4628858` *(abstract only)*: "induced tumors in mice that exhibited angiogenic and inflammatory features shared with human Kaposi's sarcoma"
  - closest text in source: "By providing recent examples of animal models for Epstein-Barr virus and Kaposi sarcoma-associated herpesvirus, we would argue that multiple animal models are needed to gain a comprehensive understanding of the pathogenesis associated with human oncogenic herpesviruses"
- `PMC:PMC6532075` *(abstract only)*: "induced tumors in mice that exhibited angiogenic and inflammatory features shared with human Kaposi's sarcoma"
  - closest text in source: "Kaposi's sarcoma-associated herpesvirus (KSHV) is a human oncogenic virus"
- `PMC:PMC4246215` *(abstract only)*: "KSHV is transmitted via nonsexual routes during childhood in regions with intermediate and high seroprevalence, and mainly via sexual contact during adulthood in countries with low seroprevalence"
  - closest text in source: "KSHV can be transmitted via sexual contact and non-sexual routes, such as transfusion of contaminated blood and tissues transplants, or via saliva contact"
- `PMC:PMC5911708` *(abstract only)*: "The ACTG TIS classification predicts survival in patients with AIDS-associated KS; CD4 count and tumor stage provide the most predictive information"
  - closest text in source: "Lung involvement, liver involvement, poor performance status, and low CD4 T cell count (<50) were associated with lower survival"
- `PMC:PMC4256906` *(abstract only)*: "flares of inflammatory symptoms"
  - Text part not found as substring: 'flares of inflammatory symptoms' (note: only abstract available for PMID:25331113, full text may contain this excerpt)
- `PMC:PMC6164965` *(abstract only)*: "is the method of choice for measuring population prevalence, since viral DNA is not detectable in all infected people"
  - closest text in source: "Difference in seroprevalence across the African regions was not significant (95% CI, χ² = 0.86; p = 0.35), although specifically a relatively significant level of infection was observed in HIV-infected children"
- `PMC:PMC4246215` *(abstract only)*: "is the method of choice for measuring population prevalence, since viral DNA is not detectable in all infected people"
  - closest text in source: "Some geographical areas, such as sub-Saharan Africa, the Mediterranean region and the Xinjiang region of China, are endemic areas, but Western Europe and United States have a low prevalence in the general population"
- `PMC:PMC4256906` *(abstract only)*: "is probably underdiagnosed"
  - Text part not found as substring: 'is probably underdiagnosed' (note: only abstract available for PMID:25331113, full text may contain this excerpt)
- `PMC:PMC2681582` *(abstract only)*: "can clearly visualize latent (LANA) as well as lytic antibody reactivity allowing quantification of both"
  - closest text in source: "Using a pilot serum set, LIPS detected robust antibody responses to several known antigens, and a screen of 14 additional HHV-8 proteins identified v-cyclin as a potentially new diagnostic antigen"
- `PMC:PMC96171` *(abstract only)*: "can clearly visualize latent (LANA) as well as lytic antibody reactivity allowing quantification of both"
  - closest text in source: "These assays were compared with other latent antigen-based assays, including an IFA based on primary effusion lymphoma (PEL) cells and an ELISA based on bacterially expressed ORF73 antigen, as well as with other lytic antigen-based assays, including an IFA based on induced PEL cells, a commercial ELISA based on purified virions, and ELISAs based on K8.1- and ORF65-derived oligopeptides"
- `PMC:PMC6090874` *(abstract only)*: "the midpoint between the last seronegative and the first seropositive specimen"
  - Text part not found as substring: 'the midpoint between the last seronegative and the first seropositive specimen' (note: only abstract available for PMID:26185193, full text may contain this excerpt)
- `PMC:PMC11680326` *(abstract only)*: "obtaining many of the investigations necessary for the case definition proves challenging or even impossible in many resource-constrained settings"
  - closest text in source: "While a case definition based on clinical presentation, imaging findings, laboratory values, KSHV viral load, and lymph-node biopsy has been proposed, some of the required investigations are frequently unavailable in resource-constrained settings"
- `PMC:PMC5423846` *(abstract only)*: "as a newly classified entity within the category of HHV-8-associated LPDs"
  - closest text in source: "We demonstrate for the first time the expression of HHV-8 viral interleukin 6 and provide evidence for latency I phenotype for EBV"
- `PMC:PMC6311702`: "aggressive HIV-associated lymphoma with a relatively poor prognosis in the era of effective HIV therapy"
  - closest text in source: "Primary effusion lymphoma (PEL) is a KSHV–associated aggressive mature monoclonal B-cell lymphoma with a poor outcome[ 80 ]"
- `PMC:PMC8263487` *(abstract only)*: "The impact of antiretroviral therapy on survival in KS requires continued assessment"
  - closest text in source: "CONCLUSION: Most of the patients newly diagnosed with KS had advanced stage disease, even in the current antiretroviral therapy "treat-all" era"
- `PMID:34862247` *(abstract only)*: "is a safe and active chemotherapy-sparing agent for KS with or without HIV"
  - closest text in source: "CONCLUSIONS: Pomalidomide is a safe and active chemotherapy-sparing agent for the treatment of KS among individuals with or without HIV."
- `PMC:PMC4256906` *(abstract only)*: "rituximab is associated with worsening of KS in 35% to 67% of individuals with concurrent KSHV-MCD and KS"
  - closest text in source: "Although rituximab has reported activity in KSHV-MCD, its use is often associated with KS progression"
- `PMID:25331113` *(abstract only)*: "rituximab plus liposomal doxorubicin is active and tolerated in patients with symptomatic KSHV-associated multicentric Castleman disease"
  - closest text in source: "Kaposi sarcoma (KS) herpesvirus-associated multicentric Castleman disease (KSHV-MCD) is a lymphoproliferative disorder, most commonly seen in HIV-infected patients, that has a high mortality if untreated"
- `PMC:PMC7993110` *(abstract only)*: "those with and without HIV who have KAD undergo the same diagnostic procedures and have similar treatment options"
  - closest text in source: "Treatment options administered at investigator discretion included high-dose zidovudine with valganciclovir (AZT/VGC), rituximab, or rituximab with liposomal doxorubicin (R-Dox) during KSHV-MCD flares"
- `PMC:PMC6876619` *(abstract only)*: "one of the most challenging barriers is a deficiency of animal models, due to the highly restricted tropism of KSHV"
  - closest text in source: "We envision performing future studies in animal models that are susceptible to KSHV infection, to determine correlates of immune protection in vivo."
- `PMID:26476352` *(abstract only)*: "RRV has been shown to induce KS-like lesions in rhesus macaques upon co-infection with simian immunodeficiency virus (SIV)"
  - closest text in source: "By providing recent examples of animal models for Epstein-Barr virus and Kaposi sarcoma-associated herpesvirus, we would argue that multiple animal models are needed to gain a comprehensive understanding of the pathogenesis associated with human oncogenic herpesviruses"
- `PMC:PMC4628858` *(abstract only)*: "RRV has been shown to induce KS-like lesions in rhesus macaques upon co-infection with simian immunodeficiency virus (SIV)"
  - closest text in source: "By providing recent examples of animal models for Epstein-Barr virus and Kaposi sarcoma-associated herpesvirus, we would argue that multiple animal models are needed to gain a comprehensive understanding of the pathogenesis associated with human oncogenic herpesviruses"
- `PMC:PMC6532075` *(abstract only)*: "shared with human Kaposi's sarcoma"
  - closest text in source: "Kaposi's sarcoma-associated herpesvirus (KSHV) is a human oncogenic virus"
- `PMC:PMC6532075` *(abstract only)*: "the relatively low sequence homology and the physiological differences between mice and humans"
  - Text part not found as substring: 'the relatively low sequence homology and the physiological differences between mice and humans' (note: only abstract available for PMID:30867309, full text may contain this excerpt)
- `DOI:10.1007/s11262-024-02054-x` *(abstract only)*: "pre-clinical development of a low-cost small animal model is needed"
  - closest text in source: "GPHLV can be a novel small animal model of Rhadinovirus pathogenesis with broad host tropism."
- `PMC:PMC10978641` *(abstract only)*: "As human B cells, the major target of both EBV and KSHV, are reconstituted in humanized mice, they can be infected parenterally with both viruses and recapitulate persistent infection, immune responses, and pathogenesis"
  - closest text in source: "The genome is predicted to encode at least 75 open-reading frames (ORFs) with 84% (63 ORFs) sharing homology to human Kaposi Sarcoma Associated Herpes Virus (KSHV)"
- `PMC:PMC6532075` *(abstract only)*: "exhibited angiogenic and inflammatory features shared with human Kaposi's sarcoma"
  - closest text in source: "Kaposi's sarcoma-associated herpesvirus (KSHV) is a human oncogenic virus"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/gene.2014.42`: "HLA-B-independent associations of HIV-KS with a variant HLA-DMB and linked TAP1 gene variants"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1186/1750-9378-3-10`: "performed well enough for managing at-risk individuals"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s10096-002-0836-8`: "molecular biological assays are an absolute requirement for both the diagnosis and the follow-up of HHV-8 infection"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 8 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C1702` (1 mention) - the report calls it "verify"; NCIT calls it **Rituximab**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0007498` (1 mention) - HP does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0051092` (obsolete positive regulation of NF-kappaB transcription factor activity) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0051092` (1 mention) - the report calls it "positive regulation of NF-κB transcription factor activity"; GO calls it **obsolete positive regulation of NF-kappaB transcription factor activity**

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `UBERON:0000167` (1 mention)
- `UBERON:0000029` (1 mention)