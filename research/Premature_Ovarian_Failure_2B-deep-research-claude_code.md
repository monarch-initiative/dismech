---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T06:11:25.104619'
end_time: '2026-12-05T06:15:50.468634'
duration_seconds: 265.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Premature Ovarian Failure 2B
  mondo_id: MONDO:0010373
  category: Mendelian
  causal_genes: POF1B
  omim_id: OMIM:300604
  synonyms: premature ovarian failure 2B, X-linked recessive; premature ovarian failure
    type 2B; POF1B primary ovarian failure; primary ovarian failure caused by mutation
    in POF1B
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
  web_search_requests: 6
  num_turns: 13
  total_cost_usd: 0.7458336950000001
  session_id: 01eb0e37-c33c-42cf-b455-f6200f467e15
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 9
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC1474115
  relevance_assessed: 20
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 2
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: HP:0000786
    reported_labels:
    - 5/5 affected sisters in the index family
    ontology_label: Primary amenorrhea
  - term_id: HP:0000939
    reported_labels:
    - Proband
    ontology_label: Osteoporosis
  - term_id: HP:0000098
    reported_labels:
    - Proband 181 cm; in the HPO annotation
    ontology_label: Tall stature
  - term_id: HP:0000789
    reported_labels:
    - Expected in all; not quantified
    ontology_label: Infertility
  - term_id: UBERON:0000310
    reported_labels:
    - 'Breast: incomplete development'
    ontology_label: breast
  labels_variant: 4
  unresolvable_prefixes:
  - Orphanet
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Premature Ovarian Failure 2B
- **MONDO ID:** MONDO:0010373 (if available)
- **Causal gene(s):** POF1B
- **OMIM:** OMIM:300604
- **Synonyms:** premature ovarian failure 2B, X-linked recessive; premature ovarian failure type 2B; POF1B primary ovarian failure; primary ovarian failure caused by mutation in POF1B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Premature Ovarian Failure 2B** covering all of the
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

I've pulled the 30 PubMed records on POF1B. Next I'm getting the clinical details for the Lebanese family and the later variant reports, plus database identifiers.

# Premature Ovarian Failure 2B (POF2B; MONDO:0010373; OMIM 300604): Research Report

