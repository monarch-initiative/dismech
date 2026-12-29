---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T07:12:27.515860'
end_time: '2026-12-28T07:36:43.175343'
duration_seconds: 1455.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 64
  mondo_id: MONDO:0013593
  category: Mendelian
  causal_genes: DIABLO
  omim_id: OMIM:614152
  synonyms: DFNA64; deafness, autosomal dominant 64; autosomal dominant nonsyndromic
    deafness 64; DIABLO autosomal dominant nonsyndromic deafness; autosomal dominant
    nonsyndromic deafness caused by mutation in DIABLO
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
  web_search_requests: 11
  num_turns: 2
  total_cost_usd: 1.150973635
  session_id: ec3580ba-f3a0-43c3-9bbf-f93f856590c9
  stop_reason: end_turn
  tool_calls: 87
  retrieval_calls: 87
  assistant_text_blocks: 13
citation_count: 28
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 10
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 34
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013593
    reported_labels:
    - searched by CURIE
    - autosomal dominant nonsyndromic hearing loss 64
    ontology_label: autosomal dominant nonsyndromic hearing loss 64
  labels_variant: 3
  not_configured: 2
  not_configured_terms:
  - OMIM:614152
  - MGI:2183277
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 64
- **MONDO ID:** MONDO:0013593 (if available)
- **Causal gene(s):** DIABLO
- **OMIM:** OMIM:614152
- **Synonyms:** DFNA64; deafness, autosomal dominant 64; autosomal dominant nonsyndromic deafness 64; DIABLO autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in DIABLO
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 64** covering all of the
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

Fetched the 2011 paper that first described DFNA64. Next I'm checking the second reported family, OMIM, Orphanet, mouse models and ontology IDs.

I'll run the OLS4 searches in batches, starting with the HP terms.

The HP results are in. "Mild sensorineural hearing impairment" and "Flat audiogram" returned no exact hits, so I'll retry those without `exact`. Next I'm running the GO, CL, UBERON, NCBITaxon, MONDO, CHEBI, and NCIT searches.

I'm waiting on the two background lookups (database records and ontology IDs) before writing the report.

Only two of the six pages gave usable content: the ClinGen/GenCC submission and the MedGen record. OMIM, Prevention Genetics and PanelApp did not, so the Sloan-Heggen variant and the PanelApp rating are unknown from my fetches.

**Failed or unusable pages**
1. **OMIM 614152**: `https://omim.org/entry/614152` returned HTTP 403. The NCBI fallback `https://www.ncbi.nlm.nih.gov/omim/614152` redirected (303) to `http://omim.org/entry/614152`, which is the same 403 page. Sending these again would fail the same way.
2. **OMIM 605219**: `https://www.ncbi.nlm.nih.gov/omim/605219` redirected (303) to `http://omim.org/entry/605219`, which returned HTTP 403. Again a permanent failure, so no cytogenetic location, function summary, allelic variant 0001 or animal model text.
3. **GenCC**: fetched after a 301 redirect to `https://thegencc.org/submissions/...`. Content retrieved (below).
4. **Prevention Genetics**: `https://www.preventiongenetics.com/testInfo?val=Deafness,-Autosomal-Dominant-64-(DFNA64)-via-the-DIABLO-Gene` returned HTTP 404. Permanent, so no test method, clinical description or variant list.
5. **PanelApp**: `https://panelapp.genomicsengland.co.uk/panels/126/gene/DIABLO` returned HTTP 202 Accepted with an empty body (0 characters). I did not retry, since 202 is not a retry case. No rating or reviewer comments were retrieved.
6. **MedGen 481578**: retrieved (below). The first ~40k characters were verbatim; the rest was a model-extracted summary.

