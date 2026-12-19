---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-04T12:05:34.350177'
end_time: '2026-12-04T12:16:08.936392'
duration_seconds: 634.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: 3-Methylglutaconic Aciduria Type 5
  mondo_id: MONDO:0012435
  category: Mendelian
  causal_genes: DNAJC19
  omim_id: OMIM:610198
  synonyms: 3-methylglutaconic aciduria caused by mutation in DNAJC19; 3-methylglutaconic
    aciduria type V; DCMA syndrome; DCMA; DNAJC19 3-methylglutaconic aciduria; MGA5;
    MGCA5; dilated cardiomyopathy with ataxia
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 11
  num_turns: 1
  total_cost_usd: 3.7961843549999994
  session_id: 283b371c-648a-42a3-b909-af0a323d0886
  stop_reason: end_turn
  tool_calls: 81
  retrieval_calls: 81
  assistant_text_blocks: 5
citation_count: 39
reference_validation:
  total_references: 30
  verified: 30
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 25
  quotes_valid: 22
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:35328774
  - PMC:PMC8953902
  - PMID:31803760
  relevance_assessed: 30
  on_topic: 28
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 8
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0012435
    reported_labels:
    - MONDO
    ontology_label: 3-methylglutaconic aciduria type 5
  - term_id: DOID:0110000
    reported_labels:
    - DOID
    ontology_label: 3-methylglutaconic aciduria type 5
  - term_id: HP:0001256
    reported_labels:
    - mild ID
    ontology_label: Mild intellectual disability
  labels_variant: 8
  unresolvable_prefixes:
  - EXT_ID
  - OMIM
  - Orphanet
  - ORPHA
  - MGI
  - RGD
  - SGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** 3-Methylglutaconic Aciduria Type 5
- **MONDO ID:** MONDO:0012435 (if available)
- **Causal gene(s):** DNAJC19
- **OMIM:** OMIM:610198
- **Synonyms:** 3-methylglutaconic aciduria caused by mutation in DNAJC19; 3-methylglutaconic aciduria type V; DCMA syndrome; DCMA; DNAJC19 3-methylglutaconic aciduria; MGA5; MGCA5; dilated cardiomyopathy with ataxia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **3-Methylglutaconic Aciduria Type 5** covering all of the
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

Literature list retrieved (50 PubMed records); now pulling the key abstracts, identifiers and model-organism data.

Most sources are in; I'm waiting on one last full-text extraction (mechanism papers) and checking for animal models and trials meanwhile.

## A. Janz 2024, *Mol Metab* (PMC10792641)

**Read:** Verbatim through about 79,800 of 146,864 characters, which covers the Introduction, Methods, Results 3.1 to 3.6, and the start of the Discussion. The rest was only model-summarized, and its final ~6,950 characters were not read. Figure values and supplements were not in the text.

**Introduction (verbatim)**
- DCMA is "an autosomal recessive mitochondrial disorder arising from homozygous mutations in the DNAJC19 gene." Major features: cerebellar ataxia, early-onset DCM, prolonged QT, 3-MGA.
- Epidemiology and total patient count: not stated in the Introduction.
- Variants: c.130-1G>C is described as "resulting in a loss of the full-length transcript." Additional biallelic truncating families are cited without being listed.
- Animal models: none mentioned in the Introduction. Yeast is mentioned only for Pam18/Tim14 homology.
- Prior hypotheses:
  - Protein import: DNAJC19 resembles yeast Pam18 and "has been suggested to be part of the motor complex" (TIM23/PAM).
  - Prohibitin/cardiolipin: DNAJC19 interacts with PHB1/2 and affects cristae. A HEK293T knockdown showed CL shifted to longer, more unsaturated acyl chains. OPA1 processing was also disturbed.
  - Patient CL profiles were reported as not significantly altered in fibroblasts or iPSC-CMs.

**Patients and model**
- Two affected siblings (DCMAP1, 8-year-old boy, transplanted at 20 months, QTc 465 ms; DCMAP2, 10-year-old sister, diagnosed at 18 months, QT 560–590 ms, ICD at 6 years). Both are homozygous for c.130-1G>C, from Hutterite parents who were second cousins.
- Also a CRISPR isogenic line (DNAJC19tv, c.[131_140del];[137_138insAGTATAATTGCC]) and two controls.

**Splice effect (verbatim)**
- RT-PCR on patient iPSC-CMs showed "only a strong 445 bp transcript (Δex4)". Controls showed the 525 bp full-length transcript.
- Exon 4 skipping is therefore documented in the patient cells. The model-summary claim that patient transcripts were not analyzed is incorrect.
- Western blot: no full-length DNAJC19 in any mutant. Immunofluorescence shows residual signal, mainly nuclear.

**Quantitative results (verbatim, from Results 3.1 to 3.6)**
- OCR: all three mutant iPSC-CM lines had "significantly elevated OCRs (p < 0.0001)". Basal, maximal and ATP-linked respiration were increased. No fold change is given in the text.
- ECAR: increased at baseline and after oligomycin, FCCP and rotenone/antimycin A.
- ROS (MitoSOX, DNAJC19tv vs CTRL1): p = 0.0079. Membrane potential (TMRM): p = 0.0286.
- Mitochondrial content: VDAC reduced in mutants (p = 0.0406). IMM:OMM ratio reduced in DNAJC19tv (p = 0.0047). Z-line distance reduced (p = 0.0028). Cell area reduced (p = 0.042).
- HeLa DNAJC19tv: "a 60 bp deletion covering the intron-exon boundary of exon 4". Western of DNAJC19 p = 0.0031. Complex I (NDUFB8) p = 0.0078, III (Rieske) p = 0.0002, V (ATP5B) p = 0.0013, COX1 unchanged (p = 0.9068). TIM23 and TIM22 unchanged. Cyclophilin D increased (p = 0.0187).
- HeLa respiration: basal p = 0.001. PMG state 2 p = 0.0267, ADP state 3 p < 0.0001. Complex II unchanged. Uncoupled capacity p = 0.0269. ATP levels equal (p = 0.6957).
- Tracer uptake: ¹²⁵I-BMIPP decreased in all mutants. ¹⁸F-FDG up in DCMAP1 (p = 0.0197), down in DNAJC19tv (p = 0.0046). ¹⁸F-FASu up in DNAJC19tv (p = 0.0385).
- Cardiolipin: not measured by the authors in the read text.
- OPA1: not measured by the authors in the read text. The Discussion cites a prior report of an L/S-OPA1 shift in patient iPSC-CMs.