**Scope.** This report covers premature ovarian failure 2B (POF2B), the disorder in OMIM entry 300604. It is caused by variants in **POF1B** (POF1B actin-binding protein; gene OMIM 300603; Xq21.1). It is a different disorder from POF2A, which is caused by DIAPH2 ([NORD/MONDO summary](https://rarediseases.org/mondo-disease/premature-ovarian-failure-1/)).

**How I worked.** I searched the web and read PubMed through NCBI E-utilities, which returned all 30 PubMed records that mention POF1B. Several sources were blocked from this environment, so I could not read them: OMIM, Orphanet, ClinVar, gnomAD, MGI, PanelApp, Monarch, the NCBI Gene page, and the full text of Yuan 2021. Claims I could not check against a retrieved source are marked as such. Quotes from abstracts are verbatim but some are shortened.

**Bottom line on evidence.** The causal link between POF1B and this disease rests mainly on **one consanguineous Lebanese family** (Lacombe et al. 2006, PMID 16826525 per NCBI Gene; the E-utilities record lists it as PMID **16773570**). That paper is supported by later case reports and by cell-biology studies. Curated sources still describe POF1B's role in ovarian failure as unresolved.

---

## 1. Disease Information

**Overview.** POF2B is X-linked primary ovarian failure in 46,XX women. Women with biallelic (homozygous) POF1B variants show hypergonadotropic hypogonadism, which in the index family appeared as delayed puberty with primary amenorrhea. MedGen defines it as primary ovarian failure caused by POF1B mutations, with the gene at Xq21.1 ([MedGen 337159](https://https.ncbi.nlm.nih.gov/medgen/337159)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0010373, "premature ovarian failure 2B" | [HDR UK ontology node](https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0010373/) |
| OMIM (phenotype) | 300604 | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/337159); [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C0085215) |
| OMIM (gene) | 300603 (POF1B) | [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C0085215) |
| MedGen | 337159 | MedGen |
| GARD | 0024721 | MONDO cross-reference (search result) |
| NCBI Gene | 79983 (POF1B) | [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/79983) (page blocked; ID from URL and search snippet) |
| Orphanet | No disease-specific ORPHA code found. The PhenoDis page, which draws on Orphanet data, leaves the field blank. The broader parent group is "inherited primary ovarian failure" (Orphanet:95710, from a search snippet). | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/10424) |
| ICD-10 / ICD-11 / MeSH | Not retrieved for this subtype. Use the general primary ovarian insufficiency codes and check them in the source vocabularies. | — |

**Synonyms.** POF2B; premature ovarian failure 2B, X-linked recessive; premature ovarian failure type 2B; POF1B-related primary ovarian failure ([NORD](https://rarediseases.org/mondo-disease/premature-ovarian-failure-1/)). The gene symbol was originally an abbreviation of "premature ovarian failure 1B."

**Source of the information.** Everything here comes from disease-level resources (OMIM, MONDO, MedGen, PanelApp) and published case reports. No EHR-based or registry data exist.

---

## 2. Etiology

**Primary cause.** Germline biallelic POF1B variants.
- **Lacombe 2006 (PMID 16773570):** "All the affected family members were homozygous for the mutation, whereas the unaffected members were heterozygous." The variant is p.Arg329Gln (R329Q) in exon 10 ([PMC1474115](https://pmc.ncbi.nlm.nih.gov/articles/PMC1474115)).
- Mechanistically, the variant impairs actin binding: "the capacity of the mutant protein to bind nonmuscle actin filaments was diminished fourfold" (PMID 16773570).

**Genetic risk factors and other reports**
- **Heterozygous variant plus a structural rearrangement.** Ledig 2015 (PMID 25676666) reported a woman with POF carrying 46,X,t(X;3)(q21.1;q21.3) together with "an additional heterozygous missense mutation in the X-linked gene POF1B." The authors also state that "Homozygosity for POF1B mutations is well-known to be associated with premature ovarian failure." Skewed X-inactivation caused by the translocation was proposed to explain why a single heterozygous variant produced the phenotype (summary of abstract).
- **Breakpoint origin.** Bione 2004 (PMID 15459172) found POF1B as a gene interrupted by an X-autosome translocation breakpoint in Xq21: "we identified a new interrupted gene, POF1B." In more than 200 Italian POF patients, however, "Our findings could not demonstrate any involvement of POF1B." The earlier Bione 2000 review (PMID 11299520) had claimed that "FRAXA and POF1B, have been formally demonstrated to be responsible for POF."
- **Later sequencing cohorts**
  - Turkish primary ovarian insufficiency (POI) cohort: "Novel variants in NR5A1, PDPK1, and POF1B may necessitate further evaluation" (Oral 2019, PMID 31026518).
  - Exome study of meiotic genes in POI: "a known variant in POF1B" (Tucker 2022, PMID 34707299).
  - 46,XX complete gonadal dysgenesis: "three homozygous variants in MCM9, POF1B, and PSMC3IP" (Ding 2024, PMID 39529088). This suggests the phenotype may extend to gonadal dysgenesis, but that remains unconfirmed.
  - Chinese patient: "A novel mutation of POF1B was identified in a patient with premature ovarian failure" (Yuan 2021, Clin Genet, PMID 34423420). A 2023 Frontiers review describes a Chinese case with **p.K311T (c.932A>C)**, "adjacent to p.Arg329Gln," in a 21-year-old woman with long-term oligomenorrhea and elevated gonadotropins. The review attributes the case to "Zhang et al." ([Front Med 2023](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2023.1194865/full)). It is likely, but not confirmed, that this is the same case as Yuan 2021. Zygosity was not confirmed.
- **Copy-number variants**
  - A CNV in Chinese female infertility "overlapped the POF1B gene" (Huang 2019, PMID 31523614).
  - In diminished ovarian reserve, "BCORL1 and POF1B did not differ in copy number between DOR and control" (Furtado 2024, PMID 38995507).
- **Population context.** 4 of 92 Lebanese controls were heterozygous for R329Q, giving an estimated allele frequency of about 2.2% in Lebanon (PMC1474115).
- **Inheritance model.** OMIM notes that digenic or oligogenic inheritance may contribute to POF in general ([GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C0085215)).

**Environmental risk factors.** None are known for this Mendelian subtype. General POI causes such as chemotherapy, radiation, autoimmunity and infection are differential considerations rather than risk factors for POF2B.

**Protective factors.** None identified, genetic or environmental.

**Gene–environment interactions.** None reported. The CTD database was not queried.

---

## 3. Phenotypes

Sources are the index family (PMC1474115), HPO annotations of the OMIM clinical synopsis (from a search snippet; OMIM itself was blocked), and later case reports.

| Phenotype | Type | Onset / course | Frequency | Suggested HPO term |
|---|---|---|---|---|
| Primary amenorrhea | Clinical sign | Puberty; permanent | 5/5 affected sisters in the index family | HP:0000786 |
| Delayed puberty / incomplete breast development | Sign | Adolescence | Proband: Tanner 3 breasts at age 31 | HP:0000823 (delayed puberty) |
| Premature ovarian insufficiency | Disease feature | Puberty or young adulthood | All cases | HP:0008209 |
| Hypergonadotropic hypogonadism (high FSH and LH, low estradiol) | Laboratory | Persistent | Proband: FSH 56.7 IU/L, LH 11.5 IU/L, E2 8.9 (pre-treatment) | HP:0000815; HP:0030252 (increased FSH) |
| Osteoporosis | Sign, secondary to estrogen deficiency | Adult | Proband | HP:0000939 |
| Tall stature | Sign | Adult | Proband 181 cm; in the HPO annotation | HP:0000098 |
| Dental abnormality | Sign | Not stated | In the HPO annotation from the OMIM synopsis; details not retrieved | HP:0000164 (abnormality of the dentition) |
| Secondary amenorrhea / oligomenorrhea | Sign | Young adult | p.K311T case (oligomenorrhea at 21) | HP:0000869; HP:0000876 |
| Infertility | Clinical consequence | Adult | Expected in all; not quantified | HP:0000789 |

**Quality of life.** No QoL studies exist for POF2B. The general consequences of POI (infertility, estrogen-deficiency symptoms, bone loss) apply, but no instrument data (EQ-5D, SF-36) were found.

---

## 4. Genetic / Molecular Information

**Causal gene**
- POF1B, OMIM 300603, NCBI Gene 79983, Xq21.1 (MedGen).
- NCBI Gene summary (from a search snippet): the protein binds non-muscle actin filaments; expression is highest in skin and colon; its "role in premature ovarian failure remains to be determined."
- The protein shares homology with the myosin tail: about 42% similarity and 17% identity with perinatal myosin heavy chain 8 at the C-terminus (PMC1474115).
- The HGNC ID and UniProt accession could not be checked here.

**Pathogenic and reported variants**

| Variant | Type | Zygosity | Evidence | Notes |
|---|---|---|---|---|
| p.Arg329Gln (R329Q); "G→A" in exon 10, given as position 1123 in the abstract and np 1132 in the Results | Missense | Homozygous (5 affected women) | Segregation; actin-binding assay; tight-junction mislocalization | 2.2% allele frequency in Lebanese controls. It changes a predicted PKC phosphorylation site (S-L-R) (PMC1474115). Codon 329 corresponds to coding position c.986G>A (my own arithmetic, not checked against RefSeq). An unverified dbSNP summary links it to rs75398746 with *conflicting/uncertain/benign* ClinVar assertions. |
| p.Lys311Thr (K311T), c.932A>C | Missense | Not confirmed | Case report (Yuan 2021 / Front Med 2023 review) | The review says it is thought to impair actin binding; no direct functional data were retrieved. |
| Heterozygous missense (exact variant not retrieved) plus t(X;3)(q21.1;q21.3) | Missense plus balanced translocation | Heterozygous | Ledig 2015, PMID 25676666 | Skewed X-inactivation proposed |
| Homozygous variant in a 46,XX complete gonadal dysgenesis case | Not specified | Homozygous | Ding 2024, PMID 39529088 | Variant details not retrieved |

**ACMG / ClinVar classification.** ClinVar was blocked, so classifications were not retrieved directly. The panel ratings in the search snippets disagree: Genomics England PanelApp gives **moderate evidence**, with X-linked inheritance (biallelic in females) and complete penetrance listed ([PanelApp GEL](https://panelapp.genomicsengland.co.uk/panels/155/gene/POF1B)); PanelApp Australia gives **Amber** ([PanelApp Aus](https://panelapp-aus.org/panels/4455/gene/POF1B/)).

**Allele frequency.** R329Q is at 2.2% in Lebanese controls (PMC1474115). gnomAD was not accessible. A frequency this high in one population is hard to reconcile with a fully penetrant pathogenic allele. It is a key reason the gene–disease link remains uncertain.

**Origin.** Germline. POF1B appears in somatic cancer-expression studies (for example HCC, PMID 42460258; ovarian mucinous tumours, PMID 26535987), but these have nothing to do with POF2B.

**Functional consequence.** Partial loss of function (hypomorphic), based on reduced F-actin binding and lost tight-junction targeting.

**Modifier genes and epigenetics.** None known. X-inactivation skewing is a possible modifier in heterozygous carriers (PMID 25676666).

**Chromosomal abnormalities**
- X-autosome translocations with Xq21 breakpoints that disrupt POF1B (PMID 15459172; PMID 25676666).
- Xq21 is the classic "critical region" for POF.
- A 14.8 Mb Xq13.2–q21.31 duplication that includes POF1B was found in a male fetus with multiple anomalies (PMID 23973723). It is not an ovarian phenotype.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors to POF2B. This section does not apply to this Mendelian form.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Germline biallelic POF1B missense variant** (for example R329Q, in the region next to the myosin-tail-like C-terminus) **leads to** a POF1B protein with altered structure. One possible contributor is loss of a predicted PKC phosphorylation site; this is inferred (PMC1474115).
2. The altered protein **results in a fourfold reduction in binding to nonmuscle F-actin**: 48% binding for wild type vs 12% for R329Q, P = .0024. This is demonstrated in vitro (PMID 16773570).
3. Reduced actin binding **leads to loss of POF1B at tight junctions** in polarized epithelial cells. The original abstract states that POF1B's tight-junction localization "was lost by the POF1B R329Q variant associated with POF." This is demonstrated in MDCK cells (Padovano 2011, PMID 21940798).
   - **Branch A (epithelia, demonstrated in vitro):** loss of POF1B function **leads to** defective tight-junction assembly and monolayer organization (PMID 21940798). It also **leads to** fewer and smaller desmosomes with defective cell adhesion (Crespi 2015, PMID 25084053, after knockdown in Caco-2 and HaCaT cells).
   - **Branch B (ovary, inferred and not demonstrated):** impaired actin-cytoskeleton or junctional function in germ cells or follicle cells **is proposed to lead to** defective germ-cell division or follicle development. Lacombe et al. suggested "a role for POF1B in germ-cell division" (PMC1474115 summary).
4. Branch B **is presumed to result in** a reduced or prematurely depleted follicle pool (inferred; no human ovarian histology exists).
5. Follicle depletion **leads to** loss of ovarian estradiol and inhibin. Loss of negative feedback then **results in** high FSH and LH (hypergonadotropic hypogonadism; demonstrated biochemically in the proband).
6. Estrogen deficiency **results in** delayed or incomplete puberty and primary amenorrhea. It also leads to failure of epiphyseal closure, which possibly explains the tall stature (inferred), and to osteoporosis (observed in the proband).

**Key caveat.** In the mouse, Pof1b expression is detected in the epidermis and gut epithelium but *not* in the adult ovary (MGI/GXD annotations of Rizzolio 2007, PMID 17123869). So how POF1B causes ovarian failure is still an open question. Possibilities are a role in fetal oocytes, a role in ovarian or follicular epithelia, or a non-causal association.

### Checklist detail
- **Pathways and processes:** actin cytoskeleton organization; tight-junction and desmosome assembly; epithelial apico-basal polarity. No KEGG pathway was retrieved.
- **Suggested GO terms:** actin filament binding (GO:0051015); bicellular tight junction assembly (GO:0070830); establishment of epithelial cell polarity (GO:0090162); cell–cell adhesion (GO:0098609); cell components desmosome (GO:0030057) and bicellular tight junction (GO:0005923); ovarian follicle development (GO:0001541; inferred link).
- **Cell types (CL):** oocyte (CL:0000023) and granulosa cell (CL:0000501), both putative; keratinocyte (CL:0000312) and intestinal epithelial cell (CL:0002563), where POF1B is expressed and its function is shown.
- **Expression:** "highly and specifically expressed in the granular layer of the epidermis"; "Pof1b expression is activated in the external layers of the epidermis just prior to formation of the EPB" (PMID 17123869). Padovano 2011 shows "colocalisation of POF1B with markers of both adherens and tight junctions in human jejunum" (PMID 21940798).
- **Not studied:** metabolic changes, immune involvement, epigenetics, omics profiling, single-cell data, spatial data, and CRISPR screens all have no data specific to POF2B.

---

## 7. Anatomical Structures Affected

- **Primary organ:** ovary (UBERON:0000992), bilaterally. **Body system:** endocrine/reproductive.
- **Secondary effects:**
  - Skeleton: osteoporosis (UBERON:0001474, bone element).
  - Breast: incomplete development (UBERON:0000310).
  - Uterus: estrogen-deficient.
  - Hypothalamic–pituitary axis: reactive rise in gonadotropins.
- **Tissues where POF1B is expressed** (not clinically affected in reported patients): epidermis granular layer (UBERON:0002069 stratum granulosum), hair inner root sheath, oro-pharyngeal and gastrointestinal epithelium, and jejunum (UBERON:0002115) (PMID 17123869; PMID 21940798).
- **Subcellular:** actin cytoskeleton (GO:0015629), tight junction, adherens junction (GO:0005912), desmosome.
- **Lateralization:** bilateral (systemic ovarian failure).

---

## 8. Temporal Development

- **Onset:** at puberty, with primary amenorrhea and delayed puberty (index family). The p.K311T case presented in young adulthood with oligomenorrhea. The authors of the index paper proposed that the difference between primary and secondary amenorrhea may explain conflicting association results (PMC1474115).
- **Pattern and course:** insidious, chronic and lifelong. No disease stages are defined.
- **Remission:** none reported. Spontaneous ovarian activity has not been documented for POF2B.
- **Critical window:** before follicle depletion, when fertility preservation might be considered. This is inferred; no POF2B-specific data exist.

---

## 9. Inheritance and Population

- **Inheritance:** X-linked recessive. Disease in females requires biallelic variants; heterozygous carriers were unaffected in the index family (PMID 16773570). The phenotype of hemizygous males has not been described.
- **Penetrance and expressivity:** PanelApp lists penetrance as "complete" (search snippet). In practice, penetrance is uncertain given the 2.2% allele frequency in Lebanese controls. Expressivity appears to vary, from primary amenorrhea to secondary oligomenorrhea and possibly 46,XX gonadal dysgenesis.
- **Consanguinity:** central. The index family had consanguineous parents (likely first cousins), and the locus was mapped by homozygosity mapping to Xq21.1–q21.33 (PMC1474115).
- **Founder effect:** possible for R329Q in Lebanon (2.2% allele frequency; about 0.048% predicted homozygosity rate).
- **Anticipation and germline mosaicism:** not applicable or not reported.
- **Prevalence:** unknown. It is extremely rare, with about 2–5 families or individuals reported. No Orphanet prevalence figure exists.
- **Geography:** Lebanon, Italy (a breakpoint case and a non-associated cohort), Germany (Ledig), Turkey, China, Australia (Tucker cohort).
- **Sex ratio:** female-only phenotype as described.

---

## 10. Diagnostics

- **Laboratory:** elevated FSH (POI is generally defined as FSH >25 IU/L on two occasions, a general POI convention not specific to POF2B), elevated LH, low estradiol, low AMH. Karyotype 46,XX in the proband.
- **Imaging:** pelvic ultrasound to assess the ovaries and uterus, and DXA to assess bone density. No POF2B-specific imaging data exist.
- **Genetic testing**
  - Karyotype first, to detect X-chromosome abnormalities and Xq21 translocations.
  - FMR1 premutation testing to exclude POF1.
  - Then a multigene POI panel or exome. POF1B appears on the Genomics England "Primary ovarian insufficiency" panel 155 and the Australian panel 4455.
  - CMA may detect deletions or duplications involving Xq21 (PMID 31523614).
  - FISH or breakpoint mapping is useful when a translocation is present (PMID 15459172; PMID 25676666).
  - X-inactivation studies can help in heterozygous carriers with rearrangements.
- **Differential diagnosis:** FMR1 premutation (POF1); POF2A (DIAPH2); BMP15 and FIGF-related POF; Turner syndrome; meiotic-gene POI (MCM8/9, STAG3, HFM1); 46,XX gonadal dysgenesis; autoimmune or iatrogenic POI.
- **Screening:** no newborn or population screening exists. Cascade testing of sisters is possible.

---

## 11. Outcome / Prognosis

- **Survival:** no mortality data exist. Life expectancy is not expected to be reduced in itself, but this has not been studied.
- **Morbidity:** infertility, and estrogen-deficiency complications such as osteoporosis (seen in the proband).
- **Recovery:** no spontaneous recovery has been reported.
- **Prognostic factors and biomarkers:** none established.

---

## 12. Treatment

No disease-specific treatment exists. Management follows standard POI care; no POF2B-specific trials were found.
- **Hormone replacement therapy (estrogen with progestin)** to induce puberty and protect bone. NCIT terms: Hormone Replacement Therapy; Estrogen Replacement Therapy. The index proband's hormones were reported "before treatment," which implies she received hormone therapy.
- **Oocyte donation / IVF** for fertility (NCIT: In Vitro Fertilization).
- **Bone health:** calcium, vitamin D (CHEBI:28940 for cholecalciferol class), and weight-bearing exercise.
- **Psychological support.**
- **Not available:** gene, cell or RNA therapies, and pharmacogenomic data. No NCT trials specific to POF2B were identified; ClinicalTrials.gov was not reachable.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous families with a known variant. Carrier testing of female relatives and preimplantation or prenatal testing are possible options.
- **Secondary prevention:** early diagnosis in at-risk sisters, which could allow fertility preservation (oocyte cryopreservation) before follicle depletion. This is inferred.
- **Tertiary prevention:** HRT to prevent osteoporosis and cardiovascular effects of estrogen deficiency.
- **Not applicable:** vaccines, public-health measures and environmental interventions.

---

## 14. Other Species / Natural Disease

- **Orthologs:** POF1B is conserved in mammals. Mouse *Pof1b* has a documented expression pattern (PMID 17123869). Ortholog gene IDs were not retrieved because NCBI Gene was blocked.
- **Animals:** no naturally occurring ovarian disease linked to POF1B has been reported (OMIA not queried successfully). POF1B appears in candidate-gene lists from selection scans in a dwarf chicken breed (PMID 41751104), with no reproductive phenotype linked to it.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

- **Mouse:**
  - Expression study only: epidermal granular layer, inner root sheath, gastrointestinal epithelium; expressed at E16.5 skin; not detected in adult ovary (PMID 17123869; MGI GXD records).
  - No *Pof1b* knockout or knock-in with an ovarian phenotype was found in the retrieved literature. MGI could not be accessed, so a model's existence cannot be ruled out.
- **Cell models:**
  - MDCK cells stably expressing wild-type or R329Q human POF1B, for tight-junction and polarity studies (PMID 21940798).
  - Caco-2 and HaCaT knockdown models, for desmosome and adhesion studies (PMID 25084053).
- **Limitations:** no model reproduces ovarian failure. The models address only epithelial junction biology.
- **Research gap:** a *Pof1b* knockout or knock-in mouse with an ovarian assessment is needed to establish whether the gene causes the disease.

---

## Key Evidence Items

| PMID | Type | Key quote |
|---|---|---|
| 16773570 | Human genetics + in vitro | "All the affected family members were homozygous for the mutation, whereas the unaffected members were heterozygous." |
| 16773570 | In vitro | "the capacity of the mutant protein to bind nonmuscle actin filaments was diminished fourfold" |
| 21940798 | In vitro / human tissue | "colocalisation of POF1B with markers of both adherens and tight junctions in human jejunum" |
| 25084053 | In vitro | "endogenous POF1B colocalized with desmoplakin at desmosome plaques"; "Desmosome alterations were associated with defects in cell adhesion" |
| 17123869 | Mouse expression | "highly and specifically expressed in the granular layer of the epidermis" |
| 15459172 | Human cohort (negative) | "Our findings could not demonstrate any involvement of POF1B" |
| 25676666 | Human case | "Homozygosity for POF1B mutations is well-known to be associated with premature ovarian failure." |
| 34423420 | Human case | "A novel mutation of POF1B was identified in a patient with premature ovarian failure." |
| 39529088 | Human cohort | "three homozygous variants in MCM9, POF1B, and PSMC3IP" |

## Sources
- [Lacombe et al. 2006, AJHG (PMC1474115)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1474115)
- [MedGen 337159](https://https.ncbi.nlm.nih.gov/medgen/337159)
- [GTR condition C0085215](https://https.ncbi.nlm.nih.gov/gtr/conditions/C0085215)
- [NCBI Gene 79983](https://www.ncbi.nlm.nih.gov/gene/79983)
- [GeneCards POF1B](https://www.genecards.org/card/POF1B)
- [Genomics England PanelApp, POI panel](https://panelapp.genomicsengland.co.uk/panels/155/gene/POF1B)
- [PanelApp Australia](https://panelapp-aus.org/panels/4455/gene/POF1B/)
- [HDR UK MONDO node](https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0010373/)
- [PhenoDis POF2B](https://iegext02.helmholtz-munich.de/phenodis/disease/show/10424)
- [NORD/MONDO](https://rarediseases.org/mondo-disease/premature-ovarian-failure-1/)
- [Frontiers in Medicine 2023 review](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2023.1194865/full)
- [PubMed 17123869 (Rizzolio 2007)](https://www.pubmed.gov/17123869/)
- [MGI GXD assay](https://www.informatics.jax.org/assay/MGI:3710570)
- [PubMed 34423420](https://ncbi.nlm.nih.gov/pubmed/34423420)
- [Univ. Milan thesis on POF1B](https://air.unimi.it/bitstream/2434/232408/2/phd_unimi_R09284.pdf)
- NCBI E-utilities PubMed records for all PMIDs cited above (esearch term "POF1B", 30 records)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 20 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC1474115` *(abstract only)*: "a role for POF1B in germ-cell division"
  - closest text in source: "We found that the capacity of the mutant protein to bind nonmuscle actin filaments was diminished fourfold compared with the wild type, suggesting a function of POF1B in germ-cell division"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 11 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000786` (1 mention) - the report calls it "5/5 affected sisters in the index family"; HP calls it **Primary amenorrhea**
- `HP:0000939` (1 mention) - the report calls it "Proband"; HP calls it **Osteoporosis**
- `HP:0000098` (1 mention) - the report calls it "Proband 181 cm; in the HPO annotation"; HP calls it **Tall stature**
- `HP:0000789` (1 mention) - the report calls it "Expected in all; not quantified"; HP calls it **Infertility**
- `UBERON:0000310` (1 mention) - the report calls it "Breast: incomplete development"; UBERON calls it **breast**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008209` (1 mention) - the report calls it "All cases"; HP calls it **Premature ovarian insufficiency**, and lists "Early menopause" among its other names
- `GO:0051015` (1 mention) - the report calls it "Suggested GO terms:** actin filament binding"; GO calls it **actin filament binding**
- `UBERON:0000992` (1 mention) - the report calls it "Primary organ:** ovary"; UBERON calls it **ovary**, and lists "animal ovary" among its other names
- `GO:0015629` (1 mention) - the report calls it "Subcellular:** actin cytoskeleton"; GO calls it **actin cytoskeleton**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Orphanet`, `MGI`.