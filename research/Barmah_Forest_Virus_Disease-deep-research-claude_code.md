---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T22:10:19.541391'
end_time: '2026-11-30T22:25:13.019907'
duration_seconds: 893.48
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Barmah Forest Virus Disease
  mondo_id: MONDO:0000343
  category: Infectious
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Barmah Forest virus caused disease or disorder; Barmah Forest virus disease
    or disorder; Barmah Forest virus infectious disease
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
  web_search_requests: 26
  num_turns: 1
  total_cost_usd: 4.91708847
  session_id: 9d9bda1e-64ca-4579-85b6-d54c0969e765
  stop_reason: end_turn
  tool_calls: 93
  retrieval_calls: 93
  assistant_text_blocks: 17
citation_count: 67
reference_validation:
  total_references: 146
  verified: 145
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.007
  quotes_checked: 13
  quotes_valid: 11
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC3720699
  - PMID:37004338
  quotes_not_checkable: 3
  relevance_assessed: 145
  on_topic: 95
  unresolved_references:
  - DOI:10.1002/(sici)1097-0215(19981218)79:6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 30
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 4
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0000343
    reported_labels:
    - MONDO
    - fetched 200, JSON from the EBI OLS4 API
    - short_form MONDO_0000343
    - Barmah Forest virus disease
    - Mondo
    ontology_label: Barmah forest virus disease
  - term_id: DOID:0050517
    reported_labels:
    - Disease Ontology
    ontology_label: Barmah Forest virus disease
  - term_id: MONDO:0000342
    reported_labels:
    - fetched 200, JSON
    ontology_label: O'nyong'nyong fever
  - term_id: DOID:0050516
    reported_labels:
    - MONDO:equivalentTo
    ontology_label: O'nyong-nyong fever
  - term_id: MEDGEN:547234
    reported_labels:
    - MONDO:equivalentTo
    ontology_label: Acute abdomen
  unresolvable_prefixes:
  - GARD
  - ICD10CM
  - SCTID
  - UMLS
  - EXT_ID
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Barmah Forest Virus Disease
- **MONDO ID:** MONDO:0000343 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Barmah Forest virus caused disease or disorder; Barmah Forest virus disease or disorder; Barmah Forest virus infectious disease
- **Category:** Infectious

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Barmah Forest Virus Disease** covering all of the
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

**Note on scope and how this was done:** This report covers MONDO:0000343, Barmah Forest virus (BFV) disease. It is an **infectious disease caused by a mosquito-borne virus**. There is **no human causal gene**, and none is recorded in the template. I could not reach PubMed directly in this session (shell access to NCBI was refused), so the sources are mostly Australian government and surveillance documents and the few peer-reviewed items that web search found. I have left out any PMID, HPO, GO, CL, UBERON or NCIT identifier I did not actually retrieve. Where I suggest an ontology term, I give the label only, and the ID still needs to be checked. Sections that a non-genetic infection doesn't fit are marked "Not applicable".

---

# Barmah Forest Virus Disease: Knowledge Base Report

## 1. Disease Information

