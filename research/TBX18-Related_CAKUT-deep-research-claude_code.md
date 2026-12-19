---
provider: claude_code
cached: false
start_time: '2026-12-05T05:12:30.529027'
end_time: '2026-12-05T05:21:38.472357'
duration_seconds: 547.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TBX18-Related CAKUT
  mondo_id: MONDO:0027676
  category: Mendelian
  causal_genes: TBX18
  omim_id: OMIM:143400
  synonyms: congenital anomalies of kidney and urinary tract type 2; TBX18 congenital
    anomaly of kidney and urinary tract; congenital anomaly of kidney and urinary
    tract caused by mutation in TBX18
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
  web_search_requests: 7
  num_turns: 21
  total_cost_usd: 3.0337022499999997
  session_id: b73b4d92-6c30-4723-8efe-e9c9c169d2f0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 135
  retrieval_calls: 133
  assistant_text_blocks: 4
citation_count: 15
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 40
  quotes_valid: 32
  quotes_unsupported: 8
  unsupported_quote_references:
  - PMC:PMC12327334
  relevance_assessed: 36
  on_topic: 28
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 10
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: DOID:0080207
    reported_labels:
    - Disease Ontology
    ontology_label: congenital anomalies of the kidney and urinary tract 2
  - term_id: NCIT:C15284
    reported_labels:
    - 3 index-family members
    ontology_label: Nephrectomy
  - term_id: NCIT:C51993
    reported_labels:
    - Generic practice
    ontology_label: Antibiotic Prophylaxis
  labels_variant: 10
  unresolvable_prefixes:
  - OMIM
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TBX18-Related CAKUT
- **MONDO ID:** MONDO:0027676 (if available)
- **Causal gene(s):** TBX18
- **OMIM:** OMIM:143400
- **Synonyms:** congenital anomalies of kidney and urinary tract type 2; TBX18 congenital anomaly of kidney and urinary tract; congenital anomaly of kidney and urinary tract caused by mutation in TBX18
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TBX18-Related CAKUT** covering all of the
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

Still gathering sources: the core TBX18 papers are in hand, and I'm now pulling the key abstracts, ClinVar/ClinGen data, 6q14 deletion reports and management references.

Core evidence is collected; I'm waiting on one last literature fetch (UPJO management and cohort yield) and verifying ontology IDs in the meantime.

## Task 1: PubMed efetch (7 records)

URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32537441,34059960,29904178,27381532,41576029,34118250,30594504&rettype=abstract&retmode=text (verbatim abstracts, all 7 present)

**PMID 32537441.** "Managing Ureteropelvic Junction Obstruction in the Young Infant." Front Pediatr, 2020. Passoni NM, Peters CA. This is an abstract-only narrative review, and the abstract has no numeric incidence, pyeloplasty success rate, observation outcome rate, or MAG3/ultrasound figures. Those would be in the full text (PMC7267033), which I did not fetch.
- "management of congenital UPJ obstruction has become progressively observational"
- "despite the lack of precise predictors of outcome"
- "many children will have resolution of their hydronephrosis and healthy kidneys"
- "Surgical intervention for the young infant, under 6 months, has become relatively infrequent"
- "such as the solitary kidney or in child with infection"
- "minimally invasive pyeloplasty has become commonly performed, it is often withheld from those under 6 months"

**PMID 34059960.** "Responsible genes in children with primary vesicoureteral reflux: findings from the Chinese Children Genetic Kidney Disease Database." World J Pediatr, 2021. Liu JL et al.
- "A total of 379 unrelated patients (male: female 219:160) with primary VUR were recruited."
- "A monogenic cause was identified in 28 patients (7.39%)."
- "PAX2, TNXB, GATA3 and SLIT2 were the main underlying monogenic causes and accounted for up to 46.4% of monogenic VUR."

**PMID 29904178.** "The phenotypic spectrum of proximal 6q deletions based on a large cohort derived from social media and literature reports." Eur J Hum Genet, 2018. Engwerda A et al.
- "Congenital heart defects could be linked to deletions of MAP3K7 (6q15) or TBX18 (6q14.3)."
- "Here we describe a cohort of 20 newly identified individuals and 25 literature cases with a proximal 6q deletion."

**PMID 27381532.** "Sonic hedgehog, TBX18, and TSHZ3 proteins involved in pyeloureteral motility development are overexpressed in ureteropelvic junction obstruction." Saudi Med J, 2016. Yilmaz O et al. This is the most UPJO-relevant TBX18 abstract in the set.
- "42 patients who had undergone surgery due to UPJ obstruction (group 1) were included in the study."
- "Gene product expressions of SHH, TBX18 and TSHZ3 are statistically higher in patients with UPJ obstruction"
- "Intense inflammation was found to be related with nuclear staining for TBX18."

**PMID 41576029.** "Transcription factor ZEB2 is essential for ureteral smooth muscle cell differentiation." PLoS Genet, 2026. Kumar S et al. Mouse study.
- "Deleting Zeb2 in these cells caused hydroureter and hydronephrosis, indicating obstructive uropathy."
- "the TAGLN+ACTA2+ ureteral smooth muscle cell (SMC) layer was absent in Zeb2 cKO mice"
- "Zeb2 cKO mice had significantly decreased TBX18 expression but increased SOX9 expression"

**PMID 34118250.** "Tbx18-positive cells-derived myofibroblasts contribute to renal interstitial fibrosis via transforming growth factor-β signaling." Exp Cell Res, 2021. Yuan X et al. Mouse study.
- "Tbx18-positive cells may act as profibrotic progenitor cells in a pathological condition of UUO-induced injury."
- "Tbx18-positive cells contribute to the development of the urinary system, especially renal fibroblasts"

**PMID 30594504.** "An extended regulatory landscape drives Tbx18 activity in a variety of prostate-associated cell lineages." Dev Biol, 2019 (Epub 2018). Negi S et al. Mouse study, prostate rather than kidney.
- "identified ECR1, previously described to regulate Tbx18 expression in ureter, as an active regulator of UGS expression"
- "Tbx18-expressing precursors differentiate into wide array of cell types in multiple tissue compartments"

## Task 2: PMC12327334

Read: https://pmc.ncbi.nlm.nih.gov/articles/PMC12327334/ (loaded, no captcha). Read in two passes, so the body text and conclusion were read verbatim.

**Citation.** Costigan CS, Rosenblum ND. "Understanding ureteropelvic junction obstruction: how far have we come?" Front Urol. 2023 Apr 19;3:1154740. doi:10.3389/fruro.2023.1154740. PMCID PMC12327334. The page lists PMID 40778044.

