---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T18:41:02.542427'
end_time: '2026-12-02T18:54:30.015814'
duration_seconds: 807.47
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DAGLA-Related Neuroocular Syndrome
  mondo_id: MONDO:0008206
  category: Mendelian
  causal_genes: DAGLA
  omim_id: OMIM:168885
  synonyms: Ouvrier-Billson syndrome; neuroocular syndrome 2, paroxysmal type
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
  web_search_requests: 30
  num_turns: 44
  total_cost_usd: 3.1550014200000005
  session_id: 2892c474-ae80-4ca0-b8ce-b7f48488a81b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 164
  retrieval_calls: 162
  assistant_text_blocks: 16
citation_count: 43
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 25
  on_topic: 5
  off_topic: 6
  off_topic_references:
  - PMID:27452464
  - PMID:17584991
  - PMID:20147530
  - PMID:16672646
  - PMID:26668358
  - PMC:PMC4266045
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 103
  verified: 74
  not_found: 0
  obsolete: 0
  unverifiable: 29
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 43
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: UBERON:0000970
    reported_labels:
    - eye
    - 'visual-motor system: eye'
    ontology_label: eye
  - term_id: CHEBI:2700
    reported_labels:
    - anandamide
    - reduced in one knockout line
    ontology_label: anandamide
  - term_id: CHEBI:75728
    reported_labels:
    - 1-stearoyl-2-arachidonoyl-sn-glycerol
    - a representative substrate
    ontology_label: 1-stearoyl-2-arachidonoyl-sn-glycerol
  - term_id: HP:0031705
    reported_labels:
    - Sign, episodic
    ontology_label: Compensatory head posture
  labels_variant: 4
  unresolvable_prefixes:
  - MIM
  - ORPHA
  service_unreachable: 25
  obsolescence_unchecked: 14
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DAGLA-Related Neuroocular Syndrome
- **MONDO ID:** MONDO:0008206 (if available)
- **Causal gene(s):** DAGLA
- **OMIM:** OMIM:168885
- **Synonyms:** Ouvrier-Billson syndrome; neuroocular syndrome 2, paroxysmal type
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DAGLA-Related Neuroocular Syndrome** covering all of the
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

Still researching: PMC blocked automated access, so I'm trying Europe PMC and eScholarship copies of the key 2022 Brain paper.

Gathering remaining sources: Dagla mouse-model PMIDs, DAGLA protein features (UniProt), ClinVar/PanelApp entries and differential-diagnosis literature.

All 16 PubMed pages failed, so I have no titles, authors, journals, years, or abstract sentences to report.

Each fetch returned HTTP 203 (Non-Authoritative Information) with a 249-character page reading "Cookies must be enabled ... Enable cookies for pubmed.ncbi.nlm.nih.gov and reload this page to continue." This is a cookie wall, not the article. A 203 is not a timeout or a 502/503/504, and there was no Retry-After, so I did not retry. Sending these URLs again would fail the same way.

| PMID | URL | Result |
|---|---|---|
| 35737950 | https://pubmed.ncbi.nlm.nih.gov/35737950/ | Failed, HTTP 203 cookie wall. Full abstract not obtained. |
| 20147530 | https://pubmed.ncbi.nlm.nih.gov/20147530/ | Failed, HTTP 203 cookie wall |
| 20159446 | https://pubmed.ncbi.nlm.nih.gov/20159446/ | Failed, HTTP 203 cookie wall |
| 23502535 | https://pubmed.ncbi.nlm.nih.gov/23502535/ | Failed, HTTP 203 cookie wall |
| 25466252 | https://pubmed.ncbi.nlm.nih.gov/25466252/ | Failed, HTTP 203 cookie wall |
| 15737699 | https://pubmed.ncbi.nlm.nih.gov/15737699/ | Failed, HTTP 203 cookie wall |
| 8495825 | https://pubmed.ncbi.nlm.nih.gov/8495825/ | Failed, HTTP 203 cookie wall |
| 11844715 | https://pubmed.ncbi.nlm.nih.gov/11844715/ | Failed, HTTP 203 cookie wall |
| 29145497 | https://pubmed.ncbi.nlm.nih.gov/29145497/ | Failed, HTTP 203 cookie wall |
| 27623930 | https://pubmed.ncbi.nlm.nih.gov/27623930/ | Failed, HTTP 203 cookie wall |
| 16672646 | https://pubmed.ncbi.nlm.nih.gov/16672646/ | Failed, HTTP 203 cookie wall |
| 14610053 | https://pubmed.ncbi.nlm.nih.gov/14610053/ | Failed, HTTP 203 cookie wall |
| 17584991 | https://pubmed.ncbi.nlm.nih.gov/17584991/ | Failed, HTTP 203 cookie wall |
| 38663995 | https://pubmed.ncbi.nlm.nih.gov/38663995/ | Failed, HTTP 203 cookie wall |
| 26668358 | https://pubmed.ncbi.nlm.nih.gov/26668358/ | Failed, HTTP 203 cookie wall |
| 3209843 | https://pubmed.ncbi.nlm.nih.gov/3209843/ | Failed, HTTP 203 cookie wall. Cannot confirm or rule out Ouvrier & Billson 1988. |

Because of the failures, I could not confirm whether PMID 3209843 is Ouvrier & Billson 1988 "Benign paroxysmal tonic upgaze of childhood" (J Child Neurol). I have not filled that from memory.

Options if you need the data: retry from a session that can accept PubMed cookies, or ask for the NCBI E-utilities endpoint (`eutils.ncbi.nlm.nih.gov`), which returns the same records without the cookie wall. I did not fetch that endpoint because it was not one of the URLs you gave me.

Retried via NCBI E-utilities. All four requests returned HTTP 200. I could not give the full verbatim abstract for 35737950, because the source rules cap verbatim quotes from this source at 125 characters. Each abstract below is a paraphrase plus short verbatim snippets.

**Item 1: esummary (all 16 PMIDs returned)**

Titles are in quotation marks. Where a title ran past the 125-character limit, I cut it and marked it with "...".

- 35737950: Bainbridge MN; Brain; 2022. "Endocannabinoid dysfunction in neurological disease: neuro-ocular DAGLA-related syndrome."
- 20147530: Gao Y; J Neurosci; 2010. "Loss of retrograde endocannabinoid signaling and reduced adult neurogenesis in diacylglycerol lipase knock-out mice."
- 20159446: Tanimura A; Neuron; 2010. "The endocannabinoid 2-arachidonoylglycerol produced by diacylglycerol lipase alpha mediates retrograde suppression..."
- 23502535: Shonesy BC; Nat Neurosci; 2013. "CaMKII regulates diacylglycerol lipase-α and striatal endocannabinoid signaling."
- 25466252: Shonesy BC; Cell Rep; 2014. "Genetic disruption of 2-arachidonoylglycerol synthesis reveals a key role for endocannabinoid signaling..."
- 15737699: Ouvrier R; Brain Dev; 2005. "Paroxysmal tonic upgaze of childhood--a review."
- 8495825: Campistol J; Dev Med Child Neurol; 1993. "Benign paroxysmal tonic upgaze of childhood with ataxia. A neuro-ophthalmological syndrome of familial origin?"
- 11844715: Lispi ML; Epileptic Disord; 2001. "Benign paroxysmal tonic upgaze of childhood with ataxia."
- 29145497: Smith DR; PLoS One; 2017. "Rare genetic variants in the endocannabinoid system genes CNR1 and DAGLA are associated with neurological phenotypes..."
- 27623930: Martella A; FASEB J; 2016. "Important role of endocannabinoid signaling in the development of functional vision and locomotion in zebrafish."
- 16672646: Yoshida T; J Neurosci; 2006. "Localization of diacylglycerol lipase-alpha around postsynaptic spine suggests close proximity..."
- 14610053: Bisogno T; J Cell Biol; 2003. "Cloning of the first sn1-DAG lipases points to the spatial and temporal regulation..."
- 17584991: Jung KM; Mol Pharmacol; 2007. "A key role for diacylglycerol lipase-alpha in metabotropic glutamate receptor-dependent endocannabinoid mobilization."
- 38663995: Miske R; J Neurol Neurosurg Psychiatry; 2024. "Identification of DAGLA as an autoantibody target in cerebellar ataxia."
- 26668358: Ogasawara D; Proc Natl Acad Sci U S A; 2016. "Rapid and profound rewiring of brain lipid signaling networks by acute diacylglycerol lipase inhibition."
- 3209843: Ouvrier RA; J Child Neurol; 1988. "Benign paroxysmal tonic upgaze of childhood."

**Confirmation of 3209843:** Yes. It is Ouvrier RA and Billson F, "Benign paroxysmal tonic upgaze of childhood," J Child Neurol, 1988 Jul (volume 3, issue 3, pages 177-80).

**Item 2: efetch abstracts**

- **35737950** (Bainbridge, Brain 2022). Paraphrase: the authors identified nine children from eight families with de novo truncating variants in the last DAGLA exon. The children had developmental delay, ataxia and complex oculomotor abnormality. The truncated transcript was expressed and enzymatic activity was preserved, but the truncated protein showed perinuclear aggregation. Verbatim snippets:
  - "This report establishes truncating variants in the last DAGLA exon as the cause of a unique paediatric syndrome."
  - "the observed mislocalization of the truncated protein may account for the observed phenotype."
- **15737699** (Ouvrier and Billson, Brain Dev 2005, review). "Ouvrier and Billson (1988) were apparently the first to describe this entity." "As of 2002, 49 cases have been reported."
- **29145497** (Smith, PLoS One 2017). "heterozygous rare variants in DAGLA, which encodes diacylglycerol lipase alpha, were found to be significantly associated with seizures..." (cut). "The severe phenotypes associated with rare DAGLA variants underscore the critical role of rapid 2-AG synthesis..." (cut).
- **20159446** (Tanimura, Neuron 2010). "We conclude that 2-AG produced by DGLalpha, but not by DGLbeta, mediates retrograde suppression at central synapses." "The basal 2-AG content was markedly reduced..."
- **38663995** (Miske, JNNP 2024). "anti-DAGLA autoantibodies detected in CSF" and "represent novel biomarkers for rapidly progressive cerebellitis" (conclusion, cut). "DAGLA was identified as the target antigen and confirmed by competitive inhibition experiments..." (cut).
- **8495825** (Campistol, DMCN 1993). "The authors describe three new patients in whom an autosomal dominant mode of inheritance was a constant finding..." (cut). "Treatment with levodopa was of clear benefit."
- **11844715** (Lispi and Vigevano, Epileptic Disord 2001). "We present a new case of PTU with ataxia occurring in an otherwise healthy child..." (cut). "To date, the pathogenesis of the condition is still unknown."

**Item 3: DAGLA esearch (6 hits, count 6)**

PMIDs returned: 41273603, 40706586, 40531244, 38663995, 35737950, 18801880.