**Arrhythmia and calcium (verbatim)**
- DCMAP2 and DNAJC19tv had spontaneous rates well above 0.5 Hz (p < 0.0001) or DAD/EADs. DCMAP1 was only marginally higher (p = 0.037).
- Systolic shortening reduced in all three (p = 0.0097 or less).
- Diastolic [Ca²⁺]c elevated in all three (p < 0.0001). Decay τ slower, read as "slower SERCA activity" (p < 0.0001).
- Arrhythmic events: DNAJC19tv p = 0.0056, DCMAP1 p = 0.0311, DCMAP2 not significant.
- Beat-to-beat variability higher with isoproterenol (p < 0.0001).

**Proposed mechanism (verbatim)**
- Mitochondrial dysfunction, with energetic deficit and ROS, may slow SERCA. This would raise diastolic Ca²⁺ and shorten diastolic sarcomeres, contributing to arrhythmias during β-adrenergic stimulation.
- Morphology defects are attributed to cardiolipin rather than OPA1: "not OPA1 regulation but rather alterations in CL affect mitochondrial morphology in DCMA."

**Quotes (verbatim)**
- "resulting in a loss of the full-length transcript"
- "Mutant iPSC-CMs displayed loss of full-length DNAJC19 protein, suggesting at least a partial loss of function"
- "This may suggest that not OPA1 regulation but rather alterations in CL affect mitochondrial morphology in DCMA"

**Model-summary only, unverified (unread portion):** a Canadian Hutterite cohort with DCM in about half of carriers and QT prolongation in over 80%; a Taz-KD mouse (cited for Barth syndrome, not DCMA); and the authors' call for animal or microtissue models.

---

## B. Wachoski-Dark 2022, *Int J Mol Sci* (PMID 35328774)

**PMCID correction:** The supplied PMC8954902 is a barley waterlogging GWAS paper, not this review. Search by EXT_ID:35328774 gives **PMCID PMC8953902**, title "Mitochondrial Protein Homeostasis and Cardiomyopathy", authors Wachoski-Dark E, Zhao T, Khan A, Shutt TE, Greenway SC, DOI 10.3390/ijms23063353. I read PMC8953902.

**Read:** The body text from Introduction through Section 10 (Conclusions) was read verbatim. The reference list was not read.

**Mechanism (verbatim)**
- Section 2.1: "DNAJC19 and DNAJC15 both positively regulate mtHsp70 activity but form distinct complexes, with DNAJC19 being essential for protein translocation while DNAJC15 serves a dispensable function."
- Section 6.2: MAGMAS "was found to inhibit ATPase activity of mtHsp70, while DNAJC19 likely plays an activating role." Both are described as essential for TIM23 formation and import.
- Section 6.1 notes conflicting cardiolipin findings. One group reported a CL remodeling role, "although this has not been a universal finding in patient cells."
- Section 6.3: TIMM50 deficiency gave fragmented mitochondria "similar to what has been seen in cells from patients with DCMA caused by mutations in DNAJC19."

**Disease features (verbatim)**
- "This rare mitochondrial disorder was first identified in the Canadian Dariusleut Hutterite population of southern Alberta, though isolated cases have since been described worldwide."
- Clinical features: increased 3-MGC, DCM, conduction defects, hypotonia, cerebellar ataxia, developmental delay. Some have growth retardation, cataracts and optic atrophy.
- Founder variant c.130-1G>C (IVS3-1G>C) in Hutterites. "All pathogenic DCMA variants described to date lead to the premature truncation of the protein DNAJC19."

**Models:** No DNAJC19 animal model appears in the body text. Zebrafish and mouse data are cited only for TIMM50 (zebrafish cardiac dilation; mouse knockout cardiac hypertrophy).

**Therapies:** SS-31/elamipretide and digoxin do not appear anywhere in the verbatim body text.

**Open questions (verbatim, Section 10 and 6.1)**
- Mechanism: "this remains to be experimentally confirmed" applies to the DNAJC19 function claims.
- "further investigation into the link between mitochondrial proteostasis and cardiomyopathy is needed."
- "The diversity of the genes involved, and the diversity of patient phenotypes is not understood."
- Whether UPRmt is cardioprotective in these disorders "needs to be investigated."

**Quotes (verbatim)**
- "DNAJC19 likely plays an activating role"
- "DNAJC19 being essential for protein translocation while DNAJC15 serves a dispensable function"
- "Loss of DNAJC19 results in the dilated cardiomyopathy with ataxia syndrome (DCMA)"

---

## C. Machiraju 2019, *Front Cardiovasc Med* (PMC6873783; PMID 31803760)

**Read:** Verbatim through about 79,800 of 94,377 characters, covering Introduction, Methods, Results, Discussion, Conclusion, and the start of the references. The rest is reference list and data statements.

**SS-31 (verbatim Methods)**
- "incubating fibroblasts for 24 h with 100 nM SS-31."
- Control peptide 366401 (lacking the methylated tyrosine) at 100 and 300 nM for 24 h had no effect on fragmentation.

**Fragmentation (verbatim)**
- TOMM20 networks were "fragmented and disorganized" in all DCMA lines.
- Network size, fragment length and footprint were all significantly lower in DCMA (p-values by two-way ANOVA). SS-31 restored them.
- PCA separation of DCMA from control was p < 0.0001. SS-31 moved DCMA cells toward controls (p < 0.0001).
- Design: 30 cells per strain, n = 3–4. No fold changes are given.

**ROS (verbatim)**
- MitoSOX increased in DCMA vs control (p < 0.0001). SS-31 reduced it (p < 0.0001) and had no effect on controls.
- Design: 70 cells per line, control n = 1, DCMA n = 4.

**OPA1 (verbatim)**
- "All four DCMA patient lines showed a significant reduction in the ratio of the long and short forms that was reversed by treatment with SS-31."
- Caveat: the Figure 3D legend says "no significant differences between any of the groups" after SS-31. This conflicts with the text.

**Cardiolipin (verbatim):** Total CL and 22 individual species showed no significant difference between DCMA and control, with or without SS-31.

**RNA-seq (verbatim):** 262 transcripts differentially expressed at p < 4.9 × 10⁻⁵. DNAJC19 is among the top five (log2FC −10.87, adjusted p = 1.79 × 10⁻²³).

**Patient table (verbatim, Table 1; ages in months)**