**Quotes (verbatim):**
- Incidence: "Ureteropelvic junction obstruction (UPJO) has been reported to account for up to two-thirds of cases of antenatal hydronephrosis". The page gives no "1 in N births" figure for UPJO. Its only prevalence figure is for all CAKUT: "The prevalence of CAKUT is estimated at 1.6 per 1000 live births".
- Male:female ratio, left-side predominance, bilateral frequency: not stated anywhere in the verbatim text.
- TBX18: "Heterozygous variants of TBX18 have been associated with human CAKUT, including UPJO" (underscores in the source are markdown italics).
- Genetics: "monogenic causes of UPJO, specifically, have yet to be consistently found in humans."
- Genetics: "In most cases, a monogenic cause is not identifiable, suggesting that no single molecular pathway is responsible"
- TBX18 reference 35 title: "Mutations in TBX18 cause dominant urinary tract malformations"
- Histology: "Gross observations have included smooth muscle hypertrophy, perifasicular fibrosis, and inflammatory cell infiltration" (the "perifasicular" spelling is in the source)
- Histology: "Muscular hypoplasia has also been described with thin muscle fibers, dense interwoven collagenous network"
- Histology: "an increased collagen-to-smooth muscle ratio which has been a consistent finding". The page uses "Cajal-like cells (CLCs)", not "interstitial cells of Cajal": "The other pacemaker population consists of Cajal-like cells (CLCs), which are spread throughout the ureter"
- Natural history: "The long-term outcome is generally considered favorable for children with UPJO"; "this is based on relatively few long-term studies."
- Natural history: "even children with severe hydronephrosis initially can demonstrate resolution over time"
- Natural history: "A large meta-analysis of over 1000 children supported that 80% of those with unilateral UPJO" (the full sentence continues with "can be managed conservatively and safely")
- Surgical intervention: "a significant proportion of children who are initially managed conservatively will go on to need surgical intervention"
- Surgical success: "those who undergo pyeloplasty, it is clear that long-term follow-up is warranted". No pyeloplasty success rate is given.
- Biomarkers: "was found to be predictive of reduced renal function in children with UPJO" (MMP-7 with TIMP-2)
- Biomarkers: "The technique distinguished patients with UPJO requiring surgery from those with transient dilatation and healthy controls" (NMR metabolomics)
- MAG3: "MAG-3 is affected by GFR and hence is not as reliable in younger infants with a naturally lower GFR"
- MAG3: "It is typically deferred until 2-3 months of life for this reason"
- Ultrasound: "Regarding radiological assessment, ultrasonography is the first line."

## Task 3: CAKUT exome search

Search: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=(CAKUT[ti]+OR+%22congenital+anomalies+of+the+kidney+and+urinary+tract%22[ti])+AND+(exome[tiab])+AND+(monogenic[tiab]+OR+diagnostic+yield[tiab])&retmax=40. Count 23, all 23 IDs returned. The efetch was read for all 23 records. Records 1–20 were read verbatim and records 21–23 are from a model summary (marked below).

**Hits (PMID, first author, year, journal, title):**
1. 41515896, Fourikou M, 2025, Int J Mol Sci, "From Genes to Malformations: Molecular Mechanisms Driving the Pathogenesis of CAKUT" (review)
2. 40777246, Merz LM, 2025, bioRxiv preprint, "CAKUT variants in PRPF8, DYRK2, and CEP78"
3. 40223730, Merz LM, 2025, Genet Med, "Trio exome sequencing identifies de novo variants in novel candidate genes in 19.62% of CAKUT families"
4. 39363241, Li K, 2024, Prenat Diagn, "Contribution of Genomic Imbalance in Prenatal CAKUT: A Multi-Center Cohort Study"
5. 38154558, Riedhammer KM, 2024, Kidney Int, "Implication of transcription factor FOXD2 dysfunction in syndromic CAKUT"
6. 38025229, Werfel L, 2023, Kidney Int Rep, "Diagnostic Yield and Benefits of Whole Exome Sequencing in CAKUT Patients Diagnosed in the First Thousand Days of Life"
7. 37499630, Schierbaum LM, 2023, Nephron, "Prioritization of Monogenic CAKUT Candidate Genes with Existing Single-Cell Transcriptomics Data of the Human Fetal Kidney"
8. 37468454, Saygılı S, 2023, Clin Genet, "A novel homozygous missense variant in TBC1D31 in a consanguineous family with CAKUT"
9. 36993625, Riedhammer KM, 2023, medRxiv preprint, "Implication of FOXD2 dysfunction in syndromic CAKUT"
10. 36922632, Riedhammer KM, 2023, Eur J Hum Genet, "Exome sequencing in individuals with CAKUT: a single-center experience"
11. 36694287, Kolvenbach CM, 2023, Am J Med Genet A, "A homozygous truncating ETV4 variant in a Nigerian family with CAKUT"
12. 36185583, Wu CW, 2022, Eur Urol Open Sci, "Copy Number Variation Analysis Facilitates Identification of Genetic Causation in Patients with CAKUT"
13. 34979951, Narikot A, 2022, BMC Nephrol, "Deciphering the mutation spectrum in south Indian children with CAKUT"
14. 34906515, Seltzsam S, 2022, Genet Med, "Reverse phenotyping facilitates disease allele calling in exome sequencing of patients with CAKUT"
15. 32666543, Saygılı S, 2020, Clin Genet, "A homozygous HOXA11 variation as a potential novel cause of AR CAKUT"
16. 32475988, Wu CW, 2020, Genet Med, "Phenotype expansion of heterozygous FOXC1 pathogenic variants toward involvement of CAKUT"
17. 31708116, Mann N, 2019, Am J Hum Genet, "CAKUT and Autonomic Dysfunction Caused by Acetylcholine Receptor Mutations"
18. 31230195, Kitzler TM, 2019, Hum Genet, "COL4A1 mutations as a potential novel cause of autosomal dominant CAKUT in humans"
19. 30143558, van der Ven AT, 2018, J Am Soc Nephrol, "Whole-Exome Sequencing Identifies Causative Mutations in Families with CAKUT"
20. 28566479, Heidet L, 2017, J Am Soc Nephrol, "Targeted Exome Sequencing Identifies PBX1 as Involved in Monogenic CAKUT"
21. 28387813, Lei TY, 2017, Nephrol Dial Transplant (summary only)
22. 26281895, Nicolaou N, 2015, Nat Rev Nephrol (summary only)
23. 26026792, Hwang DY, 2015, Hum Genet (summary only)

**Six largest exome cohorts (sample size verbatim from abstracts):**