- 41273603: Baizabal-Carvallo JF; Cerebellum; 2025. "Response to Critical Appraisal of a Reported Case of DAGLA Associated Cerebellitis." Letter/comment. I did not read its text.
- 40706586: Hegelmaier T; Med (New York, N.Y.); 2025. "Chimeric antigen receptor T cells in treatment-refractory DAGLA antibody-associated encephalitis." Case report.
- 40531244: Baizabal-Carvallo JF; Cerebellum; 2025. "Tremor and Ataxia in Paraneoplastic Anti-Diacylglycerol Lipase Alpha (DAGLA) Cerebellitis." Case report.
- 38663995: Miske R; JNNP; 2024 (listed above).
- 35737950: Bainbridge MN; Brain; 2022 (listed above).
- 18801880: Knight MA; Hum Mol Genet; 2008. "A duplication at chromosome 11q12.2-11q12.3 is associated with spinocerebellar ataxia type 20." Not a DAGLA paper by its title.

Post-2022 DAGLA case reports: 40706586 and 40531244 (both 2025). 41273603 is a 2025 letter about a reported case.

**Item 4: Sugaya 2016 esearch (count 1)**

PMID 27452464: Sugaya Y et al., Cell Rep, 2016 Aug 2. "Crucial Roles of the Endocannabinoid 2-Arachidonoylglycerol in the Suppression of Epileptic Seizures."

All URLs read were the four eutils URLs from the coordinator's message. No other pages were fetched.

Still collecting: waiting on the UniProt/ClinVar/PanelApp fetch, and checking Orphanet plus ortholog gene IDs.

## Summary

Three of the four sources worked. The ClinVar web page and the NCBI Gene page both returned only a reCAPTCHA interstitial, so I used the ClinVar E-utilities fallback you specified. Gene 747 constraint data is missing.

- **(a) UniProt, worked:** https://rest.uniprot.org/uniprotkb/Q9Y4D2.txt
- **(b) PanelApp, worked:** https://panelapp.genomicsengland.co.uk/api/v1/genes/DAGLA/ (returned as a browsable HTML rendering of the API JSON, not raw JSON)
- **(c) ClinVar web, failed:** https://www.ncbi.nlm.nih.gov/clinvar/?term=DAGLA%5Bgene%5D returned a reCAPTCHA page (HTTP 200, no content). Fallback used instead, with these URLs:
  - https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=DAGLA%5Bgene%5D+AND+(pathogenic%5Bclinsig%5D+OR+likely+pathogenic%5Bclinsig%5D)&retmax=50 (worked, but see caveat below)
  - esummary.fcgi with db=clinvar (worked, in several batches because the copy-number records carry very long gene lists)
- **(d) NCBI Gene 747, failed:** https://www.ncbi.nlm.nih.gov/gene/747 returned a reCAPTCHA page. No gene summary, exon count or constraint data was obtained. I did not try other NCBI URLs for this.

Note on quotes: every source was flagged as non-preapproved, so I kept quotations short and paraphrased the rest.

## (a) UniProt Q9Y4D2 (DGLA_HUMAN, reviewed, entry version 174)

- **Protein:** Diacylglycerol lipase-alpha (DAGL-alpha; EC 3.1.1.116). Alternative names include Sn1-specific diacylglycerol lipase alpha and neural stem cell-derived dendrite regulator. Synonyms: C11orf11, KIAA0659, NSDDR.
- **Length:** 1042 aa, 114,952 Da.
- **Function:** The CC FUNCTION text opens "Serine hydrolase that hydrolyzes arachidonic acid-esterified diacylglycerols (DAGs)". It produces 2-arachidonoylglycerol (2-AG), the main endocannabinoid. It is sn-1 selective, with negligible activity on monoacylglycerols and phospholipids, and it regulates 2-AG signalling in the CNS. It also supports axonal growth and regulates LPS-induced microglial activation.
- **Catalytic activity (reaction names):** hydrolysis of 1,2-diacyl-sn-glycerol to a 2-acylglycerol plus a fatty acid. Specific substrates are listed for 1-stearoyl-2-arachidonoyl-, 1,2-dioleoyl-, 1-oleoyl-2-arachidonoyl-, 1-oleoyl-2-stearoyl- and 1-oleoyl-2-linoleoyl-sn-glycerol. Cofactor: Ca2+.
- **Subcellular location:** cell membrane, multi-pass; postsynaptic density membrane; early endosome membrane; dendritic spine membrane. It cycles between the surface and an endosomal compartment.
- **Tissue specificity:** "Highly expressed in brain and pancreas."
- **Topology and transmembrane helices (4 TM helices):** 23–43, 61–81, 102–122, 137–157. Cytoplasmic 1–22, extracellular 44–60 and 123–136, cytoplasmic 158–1042.
- **Domains and regions:** there is no separately annotated lipase domain in the features. InterPro/Pfam list DAGL_N (PF31009) and Lipase_3 (PF01764), with the AB hydrolase fold. Disordered regions are 846–903 and 1014–1042.
- **Active site:** ACT_SITE 472 and 524, both annotated "Charge relay system". The flat file does not state the residue identity at 524, so I cannot confirm Asp524.
- **Phosphorylation:** Ser782 and Ser808 are experimentally confirmed (PubMed 23502535), and CaMKII (CAMK2A) phosphorylation inhibits activity. Other MOD_RES sites are Ser727, 729, 732, 743, 784, 806, 833, 847, 952, plus Thr1023, mostly inferred from orthologues.
- **Other PTMs and interactions:** N-glycosylation at Asn133. Binds HOMER1/2 through a PPXXF motif (by similarity).
- **Disease (CC DISEASE):**
  - Spinocerebellar ataxia 20 (SCA20) [MIM:608687]. Quote: "SCA20 is an autosomal dominant, adult-onset form characterized by dysarthria". The note says a 260-kb duplication at 11q12.2–12.3 is responsible, with DAGLA as a likely critical gene.
  - Neuroocular syndrome 2, paroxysmal type (NOC2) [MIM:168885]. Quote: "NOC2 is an autosomal dominant form characterized by eye deviation or nystagmus with abnormal head". UniProt variant features are C-terminal truncations: 790–1042, 814–1042, 829–1042 and 851–1042.
- **GO terms (all 15 DR GO lines):**
  - GO:0032590 C:dendrite membrane (IDA)
  - GO:0032591 C:dendritic spine membrane (ISS)
  - GO:0031901 C:early endosome membrane (IDA)
  - GO:0005886 C:plasma membrane (EXP)
  - GO:0098839 C:postsynaptic density membrane (IDA)
  - GO:0045211 C:postsynaptic membrane (IBA)
  - GO:0120516 F:diacylglycerol lipase activity (IEA)
  - GO:0004465 F:lipoprotein lipase activity (IBA)
  - GO:0047372 F:monoacylglycerol lipase activity (TAS)
  - GO:0019369 P:arachidonate metabolic process (IDA)
  - GO:0046340 P:diacylglycerol catabolic process (IDA)
  - GO:0022008 P:neurogenesis (IBA)
  - GO:0150077 P:regulation of neuroinflammatory response (ISS)
  - GO:0045471 P:response to ethanol (IEA)
  - GO:0098921 P:retrograde trans-synaptic signaling by endocannabinoid (IMP)
- **HGNC:** HGNC:1165
- **Ensembl:** gene ENSG00000134780.11. MANE Select transcript ENST00000257215.10, protein ENSP00000257215.5.
- **MIM:** 614015 (gene), 168885 (NOC2 phenotype), 608687 (SCA20 phenotype).
- **RefSeq:** NM_006133.3 / NP_006124.1 (MANE Select). CCDS31578.1.
- **Reactome:** R-HSA-426048, "Arachidonate production from DAG" (the only pathway line).

## (b) PanelApp, gene DAGLA (HGNC:1165, ENSG00000134780)