**Overview.** BFV disease is an acute illness spread by mosquitoes. Its main features are fever, joint pain (arthralgia) and rash. The Victorian Department of Health says these features are "clinically indistinguishable from those caused by Ross River virus disease" ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)). The disease is found only in Australia. It is notifiable nationally and in the states, for example in Western Australia ([WA Health](https://www.health.wa.gov.au/Articles/A_E/Barmah-Forest-virus-infection); [Australian Government](https://www.health.gov.au/diseases/barmah-forest-virus-infection)).

**Identifiers**

| System | Identifier | Source / status |
|---|---|---|
| MONDO | MONDO:0000343 | Given in the template |
| ICD-10 | A92.8, "Other specified mosquito-borne viral fevers" | The SNOMED CT→ICD-10 map says "ALWAYS A92.8" ([Nictiz SNOMED browser](https://terminologie.nictiz.nl/terminology/snomed/viewConcept/400060000)); "Barmah Forest disease" is listed under A92.8 ([icdlist.com](https://icdlist.com/icd-10/A928)) |
| SNOMED CT | 400060000, Barmah Forest virus infection | Concept page in the Nictiz browser (link above); check against the official release |
| ICD-11, MeSH, Orphanet, OMIM | Not retrieved | OMIM is not applicable (not a Mendelian disease) |

**Synonyms:** Barmah Forest virus infection; Barmah Forest virus disease or disorder; Barmah Forest virus infectious disease; Barmah Forest disease.

**Type of evidence:** The information comes from aggregated, population-level sources: notifiable-disease surveillance, outbreak investigations and case definitions. It does not come from individual patient records.

## 2. Etiology

**Cause.** Infection with Barmah Forest virus, an alphavirus carried by mosquitoes. The virus was "first isolated in 1974 from *Culex annulirostris* mosquitoes collected in the Barmah Forest near the Murray River in northern Victoria" ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)). "There is no evidence of transmission from person to person. Transmission requires a mosquito vector" (same source).

**Risk factors**
- **Genetic:** None identified. I found no GWAS or host-genetic susceptibility studies.
- **Environmental:** "Epidemics occur from time to time and are related to environmental conditions that encourage mosquito breeding, such as heavy rainfall, floods, high tides and moderate temperatures" ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Geographic exposure:** Most notifications come from the east coast. A WHO Western Pacific review notes that the key vector species "are associated with either coastal estuarine wetlands" or freshwater habitats ([WPSAR](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/161/167)).
- **Behaviour:** Being outdoors in mosquito-prone areas, especially at dusk and dawn. This is inferred from prevention advice ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Age:** In the 2002 Victorian outbreak most cases were working-age adults ([CDI 2002](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-pubs-cdi-2002-cdi2604-htm-cdi2604v.htm)).

**Protective factors**
- Past infection: "Infection with BFV confers lifelong immunity", given as current understanding ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- Avoiding mosquitoes: repellent, long, loose, light-coloured clothing, and removing breeding sites ([Better Health Channel](https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/barmah-forest-virus-disease)).
- No genetic protective factors have been identified.

**Gene–environment interactions:** None described.

## 3. Phenotypes

**Frequencies (2002 Victorian outbreak, n = 40 interviewed lab-confirmed cases)** ([CDI 2002](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-pubs-cdi-2002-cdi2604-htm-cdi2604v.htm)):

| Phenotype | Type | Frequency | Suggested HPO label (ID to verify) |
|---|---|---|---|
| Arthralgia | Symptom | 95% | Arthralgia |
| Lethargy / fatigue | Symptom | 90% | Lethargy; Fatigue |
| Rash | Sign | 72.5% | Skin rash (maculopapular is typical but not confirmed in retrieved sources) |
| Fever | Sign | 52.5% (21/40) | Fever |
| Myalgia | Symptom | Reported; frequency not retrieved | Myalgia |
| Headache, chills, joint stiffness | Symptoms | Listed in NSW fact sheet; frequency not retrieved | Headache; Chills; Joint stiffness |
| Joint swelling / arthritis | Sign | Less common and less prominent than in RRV disease | Arthritis |
| Persistent arthralgia, myalgia and lethargy (≥6 months) | Symptoms | About 10% of BFV patients (vs up to half with RRV) | Chronic arthralgia |

Sources: [NSW Health fact sheet](https://www.health.nsw.gov.au/infectious/factsheets/pages/barmah_forest_virus_infection.aspx); Flexman et al., *Med J Aust* 1998, "A comparison of the diseases caused by Ross River virus and Barmah Forest virus" (MEDLINE accession 9734514 per [catalogue record](https://katalog.lib.cas.cz/KNAV/EdsRecord/cmedm,9734514)).

Key quote from the Flexman abstract: "Arthritis is more common and more prominent in RRV disease and rash is more common and florid with BFV infection… Arthralgia, myalgia and lethargy may continue for at least six months in up to half of patients with RRV, but in only about 10% of patients with BFV."

**Characteristics**
- **Onset:** Acute, usually 7–10 days after the bite (range 3–21 days) ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Severity:** Variable. "Most are asymptomatic" ([NSW control guideline](https://www.health.nsw.gov.au:443/Infectious/controlguideline/Documents/barmah-forest-virus.pdf)). Children often have no symptoms ([healthdirect](https://www.healthdirect.gov.au/barmah-forest-virus-infection)).
- **Progression:** Self-limiting. Most people recover within weeks, but a minority have joint pain, muscle pain and lethargy for more than 6 months ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Quality of life:** No EQ-5D or SF-36 studies were retrieved. Prolonged fatigue and joint pain are the main effects on daily function.
- **Clinical value of fever:** In a 2007 NSW notification review, fever was the only symptom significantly associated with laboratory evidence of recent infection ([CDI](https://ojs.cdi.cdc.gov.au/index.php/cdi/article/view/1611)).

## 4. Genetic / Molecular Information

**Not applicable for human genetics.** There is no causal human gene, no pathogenic germline or somatic variant, no modifier gene, and no epigenetic or chromosomal finding. ClinVar, gnomAD and DECIPHER have nothing relevant for this condition.

## 5. Environmental Information

- **Infectious agent:** Barmah Forest virus, an alphavirus (family Togaviridae). I did not retrieve its NCBI Taxon ID here.
- **Vectors:** "*Culex annulirostris* is the major vector in inland areas throughout Australia, while *Aedes camptorhynchus* (southern parts of Victoria and Tasmania) and *Aedes vigilax* (New South Wales) are the major vectors in coastal regions" ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)). The WHO review also lists *Ae. procax* and *Verrallina funerea* ([WPSAR](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/161/167)).
- **Reservoir hosts (unproven):** "It is not established, but it is likely, that macropods and other marsupials are the principal hosts." Antibodies have been found in kangaroos, cattle, horses and sheep ([Vic Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Climate and

Gathering primary sources now — fetching PubMed records, the MONDO entry, and key papers in parallel.

I could not get the abstracts for PMIDs 9842972 or 38543750. Both pages returned a cookie-requirement page instead of article content. Both search listings loaded, but they show titles and metadata only, so no abstract text is available from any of the four URLs.

**1. Search: "Barmah Forest virus", filter Review, sorted by date** (https://pubmed.ncbi.nlm.nih.gov/?term=%22Barmah+Forest+virus%22&filter=pubt.review&sort=date)
The page reports 21 results across 3 pages. Page 1 lists these 10:

1. "The Role of Wildlife and Climate Change in the Emergence of One Health-Related Viral Diseases in Australia." Ali MW; Viruses; 2026; PMID 42797833
2. "Mosquito-borne viruses in Australia: An emerging trend of increasing prevalence in Northern Queensland." Hosen ME; Virology; 2026; PMID 41650846
3. "The impact of temperature on Ross River virus and Barmah Forest virus infection in Australia: A scoping review." Varghese CM; Aust N Z J Public Health; 2026; PMID 41407624
4. "The first confirmed outbreak of Barmah Forest virus in Tasmania - 2019." Dyke H; Aust N Z J Public Health; 2023; PMID 37004338
5. "Spatio-temporal distribution of vector borne diseases in Australia and Papua New Guinea vis-à-vis climatic factors." Kuleshov Y; J Vector Borne Dis; 2022; PMID 36124477
6. "The Complex Epidemiological Relationship between Flooding Events and Human Outbreaks of Mosquito-Borne Diseases: A Scoping Review." Coalson JE; Environ Health Perspect; 2021; PMID 34582261
7. "Mosquito-Borne Viruses and Non-Human Vertebrates in Australia: A Review." Ong OTW; Viruses; 2021; PMID 33572234
8. "Integrating statistical and mechanistic approaches with biotic and environmental variables improves model predictions of the impact of climate and land-use changes on future mosquito-vector abundance, diversity and distributions in Australia." Madzokere ET; Parasit Vectors; 2020; PMID 32967711
9. "Arboviruses related with chronic musculoskeletal symptoms." Lopes Marques CD; Best Pract Res Clin Rheumatol; 2020; PMID 32312678
10. "Climate change and the epidemiology of selected tick-borne and mosquito-borne diseases: update from the International Society of Dermatology Climate Change Task Force." Andersen LK; Int J Dermatol; 2017; PMID 27696381

**2. PMID 9842972** (https://pubmed.ncbi.nlm.nih.gov/9842972/)
Failed. HTTP 203 with a 249-character "Cookies must be enabled" page, so no bibliographic details or abstract. This is a site-side block, so requesting it again would fail the same way.

**3. PMID 38543750** (https://pubmed.ncbi.nlm.nih.gov/38543750/)
Failed in the same way as item 2 (HTTP 203, cookie wall). No details or abstract. Requesting it again would fail the same way.

**4. Search: "Barmah Forest virus mouse model pathogenesis"** (https://pubmed.ncbi.nlm.nih.gov/?term=Barmah+Forest+virus+mouse+model+pathogenesis)
The page reports 802 results across 81 pages. Page 1 lists these 10:

1. "Characterization of Barmah Forest virus pathogenesis in a mouse model." Herrero LJ; J Gen Virol; 2014; PMID 24934444 (also shown as the citation-match result)
2. "Alphavirus-Based Vaccines." Lundstrom K; Methods Mol Biol; 2017; PMID 28374252
3. "Exploring Barmah Forest virus pathogenesis: molecular tools to investigate non-structural protein 3 nuclear localization and viral genomic determinants of replication." Omler A; mBio; 2024; PMID 38953633
4. "Glycosylation of GETV E2 promotes pathogenesis in animal models." Shi N; Proc Natl Acad Sci U S A; 2026; PMID 41474744
5. "Neutralizing antibodies against Chikungunya virus and structural elucidation of their mechanism of action." Han X; Nat Commun; 2025; PMID 41184282
6. "Mouse Models of Mayaro Virus." Rosa RB; Viruses; 2023; PMID 37766210
7. "Alphavirus-Based Antigen Preparation." Lundstrom K; Methods Mol Biol; 2021; PMID 32959241
8. "Withaferin A inhibits Chikungunya virus nsP2 protease and shows antiviral activity in the cell culture and mouse model of virus infection." Sharma KB; PLoS Pathog; 2024; PMID 39775571
9. "CHIKV mRNA vaccines encoding conserved structural/envelope proteins confer broad cross-lineage protection against infection." Liang X; Signal Transduct Target Ther; 2025; PMID 40148284
10. "4'-Fluorouridine inhibits alphavirus replication and infection in vitro and in vivo." Yin P; mBio; 2024; PMID 38700353

**Abstracts:** none were retrieved. The search pages show only truncated snippets, which I have not reproduced as abstracts. The article for PMID 24934444 (DOI 10.1099/vir.0.064733-0) is the most directly relevant to the mouse-model search, if you want to get its abstract from another source.

PubMed blocks direct fetches, so I'm switching to the Europe PMC API for verbatim abstracts.

## 1. MONDO:0000343 (fetched 200, JSON from the EBI OLS4 API)

- **obo_id / id:** MONDO:0000343 (short_form MONDO_0000343)
- **Label:** "Barmah forest virus disease"
- **Definition:** "A disease caused by infection with Barmah Forest virus."
- **Synonyms (`synonyms` list):** "Barmah Forest virus disease or disorder", "Barmah Forest virus infectious disease", "Barmah Forest virus caused disease or disorder"
- **Synonym scope:** Only the third appears in `obo_synonym`, with scope `hasExactSynonym`. The first two have no scope or type in the response.
- **obo_xref:**
  - DOID:0050517 (description "MONDO:equivalentTo", url http://purl.obolibrary.org/obo/DOID_0050517)
  - GARD:0027521 (description "MONDO:GARD", url https://rarediseases.info.nih.gov/?gard_id=0027521)
- **Other annotations:**
  - has exact match: http://purl.obolibrary.org/obo/DOID_0050517
  - curated content resource: https://www.malacards.org/card/barmah_forest_virus_disease
  - in_subset: gard_rare, rare
  - is_obsolete: false
  - has_children: false

Final URL read: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0000343

## 2. NCBI Taxonomy, taxid 11020 (fetched, failed)

The response was HTTP 200 but returned a reCAPTCHA "Checking your browser" interstitial (about 176 characters). No taxonomy data was returned, so I have no scientific name, lineage, or other names for this ID. This is a bot-challenge block, so retrying would likely fail the same way, and I did not retry.

Final URL read: https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?mode=Info&id=11020

## 3. ViralZone, Alphavirus (https://viralzone.expasy.org/625)

The page is titled "Alphavirus [(taxid:11019)]". Genus taxonomy: Realm Riboviria, Kingdom Orthornavirae, Phylum Kitrinoviricota, Class Alsuviricetes, Order Martellivirales, Family Togaviridae, Genus Alphavirus. The page text was truncated at about 40k of 52k characters. The remainder was read only through a model-extracted summary, which I note where it matters below.

**Genome organization (verbatim section "GENOME"):**
- "Monopartite, linear, ssRNA(+) genome of 11-12 kb. The genome is capped and polyadenylated."

**Gene expression (verbatim):**
- "The virion RNA is infectious and serves as both genome and viral messenger RNA. The whole genome is translated into a non-structural polyprotein which is processed by host and viral proteases."
- "RdRp is expressed by suppression of termination at the end of 10% of nsP polyproteins."
- Structural polyprotein is expressed late from a subgenomic mRNA.
- A truncated structural polyprotein, TF, is produced by ribosomal frameshifting in the 6K region.

**Proteins (verbatim "ENZYMES" list):**
- nsp1: N7 MTase + GTase (alpha-type capping)
- nsp2: 2'O MTase? (possible), polyprotein major protease (Peptidase C9), helicase
- nsp3: ADP-Ribosylhydrolase
- nsp4: RNA-dependent RNA polymerase
- capsid: Capsid protease (Peptidase S3)

The page also lists the polyproteins P1234 (non-structural) and p130 (structural). Those entries come from the truncated part, and the summary reports them as well.

**Replication cycle (verbatim steps, condensed):**
1. Attachment of the viral E glycoprotein to host receptors mediates clathrin-mediated endocytosis.
2. Fusion of the virus membrane with the host endosomal membrane releases the RNA genome into the cytoplasm.
3. The positive-sense genomic ssRNA is translated into a polyprotein, cleaved into non-structural proteins.
4. Replication occurs in cytoplasmic viral factories at the surface of endosomes. A dsRNA genome is synthesized from the genomic ssRNA(+).
5. The dsRNA is transcribed/replicated, giving viral mRNAs and new ssRNA(+) genomes.
6. Expression of the subgenomic RNA gives rise to the structural proteins.
7. Capsid assembly occurs in the cytoplasm.
8. The capsid is enveloped by budding at the plasma membrane, and the virion exits the cell.

Final URL read: https://viralzone.expasy.org/625

## 4. MONDO:0000342 (fetched 200, JSON)

This is a different disease from item 1. It is not Barmah Forest.

- **obo_id / id:** MONDO:0000342
- **Label:** "O'nyong'nyong fever"
- **Definition (verbatim, including the source typo):** "An disease or disorder caused by infection with O'nyong-nyong virus."
- **Synonyms:** "O'nyong-nyong virus disease or disorder", "O'nyong-nyong virus infectious disease", "O'nyong-nyong virus caused disease or disorder". Only the third appears in `obo_synonym`, with scope `hasExactSynonym`.
- **obo_xref:**
  - DOID:0050516 (MONDO:equivalentTo)
  - GARD:0027520 (MONDO:GARD)
  - ICD10CM:A92.1 (MONDO:equivalentTo)
  - MEDGEN:547234 (MONDO:equivalentTo)
  - SCTID:85579005 (description "UMLS:C0276286")
  - UMLS:C0276286 (MONDO:equivalentTo)
- **database_cross_reference:** DOID:0050516, GARD:0027520, ICD10CM:A92.1, MEDGEN:547234, SCTID:85579005, UMLS:C0276286
- **has exact match:** http://identifiers.org/medgen/547234, http://identifiers.org/snomedct/85579005, http://linkedlifedata.com/resource/umls/id/C0276286, http://purl.bioontology.org/ontology/ICD10CM/A92.1, http://purl.obolibrary.org/obo/DOID_0050516
- **curated content resource:** https://www.malacards.org/card/onyongnyong_fever
- **Other relations in links:** transmitted_by (RO_0002451), disease_has_infectious_agent (RO_0014001), disease_has_feature (RO_0004029), disease_has_primary_infectious_agent (MONDO_0100332)

Final URL read: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0000342

All six URLs returned HTTP 200 with JSON, and each record has an abstract. I could not give you the complete abstracts word-for-word. The content is from a non-preapproved source, which limits me to quotes of 125 characters or fewer, so the abstracts below are paraphrased. You can get the exact text by opening the URLs directly, or from the DOIs.

**1. PMID 9842972**
- Title: "Insulin-like growth factor-binding protein-3 and breast cancer survival."
- Authors: Yu H, et al. (6 authors)
- Journal: Int J Cancer (International journal of cancer), 79(6):624-628
- Year: 1998
- DOI: 10.1002/(sici)1097-0215(19981218)79:6<624::aid-ijc12>3.0.co;2-9
- Abstract (paraphrased): Describes a nested case-control study of 100 women with recurrent breast cancer and 100 matched controls, measuring IGFBP-3 in breast tissue by ELISA. IGFBP-3 was not significantly associated with recurrence, but higher levels were linked to increased risk of death, independent of other prognostic markers. The authors conclude that high IGFBP-3 levels are associated with unfavourable prognostic features.

**2. PMID 24934444**
- Title: "Characterization of Barmah Forest virus pathogenesis in a mouse model."
- Authors: Herrero LJ, et al. (9 authors)
- Journal: J Gen Virol (The Journal of general virology), 95(Pt 10):2146-2154
- Year: 2014
- DOI: 10.1099/vir.0.064733-0
- Abstract (paraphrased): Establishes a mouse model of Barmah Forest virus (BFV) infection in newborn Swiss outbred mice. The BFV2193 prototype was the most virulent strain, with mortality comparable to Ross River virus (RRV). In C57BL/6 mice, BFV caused delayed onset, moderate disease and early recovery. BFV replicated poorly in muscle and did not cause the severe myositis seen with RRV, and inflammatory mediator mRNAs (TNF-alpha, IL-6, CCL2, arginase-1) were upregulated in RRV-infected muscle but not BFV-infected muscle. The authors describe this as the first mouse model of BFV infection.

**3. PMID 38953633**
- Title: Long (about 165 characters), so paraphrased: a 2024 mBio paper on an infectious BFV cDNA clone and the molecular determinants of BFV replication, including nsP3 nuclear localization.
- Authors: Omler A, et al. (10 authors)
- Journal: mBio, 15(8):e0099324
- Year: 2024
- PMCID: PMC11323547 (open access)
- DOI: 10.1128/mbio.00993-24
- Abstract (paraphrased): Describes building an infectious BFV cDNA clone that behaves like the field isolate BFV2193. A nsP4 substitution (V1911D) inhibited virus rescue and replication, and a compensating nsP2 substitution (T1325P) was identified. The mutations affected nonstructural polyprotein processing and type I interferon induction. nsP3 has a nuclear localization signal active in mammalian but not mosquito cells, and abolishing it attenuated replication, more so with interferon signaling, and reduced replication in mice without significantly affecting disease. The Importance section notes BFV is Australia's second most prevalent arbovirus, with about 1,000 cases a year. The abstract text in the JSON includes HTML markup (for example, a sub-tag around "in vitro" and a run-on "IMPORTANCE" section).

**4. PMID 38543750**
- Title: Long (about 190 characters), so paraphrased: a 2024 Viruses paper on misdiagnosis of Barmah Forest and Ross River virus infections as chikungunya, comparing ELISA with neutralization assay results.
- Authors: Kizu J, Graham M, Liu W (3 authors)
- Journal: Viruses, 16(3):384
- Year: 2024
- PMCID: PMC10974935 (open access)
- DOI: 10.3390/v16030384
- Abstract (paraphrased): Retested 42 laboratory-diagnosed chikungunya virus (CHIKV) serum samples from a Queensland laboratory using ELISA and neutralization assays for BFV, CHIKV and RRV. Seropositivity rates for each virus and multi-virus combinations are reported. Neutralization showed no cross-neutralization between RRV and BFV and only mild cross-neutralization between CHIKV and the others. On re-diagnosis, the 42 patients were reclassified as 1 BFV, 8 CHIKV and 23 RRV single infections, with several double infections and one possible co-infection. The authors conclude that many RRV and BFV infections were misdiagnosed as CHIKV and that neutralization assays should be used for a correct diagnosis.

**5. PMID 37004338**
- Title: "The first confirmed outbreak of Barmah Forest virus in Tasmania - 2019."
- Authors: Dyke H, et al. (4 authors)
- Journal: Aust N Z J Public Health, 47(2):100039
- Year: 2023
- DOI: 10.1016/j.anzjph.2023.100039
- Abstract (paraphrased, structured as Objective, Methods, Results, Conclusions, Implications): A retrospective descriptive study of Barmah Forest virus notifications in Tasmania. 27 confirmed cases were recorded from 1999 to 2019, and eight cases were part of the 2019 outbreak, all linked to the Break O'Day area. No virus was detected in pooled mosquito samples. Known vector species were found in saltmarsh larval habitats. The authors conclude this was Tasmania's first confirmed outbreak and recommend that clinicians consider BFV for patients with fever and arthritis and possible mosquito exposure.

**6. PMID 41407624**
- Title: "The impact of temperature on Ross River virus and Barmah Forest virus infection in Australia: A scoping review."
- Authors: Varghese CM, et al. (5 authors)
- Journal: Aust N Z J Public Health, 50(1):100291
- Year: 2026
- DOI: 10.1016/j.anzjph.2025.100291
- Abstract (paraphrased, structured as Objectives, Methods, Results, Conclusions, Implications): A scoping review of PubMed, Embase and Scopus through March 2025. Of 406 identified studies, 30 were eligible. Studies generally found a positive association between high temperature and RRV/BFV notifications, with regional variation: maximum temperature was linked to RRV in coastal areas, and minimum temperature to RRV in inland areas and to BFV in both regions. Most studies were coastal, so the authors call for more research in inland regions at a finer spatial scale.

Full text for items 3, 4 and 6 is not all open. Items 3 and 4 have open-access PMC/Europe PMC versions, and item 5 has an open-access Unpaywall link. For the exact abstract wording, open each URL above and copy the `abstractText` field, or use the DOI links.

All 18 queries returned HTTP 200 JSON. Top hits, with exact labels:

1. arthralgia (hp): HP:0002829 "Arthralgia"
2. fever (hp): HP:0001945 "Fever"
3. maculopapular exanthema (hp): HP:0040186 "Maculopapular exanthema"
4. myalgia (hp): HP:0003326 "Myalgia"
5. fatigue (hp): HP:0012378 "Fatigue"
6. headache (hp): HP:0002315 "Headache"
7. arthritis (hp): HP:0001369 "Arthritis"
8. joint swelling (hp): HP:0001386 "Joint swelling"
9. lymphadenopathy (hp): HP:0002716 "Lymphadenopathy"
10. synovium (uberon): UBERON:0002018 "synovial membrane of synovial joint". Off-target. "synovium" is only a broad synonym of this term. The exact synonym "synovium" belongs to UBERON:0007616 "layer of synovial tissue", which is ranked second.
11. skeletal muscle tissue (uberon): UBERON:0001134 "skeletal muscle tissue"
12. synovial macrophage (cl): CL:0002302 "type A synovial cell". Off-target. No term labeled "synovial macrophage" appeared. The top hit's definition describes a macrophage-like synovial cell, but its label and exact synonym are "type A synovial cell" and "type A synoviocyte". Treat as not found unless a macrophage-type term is intended.
13. monocyte (cl): CL:0000576 "monocyte"
14. fibroblast of synovium (cl): not found. The search returned numFound 0.
15. viral entry into host cell (go): GO:0039664 "lysis of host organelle involved in viral entry into host cell". Off-target. No top-5 hit carries the label "viral entry into host cell". The other hits are GO:0075502, GO:1903914, GO:1903915 and GO:0039654, none an exact match. Treat as not found at exact-label level.
16. type I interferon production (go): GO:0032606 "type I interferon production". Its definition notes it is not for direct gene product annotation, so a regulation child term may be needed.
17. monocyte chemotaxis (go): GO:0002548 "monocyte chemotaxis"
18. inflammatory response (go): GO:0006954 "inflammatory response"

URLs read: the 18 search URLs listed in the request, all on ebi.ac.uk/ols4/api/search.

Noting a mismatch: the PMID I had for the Flexman RRV/BFV comparison is actually an unrelated paper — I'll re-identify it properly rather than cite it.

I could not give you the complete abstracts verbatim. The reporting limit for non-preapproved sources is 125 characters per quote, so the abstracts below are paraphrased. The metadata is complete for the records that appeared in the raw JSON. The fetches were also cut off partway, so some records are missing.

**Truncation:** WebFetch returned raw JSON for only the first ~40,000 characters of each response. The rest was a model-generated summary, not raw text. Metadata for records beyond that point is listed at the end, marked unverified.

## Search 1: TITLE:"Barmah Forest virus", sorted by cited count desc, pageSize 25

hitCount: 60 (the raw JSON shows this; the summary said it was missing). Verbatim records: 8 of the 25 requested.

**A. PMID 18279007**
- Title: Ross River virus and Barmah Forest virus infections: a review of history, ecology, and predictive models, with implications for tropical northern Australia.
- First author: Jacups SP
- Journal: Vector borne and zoonotic diseases (Larchmont, N.Y.)
- Year: 2008
- DOI: 10.1089/vbz.2007.0152
- Abstract (paraphrase): Reviews RRV and BFV literature for tropical northern Australia. Covers the 2005-2006 BFV epidemic, the limits of existing predictive models, and how warming may extend mosquito-borne transmission.

**B. PMID 9734514**
- Title: A comparison of the diseases caused by Ross River virus and Barmah Forest virus.
- First author: Flexman JP
- Journal: The Medical journal of Australia
- Year: 1998
- DOI: 10.5694/j.1326-5377.1998.tb116019.x
- Abstract (paraphrase): Compares RRV and BFV clinical features. Arthritis is more prominent in RRV, rash in BFV. Diagnosis relies on serology, and arthralgia lasts longer after RRV.

**C. PMID 21752915** (PMCID PMC3165765)
- Title: The structure of barmah forest virus as revealed by cryo-electron microscopy at a 6-angstrom resolution has detailed transmembrane protein architecture and interactions.
- First author: Kostyuchenko VA
- Journal: Journal of virology
- Year: 2011
- DOI: 10.1128/jvi.05015-11
- Abstract (paraphrase): A 6 Å cryo-EM structure of BFV shows the transmembrane regions of E1 and E2 and their interactions. The E2 endodomain is proposed as an antiviral drug target.

**D. PMID 10467781**
- Title: Vector competence of Aedes notoscriptus (Diptera: Culicidae) for Barmah Forest virus and of this species and Aedes aegypti (Diptera: Culicidae) for dengue 1-4 viruses in Queensland, Australia.
- First author: Watson TM
- Journal: Journal of medical entomology
- Year: 1999
- DOI: 10.1093/jmedent/36.4.508
- Abstract (paraphrase): Ae. notoscriptus is moderately susceptible to oral BFV infection, with transmission on days 5-12. It is only weakly susceptible to dengue 1-4, so it is likely an efficient urban BFV vector but an unlikely dengue vector.

**E. PMID 2166224**
- Title: Clinical and subclinical Barmah Forest virus infection in Queensland.
- First author: Phillips DA
- Journal: The Medical journal of Australia
- Year: 1990
- DOI: 10.5694/j.1326-5377.1990.tb125304.x
- Abstract (paraphrase): Reports 29 clinical BFV cases from 1988-1989 and evidence of subclinical infection in Queensland. Notes the first BFV isolation from a patient and suggests BFV is often misdiagnosed.

**F. PMID 9288821**
- Title: Genetic stability among temporally and geographically diverse isolates of Barmah Forest virus.
- First author: Poidinger M
- Journal: The American journal of tropical medicine and hygiene
- Year: 1997
- DOI: 10.4269/ajtmh.1997.57.230
- Abstract (paraphrase): Sequencing of a 500-bp E2 region across BFV isolates from over 20 years shows 98-100% homology, with no geographic or temporal divergence. BFV is genetically distinct from other alphaviruses.

**G. PMID 11895031**
- Title: The risk of Ross River and Barmah Forest virus disease in Queensland: implications for New Zealand.
- First author: Kelly-Hope LA
- Journal: Australian and New Zealand journal of public health
- Year: 2002
- DOI: 10.1111/j.1467-842x.2002.tb00274.x
- Abstract (paraphrase): Estimates Queensland RRV and BFV incidence and the number of viraemic travellers who could bring RRV into New Zealand. Recommends surveillance and vector-control preparedness.

**H. PMID 8903150** (PMCID PMC2626822)
- Title: Emergence of Barmah Forest virus in Western Australia.
- First author: Lindsay M
- Journal: Emerging infectious diseases
- Year: 1995
- DOI: 10.3201/eid0101.950104
- Abstract: None. The raw record has no abstractText field, only an affiliation.

## Search 2: "Barmah Forest virus" AND (genotype OR genome OR phylogen*), pageSize 10

hitCount: 335. Verbatim records: 5 of the 10 requested. Record 5 was cut off before its journal, year and abstract.

**1. PMID 42797833** (PMCID PMC13611901)
- Title: The Role of Wildlife and Climate Change in the Emergence of One Health-Related Viral Diseases in Australia.
- First author: Ali MW
- Journal: Viruses
- Year: 2026
- DOI: 10.3390/v18091001
- Abstract (paraphrase): A review of 13 wildlife-associated viruses in Australia, including RRV and BFV. Temperature and rainfall are the main climate drivers, and it calls for climate-informed surveillance.

**2. PMID 42129031**
- Title: Silencing Host Factors with Hairpin RNA for Virus Resistance.
- First author: Rui P
- Journal: Methods in molecular biology (Clifton, N.J.)
- Year: 2026
- DOI: 10.1007/978-1-0716-5300-5_2
- Abstract (paraphrase): A protocol for designing hairpin RNA constructs to silence plant host factors for plant virus resistance. Does not concern Barmah Forest virus, so it is likely a false match on the query terms.

**3. PMID 42714752** (PMCID PMC13558541)
- Title: Arbovirus co-circulation and epidemiological convergence in a changing climate: challenges for surveillance, diagnosis and public health preparedness.
- First author: Ludovici GM
- Journal: Brazilian journal of microbiology
- Year: 2026
- DOI: 10.1007/s42770-026-02083-8
- Abstract (paraphrase): A review of arbovirus co-circulation under climate change, with challenges for diagnosis, surveillance and One Health response. The visible text does not name BFV.

**4. PMID 39411152** (PMCID PMC11477980)
- Title: Independent repeated mutations within the alphaviruses Ross River virus and Barmah Forest virus indicates convergent evolution and past positive selection in ancestral populations despite ongoing purifying selection.
- First author: Pyke AT
- Journal: Virus evolution
- Year: 2024
- DOI: 10.1093/ve/veae080
- Abstract (paraphrase): Analyses 186 RRV and 88 BFV genomes and finds convergent mutations in nsP1 and E3. No strong positive selection was found, and purifying selection continues in both viruses.

**5. PPR1215423**
- Title: Reproductive isolation and structural variation among sympatric lineages of an international mosquito pest
- First author: Paris V
- Journal: Not visible (bioRxiv preprint per the DOI prefix)
- Year: Not visible
- DOI: 10.64898/2026.04.10.717866
- Abstract: Cut off in the raw text. Not BFV-specific from the title, so likely another false match on the query terms.

## Unverified: model summary only (not in the raw JSON)

The model summary listed additional records. I could not confirm them against the raw JSON, so treat them as unverified. Verify before quoting.
- Search 2, records 6-10 (summary only): Zhao C (PMID 41859051, DOI 10.2147/idr.s567134), Pletnev S (PMID 42778504, DOI 10.1080/19420862.2026.2731281), Ernst T (PMID 40609048, DOI 10.1371/journal.pntd.0013181), Piche-Ovares M (PMID 40305379, DOI 10.3201/eid3105.241694), Kim YC (PMID 38932175, DOI 10.3390/v16060882).
- Search 1, records 2-18 by the summary's numbering (summary only): these include Doggett SL (PMID 10593092), Lee E (PMID 9018152), Lindsay MD (PMID 7715489), Naish S (PMIDs 16675420, 22022430, 23690959), Michie A (PMID 32640629) and others. The summary also said record 1 was truncated and hitCount was missing, both of which the raw text contradicts.

## How to get the full abstracts

Run the two URLs yourself, which is outside my reporting limit. For example:

`curl -s '<URL>' | jq -r '.resultList.result[] | [.title, .authorString, .journalInfo.journal.title, .pubYear, .pmid, .doi, .abstractText] | @tsv'`

Replace `<URL>` with each of your two URLs, in quotes. Note that `.abstractText` is absent for PMID 8903150 and may be empty for others.

Pages read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Barmah%20Forest%20virus%22&format=json&resultType=core&pageSize=25&sort=CITED%20desc (HTTP 200, partially read)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%20virus%22%20AND%20(genotype%20OR%20genome%20OR%20phylogen*)&format=json&resultType=core&pageSize=10 (HTTP 200, partially read)

Both requests succeeded, so neither URL failed.

Page 4 timed out, which the rules allow one retry for. Pages 2 and 3 are not retried: page 3 returned a 403, and page 2 came back as raw PDF bytes.

Six URLs fetched, all returned HTTP 200 as JSON. Item 1 was truncated, so part of it rests on a model-extracted summary, flagged below.

**1. Query AUTH:"Michie A" AND "Barmah Forest" (pageSize 10)**
hitCount is 6. Five records appear in the verbatim text; the sixth comes only from the summary.

- **1a. Skinner EB et al., review**
  - Title: "Ross River virus transmission, infection, and disease: two and a half decades of research progress-an updated cross-disciplinary review."
  - First author: Skinner EB. Journal: Clinical Microbiology Reviews, 2026 (vol 39, issue 3).
  - PMID 42240370. PMCID PMC13560745. DOI 10.1128/cmr.00099-25.
  - Findings (abstract has few numbers):
    - "causes the most mosquito-borne disease notifications in Australia"
    - "reflected in thousands of notifications each year"
    - "This review synthesizes two decades of cross-disciplinary investigations"
    - Paraphrase: the review consolidates RRV research across disciplines to explain transmission and disease outcomes.

- **1b. Pyke AT et al., Virus Evolution 2024**
  - Title: "Independent repeated mutations within the alphaviruses Ross River virus and Barmah Forest virus indicates convergent evolution and past positive selection in ancestral populations despite ongoing purifying selection."
  - First author: Pyke AT. Journal: Virus Evolution, 2024 (vol 10, issue 1).
  - PMID 39411152. PMCID PMC11477980. DOI 10.1093/ve/veae080.
  - Findings:
    - "Analysis of 186 RRV and 88 BFV genomes"
    - "RRV site 59 and BFV site 57" (convergent E3 mutations)
    - "selection pressure analyses did not reveal any RRV or BFV amino acid sites under strong positive selection"
    - "this largely supports continued purifying selection in RRV and BFV populations"

- **1c. Ernst T, Michie A et al., PLoS Neglected Tropical Diseases 2025**
  - Title: "Genetic diversity of Murray Valley encephalitis virus 1951-2020 identified via phylogenetic and evolutionary analyses."
  - First author: Ernst T. Journal: PLoS Neglected Tropical Diseases, 2025 (vol 19, issue 7).
  - PMID 40609048. PMCID PMC12240298. DOI 10.1371/journal.pntd.0013181.
  - Findings:
    - "We sequenced whole genomes of 70 MVEV sampled over 51 years"
    - "We confirm MVEV is enzootic in northern WA"
    - "WA MVEV likely seeded an MVE outbreak in Victoria in 1974"
    - "transmission occurring more frequently and across a wider geographical area than previously recognised"

- **1d. Michie A et al., Viruses 2023**
  - Title: "Genomic Analysis of Sindbis Virus Reveals Uncharacterized Diversity within the Australasian Region, and Support for Revised SINV Taxonomy."
  - First author: Michie A. Journal: Viruses, 2023 (vol 16, issue 1, article 7).
  - PMID 38275942. PMCID PMC10820390. DOI 10.3390/v16010007.
  - Findings:
    - "whole genome sequencing of 66 SINV isolates sampled between 1960 and 2014"
    - "up to 26.83% and 14.55%" (nucleotide and amino acid divergence, G1 vs G2/G3)
    - "24.7% and 12.61%" (divergence for G6)
    - "We propose G2 and G3 are collectively a single distinct alphavirus species that we name Argyle virus"

- **1e. Michie A et al., Viruses 2020 (abstract not verified)**
  - Title (verbatim): "Phylogenetic and Timescale Analysis of Barmah Forest Virus as Inferred from Genome Sequence Analysis."
  - First author: Michie A (verbatim). PMID 32640629, PMCID PMC7412159, DOI 10.3390/v12070732 (all verbatim).
  - Journal and year (Viruses, 2020, vol 12 issue 7) come from the summary only. The verbatim text cut off before the journal and abstract fields.
  - Findings: none verbatim. The summary describes three BFV genotypes (G1-3) and faster, higher-titre RRV replication in vitro. Its quoted fragment "Three distinct BFV genotypes were characterised (G1-3)" is not verified.

- **1f. Record 6, summary only (unverified)**
  - The summary gives title "Genome Sequence Analysis of First Ross River Virus Isolate from Papua New Guinea Indicates Long-Term, Local Evolution.", Michie A, Viruses 2021, PMID 33804215, PMCID PMC8000771, DOI 10.3390/v13030482.
  - The summary's other fragment, "RRV has evolved locally within PNG, independent of Australian lineages", is also unverified.
  - The summary also gives "Neville PJ" as the first author of the Barmah Forest record in 1e. That contradicts the verbatim text, which shows Michie A, so the summary is unreliable on author fields.

**2. AUTH:"Madzokere" AND seroprevalence (pageSize 5)**
hitCount is 1.
- Title: "Human Seroprevalence for Dengue, Ross River, and Barmah Forest viruses in Australia and the Pacific: A systematic review spanning seven decades."
- First author: Madzokere ET. Journal: PLoS Neglected Tropical Diseases, 2022 (vol 16, issue 4).
- PMID 35486651. PMCID PMC9094520. DOI 10.1371/journal.pntd.0010314.
- Findings:
  - "A total of 41 papers, reporting 78 serosurveys of DENV, RRV and BFV including 62,327 samples"
  - "DENV 0.0% - 95.6%, RRV 0.0% - 100.0%, and BFV 0.3% - 12.5%"
  - "clinically targeted sampling reporting the highest seroprevalence across all three viruses"
  - "Greater consideration should be given to the interpretation of seroprevalence in studies"

**3. EXT_ID:2166224**
- Title: "Clinical and subclinical Barmah Forest virus infection in Queensland."
- First author: Phillips DA. Authors: Phillips DA, Murray JR, Aaskov JG, Wiemers MA.
- Journal: Medical Journal of Australia, 1990 (vol 152, issue 9, pp 463-466).
- PMID 2166224. No PMCID (not in PMC). DOI 10.5694/j.1326-5377.1990.tb125304.x.
- Findings:
  - "This report describes 29 cases of clinical Barmah Forest virus infection"
  - "(0.23% of the population per annum)" (subclinical infection, Queensland)
  - "Barmah Forest virus infections may not be diagnosed correctly in many instances" (the abstract's wording is "may not be diagnosed correctly in many instances", with the subject as "Barmah Forest virus infections")
  - Paraphrase: the abstract also reports the first isolation of the virus from a patient.

**4. EXT_ID:9734514**
- Title: "A comparison of the diseases caused by Ross River virus and Barmah Forest virus."
- First author: Flexman JP. Authors: Flexman JP, Smith DW, Mackenzie JS, Fraser JR, Bass SP, Hueston L, Lindsay MD, Cunningham AL.
- Journal: Medical Journal of Australia, 1998 (vol 169, issue 3, pp 159-163). Article type: review.
- PMID 9734514. No PMCID. DOI 10.5694/j.1326-5377.1998.tb116019.x.
- Findings:
  - "Arthritis is more common and more prominent in RRV disease"
  - "Arthralgia, myalgia and lethargy may continue for at least six months in up to half of patients with RRV"
  - "but in only about 10% of patients with BFV"
  - "a definite diagnosis of recent infection requires the demonstration of rising titres of IgG"

**5. EXT_ID:18279007**
- Title: "Ross River virus and Barmah Forest virus infections: a review of history, ecology, and predictive models, with implications for tropical northern Australia."
- First author: Jacups SP. Authors: Jacups SP, Whelan PI, Currie BJ.
- Journal: Vector Borne and Zoonotic Diseases, 2008 (vol 8, issue 2, pp 283-297).
- PMID 18279007. No PMCID. DOI 10.1089/vbz.2007.0152.
- Findings:
  - "with an average of 4,800 national notifications annually" (RRV)
  - "the 2005-2006 summer marked the largest BFV epidemic on record in Australia, with 1,895 notifications"
  - "Only one model has been developed for predicting BFV infections using climate and tide variables"
  - "the exacerbation of current greenhouse conditions will result in longer periods of high mosquito activity"

**6. EXT_ID:21752915**
- Title: "The structure of barmah forest virus as revealed by cryo-electron microscopy at a 6-angstrom resolution has detailed transmembrane protein architecture and interactions."
- First author: Kostyuchenko VA. Authors: Kostyuchenko VA, Jakana J, Liu X, Haddow AD, Aung M, Weaver SC, Chiu W, Lok SM.
- Journal: Journal of Virology, 2011 (vol 85, issue 18, pp 9327-9333).
- PMID 21752915. PMCID PMC3165765. DOI 10.1128/jvi.05015-11.
- Findings:
  - "The C-terminal end of the E2 transmembrane helix binds to the capsid protein"
  - "the endodomain plays an important role in recruiting other E1-E2 spikes to the budding site during virus assembly"
  - "The E2 endodomain may thus serve as a target for antiviral drug design"
  - The abstract reports a 6-Å-resolution cryo-EM structure, with no other numerical results.

Final URLs read: the six Europe PMC REST search URLs listed in the request.

Of the 27 records across the three queries, three are clearly about Barmah Forest virus (BFV) in a substantive way, and one more is a multi-virus study that reports BFV results. The other records are general alphavirus or arbovirus papers that name BFV only in passing or not at all.

**Coverage caveat:** For queries 1 and 2, the fetched pages were cut after about 40,000 characters, and the rest was a model-extracted summary rather than verbatim JSON. Records seen only in that summary are not verified, so I have not reported them in detail.

## Relevant records

**A. Kizu J et al., "Potential high arbovirus exposure in INDOPACOM during U.S. service member deployment or exercises in Papua New Guinea." (Query 3)**
- Journal: MSMR, 2025 (vol. 32, issue 8, pp. 9-17)
- PMID 40911282 | PMCID PMC12453116 | DOI: none listed in the record
- Findings: a 2023 neutralizing-antibody seroprevalence study in 185 Papua New Guinea military personnel. BFV seropositivity was low, one of the lowest among the 11 viruses tested.
- Quoted fragments:
  - "anti-Barmah Forest virus (BFV), 10.8% (n=20)"
  - "anti-Ross River virus (RRV), 44.3% (n=82)" (comparison)
  - "Sero-prevalence to Barmah Forest and West Nile viruses was less common."
  - "anti-Zika virus (ZIKV), 87% (n=161)" (comparison)

**B. Viennet E et al., "Arbovirus Transmission in Australia from 2002 to 2017." (Query 3)**
- Journal: Biology (Basel), 2024 (vol. 13, issue 7, p. 524)
- PMID 39056717 | PMCID PMC11273437 | DOI 10.3390/biology13070524
- Findings: an ecological analysis of eight arboviruses, including BFV, in Australia. It links incidence and blood donation numbers to weather and to space-time clusters.
- Quoted fragments:
  - "Blood donation number was significantly associated with the incidence rate of all viruses"
  - "Key predictors were average rainfall, minimum temperature, daily temperature variation, and relative humidity."
  - Paraphrase: the study covers eight viruses from 2002 to 2017 and is framed around transfusion-transmitted infection risk.

**C. Goh B et al., "Identification of visible and near-infrared signature peaks for arboviruses and Plasmodium falciparum." (Query 3)**
- Journal: PLoS One, 2025 (vol. 20, issue 4, e0321362)
- PMID 40244986 | PMCID PMC12005544 | DOI 10.1371/journal.pone.0321362
- Findings: a laboratory proof-of-concept that uses near-infrared spectroscopy and neural networks on laboratory strains of BFV, DENV, RRV, Sindbis and P. falciparum. It identifies BFV-specific absorption peaks. The sample sizes are small, and this is not a field study.
- Quoted fragments:
  - "Signature peaks for BFV were identified within the visible region at 410, 430, 562 and 588 nm"
  - "sensitivity ... was 90% (n=20) for Barmah Forest virus, 100% (n=10) for Ross River virus"
  - "predict media as not-infected was 100% (n=10)"
  - Paraphrase: the authors call the spectral signatures potential diagnostic biomarkers. This is preliminary.

**D. Johnson BJ et al., "An All-in-One Metabarcoding Approach to Mosquito and Arbovirus Xenosurveillance." (Query 3; borderline, reported because BFV is a named result)**
- Journal: Molecular Ecology Resources, 2025 (vol. 25, issue 8, e70022)
- PMID 40755398 | PMCID PMC12550475 | DOI 10.1111/1755-0998.70022
- Findings: a metabarcoding method tested on 110 bulk field mosquito collections. It detected arboviruses and identified 18 vertebrate host species.
- Quoted fragments:
  - "a large set (n = 110) of bulk field collections"
  - "identified a diverse vertebrate host community (18 species)"
  - "demonstrating a similar sensitivity and specificity in detecting Ross River virus and Barmah Forest virus"

## Records not reported in detail

- **Balea R et al. (PMID 40938967, PMCID PMC12448957):** a chikungunya diagnostic. It does not mention BFV in its abstract, so I excluded it.
- **Suhrbier A et al., "Arthritogenic alphaviruses--an overview" (PMID 22565316):** BFV appears only in a list of six viruses. Excluded as not BFV-focused.
- **Query 1 and 2 general reviews and papers, verbatim (Strauss 1994, PMID 7968923; Woolhouse 2005, PMID 16485468; Lloyd-Smith 2009, PMID 19965751; Githeko 2000, PMID 11019462; van den Hurk 2012, PMID 23133693; Mayer 2017, PMID 27876643; Couderc 2008, PMID 18282093; Naccache 2014, PMID 24899342):** none is about BFV in the abstract. Excluded.
- **Query 1 and 2 records seen only in the model summary (Harley 2001, PMID 11585790; Sissoko 2009, PMID 19274071; Powers 2001, PMID 11581380; Solignat 2009, PMID 19732931; Bartholomeeusen 2023, PMID 37024497):** these concern Ross River, chikungunya or alphavirus phylogeny, not BFV. I did not verify their metadata against the JSON, so I have not reported them.

## Source URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20(incidence%20OR%20notification*%20OR%20epidemiolog*)&format=json&resultType=core&pageSize=12&sort=CITED%20desc (hitCount 426; partly verbatim, partly summary)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20(serolog*%20OR%20%22false%20positive%22%20OR%20IgM)&format=json&resultType=core&pageSize=10&sort=CITED%20desc (hitCount 341; partly verbatim, partly summary)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20(blood%20donor*%20OR%20transfusion)&format=json&resultType=core&pageSize=5 (hitCount 367; fully verbatim)

The hit counts (341 to 426) and the number of loosely related records suggest that Europe PMC is matching BFV terms in full text, so most hits are not about BFV.

## Report on the four Barmah Forest virus pages

Only page 1 yielded usable content. Page 2 returned raw PDF bytes, page 3 was refused with a 403, and page 4 timed out twice.

### 1. Victorian outbreak report, CDI 2002 (fetched, usable)
URL read: https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-pubs-cdi-2002-cdi2604-htm-cdi2604v.htm
Note: the page came from a non-preapproved source, so quotes are kept short and paraphrased where longer.

- **Citation:** Passmore J, O'Grady KA, Moran R, Wishart E. "An outbreak of Barmah Forest virus disease in Victoria." *Communicable Diseases Intelligence* Volume 26, No 4, December 2002. Cited as Commun Dis Intell 2002;26:600-604. Authors are from the Communicable Diseases Section, Department of Human Services, Melbourne, and the Victorian Institute of Animal Science, Department of Natural Resources and Environment.
- **Abstract, outbreak size:** "47 cases of laboratory-confirmed Barmah Forest virus disease ... that occurred in Victoria between January and May 2002." Interview response rate was 85 per cent (40/47).
- **Case definition (Methods):** "'Isolation of BF from clinical material; or detection of BF by nucleic acid amplification; or a significant rise in IgG to BF; or detection of BF-specific IgM'". Laboratory confirmation was therefore the basis; no separate probable or suspected categories are given.
- **Laboratory:** The first 7 patients' sera were retested at the Victorian Infectious Diseases Reference Laboratory. Both laboratories used the same method, PanBio ELISA, and agreed. Other notifications were not retested and were counted as confirmed.
- **Case numbers and demographics:** "Forty-seven cases of BF disease were notified ... between 8 January and 1 May 2002." "Cases consisted of 23 males and 24 females. Ages ranged from 17 to 74 years, with 51 per cent of cases aged between 20 and 49 years. One case was hospitalised."
- **Geography:** 38 of 47 lived in Gippsland, 34 of them in East Gippsland Shire. Four lived elsewhere in Victoria but visited Gippsland. Five had no Gippsland link.
- **Symptom frequency table (Table 1, n=40 interviewed):**

| Symptom | Number | % |
|---|---|---|
| Arthralgia | 38 | 95.0 |
| Lethargy | 36 | 90.0 |
| Rash | 29 | 72.5 |
| Headaches | 25 | 62.5 |
| Myalgia | 21 | 52.5 |
| Fever | 21 | 52.5 |
| Chills | 17 | 42.5 |

  The text calls the rash "maculopapular rash" in the abstract; the table says "Rash".
- **Prevention and exposure:** "A minority of cases (32.5% n=13) reported that they did use mosquito repellent regularly, with the remainder (67.5%, n=27) reporting no use, or occasional use." Outdoor activity (at least weekly): gardening 75.0% (30/40), bushwalking 30.0% (12), golf 25.0% (10), camping 20.0% (8), fishing 17.5% (7).
- **Comparison with Ross River virus:** 21 RR notifications in Victoria for the same period (8 from Gippsland), against 326 in the same period of 2001. This was the first time since data collection began that BF notifications outnumbered RR notifications in Victoria.
- **Vectors:** The main vector in Gippsland is *Ochlerotatus camptorhynchus*. Its 2001/2002 trap count was "1.4 fold greater than the 1991 to 2002 standardised trapping average", and it made up 88 per cent of mosquitoes trapped that season. Inland sites were dominated by *Culex annulirostris*, which was below average in Mildura Shire. The Discussion says "*Oc. camptorhynchus* is a vector for both BF and RR" and notes that *Oc. vigilax* was linked to BF-only outbreaks in New South Wales.
- **Climate:** "Gippsland received 1,046 mm of rainfall, with the average for these months being 746.75 mm, an increase of 40 per cent" (October 2001 to March 2002).
- **Reservoir hosts:** The Discussion states "Relatively little is known about BF disease and its animal reservoirs." No specific reservoir species are named.
- **Treatment:** Not discussed. Management is limited to "reducing vector mosquito populations and educating the public on preventing exposure."
- **Incubation period and clinical course:** Not stated.

### 2. NSW Health control guideline PDF (failed to read)
URL: https://www.health.nsw.gov.au/Infectious/controlguideline/Documents/barmah-forest-virus.pdf
The server returned HTTP 200 as application/pdf (about 148,788 characters). The fetch tool saved the file locally, but the page text was not extracted. Only compressed binary streams came back, so I cannot report the case definition, laboratory criteria, incubation period, clinical description or public health actions from this page. The harness has the saved file. Retrying would not help without a text extraction step.

### 3. Queensland control guideline (failed, permanent)
URL: https://www.health.qld.gov.au/cdcg/index/barmah-forest-virus
The server returned HTTP 403 Forbidden. The response body was not retrieved, so none of the requested content (notification criteria, clinical features, laboratory testing, management) is available. Resending this URL would fail the same way.

### 4. Australian Government health.gov.au page (failed, timeout)
URL: https://www.health.gov.au/diseases/barmah-forest-virus-infection
Two attempts each timed out after 60 seconds. The first was the original fetch and the second a single retry. The page's disease description, symptoms, treatment, prevention and case numbers are therefore not available. A later attempt may succeed, since timeouts can be transient.

### Summary of gaps
- Incubation period, case definitions for pages 2 and 3, and the NSW and Queensland clinical descriptions and management advice are not available.
- Page 1 gives the 2002 Victorian outbreak data in detail and is the only source with verified numbers in this report.

The NSW guideline downloaded as a PDF — reading it locally now.

Six URLs were fetched; all returned HTTP 200 JSON. Barmah Forest virus (BFV) is the main subject of only a few records. Several are about Ross River virus (RRV), Murray Valley encephalitis virus (MVEV), or general arbovirus or wildlife topics, and some mention BFV only in passing.

**Flags: records not actually about BFV**
- 41785167 (URL 2): RRV case report in an Army member.
- 31538560 (URL 2): RRV epidemic polyarthritis outbreaks.
- 40609048 (URLs 3 and 5/6): MVEV genetic diversity. Matched the query but is not about BFV.
- 37748766 (URL 3): PNG Defence Force health survey (malaria, TB, filariasis). No BFV in the abstract.
- 42797833 (URLs 5 and 6): wildlife and climate review covering 13 viruses; BFV is one of six named.
- 39056717 (URLs 5 and 6): eight arboviruses, 2002-2017; BFV is one of several.
- 33572234 (URL 4): review of mosquito-borne viruses in Australia; BFV is one of several.
- 33847834 (URL 3): review of persistent joint pain after alphavirus infection; BFV is one of six named.
- 27402516 (URL 2): multi-arbovirus field PCR; BFV is one of three targets.
- 39174038 and 40083136 (URL 6): no BFV in the abstract. Likely matched only in full text.
- 39678352 (URL 5): multi-arbovirus xenosurveillance; BFV is one of several viruses.
- Two URL 6 records (41859051 and a Research Square preprint) appear only in a model-written summary. They are a chikungunya review and a Culex blood-meal spectroscopy preprint, and are likely not BFV. I could not verify them.

**URL 1** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32640629&format=json&resultType=core), hitCount 1
- **Title:** Phylogenetic and Timescale Analysis of Barmah Forest Virus as Inferred from Genome Sequence Analysis.
- **First author:** Michie A. **Journal:** Viruses, 2020 (vol 12, issue 7). **PMID:** 32640629. **PMCID:** PMC7412159. **DOI:** 10.3390/v12070732. BFV-focused.
- **Findings:** Genome-scale phylogeny of BFV with 34 taxa, sampled over 44 years.
  - "Thirty novel genome sequences were derived for this study"
  - "Three distinct BFV genotypes were characterised (G1-3)"
  - "during the first reported disease outbreaks in the state's history"
  - "the BFV population appeared more stable with less frequent emergence of novel lineages"
  - "RRV replicates at a significantly faster rate and to a higher, more persistent titre compared with BFV"

**URL 2** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20%22military%20training%22&format=json&resultType=core&pageSize=5), hitCount 6, 5 returned

1. **33219791.** "Circulation of 2 Barmah Forest Virus Lineages in Military Training Areas, Australia." Liu W. Emerg Infect Dis, 2020 (26(12):3061-3065). PMCID PMC7706964. DOI 10.3201/eid2612.191747. BFV-focused.
   - "During 2017-2018, Barmah Forest virus was recovered from mosquitoes trapped in military training areas"
   - "from a soldier infected at 1 of these areas"
   - "suggest that 2 lineages are circulating in eastern Australia"

2. **31647704.** "Discovery of Cocirculating Ross River Virus and Barmah Forest Virus At Wide Bay Military Training Area, Northeastern Australia." Kizu J. J Am Mosq Control Assoc, 2019 (35(3):220-223). No PMCID. DOI 10.2987/19-6821.1. Covers both RRV and BFV.
   - "Of the 5,540 female mosquitoes collected, 3,702 were screened"
   - "were positive for BFV"
   - "This is the 1st time that both RRV and BFV have been detected in a military training area."

3. **27402516.** "Deployable Molecular Detection of Arboviruses in the Australian Outback." Inglis TJ. Am J Trop Med Hyg, 2016 (95(3):633-638). PMCID PMC5014271. DOI 10.4269/ajtmh.15-0878. Partly relevant: BFV is one of several targets.
   - "We deployed a portable molecular biology laboratory for remote field detection of endemic arboviruses"
   - "detected BFV, MVEV, and RRV RNA by polymerase chain reaction (PCR) assays"
   - "provides a concept of operations for future remote area arbovirus surveillance"

4. **31538560.** RRV, flagged (see above). Liu W. Emerg Infect Dis, 2019 (25(10):1793-1801). PMCID PMC6759257. DOI 10.3201/eid2510.181610.
   - "(28/28 in 2016 and 25/31 in 2017)"
   - "segregated the RRV isolates obtained in 2016 and 2017 outbreaks into 2 distinct sublineages"
   - "some of the infections involved human-mosquito-human transmission without any intermediate host"

5. **41785167.** "An atypical Ross River virus infection in an Australian Army service member." Graham M. MSMR, 2026 (33(1):22-25). PMCID PMC13016959. No PMID or DOI in the record. The record has no abstract, so no quotes are possible. Flagged as RRV.

**URL 3** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20%22Papua%20New%20Guinea%22%20AND%20child&format=json&resultType=core&pageSize=5), hitCount 15, 5 returned

1. **40609048.** Flagged MVEV record. "Genetic diversity of Murray Valley encephalitis virus 1951-2020 identified via phylogenetic and evolutionary analyses." Ernst T. PLoS Negl Trop Dis, 2025 (19(7):e0013181). PMCID PMC12240298. DOI 10.1371/journal.pntd.0013181.
   - "We sequenced whole genomes of 70 MVEV sampled over 51 years, 1969-2020"
   - "Genotype 1 (G1) demonstrated greatest intra-genotype diversity"
   - "We confirm MVEV is enzootic in northern WA"

2. **37748766.** Flagged, no BFV. "A Health Survey Revealing Prevalence of Vector-Borne Diseases and Tuberculosis in Papua New Guinea Defence Force Personnel and Families." McCallum F. Am J Trop Med Hyg, 2023 (109(5):1086-1094). PMCID PMC10622466. DOI 10.4269/ajtmh.23-0341.
   - "malaria prevalence as 0.4% Plasmodium falciparum and 3.1% Plasmodium vivax among DF"
   - "Anemia was present in 6.5% of DF and 47.3% of family members"
   - "none tested positive for tuberculosis or for lymphatic filariasis antigen"

3. **31742504.** "Divergent Barmah Forest Virus from Papua New Guinea." Caly L. Emerg Infect Dis, 2019 (25(12):2266-2269). PMCID PMC6874237. DOI 10.3201/eid2512.191070. Relevant (BFV, PNG, child).
   - "We report a case of Barmah Forest virus infection in a child from Central Province, Papua New Guinea"
   - "Genomic characterization of the virus showed divergent origin compared with viruses previously detected"
   - "supporting the hypothesis that the range of Barmah Forest virus extends beyond Australia"

4. **38953633.** "Exploring Barmah Forest virus pathogenesis: molecular tools to investigate non-structural protein 3 nuclear localization and viral genomic determinants of replication." Omler A. mBio, 2024 (15(8):e0099324). PMCID PMC11323547. DOI 10.1128/mbio.00993-24. BFV-focused. The abstract does not mention PNG or children, so the query match is probably from full text.
   - "Here we describe the construction of an infectious BFV cDNA clone based on Genbank sequence"
   - "A point mutation abolishing nsP3 nuclear localization attenuated BFV replication"
   - "reduced virus replication in mice but did not significantly affect disease"

5. **33847834.** Flagged, general review. "Persistent Joint Pain Following Arthropod Virus Infections." Suchowiecki K. Curr Rheumatol Rep, 2021 (23(4):26). PMCID PMC8042844. DOI 10.1007/s11926-021-00987-y.
   - "Persistent joint pain is a common manifestation of arthropod-borne viral infections"
   - "Alphaviruses, including Chikungunya, O'nyong'nyong, Sindbis, Barmah Forest, Ross River, and Mayaro viruses"
   - "associated with acute and/or chronic rheumatic symptoms"

**URL 4** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33572234&format=json&resultType=core), hitCount 1
- **Title:** Mosquito-Borne Viruses and Non-Human Vertebrates in Australia: A Review. Flagged as a multi-virus review.
- **First author:** Ong OTW. **Journal:** Viruses, 2021 (13(2):265). **PMID:** 33572234. **PMCID:** PMC7915788. **DOI:** 10.3390/v13020265.
- **Findings:** Reviews Ross River, Barmah Forest, and Murray Valley viruses in wildlife, livestock, and companion animals.
  - "endemic mosquito-borne viruses, such as Ross River virus, Barmah Forest virus"
  - "Australia is highly susceptible to foreign mosquito species becoming established"
  - "can impact wildlife, livestock, and companion animals"
  - "highlight the importance of including non-human vertebrates in the assessment of future disease outbreaks"

**URL 5** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%22%20AND%20(%22Western%20Australia%22)%20AND%20emergence&format=json&resultType=core&pageSize=5), hitCount 46, 5 returned. The fetch was truncated; the last record's abstract came from a model summary and I could not verify it.

1. **42797833.** Flagged multi-virus review. "The Role of Wildlife and Climate Change in the Emergence of One Health-Related Viral Diseases in Australia." Ali MW. Viruses, 2026 (18(9):1001). PMCID PMC13611901. DOI 10.3390/v18091001.
   - "Thirteen major wildlife-associated viruses of One Health importance were identified"
   - "Temperature and rainfall were the principal climatic drivers influencing the transmission of"
   - "Strengthening climate-informed surveillance that integrates wildlife, vectors, genomics"

2. **39411152.** "Independent repeated mutations within the alphaviruses Ross River virus and Barmah Forest virus indicates convergent evolution and past positive selection in ancestral populations despite ongoing purifying selection." Pyke AT. Virus Evolution, 2024 (10(1):veae080). PMCID PMC11477980. DOI 10.1093/ve/veae080. Shared RRV/BFV focus. PMID not in the fetched record.
   - "Analysis of 186 RRV and 88 BFV genomes demonstrated their viral evolution trajectories"
   - "did not reveal any RRV or BFV amino acid sites under strong positive selection"
   - "largely supports continued purifying selection in RRV and BFV populations"

3. **40609048.** Flagged MVEV record (see URL 3, item 1).

4. **39056717.** Flagged multi-virus record. "Arbovirus Transmission in Australia from 2002 to 2017." Viennet E. Biology (Basel), 2024 (13(7):524). PMCID PMC11273437. DOI 10.3390/biology13070524.
   - "Using data from the Australian Department of Health on eight arboviruses from 2002 to 2017"
   - "Key predictors were average rainfall, minimum temperature, daily temperature variation, and relative humidity."
   - "Blood donation number was significantly associated with the incidence rate of all viruses"

5. **39678352.** Flagged multi-arbovirus record. "Long-term co-circulation of multiple arboviruses in southeast Australia revealed by xeno-monitoring and viral whole-genome sequencing." First author Vieira CJSP. PMID 39678352. PMCID PMC11646120. DOI 10.1093/ve/veae103. Journal and year (Virus Evolution, 2024) come only from the model summary. No verbatim abstract was available, so the findings below are paraphrased from that summary: about 54,670 mosquitoes from Brisbane parks, 18 BFV, RRV, Sindbis-like, and Stratford virus genomes recovered.

**URL 6** (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Barmah%20Forest%20virus%22%20AND%20(possum%20OR%20macropod%20OR%20horse*%20OR%20wildlife)&format=json&resultType=core&pageSize=8), hitCount 176. The fetch was truncated; the summary covers the rest. None of the returned abstracts mention possums, macropods, or horses specifically. Four records repeat URL 5 (Ali, Pyke, Ernst, Viennet).

New records from the verbatim section:

1. **40755398.** "An All-in-One Metabarcoding Approach to Mosquito and Arbovirus Xenosurveillance." Johnson BJ. Mol Ecol Resour, 2025 (25(8):e70022). PMCID PMC12550475. DOI 10.1111/1755-0998.70022. Partly relevant: BFV is one of several viruses detected.
   - "enabling parallel identification of mosquito vectors, circulating arboviruses, and vertebrate hosts"
   - "identified a diverse vertebrate host community (18 species)"
   - "similar sensitivity and specificity in detecting Ross River virus and Barmah Forest virus"

2. **39174038.** Flagged: no BFV in the abstract. "Mosquitoes as Vectors of Mycobacterium ulcerans Based on Analysis of Notifications of Alphavirus Infection and Buruli Ulcer, Victoria, Australia." Buultjens AH. Emerg Infect Dis, 2024 (30(9):1918-1921). PMCID PMC11346997. DOI 10.3201/eid3009.231073.
   - "we show close alignment between alphavirus and Buruli ulcer seasons"
   - "supporting the hypothesis of mosquito transmission of M. ulcerans"

3. **40083136.** Flagged: no BFV in the abstract. "Prolonged Fever in Children: An Inpatient Diagnostic Framework for Infections in Australia." Rupasinghe H. J Paediatr Child Health, 2025 (61(4):532-539). PMCID PMC12003944. DOI 10.1111/jpc.70027.
   - "a diagnostic approach for infections specifically designed for the Australian child admitted to hospital"
   - "none have been tailored to the Australian inpatient setting"
   - "Previous recommendations for diagnostic work-up have provided valuable insights"

4. **40244986.** "Identification of visible and near-infrared signature peaks for arboviruses and Plasmodium falciparum." Goh B. PLoS One, 2025 (20(4):e0321362). PMCID PMC12005544. DOI 10.1371/journal.pone.0321362. Partly relevant: BFV is one of several viruses studied, but it has BFV-specific results.
   - "Signature peaks for BFV were identified within the visible region at 410, 430, 562 and 588 nm"
   - "was 90% (n=20) for Barmah Forest virus"
   - "potential biomarkers for diagnosis of arboviruses and malaria"

**Summary-only records in URL 6 (unverified)**
- 41859051 (PMCID PMC12998554, DOI 10.2147/idr.s567134): "Chikungunya Virus in 2025" narrative review, Zhao C, Infect Drug Resist, 2026. Likely not BFV.
- A Research Square preprint (DOI 10.21203/rs.3.rs-9969287/v1): Culex blood-meal host identification by mid-infrared spectroscopy, Johnston ES, 2026. Likely not BFV.

The summary's record count (two extra records beyond the eight verbatim ones) does not reconcile cleanly with pageSize=8, so treat these two as unverified.

**Not fetched:** the nextPageUrl for each query, which would return more hits (URL 2: 6 hits; URL 3: 15; URL 5: 46; URL 6: 176).

**Interpretation note:** MONDO:0000343 (Barmah Forest virus disease) is an infectious disease caused by Barmah Forest virus (BFV), an arthropod‑borne alphavirus. **There is no causal human gene**, no OMIM entry, and no Mendelian inheritance; the template fields for causal genes, pathogenic variants, inheritance pattern, penetrance, carrier frequency and genetic testing are **not applicable**, and I say so explicitly in each section rather than substituting unrelated material. Where the template asks for molecular/genetic detail, I report the *viral* genome and proteins, which is the analogous content for an infectious MONDO class. Sections where retrieval in this session was thin are flagged as such in place of recalled content.

---

# Barmah Forest Virus Disease (MONDO:0000343) — Disease Characteristics Report

---

## 1. Disease Information

### Overview

Barmah Forest virus disease is an acute, usually self‑limiting febrile arthralgic illness caused by infection with Barmah Forest virus (BFV), a mosquito‑transmitted alphavirus endemic to Australia. The NSW Health Communicable Diseases Protocol (v1.1, 1 January 2016) describes the agent and transmission directly: "Barmah Forest virus is one of the arboviruses (arthropod borne viruses) known to be pathogenic for humans. The Barmah Forest virus is a member of the genus *Alphavirus*, in the family *Togaviridae* (Ross River virus, Sindbis and chikungunya are also *alphaviruses*)" and "The Barmah Forest virus is transmitted by the bite of an infected mosquito. There is no evidence of direct person‑to‑person spread. Humans are infectious to mosquitoes for the first few days after the onset of illness" ([NSW Health Barmah Forest Virus control guideline, PDF](https://www.health.nsw.gov.au/Infectious/controlguideline/Documents/barmah-forest-virus.pdf), read in full in this session).

Clinically, the syndrome is dominated by polyarthralgia, rash and fatigue and is **not reliably distinguishable from Ross River virus (RRV) disease on clinical grounds alone** (Flexman JP et al., *Med J Aust* 1998;169(3):159–163, PMID **9734514**, DOI 10.5694/j.1326-5377.1998.tb116019.x). BFV is the second most common cause of human arboviral disease in Australia after RRV, with "≈15,000 laboratory-confirmed cases over the last decade" ([Emerg Infect Dis 2020;26(12), DOI 10.3201/eid2612.191747](https://wwwnc.cdc.gov/eid/article/26/12/19-1747)).

### Key identifiers

| Resource | Identifier | Notes |
|---|---|---|
| **Mondo** | **MONDO:0000343** | Label: "Barmah forest virus disease". Definition: *"A disease caused by infection with Barmah Forest virus."* Subsets: `gard_rare`, `rare`. `has_children: false`. (EBI OLS4 API, retrieved this session) |
| **Disease Ontology** | **DOID:0050517** | MONDO xref, scope `MONDO:equivalentTo`; also asserted as `has exact match` |
| **GARD** | **GARD:0027521** | MONDO xref (`MONDO:GARD`) |
| **MalaCards** | `malacards.org/card/barmah_forest_virus_disease` | listed as MONDO "curated content resource" |
| **NCBI Taxonomy (pathogen)** | **NCBITaxon:11020** — *Barmah Forest virus* | genus *Alphavirus*, family *Togaviridae*, order Martellivirales; ICTV species now rendered *Alphavirus barmah*; RefSeq assembly GCF_000847585.1 ([NCBI Taxonomy](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=11020); [JBrowse taxonomy 11020](https://genomes.jbrowse.org/taxonomy/11020)) |
| **ICD-10 / ICD-10-CM** | **A92.8** "Other specified mosquito-borne viral fevers" | *No ICD-10 xref exists in the MONDO record itself.* The mapping comes from a SNOMED CT→ICD-10 map that states "ALWAYS A92.8" for Barmah Forest virus infection ([Nictiz terminology server, SNOMED concept 400060000](https://terminologie.nictiz.nl/terminology/snomed/viewConcept/400060000)); "Barmah Forest disease" appears among clinical terms indexed to A92.8 ([icdlist.com A92.8](https://icdlist.com/icd-10/A928)) |
| **SNOMED CT** | **400060000** (Barmah Forest virus infection) | from the Nictiz map record above |
| **ICD-11** | **1D4Y** "Other specified arthropod-borne viral fevers" (probable) | third-party index lists "Barmah Forest virus fever" as a synonym under 1D4Y ([findacode ICD-11 1D4Y](https://www.findacode.com/icd-11/code-921595235/other.html)). **Not confirmed against the WHO ICD-11 browser in this session — treat as provisional.** By contrast Ross River disease has its own code (1D4D) |
| **OMIM** | **None — not applicable** (no Mendelian basis) |
| **Orphanet** | No ORPHA number retrieved in this session |
| **MeSH** | A MeSH descriptor specific to Barmah Forest virus was **not retrieved** in this session; PubMed indexing for BFV papers is confirmed but the exact descriptor/tree number is unverified here |

**Contrast check (identifier hygiene):** the numerically adjacent MONDO:0000342 is **O'nyong'nyong fever**, a *different* alphavirus disease with its own xrefs (ICD10CM:A92.1, UMLS:C0276286, SCTID:85579005, MEDGEN:547234). The two must not be conflated.

### Synonyms

From the MONDO record (OLS4): "Barmah Forest virus disease or disorder"; "Barmah Forest virus infectious disease"; "Barmah Forest virus caused disease or disorder" (the last carries scope `hasExactSynonym`). Clinically used alternatives include **Barmah Forest virus infection**, **BFV disease**, **BF disease** (used throughout Australian surveillance literature, e.g. Passmore J et al., *Commun Dis Intell* 2002;26(4):600–604).

### Nature of the evidence base

Information for this entry is **aggregated disease-level**, drawn from (i) Australian notifiable-disease surveillance (NNDSS and state systems — counts of notifications, not individual EHR), (ii) outbreak investigations with structured case questionnaires, (iii) serosurveys, and (iv) laboratory/animal-model studies. There is **no BFV patient registry, no natural-history cohort with EHR-derived phenotyping, and no genomic biobank cohort** identified in this session. Most clinical frequency data derive from a small number of outbreak case series (n of tens), which is the principal limitation of every frequency figure in Section 3.

---

## 2. Etiology

### Disease causal factors

**Primary cause — infectious, single necessary agent.** Infection with Barmah Forest virus (NCBITaxon:11020), a positive-sense, single-stranded, enveloped RNA virus of genus *Alphavirus*, family *Togaviridae* ([Emerg Infect Dis 2020;26(12)](https://wwwnc.cdc.gov/eid/article/26/12/19-1747)). Transmission is exclusively by the bite of an infected mosquito; the NSW protocol states plainly: "There is no evidence of direct person-to-person spread."

**Historical origin of the agent:** BFV was first isolated in 1974 from *Culex annulirostris* mosquitoes collected in the Barmah Forest near the Murray River in northern Victoria ([Victorian Department of Health, Barmah Forest virus disease](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)). Human infection was first demonstrated in New South Wales in 1986, and the first isolation of BFV from a patient was reported from Queensland (Phillips DA, Murray JR, Aaskov JG, Wiemers MA. "Clinical and subclinical Barmah Forest virus infection in Queensland." *Med J Aust* 1990;152(9):463–466, PMID **2166224**, DOI 10.5694/j.1326-5377.1990.tb125304.x). That paper reports "This report describes 29 cases of clinical Barmah Forest virus infection" and warns that "Barmah Forest virus infections may not be diagnosed correctly in many instances."

**Vectors (necessary transmission factor).** BFV is a generalist with an unusually broad competent vector range:
- *Culex annulirostris* — principal inland vector Australia-wide; the virus's original isolation host.
- *Aedes (Ochlerotatus) vigilax* — principal coastal/estuarine vector in New South Wales; associated with BFV-only outbreaks.
- *Aedes (Ochlerotatus) camptorhynchus* — principal vector in southern Victoria and Tasmania. In the 2002 Victorian outbreak this species' trap count was "1.4 fold greater than the 1991 to 2002 standardised trapping average" and it constituted 88% of mosquitoes trapped that season (Passmore et al., *Commun Dis Intell* 2002;26:600–604).
- *Aedes notoscriptus* — a container-breeding peridomestic species shown experimentally competent: Watson TM et al., *J Med Entomol* 1999;36(4):508–514 (PMID **10467781**, DOI 10.1093/jmedent/36.4.508) found moderate oral susceptibility with transmission on days 5–12, concluding it is a plausible efficient **urban** BFV vector.
- *Aedes procax*, *Verrallina funerea* — additional coastal estuarine-associated vectors ([WHO WPSAR review](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/161/167)).

**Reservoir/amplifying hosts — unresolved.** The Victorian health department states "it is not established, but it is likely, that macropods and other marsupials are the principal hosts for the virus," with antibodies found in kangaroos, cattle, horses and sheep. The 2002 CDI outbreak report concedes "Relatively little is known about BF disease and its animal reservoirs." Serological data (Section 14) are consistent with multi-host enzootic circulation but do not establish an amplifying host.

### Risk factors

**Genetic risk factors (human): none identified.** No causal variants, susceptibility loci, modifier genes, GWAS signals, ClinVar entries or ClinGen curations for BFV disease susceptibility were retrieved in this session. No host-genetic association study for BFV was found. This should be recorded in the knowledge base as *no evidence available*, not as *absence of effect*.

**Environmental and behavioural risk factors (the dominant axis):**

| Factor | Evidence | Source |
|---|---|---|
| **Residence in / travel to endemic area** | 38/47 cases in the 2002 Victorian outbreak lived in Gippsland, 34 of those in East Gippsland Shire; 4 more lived elsewhere but had visited Gippsland | Passmore 2002 CDI |
| **Outdoor activity** (≥weekly) | gardening 75.0% (30/40), bushwalking 30.0% (12/40), golf 25.0% (10/40), camping 20.0% (8/40), fishing 17.5% (7/40) of interviewed cases | Passmore 2002 CDI |
| **Non-use of mosquito repellent** | "A minority of cases (32.5% n=13) reported that they did use mosquito repellent regularly, with the remainder (67.5%, n=27) reporting no use, or occasional use" | Passmore 2002 CDI |
| **Rainfall / flooding** | Gippsland "received 1,046 mm of rainfall, with the average for these months being 746.75 mm, an increase of 40 per cent" preceding the outbreak | Passmore 2002 CDI |
| **Temperature** | Scoping review of 30 eligible studies (from 406 screened, searched to March 2025): generally positive associations between high temperature and RRV/BFV notifications; maximum temperature associated with RRV coastally, minimum temperature with **BFV in both coastal and inland regions** | Varghese CM et al., *Aust N Z J Public Health* 2026;50(1):100291, PMID **41407624**, DOI 10.1016/j.anzjph.2025.100291 |
| **Tides / estuarine wetland proximity** | saltmarsh larval habitats of known vectors identified in the Tasmanian outbreak investigation; tide variables feature in the single published BFV predictive model | Dyke H et al. PMID **37004338**; Jacups SP et al. PMID **18279007** |
| **Age/sex** | No strong skew demonstrated: 23 male / 24 female; ages 17–74, 51% aged 20–49 | Passmore 2002 CDI |
| **Occupational/recreational exposure near estuarine or inland wetlands** | NSW protocol exposure questions ask whether the case was "bitten by mosquitoes," "Visited regions where the Barmah Forest virus is endemic," or "Participated in recreational or other activities involving exposure to bushland or other mosquito habitat (as in, for example, gardening, bushwalking and picnicking)" | NSW Health protocol |

**Note on an apparent "age" effect:** children are repeatedly described as more often *asymptomatic* rather than less often *infected* — Queensland guidance notes "inapparent infections are common especially in children," and Victorian guidance describes "a high subclinical rate of infection and a low disease rate in children." This is a phenotype-expression effect, not an infection-risk effect.

### Protective factors

- **Genetic protective factors: none identified** (no gnomAD-based or other protective-allele evidence retrieved for BFV).
- **Environmental/behavioural protective factors:** regular repellent use, protective clothing, avoidance of peak vector activity at dawn/dusk, screening and residential source reduction — all stated in state guidance ([Better Health Channel](https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/barmah-forest-virus-disease); [NSW Health fact sheet](https://www.health.nsw.gov.au/infectious/factsheets/pages/barmah_forest_virus_infection.aspx)). The outbreak-level inverse association with repellent use (above) is observational and uncontrolled.
- **Post-infection immunity:** Victorian guidance states infection is believed to confer lifelong immunity, while explicitly flagging this as current understanding rather than settled fact. Supporting evidence: neutralization testing shows "no cross-neutralization between RRV and BFV" (Kizu J, Graham M, Liu W, *Viruses* 2024;16(3):384, PMID **38543750**, PMCID PMC10974935, DOI 10.3390/v16030384), so BFV immunity is virus-specific and does not protect against RRV (or vice versa).

### Gene–environment interactions

**No evidence available.** No CTD, PheGenI or GxE-database findings for BFV were retrieved. The only "interaction" documented is **virus genotype × geography × vector ecology** (Section 4), not host gene × environment.

---

## 3. Phenotypes

### Primary frequency source

The best-quantified case series retrieved is the 2002 Victorian outbreak (Passmore J, O'Grady KA, Moran R, Wishart E. "An outbreak of Barmah Forest virus disease in Victoria." *Commun Dis Intell* 2002;26(4):600–604). Design: "47 cases of laboratory-confirmed Barmah Forest virus disease … that occurred in Victoria between January and May 2002," with an 85% interview response rate (40/47). All frequencies below are therefore **n=40 symptomatic, laboratory-confirmed, notified cases** — i.e., they describe the *clinically apparent, detected* fraction, not all infections.

| Phenotype | n/40 | % | Type | Suggested HPO term (verified via OLS4) |
|---|---|---|---|---|
| **Arthralgia** | 38 | **95.0** | Symptom | **HP:0002829** "Arthralgia" |
| **Lethargy / fatigue** | 36 | **90.0** | Symptom | **HP:0012378** "Fatigue" |
| **Rash** (maculopapular) | 29 | **72.5** | Clinical sign | **HP:0040186** "Maculopapular exanthema" |
| **Headache** | 25 | **62.5** | Symptom | **HP:0002315** "Headache" |
| **Myalgia** | 21 | **52.5** | Symptom | **HP:0003326** "Myalgia" |
| **Fever** | 21 | **52.5** | Clinical sign | **HP:0001945** "Fever" |
| **Chills** | 17 | **42.5** | Symptom | (no verified HPO lookup performed; candidate HP:0025143 "Chills" — **unverified**) |

Additional phenotypes described qualitatively in the NSW Health protocol (verbatim): "The severity of Barmah Forest infections is variable and most are asymptomatic. Typical symptoms include rash (**particularly on palms**), polyarthritis/arthralgia, myalgia, lethargy and low-grade fever."

| Additional phenotype | Evidence | Suggested HPO term |
|---|---|---|
| Polyarthritis | NSW Health protocol ("polyarthritis/arthralgia") | **HP:0001369** "Arthritis" |
| Joint swelling | Queensland/Victorian patient guidance lists joint swelling among features | **HP:0001386** "Joint swelling" |
| Palmar distribution of rash | NSW Health protocol | (no specific HPO verified) |
| Lymphadenopathy | Not documented for BFV in sources retrieved here | **HP:0002716** (listed for completeness only; **no BFV evidence retrieved**) |

### Phenotype characteristics

- **Age of onset:** Any age after exposure; **adult-predominant presentation**. In the Victorian outbreak, "Ages ranged from 17 to 74 years, with 51 per cent of cases aged between 20 and 49 years." Not congenital, not pediatric-onset — children are disproportionately *subclinical*.
- **Onset pattern / incubation:** Acute. NSW Health: "The incubation period is not clear but is likely to be 7 to 10 days." State patient-facing material gives a wider plausible range of 3–21 days ([Victorian Dept of Health](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)).
- **Severity:** Mild to moderate and **variable**; severe disease is rare. One of 47 cases was hospitalised in the Victorian outbreak (≈2%). No BFV deaths were identified in any source retrieved.
- **Progression:** Typically **monophasic and self-limiting**, with gradual resolution over weeks to a few months; a minority have a prolonged fluctuating course. NSW Health: "Symptoms such as arthralgia, myalgia and lethargy may **occasionally** persist for many months."
- **Frequency of chronicity — the key comparative datum:** Flexman et al. (PMID **9734514**) report that "Arthralgia, myalgia and lethargy may continue for at least six months in up to half of patients with RRV" **"but in only about 10% of patients with BFV."** The same paper notes "Arthritis is more common and more prominent in RRV disease," with rash more common and more florid in BFV.
- **Asymptomatic fraction:** Large but imprecisely quantified. NSW Health: "most are asymptomatic." Phillips 1990 (PMID 2166224) estimated subclinical infection in Queensland at "(0.23% of the population per annum)".

### Quality-of-life impact

No BFV-specific EQ-5D, SF-36 or PROMIS study was retrieved. The nearest instrumented evidence is for RRV, where an SF-36/CLINHAQ-based 12-month Brisbane cohort found quality-of-life scores consistent with stable chronic illness between 6 and 12 months post-diagnosis ([MJA, natural history of RRV epidemic polyarthritis](https://www.mja.com.au/journal/2002/177/7/natural-history-ross-river-virus-induced-epidemic-polyarthritis)) — **RRV data, not transferable to BFV without caveat**, especially as BFV chronicity is ~5-fold lower. The Australian CDC states only that BFV symptoms "can impact people's quality of life and ability to work" ([Australian CDC](https://www.cdc.gov.au/diseases/barmah-forest-virus-infection)). Per-phenotype QoL weights are **not available**. A 2025 Australian scoping review reportedly found "no Australian based study assessing associated healthcare costs" for these alphaviruses.

---

## 4. Genetic / Molecular Information

### Human genetics

**Not applicable.** No causal gene, no pathogenic variants, no ACMG/AMP-classifiable alleles, no allele-frequency data, no somatic/germline distinction, no modifier genes, no human epigenetic findings, and no chromosomal abnormalities are associated with MONDO:0000343. Nothing was retrieved from OMIM, ClinVar, ClinGen, HGMD, DECIPHER, gnomAD or GWAS Catalog for this disease, and none would be expected for a purely infectious entity. Knowledge-base fields for these should be populated as *not applicable (infectious etiology)*.

### Viral genome and proteins (the analogous molecular content)

**Genome architecture** (genus-level, ViralZone 625, retrieved this session): "Monopartite, linear, ssRNA(+) genome of 11-12 kb. The genome is capped and polyadenylated." Expression: "The virion RNA is infectious and serves as both genome and viral messenger RNA. The whole genome is translated into a non-structural polyprotein which is processed by host and viral proteases." RdRp is produced by stop-codon readthrough in ~10% of nsP polyproteins; the structural polyprotein is expressed from a subgenomic mRNA; a frameshift product (TF) arises in the 6K region.

**Encoded proteins and enzymatic functions** (ViralZone):

| Protein | Function |
|---|---|
| nsP1 | N7-methyltransferase + guanylyltransferase (alpha-type capping) |
| nsP2 | polyprotein major protease (Peptidase C9), helicase, possible 2'-O MTase |
| nsP3 | ADP-ribosylhydrolase (macrodomain) |
| nsP4 | RNA-dependent RNA polymerase |
| Capsid (C) | capsid autoprotease (Peptidase S3) |
| E1 / E2 (+E3, 6K/TF) | envelope glycoproteins mediating receptor binding and membrane fusion |

**Virion structure.** Kostyuchenko VA, Jakana J, Liu X, Haddow AD, Aung M, Weaver SC, Chiu W, Lok SM. "The structure of Barmah Forest virus as revealed by cryo-electron microscopy at a 6-angstrom resolution has detailed transmembrane protein architecture and interactions." *J Virol* 2011;85(18):9327–9333, PMID **21752915**, PMCID PMC3165765, DOI 10.1128/jvi.05015-11. Key findings: "The C-terminal end of the E2 transmembrane helix binds to the capsid protein"; the endodomain "plays an important role in recruiting other E1-E2 spikes to the budding site during virus assembly"; and "The E2 endodomain may thus serve as a target for antiviral drug design."

**Functional genetics of replication.** Omler A et al., *mBio* 2024;15(8):e0099324, PMID **38953633**, PMCID PMC11323547, DOI 10.1128/mbio.00993-24 — built an infectious BFV cDNA clone matching field isolate BFV2193. Reported: an nsP4 substitution **V1911D** inhibited virus rescue and replication; a compensating nsP2 substitution **T1325P** was identified; these mutations altered nonstructural polyprotein processing and **type I interferon induction**; and nsP3 carries a **nuclear localization signal active in mammalian but not mosquito cells**, whose abolition attenuated replication (more markedly with intact interferon signalling) and reduced replication in mice without significantly altering disease severity. The paper's Importance section describes BFV as Australia's second most prevalent arbovirus with roughly 1,000 cases per year.

**Genotypes and genetic diversity (the viral analogue of "variant classification"):**
- *Historical view — remarkable stability.* Poidinger M et al., *Am J Trop Med Hyg* 1997;57(2):230–234, PMID **9288821**, DOI 10.4269/ajtmh.1997.57.230: sequencing of a ~500-bp E2 region across isolates spanning >20 years showed **98–100% homology** with no geographic or temporal structure, and confirmed BFV as genetically distinct from other alphaviruses.
- *Genome-scale revision.* Michie A et al. "Phylogenetic and Timescale Analysis of Barmah Forest Virus as Inferred from Genome Sequence Analysis." *Viruses* 2020;12(7):732, PMID **32640629**, PMCID PMC7412159, DOI 10.3390/v12070732 — added 30 genomes (34-taxon dataset) and characterised **three genotypes, G1–G3**, circulating in Australia and Papua New Guinea, with spatio-temporal co-circulation of G2 and G3 including during the first reported outbreaks in Western Australia's South West.
- *Independent lineage analysis.* [Emerg Infect Dis 2020;26(12), DOI 10.3201/eid2612.191747](https://wwwnc.cdc.gov/eid/article/26/12/19-1747): phylogenies of 17 complete E2 sequences (1,263 bp) and twelve 3′UTR sequences classify isolates into 3 distinct lineages, with 2 lineages circulating in eastern Australia and overall E2 divergence <4.1%. **Caution: the G1–G3 and lineage labels from these two 2020 papers are not interchangeable.**
- *Selection.* Pyke AT et al., *Virus Evol* 2024;10(1):veae080, PMID **39411152**, PMCID PMC11477980, DOI 10.1093/ve/veae080 — "Analysis of 186 RRV and 88 BFV genomes" identified convergent repeated mutations (notably in nsP1 and E3; "RRV site 59 and BFV site 57"); "selection pressure analyses did not reveal any RRV or BFV amino acid sites under strong positive selection," and "this largely supports continued purifying selection in RRV and BFV populations."

**Epigenetics:** no DNA-methylation, histone-modification or chromatin data relating to BFV disease were retrieved (ENCODE/Roadmap/DiseaseMeth searches not productive for this disease). Record as *no evidence available*.

---

## 5. Environmental Information

### Infectious agent

- **Barmah Forest virus**, NCBITaxon:11020; genus *Alphavirus* (NCBITaxon:11019), family *Togaviridae*; ICTV species rendered *Alphavirus barmah*. Enveloped +ssRNA virus, ~11–12 kb genome.
- **Transmission route:** mosquito bite only. Human-to-human spread is not documented; "Humans are infectious to mosquitoes for the first few days after the onset of illness. Infected individuals can introduce the virus into receptive areas" (NSW Health protocol) — i.e., viraemic travellers are an importation risk, a concern formally modelled for New Zealand (Kelly-Hope LA et al., *Aust N Z J Public Health* 2002, PMID **11895031**, DOI 10.1111/j.1467-842x.2002.tb00274.x).
- **Transfusion risk:** an ecological analysis of eight Australian arboviruses 2002–2017 framed around transfusion-transmission risk found "Blood donation number was significantly associated with the incidence rate of all viruses" (Viennet E et al., *Biology (Basel)* 2024;13(7):524, PMID **39056717**, PMCID PMC11273437, DOI 10.3390/biology13070524). **No documented case of transfusion-transmitted BFV was retrieved**; this is a modelled risk, not an observed transmission route.
- **Vertical transmission:** no BFV-specific evidence retrieved. A general arbovirus review notes alphaviruses and flaviviruses are broadly associated with fetal loss and premature birth, but no BFV-specific content was obtainable in this session. Record as *insufficient evidence*.

### Environmental factors

Climate and hydrology are the dominant drivers: rainfall and flooding, high tides, and temperature (Section 2). Vector habitat is **coastal saltmarsh/estuarine wetland** (for *Ae. vigilax*, *Oc. camptorhynchus*, *Ae. procax*, *Ve. funerea*) and **inland freshwater wetland** (for *Cx. annulirostris*). No chemical toxin, radiation, pollution or occupational chemical exposure is implicated; **CTD/TOXNET-type exposures are not applicable** to this disease.

### Lifestyle factors

Outdoor recreational and domestic activity in vector habitat, and failure to use personal protection, are the behavioural exposures (quantified in Section 2). Smoking, alcohol, diet and exercise have **no retrieved association** with BFV disease.

**CHEBI-relevant chemical entities** (exposures/interventions rather than causes): DEET (CHEBI candidate term not verified in this session), picaridin, and pyrethroid insecticides used in vector control — all appear in prevention guidance rather than etiology.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Steps marked [D] are demonstrated for BFV specifically; [M] are demonstrated in the BFV mouse model; [I] are inferred from closely related arthritogenic alphaviruses (RRV/CHIKV) and are explicitly not BFV-demonstrated.**

1. **An infected female mosquito probes human skin and deposits BFV into the dermis** during blood feeding → leads to inoculation of virus at a peripheral site. **[D]** (NSW Health protocol: transmission "by the bite of an infected mosquito.")
2. **Virion E2 glycoprotein engages host cell surface receptors → leads to clathrin-mediated endocytosis** of the virion. **[D for genus; structural basis for BFV E1–E2 architecture shown at 6 Å, PMID 21752915]**
3. **Endosomal acidification triggers E1-mediated fusion of viral and endosomal membranes → results in release of the +ssRNA genome into the cytoplasm.** **[D for genus, ViralZone]**
4. **Genomic RNA is translated directly into the nsP1–4 polyprotein, which is processed by the nsP2 protease → results in assembly of the replication complex on modified membranes.** Correct processing is rate-limiting: nsP4 V1911D blocks replication and nsP2 T1325P compensates, and these substitutions alter polyprotein processing. **[D, PMID 38953633]**
   - **Branch 4a:** nsP3 carries a **nuclear localization signal functional in mammalian but not mosquito cells**; its loss attenuates replication, disproportionately so when interferon signalling is intact → implies an nsP3-dependent, host-specific interferon-evasion arm. **[D, PMID 38953633]**
5. **Replication-complex activity generates dsRNA intermediates and alters nonstructural protein processing → modulates type I interferon induction**, determining how much virus is produced before innate control. **[D, PMID 38953633]** — GO:0032606 "type I interferon production".
6. **Subgenomic RNA expression yields structural proteins; capsid assembles in cytoplasm; E2 endodomain binds capsid and recruits E1–E2 spikes to the budding site → results in budding of progeny virions at the plasma membrane.** **[D, PMID 21752915 for the E2-endodomain/capsid interaction]**
7. **Local replication seeds a viraemia → leads to dissemination to peripheral target tissues (skin, joints, and to a limited degree muscle).** Viraemia is brief and low-level: nested real-time RT-PCR detected RNA "transiently present in early infection," and "52 of 53 antibody-positive samples were PCR negative" ([PLoS ONE 2013, PMC3720699](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3720699/)). **[D]**
8. **Infection of joint-associated and dermal tissue → triggers local innate immune activation and leukocyte recruitment → results in arthralgia, arthritis and maculopapular rash.** **[I for the cellular detail; D only at the level of the clinical phenotype]**
   - **Branch 8a — the BFV/RRV divergence, the single most informative mechanistic finding.** In the only published BFV mouse model (Herrero LJ et al., "Characterization of Barmah Forest virus pathogenesis in a mouse model," *J Gen Virol* 2014;95(Pt 10):2146–2154, PMID **24934444**, DOI 10.1099/vir.0.064733-0), **BFV replicated poorly in muscle and did not cause the severe myositis seen in RRV-infected mice**, and the inflammatory mediator mRNAs **TNF-α, IL-6, CCL2 (MCP-1) and arginase-1 were upregulated in RRV-infected muscle but not in BFV-infected muscle**. In C57BL/6 mice BFV caused delayed onset, moderate disease and early recovery; the BFV2193 prototype was the most virulent strain, with mortality in newborn Swiss outbred mice comparable to RRV. **[M]**
   - This supplies a **mechanistic correlate of the clinical observation** that chronic musculoskeletal symptoms persist ≥6 months in ~10% of BFV patients versus up to ~50% of RRV patients (PMID 9734514): weaker myotropism and weaker CCL2/TNF-α/IL-6 induction → less macrophage-driven musculoskeletal injury → shorter illness. **This link is an inference joining [M] and [D] data, not a demonstrated causal pathway in humans.**
9. **[I — RRV/CHIKV, not BFV]** In related arthritogenic alphaviruses, CCL2/MCP-1-driven monocyte recruitment to joint and muscle tissue → macrophage infiltration → release of TNF-α, IFN-γ and IL-6 → results in inflammatory tissue injury. Macrophage depletion reduces inflammatory infiltrates and lowers TNF-α, IFN-γ and MCP-1 in muscle and ankle joints, and "These factors were also detected in the synovial fluid of patients with RRV-induced polyarthritis" ([ANU/J Virol 2008 macrophage-depletion study](https://researchportalplus.anu.edu.au/en/publications/macrophage-derived-proinflammatory-factors-contribute-to-the-deve/)). Pharmacological MCP-1 synthesis inhibition (bindarit) reduces CHIKV- and RRV-induced musculoskeletal inflammation ([review, PMC3771267](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3771267/)). **Because the BFV mouse model showed CCL2 was *not* induced in muscle, this branch should be treated as a hypothesis for BFV, possibly operating in joint rather than muscle tissue.**
10. **Adaptive response: IgM then IgG appear, neutralizing antibody develops → results in clearance of viraemia and clinical recovery, typically within weeks to months,** and in virus-specific immunity with "no cross-neutralization between RRV and BFV" (PMID 38543750). **[D]**
11. **[I] Residual/persistent immune activation in a minority → results in prolonged arthralgia, myalgia and lethargy for ≥6 months in ~10%.** Whether this reflects viral persistence, immune dysregulation, or neither is **unresolved for BFV**; proposals of viral persistence driving chronic synovitis come from the wider alphavirus literature, not BFV data.

### Category checklist

- **Molecular pathways:** alphavirus replication (capping by nsP1, nsP2 protease/helicase, nsP3 macrodomain, nsP4 RdRp); type I interferon induction and evasion; chemokine signalling (CCL2–CCR2 axis — RRV/CHIKV evidence only). No KEGG/Reactome BFV-specific pathway entry was retrieved. Canonical growth-factor cascades (Wnt, MAPK, mTOR, PI3K-AKT) have **no retrieved BFV evidence**.
- **Cellular processes:** viral entry by clathrin-mediated endocytosis; membrane fusion; cytoplasmic replication-complex formation on endosome-derived membranes; virion budding; inflammation; leukocyte chemotaxis. GO: **GO:0006954** "inflammatory response"; **GO:0002548** "monocyte chemotaxis"; **GO:0032606** "type I interferon production". (A verified exact GO term for "viral entry into host cell" was not returned by the OLS4 search performed here — the ID should be re-checked before curation.)
- **Protein dysfunction:** not host-protein misfolding; the relevant protein biology is viral — E2 endodomain–capsid interaction driving assembly (PMID 21752915), nsP2/nsP4 processing determinants (PMID 38953633).
- **Metabolic changes:** no BFV-specific metabolic, HMDB or BRENDA findings retrieved.
- **Immune system involvement:** innate interferon induction and viral modulation thereof [D]; antibody-mediated clearance [D]; macrophage-driven inflammatory injury [I from RRV/CHIKV, and *contradicted in muscle* for BFV by PMID 24934444]. **No autoimmunity and no immunodeficiency** is implicated.
- **Tissue damage mechanisms:** immune-mediated inflammatory infiltration of joint tissue; notably **little myositis** in BFV, unlike RRV [M]. No evidence of fibrosis, ischemia or oxidative-stress-driven damage was retrieved.
- **Biochemical abnormalities:** none specific; no enzyme deficiency, receptor defect or channelopathy.
- **Epigenetic changes:** none retrieved.
- **Molecular profiling:** no BFV human transcriptomic (GEO/ArrayExpress), proteomic (PRIDE), metabolomic (MetaboLights) or lipidomic (LIPID MAPS) dataset was identified. The only expression data retrieved are targeted mouse-tissue mediator mRNA measurements in PMID 24934444.
- **Advanced technologies:** **no** single-cell, spatial-transcriptomic, multi-omics or CRISPR/RNAi functional-genomics screen for BFV was retrieved. The nearest functional-genetics resource is the reverse-genetics infectious clone (PMID 38953633), which enables systematic viral—not host—gene function studies.

### Cell types and tissues implicated

| Entity | Term | Evidence strength |
|---|---|---|
| Monocyte | **CL:0000576** | [I] RRV/CHIKV synovial-fluid and mouse data |
| Macrophage (tissue-infiltrating) | (CL term not verified here; "synovial macrophage" returned no exact CL match — OLS4 top hit was **CL:0002302** "type A synovial cell", which is macrophage-like but **not** an exact synonym) | [I] |
| Skeletal muscle tissue | **UBERON:0001134** | [M] — notable as a tissue BFV infects *poorly* |
| Synovial membrane / synovial tissue layer | **UBERON:0002018** "synovial membrane of synovial joint"; **UBERON:0007616** "layer of synovial tissue" (carries the exact synonym "synovium") | [I] |

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary:** **joints** — polyarthralgia/polyarthritis is the defining and most frequent manifestation (95% of interviewed cases). **Skin** — maculopapular rash, "particularly on palms" (NSW Health), in 72.5%. **Skeletal muscle** — myalgia in 52.5%, though BFV replicates poorly in muscle in the mouse model [M].
- **Secondary / systemic:** constitutional involvement (fever, chills, lethargy, headache) reflecting systemic viraemia and cytokine response. No documented organ failure.
- **Body systems involved:** musculoskeletal (primary), integumentary (primary), immune (effector and mediator of pathology), nervous system only insofar as headache occurs — **no encephalitic or neuroinvasive syndrome is attributed to BFV** in any source retrieved, which distinguishes it from Murray Valley encephalitis virus within the same Australian arbovirus panel.
- **Not affected (negative evidence worth recording):** cardiovascular, respiratory, renal, hepatic, endocrine and reproductive systems — no involvement reported.

### Tissue and cell level

- Connective/synovial tissue of joints; dermal tissue; skeletal muscle tissue (**UBERON:0001134**), with limited BFV replication.
- Cell populations: circulating and infiltrating monocytes (**CL:0000576**) and tissue macrophages are the best-supported effector populations, **but this rests on RRV/CHIKV evidence**; no BFV-specific cell-tropism study (e.g. single-cell or immunohistochemical mapping of infected human tissue) was retrieved. The specific human cell types that BFV productively infects in vivo are **not established**.

### Subcellular level

Viral replication is **cytoplasmic**, on modified endosome-derived membranes ("Replication occurs in cytoplasmic viral factories at the surface of endosomes," ViralZone); assembly is cytoplasmic and budding occurs at the **plasma membrane**. One host-compartment exception is demonstrated: **BFV nsP3 carries a functional nuclear localization signal in mammalian cells** (PMID 38953633), implicating the **nucleus** as a site of viral protein localization. Relevant GO Cellular Component terms (cytoplasm, plasma membrane, endosome membrane, nucleus) were not individually verified via OLS4 in this session.

### Localization and lateralization

Joint involvement is typically **polyarticular and bilateral**, consistent with haematogenous dissemination rather than focal spread; the rash is generalized with palmar accentuation. No source retrieved describes asymmetric or unilateral disease as characteristic. **UBERON** terms for specific joints were not individually resolved; the disease is not anatomically restricted to a named joint.

---

## 8. Temporal Development

### Onset

- **Age:** any age; clinically apparent disease is adult-predominant (17–74 years, 51% aged 20–49 in the Victorian series). Not congenital or pediatric-onset; children are disproportionately subclinical.
- **Incubation:** "likely to be 7 to 10 days" (NSW Health protocol); state patient material gives 3–21 days as the outer range.
- **Pattern:** **acute**, often abrupt, with fever/rash/arthralgia appearing over a short window. Not insidious.

### Progression

- **Stages:** no formal staging system exists. Practically: (i) incubation; (ii) acute viraemic phase (days, RT-PCR-detectable, pre-antibody); (iii) acute symptomatic phase coinciding with IgM/IgG appearance (weeks); (iv) convalescence (weeks–months); (v) in a minority, prolonged symptomatic phase (≥6 months).
- **Rate:** rapid onset, then slow resolution. **Variable** between individuals.
- **Course pattern:** predominantly **monophasic and self-limiting**; in a minority **fluctuating/relapsing** arthralgia and fatigue.
- **Duration:** self-limited in most. Queensland patient guidance states most people recover completely within 6 months; NSW Health allows that arthralgia, myalgia and lethargy "may occasionally persist for many months"; Flexman (PMID 9734514) puts ≥6-month persistence at "about 10% of patients with BFV."
- **Not a chronic lifelong disease** in the great majority.

### Patterns

- **Remission:** **spontaneous**, immune-mediated. No treatment-induced remission exists because no disease-modifying or antiviral therapy exists.
- **Reinfection:** believed not to occur — infection is reported to confer lifelong immunity (Victorian Dept of Health, flagged there as current understanding). Neutralization data confirm BFV immunity does not extend to RRV (PMID 38543750).
- **Critical periods:** the only actionable window is **before infection** (bite prevention). There is no therapeutic window for antiviral intervention because (a) viraemia is brief and usually over by the time antibody and symptoms bring the patient to care — "52 of 53 antibody-positive samples were PCR negative" (PMC3720699) — and (b) no antiviral exists. **This is the single most important temporal fact for intervention design.**

---

## 9. Inheritance and Population

### Epidemiology

| Measure | Value | Source |
|---|---|---|
| National ranking | Second most common human arboviral disease in Australia, after RRV | [EID 2020;26(12)](https://wwwnc.cdc.gov/eid/article/26/12/19-1747) |
| Decade total | "≈15,000 laboratory-confirmed cases over the last decade" (to ~2020) → order of ~1,500/yr | EID 2020;26(12) |
| Stated annual burden | ~1,000 cases/year | Omler 2024, PMID 38953633 (Importance section) |
| Largest recorded epidemic | "the 2005-2006 summer marked the largest BFV epidemic on record in Australia, with 1,895 notifications" | Jacups SP, Whelan PI, Currie BJ, *Vector Borne Zoonotic Dis* 2008;8(2):283–297, PMID **18279007**, DOI 10.1089/vbz.2007.0152 |
| 2005 calendar year | 1,319 NNDSS notifications, 27% of all mosquito-borne notifications | [CDI annual report](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-cdi3101a14.htm) |
| 2012–13 season | 3,921 BFV notifications; BFV+RRV together 7,776 (80%) of 9,726 mosquito-borne notifications | [CDI 2012–13 mosquito-borne report](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-cdi4001d.htm). **Interpret with caution** — this season coincided with reported false-positive IgM clusters attributed to faulty ELISA kits (e.g. in the NT), and the national case definition was tightened in 2016 so that a single positive IgM no longer qualifies |
| NSW 2023–24 season | **62** human notifications (5 confirmed, 57 probable) vs **517** RRV | [NSW Arbovirus Surveillance annual report 2023–24](https://www.health.nsw.gov.au/environment/pests/vector/Publications/nswasp-annual-report-2023-2024.pdf) |
| WA | 7 notifications Oct–Dec 2024 quarter; long-term mean ~29/yr | [WA Health quarterly medical entomology report](https://www.health.wa.gov.au/~/media/Corp/Documents/Health-for/Mosquitoes/Mosquito-borne-disease-data/2024/Oct-Dec/Quarterly-Report----2024-Oct-to-December-South-Metro.pdf) |
| Victoria | 3–7 notifications per year, 2019–2024 | [Better Health Channel / Vic DH](https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/barmah-forest-virus-disease) |
| Queensland | >400 cases/year reported | [Queensland Health](https://www.qld.gov.au/health/condition/infections-and-parasites/viral-infections/barmah-forest-virus) |
| Tasmania | 27 confirmed cases total 1999–2019; 8 in the 2019 outbreak, all linked to the Break O'Day area | Dyke H et al., *Aust N Z J Public Health* 2023;47(2):100039, PMID **37004338**, DOI 10.1016/j.anzjph.2023.100039 |
| Subclinical infection rate | "(0.23% of the population per annum)" in Queensland | Phillips 1990, PMID 2166224 |

**Incidence per 100,000:** a current authoritative national rate was **not retrieved**. Using ~1,000–1,900 notifications/yr against an Australian population of ~26 million gives a crude order-of-magnitude of **~4–7 notifications per 100,000 per year**, with extreme regional variation (Queensland and coastal NSW far higher; Victoria and Tasmania far lower). *This is my arithmetic from the retrieved counts, not a published rate.* **Prevalence is not a meaningful measure** for an acute self-limiting infection; seroprevalence is the appropriate population measure.

**Seroprevalence.** The definitive synthesis is Madzokere ET et al. "Human Seroprevalence for Dengue, Ross River, and Barmah Forest viruses in Australia and the Pacific: A systematic review spanning seven decades." *PLoS Negl Trop Dis* 2022;16(4), PMID **35486651**, PMCID PMC9094520, DOI 10.1371/journal.pntd.0010314. It covered "A total of 41 papers, reporting 78 serosurveys of DENV, RRV and BFV including 62,327 samples," and found ranges of "DENV 0.0% - 95.6%, RRV 0.0% - 100.0%, and **BFV 0.3% - 12.5%**," noting "clinically targeted sampling reporting the highest seroprevalence across all three viruses" and that "Greater consideration should be given to the interpretation of seroprevalence in studies." A separate 2023 neutralizing-antibody survey of 185 Papua New Guinea military personnel found "anti-Barmah Forest virus (BFV), 10.8% (n=20)" against "anti-Ross River virus (RRV), 44.3% (n=82)", concluding "Sero-prevalence to Barmah Forest and West Nile viruses was less common" (Kizu J et al., *MSMR* 2025;32(8):9–17, PMID **40911282**, PMCID PMC12453116).

### Inheritance (genetic etiology fields)

**All not applicable.** There is no inheritance pattern, no penetrance, no expressivity, no genetic anticipation, no germline mosaicism, no founder effect, no consanguinity contribution and no carrier frequency, because the disease has no genetic cause. Curation note: these fields should be set to *not applicable — infectious disease*, not left null, so that downstream queries do not misread them as missing data.

### Population demographics

- **Affected populations:** no ethnic or ancestry-based predisposition identified. Risk tracks **geography and exposure**, not ancestry.
- **Geographic distribution:** BFV disease has been documented in **every Australian state and territory**, but notifications occur predominantly along the **east coast**, with sporadic inland cases ([WHO WPSAR](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/161/167)). The virus also circulates in **Papua New Guinea** (Michie 2020, PMID 32640629). Westward expansion is documented: BFV was first detected in WA mosquitoes in 1989; small human clusters appeared in arid northern/central WA in 1992, followed by the first substantial southwest outbreak, with the authors concluding the virus "had only recently been introduced to Western Australia" (Lindsay M et al., "Emergence of Barmah Forest virus in Western Australia," *Emerg Infect Dis* 1995;1(1):22–26, PMID **8903150**, PMCID PMC2626822, DOI 10.3201/eid0101.950104). Tasmania recorded its first confirmed outbreak only in 2019 (PMID 37004338). A supporting WA serosurvey found "no definitive evidence of infection with BFV in samples collected before 1992."
- **Geographic distribution of viral genotypes:** G2 and G3 co-circulate spatio-temporally in Australia including WA's South West; a PNG isolate is divergent (Michie 2020). Two of three E2-defined lineages circulate in eastern Australia (EID 2020).
- **Sex ratio:** approximately **1:1** — 23 male : 24 female in the Victorian outbreak (PMID-less; Passmore 2002 CDI). No sex predisposition identified.
- **Age distribution:** working-age adult predominance among notified cases (51% aged 20–49; range 17–74), with children disproportionately subclinical.
- **Seasonality:** summer–autumn in temperate regions; the Victorian outbreak ran 8 January to 1 May 2002, and the largest national epidemic occurred in the 2005–06 summer.

---

## 10. Diagnostics

### Clinical/laboratory tests

**Serology is the diagnostic mainstay.** The Australian national surveillance case definition, as reproduced verbatim in the NSW Health protocol (v1.1, 1 Jan 2016), is:

> **Confirmed case** — "A confirmed case requires laboratory definitive evidence only."
> **Laboratory definitive evidence** — "Isolation of Barmah Forest virus, **or** Detection of Barmah Forest virus by nucleic acid testing, **or** IgG seroconversion or a significant increase in IgG antibody level (egg. fourfold or greater rise in titre) to Barmah Forest virus"
> **Probable case** — "A probable case requires laboratory suggestive evidence only."
> **Laboratory suggestive evidence** — "Detection of Barmah Forest virus IgM **and** Barmah Forest virus IgG **except** if Barmah Forest IgG is known to have been detected in a specimen collected greater than 3 months earlier."
> "Both confirmed cases and probable cases should be notified."

The crucial change: under the 2016 revision, **a single positive IgM no longer meets either the confirmed or probable case definition**. This followed evidence of substantial false positivity — Cashman P, Hueston L, Durrheim D, Massey P, Doggett S, Russell RC. "Barmah Forest virus serology: implications for diagnosis and public health action." *Commun Dis Intell* 2008;32:263–266, DOI 10.33321/cdi.2008.32.27, a six-month prospective review of routine notifications from the Lower Mid North Coast of NSW, found a **19% (7/37) false-positive rate** among single-IgM-based notifications and concluded that "caution is advised in the interpretation of a single positive IgM for Barmah Forest disease and the clinical picture is an important factor in the diagnosis," and that "Serological notifications of BFV alone should not prompt public health action such as public warning and targeted vector control in endemic areas."

**Nucleic acid testing.** A nested real-time SYBR Green RT-PCR assay has been described with a "limit of detection was 16 genome equivalents with a specificity of 100%." Its clinical window is narrow: "52 of 53 antibody-positive samples were PCR negative," and the authors concluded viral RNA is "detectable and transiently present in early infection," recommending nucleic acid detection as "a useful adjunct to serologic diagnosis" ([PLoS ONE 2013, PMC3720699](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3720699/)). Practical implication: **PCR is useful only in the first few days, before seroconversion.**

**Neutralization assays resolve cross-reactivity.** Kizu J, Graham M, Liu W, *Viruses* 2024;16(3):384 (PMID **38543750**, PMCID PMC10974935, DOI 10.3390/v16030384) retested 42 sera from a Queensland laboratory originally diagnosed as chikungunya using ELISA plus neutralization for BFV, CHIKV and RRV. Re-diagnosis reclassified the 42 patients as 1 BFV, 8 CHIKV and 23 RRV single infections plus several double infections and one possible co-infection. Neutralization showed **no cross-neutralization between RRV and BFV** and only mild CHIKV cross-neutralization. The authors concluded that many RRV and BFV infections had been misdiagnosed as CHIKV and that **neutralization assays should be used for correct diagnosis**. This is the most important recent diagnostic finding for this disease.

- **Routine blood chemistry/haematology:** no BFV-specific abnormality is diagnostic; none specified in the guidelines retrieved. LOINC codes for BFV IgM/IgG assays were **not retrieved** in this session.
- **Biomarkers:** no prognostic or diagnostic molecular biomarker beyond antibody and viral RNA. An exploratory near-infrared spectroscopy study identified candidate spectral signatures — "Signature peaks for BFV were identified within the visible region at 410, 430, 562 and 588 nm" with "sensitivity … was 90% (n=20) for Barmah Forest virus" — but this is laboratory proof-of-concept on cultured virus, **not a clinical test** (Goh B et al., *PLoS One* 2025;20(4):e0321362, PMID **40244986**, PMCID PMC12005544, DOI 10.1371/journal.pone.0321362).
- **Imaging, functional tests, electrophysiology, biopsy, histopathology:** **not indicated and not described** for BFV disease in any retrieved guideline. No RadLex-codable imaging finding is characteristic. This is a serological diagnosis in a clinically compatible patient.

### Genetic testing

**Not applicable in its usual sense.** WGS, WES, gene panels, single-gene testing, CMA, karyotyping, FISH, mtDNA testing and repeat-expansion testing have **no role** — there is no host genetic contribution to test for. The analogous molecular test is **viral** sequencing: whole-genome sequencing of BFV isolates underpins genotype assignment (G1–G3) and outbreak attribution (Michie 2020, PMID 32640629; Pyke 2024, PMID 39411152). A metabarcoding xenosurveillance method applied to "a large set (n = 110) of bulk field collections" demonstrated "a similar sensitivity and specificity in detecting Ross River virus and Barmah Forest virus" while simultaneously identifying "a diverse vertebrate host community (18 species)" (Johnson BJ et al., *Mol Ecol Resour* 2025;25(8):e70022, PMID **40755398**, PMCID PMC12550475, DOI 10.1111/1755-0998.70022) — a surveillance, not patient-diagnostic, tool.

### Omics-based diagnostics

No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic exists or is in development for BFV, based on what was retrievable here.

### Clinical criteria and differential diagnosis

There is **no clinical diagnostic criteria set** (no DSM/ACR-style criteria); diagnosis = compatible clinical syndrome + laboratory evidence per the case definition above.

**Differential diagnosis**, with distinguishing features:

| Condition | Distinguishing features |
|---|---|
| **Ross River virus disease** | By far the most important; clinically near-indistinguishable. Favour RRV if arthritis is more prominent and prolonged; favour BFV if rash is more florid/palmar. Requires virus-specific serology, ideally neutralization (PMID 9734514; PMID 38543750) |
| **Chikungunya** | Travel history; demonstrably confused with BFV/RRV in Australian laboratories — resolved by neutralization assay (PMID 38543750) |
| **Dengue** | Travel/north Queensland exposure; thrombocytopenia, leucopenia, haemorrhagic features |
| **Other Australian alphaviruses (Sindbis)** | Serology; Sindbis-group taxonomy itself has been revised (Michie A et al., *Viruses* 2023;16(1):7, PMID **38275942**) |
| **Parvovirus B19, rubella, acute rheumatic conditions, early inflammatory arthritis** | Standard rheumatological/serological workup. *Listed on clinical reasoning grounds; a BFV-specific differential-diagnosis guideline was not retrieved in this session* |

### Screening

**No screening program exists or is warranted.** Newborn screening, carrier screening and cascade screening are **not applicable**. Population screening of asymptomatic individuals is not recommended anywhere in the retrieved guidance; indeed the Cashman finding argues against acting on asymptomatic/incidental serology. Surveillance is conducted on **mosquitoes and sentinel data**, not people — NSW runs trapping and virus testing for RRV and BFV as its early-warning system.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Mortality: essentially zero.** No death attributable to BFV disease was identified in any source retrieved in this session, including national surveillance summaries, outbreak reports and reviews. There is no 5-year or 10-year survival statistic because the disease is acute and non-fatal.
- **Life expectancy:** unaffected.
- **Hospitalisation:** rare — 1 of 47 cases in the 2002 Victorian outbreak ("One case was hospitalised").

### Morbidity and function

- The principal burden is **temporary functional impairment** from polyarthralgia and fatigue over weeks to months. The Australian CDC states BFV symptoms "can impact people's quality of life and ability to work."
- **Disability outcomes:** no permanent disability, joint destruction or deformity is described in any retrieved source. Chronic symptoms, where they occur, are pain/fatigue-based rather than structurally destructive.
- **Quality-of-life measures:** **no BFV-specific EQ-5D/SF-36/PROMIS data retrieved.** This is a genuine evidence gap.
- **Economic burden:** no BFV-specific costing retrieved; a 2025 Australian scoping review reportedly found "no Australian based study assessing associated healthcare costs" for these alphaviruses. Per-patient cost figures circulating in the literature (~AU$1,100 acute + ~AU$4,400 post-acute) derive from **RRV** reviews and should not be assigned to BFV.

### Disease course

- **Complications:** none serious are documented. No secondary infection, organ failure, or neurological sequelae attributed to BFV were found.
- **Recovery potential:** **high — complete recovery is the norm.** Queensland guidance states most people recover completely within 6 months. Recovery is spontaneous and does not depend on treatment, since none is disease-modifying.
- **Chronicity:** ~10% have arthralgia/myalgia/lethargy ≥6 months (PMID 9734514) — materially better than RRV's up to ~50%.

### Prediction

- **Prognostic factors:** none validated. No study retrieved identifies predictors of prolonged BFV illness (unlike the RRV literature, where comorbid rheumatic disease and depression have been examined).
- **Prognostic biomarkers:** none identified. No FDA/BEST-listed biomarker applies.
- **Mechanistic rationale for the favourable prognosis:** the mouse-model finding that BFV replicates poorly in muscle and fails to induce TNF-α/IL-6/CCL2/arginase-1 in muscle, unlike RRV (PMID 24934444), is the best available explanation for BFV's shorter and milder musculoskeletal course — though, again, this is a cross-species inference.

---

## 12. Treatment

### Overall position

**There is no specific treatment and no antiviral.** The NSW Health protocol states the complete therapeutic position in three words under "Investigation and treatment": **"Supportive treatment only."** Under Treatment it lists "Passive immunisation: None", "Active immunisation: None", "Antibiotic prophylaxis: None". NSW Health's public fact sheet likewise states there is no specific treatment available.

### Pharmacotherapy

- **Analgesics and anti-inflammatories** for symptom control. NT Health describes medical care as aiming "to ease joint pains and swelling, and minimise fatigue and lethargy," with "Simple pain-killers may be enough for some people, while others need stronger medications to ease inflammation" ([NT Health BFV fact sheet](https://health.nt.gov.au/media/pdf/phu/cdc-factsheets/barmah-forest-virus-nt-health-factsheet.pdf)). **Note:** the retrieved Australian guidance does not name NSAIDs explicitly; "simple pain-killers"/"medications to ease inflammation" is the actual wording. Suggested NCIT concepts: *Analgesic Agent*, *Nonsteroidal Anti-inflammatory Agent* (specific NCIT codes **not verified** in this session).
- **Rest in the acute phase** is advised by Victorian guidance.
- **Pharmacogenomics:** not applicable — no genotype-guided dosing exists for any BFV-relevant therapy.

### Advanced therapeutics

- **Gene therapy, cell therapy, RNA-based therapy, targeted therapy, immunotherapy: none exist, none in trial for BFV.** No NCT-registered interventional trial for Barmah Forest virus disease was identified in this session.
- **Monoclonal antibodies:** none for BFV. (Neutralizing-antibody development is active for chikungunya, not BFV.)

### Surgical and interventional

**Not applicable.** No surgical or interventional procedure has a role.

### Supportive and rehabilitative

Symptomatic analgesia, rest, graded return to activity. No BFV-specific physiotherapy or rehabilitation protocol was retrieved; management of persistent arthralgia follows general principles.

### Experimental

- **Pentosan polysulfate (PPS).** A Griffith University patent family covers PPS administered intra-articularly or intramuscularly to reduce inflammation and cartilage damage in alphavirus infections, **naming Barmah Forest virus among the indications**, and states PPS does not reduce viral load but reduces tissue inflammation ([Google Patents MY190852A](https://patents.google.com/patent/MY190852A/en); [US application 20190255097](https://patents.justia.com/patent/20190255097)). **Critically, the supporting preclinical efficacy data are from RRV and CHIKV mouse models, not BFV** ([J Virol 2015 study, PMC4505659](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4505659)).
- **PG545 (heparan sulfate mimetic).** Reported to inhibit plaque formation by several alphaviruses **including BFV strain 2193 in vitro**, with prophylactic administration in mice reducing viral titres in target organs and lowering clinical scores. In vitro/mouse only.
- Neither has entered clinical trials for BFV.

### Treatment outcomes

- **Response rates:** not measurable — no disease-modifying therapy exists; symptomatic relief is not systematically quantified for BFV.
- **Adverse events:** those of the analgesics used; no BFV-specific FAERS signal applies.

### Treatment strategy

The algorithm is short: **confirm the diagnosis serologically → exclude differentials (especially RRV and, with travel history, chikungunya, using neutralization assays where ELISA is ambiguous) → treat symptoms → counsel the patient on expected course (recovery over weeks to months, ~10% longer) → advise mosquito-bite avoidance → reassure that reinfection is thought not to occur.** There are no combination therapies and no personalized/genotype-guided approaches.

---

## 13. Prevention

### Primary prevention

**Prevention of mosquito bites is the only effective primary prevention**, since no vaccine exists.

- **Personal protection:** avoid mosquito-prone areas especially at dusk and dawn; wear "long, loose-fitting, light-coloured clothes"; use "effective insect repellent in mosquito-prone areas" ([Better Health Channel](https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/barmah-forest-virus-disease)). NSW advises insecticide sprays, vapour-dispensing units, mosquito coils, nets and screens.
- **Domestic source reduction:** "avoiding mosquito bites and removing mosquito breeding sites around the home and property is the most effective protection" (Better Health Channel). This is especially relevant given the demonstrated competence of the container-breeding peridomestic vector *Ae. notoscriptus* (PMID 10467781).
- **Evidence of a protection gap:** 67.5% of Victorian outbreak cases reported no or only occasional repellent use — consistent with, though not proof of, a preventable fraction.

### Immunization

**None available.** NSW protocol: "Active immunisation: None"; "Passive immunisation: None". No BFV vaccine candidate in clinical development was identified in this session. (Related alphavirus vaccine activity — e.g. a Griffith-linked chikungunya vaccine licensed to Gamma Vaccines in December 2023 — does **not** cover BFV.) **This is a notable gap given BFV's status as Australia's second most common arboviral disease.**

### Secondary prevention

- **No population screening program.** Early detection has limited value because treatment is supportive. The principal "secondary prevention" benefit of accurate diagnosis is **avoiding misdiagnosis and unnecessary investigation/treatment** — and avoiding mislabelled chikungunya (PMID 38543750).
- **Genetic screening, carrier screening, PGD, prenatal testing: not applicable.**
- **Risk stratification** operates at the geographic/seasonal level (arbovirus surveillance and public warnings), not the individual level.

### Tertiary prevention

Symptom management and activity pacing to limit the functional impact of prolonged arthralgia and fatigue. No specific protocol retrieved.

### Counselling

**Genetic counselling is not applicable.** Patient counselling per the NSW protocol: "The case or relevant care-giver should be informed about the nature of the infection and the mode of transmission."

### Public health interventions

This is where the real preventive leverage lies:

- **Surveillance-triggered vector control.** NSW protocol: "Clusters of Barmah Forest disease occurring in an atypical geographical area may indicate the need for extraordinary mosquito investigation and control measures and other environmental management strategies and/or health information for the community."
- **Notification and response timing.** BFV is nationally notifiable. NSW assigns "High [priority] for cases acquired in a low/no risk area, routine for other cases," with PHU response "within three days" for confirmed cases and NCIMS entry within five working days.
- **A documented restraint on over-response:** Cashman et al. (CDI 2008) concluded "Serological notifications of BFV alone should not prompt public health action such as public warning and targeted vector control in endemic areas" — an explicit caution against acting on serology alone in endemic settings.
- **Health education:** "Educate the public living in or travelling to endemic areas to minimise exposure to mosquito bites. Information should indicate geographical location of habitats, and periods of maximum mosquito activity" (NSW protocol).
- **Isolation/restriction:** "None." Contact tracing: "Nil" / "active searching for these people is not usually indicated."
- **Environmental interventions:** saltmarsh/estuarine and freshwater wetland mosquito management; the Tasmanian outbreak investigation specifically identified "known vector species … in saltmarsh larval habitats" (PMID 37004338). Climate-informed surveillance is recommended given temperature associations (PMID 41407624) and wildlife/climate drivers (Ali MW et al., *Viruses* 2026, PMID **42797833**, DOI 10.3390/v18091001).

### Prophylaxis

No chemoprophylaxis, no immunoprophylaxis, no post-exposure prophylaxis exists.

---

## 14. Other Species / Natural Disease

### Taxonomy of hosts and vectors

| Role | Species | Identifier |
|---|---|---|
| Pathogen | *Barmah Forest virus* | **NCBITaxon:11020** |
| Pathogen genus | *Alphavirus* | **NCBITaxon:11019** |
| Vector | *Culex annulirostris* | NCBI Taxonomy ID not verified here |
| Vector | *Aedes (Ochlerotatus) vigilax* | not verified here |
| Vector | *Aedes (Ochlerotatus) camptorhynchus* | not verified here |
| Vector (experimentally competent) | *Aedes notoscriptus* | not verified here (PMID 10467781) |
| Vector | *Aedes procax*, *Verrallina funerea* | not verified here |
| Seropositive vertebrate | Horse (*Equus caballus*), cattle (*Bos taurus*), sheep (*Ovis aries*), quokka (*Setonix brachyurus*), brushtail possum (*Trichosurus vulpecula*), kangaroo (Macropodidae) | not individually verified here |

### Natural disease in other species

**Serological exposure is well documented; naturally occurring clinical disease in animals is not.** No retrieved source describes a clinical BFV syndrome in any non-human species. Specific serosurvey findings:

- **Western Australia multi-species survey (Johansen et al., *Aust J Zool* 2005):** "The overall prevalence of antibodies to BFV, SINV and TRUV was 0.4%, 0.3% and 1.6%, respectively," with BFV antibodies detected "only in quokkas (3.2%), horses (1.2%) and humans (0.9%)," and "no definitive evidence of infection with BFV in samples collected before 1992" ([CSIRO Publishing ZO03042](https://www.publish.csiro.au/zo/ZO03042)).
- **NSW south-coast survey (1982–1988):** BFV neutralising antibodies detected in kangaroo, cattle and horses ([CSIRO Publishing ZO9910001](https://www.publish.csiro.au/zo/zo9910001)).
- **Brisbane brushtail possums:** "17.6% and 10.7% of wild individuals having antibodies to RRV and BFV, respectively."
- **North Queensland horses:** a seroprevalence study concluded "exposure of horses to BFV is significant in northern Queensland" and suggested BFV should be a differential diagnosis alongside Ross River virus in horses ([JCU/Univ. Pretoria repository](https://repository.up.ac.za/handle/2263/66116)).

**Veterinary relevance:** limited and largely diagnostic — BFV warrants consideration in the differential for horses presenting with suspected alphaviral illness in endemic areas, but BFV is not established as a cause of equine disease. **No OMIA entry applies**, since OMIA catalogues inherited animal disorders.

### Comparative biology

- **Comparative pathology:** the sharpest comparison is *between viruses* rather than between host species — BFV versus RRV in mice shows BFV replicates poorly in muscle and does not produce RRV's severe myositis (PMID 24934444), mirroring the milder, shorter human course.
- **Evolutionary conservation of mechanism:** entry, replication and assembly mechanisms are conserved across the *Alphavirus* genus (ViralZone), and convergent evolution has been documented *between* RRV and BFV at homologous nsP1 and E3 sites (PMID 39411152). **Host-gene orthology (HomoloGene/Alliance) is not applicable** — there is no disease gene to find orthologs of.

### Transmission

- **Zoonotic potential:** BFV maintains an **enzootic (sylvatic) cycle between mosquitoes and vertebrate hosts**, with humans as incidental hosts — the generic structure of a zoonotic arbovirus. However, the amplifying host remains formally unidentified; the 2002 CDI report states "Relatively little is known about BF disease and its animal reservoirs."
- **Cross-species susceptibility:** serological evidence spans marsupials (quokka, possum, kangaroo) and placental mammals (horse, cattle, sheep, human), implying broad vertebrate susceptibility to infection. A caution from the closely related RRV literature: a 2018 *Parasites & Vectors* review challenged the long-assumed hierarchy that marsupials are better reservoirs than placental mammals ([doi 10.1186/s13071-018-2733-8](https://link.springer.com/10.1186/s13071-018-2733-8)) — that finding concerns RRV and should not be transferred to BFV without evidence.
- **No human-to-human transmission**; no vertical or transfusion transmission documented.

---

## 15. Model Organisms

### Model types and specific systems

**Mammalian in vivo — the only established animal model:**

Herrero LJ et al. "Characterization of Barmah Forest virus pathogenesis in a mouse model." *J Gen Virol* 2014;95(Pt 10):2146–2154. PMID **24934444**, DOI 10.1099/vir.0.064733-0. Described by its authors as **the first mouse model of BFV infection**. Design and findings:

- **Newborn Swiss outbred mice** — used for virulence comparison across BFV strains; the **BFV2193 prototype was the most virulent**, with mortality comparable to RRV.
- **C57BL/6 mice** (the standard adult immunocompetent strain used for RRV/CHIKV arthritis models) — BFV produced **delayed onset, moderate disease and early recovery**.
- **Key negative findings:** BFV replicated poorly in muscle and did not cause the severe myositis characteristic of RRV; TNF-α, IL-6, CCL2 and arginase-1 mRNAs were upregulated in RRV-infected muscle **but not** BFV-infected muscle.

**Reverse genetics — the key enabling resource:**

Omler A et al., *mBio* 2024;15(8):e0099324. PMID **38953633**, PMCID PMC11323547, DOI 10.1128/mbio.00993-24. An **infectious BFV cDNA clone** that phenocopies field isolate BFV2193, used with both mammalian and mosquito cell culture and with mice. It enabled identification of nsP4 V1911D and compensating nsP2 T1325P, and demonstrated the nsP3 nuclear localization signal's mammalian-cell specificity and its contribution to replication (including an interferon-dependent component) and to replication in mice.

**In vitro systems:** mammalian cells (Vero-type) and *Aedes albopictus* C6/36 mosquito cells are the standard pairing used to study the mammalian/mosquito host-restriction phenotype of nsP3 (PMID 38953633). Plaque-reduction assays in cell culture have been used for antiviral screening against BFV strain 2193 (PG545).

**Not available / not applicable:** knockout, knock-in, transgenic, conditional and humanized *host* genetic models are **not applicable** — there is no host disease gene. No zebrafish, *Drosophila*, *C. elegans*, yeast, organoid or iPSC model of BFV disease was identified. No IMPC/KOMP/MGI allele is relevant. No CRISPR or RNAi host-factor screen for BFV was retrieved (in contrast to the extensive CHIKV host-factor literature).

### Phenotype recapitulation

| Human feature | Mouse model | Recapitulation |
|---|---|---|
| Acute self-limiting illness with early recovery | C57BL/6: delayed onset, moderate disease, early recovery | **Good** |
| Milder/shorter course than RRV | BFV causes less severe disease than RRV in the same model | **Good — the model's principal validated output** |
| Low myotropism | BFV replicates poorly in muscle; no severe myositis | **Good**, and mechanistically informative |
| Arthralgia/arthritis | Not quantified as a joint-specific readout in the retrieved abstract | **Unclear** |
| Rash (the most BFV-distinctive human sign) | Not reported | **Not recapitulated / not assessed** |
| Chronic symptoms in ~10% | Not modelled | **Not recapitulated** |
| Lethality | High in newborn mice; not a feature of human disease | **Over-represents severity** in the neonatal model |

### Model limitations

1. The **newborn-mouse lethality model does not correspond to human disease**, which is essentially never fatal; it is a virulence-ranking tool, not a disease model.
2. The **defining human phenotypes — florid palmar rash and polyarthralgia — are not established readouts** in the published BFV model.
3. **Chronic disease is not modelled at all**, leaving the ~10% persistent-symptom group mechanistically unexplored.
4. Inbred laboratory mice cannot address **host genetic variation** in outcome, which is unstudied in humans anyway.
5. The model's most-cited results are **negative/comparative** (BFV does less than RRV), which constrains its use for intervention testing.

### Research applications

Virulence comparison across BFV strains and genotypes; dissection of viral determinants of replication and interferon antagonism via the infectious clone; comparative pathogenesis against RRV; preclinical antiviral screening (the pathway used for PG545 in vitro). The infectious clone (PMID 38953633) is the single most consequential new resource, because it converts BFV from an observational to a manipulable system.

### Model resources

No dedicated BFV model-organism database exists. Relevant repositories are **generic** (MGI/IMSR for mouse strains such as C57BL/6 and Swiss outbred; ATCC/Cellosaurus for Vero and C6/36 lines). Viral sequence resources: NCBI/RefSeq (assembly GCF_000847585.1 under NCBITaxon:11020), with 34+ genomes deposited through the Michie 2020 and Pyke 2024 studies.

---

## Evidence Summary and Curation Notes

### Evidence-type classification of key claims

| Claim | Evidence type | Key citation |
|---|---|---|
| Arthralgia 95%, lethargy 90%, rash 72.5%, headache 62.5%, myalgia 52.5%, fever 52.5%, chills 42.5% | **Human clinical** (outbreak series, n=40) | Passmore 2002, *Commun Dis Intell* 26(4):600–604 |
| ≥6-month symptoms in ~10% BFV vs up to 50% RRV | **Human clinical** (comparative review) | Flexman 1998, PMID 9734514 |
| Subclinical infection 0.23%/yr (Qld); first patient isolate | **Human clinical / epidemiologic** | Phillips 1990, PMID 2166224 |
| 19% false-positive single-IgM notifications | **Human clinical / laboratory** | Cashman 2008, CDI 32:263–266 |
| Widespread misdiagnosis of BFV/RRV as CHIKV; no RRV–BFV cross-neutralization | **Human laboratory** | Kizu 2024, PMID 38543750 |
| Seroprevalence range BFV 0.3–12.5% | **Systematic review** (78 serosurveys, 62,327 samples) | Madzokere 2022, PMID 35486651 |
| Largest epidemic 1,895 notifications (2005–06) | **Surveillance/review** | Jacups 2008, PMID 18279007 |
| First Tasmanian outbreak, 8 cases, 27 cases 1999–2019 | **Human epidemiologic** | Dyke 2023, PMID 37004338 |
| BFV poorly myotropic; no CCL2/TNF-α/IL-6 induction in muscle | **Model organism (mouse)** | Herrero 2014, PMID 24934444 |
| nsP3 NLS mammalian-specific; nsP4 V1911D / nsP2 T1325P | **In vitro + model organism** | Omler 2024, PMID 38953633 |
| E2 endodomain–capsid interaction; 6 Å cryo-EM structure | **Structural/in vitro** | Kostyuchenko 2011, PMID 21752915 |
| Genotypes G1–G3; two lineages in eastern Australia | **Computational/genomic** | Michie 2020, PMID 32640629; EID 2020 DOI 10.3201/eid2612.191747 |
| Purifying selection; convergent nsP1/E3 mutations | **Computational/genomic** (186 RRV + 88 BFV genomes) | Pyke 2024, PMID 39411152 |
| *Ae. notoscriptus* competent as urban vector | **Experimental entomology** | Watson 1999, PMID 10467781 |
| WA emergence post-1989/1992 | **Human epidemiologic** | Lindsay 1995, PMID 8903150 |
| Temperature–notification associations | **Scoping review** (30 of 406 studies) | Varghese 2026, PMID 41407624 |

### Explicit gaps in this report

The following were sought and **not retrievable** in this session, and should be recorded as *no evidence retrieved* rather than inferred: a current (2024–2025) **national** NNDSS annual BFV notification total; an Orphanet ORPHA code and a specific MeSH descriptor; a WHO-browser-confirmed ICD-11 code; BFV-specific quality-of-life instrument data; BFV-specific cost-of-illness data; prognostic factors for prolonged illness; BFV-specific human transcriptomic/proteomic/metabolomic datasets; BFV-specific cell-tropism mapping in human tissue; any registered clinical trial; any vaccine candidate; and any evidence on BFV in pregnancy or vertical transmission. Two frequently repeated figures should be treated with particular caution: the 2012–13 national count of 3,921 (inflated by pre-2016 case-definition serology and reported faulty ELISA kits) and per-patient cost estimates (derived from RRV, not BFV).

**Sources:**
- [NSW Health — Barmah Forest Virus control guideline (PDF, v1.1, 2016)](https://www.health.nsw.gov.au/Infectious/controlguideline/Documents/barmah-forest-virus.pdf)
- [Passmore et al., An outbreak of Barmah Forest virus disease in Victoria, CDI 2002;26(4):600–604](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-pubs-cdi-2002-cdi2604-htm-cdi2604v.htm)
- [Cashman et al., Barmah Forest virus serology: implications for diagnosis and public health action, CDI 2008;32:263–266](https://ojs.cdi.cdc.gov.au/index.php/cdi/article/view/1611)
- [EBI OLS4 — MONDO:0000343](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0000343)
- [ViralZone — Alphavirus (625)](https://viralzone.expasy.org/625)
- [NCBI Taxonomy — Barmah Forest virus, taxid 11020](https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=11020)
- [Emerg Infect Dis 2020;26(12) — Circulation of 2 Barmah Forest Virus Lineages in Military Training Areas, Australia](https://wwwnc.cdc.gov/eid/article/26/12/19-1747)
- [Lindsay et al., Emergence of Barmah Forest virus in Western Australia, Emerg Infect Dis 1995;1(1):22–26](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2626822/)
- [Michie et al., Phylogenetic and Timescale Analysis of Barmah Forest Virus, Viruses 2020;12(7):732](https://pmc.ncbi.nlm.nih.gov/articles/PMC7412159)
- [Diagnosis of Barmah Forest Virus Infection by a Nested Real-Time SYBR Green RT-PCR Assay, PLoS ONE 2013](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3720699/)
- [Victorian Department of Health — Barmah Forest virus disease](https://www.health.vic.gov.au/infectious-diseases/barmah-forest-virus-disease)
- [Better Health Channel — Barmah Forest virus disease](https://www.betterhealth.vic.gov.au/health/ConditionsAndTreatments/barmah-forest-virus-disease)
- [NSW Health — Barmah Forest virus fact sheet](https://www.health.nsw.gov.au/infectious/factsheets/pages/barmah_forest_virus_infection.aspx)
- [NT Health — Barmah Forest virus fact sheet](https://health.nt.gov.au/media/pdf/phu/cdc-factsheets/barmah-forest-virus-nt-health-factsheet.pdf)
- [Queensland Health — Barmah Forest virus](https://www.qld.gov.au/health/condition/infections-and-parasites/viral-infections/barmah-forest-virus)
- [Australian CDC — Barmah Forest virus infection](https://www.cdc.gov.au/diseases/barmah-forest-virus-infection)
- [NSW Arbovirus Surveillance annual report 2023–2024](https://www.health.nsw.gov.au/environment/pests/vector/Publications/nswasp-annual-report-2023-2024.pdf)
- [WA Health — Medical Entomology Quarterly Report, Oct–Dec 2024](https://www.health.wa.gov.au/~/media/Corp/Documents/Health-for/Mosquitoes/Mosquito-borne-disease-data/2024/Oct-Dec/Quarterly-Report----2024-Oct-to-December-South-Metro.pdf)
- [CDI — NNDSS annual report tables (2005; 2012–13)](https://www1.health.gov.au/internet/main/Publishing.nsf/Content/cda-cdi4001d.htm)
- [WHO WPSAR — Barmah Forest virus surveillance review](https://ojs.wpro.who.int/ojs/index.php/wpsar/article/view/161/167)
- [Johansen et al., Prevalence of neutralising antibodies to BFV, SINV, TRUV, Aust J Zool 2005](https://www.publish.csiro.au/zo/ZO03042)
- [Serological evidence of arbovirus infection in native and domesticated mammals, south coast NSW, Aust J Zool 1991](https://www.publish.csiro.au/zo/zo9910001)
- [Seroprevalence of mosquito-borne alphaviruses in horses in northern Queensland](https://repository.up.ac.za/handle/2263/66116)
- [Macrophage-derived proinflammatory factors in alphaviral arthritis (ANU)](https://researchportalplus.anu.edu.au/en/publications/macrophage-derived-proinflammatory-factors-contribute-to-the-deve/)
- [Molecular Mechanisms Involved in the Pathogenesis of Alphavirus-Induced Arthritis (PMC3771267)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3771267/)
- [Treatment of alphavirus-induced inflammation (patent MY190852A)](https://patents.google.com/patent/MY190852A/en)
- [Nictiz SNOMED CT concept 400060000 → ICD-10 A92.8 map](https://terminologie.nictiz.nl/terminology/snomed/viewConcept/400060000)
- [ICD-10-CM A92.8 reference](https://icdlist.com/icd-10/A928)
- [findacode — ICD-11 1D4Y, Other specified arthropod-borne viral fevers](https://www.findacode.com/icd-11/code-921595235/other.html)
- [Parasites & Vectors 2018 — RRV reservoir host review (doi 10.1186/s13071-018-2733-8)](https://link.springer.com/10.1186/s13071-018-2733-8)
- [MJA — Natural history of Ross River virus-induced epidemic polyarthritis](https://www.mja.com.au/journal/2002/177/7/natural-history-ross-river-virus-induced-epidemic-polyarthritis)

**Addendum — a final retrieval batch completed after the report was delivered.** It confirms several citations I had flagged as unverified and adds five sources worth folding into the knowledge-base entry. Nothing below contradicts the report; two items strengthen weakly-supported claims.

## Citations now fully verified

**Michie A et al., *Viruses* 2020;12(7):732 (PMID 32640629, PMCID PMC7412159, DOI 10.3390/v12070732)** — the genotype paper I cited from a secondary source is confirmed verbatim: "Thirty novel genome sequences were derived for this study" and "Three distinct BFV genotypes were characterised (G1-3)". It also carries a **new mechanistic datum for §6 and §11**: "RRV replicates at a significantly faster rate and to a higher, more persistent titre compared with BFV", and "the BFV population appeared more stable with less frequent emergence of novel lineages". The replication-kinetics difference is independent in-vitro support for the BFV-vs-RRV severity gap that I had resting mainly on the Herrero mouse model.

**The EID 2020 lineage dispatch now has full provenance:** Liu W et al. "Circulation of 2 Barmah Forest Virus Lineages in Military Training Areas, Australia." *Emerg Infect Dis* 2020;26(12):3061–3065, **PMID 33219791**, PMCID PMC7706964, DOI 10.3201/eid2612.191747 — "During 2017-2018, Barmah Forest virus was recovered from mosquitoes trapped in military training areas" and "from a soldier infected at 1 of these areas". This is the source of the "≈15,000 laboratory-confirmed cases over the last decade" figure in §9.

## New sources to add

1. **§9 (geography) and §3 (pediatric disease) — a documented BFV case outside Australia, in a child.** Caly L et al. "Divergent Barmah Forest Virus from Papua New Guinea." *Emerg Infect Dis* 2019;25(12):2266–2269, PMID **31742504**, PMCID PMC6874237, DOI 10.3201/eid2512.191070: "We report a case of Barmah Forest virus infection in a child from Central Province, Papua New Guinea"; "Genomic characterization of the virus showed divergent origin compared with viruses previously detected"; "supporting the hypothesis that the range of Barmah Forest virus extends beyond Australia". This upgrades my §9 statement that BFV "also circulates in Papua New Guinea" from a phylogenetic inference to a confirmed human case, and partly fills the pediatric gap I flagged.

2. **§11 — chronic rheumatic sequelae.** Suchowiecki K et al. "Persistent Joint Pain Following Arthropod Virus Infections." *Curr Rheumatol Rep* 2021;23(4):26, PMID **33847834**, PMCID PMC8042844, DOI 10.1007/s11926-021-00987-y — places Barmah Forest explicitly among alphaviruses "associated with acute and/or chronic rheumatic symptoms". A rheumatology-side citation for the ~10% persistent-symptom group.

3. **§14 — non-human vertebrates.** Ong OTW et al. "Mosquito-Borne Viruses and Non-Human Vertebrates in Australia: A Review." *Viruses* 2021;13(2):265, PMID **33572234**, PMCID PMC7915788, DOI 10.3390/v13020265 — the review-level anchor I lacked for the animal-host section, covering wildlife, livestock and companion animals.

4. **§10 — field diagnostics.** Inglis TJ et al. "Deployable Molecular Detection of Arboviruses in the Australian Outback." *Am J Trop Med Hyg* 2016;95(3):633–638, PMID **27402516**, PMCID PMC5014271, DOI 10.4269/ajtmh.15-0878 — "detected BFV, MVEV, and RRV RNA by polymerase chain reaction (PCR) assays" in a portable remote-area laboratory.

5. **§9 — vector surveillance.** Kizu J et al., *J Am Mosq Control Assoc* 2019;35(3):220–223, PMID **31647704**, DOI 10.2987/19-6821.1: "This is the 1st time that both RRV and BFV have been detected in a military training area." Also Vieira CJSP et al., *Virus Evol* 2024, PMID **39678352**, PMCID PMC11646120, DOI 10.1093/ve/veae103 — xeno-monitoring in southeast Australia recovering BFV genomes alongside RRV and Sindbis-like viruses.

**One caution carried over:** the Pyke 2024 record was returned without a PMID in this batch, though the PMID I gave in the report (39411152) was verified in an earlier batch; DOI 10.1093/ve/veae080 is confirmed in both. Every other identifier in the report stands as issued.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 146 |
| Resolved | 145 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 145 |
| On topic | 95 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/(sici)1097-0215(19981218)79:6` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC3720699` *(abstract only)*: "a useful adjunct to serologic diagnosis"
  - closest text in source: "We developed a real-time PCR assay to detect BFV in an effort to improve diagnosis early in the course of infection"
- `PMID:37004338` *(abstract only)*: "known vector species … in saltmarsh larval habitats"
  - closest text in source: "Known BFv vector species were identified in both saltmarsh and urban-fringe brackish saltmarsh larval habitats"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.3201/eid2612.191747`: "≈15,000 laboratory-confirmed cases over the last decade"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.3201/eid0101.950104`: "had only recently been introduced to Western Australia"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC2626822`: "had only recently been introduced to Western Australia"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Terms whose name was checked | 9 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000343` (9 mentions) - the report calls it "MONDO", "fetched 200, JSON from the EBI OLS4 API", "short_form MONDO_0000343", "Barmah Forest virus disease", "Mondo"; MONDO calls it **Barmah forest virus disease**
- `DOID:0050517` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **Barmah Forest virus disease**
- `MONDO:0000342` (3 mentions) - the report calls it "fetched 200, JSON"; MONDO calls it **O'nyong'nyong fever**
- `DOID:0050516` (4 mentions) - the report calls it "MONDO:equivalentTo"; DOID calls it **O'nyong-nyong fever**
- `MEDGEN:547234` (3 mentions) - the report calls it "MONDO:equivalentTo"; MEDGEN calls it **Acute abdomen**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0000343` - called "MONDO", "fetched 200, JSON from the EBI OLS4 API", "short_form MONDO_0000343", "Barmah Forest virus disease", "Mondo"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`, `ICD10CM`, `SCTID`, `UMLS`, `EXT_ID`.