- **34906515, Seltzsam 2022:** 731 families. "In 83 of 731 (11.4%) families, we detected a likely CAKUT-causing genetic variant" (174-gene exome review).
- **32475988, Wu CW 2020:** 550 families. "Exome sequencing was performed in 550 CAKUT-affected families." No overall yield is stated; the paper is a FOXC1 phenotype study.
- **31230195, Kitzler 2019:** 550 families. "We performed whole exome sequencing (WES) in 550 families with CAKUT." No overall yield is stated; the paper is a COL4A1 study.
- **30143558, van der Ven 2018:** 232 families. "In 29 families (13%), we detected a causative mutation in a known gene for isolated or syndromic CAKUT" and "as the cause of disease in 14% of the CAKUT families in this study."
- **40223730, Merz 2025:** 209 trio families. "Trio analysis yielded in the identification of CAKUT candidate genes in 96 of 209 trio families (45.93%)." and "In 41 of 209 cases, we detected strong de novo variants in 45 potential novel CAKUT candidate genes (19.62%)."
- **28566479, Heidet 2017:** 204 patients, targeted exome (330 genes). The results section fell outside the verbatim text I read. Per the model summary, it reports 36/204 (17.6%), but I have not verified this against the abstract.

Smaller but relevant: 38025229, Werfel 2023, 100 patients: "In 25% of these mostly sporadic patients with CAKUT, a rare likely pathogenic or pathogenic variant was identified". 36922632, Riedhammer 2023, 86 individuals: "A monogenic cause can be identified in ~12% of affected individuals."

**CNV yield (verbatim):**
- 36185583, Wu CW 2022, 170 families: "we detected a pathogenic CNV known to cause CAKUT in nine families (5.29%, 9/170)." Adding CNV analysis raised diagnosis "from 13% on WES to 18% on WES + CNV analysis combined."
- 39363241, Li K 2024, 457 fetuses: "In our multi-center cohort, 5.3% (24/457) of fetuses had pathogenic CNVs (pCNV);" Pooled literature (2746 fetuses): "6.6% (180/2746)." SNV/indel analysis added "at least 16.5% (63/381)".

**TBX18:** None of the verbatim abstracts in this set mentions TBX18. The model summary says the same for the rest. TBX18 appears in the CAKUT cohort literature only in the 27381532 and 41576029 abstracts from Task 1, and as a mouse gene.

**Not in the hit list:** Verbitsky 2019, Ahn 2020, and Bekheirnia 2017 did not appear in this search, so I did not look them up. Rasouly appears only as a middle author (position 12) on 40777246, not as first author. I did not construct PMIDs for any of the named papers.

## Limits

- Records 21–23 (28387813, 26281895, 26026792) and the Heidet 28566479 results are from a model summary. I did not verify them against the verbatim abstracts, so treat their details as unverified.
- The 26026792 summary gives a sample size of 749, but its wording is garbled ("Hwang (26startup 2015)"). I did not confirm it.
- The model summary of the Task 3 efetch also misattributed record 9 (36993625) as "not stated." The verbatim text names Riedhammer KM.
- The Task 2 quotes are all verbatim from the PMC page. The PMC page's demographic statistics (male:female, left-side, bilateral) are absent from the verbatim body text, not just from a summary.

# TBX18-Related CAKUT (CAKUT2; MONDO:0027676; OMIM 143400): Disease Characteristics Report

**Scope and interpretation.** This report covers the autosomal-dominant congenital anomaly of the kidney and urinary tract caused by heterozygous variants in **TBX18** (HGNC:11595, 6q14.3), following the MONDO and OMIM identifiers given.

**Limits of retrieval.**
- OMIM, Orphanet and LOVD pages blocked automated access, so OMIM content is cited only through mirrors (MedGen, UniProt, MONDO, ClinVar) and search snippets.
- Abstract quotes are short verbatim fragments.
- Airik 2006 was read as abstract only; the full text was blocked.
- The human evidence base is essentially one primary paper (Vivante 2015, four families). Where a section relies on generic CAKUT or UPJO literature, or on inference, I say so.

---

## 1. Disease Information