| ID | Family | Sex | Age (mo) | Cardiac | Status |
|---|---|---|---|---|---|
| D1 | 1 | F | 24 | mild LV dysfunction (LVEF 40–50%) | alive |
| D2 | 2 | M | 33 | mild LV dysfunction (LVEF 40–50%) | alive |
| D3 | 2 | F | 13 | severe LV dysfunction (LVEF <35%) | deceased |
| D4 | 3 | F | 19 | severe LV dysfunction (LVEF <35%) | deceased |

All four had developmental delay, prolonged QT and failure to thrive. The text describes four children from three families.

**Introduction (verbatim)**
- DCMA is "a rare and understudied autosomal recessive disorder."
- Hutterites: the population "represent[s] the largest population of patients in the world with only sporadic cases reported elsewhere."
- "End-stage heart failure leading to death in early childhood is common."
- Frequency figures: none given.
- Authors note conflicting reports of ETC activity in DCMA tissue. Al Teneiji et al. reported normal skeletal muscle morphology.

**Internal inconsistency (verbatim Discussion):** The Discussion first says "four individual children with DCMA," then "only a single DCMA cell line was studied and these preliminary observations still require validation."

**Quotes (verbatim)**
- "Incubating cells with SS-31 for just 24 h"
- "is a rare and understudied autosomal recessive disorder"
- "End-stage heart failure leading to death in early childhood is common"

---