**GenCC/ClinGen (https://thegencc.org/submissions/GENCC_000102-HGNC_21528-MONDO_0019497-HP_0000006-GENCC_100004)**
- Gene: DIABLO (HGNC:21528). Disease: "nonsyndromic genetic hearing loss" (MONDO:0019497). Mode of inheritance: Autosomal dominant (HP:0000006).
- Submitter: ClinGen. Classification: **Limited**. Accession SGC-106412.2.
- Evaluated 09/21/2021; approved by the ClinGen Hearing Loss Working Group on 12/19/2017; reevaluated 9/21/2021 under SOP v8 with no change in classification. Submitted to GenCC 02/19/2026.
- Key evidence text (verbatim): "At least 3 missense variants have been reported in humans." "Association is seen in at least 2 probands in publications (PMIDs: 21722859, 26969326)." "Variants in this gene segregated with disease in 17 additional family members." "This gene-disease association is supported by in vitro functional assays."
- Summary: "In summary, there is limited evidence to support this gene-disease association."
- PMIDs listed: 21722859 (Cheng J et al. 2011, "Functional mutation of SMAC/DIABLO, encoding a mitochondrial proapoptotic protein, causes human progressive hearing loss DFNA64"); 26969326 (Sloan-Heggen CM et al. 2016, "Comprehensive genetic testing in the clinical evaluation of 1119 patients with hearing loss"); 10929711 (Du C et al. 2000, the Smac paper, cited as background).
- The page does not name the variant in the Sloan-Heggen 2016 paper.

**MedGen 481578 (https://www.ncbi.nlm.nih.gov/medgen/481578)**
- Preferred name: "Autosomal dominant nonsyndromic hearing loss 64" (synonyms: "DEAFNESS, AUTOSOMAL DOMINANT 64; DFNA64").
- MedGen UID 481578. UMLS CUI (Concept ID): C3279948. OMIM: 614152. Gene: DIABLO (12q24.31), NCBI Gene ID 56616. Monarch/MONDO: **MONDO:0013593**.
- Definition (from MONDO): "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the DIABLO gene."
- HPO-derived clinical features listed by name only: Sensorineural hearing loss (MedGen 9164, C0018784) and Tinnitus (MedGen 52760, C0040264). The page gives no HP IDs.
- Orphanet ID and MeSH ID are not on the page. Its MONDO ID (MONDO:0013593) differs from the GenCC disease ID (MONDO:0019497), which is for the broader "nonsyndromic genetic hearing loss" category.

**Not covered:** the OMIM clinical synopsis, molecular genetics, and allelic variant details; the Sloan-Heggen 2016 variant; the test method and variant list; the PanelApp rating and second-case variant. These would need another route, such as a different OMIM mirror, the original Cheng 2011 or Sloan-Heggen 2016 papers via PubMed, or a ClinVar search.

Still waiting on the database-record and ontology lookups. I'll write the report when they come back.

The database records are back. One gap remains: which DIABLO variant the 2016 Sloan-Heggen study reported. I'm checking that now while the ontology lookup finishes.

Most terms resolved. The remaining misses are HP "Mild" and "Flat audiogram", GO "negative regulation of inhibitor of apoptosis" and "activation of cysteine-type endopeptidase...", MONDO:0013593, CHEBI "calcium(2+)", and NCIT "Cochlear Implantation". I'm retrying those without `exact`, plus alternate NCIT and CHEBI spellings.

The Sloan-Heggen variant came back from the PanelApp entry: p.Glu170Val. I'm now waiting only on the ontology ID lookup.

Still waiting on the ontology ID lookup.

All requested terms were searched. Each row gives the query, the CURIE, and the label exactly as OLS returned it. Where the label differs from the query, the match came through a synonym, and I say so in the notes.

**HP**

| Query | CURIE | Exact label |
|---|---|---|
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| Sensorineural hearing impairment | HP:0000407 | Sensorineural hearing impairment |
| Progressive sensorineural hearing impairment | HP:0000408 | Progressive sensorineural hearing impairment |
| Tinnitus | HP:0000360 | Tinnitus |
| Bilateral sensorineural hearing impairment | HP:0008619 | Bilateral sensorineural hearing impairment |
| Young adult onset | HP:0011462 | Young adult onset |
| Juvenile onset | HP:0003621 | Juvenile onset |
| Adult onset | HP:0003581 | Adult onset |
| Severe sensorineural hearing impairment | HP:0008625 | Severe sensorineural hearing impairment |
| Moderate sensorineural hearing impairment | HP:0008504 | Moderate sensorineural hearing impairment |
| Mild sensorineural hearing impairment | NOT FOUND (exact) | No exact label. Non-exact top hit: HP:0008587 "Mild neurosensory hearing impairment" |
| Flat audiogram | NOT FOUND | No hit with or without exact |
| Postlingual sensorineural hearing impairment | HP:0008596 | Postlingual sensorineural hearing impairment |

**GO**

| Query | CURIE | Exact label |
|---|---|---|
| release of cytochrome c from mitochondria | GO:0001836 | release of cytochrome c from mitochondria |
| positive regulation of apoptotic process | GO:0043065 | positive regulation of apoptotic process |
| negative regulation of inhibitor of apoptosis | NOT FOUND (exact) | No exact label. Non-exact top hit: GO:0043066 "negative regulation of apoptotic process" (its own label, not a match for the query wording) |
| activation of cysteine-type endopeptidase activity involved in apoptotic process | NOT FOUND (exact) | No exact label. Non-exact top hit: GO:0008656 "cysteine-type endopeptidase activator activity involved in apoptotic process" |
| mitochondrial intermembrane space | GO:0005758 | mitochondrial intermembrane space |
| mitochondrion | GO:0005739 | mitochondrion |
| sensory perception of sound | GO:0007605 | sensory perception of sound |
| regulation of mitochondrial membrane potential | GO:0051881 | regulation of mitochondrial membrane potential |
| protein homodimerization activity | GO:0042803 | protein homodimerization activity |
| inner ear development | GO:0048839 | inner ear development |
| cellular response to calcium ion | GO:0071277 | cellular response to calcium ion |
| intrinsic apoptotic signaling pathway | GO:0097193 | intrinsic apoptotic signaling pathway |

**CL**

| Query | CURIE | Exact label |
|---|---|---|
| inner hair cell | CL:0000589 | cochlear inner hair cell (matched via broad synonym "inner hair cell") |
| cochlear inner hair cell | CL:0000589 | cochlear inner hair cell |
| outer hair cell | NOT FOUND (exact) | No exact label. Fallback below |
| cochlear outer hair cell | CL:0000601 | cochlear outer hair cell |
| auditory hair cell | CL:0000202 | auditory hair cell |

**UBERON**

| Query | CURIE | Exact label |
|---|---|---|
| cochlea | UBERON:0001844 | cochlea |
| inner ear | UBERON:0001846 | internal ear (matched via exact synonym "inner ear") |
| organ of Corti | UBERON:0002227 | spiral organ of cochlea (matched via related synonym "organ of Corti") |
| ear | UBERON:0001690 | ear |

**NCBITaxon**

| Query | CURIE | Exact label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |

**MONDO**

| Query | CURIE | Exact label |
|---|---|---|
| MONDO:0013593 (searched by CURIE) | NOT FOUND (exact) | No exact label. Non-exact search returned MONDO:0013593, label "autosomal dominant nonsyndromic hearing loss 64" |
| autosomal dominant nonsyndromic hearing loss | MONDO:0019587 | autosomal dominant nonsyndromic hearing loss |

**HGNC**

| Query | CURIE | Exact label |
|---|---|---|
| DIABLO | hgnc:21528 | DIABLO |

This came from OLS, not rest.genenames.org. The OLS obo_id is lowercase "hgnc:21528".

**NCIT**

| Query | CURIE | Exact label |
|---|---|---|
| Hearing Aid | NCIT:C183182 | Hearing Aid |
| Cochlear Implantation | NOT FOUND (exact) | No exact label. Non-exact top hit: NCIT:C157820 "Cochlear Implant" |
| Cochlear Implant | NCIT:C157820 | Cochlear Implant |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Audiometry | NCIT:C38036 | Audiometric Test (matched via exact synonym "Audiometry") |
| Pure Tone Audiometry | NOT FOUND | No exact hit |

**CHEBI**

| Query | CURIE | Exact label |
|---|---|---|
| calcium(2+) | CHEBI:29108 | calcium(2+) |

The exact=true search for "calcium(2+)" returned nothing. The non-exact search found CHEBI:29108 with "calcium(2+)" as an exact synonym, so the exact search likely failed on the parentheses.

**Notes**
- The URL pattern was `https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=<ont>&exact=true`. Non-exact retries used the same URL without `&exact=true`.
- Every fetch returned HTTP 200 with JSON. No fetch failed.
- Pages read are the OLS4 search URLs above. I did not fetch any other pages.

# Autosomal Dominant Nonsyndromic Hearing Loss 64 (DFNA64): research report

**Scope:** This report covers MONDO:0013593 (autosomal dominant nonsyndromic hearing loss 64), which is caused by heterozygous variants in **DIABLO** (HGNC:21528, the DIABLO gene; also called SMAC). It also covers OMIM:614152. It is not about any other "DFNA" locus.

**Retrieval limits:**
- OMIM's own pages (614152, 605219) returned HTTP 403, so OMIM text is cited only through secondary mirrors.
- Orphanet, PanelApp's own page and the PreventionGenetics test page could not be retrieved directly.
- Only part of the Cheng 2011 paper was read word for word. The rest came from a machine summary, marked *[summary]* below.
- Only abstracts or snippets were seen for the Sloan-Heggen 2016 and Okada 2002 papers.

The evidence base is very small: one large family and one more proband.

---

## 1. Disease information

**Overview.** DFNA64 is a postlingual, progressive, bilateral and symmetric sensorineural hearing loss. It is nonsyndromic and inherited as an autosomal dominant trait. It was described in a single six-generation Chinese family carrying DIABLO c.377C>T (p.Ser126Leu).
- Cheng et al. 2011, *Am J Hum Genet* 89:56–66, PMID 21722859 ([PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).
- The abstract describes a "six-generation Chinese kindred" with "dominant progressive nonsyndromic hearing loss, designated as DFNA64."
- The authors conclude that their work "identifies DFNA64 as the human genetic disorder associated with SMAC/DIABLO malfunction."

**MONDO definition:** "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the DIABLO gene" ([MedGen 481578](https://www.ncbi.nlm.nih.gov/medgen/481578)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013593 (autosomal dominant nonsyndromic hearing loss 64) |
| MONDO parent | MONDO:0019587 (autosomal dominant nonsyndromic hearing loss) |
| OMIM (phenotype) | 614152 |
| OMIM (gene) | 605219 |
| MedGen / UMLS | 481578 / C3279948 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/481578); [GTR C3279948](https://ncbi.nlm.nih.gov/gtr/conditions/C3279948)) |
| Orphanet | No DFNA64-specific ORPHA code was found. A mirror of the umbrella Orphanet entry "Autosomal dominant nonsyndromic sensorineural deafness type DFNA" lists ORPHA 90635, and its DFNA64 record has a blank Orphanet field ([PhenoDis 7117](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7117); [PhenoDis 11791](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11791)) |
| ICD-10 / ICD-11 / MeSH | No DFNA64-specific codes were retrieved. Generic hearing-loss codes would apply; not verified here |

**Synonyms:** DFNA64; deafness, autosomal dominant 64; autosomal dominant nonsyndromic deafness 64; DIABLO-related autosomal dominant nonsyndromic deafness.

**Evidence source:** All data are aggregated from published families (case-level), not from EHR cohorts.

## 2. Etiology

- **Cause:** a germline heterozygous missense variant in DIABLO, located at 12q24.31 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/481578)).
- **ClinGen gene–disease validity: LIMITED.**
  - The association with autosomal dominant nonsyndromic genetic hearing loss was approved on 12/19/2017 and reevaluated on 9/21/2021 under SOP v8, with no change.
  - ClinGen states: "At least 3 missense variants have been reported in humans… Association is seen in at least 2 probands in publications (PMIDs: 21722859, 26969326)… Variants in this gene segregated with disease in 17 additional family members… supported by in vitro functional assays… there is limited evidence to support this gene-disease association" ([GenCC SGC-106412.2](https://search.thegencc.org/submissions/GENCC_000102-HGNC_21528-MONDO_0019497-HP_0000006-GENCC_100004)).
- **Genomics England PanelApp:** amber (moderate evidence), noting "two cases of variants in this gene associated with hearing loss" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/126/gene/DIABLO), seen as a search snippet).
- **Environmental risk factors:** none identified. In the index family, aminoglycoside exposure was recorded as "no" for all 16 tabulated affected members (PMID 21722859).
- **Protective factors / gene–environment interaction:** no human data. A related observation is in Section 6.

## 3. Phenotypes (index family HN-W078, PMID 21722859)

| Phenotype | HPO term | Details |
|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | 18 of 18 affected (100%). Bone conduction equals air conduction, and tympanometry/acoustic reflexes (immittance) are normal |
| Progressive course | HP:0000408 (Progressive sensorineural hearing impairment) | Severity "appears to be correlated with the individual's age" |
| Bilateral, symmetric | HP:0008619 (Bilateral sensorineural hearing impairment) | Symmetric in all 18 affected |
| Postlingual | HP:0008596 (Postlingual sensorineural hearing impairment) | Onset at ages 12–30 |
| Onset age | HP:0011462 (Young adult onset); HP:0003621 (Juvenile onset) | Range 12–30 years, mean 22 |
| Severity range | HP:0008504 (Moderate sensorineural hearing impairment); HP:0008625 (Severe sensorineural hearing impairment) | Pure-tone average (0.5/1/2 kHz) at testing ranged 41–110 dB HL in people aged 18–76 |
| Audiogram shape | No HPO term found for "flat audiogram" | Flat in 14 of 16, sloping in 2 of 16 |
| Tinnitus | HP:0000360 (Tinnitus) | High-frequency tinnitus at onset in about 73% of affected; tabulated "yes" in 12 of 16 |
| Vertigo / vestibular | — | "No" in all 16 tabulated; no formal vestibular testing reported |
| Other organ involvement | — | None: no diabetes, cardiovascular, visual or neurological findings. Inner-ear CT of the proband was normal |

Inheritance: HP:0000006 (Autosomal dominant inheritance).

**Not reported:**
- Which frequencies are affected first.
- A progression rate in dB per year.
- Formal quality-of-life measures.

The impact on quality of life would follow that of acquired adult-onset progressive sensorineural hearing loss (communication, occupation, tinnitus distress). This is inferred; no DFNA64-specific data exist.

## 4. Genetic and molecular information

- **Gene:** DIABLO (HGNC:21528; NCBI Gene 56616; OMIM 605219; UniProt Q9NR28). It encodes Smac/DIABLO, the mitochondrial protein that promotes apoptosis by antagonising IAPs (inhibitor-of-apoptosis proteins). Du et al. 2000, PMID 10929711, is cited by ClinGen as background; it was not read here.
- **Variant 1 (DFNA64): NM_019887.4:c.377C>T, p.(Ser126Leu)** in exon 5. This corresponds to p.Ser71Leu in the mature protein once the mitochondrial targeting sequence is removed (PMID 21722859).
  - Ser126 is conserved from human to *Xenopus*.
  - The variant co-segregated with hearing loss and was absent from 1,000 Chinese control chromosomes.
  - No DIABLO variant was found in 223 other Chinese families or sporadic cases with late-onset hearing loss.
  - Linkage: chr12q24.31–q24.32, maximum HLOD 5.66 (SNP array) and maximum LOD 5.35 (microsatellites), critical interval 3.09 Mb.
  - Database records:
    - UniProt VAR_066487 ([Expasy](https://web.expasy.org/variant_pages/VAR_066487.html)).
    - ClinVar VariationID 30449 / rs387906893, listed as "Conflicting classifications of pathogenicity." A genebe summary also says the variant is absent from gnomAD ([genebe](https://genebe.net/variant/hg38/rs387906893)). Neither the ClinVar status nor the gnomAD absence was checked against the primary databases.
- **Variant 2: NM_001278342:c.509A>T, p.(Glu170Val)**, heterozygous missense in one proband, Sloan-Heggen et al. 2016, *Hum Genet*, PMID 26969326 ([PMC4796320](https://pmc.ncbi.nlm.nih.gov/articles/PMC4796320)). This comes from a PanelApp snippet. The clinical details of this proband were not retrieved.
- **Variant 3:** ClinGen counts "at least 3 missense variants," but the third was not identified in what was retrieved.
- **Variant class / origin:** all are missense and germline. No somatic, structural or chromosomal causes are known.
- **Functional consequence:** proposed to be dominant-negative / destabilising. The mutant keeps its ability to promote apoptosis but drives degradation of the wild-type protein (Section 6).
- **Modifier genes, epigenetics:** no data.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been implicated (PMID 21722859). Not applicable.

## 6. Mechanism / pathophysiology

**Causal chain** (in vitro evidence in HeLa cells plus expression data; the steps in the inner ear itself are inferred):

1. The heterozygous DIABLO c.377C>T (p.Ser126Leu/Ser71Leu) variant produces a mutant Smac protein that still forms dimers and still binds and antagonises XIAP (demonstrated in vitro). Mutant and wild-type proteins behaved the same on gel filtration and native PAGE, and the mutant "does not jeopardize DIABLO-XIAP binding activity." Apoptosis induced by etoposide, actinomycin D or cisplatin was not changed.
2. The mutant–wild-type heterodimer **leads to** dose-dependent degradation of both the mutant and the endogenous wild-type protein (demonstrated in vitro).
   - *[summary]* Degradation "is dependent on DIABLO^S71L-DIABLO^WT dimerization."
   - *[summary]* Dimerization-defective double mutants did not deplete the wild-type protein.
   - *[summary]* The degradation pathway "remains to be determined."
3. Expression of the mutant **results in** mitochondria that are susceptible to calcium-induced loss of membrane potential (demonstrated in vitro).
   - HeLa cells were loaded with the membrane-potential dye TMRM and treated with Ca²⁺ (CHEBI:29108, calcium(2+)) plus the calcium ionophore A23187.
   - *[summary]* Membrane potential collapsed 15–45 minutes after treatment in mutant-expressing cells, while wild-type cells stayed intact for at least 45 minutes.
   - *[summary]* siRNA knockdown of DIABLO alone had no such effect, which argues for a gain of toxic effect or a dominant-negative effect rather than simple haploinsufficiency.
4. Smac/DIABLO is highly expressed in the developing ear, so the defect is expected to affect cochlear hair cells most (inferred).
   - In week-17 human embryos, expression was highest in testis, adrenal gland and ear.
   - In mouse cochlea, expression rises sharply in inner and outer hair cells at embryonic day 18.5, stays high at birth, and falls to background by postnatal day 6.
5. Hair cells are metabolically active and handle a heavy Ca²⁺ load, so mitochondrial vulnerability in these cells is proposed to **lead to** gradual hair-cell dysfunction or loss over decades (inferred; not shown in vivo).
6. Progressive hair-cell loss **results in** bilateral, progressive sensorineural hearing loss that begins in the second or third decade, with tinnitus (observed clinically).

The proposed branch is Ca²⁺-triggered loss of mitochondrial membrane potential rather than a change in apoptotic signalling as such. The authors suggest dysfunction of mitochondrial homeostasis, not enhanced IAP antagonism.

**Context from related work.** Rodent studies implicate the Smac/Omi–XIAP axis in apoptosis of hair cells damaged by cisplatin, and show that AAV delivery of XIAP to the cochlea reduces cisplatin-induced ABR threshold shifts and hair-cell loss.
- Sources: [PMC3341727](https://pmc.ncbi.nlm.nih.gov/articles/PMC3341727), [PMC4166379](https://pmc.ncbi.nlm.nih.gov/articles/PMC4166379), [PMC4988354](https://pmc.ncbi.nlm.nih.gov/articles/PMC4988354); search snippets only, PMIDs not retrieved.
- These are ototoxicity studies, not DFNA64 data.

**Suggested GO terms:**
- GO:0097193 (intrinsic apoptotic signaling pathway)
- GO:0043065 (positive regulation of apoptotic process)
- GO:0001836 (release of cytochrome c from mitochondria)
- GO:0051881 (regulation of mitochondrial membrane potential)
- GO:0071277 (cellular response to calcium ion)
- GO:0042803 (protein homodimerization activity)
- GO:0048839 (inner ear development)
- GO:0007605 (sensory perception of sound)

**Cell types:** CL:0000589 (cochlear inner hair cell), CL:0000601 (cochlear outer hair cell), CL:0000202 (auditory hair cell).

**Molecular profiling:** no omics, single-cell or CRISPR-screen data specific to DFNA64 were found.

## 7. Anatomical structures affected

- **Organs:** UBERON:0001846 (internal ear); UBERON:0001844 (cochlea); UBERON:0002227 (spiral organ of cochlea). No secondary organ involvement.
- **Cells:** cochlear inner and outer hair cells. This is inferred from where the protein is expressed; there is no human histopathology.
- **Subcellular:** GO:0005739 (mitochondrion); GO:0005758 (mitochondrial intermembrane space).
- **Laterality:** bilateral and symmetric in 18 of 18 affected.

## 8. Temporal development

- **Onset:** insidious, at ages 12–30 (mean 22).
- **Course:** chronic, lifelong and progressive. Severity correlates with age, reaching severe to profound in older members (pure-tone average up to 110 dB HL).
- **Remission, stages, critical windows:** none described.
- **Rate of progression:** not quantified.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant. Penetrance was 100% in the people investigated: "The penetrance of hearing loss in this family is 100% on the basis of the data from investigated individuals" (PMID 21722859).
- **Expressivity:** variable in degree, largely age-dependent, with a mean onset of 22.
- **Anticipation, mosaicism, founder effect:** none reported.
- **Prevalence:** ultra-rare. Two published probands, one Chinese (from Henan province) and one from a US clinical testing cohort, PMID 26969326; that proband's ethnicity was not retrieved.
- **Sex ratio:** not reported.
- **Carrier frequency:** p.Ser126Leu is reportedly absent from gnomAD (genebe; not checked against gnomAD directly).

## 10. Diagnostics

- **Audiology:** pure-tone audiometry (NCIT:C38036, Audiometric Test) shows bilateral sensorineural loss with a mostly flat configuration. Immittance is normal and temporal-bone CT is normal.
- **Genetic testing:** multigene hearing-loss panels, exome or genome sequencing.
  - DIABLO is on OtoSCOPE v4/v5 (PMID 26969326) and on the Genomics England hearing-loss panel.
  - Single-gene tests exist in the NIH Genetic Testing Registry ([GTR gene 56616](https://www.ncbi.nlm.nih.gov/gtr/genes/56616/)).
  - Chromosomal microarray, karyotype, FISH, repeat-expansion and mtDNA tests have no role.
- **Variant interpretation caveat:** ClinGen rates the gene–disease validity as Limited. This constrains how strongly a novel DIABLO variant can be classified under ACMG/AMP criteria.
- **Differential diagnosis:** other autosomal dominant progressive postlingual nonsyndromic hearing loss loci, for example those listed at [hereditaryhearingloss.org](https://hereditaryhearingloss.org/dominant). Also noise-induced, ototoxic and age-related hearing loss, and syndromic mitochondrial disease (excluded here by the absence of systemic features).
- **Biomarkers / omics diagnostics:** none.

## 11. Outcome / prognosis

- **Survival:** no effect on life expectancy; the disease is confined to the ear (PMID 21722859).
- **Morbidity:** progressive, eventually severe, hearing disability and tinnitus.
- **Prognostic factors:** age (severity rises with age).
- **QoL instruments, complications, recovery:** no data.

## 12. Treatment

No disease-specific therapy exists, and no clinical trials were found. Management is that of progressive sensorineural hearing loss:
- NCIT:C183182 (Hearing Aid)
- NCIT:C157820 (Cochlear Implant), for severe-to-profound stages. This is a general principle; no DFNA64 outcomes have been reported.
- NCIT:C15240 (Genetic Counseling)
- Serial audiometry (NCIT:C38036, Audiometric Test)

There is no pharmacogenomic, gene-therapy or RNA-therapy work specific to DIABLO. As a theoretical point only, the in vitro data suggest that approaches which deplete the mutant allele, rather than add back the gene, would fit the proposed dominant-negative mechanism. No supporting experiments were found.

## 13. Prevention

- **Primary prevention:** not applicable, beyond reproductive genetic counseling. Each child of an affected person has a 50% risk.
- **Secondary prevention:** cascade testing of relatives and audiological surveillance from adolescence. This is inferred from the onset age; no guideline exists.
- **Tertiary prevention:** avoid extra cochlear insults such as noise and ototoxic drugs. This is general hearing-loss advice, not evidence specific to DFNA64.
- **Vaccination, prophylaxis:** not applicable.

## 14. Other species

- No naturally occurring DIABLO-related deafness in animals was found. OMIA was not searched directly.
- **Conservation:** Ser126 is conserved in human, rat, mouse, cow, platypus, chicken and *Xenopus* (PMID 21722859). Taxa: NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus).

## 15. Model organisms

- **Mouse *Diablo* knockout** (MGI:2183277; Okada et al. 2002, *Mol Cell Biol* 22:3509–3517, PMID 11971981, [PMC133802](https://pmc.ncbi.nlm.nih.gov/articles/PMC133802)).
  - The mice are "viable, grew, and matured normally and did not show any histological abnormalities."
  - Their cells "responded normally to all apoptotic stimuli," which suggests redundancy.
  - Hearing was not reported in what was retrieved.
  - The null mouse is a poor model, which fits with loss of function not being the proposed mechanism.
- **Combined *Diablo*/*Casp3* deletion** results in perinatal lethality ([Nature CDD 2011](https://www.nature.com/articles/cdd201150)). This is not relevant to the ear.
- **Knock-in models:** no Ser71Leu/Ser126Leu knock-in has been reported. Cheng et al. propose one as future work *[summary]*.
- **Cellular models:** HeLa cells overexpressing the mutant (PMID 21722859). No iPSC or organoid models were found.

---

### Key evidence items

| PMID | Type | Content |
|---|---|---|
| 21722859 | Human family + in vitro + mouse expression | Discovery of the disease, linkage, p.Ser126Leu, dominant-negative degradation, Ca²⁺-induced loss of mitochondrial membrane potential |
| 26969326 | Human clinical testing cohort | Second proband, p.Glu170Val (via PanelApp) |
| 11971981 | Mouse knockout | Normal phenotype in *Diablo*-null mice |
| 10929711 | Biochemistry (background, not read) | Identification of the Smac protein |
| GenCC SGC-106412.2 | Expert curation | ClinGen classification: Limited |

### Sources
- [Cheng et al. 2011, PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)
- [Sloan-Heggen et al. 2016, PMC4796320](https://pmc.ncbi.nlm.nih.gov/articles/PMC4796320)
- [Okada et al. 2002, PMC133802](https://pmc.ncbi.nlm.nih.gov/articles/PMC133802)
- [GenCC/ClinGen DIABLO curation](https://search.thegencc.org/submissions/GENCC_000102-HGNC_21528-MONDO_0019497-HP_0000006-GENCC_100004)
- [MedGen 481578](https://www.ncbi.nlm.nih.gov/medgen/481578)
- [PanelApp DIABLO](https://panelapp.genomicsengland.co.uk/panels/126/gene/DIABLO)
- [UniProt VAR_066487](https://web.expasy.org/variant_pages/VAR_066487.html)
- [genebe rs387906893](https://genebe.net/variant/hg38/rs387906893)
- [GTR DIABLO](https://www.ncbi.nlm.nih.gov/gtr/genes/56616/)
- [PhenoDis DFNA64](https://iegext02.helmholtz-munich.de/phenodis/disease/show/11791)
- [PhenoDis DFNA umbrella](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7117)
- [Nature CDD 2011](https://www.nature.com/articles/cdd201150)
- XIAP and ototoxicity: [PMC3341727](https://pmc.ncbi.nlm.nih.gov/articles/PMC3341727), [PMC4166379](https://pmc.ncbi.nlm.nih.gov/articles/PMC4166379), [PMC4988354](https://pmc.ncbi.nlm.nih.gov/articles/PMC4988354)
- OLS4 ontology lookups for all CURIEs: https://www.ebi.ac.uk/ols4

The full report is in my previous message. I made one more attempt to fill its biggest gap, the second DIABLO case from Sloan-Heggen et al. 2016 (PMID 26969326), and the paper itself adds very little.

- **What the paper shows:** DIABLO is named only once, in Table 2, which lists diagnoses among 440 patients with genetic hearing loss. The row reads "*DIABLO* | 1 | 1.6", meaning one patient, or 1.6%. The column labels didn't come through clearly. The figure matches 1 of 63, which suggests the autosomal dominant column, but that is my inference, not stated in the paper ([PMC4796320](https://pmc.ncbi.nlm.nih.gov/articles/PMC4796320)).
- **What is still missing:** the article text gives no variant, zygosity, phenotype, ethnicity or family history for that patient. Those details are probably in supplementary Table S3, but both supplementary PDFs would not load.
- **What this means for Section 4:** the variant c.509A>T, p.(Glu170Val) on NM_001278342 still rests only on the PanelApp search snippet. Check it against the supplementary file or ClinVar before entering it into the knowledge base.
- **Still not found:** the third missense variant that ClinGen counts ("at least 3 missense variants").

Nothing else in the report changes.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 38 |
| Terms named correctly | 34 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013593` (7 mentions) - the report calls it "searched by CURIE", "autosomal dominant nonsyndromic hearing loss 64"; MONDO calls it **autosomal dominant nonsyndromic hearing loss 64**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0000589` (3 mentions) - the report calls it "inner hair cell", "cochlear inner hair cell"; CL calls it **cochlear inner hair cell**, and lists "inner hair cell" among its other names
- `UBERON:0001846` (2 mentions) - the report calls it "inner ear", "internal ear"; UBERON calls it **internal ear**, and lists "inner ear" among its other names
- `UBERON:0002227` (2 mentions) - the report calls it "organ of Corti", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**, and lists "organ of Corti" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0013593` - called "searched by CURIE", "autosomal dominant nonsyndromic hearing loss 64"
- `CL:0000589` - called "inner hair cell", "cochlear inner hair cell"
- `UBERON:0001846` - called "inner ear", "internal ear"
- `UBERON:0002227` - called "organ of Corti", "spiral organ of cochlea"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614152` (1 mention)
- `MGI:2183277` (1 mention)