**Overview.** TBX18-related CAKUT is a Mendelian developmental disorder of the upper urinary tract caused by heterozygous variants in **TBX18**, a T-box transcriptional repressor. The predominant phenotype is obstructive uropathy: ureteropelvic junction obstruction (UPJO), hydronephrosis and hydroureter. Renal hypodysplasia, vesicoureteral reflux and end-stage kidney disease occur less often (PMID 26235987; [PMC4862256](https://pmc.ncbi.nlm.nih.gov/articles/PMC4862256)).

- The discovery paper states: "dominant-negative TBX18 mutations cause human CAKUT by interference with TBX18 transcriptional repression" (PMID 26235987).
- A 2017 review describes TBX18 mutations as causing CAKUT, "predominantly hydroureter" (PMID 28057266).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0027676, "congenital anomalies of kidney and urinary tract 2"; parent MONDO:0019719 | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0027676) |
| OMIM (phenotype) | 143400 | MONDO xref; [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1804316) |
| OMIM (gene) | 604613 | [HGNC](https://rest.genenames.org/fetch/symbol/TBX18) |
| MedGen / UMLS | 1804316 / C5574705 | MedGen |
| Disease Ontology | DOID:0080207 | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:143400) |
| GARD | 25500 | MONDO xref; MedGen link |
| UniProt disease | DI-04535 (protein O95935) | UniProt |
| Orphanet | No disease-specific code in the MONDO record. ClinVar trait records list Orphanet 2190 for this condition; I could not verify what that code denotes. | MONDO; ClinVar |
| ICD-10 / ICD-11 / MeSH | No disease-specific code retrieved | — |

**MONDO definition:** "Any congenital anomaly of kidney and urinary tract in which the cause of the disease is a mutation in the TBX18 gene."

**Synonyms.**
- MONDO: CAKUT2; congenital anomalies of kidney and urinary tract type 2; TBX18 congenital anomaly of kidney and urinary tract; congenital anomaly of kidney and urinary tract caused by mutation in TBX18.
- MedGen: pelviureteric junction obstruction; PUJO; UPJO; ureteropelvic junction obstruction.
- Disease Ontology also lists "Multicystic Dysplastic Kidney", a legacy label for OMIM 143400.

**Evidence type.** Disease-level knowledge comes from aggregated family and cohort genetics (four families with individual-level phenotype tables in PMID 26235987) and curated databases, not from EHR-derived data.

---

## 2. Etiology

**Causal factor.** Germline heterozygous TBX18 variants: one truncating and two missense variants in the discovery study (PMID 26235987). No environmental or infectious cause is known.

**Genetic risk factors**
- Causal variants are listed in Section 4.
- Interacting genes from mouse and biochemical work are plausible but unproven human modifiers:
  - SIX1: "Six1 and Tbx18 genetically interact to synergistically regulate SMC development and ureter function" (PMID 20110314).
  - SOX9: "Sox9 genetically interacts with the T-box transcription factor 18 gene (Tbx18) during ureter development" (PMID 20881014).
  - ZMYM2: "we confirmed the binding of TBX18 to ZMYM2, a component of the CoREST transcriptional corepressor complex" (PMID 34935912).
- No GWAS susceptibility loci specific to this disorder were retrieved.

**Environmental risk factors, protective factors, gene–environment interactions.** Nothing specific to TBX18-related CAKUT was retrieved. Family history is the only established risk factor.

---

## 3. Phenotypes

Frequencies are from the 12 individuals in four families in Table 1 of PMID 26235987. Carrier status was not stated for two of these, so the numbers are small and approximate.

| Phenotype | HPO term | Type | Onset | Frequency and notes |
|---|---|---|---|---|
| Ureteropelvic junction obstruction | HP:0000074 | Sign (imaging) | Prenatal to adult | 4 of 7 in the index family; 3 bilateral, 2 unilateral overall when counting laterality entries as tabulated |
| Hydronephrosis | HP:0000126 | Sign | Prenatal to age 49 | Predominant feature; often bilateral |
| Fetal pyelectasis / prenatal hydronephrosis | HP:0010945 | Prenatal sign | Prenatal | 2 individuals (IV1 in A3880; II1 in A2900) |
| Hydroureter / congenital megaureter | HP:0000072 / HP:0008676 | Sign | Congenital | 1 of 12 (megaureter with ureterocele) |
| Ureterovesical junction obstruction | HP:0030735 | Sign | Infancy | 1 of 12 (bilateral; proband IV3) |
| Ureterocele | HP:0000070 | Sign | Congenital | 1 of 12 |
| Duplicated collecting system | HP:0000081 | Sign | Incidental | 1 of 12 (asymptomatic adult) |
| Renal hypoplasia / small kidneys | HP:0000089 | Sign | Congenital | About 3 of 12 |
| Renal dysplasia; hyperechogenic kidneys | HP:0000110; HP:0004719 | Sign | Prenatal | 1 of 12 (p.Lys163Glu case) |
| Vesicoureteral reflux | HP:0000076 | Sign | Childhood | 1 of 12 (grade III, left) |
| Flank pain / back pain | HP:0030157 / HP:0003418 | Symptom | Age 8–43 | 4 of 7 in the index family |
| Hematuria | HP:0000790 | Sign | Adult (49) | 1 of 12 |
| Urinary tract infection | HP:0000010 (if recurrent) | Symptom | Age 1 | 1 of 12 |
| Stage 5 chronic kidney disease | HP:0003774 | Outcome | By age 13 in one | 2 of 12 |
| Elevated creatinine | HP:0003259 | Laboratory | — | Uncommon; creatinine was normal in all 7 index-family members (0.36–1.06 mg/dl) |

**Other phenotype notes**
- Renal size asymmetry was reported in two members of family A2900; no HPO term was found for it.
- MedGen's HPO list for CAKUT2 matches this set: backache, flank pain, hydronephrosis, congenital hypoplasia of kidney, congenital dilatation of ureter, pelviureteric junction obstruction, hydroureter, renal insufficiency, hyperechogenic kidneys, renal dysplasia ([MedGen 1804316](https://www.ncbi.nlm.nih.gov/medgen/1804316)).
- Severity is variable, from asymptomatic imaging findings to ESKD.
- The course is congenital and structural; symptoms are often episodic (pain, infection).
- No extra-renal features were reported. The authors state that none of the individuals had bone or heart malformations (PMC4862256).
- No disease-specific quality-of-life data exist.

---

## 4. Genetic / Molecular Information

**Gene.** TBX18, T-box transcription factor 18.
- Identifiers: HGNC:11595; NCBI Gene 9096; Ensembl ENSG00000112837; UniProt O95935 (607 aa); OMIM 604613.
- Location: 6q14.3; MANE Select NM_001080508.3 ([HGNC](https://rest.genenames.org/fetch/symbol/TBX18)).
- T-box DNA-binding domain: residues 143–330 (UniProt).

**Variants reported**

| Variant (NM_001080508) | Type | Source | Classification and population data |
|---|---|---|---|
| c.1010del, p.Gly337Valfs*19 | Frameshift, exon 7 | Family A3880, 7 affected (PMID 26235987) | ClinVar VCV000208527, Pathogenic/Likely pathogenic, no assertion criteria. Absent from about 112,000 ExAC chromosomes. |
| c.487A>G, p.Lys163Glu | Missense, T-box | Family ICH_006 | ClinVar VCV000208529, Pathogenic, no assertion criteria. Absent from controls. |
| c.1570C>T, p.His524Tyr | Missense | Two Albanian families (A2900, A2385) | Seen twice heterozygously in about 120,000 controls. Not among ClinVar P/LP records. |
| c.692_693insT, p.Glu233fs | Frameshift | ClinVar VCV001177415 | Pathogenic, single submitter with criteria (2021) |
| c.1045C>T, p.Arg349Ter | Nonsense | ClinVar VCV002441800 | Pathogenic, single submitter with criteria (2022) |
| c.1654G>T, p.Gly552Ter | Nonsense | ClinVar VCV003899978 | Likely pathogenic, no assertion criteria (2024) |
| c.1802A>G, p.Gln601Arg | Missense | ClinVar VCV001344613 | Likely pathogenic, no assertion criteria (2018) |
| c.490G>A p.Ala164Thr; c.1576C>T p.Pro526Ser | Missense | PMID 26235987 | Not considered disease-causing by the authors; no functional defect |

**Variant-level notes**
- ClinVar holds 295 TBX18 records, 19 of them pathogenic or likely pathogenic. Most of those 19 are large multi-gene 6q copy-number variants rather than single-gene variants.
- All disease variants are germline; there is no somatic role in this disorder.
- No ClinGen gene–disease validity or dosage curation is published. GenCC lists Strong (2), Moderate (1) and Limited (1) assertions ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11595)).
- Genomics England PanelApp rates TBX18 Green on the CAKUT panel, monoallelic ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/234/gene/TBX18)).
- gnomAD constraint: pLI 0.73, LOEUF 0.55 (21 observed vs 55 expected loss-of-function variants), missense Z −0.61. This is moderate loss-of-function intolerance and no missense constraint.

**Functional consequence.** The authors propose a dominant-negative mechanism (in vitro evidence, PMID 26235987):
- Mutant proteins localise to the nucleus and dimerise with wild-type protein.
- They "had prolonged protein half life" (wild type 2.5 h; over 30 h, 15 h and 4 h for the three mutants).
- They "exhibited reduced transcriptional repression activity compared to wild-type TBX18".
- "The p.Lys163Glu substitution altered an amino acid residue critical for TBX18-DNA interaction".
- All three still bound SIX1 and the Groucho corepressor TLE3.

**Haploinsufficiency is unresolved.** The discovery paper argues haploinsufficiency plays only a minor role, because only 7% of 41 Tbx18+/− mice had a mild proximal hydroureter. However, ClinVar submitters have since classified simple truncating variants as pathogenic, which implicitly assumes loss of function. No functional data were found for those newer variants.