**Overall caveats:** Two model-summarized statements (A's Hutterite cohort figures and Taz-KD mouse) are unverified. No paper gave OCR fold changes in the read text. A's figure-level data and the reference lists were not read.

**Final URLs read:**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10792641/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8954902/fullTextXML (wrong article)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35328774&resultType=lite&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8953902/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31803760&resultType=lite&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6873783/fullTextXML

# 3-Methylglutaconic Aciduria Type 5 (DCMA syndrome; MONDO:0012435): Disease Characteristics Report

**Scope and interpretation.** This report covers the autosomal recessive disorder caused by biallelic variants in **DNAJC19** (HGNC:30528), i.e. OMIM:610198 / MONDO:0012435, also called dilated cardiomyopathy with ataxia (DCMA) syndrome.

**Retrieval limits.**
- OMIM and Orphanet pages were blocked, so their content is cited only via MONDO, HPO and UniProt cross-references.
- gnomAD could not be queried.
- Full text was not obtainable for Machiraju 2022, Ucar 2017 or Al Tuwaijri 2022; for those I rely on abstracts and on secondary tables or search snippets, flagged where used.
- Quotes are short verbatim fragments from abstracts or open full texts.
- GO, CL, UBERON, CHEBI and most NCIT identifiers were not retrieved. Those terms are given as labels only and need ID lookup before loading.

---

## 1. Disease Information

**Overview.** MGCA5/DCMA is a rare autosomal recessive mitochondrial disorder caused by loss-of-function variants in **DNAJC19**, which encodes an inner-mitochondrial-membrane J-domain co-chaperone. It was first delineated in the Canadian Dariusleut Hutterite population. The original description lists "early onset dilated cardiomyopathy with conduction defects, non-progressive cerebellar ataxia, testicular dysgenesis, growth failure, and 3-methylglutaconic aciduria" (Davey 2006, [PMID 16055927](https://pubmed.ncbi.nlm.nih.gov/16055927/)).

The MONDO definition (sourced from Orphanet:66634) reads: "A syndrome characterized by severe early onset (before the age of three years) dilated cardiomyopathy (DCM) with conduction defects (long QT syndrome), non-progressive cerebellar ataxia, testicular dysgenesis, and 3-methylglutaconic aciduria" ([OLS MONDO:0012435](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012435)).

**Identifiers** (from the MONDO cross-references, HGNC and UniProt):

| Resource | ID |
|---|---|
| MONDO | MONDO:0012435 |
| OMIM (phenotype) | 610198 |
| OMIM (gene) | 608977 |
| Orphanet | ORPHA:66634 |
| MeSH | C565706 |
| UMLS | C1857776 |
| DOID | DOID:0110000 |
| NCIT | C173146 |
| SNOMED CT | 711412004 |
| MedGen | 347542 |
| GARD | 0012964 (related synonyms cite 10344) |
| ICD-11 foundation | 422277813 |
| ICD-10 | none listed in MONDO; not retrieved |
| Gene | DNAJC19, HGNC:30528, Entrez 131118, ENSG00000205981, UniProt Q96DA6, 3q26.33 ([HGNC](https://rest.genenames.org/fetch/symbol/DNAJC19)) |

**Synonyms.** 3-methylglutaconic aciduria type V; MGA5; MGCA5; MGA V; DCMA; DCMA syndrome; dilated cardiomyopathy with ataxia; DNAJC19 3-methylglutaconic aciduria; DNAJC19 defect (MONDO; [MedlinePlus](https://medlineplus.gov/genetics/condition/dilated-cardiomyopathy-with-ataxia-syndrome/)).

A 2013 reclassification places it among secondary 3-MGA-urias, in the "mitochondrial membrane-associated disorders" group alongside OPA3 and TMEM70 defects, and recommends the name "DNAJC19 defect or DCMA syndrome" (Wortmann 2013, [PMID 23296368](https://pubmed.ncbi.nlm.nih.gov/23296368/)).

**Data provenance.** Knowledge is aggregated from one founder-population cohort and a handful of single-family case reports, not from EHR-scale data:
- Hutterite cohort: 18 patients in 2006, 43 by 2015, 46 by 2017 at Alberta Children's Hospital.
- Sporadic families: Finnish, Turkish, Saudi/"Arabic", Greek, and one further patient whose origin was not retrieved.

---

## 2. Etiology

**Causal factor.** Biallelic (homozygous in all published cases) truncating or splice variants in DNAJC19. "All pathogenic DCMA variants described to date lead to the premature truncation of the protein DNAJC19" (Wachoski-Dark 2022 review, [PMID 35328774](https://pubmed.ncbi.nlm.nih.gov/35328774/), full text PMC8953902).

**Genetic risk factors.**
- Hutterite founder variant: NM_145261.4:c.130-1G>C (IVS3-1G>C; rs137854888).
- Parental consanguinity or endogamy: Hutterite families; first-cousin parents in the Turkish and Saudi cases (search-result snippets of PMC5585102 and PMC9356550).
- No susceptibility loci or modifier genes have been identified.

**Environmental risk and protective factors.** None established. No protective variants or modifier alleles were found in the retrieved literature.

**Gene–environment interactions.** None demonstrated in patients. In vitro, β-adrenergic stimulation unmasked arrhythmic behaviour in mutant iPSC-cardiomyocytes (Janz 2024, [PMID 38142971](https://pubmed.ncbi.nlm.nih.gov/38142971/)). That catabolic or adrenergic stress worsens the cardiac disease in patients is an inference, not shown.

---

## 3. Phenotypes

Frequencies come from two sources:
- **(a)** HPO annotations for OMIM:610198, derived from the original 18-patient Hutterite series ([HPO annotation](https://ontology.jax.org/api/network/annotation/OMIM:610198); PMID 16055927).
- **(b)** The 43-patient Hutterite review (Machiraju 2022, [PMID 34580891](https://pubmed.ncbi.nlm.nih.gov/34580891/)). Figures marked † are from that paper as cited in Papadopoulou-Legbelou 2024, not read directly.

| Phenotype (type) | HPO | Frequency | Onset, severity, course |
|---|---|---|---|
| 3-Methylglutaconic aciduria (lab) | HP:0003535 | 18/18 (a); all 43 (b) | Usually persistent. Absent in one Greek patient; transient in one other |
| 3-Methylglutaric aciduria (lab) | HP:0003344 | 18/18 (a) | — |
| Dilated cardiomyopathy (sign) | HP:0001644 | 12/18 (a); 50% (b) | Infancy to early childhood; severe; may progress to end-stage failure, stabilise or improve |
| Noncompaction cardiomyopathy | HP:0012817 | Finnish, Turkish, Greek cases | Early |
| Prolonged QT interval (ECG) | HP:0001657 | 6/18 (a); 83% (b) | QTc up to 545–590 ms in individual patients |
| Congestive heart failure; sudden cardiac death | HP:0001635; HP:0001645 | Not quantified | Main cause of early death |
| Ataxia, nonprogressive cerebellar | HP:0001251; HP:0002470 | 10/18 (a); 93%† | By about age 2; mild to moderate; mostly static |
| Cerebellar atrophy (imaging) | Label only | 80%†; progressive in one patient | Childhood |
| Developmental delay; mild intellectual disability | HP:0001256 (mild ID) | 95% delay (b); 10/18 mild ID (a) | Early childhood |
| Failure to thrive; postnatal growth retardation | HP:0001508; HP:0008897 | 18/18 (a) | 63% needed supplemental nutrition, 35% gastrostomy (b) |
| Intrauterine growth retardation / small for gestational age | HP:0001511 | 8/18 (a) | Prenatal |
| Cryptorchidism | HP:0000028 | 9/11 males (a) | Congenital |
| Hypospadias | HP:0000047 | 4/11 males (a) | Congenital |
| Decreased testicular size | HP:0008734 | Not quantified | Abnormal genitalia 62%† |
| Normochromic microcytic anemia (lab) | HP:0004856 | 12/18 (a) | Without iron deficiency |
| Elevated AST / ALT (lab) | HP:0031956; HP:0031964 | 8/18 each (a) | — |
| Hepatic steatosis | HP:0001414 (microvesicular, per HPO) | 5/18 per secondary table | Macrovesicular steatosis and fibrosis on pathology (b) |
| Optic atrophy | HP:0000648 | 4/18 (a) | — |
| Seizure | HP:0001250 | 2/18 (a) | — |
| Atrial septal defect | HP:0001631 | 1/18 (a) | Congenital |
| Diaphragmatic eventration | HP:0009110 | 2/18 (a) | Congenital |
| Muscle weakness / hypotonia | HP:0001324 | Not quantified | — |
| Oculomotor apraxia | Label only | 2 related Hutterite patients | Benson 2017, [PMID 27054461](https://pubmed.ncbi.nlm.nih.gov/27054461/) |
| Sensorineural hearing loss; basal ganglia lesions; dystonia; spasticity | Labels only | 1 Turkish patient | Ucar 2017, [PMID 27928778](https://pubmed.ncbi.nlm.nih.gov/27928778/) |
| Elevated plasma lactate; reduced muscle COX activity | Labels only | 1 Turkish patient | PMID 27928778 |
| Vitamin D disturbance, hypercalciuria, osteopenia | Labels only | 1 Greek patient | Papadopoulou-Legbelou 2024, [PMID 38283849](https://pubmed.ncbi.nlm.nih.gov/38283849/) |

Supporting quotes:
- "dilated cardiomyopathy (50%), QT interval prolongation (83%), and developmental delay (95%)" (PMID 34580891).
- "poor smooth pursuit and difficulty initiating saccadic eye movements" (PMID 27054461).
- "This child with dilated cardiomyopathy with ataxia syndrome developed progressive cerebellar atrophy, a novel feature of this syndrome." (Al Teneiji 2016, [PMID 27426421](https://pubmed.ncbi.nlm.nih.gov/27426421/)).
- "without increased urinary 3-methylglutaconic acid" (PMID 38283849).

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. The burden can be inferred from the frequency of tube feeding and gastrostomy, developmental delay, ataxia and heart-failure care.

---

## 4. Genetic / Molecular Information

**Causal gene.** DNAJC19 (alias TIMM14, TIM14, PAM18), 3q26.33. The protein is 116 amino acids, single-pass in the inner membrane with the J-domain facing the matrix ([UniProt Q96DA6](https://rest.uniprot.org/uniprotkb/search?query=gene_exact:DNAJC19+AND+organism_id:9606+AND+reviewed:true&format=json)). The locus was mapped by homozygosity: "The association of DCMA syndrome with a 2.2 Mb region of chromosome 3q26.33 was found." (PMID 16055927).

**Published disease variants** (all germline, homozygous, predicted loss of function):

| Variant | Class | Population | Source |
|---|---|---|---|
| c.130-1G>C (IVS3-1G>C), rs137854888 | Splice acceptor; exon 4 skipping | Hutterite founder | PMID 16055927; ClinVar 1951, Pathogenic, multiple submitters |
| 1-bp (A) deletion in the Ala63 codon, exon 6; stop 11 codons later | Frameshift | Finnish brothers | Ojala 2012, [PMID 22797137](https://pubmed.ncbi.nlm.nih.gov/22797137/) |
| c.63delC (p.Tyr21*) | Nonsense | Turkish | PMID 27928778; ClinVar 1324286 |
| c.280+1_280+5delGTAAG | Splice donor | One patient; origin not retrieved | PMID 27426421 (nomenclature from a secondary table); ClinVar 2717499 |
| c.159del (p.Phe54Leufs*5) | Frameshift | Saudi/"Arabic" | Al Tuwaijri 2022, [PMID 35611801](https://pubmed.ncbi.nlm.nih.gov/35611801/) |
| c.62dup (p.Tyr21Ter) | Nonsense | Greek | PMID 38283849; ClinVar 1299515 |

Nomenclature caveat for the Finnish variant: a search snippet of the paper gives c.300delA, whereas a later review table lists "c.285A>C (p.Gly95=)". The abstract wording above is the safest description.

**ClinVar.** 210 records for DNAJC19, of which 56 are pathogenic or likely pathogenic (many are multi-gene 3q CNVs). Additional single-gene P/LP entries read verbatim include c.7_8del, c.29_32del, c.51del, c.55+1G>A, c.129+1G>A, c.63C>G (p.Tyr21Ter), one missense c.158G>A (p.Gly53Glu; likely pathogenic, no assertion criteria) and an intragenic deletion. Entries c.250C>T (p.Arg84Ter) and c.292dup were seen only in a truncated summary and need checking ([ClinVar esearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=DNAJC19[gene])).

**Functional consequence.** Loss of function.
- The founder variant yields "only a strong 445 bp transcript (Δex4)" with loss of full-length protein: "Mutant iPSC-CMs displayed loss of full-length DNAJC19 protein, suggesting at least a partial loss of function" (PMID 38142971).
- In patient fibroblasts, DNAJC19 transcript was among the most down-regulated (log2FC −10.87) (Machiraju 2019, [PMID 31803760](https://pubmed.ncbi.nlm.nih.gov/31803760/)).
- No DNAJC19 protein was detected in the Finnish patient sample (snippet of PMID 22797137).
- mRNA was "substantially reduced compared to the control" in the Saudi patient (PMID 35611801).

**Allele frequency.** gnomAD was not retrievable. One paper reports c.62dup at "0.00000795%" with no homozygotes; this is probably an allele fraction misprinted as a percentage (PMID 38283849).

**Other categories.**
- Somatic variants: not relevant to this disease.
- Modifier genes and epigenetics: no data.
- Chromosomal abnormalities: none cause MGCA5. Large 3q26.33 deletions spanning SOX2 and DNAJC19 are in ClinVar for SOX2 anophthalmia syndromes and could in principle unmask a recessive DNAJC19 allele; no such case was found.

---

## 5. Environmental Information

There is no evidence for environmental, lifestyle or infectious causation. A chest infection accompanied presentation in one case (PMID 35611801), but a role for infection as a trigger of decompensation is not established for this disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (evidence type in brackets):

1. Biallelic truncating or splice variants in DNAJC19 **lead to** loss of full-length DNAJC19 protein [human cells; PMID 38142971, 31803760].
2. Loss of DNAJC19 **results in** disruption of two inner-membrane functions. Their relative contribution is unresolved.
   - **2a. Prohibitin branch.** DNAJC19 normally binds PHB complexes; its loss "affects cardiolipin acylation", and "Similar defects occur in cells lacking the transacylase tafazzin, which is mutated in Barth syndrome." [knockdown in human cell lines; Richter-Dennerlein 2014, [PMID 24856930](https://pubmed.ncbi.nlm.nih.gov/24856930/)]. However, patient fibroblasts and iPSC-cardiomyocytes showed no consistent cardiolipin change [PMID 31803760; Rohani 2020, [PMID 32046906](https://pubmed.ncbi.nlm.nih.gov/32046906/)]. This step is therefore *inferred* for patient tissue.
   - **2b. Import-motor branch.** DNAJC19 is the Pam18/Tim14 homologue that stimulates mtHsp70 at the TIM23 translocase. "Knockdown analysis suggested an essential role for Magmas and DnaJC19 in organellar protein translocation" [human cells; Sinha 2016, [PMID 27330077](https://pubmed.ncbi.nlm.nih.gov/27330077/)]. An import defect has not been shown in patient cells, so this is *inferred*.
3. Either branch **leads to** abnormal inner-membrane architecture: "mitochondrial fragmentation and abnormal cristae formation", an imbalanced long/short OPA1 isoform ratio and reduced mitochondrial protein content [patient fibroblasts and iPSC-CMs; PMID 31803760, 32046906, 38142971].
4. Structural disruption **results in** dysregulated bioenergetics [PMID 38142971, 31803760]:
   - higher oxygen consumption (p < 0.0001) and higher extracellular acidification;
   - elevated membrane potential and increased ROS;
   - reduced fatty-acid uptake;
   - unchanged ATP in HeLa cells.
5. In cardiomyocytes, energetic and redox stress **leads to** slowed Ca²⁺ reuptake (interpreted as slower SERCA activity; *inferred*), elevated diastolic Ca²⁺, reduced sarcomere shortening and arrhythmic events under β-adrenergic stimulation [iPSC-CMs; PMID 38142971]. This **results in** contractile failure (dilated cardiomyopathy) and repolarisation instability (long QT, sudden death). The link from the cell phenotype to QT prolongation is inferred.
6. Chronic injury **leads to** subendocardial fibrosis in heart and macrovesicular steatosis with fibrosis in liver [human pathology, limited numbers; PMID 34580891].
7. In parallel, mitochondrial dysfunction in other high-demand tissues **results in** cerebellar ataxia and atrophy, growth failure, testicular dysgenesis, optic atrophy and anemia. These tissue-specific steps are *inferred*; no tissue-level mechanistic data exist.
8. Mitochondrial membrane dysfunction **leads to** urinary 3-methylglutaconic and 3-methylglutaric acid excretion that is independent of leucine catabolism. After leucine loading, 3-MGA "increased only in the patients with an AUH defect" (Wortmann 2014, [PMID 24757000](https://pubmed.ncbi.nlm.nih.gov/24757000/)). The biochemical route to 3-MGA in DCMA is not demonstrated.

**Supporting detail.**
- **Protein function.** UniProt describes DNAJC19 as a co-chaperone that complexes with prohibitins to regulate cardiolipin remodelling and may be a PAM-complex component, interacting with PHB2 and PAM16 (MAGMAS). A review states "DNAJC19 likely plays an activating role" on mtHsp70 (PMC8953902).
- **Metabolic profiling.** "DCMA fibroblasts have elevated glutamine uptake", with increased glutamate, ammonium and lactate secretion, which "closely correlated with cardiac dysfunction in a blinded cohort of patient cell lines" (King 2025, [PMID 40033659](https://pubmed.ncbi.nlm.nih.gov/40033659/)).
- **Transcriptomics.** 262 differentially expressed transcripts in patient fibroblasts (PMID 31803760).
- **Lipidomics.** Total cardiolipin and 22 species were unchanged in patient fibroblasts (PMID 31803760). Altered acylation was seen only in knockdown cell lines (PMID 24856930).
- **Respiratory chain.** Decreased muscle cytochrome c oxidase activity in one patient (PMID 27928778). Complex I, III and V subunits were increased in DNAJC19-truncated HeLa cells (PMID 38142971).
- **Not found.** Immune involvement, epigenetic changes, single-cell data, spatial data and disease-specific functional screens.

**Suggested ontology labels (IDs to be looked up).**
- GO biological process: protein import into mitochondrial matrix; cardiolipin acyl-chain remodeling; cristae formation; mitochondrial fusion and fission; reactive oxygen species metabolic process; regulation of cardiac muscle contraction by calcium ion signaling.
- GO molecular function: ATPase activator activity.
- CL: cardiac muscle cell; Purkinje cell and cerebellar granule cell (inferred); hepatocyte; fibroblast (model); Leydig and Sertoli cells (inferred).
- CHEBI: 3-methylglutaconic acid; 3-methylglutaric acid; cardiolipin; lactate; L-glutamine; digoxin.

---

## 7. Anatomical Structures Affected

- **Primary organs:** heart (left ventricular myocardium, conduction and repolarisation), cerebellum, testis and external male genitalia, liver.
- **Secondary or variable:** optic nerve, erythroid lineage, skeletal muscle, basal ganglia, thalami and pons (MRI signal change), inner ear, diaphragm, bone (single case).
- **Systems:** cardiovascular, nervous, genitourinary, hepatic and digestive, haematological, growth and endocrine.
- **Subcellular:** mitochondrial inner membrane and cristae; TIM23/PAM import motor; prohibitin complex.
- **Suggested UBERON labels:** heart left ventricle, myocardium, cerebellum, testis, liver, optic nerve, basal ganglion.
- **Laterality:** bilateral and symmetric where described (bilateral cryptorchidism, bilateral basal ganglia and thalamic signal change).

---

## 8. Temporal Development

- **Onset.** Prenatal to infantile. Growth restriction and genital anomalies are present at birth; cardiomyopathy typically appears in infancy to before 3 years; ataxia by about 2 years (MONDO definition; MedlinePlus). Genital anomalies and growth failure can precede cardiac disease by years, with cardiac findings first noted at 5 years in the Greek patient (PMID 38283849).
- **Course.** Heterogeneous and chronic.
  - A rapidly progressive cardiac form leads to early death: "Early mortality in this cohort was high (40%) at a median age of 13 months (range 4-294 months)." (PMID 34580891).
  - Others stabilise or improve. In a 17-patient Hutterite review cited secondarily, 6 improved on treatment and 2 had resolution of cardiomyopathy. Cardiomyopathy and 3-MGA were transient in one patient (PMID 27426421).
  - Ataxia is classically non-progressive, but progressive cerebellar atrophy occurs.
- **Critical window.** Infancy and early childhood for cardiac failure. No formal staging system exists.

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal recessive (HP:0000007). All reported patients are homozygous.
- **Penetrance.** Apparently complete for the biochemical and multisystem phenotype in homozygotes, but cardiomyopathy is incompletely penetrant at about 50–67%. "A small percentage of people with DCMA syndrome have no heart problems at all." (MedlinePlus).
- **Expressivity.** Highly variable, even with an identical genotype: "the disease is extremely heterogeneous for reasons that are still unknown" (PMID 35611801).
- **Anticipation and germline mosaicism.** Not applicable or not reported.
- **Epidemiology.** "We calculated a birth prevalence of 1.54 cases per 1000 total births in the Hutterite community." (PMID 34580891). Elsewhere the disease is ultra-rare, with single families from Finland, Turkey, Saudi Arabia and Greece, and one patient of unretrieved origin. No worldwide prevalence figure was retrieved.
- **Founder effect.** c.130-1G>C in Dariusleut Hutterites of southern Alberta: "All patients studied were Hutterite and homozygous for the causative DNAJC19 variant".
- **Carrier frequency.** Not retrieved. Hardy–Weinberg applied to the 1.54/1000 birth prevalence would imply roughly 1 in 13 carriers; this is my own calculation, it ignores endogamous substructure and should not be cited as published.
- **Sex ratio.** Both sexes are affected. The published sex ratio was not retrieved. Genital anomalies are male-specific.
- **Finnish cohort context.** DNAJC19 was among the metabolic genes found in a 66-patient Finnish severe childhood cardiomyopathy cohort (Vasilescu 2018, [PMID 30384889](https://pubmed.ncbi.nlm.nih.gov/30384889/)).

---

## 10. Diagnostics

**Laboratory and biomarkers.**
- Urine organic acids by GC-MS showing elevated 3-methylglutaconic and 3-methylglutaric acid. "DNAJC19 deficiency causes a relatively specific finding in urinary organic acid analysis" (PMID 22797137).
- Caveat: a normal 3-MGA does not exclude the diagnosis. The Greek case "highlights the power of genetic analysis for detecting a diagnosis when the metabolic screen is negative" (PMID 38283849).
- 3-MGA-uria is consistent across TAZ, SERAC1, OPA3, DNAJC19 and TMEM70 defects but occurs in only 11% of other genetically proven mitochondrial disorders (Wortmann 2013, [PMID 23355087](https://pubmed.ncbi.nlm.nih.gov/23355087/)).
- Supportive findings: microcytic anemia without iron deficiency, raised transaminases, variable lactate.

**Cardiac and neurological work-up.**
- Echocardiography: left ventricular dilation and reduced ejection fraction, with or without noncompaction.
- ECG and Holter: prolonged QTc, T-wave changes.
- Brain MRI: cerebellar atrophy; T2 hyperintensity of basal ganglia, thalami and pons.
- Ophthalmology (optic atrophy, oculomotor apraxia) and audiology.

**Pathology.** Subendocardial fibrosis, hepatic macrovesicular steatosis and fibrosis, and structurally abnormal mitochondria (PMID 34580891). Skeletal muscle may be morphologically normal.

**Genetic testing.**
- Hutterite ancestry: targeted testing for c.130-1G>C.
- Otherwise: exome or genome sequencing, or cardiomyopathy, mitochondrial, ataxia or 3-MGA-uria panels that include DNAJC19 (for example the Genomics England [hereditary ataxia panel](https://panelapp.genomicsengland.co.uk/panels/20/gene/DNAJC19/)), with Sanger confirmation and parental segregation.
- An initial exome analysis missed the variant in one case and reanalysis found it (PMID 38283849).
- CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not diagnostic here; they are useful only for the differential.

**Experimental biomarker.** A fibroblast glutamine flux assay "may serve as a predictor of clinical progression" (PMID 40033659).

**Criteria and differential.** No formal diagnostic criteria exist. The main differentials are:
- Barth syndrome (TAZ): X-linked, with neutropenia.
- MEGDEL (SERAC1): deafness, dystonia, Leigh-like MRI.
- Costeff syndrome (OPA3): optic atrophy and movement disorder.
- TMEM70 deficiency: hypertrophic cardiomyopathy, hyperammonaemia.
- AUH deficiency: primary 3-MGA-uria, leucine-responsive.
- Other mitochondrial cardiomyopathies.

**Screening.** Not part of newborn screening panels. Cascade and carrier testing is feasible in Hutterite communities and affected families.

---

## 11. Outcome / Prognosis

- **Mortality.** 40% early mortality in the 43-patient cohort, at a median of 13 months (PMID 34580891). "End-stage heart failure leading to death in early childhood is common" (PMID 31803760). In the original series, 7 of 18 were deceased at a mean age of about 16 months (secondary table, via search snippet). The Turkish patient died at 3 years (PMID 27928778).
- **Survivors.** Survival into the third decade occurs (age range extends to 294 months). Survivors carry chronic morbidity: ataxia, developmental delay or mild intellectual disability, growth failure with tube feeding, and risk of arrhythmia.
- **Recovery.** Left ventricular function can normalise spontaneously or on therapy (PMID 29887217, 27426421, 38283849).
- **Prognostic factors.** Severity of early left ventricular dysfunction. A candidate marker is fibroblast glutamine metabolism (PMID 40033659). No validated prognostic biomarkers and no quality-of-life or formal survival-curve data were found.
- **Complications.** Heart failure, arrhythmia and sudden death, need for transplant or ICD (individual cases; PMID 38142971), feeding failure.

---

## 12. Treatment

No disease-specific approved therapy exists. Management is supportive.

**Pharmacotherapy.**
- Standard paediatric heart-failure therapy: ACE inhibitors and beta-blockers.
- Digoxin as add-on (NCIT label: Digoxin). In 9 children, after a mean 11.7 months, "average LVEF improved to 55% ± 10% (P = 0.0005)" from 40% ± 11%, with falls in left ventricular dimension Z-scores. The authors conclude "digoxin seems to have additive beneficial properties when combined with ACEI and BB therapy." (Greenway 2018, [PMID 29887217](https://pubmed.ncbi.nlm.nih.gov/29887217/)). This is a retrospective, uncontrolled series.
- Single-case adjuncts: captopril, propranolol, digoxin, carnitine, ursodeoxycholic acid and an MCT-enriched hypercaloric diet (PMID 38283849).
- QT management: the general principle of avoiding QT-prolonging drugs applies; this is not DCMA-specific evidence.

**Surgical and device.** Gastrostomy (35%), cardiac transplantation and ICD in individual patients, orchidopexy or hypospadias repair as indicated.

**Supportive and rehabilitative.** Nutritional support (63%), physiotherapy, occupational and speech therapy, developmental services, audiology and ophthalmology follow-up.

**Experimental.**
- SS-31 (elamipretide), a cardiolipin-binding mitochondrial peptide. At 100 nM for 24 h it reversed mitochondrial fragmentation and ROS in patient fibroblasts and iPSC-cardiomyocytes: "These abnormalities were reversible by incubation with SS-31 for 24 hours." (PMID 32046906; also PMID 31803760). This is in vitro only.
- No DCMA-specific interventional trial was found on ClinicalTrials.gov. The only hit listing the condition is the generic CoRDS registry (NCT01793168). The trial search output was partly truncated, so this is not exhaustive.
- No gene, cell or RNA therapy and no pharmacogenomic data exist.

**Suggested NCIT labels (IDs not retrieved).** Digoxin; Angiotensin-Converting Enzyme Inhibitor; Beta-Adrenergic Antagonist; Heart Transplantation; Gastrostomy; Implantable Cardioverter-Defibrillator; Nutritional Support; Physical Therapy; Elamipretide.

---

## 13. Prevention

- **Primary.** Genetic counselling with a 25% recurrence risk; carrier testing in Hutterite communities and relatives; prenatal or preimplantation testing once the familial variant is known. These are general autosomal recessive principles; no DCMA-specific guideline was retrieved.
- **Secondary.** Early genetic diagnosis in infants with unexplained growth failure, male genital anomalies or 3-MGA-uria, followed by serial echocardiography and ECG. "Early identification and treatment will retard the progression of cardiomyopathy and improve survival." (PMID 38283849; author opinion).
- **Tertiary.** Cardiac surveillance, nutritional support, arrhythmia risk management.
- **Not applicable.** Immunisation-based, behavioural, environmental and public-health interventions; no prophylactic drug exists.

---

## 14. Other Species / Natural Disease

No naturally occurring animal disease is recorded: OMIA returned "No phene records found" for DNAJC19 ([OMIA search](https://omia.org/results/?search_type=simple&query=DNAJC19)). Zoonosis and transmission are not applicable.

Orthologs ([Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:30528/orthologs?limit=50)):

| Species | Ortholog | ID |
|---|---|---|
| Mouse | Dnajc19 | MGI:1914963 |
| Rat | Dnajc19 | RGD:1560220 |
| Zebrafish | dnajc19 | ZDB-GENE-040426-1730 |
| Drosophila | CG7394 | FBgn0036173 |
| C. elegans | dnj-21 | WBGene00001039 |
| S. cerevisiae | PAM18 (also MDJ2, moderate confidence) | SGD:S000003998 (S000005272) |
| Xenopus tropicalis | dnajc19 | XB-GENE-5842912 |

The gene is conserved from yeast to human. Yeast PAM18 is essential, encoding the J-protein of the presequence translocase motor (summarised from later citing papers, e.g. [PMC1194952](https://pmc.ncbi.nlm.nih.gov/articles/PMC1194952)).

---

## 15. Model Organisms

**Cellular models (the main systems).**
- Patient skin fibroblasts: fragmentation, ROS, reduced long/short OPA1 ratio, altered glutamine flux (PMID 31803760, 40033659).
- Patient iPSC lines LIBUCi001-A and LIBUCi002-A, plus the isogenic CRISPR truncation line JMUi001-A-1 (Janz 2020, [PMID 32521499](https://pubmed.ncbi.nlm.nih.gov/32521499/)), and their iPSC-cardiomyocytes (PMID 32046906, 38142971).
- DNAJC19-knockout human ESC line (Chen 2024, [PMID 38696852](https://pubmed.ncbi.nlm.nih.gov/38696852/)).
- DNAJC19-truncated HeLa cells and knockdown HEK293T cells (PMID 38142971, 24856930).

**Mouse.** No published disease-characterised model was found. IMPC has phenotyped homozygous Dnajc19<tm1a(EUCOMM)Hmgu> mice ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1914963)), with significant findings of:
- decreased lean body mass;
- decreased circulating cholesterol;
- increased circulating glucose;
- increased alkaline phosphatase;
- decreased mean corpuscular haemoglobin concentration;
- trunk curl.

These partly echo the human growth and red-cell features, but no cardiac phenotype was listed and a viability call was not retrieved. A commercial conditional knockout is listed by a vendor, without published data.

**Zebrafish, fly, worm.** Orthologs exist, but no published disease models were found. A targeted PubMed search for animal models returned only cell-line papers.

**Recapitulation and limitations.**
- Cell models reproduce mitochondrial fragmentation, cristae defects, ROS and arrhythmogenic Ca²⁺ handling.
- They do not reproduce the cardiolipin abnormality predicted from knockdown studies, nor the multi-organ, developmental and 3-MGA phenotypes.
- iPSC-cardiomyocytes are immature and the patient lines derive from few individuals.
- The absence of a validated in vivo model is a major gap.

**Applications.** Mechanism dissection (import versus cardiolipin), drug testing (SS-31) and biomarker development (glutamine flux).

---

## Key evidence summary

| Claim | Evidence type | PMID |
|---|---|---|
| DNAJC19 IVS3-1G>C causes DCMA in Hutterites | Human genetic | 16055927 |
| 43-patient natural history; 40% early mortality; 1.54/1000 births | Human clinical | 34580891 |
| Non-Hutterite truncating variants | Human case reports | 22797137, 27426421, 27928778, 35611801, 38283849 |
| DNAJC19–prohibitin complex regulates cardiolipin remodelling | In vitro (cell lines) | 24856930 |
| DNAJC19 essential for import-motor function | In vitro | 27330077 |
| Fragmentation, ROS and OPA1 imbalance; reversal by SS-31 | Patient cells in vitro | 31803760, 32046906 |
| Increased respiration and arrhythmogenic Ca²⁺ handling | iPSC-cardiomyocytes | 38142971 |
| Glutamine flux correlates with cardiac severity | Patient fibroblasts | 40033659 |
| Digoxin add-on improves LVEF | Human retrospective series | 29887217 |
| 3-MGA-uria classification and discriminative value | Human cohort and review | 23296368, 23355087, 24757000 |

The wait timer I set earlier has just expired; it carries no new information, and the report above is complete and unchanged.

All background extractions had already returned before I wrote the report, so nothing is pending. The retrieval limits listed at the top of the report still apply: OMIM, Orphanet and gnomAD were not reachable, and three papers (Machiraju 2022, Ucar 2017, Al Tuwaijri 2022) were read as abstracts only.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 30 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 22 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 30 |
| On topic | 28 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35328774` *(abstract only)*: "All pathogenic DCMA variants described to date lead to the premature truncation of the protein DNAJC19"
  - closest text in source: "Genes discussed include DnaJ heat shock protein family member C19 (DNAJC19), mitochondrial import inner membrane translocase subunit TIM16 (MAGMAS), translocase of the inner mitochondrial membrane 50 (TIMM50), mitochondrial intermediate peptidase (MIPEP), X-prolyl-aminopeptidase 3 (XPNPEP3), HtraA serine peptidase 2 (HTRA2), caseinolytic mitochondrial peptidase chaperone subunit B (CLPB) and heat shock 60-kD protein 1 (HSPD1)"
- `PMC:PMC8953902` *(abstract only)*: "All pathogenic DCMA variants described to date lead to the premature truncation of the protein DNAJC19"
  - closest text in source: "Genes discussed include DnaJ heat shock protein family member C19 (DNAJC19), mitochondrial import inner membrane translocase subunit TIM16 (MAGMAS), translocase of the inner mitochondrial membrane 50 (TIMM50), mitochondrial intermediate peptidase (MIPEP), X-prolyl-aminopeptidase 3 (XPNPEP3), HtraA serine peptidase 2 (HTRA2), caseinolytic mitochondrial peptidase chaperone subunit B (CLPB) and heat shock 60-kD protein 1 (HSPD1)"
- `PMID:31803760`: "These abnormalities were reversible by incubation with SS-31 for 24 hours."
  - closest text in source: "These abnormalities were reversed by treating DCMA fibroblasts with SS-31, a synthetic peptide that localizes to the inner mitochondrial membrane"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Terms whose name was checked | 19 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012435` (6 mentions) - the report calls it "MONDO"; MONDO calls it **3-methylglutaconic aciduria type 5**
- `DOID:0110000` (1 mention) - the report calls it "DOID"; DOID calls it **3-methylglutaconic aciduria type 5**
- `HP:0001256` (1 mention) - the report calls it "mild ID"; HP calls it **Mild intellectual disability**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003535` (1 mention) - the report calls it "3-Methylglutaconic aciduria (lab)"; HP calls it **3-Methylglutaconic aciduria**
- `HP:0003344` (1 mention) - the report calls it "3-Methylglutaric aciduria (lab)"; HP calls it **3-Methylglutaric aciduria**
- `HP:0001644` (1 mention) - the report calls it "Dilated cardiomyopathy (sign)"; HP calls it **Dilated cardiomyopathy**
- `HP:0001657` (1 mention) - the report calls it "Prolonged QT interval (ECG)"; HP calls it **Prolonged QT interval**
- `HP:0001511` (1 mention) - the report calls it "Intrauterine growth retardation / small for gestational age"; HP calls it **Intrauterine growth retardation**, and lists "Intrauterine growth retardation, IUGR" among its other names
- `HP:0004856` (1 mention) - the report calls it "Normochromic microcytic anemia (lab)"; HP calls it **Normochromic microcytic anemia**
- `HP:0001414` (1 mention) - the report calls it "microvesicular, per HPO"; HP calls it **Microvesicular hepatic steatosis**, and lists "Microvesicular steatosis" among its other names
- `HP:0001324` (1 mention) - the report calls it "Muscle weakness / hypotonia"; HP calls it **Muscle weakness**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `OMIM`, `Orphanet`, `ORPHA`, `MGI`, `RGD`, `SGD`.