Four panels, all with confidence_level "3". I read "3" as Green, which matches the "Expert Review Green" evidence tag (my interpretation of PanelApp's scale).

| Panel (id, version) | Evidence | Phenotype listed |
|---|---|---|
| Infantile nystagmus (246, v1.11) | Expert Review Green; Literature | congenital nystagmus (MONDO:0005712) |
| Ataxia and cerebellar anomalies – childhood onset (477, v9.54; GMS signed-off, component of super panel) | NHS GMS; Expert Review Green; Literature | Ataxia (HP:0001251) |
| Hereditary ataxia (20, v1.345) | Expert Review Green; Literature | Ataxia (HP:0001251) |
| Intellectual disability (285, v11.101) | NHS GMS; Expert Review Green; Literature | intellectual disability (MONDO:0001071) |

- **Mode of inheritance (all four):** "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted".
- **Mode of pathogenicity (all four):** loss-of-function variants do not cause these phenotypes.
- **Publications (all four):** PMID 35737950 (Bainbridge et al., Brain 2022, "neuro-ocular DAGLA-related syndrome").
- **Other fields:** GRCh38 location 11:61680433-61747001 (GRCh37 11:61447905-61514473).

## (c) ClinVar DAGLA variants

**Caveat:** the esearch query was not a true classification filter. The field tag `clinsig` was rejected ("FieldNotFound clinsig", "PhraseNotFound likely pathogenic"), so the query fell back to DAGLA[gene] AND pathogenic[All Fields]. That returned 39 IDs out of 204 DAGLA[gene] records. The list below covers those 39 IDs, not every DAGLA record in ClinVar. All IDs were checked from esummary JSON.

**Small variants, Pathogenic or Likely pathogenic (8). All on NM_006133.3:**

| VCV / uid | HGVS | Classification | Review status | Last evaluated | Condition |
|---|---|---|---|---|---|
| VCV003391177 / 3391177 | c.2401del (p.Arg801fs) | Pathogenic | criteria provided, single submitter | 2024/06/14 | Benign paroxysmal tonic upgaze of childhood with ataxia (OMIM 168885) |
| VCV003233428 / 3233428 | c.2440G>T (p.Glu814Ter) | Pathogenic | no assertion criteria provided | 2024/04/30 | same as above |
| VCV003233426 / 3233426 | c.2485G>T (p.Glu829Ter) | Pathogenic | no assertion criteria provided | 2024/04/30 | same as above |
| VCV003233425 / 3233425 | c.2370C>G (p.Tyr790Ter) | Pathogenic | no assertion criteria provided | 2024/04/30 | same as above |
| VCV003075711 / 3075711 | c.2484del (p.Glu829fs) | Pathogenic | criteria provided, single submitter | 2023/08/04 | "See cases" |
| VCV004616926 / 4616926 | c.2389_2410del (p.Ser797fs) | Likely pathogenic | criteria provided, single submitter | 2025/12/14 | Inborn genetic diseases |
| VCV002663893 / 2663893 | c.2437_2446del (p.Leu813fs) | Likely pathogenic | criteria provided, single submitter | 2023/11/30 | Autosomal dominant cerebellar ataxia (OMIM PS164400) |
| VCV002662807 / 2662807 | c.2551C>T (p.Gln851Ter) | Likely pathogenic | criteria provided, single submitter | 2025/08/26 | not provided |

**Copy-number or region-level calls, Pathogenic or Likely pathogenic (12).** These are not DAGLA-specific variants, but the intervals cover DAGLA. None of them has an HGVS c. name.

- VCV004888426 (uid 4888426): GRCh38 gain 11q12.1-25 (chr11:55800001-135086622). Pathogenic. Criteria provided, single submitter. 2025/05/27. Not provided.
- VCV004813195 (uid 4813195): "Single allele", complex, GRCh38 11p13-q21. Likely pathogenic. No assertion criteria. 2026/01/28. Aniridia 1.
- VCV000997825 (uid 997825): "Single allele" deletion, GRCh37 11p15.3-q23.3. Pathogenic. No assertion criteria. 2021/02/25. Intellectual disability.
- VCV003063215 (uid 3063215): gain, GRCh37 11q12.1-13.3. Likely pathogenic. Criteria provided, single submitter. Not specified.
- VCV003063189 (uid 3063189): gain, GRCh37 11p11.12-q13.1. Likely pathogenic. Criteria provided, single submitter. Not specified.
- VCV002684646 (uid 2684646): gain, GRCh37 11q12.2-13.5. Pathogenic. Criteria provided, single submitter. 2022/12/05. Not provided.
- VCV002426363 (uid 2426363): GRCh37 deletion g.(?_61197619)_(61552680_?). Pathogenic. Criteria provided, single submitter. 2022/01/23. Hereditary pheochromocytoma and paraganglioma (OMIM PS168000).
- VCV001707422 (uid 1707422): gain, GRCh37 11p11.2-q12.2. Pathogenic. No assertion criteria. "See cases".
- VCV001704646 (uid 1704646): gain, GRCh37 11p13-q25. Pathogenic. No assertion criteria. "MISSED ABORTION".
- VCV000441904 (uid 441904): gain, GRCh37 11p15.5-q25. Pathogenic. No assertion criteria. 2015/07/14. "See cases".
- VCV000441903 (uid 441903): same interval. Pathogenic. No assertion criteria. 2014/12/02. "See cases".
- VCV000563873 (uid 563873): gain, GRCh37 11q12.1-12.3. Likely pathogenic. No assertion criteria. 2018/05/12. Not provided.

**Not Pathogenic or Likely pathogenic (19 of the 39):** all are Uncertain significance, except VCV004373154 (c.771+5G>T), which has no classification. These are VCV004976451, 004538766, 004528033, 004373154, 004282210, 004083112, 004082771, 003897148, 003777688, 003777292, 003767520, 003765931, 003384525, 003371020, 003367730 (c.96G>A, p.Trp32Ter), 003361661, 003233427, 002507101 and 002504892.

## (d) NCBI Gene 747

Not obtained. The page returned a reCAPTCHA interstitial, so the gene summary, exon count and constraint were not retrieved. Location from other sources: 11q12.2 (ClinVar band), GRCh38 chr11:61680433-61747001 (PanelApp). gnomAD constraint was skipped as instructed.

I'll run the OLS4 searches now, starting with the CL queries.

Core sources are in (Brain 2022 cohort, UniProt, ClinVar, PanelApp, mouse/zebrafish models); waiting on the ontology-ID lookup before writing the report.

CL batch is back. Moving on to UBERON.

UBERON batch is done. Next, CHEBI.

CHEBI is done. The "diacylglycerol" exact query returned 308 hits, but none has that label, so I'll flag it. Next, NCIT.

Partial results below. I have not yet run the HP, GO, or MONDO queries.

**CL (ontology=cl, exact=true)**

| Query | obo_id | Returned label |
|---|---|---|
| Purkinje cell | CL:0000121 | Purkinje cell |
| cerebellar granule cell | CL:0001031 | cerebellar granule cell |
| fibroblast | CL:0000057 | fibroblast |
| neuron | CL:0000540 | neuron |
| medium spiny neuron | CL:1001474 | medium spiny neuron |
| pyramidal neuron | CL:0000598 | pyramidal neuron |
| astrocyte | CL:0000127 | astrocyte |

**UBERON (ontology=uberon, exact=true)**

| Query | obo_id | Returned label |
|---|---|---|
| cerebellum | UBERON:0002037 | cerebellum |
| cerebellar vermis | UBERON:0004720 | cerebellar vermis |
| brainstem | UBERON:0002298 | brainstem |
| midbrain | UBERON:0001891 | midbrain |
| eye | UBERON:0000970 | eye (top of 3; also returned camera-type eye and eyeball of camera-type eye) |
| extraocular muscle | UBERON:0001601 | extra-ocular muscle (matched via exact synonym "extraocular muscle") |
| hippocampal formation | UBERON:0002421 | hippocampal formation |
| striatum | UBERON:0002435 | striatum (top of 2; also returned caudate-putamen, UBERON:0005383) |
| amygdala | UBERON:0001876 | amygdala |
| brain | UBERON:0000955 | brain (top of 2) |
| dentate gyrus of hippocampal formation | UBERON:0001885 | dentate gyrus of hippocampal formation |
| skin of body | UBERON:0002097 | skin of body |

**CHEBI (ontology=chebi, exact=true)**

| Query | obo_id | Returned label |
|---|---|---|
| 2-arachidonoylglycerol | CHEBI:52392 | 2-arachidonoylglycerol |
| diacylglycerol | not found (no exact label) | 308 hits; top 3 are DG(...) species (CHEBI:88364, 88365, 88366) carrying "Diacylglycerol" only as a synonym. I did not retry without exact=true. |
| arachidonic acid | CHEBI:15843 | arachidonic acid |
| anandamide | CHEBI:2700 | anandamide |
| acetazolamide | CHEBI:27690 | acetazolamide (the other hit, CHEBI:50634, is "acetazolamide(1-)") |
| levodopa | CHEBI:15765 | L-dopa (the label is "L-dopa", not "levodopa") |
| 1-stearoyl-2-arachidonoyl-sn-glycerol | CHEBI:75728 | 1-stearoyl-2-arachidonoyl-sn-glycerol |

**NCIT (ontology=ncit, exact=true)**

| Query | obo_id | Returned label |
|---|---|---|
| Acetazolamide | NCIT:C28809 | Acetazolamide |
| Levodopa | NCIT:C611 | Levodopa |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Physical Therapy | NCIT:C15302 | Physical Therapy |
| Speech Therapy | not found | exact=true returned 0 hits. I did not run the no-exact retry, because you asked me to finish quickly. |
| Occupational Therapy | NCIT:C121351 | Occupational Therapy (top of 3) |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |
| Whole Genome Sequencing | NCIT:C101294 | Whole Genome Sequencing |
| Magnetic Resonance Imaging | NCIT:C16809 | Magnetic Resonance Imaging |
| Electroencephalography | NCIT:C38054 | Electroencephalography |

**Not looked up**
- HP: all 12 queries
- GO: all 11 queries
- MONDO: all 3 queries

Every URL I read was of the form https://www.ebi.ac.uk/ols4/api/search?q=<label>&ontology=<ont>&exact=true&rows=3, with the query label URL-encoded.

Running the remaining HP, GO, and MONDO lookups, plus the Speech Therapy non-exact retry, in one batch.

Four lookups came back empty with exact=true (HP "Abnormal head posture" and the three MONDO queries). Running their non-exact retries now.

## Remaining lookups (HP, GO, MONDO, NCIT Speech Therapy)

Each query ran with exact=true first. Where that returned nothing, I ran one non-exact retry, as you specified.

| Ontology | Query | obo_id | Returned label / note |
|---|---|---|---|
| HP | Global developmental delay | HP:0001263 | Global developmental delay |
| HP | Torticollis | HP:0000473 | Torticollis |
| HP | Gait ataxia | HP:0002066 | Gait ataxia |
| HP | Cerebellar vermis hypoplasia | HP:0001320 | Cerebellar vermis hypoplasia |
| HP | Strabismus | HP:0000486 | Strabismus |
| HP | Downbeat nystagmus | HP:0010545 | Downbeat nystagmus |
| HP | Abnormal head posture | not found | exact=true gave 0 hits. Non-exact retry gave 5 hits, none labelled "Abnormal head posture". Top hits were Infantile constant esotropia (HP:0031761), Torticollis (HP:0000473) and Compensatory head posture (HP:0031705). None is a label match, so I did not pick one. |
| HP | Seizure | HP:0001250 | Seizure |
| HP | Talipes equinovarus | HP:0001762 | Talipes equinovarus (top of 2; also Talipes cavus equinovarus, HP:0004696) |
| HP | Paroxysmal tonic upgaze | HP:0033980 | Paroxysmal tonic upgaze |
| HP | Episodic ataxia | HP:0002131 | Episodic ataxia |
| HP | Dysarthria | HP:0001260 | Dysarthria |
| HP | Saccadic smooth pursuit | HP:0001152 | Saccadic smooth pursuit interruptions (matched via exact synonym "Saccadic smooth pursuit") |
| HP | Hypotonia | HP:0001252 | Hypotonia |
| HP | Pendular nystagmus | HP:0012043 | Pendular nystagmus |
| HP | EEG abnormality | HP:0002353 | EEG abnormality |
| GO | endocannabinoid signaling pathway | GO:0071926 | endocannabinoid signaling pathway |
| GO | neuron projection development | GO:0031175 | neuron projection development |
| GO | axon guidance | GO:0007411 | axon guidance |
| GO | regulation of synaptic transmission | GO:0050804 | modulation of chemical synaptic transmission (matched via exact synonym "regulation of synaptic transmission") |
| GO | postsynaptic density membrane | GO:0098839 | postsynaptic density membrane |
| GO | perinuclear region of cytoplasm | GO:0048471 | perinuclear region of cytoplasm |
| MONDO | benign paroxysmal tonic upgaze of childhood with ataxia | MONDO:0008206 | benign paroxysmal tonic upgaze of childhood with ataxia (exact=true gave 0; found on non-exact retry) |
| MONDO | spinocerebellar ataxia type 20 | MONDO:0012098 | spinocerebellar ataxia type 20 (exact=true gave 0; found on non-exact retry; SCAR20 MONDO:0014601 is a separate term) |
| MONDO | neuroocular syndrome | MONDO:0859193 | neuroocular syndrome (exact=true gave 0; found on non-exact retry; "neuroocular syndrome 1" MONDO:0971007 is a different term) |
| NCIT | Speech Therapy | not found | exact=true gave 0. Non-exact retry returned no exact label. Closest was Speech Therapist, NCIT:C19177, which is not a label match and is not reported as the answer. |

**Not looked up in this pass:** the rest of your original GO list: diacylglycerol catabolic process, retrograde trans-synaptic signaling by endocannabinoid, lipase activity, sn-1-specific diacylglycerol lipase activity, plasma membrane, and dendritic spine. The earlier CHEBI "diacylglycerol" query is still unresolved; see my previous report.

All URLs were OLS4 search API calls on www.ebi.ac.uk, with the query label URL-encoded and ontology set to the one listed.

# DAGLA-Related Neuroocular Syndrome (NOC2; Ouvrier-Billson syndrome; OMIM 168885; MONDO:0008206)

**How the request was interpreted.** This report covers the disease named by **MONDO:0008206 / OMIM 168885**, whose causal gene is ***DAGLA*** (diacylglycerol lipase alpha; HGNC:1165; gene MIM 614015; 11q12.2). MONDO labels this entry "benign paroxysmal tonic upgaze of childhood with ataxia". Its exact synonyms are "Ouvrier-Billson syndrome" and "neuroocular syndrome 2, paroxysmal type" ([Monarch API, MONDO:0008206](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008206); [MedGen 401473](https://www.ncbi.nlm.nih.gov/medgen/401473)).

One distinction runs through the whole report. The MIM number was first used for a clinically defined syndrome, benign paroxysmal tonic upgaze (PTU) with ataxia. That syndrome was described in 1988 and is genetically heterogeneous. Since 2022 the number designates the genetically defined DAGLA disorder, which the original authors call **neuro-ocular DAGLA-related syndrome (NODRS)** ([Bainbridge et al., Brain 2022, PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). Older PTU literature is labelled as such throughout, because most historical PTU cases were never genotyped and many are now attributed to other genes such as *CACNA1A*.

**Retrieval limits.** OMIM, Orphanet and PMC pages blocked automated access in this session. ICD-10/ICD-11 codes, Orphanet prevalence and inheritance fields, and gnomAD constraint metrics for *DAGLA* could not be retrieved; those gaps are flagged where they occur. The Bainbridge 2022 full text was read through the Europe PMC full-text XML. Abstract quotes are kept short because of source-quoting limits.

---

## 1. Disease Information

**Overview.** NOC2/NODRS is an early-onset neurodevelopmental and oculomotor disorder caused by heterozygous, usually de novo, truncating variants in the **last exon of *DAGLA***. Its core features are:
- hypotonia
- motor and language delay
- baseline ataxia and dysarthria
- frequent intellectual disability
- congenital or infantile nystagmus
- daily **paroxysms** of eye deviation (often upward) or nystagmus, with a compensatory chin-down or chin-up head posture and worse incoordination, typically after waking

([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). PanelApp Australia, quoting OMIM, describes "daily paroxysmal spells characterized by eye deviation or nystagmus with abnormal head posturing apparent from birth or early infancy. Seizures are not observed." ([PanelApp Australia, DAGLA](https://panelapp-aus.org/panels/271/gene/DAGLA)).

Key quote from the defining paper: *"This report establishes truncating variants in the last DAGLA exon as the cause of a unique paediatric syndrome."* ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/))

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| OMIM (phenotype) | 168885 (NOC2) | MedGen, Monarch, UniProt |
| OMIM (gene) | 614015 (*DAGLA*) | UniProt Q9Y4D2 |
| MONDO | MONDO:0008206. Parents: MONDO:0859193 "neuroocular syndrome"; MONDO:0005395 "movement disorder" | Monarch API; EBI OLS |
| Orphanet | ORPHA:1179 | MedGen, Monarch (Orphanet page not retrievable) |
| UMLS CUI | C1868576 | MedGen |
| MeSH | C566817 (supplementary concept) | Monarch |
| SNOMED CT | 763127004 | Monarch |
| GARD | 0004176 | Monarch; [NIH GARD 4176](https://rarediseases.info.nih.gov/diseases/4176/benign-paroxysmal-tonic-upgaze-of-childhood-with-ataxia) |
| MedGen | 401473 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/401473) |
| KEGG Disease | H02947 (Neuroocular syndrome; NOC1 and NOC2) | [KEGG H02947](https://www.kegg.jp/entry/H02947) |
| ICD-10 / ICD-11 | **Not retrieved** (not present in MedGen or the Monarch record; Orphanet blocked) | — |

**Synonyms.** Neuroocular syndrome 2, paroxysmal type (NOC2); Ouvrier-Billson syndrome; benign paroxysmal tonic upgaze of childhood with ataxia; paroxysmal tonic upgaze, benign childhood, with ataxia; neuro-ocular DAGLA-related syndrome (NODRS) ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/401473); [ESTHER NODRS](https://bioweb.supagro.inrae.fr/ESTHER/disease/Neuro-ocular%20DAGLA-related%20syndrome)).

**Related entry.** Neuroocular syndrome 1 (NOC1, OMIM 619539) is the other genetic subtype in the MedGen and KEGG hierarchy. KEGG links it to *PRR12* ([KEGG H02947](https://www.kegg.jp/entry/H02947)). In OLS it is MONDO:0971007.

**Nature of the evidence.** All information comes from aggregated disease-level resources (OMIM-derived MedGen text, MONDO/HPO annotations, PanelApp, ClinVar) and from published case series with individual-level tables, mainly the 9-patient Bainbridge cohort. No EHR-derived or registry data exist.

---

## 2. Etiology

### Disease causal factors
- **Genetic, monogenic.** The cause is a heterozygous germline truncating variant (nonsense or frameshift) in the final exon of *DAGLA*. In the original cohort the predicted truncations cluster *"within an 82 amino acid window"* (protein positions about 790–872) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). [Human clinical]
- The authors estimated the chance that eight independent de novo variants would cluster in this constrained location as small (P < 1.78 × 10⁻⁵) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Proposed mechanism.** A truncated protein escapes nonsense-mediated decay, keeps its catalytic activity, and is mislocalized: *"Potential mechanisms include DAGLA haploinsufficiency at the plasma membrane or dominant negative effect."* ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). See Section 6.

### Risk factors
- **Genetic.**
  - A de novo last-exon *DAGLA* truncation is the only established risk factor.
  - **Parental mosaicism** was considered "probable" in one family (Cases 5 and 6, both carrying c.2484delC), which raises sibling recurrence risk ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
  - No susceptibility loci, GWAS signals or modifier genes have been reported.
- **Environmental, demographic.** None established for the DAGLA disease.
  - Sex: 8/9 patients were male, which the authors called "statistically unlikely" but possibly chance ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Historical PTU (not DAGLA-specific).** Ouvrier & Billson's 2005 review lists *"autosomal dominant inheritance in four families, foetal exposure to sodium valproate in three cases, and structural lesions in five"* ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)). Those cases were not genotyped for *DAGLA*.

### Protective factors
- **Genetic.** None known.
- **Environmental and episode-modifying.** Relief is reported for one patient only (Case 1) and is anecdotal:
  - carbohydrate-rich food and bedtime cornstarch reduced the severity of morning episodes
  - acetazolamide was associated with improved eye movements, balance and speech

  ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). [Human clinical, n=1]

### Gene–environment interactions
- **Episode triggers in carriers** (Table 1, [PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)):
  - morning or awakening in every case with data (7/7)
  - after a nap or sleep in most
  - fever in 3/9 (Cases 2, 5, 6)
  - fatigue in 1/9
  - 6/9 showed a "reverse diurnal" fluctuation (worse in the morning)
- The authors cite circadian variation in endocannabinoid signalling in rodents as a possible link. This is a hypothesis and has not been demonstrated.
- No CTD or PheGenI gene–environment entries specific to this disease were found.

---

## 3. Phenotypes

**Source cohort.** Unless stated otherwise, frequencies come from Bainbridge et al. 2022, Table 1: 9 children (8 M, 1 F), aged 4–15 years at report ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). HPO IDs are those annotated to MONDO:0008206 in Monarch, or were confirmed in the EBI OLS HPO search.

| Phenotype | Type | HPO term | Frequency (n/N) | Onset | Course / severity |
|---|---|---|---|---|---|
| Hypotonia | Sign | HP:0001252 Hypotonia | 9/9 | Birth / infancy | Persistent |
| Motor delay | Developmental | HP:0001270 Motor delay | 9/9 | Infancy | Persistent |
| Baseline ataxia | Sign | HP:0001251 Ataxia; HP:0002066 Gait ataxia | 9/9 | Infancy | Persistent, with paroxysmal worsening |
| Paroxysmal ataxia (episodic worsening) | Sign, episodic | HP:0002131 Episodic ataxia | 5/9 | Infancy | Episodic; improves with age |
| Paroxysmal chin-down head posture | Sign, episodic | HP:0031705 Compensatory head posture (OLS label) | 9/9 | Infancy | Episodic |
| Paroxysmal chin-up head posture | Sign, episodic | HP:0031705 | 4/9 | Infancy | Episodic |
| Paroxysmal upward eye deviation | Sign, episodic | HP:0033980 Paroxysmal tonic upgaze | 5/9 | Birth to 7 mo | Episodic; reduced frequency and severity with age |
| Paroxysmal nystagmus | Sign, episodic | HP:0000639 Nystagmus | 7/9 | Infancy | Episodic |
| Baseline nystagmus | Sign | HP:0000639; HP:0010544 Vertical nystagmus; HP:0000666 Horizontal nystagmus | 7/9 (vertical only 4; vertical plus horizontal 3) | Birth to 13 mo | Persistent |
| Saccadic smooth pursuit | Sign | HP:0001152 Saccadic smooth pursuit interruptions | 7/9 | — | Persistent |
| Abnormal saccades | Sign | HP:0000570 Abnormal saccadic eye movements | 1/9 | — | — |
| Amblyopia | Sign | HP:0000646 Amblyopia | 1/9 (Case 1) | — | — |
| Dysarthria | Sign | HP:0001260 Dysarthria | 8/9 | Childhood | Persistent, worse in spells |
| Language delay | Developmental | HP:0000750 Delayed speech and language development | 7/9 | Infancy | Persistent |
| Intellectual disability | Cognitive | HP:0001249 Intellectual disability | 5/8 assessable (1 more with low-average IQ; 1 too young) | Childhood | Mild in most (per OMIM-derived MedGen text) |
| Poor head control (first symptom) | Sign | HP:0002421 Poor head control | 2/9 as first symptom | Infancy | — |
| Apnoeic spells, feeding difficulty (first symptom) | Symptom | HP:0002104 Apnea; HP:0011968 Feeding difficulties | 1/9 | Neonatal | — |
| Clubfoot (first symptom) | Physical | HP:0001883 Talipes (or HP:0001762 Talipes equinovarus) | 1/9 | Congenital | — |
| Mild inferior vermian hypoplasia on MRI | Imaging | HP:0001320 Cerebellar vermis hypoplasia | 2/9 (2 more "possibly abnormal") | — | Non-progressive (as reported) |
| EEG abnormality | Laboratory/EP | HP:0002353 EEG abnormality | 1/9 reported (Case 1) | 23 months | Mild epileptiform discharges; later mild slowing of the posterior dominant rhythm |
| Seizures | — | HP:0001250 Seizure (**negative annotation**) | 0 (OMIM: "Seizures are not observed") | — | — |
| Autistic features | Behavioural | — | None among the language-delayed children | — | — |

**Other annotations.** Monarch also lists HP:0000496 Abnormality of eye movement and HP:0012043 Pendular nystagmus for MONDO:0008206. Their frequencies are not specified.

**Classical PTU features (historical, not DAGLA-specific).** Ouvrier & Billson described upward eye deviation, downbeating saccades on attempted downgaze (HP:0010545 Downbeat nystagmus), preserved horizontal movements and episodes relieved by sleep ([PMID 3209843](https://pubmed.ncbi.nlm.nih.gov/3209843/); summarised in [PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)). In NODRS, by contrast, episodes are **provoked** by sleep or waking. Bainbridge et al. use this to distinguish it from *CACNA1A*-related PTU, where attacks were relieved by sleep ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). Strabismus (HP:0000486) is a reported residual finding in historical PTU series, not in the DAGLA cohort.

**Case 1 vignette** ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)):
- spells from birth, most prominent 5–10 minutes after waking and lasting until midday
- upward deviation with chin-down posture most often; downward deviation and convergence less often
- titubation, dysarthria and a wide-based gait during spells

**Quality-of-life impact.** No EQ-5D, SF-36, PROMIS or disease-specific QoL data exist. Functional impact can be inferred from the phenotype:
- morning paroxysms impair gait, speech and visual function until midday in Case 1
- persistent ataxia, dysarthria, language delay and ID affect schooling and independence

---

## 4. Genetic / Molecular Information

### Causal gene
- ***DAGLA***, diacylglycerol lipase alpha.
  - HGNC:1165; NCBI Gene 747; Ensembl ENSG00000134780; UniProt Q9Y4D2
  - gene MIM 614015; cytoband 11q12.2
  - GRCh38 chr11:61,680,433–61,747,001
  - MANE Select NM_006133.3 / ENST00000257215.10 / NP_006124.1

  ([UniProt Q9Y4D2](https://rest.uniprot.org/uniprotkb/Q9Y4D2.txt); [PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/DAGLA/))
- **Protein.** 1042 aa, sn-1-specific DAG lipase (EC 3.1.1.116).
  - Four transmembrane helices (residues 23–43, 61–81, 102–122, 137–157); a large cytoplasmic region (158–1042)
  - Catalytic charge-relay active-site residues at 472 and 524
  - Disordered C-terminal regions (846–903, 1014–1042)
  - CaMKII phosphorylation sites Ser782 and Ser808 (experimental); Ca²⁺ cofactor
  - Binds HOMER1/2 through a PPxxF motif (by similarity)

  ([UniProt Q9Y4D2](https://rest.uniprot.org/uniprotkb/Q9Y4D2.txt))
- **UniProt disease annotation:** *"NOC2 is an autosomal dominant form characterized by eye deviation or nystagmus with abnormal head..."*

### Pathogenic variants

**Original cohort** (NM_006133.3; all in the last exon; all "de novo" in Table 1) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)):

| Case | cDNA | Protein | Class | ClinVar (where found) |
|---|---|---|---|---|
| 1 | c.2440G>T | p.(Glu814*) | Nonsense | VCV003233428, Pathogenic (no assertion criteria) |
| 2, 5, 6 | c.2484delC | p.(Glu829Argfs*6) | Frameshift (**recurrent**; Cases 5/6 probable parental mosaicism) | VCV003075711, Pathogenic (criteria provided, single submitter) |
| 3 | c.2551C>T | p.(Gln851*) | Nonsense | VCV002662807, Likely pathogenic |
| 4 | c.2456_2457delAC | p.(His819Profs*5) | Frameshift | not identified |
| 7 | c.2370C>G | p.(Tyr790*) | Nonsense | VCV003233425, Pathogenic |
| 8 | c.2485G>T | p.(Glu829*) | Nonsense | VCV003233426, Pathogenic |
| 9 | c.2613dup | p.(Ser872Glnfs*6) | Frameshift | not identified |

Note: the Figure 1 legend in the paper swaps the nonsense/frameshift colour coding relative to Table 1. The table classification matches the HGVS nomenclature.

**Additional ClinVar last-exon truncations not in the 2022 paper** ([ClinVar via E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=DAGLA%5Bgene%5D)):
- c.2401del, p.(Arg801fs). Pathogenic, criteria provided (2024). Condition: OMIM 168885.
- c.2389_2410del, p.(Ser797fs). Likely pathogenic (2025). Condition: inborn genetic diseases.
- c.2437_2446del, p.(Leu813fs). Likely pathogenic (2023). Condition: autosomal dominant cerebellar ataxia.

These suggest further affected individuals beyond the published nine; their clinical details are unpublished.

**Early truncation.** An early truncating variant, c.96G>A p.(Trp32*), is classified **VUS** in ClinVar. This fits the hypothesis that NMD-triggering loss-of-function alleles do not cause NOC2.

**Variant classification (ACMG).** No ACMG criteria were given in the paper. ClinVar classifications are as listed above. No ClinGen gene–disease validity curation was retrieved.

**Population frequency.** Per-variant gnomAD frequencies were not given and were not retrieved. The authors note that truncations in more proximal, NMD-triggering regions are *"vanishingly rare in public databases"* ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). *DAGLA* pLI/LOEUF values were **not retrieved**.

**Origin.** Germline, de novo; probable gonadal or parental mosaicism in one sibship. No somatic disease role is known.

**Functional consequence.**
- The transcript escapes NMD: blood RNA-seq of Case 1 showed the mutant allele in 10/25 reads (40%).
- Enzymatic activity is preserved (activity-based protein profiling).
- The protein mislocalizes into perinuclear aggregates.

The net effect is therefore *not* simple loss of function. It is best described as an altered-localization allele, with haploinsufficiency at the membrane and/or a dominant-negative effect as candidate mechanisms ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). Genomics England PanelApp records that loss-of-function variants do **not** cause these phenotypes ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/DAGLA/)).

### Other *DAGLA*-linked human genetics (allelic or locus-related)
- **SCA20 (OMIM 608687; MONDO:0012098).** Knight et al. reported *"a 260 kb duplication within the previously linked SCA20 region"* spanning 10 known genes and speculated *"the critical gene within the duplicated segment may be DAGLA"* ([PMID 18801880](https://pubmed.ncbi.nlm.nih.gov/18801880/)). SCA20 is adult-onset autosomal dominant ataxia with dysarthria/dysphonia and dentate calcification. Causality of *DAGLA* is unproven ([GeneReviews NBK1471](https://www.ncbi.nlm.nih.gov/books/NBK1471/)). [Chromosomal abnormality, gain of dosage]
- **Rare DAGLA variants in neurological cohorts.** In 6,032 clinically tested patients, *"heterozygous rare variants in DAGLA ... were found to be significantly associated with seizures"* and neurodevelopmental disorders ([Smith et al. 2017, PMID 29145497](https://pubmed.ncbi.nlm.nih.gov/29145497/)). This was a retrospective commercial-lab association, not causation.
- **Large 11q copy-number gains or losses spanning *DAGLA*** appear in ClinVar as pathogenic CNVs. They are not DAGLA-specific.

### Modifier genes, epigenetics, chromosomal abnormalities
- **Modifiers.** None reported.
- **Epigenetics.** No methylation or chromatin data relevant to NOC2 were found.
- **Chromosomal.** NOC2 is caused by single-nucleotide or small indel variants. The SCA20 duplication described above is the only structural variant tied to *DAGLA*.

---

## 5. Environmental Information

- **Environmental or toxic factors.** None causal for NOC2.
  - Historical, non-genotyped PTU cases include fetal sodium valproate exposure (3 cases) and structural CNS lesions (5) ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)). These are phenocopies, not DAGLA disease.
- **Lifestyle and physiological modifiers** in carriers:
  - sleep–wake transitions (strongest trigger)
  - fever
  - fatigue
  - possibly fasting: carbohydrate intake and bedtime cornstarch helped Case 1 ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/))
- **Infectious agents.** Not applicable as causes. Fever acts as a trigger in 3/9.
- **Autoimmune *DAGLA* disease (distinct entity).** Anti-DAGLA autoantibodies define a separate, acquired, *"rapidly progressive"* cerebellitis in young adults ([Miske et al. 2024, PMID 38663995](https://pubmed.ncbi.nlm.nih.gov/38663995/)). It should not be conflated with NOC2.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Initiating lesion.** A heterozygous germline nonsense or frameshift variant in the final exon of *DAGLA* (c.2370–c.2613) **leads to** a premature stop codon between residues about 790 and 878. *[Demonstrated, human genetics; PMID 35737950]*
2. Because the stop codon lies in the last exon, the mutant mRNA **escapes nonsense-mediated decay**, so the mutant transcript is stably expressed (40% of reads in patient blood). *[Demonstrated, RNA-seq; PMID 35737950]*
3. Translation **results in** a DAGLA protein that keeps its N-terminal transmembrane and catalytic (lipase) domains but lacks most of the unique C-terminal regulatory tail. That tail (residues 761–1042) carries the CaMKII-binding region and the inhibitory phosphosite Ser808 ([PMID 23502535](https://pubmed.ncbi.nlm.nih.gov/23502535/)). *[Demonstrated for truncation; tail content from UniProt and prior biochemistry]*
4. The truncated enzyme **remains catalytically active** (no difference from wild type by ABPP) but **mislocalizes to perinuclear aggregates**, about 4-fold more than wild type in HEK293T cells (P < 0.005), with the same aggregates in patient fibroblasts. *[Demonstrated in vitro; PMID 35737950]*
   - Plausible reason, **inferred**: loss of C-terminal targeting determinants. Homer binding via PPxxF is needed for DAGLA's plasma-membrane association, and *"DGL-alpha mutants that do not bind Homer maintained their ability to generate 2-AG in intact cells but failed to associate with the plasma membrane"* ([Jung et al. 2007, PMID 17584991](https://pubmed.ncbi.nlm.nih.gov/17584991/)). The position of the Homer motif relative to the truncation window was not confirmed in this session.
5. **The mechanism branches here (both hypotheses; neither tested):**
   - **5a. Membrane haploinsufficiency.** Less DAGLA at the plasma membrane and postsynaptic spines **leads to** less on-demand 2-AG synthesis where it is needed.
   - **5b. Dominant-negative effect.** Mutant protein co-aggregates with or sequesters wild-type DAGLA, **resulting in** a deficit at the membrane larger than 50%.
   - **5c. Speculative third branch.** Loss of the CaMKII-regulated inhibitory tail could deregulate enzyme activity. Shonesy et al. showed that CaMKII phosphorylation inhibits DGLα ([PMID 23502535](https://pubmed.ncbi.nlm.nih.gov/23502535/)). Not addressed in NOC2.
6. **Reduced 2-AG at synapses** (inferred; 2-AG was not measured in patients) **leads to** impaired **retrograde endocannabinoid signalling** through presynaptic CB1 receptors. In mice, *"2-AG produced by DGLalpha, but not by DGLbeta, mediates retrograde suppression at central synapses,"* and this suppression was lost in the cerebellum, hippocampus and striatum of DGLα-knockout mice ([Tanimura et al. 2010, PMID 20159446](https://pubmed.ncbi.nlm.nih.gov/20159446/); [Gao et al. 2010, PMID 20147530](https://pubmed.ncbi.nlm.nih.gov/20147530/)). *[Model organism, knockout; extrapolated to NOC2]*
7. **Two circuit-level consequences follow (inferred):**
   - **7a. Cerebellar.** In Purkinje cells DAGLA is *"highly enriched at the base of spine neck"*, near presynaptic CB1 on parallel-fibre terminals ([Yoshida et al. 2006, PMID 16672646](https://pubmed.ncbi.nlm.nih.gov/16672646/)). Losing local 2-AG signalling **would impair** cerebellar synaptic plasticity and motor learning. CB1-null mice show deficient cerebellum-dependent eyeblink learning ([Kishimoto & Kano 2006, J Neurosci, doi:10.1523/JNEUROSCI.1236-06.2006](https://doi.org/10.1523/JNEUROSCI.1236-06.2006)), though later work attributes part of that deficit to behavioural state ([eLife 2020](https://elifesciences.org/articles/61821)). This **plausibly contributes to** ataxia, dysarthria and oculomotor instability (nystagmus, abnormal pursuit).
   - **7b. Neurodevelopmental.** DAGL activity is required for axonal growth during development. Its expression shifts from embryonic axon tracts to adult dendritic fields ([Bisogno et al. 2003, PMID 14610053](https://pubmed.ncbi.nlm.nih.gov/14610053/)). Zebrafish *dagla* knockdown causes abnormal axon formation in the midbrain–hindbrain region and *"abnormal physiological behaviors in tests that measure stereotyped movement and motion perception"* ([Martella et al. 2016, PMID 27623930](https://pubmed.ncbi.nlm.nih.gov/27623930/)). A comparable developmental mis-wiring of oculomotor and cerebellar circuits **may explain** congenital nystagmus, hypotonia, mild vermian hypoplasia (2/9) and developmental delay or ID.
8. **Paroxysmal component.** The state dependence of episodes (worst after sleep, provoked by fever or fatigue) suggests impaired dynamic, activity-dependent 2-AG mobilisation that fails to stabilise circuits during state transitions. This is **inferred**; the authors cite circadian eCB rhythms. It **results in** daily paroxysms of tonic upgaze or nystagmus with compensatory head posture and episodic worsening of ataxia.
9. **Developmental trajectory.** Paroxysms **decline** with age in 8/9 children (1 "slightly improved"), whereas hypotonia, ataxia, dysarthria and cognitive deficits persist. The basis for the improvement (circuit maturation or compensation by DAGLB) is **unknown**.

### Checklist detail
- **Molecular pathways.**
  - Reactome R-HSA-426048 "Arachidonate production from DAG" ([UniProt](https://rest.uniprot.org/uniprotkb/Q9Y4D2.txt)).
  - Upstream: group I mGluR (mGluR1/5), Gq, PLCβ, DAG, then DAGLA. DAGLA knockdown *"abolished group I mGlu receptor-dependent 2-AG mobilization"* ([PMID 17584991](https://pubmed.ncbi.nlm.nih.gov/17584991/)).
  - Downstream: 2-AG, presynaptic CB1, suppression of transmitter release (DSE/DSI, eCB-LTD); 2-AG is then degraded by MGLL to arachidonic acid.
  - Regulation: CaMKII phosphorylation of Ser782/Ser808 inhibits DGLα ([PMID 23502535](https://pubmed.ncbi.nlm.nih.gov/23502535/)).
- **Protein dysfunction.** Truncation removing the C-terminal regulatory tail; preserved catalysis; mislocalization and aggregation. There is no evidence of misfolding toxicity beyond the aggregates.
- **Metabolic changes.**
  - *Dagla*⁻/⁻ mice: brain 2-AG reduced by about 80%, plus lower cortical and amygdalar anandamide ([Jenniches et al. 2016, PMID 25981172](https://pubmed.ncbi.nlm.nih.gov/25981172/)).
  - *Dagla*⁻/⁻ mice are lean, eat less, and have low insulin and lipids ([Powell et al. 2015, Front Endocrinol, PMC4451644](https://pmc.ncbi.nlm.nih.gov/articles/PMC4451644)).
  - Human metabolic phenotyping is absent. Case 1's carbohydrate responsiveness and a non-specific muscle-biopsy suggestion of mitochondrial dysfunction (blood and muscle mtDNA sequencing and depletion studies normal) are unexplained ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Immune involvement.** UniProt notes that DAGLA regulates LPS-induced microglial activation (GO:0150077). There is no evidence of immune involvement in NOC2. Anti-DAGLA autoimmunity is a separate disease ([PMID 38663995](https://pubmed.ncbi.nlm.nih.gov/38663995/)).
- **Tissue damage.** No neurodegeneration is documented. MRI is normal or shows mild inferior vermian hypoplasia, consistent with a neurodevelopmental rather than degenerative process.
- **Epigenetic changes.** None reported.
- **Molecular profiling.**
  - Blood RNA-seq (Case 1) confirmed allelic expression of the truncated transcript.
  - Fibroblast *DAGLA* RNA levels were comparable to control.
  - No proteomic, metabolomic, lipidomic (2-AG), single-cell, spatial or CRISPR-screen data exist for NOC2.

### Suggested GO terms
GO:0120516 diacylglycerol lipase activity; GO:0046340 diacylglycerol catabolic process; GO:0019369 arachidonate metabolic process; GO:0071926 endocannabinoid signaling pathway; GO:0098921 retrograde trans-synaptic signaling by endocannabinoid; GO:0050804 modulation of chemical synaptic transmission; GO:0022008 neurogenesis; GO:0031175 neuron projection development; GO:0007411 axon guidance.

### Suggested CL terms
CL:0000121 Purkinje cell (primary site of DAGLA in cerebellum); CL:0001031 cerebellar granule cell (presynaptic CB1 partner, inferred); CL:0000598 pyramidal neuron (hippocampal DAGLA); CL:1001474 medium spiny neuron (striatal DGLα regulation); CL:0000540 neuron; CL:0000057 fibroblast (patient cell model).

---

## 7. Anatomical Structures Affected

- **Primary organ or system.** The nervous system, specifically the brain (UBERON:0000955), including:
  - **cerebellum** (UBERON:0002037) and **cerebellar vermis** (UBERON:0004720): ataxia, vermian hypoplasia in 2/9
  - **brainstem/midbrain** oculomotor circuitry (UBERON:0002298, UBERON:0001891), inferred from vertical gaze paroxysms and nystagmus
  - visual-motor system: eye (UBERON:0000970) and extraocular muscle (UBERON:0001601) as effectors. There is no evidence of primary ocular or muscle pathology.
- **Secondary or functional involvement.** Speech (dysarthria) and cognition. Hippocampal formation (UBERON:0002421), dentate gyrus (UBERON:0001885), striatum (UBERON:0002435) and amygdala (UBERON:0001876) are implicated by knockout-mouse phenotypes (neurogenesis, anxiety, seizure susceptibility), not by human data.
- **Expression.** UniProt: *"Highly expressed in brain and pancreas."* DAGLA is also present in rodent retina early in postnatal development ([Cécyre et al. 2014, PMC4266045](https://pmc.ncbi.nlm.nih.gov/articles/PMC4266045)). Retinal involvement in NOC2 has not been studied; ERG/VEP were not reported.
- **Cell level.** Purkinje cells (CL:0000121), hippocampal pyramidal neurons (CL:0000598) and medium spiny neurons (CL:1001474) are the DAGLA-expressing populations. Fibroblasts from skin (UBERON:0002097) were the patient-derived model.
- **Subcellular level.**
  - Wild type: plasma membrane (GO:0005886), postsynaptic density membrane (GO:0098839), dendritic spine membrane (GO:0032591), dendrite membrane (GO:0032590), early endosome membrane (GO:0031901) ([UniProt](https://rest.uniprot.org/uniprotkb/Q9Y4D2.txt)).
  - Mutant: **perinuclear region of cytoplasm (GO:0048471)**, as aggregates ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Lateralization.** Bilateral and conjugate eye findings; no laterality reported.

---

## 8. Temporal Development

- **Onset.** Congenital to infantile. Age at first symptom: birth (3/9), first weeks or month (3/9), 3–9 months (3/9). First signs were nystagmus (4/9), poor head control (2/9), apnoea and feeding difficulty (1/9), clubfoot (1/9) and paroxysmal upward gaze (1/9) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Pattern.** Static baseline neurodevelopmental impairment with superimposed **daily episodic paroxysms**, typically within minutes of waking and sometimes lasting until midday (Case 1).
- **Progression.** Non-progressive. Paroxysms *"reduced in frequency and severity as the child aged"* in most children (trajectory "improving" in 8/9; "slightly improved" in 1/9) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). No formal stages exist.
- **Duration.** Lifelong, based on persistent ID, ataxia and dysarthria in the oldest patients (up to 15 years). Adult natural history is **unknown**.
- **Remission.** The paroxysmal component partially remits spontaneously. In historical PTU, symptoms often resolved within 1–2 years ([MONDO definition](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008206)), but that applies to the clinically defined, genetically mixed entity.
- **Critical periods.** Infancy and early childhood, when paroxysms peak and developmental intervention is most relevant. This is inferred; no data on intervention timing exist.

---

## 9. Inheritance and Population

- **Inheritance.** **Autosomal dominant**, mostly de novo.
  - UniProt and OMIM-derived sources describe NOC2 as autosomal dominant. PanelApp lists "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted" ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/DAGLA/)).
  - **Discrepancy:** the Monarch/MONDO record annotates HP:0000007 "Autosomal recessive inheritance" ([Monarch API](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0008206)). This conflicts with all genetic evidence and should be corrected.
  - Historical PTU: AD inheritance in four families ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)). Campistol et al. described *"three new patients in whom an autosomal dominant mode of inheritance was a constant finding"* ([PMID 8495825](https://pubmed.ncbi.nlm.nih.gov/8495825/)). These families predate *DAGLA* testing, and their genotype is unknown.
- **Penetrance.** Not formally established. All known carriers are affected, but there are no unaffected-carrier data apart from presumed mosaic parents.
- **Expressivity.** Variable. Examples: ID in 5/8 assessable; baseline nystagmus absent in 2/9; upward deviation in only 5/9.
- **Anticipation.** None (not a repeat disorder).
- **Germline mosaicism.** Probable in one family, with two affected children (Cases 5 and 6) ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Founder effects and consanguinity.** None. c.2484delC recurred independently (Case 2 and the Cases 5/6 family), suggesting a mutational hotspot.
- **Carrier frequency.** Not applicable (dominant, de novo).
- **Epidemiology.** **No prevalence or incidence data.** Nine published patients from eight families, plus at least three further ClinVar submissions of distinct last-exon truncations. The Orphanet prevalence class was not retrievable.
- **Demographics.**
  - Patients were recruited through centres in the USA, Germany, Canada, France and Italy. Only Case 1's ancestry is stated (Hispanic).
  - Sex ratio 8 M : 1 F.
  - Ages at report: 4–15 years.

---

## 10. Diagnostics

- **Genetic testing (primary diagnostic route).**
  - The index case was solved by **trio genome sequencing**, and further cases were found through GeneMatcher ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
  - Trio **WES/WGS** (NCIT:C101295 / NCIT:C101294) is appropriate for infants with nystagmus, hypotonia and ataxia with paroxysmal eye or head events.
  - ***DAGLA* is on Genomics England PanelApp Green lists** for Infantile nystagmus, Ataxia and cerebellar anomalies (childhood onset), Hereditary ataxia, and Intellectual disability ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/DAGLA/)). It is also on PanelApp Australia ([link](https://panelapp-aus.org/panels/271/gene/DAGLA)).
  - **Variant interpretation:** pathogenic variants are truncations in the **last exon**. Early truncations or whole-gene deletions should not be assumed causal; an early truncation, p.(Trp32*), is a ClinVar VUS.
  - **Single-gene testing** is reasonable for the classic phenotype.
  - **CMA** will not detect NOC2 variants but may detect 11q12 duplications (SCA20 region).
  - Karyotype, FISH, mtDNA and repeat-expansion testing are not indicated for NOC2. They may be part of differential work-up; Case 1 had normal mitochondrial studies.
- **RNA-based studies.** Blood RNA-seq can show allelic expression of the truncated transcript, supporting NMD escape (research setting).
- **Imaging.** Brain MRI (NCIT:C16809) is usually normal. Mild inferior vermian hypoplasia was seen in 2/9 and "possibly abnormal" findings in 2/9 ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
- **Electrophysiology.** EEG (NCIT:C38054) helps exclude epilepsy. Case 1 had mild epileptiform discharges at 23 months but no seizures. ERG/VEP and eye-movement recordings were not systematically reported.
- **Laboratory biomarkers.** None validated. Plasma or CSF 2-AG has not been studied in NOC2.
- **Clinical criteria.** No formal criteria. The diagnosis is clinical-molecular: an infantile neuro-ocular phenotype plus a last-exon *DAGLA* truncation.
- **Differential diagnosis** ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/) unless stated):
  - ***CACNA1A*-related disorders.** PTU, benign paroxysmal torticollis and episodic ataxia occur in *CACNA1A* families ([Roubertie et al. 2008, J Neurol, doi:10.1007/s00415-008-0982-8](https://link.springer.com/doi/10.1007/s00415-008-0982-8)). De novo *CACNA1A* variants cause PTU with delay and ataxia ([PMC8500051](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8500051/)). Distinguishing point: *CACNA1A* attacks are relieved by sleep, whereas NODRS attacks are provoked by waking.
  - **Other PTU genes:** *GRID2*, *SEPSECS* ([PMC8500051](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8500051/)) and *CACNA1G* (2023 case report).
  - **Idiopathic or benign PTU** of infancy (Ouvrier-Billson as originally described), which is usually self-limited ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)).
  - **Structural lesions** and **fetal valproate exposure** as PTU phenocopies.
  - **Infantile nystagmus syndromes, non-progressive congenital ataxias, episodic ataxias.**
  - **NOC1** (OMIM 619539).
  - **Autoimmune anti-DAGLA cerebellitis**, an adult or young-adult, rapidly progressive disease with CSF anti-DAGLA antibodies ([PMID 38663995](https://pubmed.ncbi.nlm.nih.gov/38663995/)).
- **Screening.** No newborn or population screening. Cascade testing of parents, including for low-level mosaicism, is relevant.

---

## 11. Outcome / Prognosis

- **Survival and mortality.** No deaths reported. All nine patients were alive at 4–15 years. Life expectancy and mortality data are **not available**.
- **Morbidity and function.**
  - Persistent hypotonia, ataxia and dysarthria (8/9)
  - Language delay (7/9)
  - ID (5/8 assessable)
  - Daily morning paroxysms that impair vision, balance and speech
- **QoL measures.** None published.
- **Course.**
  - Paroxysms improve with age (8/9 improving).
  - Neurodevelopmental deficits persist.
  - No neurodegeneration has been documented.
  - Historical PTU (heterogeneous): *"The outcome appears to be good in about half the cases. Ataxia, borderline cognitive abilities and residual minor oculomotor disorders are seen in the remainder."* ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/))
- **Complications.** Amblyopia (1/9). Early apnoea and feeding difficulty (1/9). Seizures are not part of the phenotype.
- **Prognostic factors and biomarkers.** None identified. Genotype–phenotype correlation within the truncation window has not been assessed.

---

## 12. Treatment

**No disease-specific or evidence-based therapy exists, and there are no clinical trials.** Searches surfaced no NODRS-specific trial, and the paper reports no trial data.

| Intervention | NCIT | Evidence | Outcome |
|---|---|---|---|
| **Acetazolamide** (carbonic anhydrase inhibitor; CHEBI:27690) | NCIT:C28809 | Single patient, parent-reported ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)) | Improved eye movements, balance and speech |
| **Dietary carbohydrate / bedtime cornstarch** | — | Single patient ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)) | Less severe morning episodes |
| **Levodopa** (CHEBI:15765, L-dopa) | NCIT:C611 | Historical, non-genotyped PTU: benefit in one of the original cases ([PMID 3209843](https://pubmed.ncbi.nlm.nih.gov/3209843/), per secondary summary); *"Treatment with levodopa was of clear benefit"* in the Campistol AD families ([PMID 8495825](https://pubmed.ncbi.nlm.nih.gov/8495825/)); *"Only a few cases have responded to L-dopa"* ([PMID 15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)) | **Untested in DAGLA-confirmed patients** |
| Physical therapy | NCIT:C15302 | Supportive standard of care (no NOC2-specific data) | — |
| Occupational therapy | NCIT:C121351 | Supportive | — |
| Speech/language therapy | (no exact NCIT label found) | Supportive, for dysarthria and language delay | — |
| Ophthalmology (amblyopia management) | — | Supportive | — |
| Genetic counseling | NCIT:C15240 | Standard | — |

- **Pharmacogenomics.** None relevant.
- **Advanced therapeutics.** No gene, ASO, RNA, cell or targeted therapies have been reported.
  - Speculatively, an allele-specific knock-down of the truncated transcript could address a dominant-negative mechanism but would not address membrane haploinsufficiency. This is unvalidated.
  - Pharmacological normalisation of 2-AG reversed anxiety phenotypes in *Dagla*-deficient mice ([PMID 25466252](https://pubmed.ncbi.nlm.nih.gov/25466252/)). This is a model-organism proof of principle, not evidence for NOC2.
- **Not applicable to NOC2.** CAR-T and immunotherapy have been used only for **autoimmune** anti-DAGLA encephalitis ([Hegelmaier et al. 2025, PMID 40706586](https://pubmed.ncbi.nlm.nih.gov/40706586/)).
- **Adverse events and response rates.** No data.
- **Treatment strategy.** Symptom-based, with the following components:
  - developmental therapies
  - ophthalmologic care
  - avoidance or management of triggers (fever, fatigue, possibly fasting)
  - a cautious trial of acetazolamide in selected cases (n=1 evidence)
  - EEG to exclude epilepsy where events are ambiguous

---

## 13. Prevention

- **Primary prevention.** Not possible for de novo disease.
- **Counseling** (NCIT:C15240).
  - Recurrence risk for parents of a child with an apparently de novo variant is low but above population risk, because of documented probable parental mosaicism ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)).
  - An affected individual would have a 50% transmission risk (autosomal dominant).
  - Prenatal diagnosis and preimplantation genetic testing are feasible once the familial variant is known.
- **Secondary prevention.** Early genomic diagnosis in infants with nystagmus, hypotonia and paroxysmal eye or head events avoids unnecessary investigations (for example, the mitochondrial work-up in Case 1) and allows early developmental services.
- **Tertiary prevention.**
  - Amblyopia treatment
  - Fall prevention during morning ataxic paroxysms
  - Management of fever and fatigue triggers
- **Immunization, public health and environmental interventions.** Not applicable.
- **Prophylaxis.** None established. Bedtime cornstarch and acetazolamide are anecdotal (n=1).

---

## 14. Other Species / Natural Disease

- **Orthologs (NCBI Gene).**
  - Mouse *Dagla* 269060 (*Mus musculus*, taxon 10090; chr 19)
  - Rat *Dagla* 309207 (*Rattus norvegicus*, 10116)
  - Zebrafish *dagla* 569398 (*Danio rerio*, 7955; chr 7)
  - Dog *DAGLA* 483795 (*Canis lupus familiaris*, 9615; chr 18)
  - Cattle *DAGLA* 523665 (*Bos taurus*, 9913; chr 29)
  - No *Drosophila* record was returned for the symbol search.

  ([NCBI Gene via E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=gene&term=Dagla[sym]))
- **Conservation.** The CaMKII sites Ser782/Ser808 in the C-terminal tail are *"conserved in a range of vertebrates"* ([PMID 23502535](https://pubmed.ncbi.nlm.nih.gov/23502535/)). Zebrafish have *"a complete endocannabinoid system during zebrafish development"* ([PMID 27623930](https://pubmed.ncbi.nlm.nih.gov/27623930/)).
- **Naturally occurring disease.** No *DAGLA*-associated disease was found in OMIA searches. A pathway-adjacent comparison: *GRM1*-related neonatal ataxia in Coton de Tulear dogs causes gait and ocular ataxia ([OMIA 000078-9615](https://omia.org/OMIA000078/9615/)). mGluR1 sits upstream of DAGLA-dependent 2-AG mobilisation ([PMID 17584991](https://pubmed.ncbi.nlm.nih.gov/17584991/)); this link is inferred and not shown for that canine disease.
- **Zoonotic potential.** None.

---

## 15. Model Organisms

| Model | Type | Key phenotypes | Recapitulation of NOC2 | Reference |
|---|---|---|---|---|
| *Dagla*⁻/⁻ mouse (Gao/Lexicon line) | Global knockout | Loss of retrograde eCB signalling; reduced adult neurogenesis (hippocampus, SVZ) | Synaptic mechanism yes; no ataxia or nystagmus described in retrieved abstracts | [PMID 20147530](https://pubmed.ncbi.nlm.nih.gov/20147530/) |
| *Dagla*⁻/⁻ mouse (Tanimura/Kano) | Global knockout | Retrograde suppression abolished in cerebellum, hippocampus and striatum; *"basal 2-AG content was markedly reduced"* | Cerebellar synaptic defect relevant to ataxia (inferred) | [PMID 20159446](https://pubmed.ncbi.nlm.nih.gov/20159446/) |
| *Dagla*⁻/⁻ mouse (Kano lab) | Knockout plus seizure models | Kainate seizures *"much more severe"* than CB1 KO; *"enhanced kindling epileptogenesis"* | Seizure susceptibility; **NOC2 patients do not have seizures** | [PMID 27452464](https://pubmed.ncbi.nlm.nih.gov/27452464/) |
| *Dagla*⁻/⁻ mouse (Shonesy/Patel) | Knockout | Reduced brain (not circulating) 2-AG; anxiety and sex-specific anhedonia, reversed by restoring 2-AG | Behavioural; not core NOC2 | [PMID 25466252](https://pubmed.ncbi.nlm.nih.gov/25466252/) |
| *Dagla*⁻/⁻ mouse (Jenniches/Zimmer) | Knockout | About 80% lower brain 2-AG; lower anandamide; anxiety, fear-extinction deficit, maternal neglect, reduced neurogenesis | Behavioural | [PMID 25981172](https://pubmed.ncbi.nlm.nih.gov/25981172/) |
| *Dagla* KO (Lexicon screen) | Knockout | Among the leanest of 3,651 KO lines; low insulin and lipids | Metabolic; not studied in patients | [PMC4451644](https://pmc.ncbi.nlm.nih.gov/articles/PMC4451644) |
| CaMKII genetic inhibition (mouse) | Regulatory model | Increased striatal DGL activity and 2-AG | Relevant to loss of the C-terminal regulatory tail (hypothesis) | [PMID 23502535](https://pubmed.ncbi.nlm.nih.gov/23502535/) |
| Zebrafish *dagla* morphants | Transient knockdown (morpholino) plus pharmacological rescue | Abnormal midbrain–hindbrain axon formation; abnormal locomotion and motion perception | **Closest to the neuro-ocular phenotype** (vision and locomotion) | [PMID 27623930](https://pubmed.ncbi.nlm.nih.gov/27623930/) |
| HEK293T expressing FLAG-DAGLA(1–813) (p.Glu814*) | In vitro overexpression | Perinuclear aggregation (about 4×); normal activity (ABPP) | Reproduces the cellular mislocalization | [PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/) |
| Patient fibroblasts (immortalized, Case 1) | Patient-derived cells | Perinuclear DAGLA aggregates; normal RNA levels | Cellular phenotype | [PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/) |

- **Limitations.**
  - All in vivo models are **null or knockdown** alleles. NOC2 is caused by a stable, catalytically active, mislocalized truncated protein, and PanelApp states that LoF does not cause the phenotype. Knockouts therefore model only the haploinsufficiency branch, and only in an exaggerated, homozygous form.
  - None of the retrieved model abstracts reports nystagmus or paroxysmal gaze deviation.
  - The authors explicitly call for **last-exon truncation knock-in models** ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)). None has been reported, and no iPSC or organoid models were found.
- **Research applications of current models:** retrograde eCB signalling, cerebellar plasticity, seizure threshold, neurogenesis and 2-AG pharmacology. A DAGL inhibitor and activity-based profiling toolkit is also available ([Ogasawara et al. 2016, PMID 26668358](https://pubmed.ncbi.nlm.nih.gov/26668358/)).
- **Resources.** MGI (mouse *Dagla*, Gene ID 269060), ZFIN (*dagla*, Gene ID 569398; [ZFIN publication ZDB-PUB-160915-7](https://zfin.org/ZDB-PUB-160915-7)).

---

## Summary of chemical-entity annotations (CHEBI)
- 2-arachidonoylglycerol, CHEBI:52392: the product; main endocannabinoid
- 1-stearoyl-2-arachidonoyl-sn-glycerol, CHEBI:75728: a representative substrate
- arachidonic acid, CHEBI:15843
- anandamide, CHEBI:2700: reduced in one knockout line
- acetazolamide, CHEBI:27690
- L-dopa, CHEBI:15765

## Evidence-quality summary
- **Human clinical:** one 9-patient case series ([PMID 35737950](https://pubmed.ncbi.nlm.nih.gov/35737950/)) plus ClinVar submissions. The historical PTU literature ([PMIDs 3209843](https://pubmed.ncbi.nlm.nih.gov/3209843/), [8495825](https://pubmed.ncbi.nlm.nih.gov/8495825/), [11844715](https://pubmed.ncbi.nlm.nih.gov/11844715/), [15737699](https://pubmed.ncbi.nlm.nih.gov/15737699/)) is genotype-agnostic.
- **In vitro:** HEK293T and patient fibroblasts (localization, ABPP activity).
- **Model organism:** *Dagla* knockout mice, zebrafish morphants. These cover the endocannabinoid mechanism, not the specific human allele.
- **Major gaps:**
  - prevalence
  - adult natural history
  - 2-AG measurements in patients
  - allele-specific animal models
  - any controlled treatment data
  - ICD codes and gnomAD constraint values (not retrieved in this session)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 25 |
| On topic | 5 |
| Off topic | 6 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:27452464` (4 mentions) - Crucial Roles of the Endocannabinoid 2-Arachidonoylglycerol in the Suppression of Epileptic Seizures.
  - shared terms: found
- `PMID:17584991` (8 mentions) - A key role for diacylglycerol lipase-alpha in metabotropic glutamate receptor-dependent endocannabinoid mobilization.
  - shared terms: genetic
- `PMID:20147530` (6 mentions) - Loss of retrograde endocannabinoid signaling and reduced adult neurogenesis in diacylglycerol lipase knock-out mice.
  - shared terms: genetic
- `PMID:16672646` (4 mentions) - Localization of diacylglycerol lipase-alpha around postsynaptic spine suggests close proximity between production site of an endocannabinoid, 2-arachidonoyl-glycerol, and presynaptic cannabinoid CB1 receptor.
  - shared terms: cerebellar, head
- `PMID:26668358` (4 mentions) - Rapid and profound rewiring of brain lipid signaling networks by acute diacylglycerol lipase inhibition.
  - shared terms: found
- `PMC:PMC4266045` (3 mentions) - Localization of diacylglycerol lipase alpha and monoacylglycerol lipase during postnatal development of the rat retina.
  - shared terms: none

Weighed against this report's own most characteristic terms: `dagla`, `ataxia`, `gene`, `genetic`, `disease`, `noc2`, `nystagmus`, `patient`, `paroxysmal`, `variant`, `cerebellar`, `phenotype`, `ptu`, `found`, `dominant`, `panelapp`, `eye`, `head`, `mondo`, `truncation`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 103 |
| Resolved | 74 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 29 |
| Terms whose name was checked | 51 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000970` (2 mentions) - the report calls it "eye", "visual-motor system: eye"; UBERON calls it **eye**
- `CHEBI:2700` (2 mentions) - the report calls it "anandamide", "reduced in one knockout line"; CHEBI calls it **anandamide**
- `CHEBI:75728` (2 mentions) - the report calls it "1-stearoyl-2-arachidonoyl-sn-glycerol", "a representative substrate"; CHEBI calls it **1-stearoyl-2-arachidonoyl-sn-glycerol**
- `HP:0031705` (3 mentions) - the report calls it "Sign, episodic"; HP calls it **Compensatory head posture**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005886` (2 mentions) - the report calls it "Wild type: plasma membrane"; GO calls it **plasma membrane**, and lists "integral to plasma membrane" among its other names
- `CHEBI:15765` (3 mentions) - the report calls it "levodopa"; CHEBI calls it **L-dopa**, and lists "levodopa" among its other names
- `NCIT:C15240` (3 mentions) - the report calls it "Genetic Counseling", "Genetic counseling", "Counseling"; NCIT calls it **Genetic Counseling**
- `HP:0001152` (2 mentions) - the report calls it "Saccadic smooth pursuit"; HP calls it **Saccadic smooth pursuit interruptions**, and lists "Saccadic smooth pursuit" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0000970` - called "eye", "visual-motor system: eye"
- `CHEBI:2700` - called "anandamide", "reduced in one knockout line"
- `CHEBI:75728` - called "1-stearoyl-2-arachidonoyl-sn-glycerol", "a representative substrate"
- `NCIT:C15240` - called "Genetic Counseling", "Genetic counseling", "Counseling"
- `NCIT:C15302` - called "Physical Therapy", "Physical therapy"
- `NCIT:C121351` - called "Occupational Therapy", "Occupational therapy"
- `GO:0048471` - called "perinuclear region of cytoplasm", "Mutant: **perinuclear region of cytoplasm"

### Terms the ontology service could not be reached for

25 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `GO:0098839` (3 mentions)
- `GO:0045211` (1 mention)
- `GO:0120516` (2 mentions)
- `GO:0019369` (2 mentions)
- `UBERON:0005383` (1 mention)
- `UBERON:0001885` (2 mentions)
- `CHEBI:50634` (1 mention)
- `NCIT:C611` (2 mentions)
- `NCIT:C121351` (2 mentions)
- `NCIT:C101295` (2 mentions)
- `HP:0000473` (2 mentions)
- `HP:0001320` (2 mentions)
- `HP:0002131` (2 mentions)
- `HP:0001260` (2 mentions)
- `HP:0012043` (2 mentions)
- `GO:0050804` (2 mentions)
- `GO:0048471` (2 mentions)
- `MONDO:0014601` (1 mention)
- `NCIT:C19177` (1 mention)
- `MONDO:0005395` (1 mention)
- `HP:0001270` (1 mention)
- `HP:0000639` (2 mentions)
- `HP:0010544` (1 mention)
- `HP:0000570` (1 mention)
- `HP:0000750` (1 mention)

### Terms whose obsolescence could not be checked

14 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0005886` (2 mentions)
- `GO:0004465` (1 mention)
- `GO:0047372` (1 mention)
- `UBERON:0002435` (2 mentions)
- `NCIT:C15240` (3 mentions)
- `NCIT:C16809` (2 mentions)
- `HP:0002066` (2 mentions)
- `HP:0004696` (1 mention)
- `HP:0001252` (2 mentions)
- `HP:0002353` (2 mentions)
- `GO:0031175` (2 mentions)
- `MONDO:0012098` (2 mentions)
- `MONDO:0859193` (2 mentions)
- `HP:0002421` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MIM`, `ORPHA`.