**Chromosomal abnormalities**
- ClinVar contains several pathogenic 6q14 deletions that include TBX18, for example VCV002498333 (6q14.1–14.3, about 20 genes) and VCV001340905 (6q14.1–15, about 22 genes). Their recorded conditions are non-specific.
- A cohort of 45 proximal 6q deletions linked TBX18 to heart rather than kidney defects: "Congenital heart defects could be linked to deletions of MAP3K7 (6q15) or TBX18 (6q14.3)" (PMID 29904178).
- A web search surfaced a 100-kb TBX18 duplication in a CAKUT copy-number study ([doi:10.1038/s41588-018-0281-y](https://doi.org/10.1038/s41588-018-0281-y)); I did not verify this against the paper.

**Regulatory and epigenetic information.** In mouse, a distant downstream enhancer (ECR1) drives urogenital Tbx18 expression. A translocation 78 kb downstream reproduces the null urinary phenotype: "12Gso down-regulates Tbx18 expression in a manner that is both spatially- and temporally-specific" (PMID 24854998). No human regulatory variants or disease-specific epigenetic data were retrieved.

**Modifier genes.** None proven in humans; candidates are SIX1, SOX9 and ZMYM2 (Section 2).

---

## 5. Environmental Information

Not applicable as a primary cause. No toxin, lifestyle or infectious trigger specific to this disorder was retrieved. Urinary tract infection is a complication, not a cause.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. **A heterozygous TBX18 variant produces a stable, repression-defective protein.** The mutant protein retains dimerisation and nuclear localisation. *Demonstrated in vitro in HEK293 cells* (PMID 26235987).
2. **This leads to reduced net TBX18 repressor activity in ureteric mesenchymal progenitors.** The mutant is thought to sequester wild-type protein in inactive dimers. *Dominant-negative action is inferred from reporter assays; it has not been shown in vivo.* TBX18 normally represses via Groucho/TLE corepressors: Tbx18 and Tbx15 "repress transcription in a Groucho-dependent manner" (PMID 17584735).
3. **Loss of repression results in failure to silence metanephric and stromal gene programmes** in the mesenchyme around the distal ureteric bud. *Mouse:* "Tbx18 is required and sufficient to repress metanephric mesenchymal gene programs"; "We identify Wt1 as a functional target of TBX18" (PMID 36960826).
4. **Mis-specified progenitors then leave the ureteric lineage.** *Mouse:* "the mesenchymal lineage adopts a stromal rather than a ureteric smooth muscle fate"; "These cells either contribute to the renal stroma or undergo apoptosis" (PMID 23685333). Cells are "largely dislocalized to the surface of the kidneys" (PMID 16511601).
5. **This leads to a failure to form the mesenchymal domain that receives epithelial signals.** TBX18 acts by "generating a mesenchymal domain around the distal ureteric bud where SHH and BMP4 signaling can occur" (PMID 36960826). A commentary summarises this as maintaining Shh responsiveness in progenitors (PMID 16511599).
6. **The remaining mesenchyme fails to become smooth muscle.** It "failed to differentiate into smooth muscles, but instead became fibrous and ligamentous tissue" (PMID 16511601, mouse).
7. **Absent or deficient smooth muscle results in functional obstruction** through failed peristalsis, without a physical blockage. "Absence of ureteral smooth muscles resulted in a short hydroureter and hydronephrosis at birth" (PMID 16511601). *In humans the smooth-muscle defect is inferred, not shown histologically in TBX18 carriers.*
8. **Urine stasis leads to hydronephrosis, pain, infection and haematuria.** *Clinical observation* (PMID 26235987).
9. **Branch A: chronic obstruction is proposed to cause secondary renal hypodysplasia.** The authors suggest the hypodysplasia may develop as a "sequence". *Inferred.*
10. **Branch B: a direct renal role of TBX18 may contribute.** *Mouse:* Tbx18-null kidneys show "large reduction in vasculature density and dilation of glomerular capillary loops", and explant work "excluded the possibility that the defects observed in the mutant were caused by ureter obstruction" (PMID 24727670). *Not shown in humans.*
11. **Severe bilateral disease leads to chronic kidney disease and ESKD** in a minority (2 of 12 individuals; PMID 26235987).

**Upstream regulators of Tbx18 (mouse)**
- BMP4/SMAD: "Expression of Msx2, Pparg, Gata6, Id genes, Tbx18, and Snai1 requires direct BMP4 signaling input" (PMID 42017529).
- Smad4: loss "significantly reduced the expression of genes, including Sox9, Tbx18 and Myocardin" (PMID 25127126).
- ZEB2: "Zeb2 cKO mice had significantly decreased TBX18 expression" (PMID 41576029).
- Hnf1b/Pax2 compound mutants show reduced Bmp4 and Tbx18 transcripts (PMID 22511595).

**Protein interactions**
- UniProt: homodimer; heterodimer with TBX15; interacts with GATA4, NKX2-5, SIX1 and TLE3.
- Proteomics: "CBFB, CHD7 and IKZF2 enhanced the transcriptional repression of TBX18" (PMID 30071041); ZMYM2/CoREST binding (PMID 34935912).
- "Two missense mutations in SIX1 from BOR patients reduced or abolished SIX1-TBX18 complex formation" (PMID 20110314).

**Tissue damage and human tissue data**
- Generic UPJO histology shows "an increased collagen-to-smooth muscle ratio which has been a consistent finding" (Costigan & Rosenblum 2023, [PMC12327334](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327334/)).
- In a mouse obstruction model, "Tbx18-positive cells may act as profibrotic progenitor cells" (PMID 34118250).
- In non-genotyped human UPJO tissue, SHH, TBX18 and TSHZ3 expression was "statistically higher in patients with UPJ obstruction" (PMID 27381532). This is a secondary or reactive observation, not evidence about the Mendelian disorder.

**Molecular profiling and advanced technologies**
- Transcriptome and target analyses in Tbx18-mutant mouse ureters underpin PMID 36960826.
- Human and mouse pluripotent-stem-cell ureteral organoids exist: "Some of the pathological features associated with the loss of Tbx18/TBX18 in mice and humans" "can be modeled using induced SPs lacking functional TBX18" (PMID 40541956).
- No proteomic, metabolomic, lipidomic or spatial data specific to patients were retrieved.
- Metabolic and immune mechanisms are not primary features.

**Suggested ontology terms**
- GO biological process: ureter development (GO:0072189); ureter smooth muscle cell differentiation (GO:0072193); smooth muscle tissue development (GO:0048745); negative regulation of transcription by RNA polymerase II (GO:0000122); mesenchymal cell differentiation (GO:0048762); ureter smooth muscle contraction (GO:0014849); metanephros development (GO:0001656).
- GO molecular function: DNA-binding transcription repressor activity, RNA polymerase II-specific (GO:0001227).
- GO cellular component: nucleus (GO:0005634).
- CL: ureter smooth muscle cell (CL:1000979); mesenchymal cell (CL:0008019); smooth muscle cell (CL:0000192); kidney interstitial fibroblast (CL:1000692); fibroblast (CL:0000057); pericyte (CL:0000669); mesangial cell (CL:0000650); urothelial cell (CL:0000731).

---

## 7. Anatomical Structures Affected

- **Primary:** ureter (UBERON:0000056); ureteropelvic junction (UBERON:0009972); renal pelvis (UBERON:0001224); ureter smooth muscle (UBERON:0009919); ureterovesical junction (UBERON:0009973).
- **Secondary:** kidney (UBERON:0002113), through hydronephrosis and hypodysplasia.
- **Unaffected in mouse:** urinary bladder (UBERON:0001255). "Loss of Tbx18 does not affect differentiation of the adrenal gland, the gonad, the bladder and the kidney" (PMID 23685333).
- **Embryonic origin:** ureteric mesenchyme (no UBERON term found), a population distinct from metanephric mesenchyme (UBERON:0003220).
- **Tissue and cell:** mesenchyme-derived smooth muscle and adventitial fibroblasts; the urothelium (UBERON:0001254) is not the primary site.
- **Subcellular:** nucleus (GO:0005634).
- **Laterality:** unilateral or bilateral; bilateral involvement is frequent (at least 6 of 12 in PMID 26235987).
- **Body system:** urinary only. No cardiac or skeletal involvement was reported in carriers, despite roles for TBX18 in heart and vertebral development (UniProt).

---

## 8. Temporal Development

- **Onset:** congenital malformation. Presentation ranged from prenatal ultrasound to age 49, and some carriers were asymptomatic at ages 6–28 (PMID 26235987).
- **Onset pattern:** insidious, or acute with pain or infection.
- **Progression:** variable. Most index-family members kept normal creatinine into their fifth to seventh decades, though several needed surgery; two unrelated individuals reached ESKD in childhood.
- **Duration:** lifelong structural anomaly. Generic UPJO data indicate hydronephrosis can resolve spontaneously: "even children with severe hydronephrosis initially can demonstrate resolution over time" (PMC12327334).
- **Critical period:** in mouse, Tbx18 acts in undifferentiated ureteric mesenchyme before smooth muscle differentiation, during ureter specification (PMID 16511601; 36960826). The human equivalent is the first trimester (inferred).

---

## 9. Inheritance and Population

**Epidemiology**
- The disorder is very rare; no prevalence figure exists.
- Yield in CAKUT cohorts: 4 families among 1,295 screened (about 0.3%) in PMID 26235987; 2 of 379 children with primary VUR had TBX18 as the monogenic cause (PMID 34059960).
- Context: "The prevalence of CAKUT is estimated at 1.6 per 1000 live births" (PMC12327334).
- Monogenic causes are found in roughly 11–14% of CAKUT families by exome sequencing: "In 83 of 731 (11.4%) families" (PMID 34906515); "In 29 families (13%)" (PMID 30143558).

**Inheritance**
- Autosomal dominant. The index pedigree spanned four generations with seven affected carriers; seven unaffected relatives with normal imaging did not carry the variant.
- Penetrance: appeared complete in the index family, and PanelApp lists "Complete". This rests on one family. The p.His524Tyr variant occurring twice in controls suggests reduced penetrance or uncertain pathogenicity for that allele.
- Expressivity: markedly variable, both within and between families.
- De novo status: not stated for any reported variant.
- No data on anticipation, germline mosaicism, founder effects, consanguinity or carrier frequency. The recurrence of p.His524Tyr in two Albanian families could reflect a shared ancestral allele, but this was not tested.
- Reported ancestries: Hispanic (USA), Albanian, British, and Chinese (the VUR cohort).
- Sex ratio and age distribution: not reported for this disorder.

---

## 10. Diagnostics

**Imaging (generic UPJO practice)**
- "Regarding radiological assessment, ultrasonography is the first line" (PMC12327334).
- Diuretic renography (MAG3) assesses drainage and split function: "It is typically deferred until 2-3 months of life" (PMC12327334).
- Voiding cystourethrography is used for suspected VUR; this is standard practice and was not retrieved from a specific source.

**Laboratory**
- Serum creatinine and eGFR, urinalysis and urine culture.
- No disease-specific biomarker. Investigational urinary markers for UPJO exist; MMP-7 with TIMP-2 "was found to be predictive of reduced renal function in children with UPJO" (PMC12327334).

**Histology**
- No biopsy data in TBX18 carriers.
- TBX18 immunostaining localises to renal pelvic and ureteral smooth muscle cells in normal human tissue (PMC4862256).

**Genetic testing**
- Exome sequencing or a CAKUT gene panel that includes TBX18 is the practical approach; single-gene testing is rarely indicated.
- Copy-number analysis adds yield in CAKUT generally: diagnosis rose "from 13% on WES to 18% on WES + CNV analysis combined" (PMID 36185583). In fetal CAKUT, "5.3% (24/457) of fetuses had pathogenic CNVs" (PMID 39363241).
- Microarray detects 6q14 deletions or duplications involving TBX18.
- Karyotype, FISH, mitochondrial and repeat-expansion testing are not applicable.
- Omics-based diagnostics are not established.

**Variant interpretation caution.** Evidence for a dominant-negative mechanism came from functional assays, and two rare missense variants (p.Ala164Thr, p.Pro526Ser) were functionally normal and judged benign. Novel missense variants should therefore not be assumed pathogenic without segregation or functional support.

**Differential diagnosis.** Other monogenic CAKUT (HNF1B, PAX2, SIX1/EYA1 branchio-oto-renal syndrome, ZMYM2, GATA3, ROBO2, TNXB and others); sporadic non-genetic UPJO, including crossing-vessel obstruction; primary megaureter; primary VUR. The absence of extra-renal features favours TBX18 over syndromic genes.

**Screening.** Cascade testing of relatives, plus renal ultrasound of carriers, is reasonable because carriers can be asymptomatic. This is an inference from the family data, not a guideline.

---

## 11. Outcome / Prognosis

- **Survival:** no mortality data; life expectancy is presumably normal without ESKD.
- **Renal function:** preserved in most. In the index family creatinine was 0.36–1.06 mg/dl at ages 6–68. ESKD occurred in 2 of 12, one by age 13 requiring transplantation (PMID 26235987).
- **Complications:** recurrent pain, urinary tract infection, haematuria, loss of a renal unit (3 nephrectomies among 7 index-family members), chronic kidney disease.
- **Prognostic factors:** bilateral hypodysplasia appears to predict ESKD (inferred from the two ESKD cases). No genotype–phenotype correlation or prognostic biomarker is established.
- **Generic UPJO outlook:** "The long-term outcome is generally considered favorable for children with UPJO", though "based on relatively few long-term studies" (PMC12327334).
- **Quality of life:** no instrument-based data.

---

## 12. Treatment

There is no gene-specific therapy. Management follows general UPJO and CAKUT practice; the treatments below were those recorded in TBX18 families (PMID 26235987) or in generic reviews.

| Treatment | Evidence | NCIT term |
|---|---|---|
| Observation with serial ultrasound and renography | "management of congenital UPJ obstruction has become progressively observational" (PMID 32537441); about 80% of unilateral UPJO managed conservatively in a meta-analysis (PMC12327334). Used in 4 of 12 TBX18 individuals. | Renal Ultrasound (NCIT:C159885) |
| Pyeloplasty (open, laparoscopic, robotic) | Standard for obstructive UPJO; "left kidney surgery" in one family member. A [2023 systematic review](https://link.springer.com/10.1007/s11701-023-01559-1) calls robotic repair a new gold standard with equal success; this comes from a search summary. | No NCIT term found |
| Ureteral stent | 2 index-family members | No NCIT term found |
| Ureteral reimplantation | 2 individuals | No NCIT term found |
| Nephrectomy of a non-functioning unit | 3 index-family members | NCIT:C15284 |
| Antibiotic prophylaxis for UTI or VUR | Generic practice | NCIT:C51993 |
| Dialysis / kidney transplantation | 1 transplanted, 2 with ESKD | NCIT:C15221 / NCIT:C15265 |

- **Infant surgery:** "Surgical intervention for the young infant, under 6 months, has become relatively infrequent", reserved for cases "such as the solitary kidney or in child with infection" (PMID 32537441).
- **Follow-up:** for "those who undergo pyeloplasty, it is clear that long-term follow-up is warranted" (PMC12327334).
- **Pharmacogenomics, gene, cell, RNA, targeted and immune therapies:** none exist.
- **Clinical trials:** I did not search ClinicalTrials.gov, so I cannot state whether any exist.
- **Experimental platform:** stem-cell-derived ureteral organoids are a research tool, not a therapy (PMID 40541956).
- **Genotype-guided care:** limited to surveillance and family testing.

---

## 13. Prevention

- **Primary prevention:** none beyond reproductive options. Prenatal or preimplantation testing is technically possible once a familial variant is known; no guideline specific to this disorder was retrieved.
- **Secondary prevention:** prenatal and postnatal ultrasound in at-risk pregnancies and relatives; cascade genetic testing.
- **Tertiary prevention:** surveillance of renal function, blood pressure and drainage; prompt treatment of infection; timely relief of obstruction; long-term follow-up after surgery.
- **Genetic counselling (NCIT:C15240):** 50% transmission risk, with emphasis on variable expressivity and the limited evidence on penetrance.
- **Immunisation, behavioural, public health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

**Orthologs (NCBI Gene)**

| Species | Gene ID |
|---|---|
| Mouse *Tbx18* | 76365 (MGI:1923615) |
| Rat *Tbx18* | 315870 (RGD:1309856) |
| Zebrafish *tbx18* | 572713 |
| Dog *TBX18* | 481903 |
| Chicken *TBX18* | 395104 |
| Cattle *TBX18* | 517044 |

- **Natural disease:** no naturally occurring TBX18-associated urinary tract disease in companion or farm animals was retrieved. OMIA was not searched directly.
- **Conservation:** TBX18 belongs to "a vertebrate-specific subgroup within the Tbx1-subfamily" (PMID 28057266).
- **Non-mammalian expression:** zebrafish and chick studies report somite, heart and proepicardial expression, with no pronephric phenotype (PMID 12175500; 15257458).
- **Zoonotic transmission:** not applicable.

---

## 15. Model Organisms

| Model | Type | Phenotype and recapitulation | Reference |
|---|---|---|---|
| *Tbx18*−/− mouse | Germline knockout | Hydroureter and hydronephrosis at birth; no ureteral smooth muscle. In newborns (n = 23), 74% had UPJO and 26% bilateral hydroureter. | PMID 16511601; PMC4862256 |
| *Tbx18*+/− mouse | Heterozygous | Mostly normal; 7% of 41 had a mild proximal hydroureter | PMC4862256 |
| *Tbx18* Cre and lineage-tracing lines | Knock-in | Tbx18+ cells are multipotent precursors of ureter smooth muscle, renal stroma, adrenal and gonad | PMID 23685333; 41241216 |
| 12Gso translocation mouse | Regulatory mutant | "urinary and vertebral defects very similar to those associated with Tbx18-null mutations" | PMID 24854998 |
| *Six1*;*Tbx18* and *Sox9*;*Tbx18* compound mutants | Genetic interaction | Synergistic smooth-muscle and ureter defects | PMID 20110314; 20881014 |
| *Tbx18*-mutant prostate | Tissue-specific study | Periductal stroma assumes "a hypertrophic, myofibroblastic state" | PMID 27120339 |
| Tbx18-Cre conditional knockouts (Smad4, Gata2, Zeb2) | Pathway models | Hydroureter with absent or delayed smooth muscle | PMID 25127126; 30916783; 41576029 |
| Stem-cell ureteral organoids, mouse and human, with or without TBX18 | In vitro | Multilayered ureter "exhibiting peristaltic constriction"; TBX18-deficient progenitors model disease features | PMID 40541956 |
| Unilateral ureteral obstruction in Tbx18 reporter mice | Induced | Tbx18+ cells form myofibroblasts in fibrosis | PMID 34118250 |

**Limitations**
- Null mice die perinatally with additional skeletal defects not seen in patients. This is established background that I did not re-verify in this session; the 12Gso abstract mentions vertebral defects.
- The mouse phenotype is recessive: "Tbx18 insufficiency manifests as recessive phenotypes in the upper urinary system" (PMID 24854998). Human disease is dominant.
- No knock-in mouse carrying a human patient allele was found, so the dominant-negative mechanism lacks in vivo confirmation.
- MGI lists no curated mouse models linked to OMIM 143400 ([MGI](https://www.informatics.jax.org/disease/OMIM:143400)).

**Resources:** MGI (MGI:1923615), RGD, ZFIN, GUDMAP, IMSR.

---

## Key Evidence Gaps

1. Human evidence rests on four families from one 2015 paper plus a handful of database submissions and one cohort count. No independent replication with functional data was found.
2. Dominant-negative versus haploinsufficiency remains unresolved, which affects how truncating variants and 6q14 deletions should be interpreted.
3. p.His524Tyr was seen in population controls and is not listed as pathogenic in ClinVar, so its status deserves caution.
4. The discovery paper has internal inconsistencies: "three" versus "five" additional families, and 1,295 "individuals" versus "families".
5. OMIM and Orphanet content and ICD/MeSH codes could not be verified directly.
6. No disease-specific natural history, penetrance, quality-of-life or treatment-outcome data exist.

## Principal Sources

- Vivante A, Kleppa MJ, et al. Am J Hum Genet 2015;97:291–301. PMID 26235987. [PMC4862256](https://pmc.ncbi.nlm.nih.gov/articles/PMC4862256)
- Airik R, et al. J Clin Invest 2006. PMID 16511601. [JCI](https://www.jci.org/articles/view/26027). Commentary: PMID 16511599.
- Bohnenpoll T, et al. Dev Biol 2013. PMID 23685333.
- Weiss AC, et al. Development 2023. PMID 36960826.
- Nie X, et al. Development 2010. PMID 20110314.
- Airik R, et al. Hum Mol Genet 2010. PMID 20881014.
- Farin HF, et al. J Biol Chem 2007. PMID 17584735.
- Xu J, et al. Dev Biol 2014. PMID 24727670.
- Bolt CC, et al. Dev Biol 2014. PMID 24854998. PLoS One 2016. PMID 27120339.
- Rivera-Reyes R, et al. PLoS One 2018. PMID 30071041.
- Lüdtke TH, et al. Biochem J 2022. PMID 34935912.
- Kispert A. Curr Top Dev Biol 2017. PMID 28057266.
- Ibi Y, et al. Nat Commun 2025. PMID 40541956.
- Deuper L, et al. Biochem J 2026. PMID 42017529.
- Kumar S, et al. PLoS Genet 2026. PMID 41576029.
- Yan J, et al. PLoS One 2014. PMID 25127126.
- Liu JL, et al. World J Pediatr 2021. PMID 34059960.
- Engwerda A, et al. Eur J Hum Genet 2018. PMID 29904178.
- Yilmaz O, et al. Saudi Med J 2016. PMID 27381532.
- Yuan X, et al. Exp Cell Res 2021. PMID 34118250.
- Costigan CS, Rosenblum ND. Front Urol 2023. PMID 40778044. [PMC12327334](https://pmc.ncbi.nlm.nih.gov/articles/PMC12327334/)
- Passoni NM, Peters CA. Front Pediatr 2020. PMID 32537441.
- Seltzsam S, et al. Genet Med 2022. PMID 34906515.
- van der Ven AT, et al. J Am Soc Nephrol 2018. PMID 30143558.
- Wu CW, et al. Eur Urol Open Sci 2022. PMID 36185583.
- Li K, et al. Prenat Diagn 2024. PMID 39363241.
- Databases, accessed December 2026: [MedGen 1804316](https://www.ncbi.nlm.nih.gov/medgen/1804316); [MONDO via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0027676); [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:11595); [HGNC](https://rest.genenames.org/fetch/symbol/TBX18); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/234/gene/TBX18); [MGI](https://www.informatics.jax.org/disease/OMIM:143400); ClinVar; gnomAD; UniProt O95935. [OMIM 143400](https://omim.org/entry/143400) and [OMIM 604613](https://omim.org/entry/604613) were seen only as search snippets.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 40 |
| Quoted claims found in source | 32 |
| Quoted claims **not** found in source | 8 |
| References weighed for topical relevance | 36 |
| On topic | 28 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC12327334` *(abstract only)*: "an increased collagen-to-smooth muscle ratio which has been a consistent finding"
  - Text part not found as substring: 'an increased collagen-to-smooth muscle ratio which has been a consistent finding' (note: only abstract available for PMID:40778044, full text may contain this excerpt)
- `PMC:PMC12327334` *(abstract only)*: "even children with severe hydronephrosis initially can demonstrate resolution over time"
  - closest text in source: "Management of these infants presents a clinical conundrum, as distinguishing mild benign cases from those who may develop severe renal impairment is challenging"
- `PMC:PMC12327334` *(abstract only)*: "The prevalence of CAKUT is estimated at 1.6 per 1000 live births"
  - closest text in source: "Ureteropelvic junction obstruction, usually detected as urinary tract dilatation in utero, is one of the most common forms of CAKUT"
- `PMC:PMC12327334` *(abstract only)*: "Regarding radiological assessment, ultrasonography is the first line"
  - Text part not found as substring: 'Regarding radiological assessment, ultrasonography is the first line' (note: only abstract available for PMID:40778044, full text may contain this excerpt)
- `PMC:PMC12327334` *(abstract only)*: "It is typically deferred until 2-3 months of life"
  - Text part not found as substring: 'It is typically deferred until 2-3 months of life' (note: only abstract available for PMID:40778044, full text may contain this excerpt)
- `PMC:PMC12327334` *(abstract only)*: "was found to be predictive of reduced renal function in children with UPJO"
  - closest text in source: "Management of these infants presents a clinical conundrum, as distinguishing mild benign cases from those who may develop severe renal impairment is challenging"
- `PMC:PMC12327334` *(abstract only)*: "based on relatively few long-term studies"
  - Text part not found as substring: 'based on relatively few long-term studies' (note: only abstract available for PMID:40778044, full text may contain this excerpt)
- `PMC:PMC12327334` *(abstract only)*: "those who undergo pyeloplasty, it is clear that long-term follow-up is warranted"
  - Text part not found as substring: 'those who undergo pyeloplasty, it is clear that long-term follow-up is warranted' (note: only abstract available for PMID:40778044, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 23 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 10 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0080207` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **congenital anomalies of the kidney and urinary tract 2**
- `NCIT:C15284` (1 mention) - the report calls it "3 index-family members"; NCIT calls it **Nephrectomy**
- `NCIT:C51993` (1 mention) - the report calls it "Generic practice"; NCIT calls it **Antibiotic Prophylaxis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0010945` (1 mention) - the report calls it "Fetal pyelectasis / prenatal hydronephrosis"; HP calls it **Fetal pyelectasis**, and lists "Mild fetal hydronephrosis" among its other names
- `HP:0000089` (1 mention) - the report calls it "Renal hypoplasia / small kidneys"; HP calls it **Renal hypoplasia**
- `HP:0000010` (1 mention) - the report calls it "if recurrent"; HP calls it **Recurrent urinary tract infections**, and lists "Recurrent UTIs" among its other names
- `GO:0072189` (1 mention) - the report calls it "GO biological process: ureter development"; GO calls it **ureter development**
- `GO:0005634` (2 mentions) - the report calls it "GO cellular component: nucleus", "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names
- `CL:1000979` (1 mention) - the report calls it "CL: ureter smooth muscle cell"; CL calls it **ureter smooth muscle cell**
- `UBERON:0000056` (1 mention) - the report calls it "Primary:** ureter"; UBERON calls it **ureter**
- `UBERON:0002113` (1 mention) - the report calls it "Secondary:** kidney"; UBERON calls it **kidney**, and lists "reniculate kidney" among its other names
- `UBERON:0001255` (1 mention) - the report calls it "Unaffected in mouse:** urinary bladder"; UBERON calls it **urinary bladder**
- `NCIT:C15240` (1 mention) - the report calls it "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005634` - called "GO cellular component: nucleus", "Subcellular:** nucleus"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`, `RGD`.