---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T15:31:12.476334'
end_time: '2026-12-05T15:51:18.201554'
duration_seconds: 1205.73
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Myxoinflammatory Fibroblastic Sarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: MIFS; Acral myxoinflammatory fibroblastic sarcoma; Inflammatory myxohyaline
    tumor of the distal extremities with virocyte or Reed-Sternberg-like cells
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 10
  num_turns: 90
  total_cost_usd: 6.393393999999999
  session_id: 56a899bd-1ba1-4af8-9b27-da8a5c06c40c
  stop_reason: end_turn
  tool_calls: 89
  retrieval_calls: 89
  assistant_text_blocks: 1
citation_count: 17
reference_validation:
  total_references: 88
  verified: 88
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 49
  quotes_valid: 37
  quotes_unsupported: 12
  unsupported_quote_references:
  - PMID:9706971
  - PMID:38256198
  - PMID:28692601
  - PMID:31898851
  - PMID:19199331
  - PMID:21717526
  - PMID:35776191
  - PMID:26980036
  - PMID:20737559
  - PMID:9578090
  quotes_not_checkable: 1
  relevance_assessed: 88
  on_topic: 36
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 31
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 30
  labels_matching: 24
  labels_variant: 6
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myxoinflammatory Fibroblastic Sarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** MIFS; Acral myxoinflammatory fibroblastic sarcoma; Inflammatory myxohyaline tumor of the distal extremities with virocyte or Reed-Sternberg-like cells
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myxoinflammatory Fibroblastic Sarcoma** covering all of the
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

# Myxoinflammatory Fibroblastic Sarcoma (MIFS) — Comprehensive Disease Research Report

**Prepared:** 5 December 2026 · **Scope note / interpretation statement**

The template supplied lists *"MONDO ID: (if available)"* and *"Causal gene(s): not recorded."* I verified both of these in this session rather than assuming them. **MONDO contains no class for this disease**: an OLS4 query restricted to the MONDO ontology returned `numFound: 0` for "myxoinflammatory" (https://www.ebi.ac.uk/ols4/api/search?q=myxoinflammatory&ontology=mondo), and a Monarch Initiative curation request exists for exactly this gap ([monarch-initiative/dismech issue #19542](https://github.com/monarch-initiative/dismech/issues/19542)). The disease is therefore anchored here on **NCIT:C49025**, **UMLS/MedGen C1709103**, **SNOMED CT 703608004 / 1290902000**, and **ICD-O-3 morphology code 8811/1**, all retrieved this session.

**There is no germline causal gene.** MIFS is a somatically driven mesenchymal neoplasm. Its recurrent somatic drivers — the genes that stand in place of a "causal gene" for this entry — are **VGLL3** (NCBI Gene 389136, 3p12.1; amplification, the single most consistent alteration), **BRAF** (NCBI Gene 673, 7q34; kinase-domain-retaining fusions), and the **TGFBR3** (NCBI Gene 7049, 1p22.1) / **OGA**, formerly *MGEA5* (NCBI Gene 10724, 10q24.32) rearrangement produced by t(1;10)(p22;q24). A "nodular necrotizing" group driven by **YAP1::MAML2** (NCBI Gene 10413 / 84441) has, as of the 2026 WHO classification, been split off as a separate entity. Because the disease name is descriptive rather than a serial number, there is no risk of confusion with a similarly numbered gene-defined disorder.

One further caveat stated up front: **pathologyoutlines.com returned HTTP 429 for the entire session**, so the ICD-11 codes below are reported from search-result listings of that page rather than from the page itself, and are flagged as unverified.

---

## 1. Disease Information

### Overview

Myxoinflammatory fibroblastic sarcoma is a rare, infiltrative, locally aggressive fibroblastic neoplasm of intermediate malignancy that has a strong predilection for the superficial soft tissue of the distal extremities — above all the dorsum of the hand and foot and the fingers. The review by Nishio, Nakayama and Aoki (*Int J Mol Sci* 2024;25(2):1127, PMID 38256198, https://pmc.ncbi.nlm.nih.gov/articles/PMC10816835/) describes it as "an infiltrative, locally aggressive fibroblastic neoplasm of intermediate malignancy" within the WHO fibroblastic/myofibroblastic tumour group. Wu et al. (*Surg Pathol Clin* 2024;17(1):83–96, PMID 38278610) state that "MIFS is a low-grade fibroblastic sarcoma that predilects to superficial distal extremity soft tissue," composed of "plump spindled and epithelioid cells, inflammatory infiltrates, and mucin deposits," with "large epithelioid cells harboring bizarre nuclei and virocyte-like macronucleoli."

The clinical signature is a mismatch between an innocuous presentation (a slow-growing, usually painless subcutaneous lump often mistaken for tenosynovitis, ganglion or a benign fibrous lesion) and a high rate of local recurrence. Lucas (*Arch Pathol Lab Med* 2017;141(11):1503–1507, PMID 29072951) notes it "may appear benign on clinical examination, and because the microscopic features are generally underrecognized" it is "often inadequately treated and misdiagnosed."

### Historical definition

Two independent 1998 papers defined the entity:
- **Meis-Kindblom JM, Kindblom LG.** "Acral myxoinflammatory fibroblastic sarcoma: a low-grade tumor of the hands and feet." *Am J Surg Pathol* 1998;22(8):911–924. PMID 9706971. 44 cases.
- **Montgomery EA, Devaney KO, Giordano TJ, Weiss SW.** "Inflammatory myxohyaline tumor of distal extremities with virocyte or Reed-Sternberg-like cells: a distinctive lesion with features simulating inflammatory conditions, Hodgkin's disease, and various sarcomas." *Mod Pathol* 1998;11(4):384–391. PMID 9578090. 51 cases; "Previously undescribed tumor of the distal extremities that is often mistaken…"

### Key identifiers (all retrieved this session)

| Resource | Identifier | Source |
|---|---|---|
| MONDO | **none** (no class exists) | OLS4 MONDO query returned 0 results; [dismech #19542](https://github.com/monarch-initiative/dismech/issues/19542) |
| NCI Thesaurus | **NCIT:C49025** "Myxoinflammatory Fibroblastic Sarcoma" | https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C49025 |
| ICD-O-3 | **8811/1** (morphology, version 3.2; neoplastic status recorded as "Malignant") | NCIt EVS record for C49025 |
| UMLS / MedGen CUI | **C1709103** | NCIt EVS; OLS4 (MEDGENCUI_C1709103) |
| SNOMED CT | **703608004**; also **1290902000** | OLS4 search |
| OMIM | **none** (not a Mendelian disorder) | no OMIM entry retrievable; consistent with somatic-only genetics |
| Orphanet | **no dedicated ORPHA code identified.** ORPHA:79105 is *myxofibrosarcoma*, a different entity | Orphanet search; https://www.orpha.net/en/disease/detail/79105 |
| MeSH | **none** — `esearch db=mesh&term=myxoinflammatory` returned zero items | NCBI E-utilities |
| ICD-10-CM | No specific code; coded by site under **C49.-** (e.g. C49.11/C49.12 upper limb incl. shoulder; C49.21/C49.22 lower limb incl. hip) | https://clinicaltables.nlm.nih.gov/api/icd10cm/v3/search?terms=C49 |
| ICD-11 | reported as **2B5F.2 & XH2D15** — *unverified*, see caveat above | search listing of pathologyoutlines.com (page returned HTTP 429) |
| Related NCIt molecular terms | **NCIT:C175987** TGFBR3/OGA Fusion Gene; **NCIT:C175988** t(1;10)(p22;q24) | OLS4 |
| Cell line | **CVCL_WY82** (JU-PI) | https://api.cellosaurus.org/search/cell-line?q=JU-PI |

### Synonyms (confirmed against the NCIt record C49025)

- Myxoinflammatory fibroblastic sarcoma (MIFS)
- Acral myxoinflammatory fibroblastic sarcoma
- Inflammatory myxohyaline tumor of the distal extremities with virocyte/Reed-Sternberg-like cells
- Inflammatory myxoid tumor of the soft parts with bizarre giant cells

### WHO classification status (2026 update — important)

MIFS sits among fibroblastic and myofibroblastic tumours. The 6th-edition WHO Classification of Tumours of Soft Tissue and Bone (STB6) was published in 2026: **Hornick JL, Bovee JVMG, Antonescu CR, et al.** "The 2026 World Health Organization Classification of Tumors of Soft Tissue and Bone: 6th Edition." *Am J Surg Pathol* 2026;50(12):e48–e64, doi:10.1097/PAS.0000000000002624, PMID 42839882 (https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349). The most consequential change for this entry: **"nodular necrotizing fibroblastic tumor"** is now a separate entity — "While initially suggested to be a subtype of myxoinflammatory fibroblastic sarcoma, nodular necrotizing fibroblastic tumor is now recognized as a separate entity," defined as "an intermediate (rarely metastasizing) neoplasm" in which "Most of these lesions harbor *YAP1::MAML2* fusions." The STB6 summary article does not separately itemise MIFS, HFLT or PHAT in the text I retrieved; the 5th-edition treatment of MIFS (Montgomery EA, Antonescu CR, Folpe AL, WHO 5th ed., IARC 2020, pp. 116–118) remains the reference definition cited by the current literature (as cited in PMID 38256198).

### Data provenance for this report

All content here derives from **aggregated disease-level resources and published, peer-reviewed case series/reviews**, not from EHR or individual-patient records. The largest clinical denominators available are retrospective consultation-file series (104 cases, PMID 24121178; 73 cases, PMID 32514165) and a pooled literature analysis (138 cases, PMID 24158237). No registry-level (SEER/GBD) dataset exists for MIFS as a distinct morphology.

---

## 2. Etiology

### Disease causal factors

MIFS is a **somatic, clonal neoplasm**; no germline predisposition syndrome, no inherited cause and no infectious cause has been established. The genetic events below are acquired, tumour-restricted alterations.

**Primary mechanistic causes (all somatic):**
1. **Amplification of VGLL3 at 3p11-12**, usually on supernumerary ring/marker chromosome 3. Hallor et al. (*J Pathol* 2009;217(5):716–727, PMID 19199331) mapped "a commonly amplified 1.44 Mb region (3p11-12)" associated with increased **VGLL3** and **CHMP2B** expression. Arbajian et al. (*Genes Chromosomes Cancer* 2020, PMID 31898851) found "Amplification and overexpression of VGLL3 was a consistent feature in MIFS and MIFS-like tumors."
2. **t(1;10)(p22;q24) with rearrangement of TGFBR3 and OGA (MGEA5)**, typically as an unbalanced der(10)t(1;10) (PMID 21717526; PMID 19199331).
3. **BRAF fusions** retaining the kinase domain (PMID 28692601; PMID 42192570).
4. **YAP1::MAML2 fusion** in the nodular necrotizing group, now reclassified (PMID 35546636; PMID 42839882).

### Risk factors

**Genetic risk factors.** None identified. There are no reported susceptibility loci, no GWAS, no ClinVar germline variants and no familial clustering for MIFS. This is an explicit negative: searches of the MIFS literature return only somatic cytogenetic/fusion data.

**Environmental risk factors.** Essentially unknown. Specific points that *are* documented:
- **Trauma:** some cases have a history of antecedent trauma at the lesion site, but no causal link is established; the etiology is explicitly stated as unknown in the review literature (Ieremia & Thway, *Arch Pathol Lab Med* 2014;138(10):1406–1411, PMID 25268202 — page itself returned HTTP 403, content accessed via indexed summary).
- **Age:** the dominant demographic risk factor. Peak incidence in the fourth to sixth decades (PMID 38256198); median age 39–45 years in the large conventional series (PMID 24121178 mean 42, range 17–83; PMID 24158237 median 45).
- **Sex:** no meaningful predilection in conventional MIFS (49 M : 55 F in PMID 24121178; 22 M : 22 F in PMID 9706971; 76/138 men = 55% in PMID 24158237). Note the inversion in the **high-grade** variant: 15 women : 8 men (PMID 25886867).
- **Iatrogenic immunosuppression:** a single case of acral MIFS with hybrid HFLT features arose 10 years after renal transplantation (Hallin M, Miki Y, Hayes AJ, Jones RL, Fisher C, Thway K; PMID 29977483). This is an anecdotal association, not an established risk factor.
- **Occupational exposure, radiation, toxins, smoking, diet, alcohol:** no published association. CTD/EPA-type exposure data for this entity do not exist.

### Protective factors

No genetic or environmental protective factors have been identified. There are no gnomAD-based protective allele data (irrelevant for a somatic tumour), no dietary or lifestyle data, and no chemoprevention literature. The only modifiable determinant of outcome is **treatment-related, not preventive**: completeness of initial surgical excision (PMID 24121178) and the addition of radiotherapy (PMID 20737559).

### Gene–environment interactions

**No data.** No GxE analyses, CTD entries, or PheGenI associations exist for MIFS. Given the somatic, apparently sporadic nature of the tumour, this section is best recorded as "not applicable / not studied."

---

## 3. Phenotypes

MIFS presents as a **localised tumour**, so its "phenotype" is a tumour-related, largely local set of signs rather than a multisystem syndrome. Frequencies below come from the named series.

### 3.1 Primary presenting phenotype — painless acral soft-tissue mass

- **Type:** clinical sign / physical manifestation.
- **Description:** "a slowly growing, usually painless, subcutaneous mass with ill-defined margins" (PMID 38256198). Montgomery's original series: "Presented as a painless mass of the fingers" (PMID 9578090). Meis-Kindblom reported "long asymptomatic histories" (PMID 9706971).
- **Frequency:** essentially 100% of cases.
- **Onset:** adult-onset; mean age 42 (range 17–83) in 104 cases (PMID 24121178); range 4–81, median 40 in 51 cases (PMID 9578090).
- **Severity:** mild at presentation; the severity is in the natural history, not the initial symptom.
- **Progression:** slowly progressive, often over months to years. Symptom duration ≤6 months was the only variable significantly associated with relapse-free survival on univariate analysis in the 138-case pooled review (PMID 24158237).
- **Suggested HPO terms:** **HP:0001482** Subcutaneous nodule; **HP:6000840** Localized soft-tissue swelling on extremity; **HP:0008069** Neoplasm of the skin.
- **QoL impact:** largely cosmetic/nuisance initially; the burden arises from repeated surgery. No MIFS-specific EQ-5D/SF-36/PROMIS data exist. The closest proxy: in 109 patients with hand soft-tissue sarcoma (of which MIFS was represented), the median Musculoskeletal Tumor Society score was 29 (of 30), with the caveat that "complications and high-grade tumors are associated with worse functional scores" (Chapman TR et al., *J Hand Surg Am* 2024, PMID 38934989).

### 3.2 Tumour mass / soft-tissue sarcoma

- **Type:** clinical sign, confirmed by imaging and histology.
- **Size:** 0.5–15 cm, mean 3.2 cm, median 2.4 cm in 104 cases (PMID 24121178); 1–6 cm in the 44-case original series (PMID 9706971); median 3 cm (IQR 2–5) across 138 pooled cases (PMID 24158237). **High-grade variant is far larger: 1.3–30 cm, mean 8.3 cm** (PMID 25886867).
- **Suggested HPO terms:** **HP:0100242** Sarcoma; **HP:0030448** Soft tissue sarcoma; **HP:0100244** Fibrosarcoma (nearest available class — HPO has no MIFS-specific term).

### 3.3 Local recurrence (the dominant morbidity)

- **Type:** disease-course phenotype.
- **Frequency:** 22–67% depending on series and margin status — "Occurs in 22–67% of cases, often repeatedly and necessitating amputation" (PMID 38256198). Specifically: 30/59 (51%) with follow-up (PMID 24121178); 67% of 36 with follow-up, median 5 years (PMID 9706971); 26/118 (22%) (PMID 24158237); 8/33 (24%), 4 of them more than once (PMID 39822017); 6/27 (PMID 9578090).
- **Timing:** median time to first recurrence 13–15 months (PMID 38256198; PMID 24158237 median 15 months). Montgomery recorded recurrence intervals of "15 months–10 years" (PMID 9578090).
- **Severity/progression:** episodic and repeated; the key determinant is margin status (see §11).

### 3.4 Functional impairment of hand/foot

- **Type:** physical manifestation / disability.
- **Mechanism:** infiltrative acral growth with frequent tendon-sheath involvement — "Extensive tendon sheath involvement common" (PMID 38256198) — and the functional cost of wide excision or amputation in a small anatomic compartment.
- **Frequency:** not systematically quantified for MIFS. Amputation is used when wide resection cannot preserve function (PMID 38256198) and was required after repeated recurrences in the original series (PMID 9706971).
- **Suggested HPO terms:** **HP:0001376** Limitation of joint mobility.

### 3.5 Metastatic disease (uncommon, variant-dependent)

- **Type:** clinical sign / complication.
- **Frequency — conventional MIFS:** ~3% (PMID 38256198; 4/138 = 3% in PMID 24158237; 1/59 in PMID 24121178; 1 lymph-node metastasis in PMID 9706971).
- **Frequency — high-grade MIFS:** "Follow-up was available for 18 patients, of whom 9 developed metastatic disease; 7 of these died" (PMID 25886867) — i.e. 50% metastasis.
- **Frequency — modern molecularly characterised cohort:** 4/33 (12%), comprising 3 locoregional and 1 pulmonary, all in VGLL3-amplified tumours (PMID 39822017).
- **Site:** lung is the commonest distant site (PMID 38256198; PMID 24158237).
- **Suggested HPO terms:** **HP:0100526** Neoplasm of the lung.

### 3.6 Laboratory abnormalities

**None characteristic.** There is no serum/urine biomarker, no enzyme assay, and no LOINC-codable abnormality associated with MIFS. All diagnostic laboratory work is tissue-based (histopathology, IHC, FISH, RNA-seq). This is a definite negative, not a gap in searching.

### 3.7 Behavioural phenotypes

**Not applicable.** No DSM/RDoC-relevant manifestations.

---

## 4. Genetic / Molecular Information

### 4.1 Driver genes (all somatic)

| Gene | NCBI Gene ID | Location | Alteration in MIFS |
|---|---|---|---|
| **VGLL3** | 389136 | 3p12.1 | High-level amplification (ring/marker chr 3); rarely fusion (SEC23IP::VGLL3) |
| **BRAF** | 673 | 7q34 | Kinase-domain-retaining fusions; rare amplification |
| **TGFBR3** | 7049 | 1p22.1 | Rearrangement / breakpoint via t(1;10); frequently with 1p loss |
| **OGA** (ex-*MGEA5*) | 10724 | 10q24.32 | Rearrangement via t(1;10); frequently with 10q loss |
| **FGF8** | 2253 | 10q24.32 | Transcriptional up-regulation adjacent to the 10q24 breakpoint |
| **NPM3** | 10360 | 10q24.32 | Transcriptional up-regulation adjacent to the breakpoint |
| **CHMP2B** | 25978 | 3p11.2 | Co-amplified with VGLL3 in the 3p11-12 amplicon |
| **YAP1** | 10413 | 11q22.1 | YAP1::MAML2 fusion (now = nodular necrotizing fibroblastic tumour) |
| **MAML2** | 84441 | 11q21 | Partner of YAP1 |
| **TEAD1** | 7003 | 11p15.3 | TEAD1::MRTFB fusion (single case) |
| **MRTFB** | 57496 | 16p13.12 | Partner of TEAD1 |
| **SEC23IP** | 11196 | 10q26.11-q26.12 | SEC23IP::VGLL3 fusion (single case) |
| **SND1** | 27044 | 7q32.1 | SND1::BRAF fusion |
| **TOM1L2** | 146691 | 17p11.2 | BRAF fusion partner |
| **ROBO1** | 6091 | 3p12.3 | BRAF fusion partner |

(Gene IDs and cytogenetic locations retrieved from NCBI Gene via E-utilities esummary. HGNC IDs were not separately retrieved in this session and are therefore not asserted.)

Additional reported BRAF partners: **ZNF335** and **TOMM70** (PMID 38256198; the ZNF335::BRAF fusion — "A novel fusion transcript involving exon 6 of ZNF335 and exon 10 of BRAF" — was described in PMID 32514165).

### 4.2 Frequencies of the principal alterations

Reported frequencies vary widely by cohort, assay and whether "hybrid" HFLT-MIFS cases are included. This heterogeneity is itself a finding:

| Alteration | Frequency | Source |
|---|---|---|
| TGFBR3 and/or OGA rearrangement, pooled | 15/102 (13.4%) | PMID 38256198 (literature aggregate) |
| t(1;10) by FISH/aCGH, consultation series | **3/54 (5.5%)** | Suster et al., PMID 32514165 |
| TGFBR3 and/or MGEA5, classical MIFS | **2/31** | Zreik et al., PMID 26980036 |
| TGFBR3 and/or MGEA5, hybrid HFLT-MIFS | **6/8** | PMID 26980036 |
| TGFBR3+MGEA5 co-rearrangement, MIFS+HFLT+hybrid cohort | **83%** (all 3 hybrid cases positive) | Antonescu et al., PMID 21717526 |
| TGFBR3/MGEA5, modern cohort | **32%** of 33 | PMID 39822017 |
| VGLL3 amplification | **8/20 (40%)** | PMID 32514165 |
| VGLL3 amplification | **10/12** tested | PMID 21717526 |
| VGLL3 amplification | **84%** of 33 | PMID 39822017 |
| VGLL3 amplification, review estimate | "roughly 50% of cases" | PMID 38256198 |
| BRAF alterations, pooled | 11/104 (10.6%) | PMID 38256198 |
| BRAF abnormalities among *fusion-negative* MIFS | **6/19 (32%)** — 5 rearrangements + 1 amplification | Kao et al., PMID 28692601 |
| BRAF fusions, modern cohort | **33%** of 33 | PMID 39822017 |
| BRAF alterations, consultation series | 4/70 (5.7%) | PMID 32514165 |
| YAP1::MAML2 in nodular necrotizing cases | **3/7** | Perret et al., PMID 35546636 |
| YAP1::MAML2 in NNFS | **3/3** | Zhu et al., PMID 42543785 |

**Mutual exclusivity:** BRAF alterations occur only in TGFBR3/OGA-negative tumours and are mutually exclusive with the t(1;10), but **co-occur with VGLL3 amplification** — "VGLL3 amplification was also detected by fluorescence in situ hybridization in 4/6 (67%) BRAF-rearranged MIFS" (PMID 28692601). This co-occurrence pattern positions VGLL3 as the common denominator and the t(1;10)/BRAF events as alternative second hits.

### 4.3 Variant classification, population frequency, origin

- **ACMG/AMP classification:** **not applicable.** These are somatic structural rearrangements and copy-number events, not germline sequence variants; ACMG/AMP germline criteria do not apply. The appropriate framework is AMP/ASCO/CAP somatic tiering.
- **Variant type/class:** structural — balanced/unbalanced translocation, intrachromosomal fusion, high-level amplification, segmental deletion.
- **Allele frequency in gnomAD/1000G/TOPMed:** **not applicable** (somatic).
- **Somatic vs germline:** exclusively somatic. No germline MIFS predisposition reported.
- **Functional consequence:**
  - *VGLL3 amplification* → **gain of function** by dosage (overexpression confirmed at mRNA level; PMID 19199331, PMID 31898851, PMID 28692601).
  - *BRAF fusions* → **gain of function**: "BRAF breakpoints clustered in exons 8-11 retaining an intact kinase domain" (Yeung et al., PMID 42192570), i.e. loss of the N-terminal autoinhibitory RAS-binding domain with retention of the kinase domain, producing constitutive MAPK signalling. Downstream activation was demonstrated directly — Kao et al. detected "phosphorylated ERK, a downstream effector of BRAF activation" (PMID 28692601).
  - *t(1;10)* → **not a conventional chimeric oncoprotein.** Hallor et al. showed the breakpoints cause "transcriptional upregulation of NPM3 and FGF8" rather than an in-frame fusion protein (PMID 19199331). Arbajian et al. went further: "The significant molecular genetic outcome of the recurrent t(1;10) could be loss of genetic material from 1p and 10q" — i.e. a **loss-of-material** mechanism rather than gene fusion (PMID 31898851).
  - *YAP1::MAML2* → gain of function; now the defining lesion of a separate entity (PMID 42839882).

### 4.4 Chromosomal abnormalities

- **t(1;10)(p22;q24)**, most often as an **unbalanced der(10)t(1;10)(p22;q24)** confirmed by conventional karyotyping (PMID 21717526). NCIt term **NCIT:C175988**.
- **Ring / supernumerary marker chromosome 3** carrying the 3p11-12 amplicon (PMID 19199331).
- **Recurrent copy-number losses:** "loss of 1p11-p21 and 10q26-qter (all simultaneously present in 6/7 MIFS)" with "a breakpoint in or near TGFBR3 found in 4 of these tumors" (PMID 31898851).
- **Homozygous CDKN2A deletion** (PMID 31898851); in BRAF-fusion mesenchymal tumours generally, "CDKN2A homozygous deletion" was found in 4 of 5 profiled cases (PMID 42192570).
- **13q deletion, including RB1**, is a frequent imbalance (PMID 38256198; 13q deletions also in PMID 31898851).
- **Ploidy:** the JU-PI cell line has a "sub-tetraploid karyotype including the 1;10 chromosomal translocation and amplification of the proximal end of 3p" (PMID 29788803).

### 4.5 Modifier genes

None defined. The nearest functional equivalents are **CDKN2A** and **RB1/13q** loss, which associate with progression and high-grade morphology (PMID 31898851; PMID 42192570), and **SMARCA4** loss, documented in dedifferentiation of a hybrid HFLT/PHAT to a rapidly fatal undifferentiated sarcoma — "SMARCA4 loss in the undifferentiated sarcoma, but not in the HFLT/PHAT" (Agaimy et al., *Virchows Arch* 2022, PMID 34389899).

### 4.6 Epigenetic information

Until 2026 there were essentially no epigenomic data. The first comparative DNA-methylation study is **Zhu P et al.**, "Nodular Necrotizing Fibroblastic Sarcoma and Myxoinflammatory Fibroblastic Sarcoma: A Comparative Clinicopathological, Molecular, and Epigenetic Study," *Genes Chromosomes Cancer* 2026;65(8):e70158, PMID 42543785. In 3 NNFS and 3 MIFS: "DNA methylation profiling demonstrated that NNFS and MIFS cases clustered" together as a distinct group, with the authors concluding "Although NNFS and MIFS each harbor unique genetic alterations, our DNA [methylation data suggest relatedness]." This is a small cohort and should be treated as preliminary; note also that it sits in tension with the 2026 WHO decision to split NNFT off as a separate entity (PMID 42839882). No ENCODE/Roadmap/DiseaseMeth resources cover MIFS.

---

## 5. Environmental Information

- **Environmental factors:** None established. No toxin, radiation, pollutant or occupational exposure has been linked to MIFS. There are no CTD or EPA entries for this disease.
- **Lifestyle factors:** None established (no smoking, diet, alcohol or exercise associations in the literature).
- **Trauma:** anecdotally reported as preceding some lesions, but the etiology is stated as unknown in the review literature (PMID 25268202 summary; PMID 38256198).
- **Immunosuppression:** one post-renal-transplant case at 10 years (PMID 29977483) — anecdotal.
- **Infectious agents: specifically excluded.** This is a notable historical negative. The original name ("virocyte-like cells") and the eosinophil-rich infiltrate with intranuclear pseudoinclusions suggested a viral cause, but histochemical and immunohistochemical stains for bacteria, mycobacteria, fungi, cytomegalovirus and herpes simplex virus have been consistently negative, and molecular techniques have found no viral agent (as summarised from PMID 25268202 / Ieremia & Thway 2014 and the 1998 primary descriptions). No NCBI Taxonomy/ViPR/BV-BRC organism is associated with MIFS. The "virocyte" terminology is morphologic only.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The chain below is written from the initiating somatic lesion to the clinical picture. Steps marked **[inferred]** are not directly demonstrated in MIFS tissue and are extrapolated from functional work in other systems; steps marked **[demonstrated]** have direct experimental or tissue-level support.

**Branch A — the VGLL3 amplification pathway (the dominant, near-universal route)**

1. A somatic amplification event generates a **supernumerary ring/marker chromosome 3** containing a ~1.44 Mb amplicon at **3p11-12**. → **[demonstrated]** "Ring chromosomes contained a commonly amplified 1.44Mb region (3p11-12)" (PMID 19199331).
2. Amplification **leads to** transcriptional overexpression of **VGLL3** (and co-amplified **CHMP2B**). → **[demonstrated]** (PMID 19199331; "Amplification and overexpression of VGLL3 was a consistent feature," PMID 31898851; "Up-regulated VGLL3 mRNA expression was also demonstrated," PMID 28692601).
3. Overexpressed VGLL3 protein, which has no DNA-binding domain of its own, **binds TEAD transcription factors** through its TONDU domain. → **[demonstrated in cancer cell lines]** Hori N et al., *J Biol Chem* 2020;295(26):8798–8807, PMID 32385107: VGLL3 "associates with TEAD4," establishing it as a TEAD cofactor.
4. VGLL3–TEAD complexes **drive a proliferative transcriptional programme**, reported as activation of Hippo-pathway output. → **[demonstrated in vitro]** PMID 32385107, which reports that VGLL3 "promotes cancer cell proliferation by activating the Hippo pathway"; see also VGLL3-driven induction of HMGA2 and cell motility, Hori N et al., *J Cell Mol Med* 2022;26(9):2686–2697, PMID 35366053. **[inferred for MIFS]** — this transcriptional output has not been directly profiled in MIFS tumour tissue.
5. In parallel, VGLL3 **induces expression and secretion of IL-1α**, a potent NF-κB-activating cytokine, "probably through its association with TEADs." → **[demonstrated in vitro]** Takakura Y et al., *FASEB J* 2021;35(11):e21996, PMID 34679187.
6. IL-1α release **results in** NF-κB activation in stromal and endothelial cells and recruitment of a mixed acute-and-chronic inflammatory infiltrate — lymphocytes, plasma cells, histiocytes, eosinophils, neutrophils. → **[inferred for MIFS; strongly suggested]** this is the leading explanation for why a fibroblastic neoplasm is so densely inflamed, and is the mechanistic link the review literature draws (PMID 38256198, citing the IL-1α work).
7. The combined proliferative drive plus inflammatory/myxoid stromal remodelling **produces** the characteristic histology: alternating myxoid and fibrous nodules, pseudolipoblasts, and bizarre epithelioid "virocyte/Reed-Sternberg-like" cells with macronucleoli. → **[demonstrated, descriptive]** (PMID 9706971; PMID 9578090; PMID 38278610).
8. Infiltrative, ill-defined margins **lead to** incomplete excision, which **leads to** local recurrence. → **[demonstrated clinically]** "Resection was incomplete in 45/71 cases (63%)" (PMID 24158237); "Completeness of initial surgical excision was the only clinicopathologic [parameter correlating with lower recurrence]" (PMID 24121178).

**Branch B — the t(1;10) pathway (TGFBR3/OGA)**

3b. A t(1;10)(p22;q24), usually unbalanced as der(10)t(1;10), places breakpoints **in TGFBR3 (1p22) and in or near OGA/MGEA5 (10q24)**. → **[demonstrated]** (PMID 21717526; PMID 19199331).
4b. This **does not produce a chimeric fusion protein.** Instead it **results in** (i) transcriptional up-regulation of the neighbouring genes **NPM3** and especially **FGF8** (PMID 19199331), and (ii) **loss of genetic material from 1p and 10q** — "loss of 1p11-p21 and 10q26-qter (all simultaneously present in 6/7 MIFS)" (PMID 31898851). Arbajian et al. propose the deletion, not a fusion, is "the significant molecular genetic outcome."
5b. FGF8 up-regulation **is inferred to** drive FGFR–RAS–MAPK signalling (FGF8 "supports androgen and anchorage independent growth" of tumour cells per the NCBI Gene summary) — **[inferred]**; and loss of the TGFBR3 (betaglycan) co-receptor **is inferred to** blunt TGF-β co-receptor function — **[inferred]**; neither has been functionally dissected in MIFS. Antonescu et al. explicitly noted that "the consistent involvement of TGFBR3, but lack of fusion transcripts, suggest that regulatory sequences in TGFBR3 are crucial for malignant transformation" (PMID 21717526).
6b. Converges on step 7 above. Branch B overlaps heavily with Branch A — VGLL3 amplification was present in 10/12 t(1;10) cases tested (PMID 21717526).

**Branch C — the BRAF-fusion pathway (alternative to Branch B, additive to Branch A)**

3c. In TGFBR3/OGA-negative tumours, a fusion joins a 5′ partner (**TOM1L2, ROBO1, ZNF335, SND1, TOMM70, TRIM24**) to BRAF exons 8–11, **retaining an intact kinase domain** while deleting the N-terminal autoinhibitory region. → **[demonstrated]** (PMID 28692601; PMID 35776191; PMID 42192570; TRIM24::BRAF in Harnisch K et al., *Am J Dermatopathol* 2025;47(12):976–978, PMID 40825193).
4c. The fusion protein dimerises constitutively, which **leads to** ligand-independent **MEK/ERK (MAPK) cascade** activation. → **[demonstrated at tissue level]** detection of phosphorylated ERK in BRAF-rearranged MIFS (PMID 28692601); Klubíčková et al. emphasise "deregulation of MEK/ERK pathway in the pathogenesis of MIFS" (PMID 35776191).
5c. Constitutive MAPK output **results in** proliferation and survival signalling; co-existing VGLL3 amplification (67% of BRAF-rearranged cases, PMID 28692601) **leads to** the same inflammatory/Hippo programme as Branch A. Converges on step 7.

**Branch D — the YAP1::MAML2 pathway (now a separate entity)**

3d. A YAP1::MAML2 fusion creates a chimeric transcriptional coactivator; YAP1 is the "downstream nuclear effector of the Hippo signaling pathway" and MAML2 "binds to intracellular domain of Notch receptors" (NCBI Gene summaries). → **[demonstrated]** (PMID 35546636; PMID 42839882).
4d. This **produces** a distinct morphology — sheets of epithelioid cells with central necrosis, minimal myxoid stroma, no pseudolipoblasts, and focal pancytokeratin positivity (PMID 35546636; PMID 42543785) — and an indolent course: "no local recurrences or metastases," with one case showing spontaneous regression after biopsy (PMID 35546636). Reclassified as nodular necrotizing fibroblastic tumour in WHO STB6 (PMID 42839882).

**Branch E — progression to high-grade / dedifferentiated disease**

9. Acquisition of **CDKN2A homozygous deletion**, 13q/RB1 loss, or **SMARCA4** loss on top of the founding lesion **leads to** increased cellularity, brisk and atypical mitoses, necrosis, and emperipolesis — the high-grade phenotype — which **results in** a 50% metastatic rate (PMID 25886867; PMID 31898851; PMID 34389899).
10. Rarely the lesion transforms outright: a hybrid HFLT-MIFS acquired a novel **ADAMTS12::TERT** fusion with high-grade sarcomatous transformation (Gandhi JS et al., *Int J Surg Pathol* 2025, PMID 39763467); a hybrid HFLT/PHAT gave rise to a SMARCA4-deficient undifferentiated sarcoma with "Multiple metastases resulting in patient's death within 5 months" (PMID 34389899).

### 6.2 Component detail against the checklist

- **Molecular pathways:** Hippo/TEAD (GO:0035329 hippo signaling), MAPK/ERK (GO:0000165 MAPK cascade), IL-1α/NF-κB inflammatory signalling (GO:0032610 interleukin-1 alpha production; GO:0006954 inflammatory response), TGF-β receptor signalling (GO:0007179) by inference from TGFBR3 disruption, FGF/FGFR signalling by inference from FGF8 up-regulation, Notch (via MAML2) in the YAP1::MAML2 group.
- **Cellular processes:** cell-cycle dysregulation (CDKN2A/RB1 loss), proliferation, cell motility (HMGA2 induction by VGLL3, PMID 35366053), chronic inflammation, myxoid extracellular-matrix accumulation, emperipolesis (engulfment of intact inflammatory cells by tumour cells — a diagnostic hallmark of high-grade MIFS, PMID 38256198), necrosis in the nodular necrotizing group.
- **Protein dysfunction:** VGLL3 — overabundant TEAD cofactor (gain of function by dosage); BRAF — truncated, constitutively dimerising kinase (gain of function); TGFBR3/betaglycan — disrupted co-receptor (loss of function, inferred); OGA — O-GlcNAcase (removes O-GlcNAc modifications from proteins, per NCBI Gene 10724), whose disruption in MIFS appears positional rather than enzymatic. No PDB/AlphaFold structural work specific to MIFS fusion proteins was retrievable.
- **Metabolic changes:** no metabolomic data exist for MIFS. The *potential* metabolic angle — OGA sits at the centre of O-GlcNAc nutrient-sensing — is unexplored in this tumour and should be recorded as a hypothesis, not a finding.
- **Immune involvement:** a prominent, polymorphous, non-neoplastic infiltrate (lymphocytes, plasma cells, histiocytes, eosinophils, neutrophils) is a defining feature (PMID 9706971; PMID 38256198). Mechanistically attributed to tumour-derived IL-1α (PMID 34679187 + PMID 38256198). There is no autoimmunity and no immunodeficiency. PRAME, a cancer-testis antigen, is expressed in some high-grade MIFS (PMID 34711412), with the caveat from a 350-case study that PRAME has "imperfect specificity" in soft-tissue tumours (Cammareri C et al., *Virchows Arch* 2023;483(2):145–156, PMID 37477762).
- **Tissue damage mechanisms:** infiltrative permeation of subcutis and tendon sheath; myxoid stromal expansion; necrosis (central, in the nodular necrotizing group); no ischaemic or oxidative-stress mechanism described.
- **Biochemical abnormalities:** no enzyme deficiency, receptor-signalling defect measurable in blood, or channelopathy.
- **Molecular profiling:**
  - *Transcriptomics:* targeted RNA-seq is the main modality — 14 cases profiled by Klubíčková et al. (PMID 35776191) revealed SND1::BRAF, SEC23IP::VGLL3 and TEAD1::MRTFB; Perret et al. used RNA-seq to find YAP1::MAML2 (PMID 35546636). No GEO/ArrayExpress public MIFS expression dataset was identified in this session.
  - *Whole-genome/deep sequencing:* Arbajian et al. combined WGS, Cap-seq and RNA-seq on 7 MIFS and MIFS-like tumours (PMID 31898851).
  - *Proteomics / metabolomics / lipidomics:* **no data** (PRIDE, MetaboLights, LIPID MAPS searches not productive for this entity).
  - *Epigenomics:* PMID 42543785, above.
  - *Single-cell / spatial transcriptomics:* **no published MIFS data.**
  - *Functional genomics screens (CRISPR/RNAi):* **no MIFS-specific screens.** DepMap does not contain a MIFS line; the only MIFS cell line, JU-PI (CVCL_WY82), is not in DepMap's core panel.
  - *Genomic structural features / optical genome mapping:* OGM has been applied to soft-tissue and bone tumour diagnostics including this family (Baelen J et al., *J Mol Diagn* 2024;26(5):374–386, PMID 38395407).

### 6.3 Suggested ontology terms for mechanism

**GO (biological process):** GO:0035329 hippo signaling; GO:0000165 MAPK cascade; GO:0006954 inflammatory response; GO:0032610 interleukin-1 alpha production; GO:0007179 transforming growth factor beta receptor signaling pathway.
**CL (cell types):** CL:0000057 fibroblast (the neoplastic cell of origin); CL:0000235 macrophage; CL:0000786 plasma cell; CL:0000771 eosinophil; CL:0000775 neutrophil (the reactive infiltrate).

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary:** soft tissue of the distal extremities. Meis-Kindblom's defining series: hands 64%, feet 20%, ankles 11% (PMID 9706971). Pooled 138 cases: hand 24%, fingers 23%, foot 20% (PMID 24158237). Montgomery's 51 cases: fingers 14, hand 11, wrist/arm 10, toe/foot 8 (PMID 9578090).
- **Depth:** predominantly subcutaneous but not exclusively — of 29 imaged patients, 11 were subcutaneous and 15 intramuscular (Kumar R et al., *J Comput Assist Tomogr* 2017;41(1):104–115, PMID 27560024). "Rarely, it can arise in muscles and tendons, occur in nonacral sites, be aggressive, and even metastasize" (PMID 27560024). A purely dermal case has been reported (Pérez-Pérez M et al., *J Cutan Pathol* 2020, PMID 31876032).
- **Non-acral and visceral sites (uncommon but real):** proximal extremity, neck, trunk, buttock (PMID 38256198); parotid gland (PMID 35669919); nose (PMID 26991227); maxillary bone (PMID 35300266); eyeball in an infant (PMID 31594432); liver (PMID 38968455, PMID 37147261); supraclavicular region (PMID 40224183); pelvis (PMID 40462124). The high-grade variant favours **proximal** extremities — 14 of 23 in the lower limb, with acral involvement in only 1 case per site (PMID 25886867).
- **Secondary organ involvement:** lung (dominant metastatic site; PMID 38256198, PMID 24158237); regional lymph node (single case, PMID 9706971).
- **Body systems:** musculoskeletal/integumentary primarily; respiratory secondarily via metastasis.

### Tissue and cell level

- **Tissues:** subcutaneous adipose and fibrous connective tissue; **tendon sheath involvement is characteristically extensive** (PMID 38256198); skeletal muscle when intramuscular; dermis rarely; bone usually spared ("bone typically normal" on radiographs, PMID 38256198).
- **Neoplastic cell:** fibroblast (**CL:0000057**) — the WHO places MIFS in the fibroblastic/myofibroblastic category; ultrastructural work supports fibroblastic differentiation (Corredor-Alonso GE et al., *Ultrastruct Pathol* 2024, PMID 38126325; and see Kindblom & Meis-Kindblom, *Semin Diagn Pathol* 2003, PMID 12693676, on the role of EM in pleomorphic sarcoma diagnosis).
- **Reactive cell populations:** macrophage **CL:0000235**, plasma cell **CL:0000786**, eosinophil **CL:0000771**, neutrophil **CL:0000775**, plus lymphocytes (PMID 9706971; PMID 38256198).

### Subcellular level

- **Nucleus (GO cellular component — nucleus):** site of the pathogenic events — VGLL3 is a "predicted transcription regulator active in the nucleus" (NCBI Gene 389136); YAP1/TEAD/MAML2 complexes are nuclear. Morphologically, the hallmark is the nucleus: bizarre, vesicular nuclei with inclusion-like macronucleoli (85% of cases showed inclusion body-like nucleoli; 51% hyperchromatic nuclei — PMID 24121178). Nuclear TFE3 expression without TFE3 rearrangement was noted in the JU-PI line (PMID 29788803).
- **Cytoplasm/vacuoles:** multivacuolated "pseudolipoblasts" (NCIt definition, C49025).
- **Plasma membrane:** TGFBR3 is a "membrane proteoglycan that functions as a co-receptor" (NCBI Gene 7049).
- **Extracellular matrix:** myxoid (mucin-rich) stroma is a defining compartment.

### Localization and lateralization

- **UBERON terms:** **UBERON:0002398** manus (hand); **UBERON:0002387** pes (foot); **UBERON:0002072** hypodermis (subcutaneous tissue); **UBERON:0011818** superficial fascia; **UBERON:0000304** tendon sheath; **UBERON:0002048** lung (metastatic site).
- **Lateralization:** unilateral and solitary in essentially all reported cases; no bilateral or symmetric presentation is described. (No source reports multifocality as a feature; recurrences are at the prior operative site.)

---

## 8. Temporal Development

### Onset

- **Age:** adult-onset. Mean 42 years, range 17–83 (PMID 24121178); median 40, range 4–81 (PMID 9578090); median 45 (PMID 24158237); median 39 per review (PMID 38256198); median 52 in the 2025 molecular cohort (PMID 39822017). **Peak fourth to sixth decades** (PMID 38256198).
- **Paediatric onset is rare but documented:** 5 patients aged 5–17 (mean 13) — "originally described as a low-grade malignant soft-tissue tumor in adults" but "recently been reported in children and in non-acral sites"; these presented as "small, superficial, slowly growing soft-tissues masses" and "Follow up in 4 cases revealed no recurrence or metastasis," indicating "an expanded age range and topographic distribution and a favorable outcome" (Weiss VL et al., *Pediatr Dev Pathol* 2013;16(6):425–431, PMID 23919754). Also an infantile orbital case (PMID 31594432) and a paediatric case report (Alaggio R et al., PMID 22372507).
- **High-grade variant onset is later:** mean 64.3, median 66, range 39–93 (PMID 25886867) versus median 39 for conventional MIFS (PMID 38256198).
- **Onset pattern:** **insidious and chronic.** Long asymptomatic histories (PMID 9706971); symptom duration is prognostically meaningful (PMID 24158237).

### Progression

- **Staging:** no MIFS-specific staging system. AJCC soft-tissue sarcoma staging by site applies; practically, the decisive variables are grade (conventional vs high-grade) and margin status.
- **Grade spectrum (three recognised morphologies, per PMID 38256198):**

| Variant | Cellularity | Pleomorphism | Mitoses | Necrosis | Behaviour |
|---|---|---|---|---|---|
| Conventional | low–moderate | rare | low | absent | local recurrence, ~3% metastasis |
| Nodular necrotizing (now NNFT) | low–moderate | rare | low (1–9/10 hpf) | central | indolent; no recurrence/metastasis in 7 cases |
| High-grade | high | pronounced | high | frequent | 50% metastasis, high mortality |

- **Progression rate:** slow for conventional disease (median time to first recurrence 13–15 months; PMID 38256198, PMID 24158237), rapid for high-grade and transformed disease (death within 5 months in the SMARCA4-deficient transformation, PMID 34389899; 16 months from diagnosis to death in the patient from whom JU-PI was derived, PMID 29788803).
- **Course pattern:** **relapsing–local**, i.e. repeated local recurrence at the operative bed, "often repeatedly and necessitating amputation" (PMID 38256198), with a minority progressing to metastatic disease.
- **Duration:** chronic. Actuarial relapse-free survival at 1 and 3 years was 93% and 72% in the 138-case pooled analysis (PMID 24158237), and recurrences as late as 10 years are recorded (PMID 9578090) — "Follow-up is strongly advised" (PMID 24158237).

### Patterns

- **Remission:** essentially always treatment-induced (complete surgical excision ± radiotherapy). **One documented spontaneous regression** — in a nodular necrotizing case, regression occurred after biopsy alone (PMID 35546636).
- **Critical periods / window of opportunity:** the **initial operation** is the decisive intervention point. "Completeness of initial surgical excision was the only clinicopathologic [parameter correlating with lower recurrence]" (PMID 24121178, P=0.004); "Resection was incomplete in 45/71 cases (63%)" when done as an unplanned excision (PMID 24158237). Preoperative recognition — i.e. biopsy before excision — is therefore the true critical window.

---

## 9. Inheritance and Population

### Epidemiology

- **Incidence:** **less than 1 case per 1,000,000 population per year** (PMID 38256198). No national registry reports MIFS separately; SEER has no distinct morphology breakout for ICD-O 8811/1 that was retrievable in this session.
- **Prevalence:** not reported. Given the low incidence and long survival in conventional disease, point prevalence is presumably on the order of a few per million, but **no published figure exists** — I am not supplying an estimate.
- **Cumulative published experience:** the literature base is small — 44 (PMID 9706971) + 51 (PMID 9578090) + 104 (PMID 24121178) + 73 (PMID 32514165) + 138 pooled (PMID 24158237) + 33 (PMID 39822017) + 29 (PMID 27560024), with substantial overlap between series.

### Genetic etiology (inheritance parameters)

Because MIFS is somatic, the Mendelian parameters requested in the template are **not applicable**, and I state them as such explicitly rather than leaving them ambiguous:

- **Inheritance pattern:** not applicable — somatic/sporadic. No AD, AR, X-linked, mitochondrial or polygenic model.
- **Penetrance:** not applicable.
- **Expressivity:** not applicable in the genetic sense; phenotypic variability (conventional vs high-grade vs nodular necrotizing) tracks with somatic genotype and site, not with constitutional alleles.
- **Genetic anticipation:** not applicable.
- **Germline mosaicism:** not reported.
- **Founder effects:** none; no population-specific variant.
- **Consanguinity:** no role.
- **Carrier frequency:** not applicable.
- **Genetic counselling indication:** none — see §13.

### Population demographics

- **Ethnic/ancestry distribution:** no predilection reported; the published series are predominantly from North American, European and East Asian referral centres, which is a **reporting/ascertainment pattern rather than a demonstrated epidemiological difference**. No population-genetics data exist.
- **Geographic distribution:** worldwide; case reports from Europe, North America, East Asia, South Asia, Latin America and the Middle East (e.g. PMID 18173608 India; PMID 21426804 China; PMID 37073254 Saudi Arabia; PMID 41270140 Mexico). No endemic focus. No geographic clustering of specific variants.
- **Sex ratio:**
  - Conventional MIFS: ~1:1. 49 M : 55 F (PMID 24121178); 22 M : 22 F (PMID 9706971); 27 M : 24 F (PMID 9578090); 14 M : 15 F (PMID 27560024); 76/138 men = 55% (PMID 24158237).
  - **High-grade MIFS: female predominance**, 15 women : 8 men (PMID 25886867).
  - 2025 molecular cohort: 12 M : 21 F (PMID 39822017).
- **Age distribution:** unimodal, peaking in the 4th–6th decades, with a paediatric tail (from age 4–5) and a geriatric tail (to 93); high-grade cases concentrate in the elderly.

---

## 10. Diagnostics

### Clinical/laboratory tests

- **Blood/urine/enzyme tests:** **none diagnostic.** There is no circulating biomarker, no LOINC-codable abnormality, no serum marker. Diagnosis is entirely tissue-based.
- **Biomarkers:** no FDA-listed or BEST-framework biomarker exists for MIFS. The usable "biomarkers" are tissue molecular alterations (VGLL3 amplification, TGFBR3/OGA rearrangement, BRAF fusion) and tissue antigens (below).

### Imaging

From the review (PMID 38256198) and imaging series (PMID 27560024; Haseli S et al., *Radiographics* 2023, PMID 37440448):

- **Radiographs:** normal or a non-specific soft-tissue mass without calcification; underlying bone typically normal.
- **Ultrasound:** hypoechoic, lobulated mass with markedly increased Doppler vascularity.
- **MRI:** poorly circumscribed; low-to-intermediate T1 signal; high T2 signal; surrounding oedema reflecting the inflammatory component; homogeneous or heterogeneous enhancement, diffusely enhancing in the majority; extensive tendon-sheath involvement common.
- **Features suggesting high-grade disease:** peripheral (rim) enhancement, non-acral site, and lack of tendon association (PMID 38256198).
- **Diagnostic limitation — stated plainly by the imaging series:** "tumors had nonspecific features suggestive of benign and malignant lesions" (PMID 27560024). **Imaging cannot make this diagnosis**; it defines extent and plans surgery.
- **Suggested RadLex-adjacent descriptors:** soft-tissue mass, T2 hyperintensity, perilesional oedema, tendon sheath involvement (RadLex IDs not retrieved this session).

### Biopsy, histopathology, immunohistochemistry

**Histology (diagnostic core):** multinodular, poorly circumscribed lesion with alternating myxoid and fibrous/hyaline zones; a dense mixed inflammatory infiltrate (lymphocytes, plasma cells, histiocytes, eosinophils, neutrophils); multivacuolated **pseudolipoblasts**; and large atypical epithelioid cells, often bi-/multinucleated, resembling **Reed–Sternberg cells / "virocytes"** with inclusion-like macronucleoli. Mitotic activity is characteristically low — "Despite the level of atypia, mitotic activity was low" (PMID 9578090); 0–13 per 50 HPF, mean 2.9 (PMID 24121178). **Emperipolesis** is characteristic of the high-grade variant (PMID 38256198).

**Immunohistochemistry — positive (percentages from the 73-case series, PMID 32514165):**
- bcl-1/cyclin D1 **94.5%**, Factor XIIIa **89%**, CD10 **80%**, D2-40 **56%**
- Vimentin diffusely positive (25/25 in PMID 9706971; 100% in PMID 24121178)
- CD68 and CD34 focally positive (PMID 9706971; PMID 24121178)
- PRAME in some high-grade cases (PMID 34711412) — interpret cautiously given imperfect specificity (PMID 37477762)
- Focal AE1/AE3 keratin in the nodular necrotizing group — "NNFS cases uniformly showed focal positivity for pancytokeratin (AE1/AE3)" (PMID 42543785)

**Immunohistochemistry — typically negative:** CD15, CD30, CD45, CD99, CD117, S-100, HMB-45, desmin, calponin, CAM5.2 (PMID 38256198). The CD15/CD30/CD45 panel is specifically useful against Hodgkin lymphoma, which the Reed-Sternberg-like cells mimic (PMID 9578090). MIB-1/Ki-67 index is typically <1–2% (PMID 38256198). Nuclear β-catenin is used to separate deep fibromatosis from other fibroblastic/myofibroblastic lesions (Bhattacharya B et al., *Am J Surg Pathol* 2005;29(5):653–659, PMID 15832090).

**Cytology:** FNA features have been described but are not independently diagnostic (Wangsiricharoen S et al., *J Am Soc Cytopathol* 2021, PMID 33431307).

### Genetic / molecular testing

- **Recommended approach:** molecular testing is **confirmatory and adjunctive**, not definitional. Suster et al. concluded that "diagnosis of MIFS rests on its characteristic clinicopathological features" (PMID 32514165) — an important point given that t(1;10) was found in only 5.5% of their classical cases.
- **FISH:** break-apart probes for **TGFBR3** and **OGA/MGEA5**, and an amplification probe for **VGLL3**. "Detection of TGFBR3 and/or OGA rearrangements caused by FISH can serve to distinguish MIFS from myxofibrosarcoma" (PMID 38256198, citing PMID 21717526 and PMID 26980036). A **negative FISH does not exclude MIFS** — this is the single most important interpretive caveat.
- **Targeted RNA sequencing:** the highest-yield single assay, detecting BRAF, YAP1::MAML2, SEC23IP::VGLL3 and TEAD1::MRTFB fusions (PMID 35776191; PMID 35546636; PMID 39822017).
- **Karyotyping:** demonstrates der(10)t(1;10)(p22;q24) and ring/marker chromosome 3 (PMID 21717526; PMID 19199331) — rarely performed now.
- **aCGH / copy-number analysis:** detects the 3p11-12 amplicon, 1p and 10q losses, CDKN2A and 13q deletions (PMID 19199331; PMID 31898851; also earlier CGH work, Baumhoer D et al., *Virchows Arch* 2007, PMID 17694321).
- **Optical genome mapping:** emerging comprehensive cytogenetic alternative for soft-tissue/bone tumours (PMID 38395407).
- **DNA methylation profiling:** research-stage; first comparative data in 2026 (PMID 42543785).
- **WGS/WES:** research use only (PMID 31898851). **No germline panel, carrier screening, chromosomal microarray on blood, mitochondrial DNA testing, or repeat-expansion testing has any role** — these are explicitly not applicable.
- **Liquid biopsy:** no published application in MIFS.

### Clinical criteria and differential diagnosis

There are no society "diagnostic criteria" in the DSM/ICD sense; diagnosis is the WHO histologic definition plus exclusion of mimics.

**Differential diagnosis (from PMID 38256198, PMID 29072951, PMID 38278610):**

| Mimic | Distinguishing features |
|---|---|
| **Myxofibrosarcoma** (the most important) | Elongated curvilinear thin-walled vessels present in myxofibrosarcoma, absent in MIFS; no Reed-Sternberg-like cells; TGFBR3/OGA FISH can separate them (PMID 38256198) |
| **Hemosiderotic fibrolipomatous tumor (HFLT)** | Ankle/foot, hemosiderin-laden spindle cells, fat; shares t(1;10); "hybrid" lesions exist (PMID 28375867; PMID 26980036) |
| **Pleomorphic hyalinizing angiectatic tumor (PHAT)** | Ectatic hyalinised vessels; overlapping genetics (PMID 28375867) |
| **Inflammatory myofibroblastic tumor** | ALK expression/ALK rearrangement; different inflammatory composition (PMID 38256198) |
| **Low-grade fibromyxoid sarcoma** | MUC4 positivity; FUS::CREB3L2 (PMID 38256198) |
| **Superficial acral fibromyxoma** | Benign acral CD34+ myxoid tumour (Fetsch JF et al., *Hum Pathol* 2001;32(7):704–714, PMID 11486169) |
| **Hodgkin lymphoma** | CD15/CD30/CD45 — MIFS negative (PMID 9578090) |
| **Infectious/inflammatory process (tenosynovitis, granuloma)** | Special stains for organisms negative; clonal molecular alterations present |
| **Superficial CD34-positive fibroblastic tumor** | SynCAM3/cyclin D1 IHC helps (Sugita S et al., PMID 36344703) |
| **Nodular necrotizing fibroblastic tumor** | Now a separate entity: epithelioid sheets, central necrosis, focal AE1/AE3+, YAP1::MAML2 (PMID 42839882; PMID 42543785) |

### Screening

**No screening programme exists or is warranted** — there is no asymptomatic phase amenable to population screening, no newborn screening relevance, and no cascade/carrier screening because there is no germline lesion. The practical analogue of "early detection" is a clinical rule, not a programme: **biopsy any persistent acral soft-tissue mass before excising it**, because unplanned excision drives the 63% incomplete-resection rate (PMID 24158237).

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Conventional MIFS: survival is good; disease-specific mortality is low.** Montgomery's 51-case series recorded "No metastases or tumor-related deaths" (PMID 9578090). Laskin's 104 cases: 1 patient developed metastasis after multiple recurrences (PMID 24121178). Tejwani's 17 patients: "No metastatic disease was observed in any of the patients" (PMID 20737559).
- **No MIFS-specific 5-year or 10-year survival rate has been published.** The closest figures: actuarial relapse-free survival (not overall survival) of **93% at 1 year and 72% at 3 years** across 138 pooled cases (PMID 24158237). For hand soft-tissue sarcoma broadly (109 patients, including MIFS), 5-year OS was 95% (95% CI 90–100) and 10-year OS 92% (95% CI 84–100), with 5-year DFS 89% and 10-year DFS 88% (PMID 38934989) — a reasonable proxy but not MIFS-specific.
- **High-grade MIFS: survival is poor.** 9 of 18 with follow-up metastasised and **7 died** (PMID 25886867).
- **Transformed/dedifferentiated disease: rapidly fatal.** Death within 5 months (SMARCA4-deficient transformation, PMID 34389899); death within 16 months in the aggressive case yielding the JU-PI line — "showed an exceptionally aggressive course with metastatic spread and fatal outcome within 16 months" (PMID 29788803).
- **Life expectancy:** not formally quantified; for conventional disease, essentially unreduced with adequate local control.
- **Nodular necrotizing group:** best of all — "no local recurrences or metastases" over a median 42 months (range 7–63) in 7 cases (PMID 35546636).

### Morbidity and function

- The dominant morbidity is **repeated local recurrence requiring repeated surgery**, culminating in amputation in a subset (PMID 9706971; PMID 38256198).
- **Disability outcomes:** no ICF-coded data. The hand-sarcoma cohort reported a median MSTS score of 29, but noted that "complications and high-grade tumors are associated with worse functional scores" (PMID 38934989).
- **Quality-of-life instruments:** **no MIFS-specific EQ-5D, SF-36 or PROMIS data exist.** This is a genuine gap in the literature and should be recorded as such in the knowledge base rather than imputed.

### Complications

Local: wound complications, tendon/neurovascular sacrifice, loss of digit or limb function, amputation. Systemic: pulmonary metastasis (PMID 24158237). Oncologic: high-grade transformation (PMID 25886867; PMID 39763467; PMID 34389899).

### Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| **Completeness of initial excision / margin status** | Strongest modifiable factor | "Completeness of initial surgical excision was the only clinicopathologic [parameter correlating with lower recurrence]", P=0.004 (PMID 24121178); "Positive margin status was associated with increased recurrence and reduced disease-free survival", p=0.02 (PMID 39822017) |
| **Histologic grade (high-grade variant)** | Strongly adverse | 50% metastasis, 7 deaths (PMID 25886867); "tumors with high-grade histologic features have a greater risk for recurrence and metastasis" (PMID 38278610) |
| **Tumour size** | Adverse when large | mean 8.3 cm in high-grade vs 3.2 cm conventional (PMID 25886867 vs PMID 24121178); "Larger tumor size and higher stage at diagnosis were associated with shorter DFS and OS" in hand STS (PMID 38934989) |
| **Non-acral/proximal location** | Adverse | high-grade tumours concentrate proximally (PMID 25886867); peripheral enhancement + non-acral site + no tendon association suggest high grade (PMID 38256198) |
| **Symptom duration ≤6 months** | Associated with relapse | "At univariate analysis, only symptom duration of six months or less was [significant]" (PMID 24158237) |
| **Addition of radiotherapy** | Favourable for local control | "RT in combination with surgery is associated with a lower risk of local recurrence" (PMID 38256198, citing PMID 20737559) |
| **VGLL3 amplification** | Possibly adverse | all 4 metastatic cases in the 33-patient cohort were VGLL3-amplified (PMID 39822017) — association only, small numbers |
| **CDKN2A homozygous deletion** | Presumed adverse | present in 4/5 profiled BRAF-fusion mesenchymal tumours (PMID 42192570); found in MIFS by deep sequencing (PMID 31898851) — **not yet validated as an independent prognostic marker in MIFS** |

### Prognostic biomarkers

No validated, clinically actionable prognostic biomarker exists. VGLL3 amplification and CDKN2A loss are the leading candidates but rest on very small series (PMID 39822017; PMID 42192570).

---

## 12. Treatment

### 12.1 Surgery — the primary and only curative modality

- **Standard:** wide local excision with negative (R0) margins. "Wide local excision is the recommended treatment" (PMID 38278610); "Surgical resection is the standard treatment for local disease" (PMID 38256198).
- **Margin:** a minimum 2 cm margin has been recommended for infiltrative low-grade soft-tissue sarcomas including MIFS (Fujiwara T et al., *Surg Oncol* 2020;35:303–308, as cited in PMID 38256198).
- **Practical difficulty:** "Resection with R0 margins [is] more challenging given infiltrative growth," and "Rate of local recurrence for MIFS in R0 resection is relatively high compared with other low-grade STS subtypes" (PMID 38256198). Incomplete resection was recorded in 45/71 (63%) in pooled data (PMID 24158237).
- **Amputation:** reserved for when wide resection cannot preserve function or after repeated recurrence (PMID 38256198; PMID 9706971). **NCIT:C15179** Amputation.
- **Mohs micrographic surgery** has been reported for acral MIFS (D'Elia MLN et al., *J Clin Aesthet Dermatol* 2020, PMID 32082470) — anecdotal.
- **NCIT clinical-intervention terms:** NCIT:C15179 Amputation; (wide local excision / therapeutic conventional surgery terms exist in NCIt but specific codes were not retrieved this session and are therefore not asserted).

### 12.2 Radiotherapy

- The principal dedicated study is **Tejwani A et al., "Management of acral myxoinflammatory fibroblastic sarcoma," *Cancer* 2010;116(24):5733–5739, PMID 20737559**: 17 patients; 15 excisions and 2 amputations; positive margins in 5; **radiotherapy in 14 patients at an average dose of 56.4 Gy** (8 preoperative alone, 5 pre- plus postoperative, 1 pre- plus intraoperative); median follow-up 24.5 months. Outcome: "No local recurrence was noted in the remaining patients," "No metastatic disease was observed in any of the patients," and the authors concluded that "limb-sparing surgery with this treatment combination is an appropriate option."
- The review adds that despite positive margins after preoperative RT in 5 of 14 patients, all were disease-free at last follow-up with "No late RT toxicity higher than grade 2" (PMID 38256198). Laskin et al. reported that 4 of 6 patients receiving RT after re-resection of recurrent disease were disease-free beyond 5 years (as cited in PMID 38256198, from PMID 24121178).
- Brachytherapy-based limb salvage has been reported for foot soft-tissue sarcoma (PMID 42381803).
- **NCIT:C15313** Radiation Therapy.
- **Caveat:** these are small, retrospective, single-institution series with short median follow-up relative to a tumour that recurs at a median 13–15 months and up to 10 years. The evidence supports RT as reasonable for close/positive margins; it does not establish it as routine.

### 12.3 Systemic therapy

**There is no regulatory-approved systemic therapy for MIFS** (PMID 38256198). The entire evidence base is case reports:

| Agent/regimen | Reported outcome | Source |
|---|---|---|
| **Imatinib mesylate** (NCIT:C62035; CHEBI:45783) | One patient "was placed on imatinib mesylate after the last thigh recurrence and was disease-free for 59 months" | PMID 24121178, as described in PMID 38256198 |
| **IVADIC combination chemotherapy** | "the response was poor" | as cited in PMID 38256198 (ref. to PMID 29788803 case) |
| **Gemcitabine + docetaxel** (adjuvant) | "the response was poor" | Sparkman BK et al., *J Investig Med High Impact Case Rep* 2023, PMID 37840277 |
| **Etoposide** | "No response to treatment with etoposide was obtained" | as cited in PMID 38256198 |
| **Sorafenib + bevacizumab + temsirolimus** (BRAF-fusion spindle cell tumour, not MIFS) | response reported | Ross JS et al., *Int J Cancer* 2016;138(4):881–890, PMID 26314551 |

### 12.4 Targeted therapy (rational but unproven)

- **RAF/MEK inhibition** is the most defensible precision-oncology hypothesis: ~10–33% of MIFS carry kinase-domain-retaining BRAF fusions with demonstrable ERK phosphorylation (PMID 28692601; PMID 39822017; PMID 42192570), and "RAF or MEK inhibitors may be an effective therapeutic option for advanced/metastatic MIFS featuring BRAF fusions" (PMID 38256198). **Important mechanistic caveat:** BRAF *fusions* are class-II/III-like, RAS-independent dimers and are generally **not** responsive to class-I (V600E-selective) inhibitors such as vemurafenib — MEK inhibitors or dimer-capable (pan-RAF/"paradox-breaker") agents are the rational choice. No MIFS patient treated this way has been reported.
- **TEAD inhibitors** are a theoretically attractive target given VGLL3–TEAD dependence (PMID 32385107), but **no MIFS data exist**.
- **IL-1α blockade** (e.g. anti-IL-1 agents) is a hypothesis generated by PMID 34679187; **untested in MIFS**.
- Record all three as hypothesis-generating, not as treatment options.

### 12.5 Immunotherapy

- **PRAME-directed cellular immunotherapy** is raised as a possibility for PRAME-expressing high-grade MIFS: "PRAME has emerged as a potential candidate target for immunotherapy" and "Clinical trials of cellular immunotherapy-targeting PRAME are currently ongoing" (PMID 38256198, citing Al-Khadairi & Decock, *Cancers* 2019;11:984). The index PRAME-positive MIFS case "progressed to multi-site metastatic disease despite adjuvant therapy" (PMID 34711412).
- **No checkpoint-inhibitor data in MIFS.**

### 12.6 Gene, cell and RNA-based therapy

**None.** No gene therapy, CRISPR, ASO, siRNA or mRNA therapeutic exists or is in development for MIFS.

### 12.7 Supportive and rehabilitative care

No MIFS-specific literature. Standard extremity-sarcoma principles apply: hand/foot occupational and physical therapy after resection, prosthetic rehabilitation after amputation, pain management. Functional outcomes after hand sarcoma surgery (median MSTS 29) suggest good recovery is achievable with limb-sparing approaches (PMID 38934989).

### 12.8 Clinical trials

A ClinicalTrials.gov API search for "myxoinflammatory" returned **one study**: **NCT02180867** — "Radiation Therapy With or Without Combination Chemotherapy or Pazopanib Before Surgery in Treating Patients With Newly Diagnosed Non-rhabdomyosarcoma Soft Tissue Sarcomas That Can Be Removed by Surgery" (Phase 2/3, **Completed**; interventions: doxorubicin, ifosfamide, pazopanib, radiation therapy, therapeutic conventional surgery; eligible across >30 soft-tissue sarcoma histologies). There is **no MIFS-specific interventional trial**. MIFS patients are otherwise enrolled under general soft-tissue sarcoma protocols; see also the multidisciplinary review of uncommon soft-tissue sarcomas (Martínez-Trufero J et al., *Cancer Treat Rev* 2021, PMID 34311246).

### 12.9 Treatment algorithm (synthesised)

1. **Persistent acral/subcutaneous mass** → MRI → **core or incisional biopsy before excision** (prevents the unplanned-excision cascade; PMID 24158237).
2. **Histologic diagnosis of MIFS** → assess grade; consider FISH (TGFBR3/OGA, VGLL3) and/or targeted RNA-seq for confirmation in equivocal cases, recognising that negative molecular studies do not exclude MIFS (PMID 32514165).
3. **Localised, conventional grade** → wide local excision aiming for R0 with ≥2 cm margin where anatomy allows (PMID 38256198).
4. **Close/positive margins, or recurrent disease** → re-resection; add pre- or post-operative radiotherapy (~56 Gy range) (PMID 20737559); amputation if function cannot be preserved.
5. **High-grade histology** → treat as a high-grade extremity sarcoma: multidisciplinary management, wider margins, radiotherapy, chest imaging surveillance (metastasis risk ~50%; PMID 25886867).
6. **Metastatic/advanced** → no standard; enrol in trial; consider molecular profiling for BRAF fusion with a view to MEK/dimer-capable RAF inhibition (hypothesis-level; PMID 38256198) and PRAME testing for immunotherapy trials (PMID 34711412).
7. **Surveillance** → prolonged; recurrences occur at a median 13–15 months but up to 10 years — "Follow-up is strongly advised" (PMID 24158237; PMID 9578090).

### 12.10 Pharmacogenomics

**No pharmacogenomic data.** No PharmGKB/CPIC guidance is relevant to MIFS, since no disease-specific drug is in use.

---

## 13. Prevention

- **Primary prevention:** **none possible.** No modifiable exposure, no vaccine, no chemoprevention. The disease has no known environmental cause (§2, §5).
- **Secondary prevention (early detection):** no screening programme is appropriate or exists. The operationally meaningful equivalent is **diagnostic vigilance**: MIFS "may appear benign on clinical examination" and is therefore "often inadequately treated and misdiagnosed" (PMID 29072951). Biopsying persistent acral soft-tissue masses prior to excision is the single intervention that would most reduce downstream morbidity, given a 63% incomplete-resection rate in pooled series (PMID 24158237).
- **Tertiary prevention (preventing complications in affected patients):**
  1. Achieve R0 margins at the first operation — the only factor independently associated with lower recurrence (PMID 24121178, P=0.004; PMID 39822017, p=0.02).
  2. Add radiotherapy for close/positive margins or recurrent disease (PMID 20737559; PMID 38256198).
  3. Long-term clinical surveillance of the operative site plus chest imaging in high-grade cases (recurrences to 10 years, PMID 9578090; lung is the metastatic site, PMID 24158237).
- **Immunization:** not applicable — no infectious agent (§5).
- **Genetic screening / counselling:** **not indicated.** There is no germline lesion, so carrier screening, prenatal testing, preimplantation genetic diagnosis and cascade testing have no role. Family members are not at increased risk. This should be stated affirmatively to patients, since a "sarcoma" diagnosis often prompts hereditary-cancer anxiety.
- **Risk stratification:** applies post-diagnosis, not pre-diagnosis — by grade, size, site, margin status and (investigationally) VGLL3/CDKN2A status (§11).
- **Behavioural interventions, public health and environmental interventions, prophylaxis:** none applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** MIFS is described **only in *Homo sapiens* (NCBI:txid9606)**.
- **Natural disease in animals: none documented.** A search of OMIA for "myxoinflammatory" returned **zero matching phene records** (https://omia.org/results/?search_type=simple&search=myxoinflammatory; 6,166 phene records searched). No veterinary case series exists. The nearest veterinary analogues are different entities: inflammatory myofibroblastic tumour in dogs (PMID 19261639) and canine hepatic myofibroblastic sarcoma (https://pmc.ncbi.nlm.nih.gov/articles/PMC12197649/), neither of which is MIFS.
- **Breed:** not applicable — no VBO-codable breed predisposition, since the disease is not recognised in animals.
- **Orthologous genes (NCBI Gene, *Mus musculus*):** *Vgll3* **73569** (chr 16); *Braf* **109880** (chr 6); *Tgfbr3* **21814** (chr 5); *Oga* **76055** (chr 19); *Yap1* **22601** (chr 9). (Human IDs in §4.1.) Orthologs in other model species were not retrieved in this session and are not asserted.
- **Comparative pathology:** not assessable — no animal counterpart to compare.
- **Evolutionary conservation of mechanism:** the *pathways* are deeply conserved — Hippo/YAP–TEAD signalling and the RAF–MEK–ERK cascade are conserved from invertebrates to mammals, and VGLL3 is a member of the vestigial-like family named for the *Drosophila vestigial* gene. The *disease*, however, has no conserved counterpart.
- **Zoonotic potential / cross-species susceptibility:** **none** — MIFS is a non-transmissible neoplasm with no infectious etiology (§5).

---

## 15. Model Organisms

This is the thinnest area of MIFS research, and the gap is real rather than a search artefact.

### In vitro models

- **JU-PI** — **the only established MIFS cell line.** Fagerstedt KW, Salonen T, Zhao F, Kytölä S, Böhling T, Andersson LC. "Establishment of a spontaneously transformed cell line (JU-PI) from a myxoinflammatory fibroblastic sarcoma." *Tumour Biol* 2018;40(5):1010428318777936. PMID 29788803. Cellosaurus **CVCL_WY82**.
  - Origin: 41-year-old male; primary tumour of the **foot**; line derived from a **metastatic lesion** (Cellosaurus records "Metastatic; Groin").
  - Clinical course of the donor: "showed an exceptionally aggressive course with metastatic spread and fatal outcome within 16 months."
  - Genetics: "sub-tetraploid karyotype including the 1;10 chromosomal translocation and amplification of the proximal end of 3p"; nuclear TFE3 expression without TFE3 rearrangement.
  - Significance, in the authors' words: "JU-PI is the first established myxoinflammatory fibroblastic sarcoma cell line" and "JU-PI cells offer a tool for investigating the molecular oncology of myxoinflammatory fibroblastic sarcoma."
  - **Limitations:** a single line, derived from an atypically aggressive metastatic tumour, sub-tetraploid, and therefore unlikely to represent conventional indolent acral MIFS. It is not in DepMap and no CRISPR/RNAi screen using it has been published.

### Animal models

- **There is no mouse, rat, zebrafish, *Drosophila* or *C. elegans* model of MIFS** — no knockout, knock-in, transgenic, conditional or humanized model, and no PDX or xenograft model identified in this session (MGI, IMPC, IMSR were not productive for this disease; no PDX reported for JU-PI).
- **Adjacent models that inform the mechanism but do not model the disease:**
  - *Vgll3* mouse work exists in the context of inflammation and autoimmunity rather than sarcoma (PubMed returns 31 records for `Vgll3 AND (mice OR mouse OR transgenic)`; 11 for `Vgll3 AND (skin OR autoimmunity OR fibro*) AND mice`). These establish that VGLL3 dosage drives inflammatory programmes in vivo, which is the step-5/6 inference in §6.1 — but they do not produce a myxoinflammatory sarcoma.
  - Functional VGLL3 biology has been done in **cancer cell lines**, not animals: VGLL3 "associates with TEAD4" and promotes proliferation (PMID 32385107); VGLL3 induces HMGA2 and cell motility (PMID 35366053); VGLL3 induces IL-1α secretion (PMID 34679187).
- **Organoids / iPSC models:** none reported.

### Phenotype recapitulation and limitations

Because no animal model exists, **phenotype recapitulation cannot be assessed**. The specific features that would need to be reproduced — alternating myxoid/fibrous nodules, pseudolipoblasts, virocyte-like giant cells, and the eosinophil-rich polymorphous infiltrate in an acral location — are, notably, among the hardest to model: the acral/distal tropism of MIFS is unexplained and has no proposed mouse correlate.

### Research applications currently possible

Limited to: (a) JU-PI for in vitro pharmacology and mechanism; (b) human tumour material for genomic, transcriptomic and methylation profiling; (c) heterologous cell-line systems for VGLL3/TEAD and BRAF-fusion biology. **Building a VGLL3-amplified or BRAF-fusion fibroblast-lineage mouse model is the clearest unmet resource need for this disease.**

### Model databases

MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC — **no MIFS entries**. Cellosaurus is the only model-resource database with a MIFS record (CVCL_WY82).

---

## Appendix A — Consolidated ontology term suggestions

| Domain | Term | ID | Verified source |
|---|---|---|---|
| Disease | Myxoinflammatory Fibroblastic Sarcoma | **NCIT:C49025** | NCIt EVS API |
| Disease | (no MONDO class — curation requested) | — | OLS4; dismech #19542 |
| Disease | Myxoinflammatory fibroblastic sarcoma | **SNOMED 703608004**, **1290902000** | OLS4 |
| Disease | UMLS/MedGen | **C1709103** | NCIt EVS / OLS4 |
| Morphology | ICD-O-3 | **8811/1** | NCIt EVS |
| Molecular | TGFBR3/OGA Fusion Gene | **NCIT:C175987** | OLS4 |
| Molecular | t(1;10)(p22;q24) | **NCIT:C175988** | OLS4 |
| Phenotype | Sarcoma | **HP:0100242** | OLS4 |
| Phenotype | Soft tissue sarcoma | **HP:0030448** | OLS4 |
| Phenotype | Fibrosarcoma | **HP:0100244** | OLS4 |
| Phenotype | Neoplasm of the skin | **HP:0008069** | OLS4 |
| Phenotype | Subcutaneous nodule | **HP:0001482** | OLS4 |
| Phenotype | Localized soft-tissue swelling on extremity | **HP:6000840** | OLS4 |
| Phenotype | Limitation of joint mobility | **HP:0001376** | OLS4 |
| Phenotype | Neoplasm of the lung (metastasis) | **HP:0100526** | OLS4 |
| Anatomy | manus (hand) | **UBERON:0002398** | OLS4 |
| Anatomy | pes (foot) | **UBERON:0002387** | OLS4 |
| Anatomy | hypodermis (subcutaneous tissue) | **UBERON:0002072** | OLS4 |
| Anatomy | superficial fascia | **UBERON:0011818** | OLS4 |
| Anatomy | tendon sheath | **UBERON:0000304** | OLS4 |
| Anatomy | lung | **UBERON:0002048** | OLS4 |
| Cell type | fibroblast (neoplastic cell) | **CL:0000057** | OLS4 |
| Cell type | macrophage | **CL:0000235** | OLS4 |
| Cell type | plasma cell | **CL:0000786** | OLS4 |
| Cell type | eosinophil | **CL:0000771** | OLS4 |
| Cell type | neutrophil | **CL:0000775** | OLS4 |
| Process | hippo signaling | **GO:0035329** | OLS4 |
| Process | MAPK cascade | **GO:0000165** | OLS4 |
| Process | inflammatory response | **GO:0006954** | OLS4 |
| Process | interleukin-1 alpha production | **GO:0032610** | OLS4 |
| Process | TGF-β receptor signaling pathway | **GO:0007179** | OLS4 |
| Intervention | Amputation | **NCIT:C15179** | OLS4 |
| Intervention | Radiation Therapy | **NCIT:C15313** | OLS4 |
| Intervention | Imatinib | **NCIT:C62035** | OLS4 |
| Chemical | imatinib | **CHEBI:45783** | OLS4 |
| Cell line | JU-PI | **CVCL_WY82** | Cellosaurus API |

---

## Appendix B — Explicit "no data" register

For knowledge-base completeness, these fields should be recorded as **absent**, not as unknown-pending-search:

OMIM entry · MeSH descriptor · dedicated Orphanet ORPHA code · MONDO class · germline causal gene · inheritance pattern, penetrance, expressivity, anticipation, carrier frequency, founder effect, consanguinity role · GWAS/susceptibility loci · protective factors (genetic or environmental) · gene–environment interaction data · infectious agent · serum/urine/enzyme biomarker · liquid biopsy application · proteomic, metabolomic, lipidomic data · single-cell and spatial transcriptomic data · CRISPR/RNAi screens · MIFS-specific prevalence figure · MIFS-specific 5-/10-year survival rate · MIFS-specific QoL instrument data · newborn/carrier/population screening programme · vaccine · gene, cell or RNA therapy · animal model (any species) · naturally occurring disease in animals (OMIA: zero results) · MIFS-specific interventional clinical trial.

---

## Appendix C — Key references with identifiers

**Defining descriptions**
- Meis-Kindblom JM, Kindblom LG. *Am J Surg Pathol* 1998;22(8):911–924. **PMID 9706971**. doi:10.1097/00000478-199808000-00001
- Montgomery EA et al. *Mod Pathol* 1998;11(4):384–391. **PMID 9578090**

**Large clinicopathologic series**
- Laskin WB, Fetsch JF, Miettinen M. *Am J Surg Pathol* 2014;38(1):1–12. **PMID 24121178**. doi:10.1097/PAS.0b013e31829f3d85
- Suster D, Michal M, Huang H, et al. *Mod Pathol* 2020;33:2520–2533. **PMID 32514165**. doi:10.1038/s41379-020-0580-6
- Lombardi R et al. *Int Orthop* 2013;37(12):2429–2436. **PMID 24158237**. doi:10.1007/s00264-013-2048-5
- Michal M et al. *Ann Diagn Pathol* 2015. **PMID 25886867** (high-grade MIFS, 23 cases)
- Weiss VL et al. *Pediatr Dev Pathol* 2013;16(6):425–431. **PMID 23919754** (paediatric)
- Kumar R et al. *J Comput Assist Tomogr* 2017;41(1):104–115. **PMID 27560024** (imaging, 29 patients)

**Molecular genetics**
- Hallor KH et al. *J Pathol* 2009;217(5):716–727. **PMID 19199331**. doi:10.1002/path.2513
- Antonescu CR et al. *Genes Chromosomes Cancer* 2011;50(10):757–764. **PMID 21717526**. doi:10.1002/gcc.20897
- Zreik RT et al. *Hum Pathol* 2016;53:14–24. **PMID 26980036**. doi:10.1016/j.humpath.2016.02.005
- Kao YC et al. *Am J Surg Pathol* 2017;41(11):1456–1465. **PMID 28692601**. doi:10.1097/PAS.0000000000000899
- Arbajian E et al. *Genes Chromosomes Cancer* 2020. **PMID 31898851**
- Klubíčková N et al. *Virchows Arch* 2022;481(4):613–620. **PMID 35776191**. doi:10.1007/s00428-022-03368-7
- Perret R et al. *Mod Pathol* 2022;35(10):1398–1404. **PMID 35546636**. doi:10.1038/s41379-022-01096-6
- Hirose T et al. *Genes Chromosomes Cancer* 2025. **PMID 39822017** (33 patients; VGLL3 84%, BRAF 33%, TGFBR3/MGEA5 32%)
- Yeung MCF et al. *Genes Chromosomes Cancer* 2026;65(5):e70144. **PMID 42192570**
- Zhu P et al. *Genes Chromosomes Cancer* 2026;65(8):e70158. **PMID 42543785** (methylation)

**Reviews and classification**
- Nishio J, Nakayama S, Aoki M. *Int J Mol Sci* 2024;25(2):1127. **PMID 38256198**. https://pmc.ncbi.nlm.nih.gov/articles/PMC10816835/
- Wu H et al. *Surg Pathol Clin* 2024;17(1):83–96. **PMID 38278610**. doi:10.1016/j.path.2023.07.003
- Lucas DR. *Arch Pathol Lab Med* 2017;141(11):1503–1507. **PMID 29072951**
- Ieremia E, Thway K. *Arch Pathol Lab Med* 2014;138(10):1406–1411. **PMID 25268202**. doi:10.5858/arpa.2013-0549-RS
- Boland JM, Folpe AL. *Adv Anat Pathol* 2017;24(5):268–277. **PMID 28375867**. doi:10.1097/PAP.0000000000000151
- Hornick JL, Bovee JVMG, Antonescu CR, et al. *Am J Surg Pathol* 2026;50(12):e48–e64. **PMID 42839882**. doi:10.1097/PAS.0000000000002624. https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349

**Mechanism (VGLL3 functional biology)**
- Hori N et al. *J Biol Chem* 2020;295(26):8798–8807. **PMID 32385107**. doi:10.1074/jbc.RA120.012781
- Takakura Y et al. *FASEB J* 2021;35(11):e21996. **PMID 34679187**. doi:10.1096/fj.202100679RR
- Hori N et al. *J Cell Mol Med* 2022;26(9):2686–2697. **PMID 35366053**. doi:10.1111/jcmm.17279

**Treatment and outcome**
- Tejwani A et al. *Cancer* 2010;116(24):5733–5739. **PMID 20737559**. doi:10.1002/cncr.25567
- Chapman TR et al. *J Hand Surg Am* 2024. **PMID 38934989**
- Sparkman BK et al. *J Investig Med High Impact Case Rep* 2023. **PMID 37840277**
- Ross JS et al. *Int J Cancer* 2016;138(4):881–890. **PMID 26314551**. doi:10.1002/ijc.29825
- Pulvers JN et al. *Pathology* 2022;54(4):486–488. **PMID 34711412** (PRAME)
- Cammareri C et al. *Virchows Arch* 2023;483(2):145–156. **PMID 37477762** (PRAME specificity)
- ClinicalTrials.gov **NCT02180867**

**Models, progression, miscellaneous**
- Fagerstedt KW et al. *Tumour Biol* 2018;40(5). **PMID 29788803**. doi:10.1177/1010428318777936 (JU-PI; Cellosaurus CVCL_WY82)
- Agaimy A et al. *Virchows Arch* 2022. **PMID 34389899** (SMARCA4-deficient transformation)
- Gandhi JS et al. *Int J Surg Pathol* 2025. **PMID 39763467** (ADAMTS12::TERT)
- Harnisch K et al. *Am J Dermatopathol* 2025;47(12):976–978. **PMID 40825193** (TRIM24::BRAF)
- Hallin M et al. **PMID 29977483** (post-renal-transplant case)
- Baelen J et al. *J Mol Diagn* 2024;26(5):374–386. **PMID 38395407** (optical genome mapping)
- Fetsch JF et al. *Hum Pathol* 2001;32(7):704–714. **PMID 11486169** (superficial acral fibromyxoma)
- Bhattacharya B et al. *Am J Surg Pathol* 2005;29(5):653–659. **PMID 15832090** (β-catenin)

**Sources:**
- [Recent Advances in the Diagnosis, Pathogenesis, and Management of Myxoinflammatory Fibroblastic Sarcoma (PMC10816835)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10816835/)
- [The 2026 WHO Classification of Tumors of Soft Tissue and Bone: 6th Edition (PMC13742349)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13742349)
- [NCI EVS REST — NCIT:C49025](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C49025)
- [EBI OLS4 ontology search](https://www.ebi.ac.uk/ols4/api/search?q=myxoinflammatory)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search)
- [NCBI E-utilities (PubMed, Gene, MeSH)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/)
- [Cellosaurus API — JU-PI / CVCL_WY82](https://api.cellosaurus.org/search/cell-line?q=JU-PI)
- [OMIA search (zero results for "myxoinflammatory")](https://omia.org/results/?search_type=simple&search=myxoinflammatory)
- [ClinicalTrials.gov API v2](https://clinicaltrials.gov/api/v2/studies?query.term=myxoinflammatory)
- [NLM Clinical Tables ICD-10-CM API](https://clinicaltables.nlm.nih.gov/api/icd10cm/v3/search?terms=C49)
- [monarch-initiative/dismech issue #19542 — no MONDO term](https://github.com/monarch-initiative/dismech/issues/19542)
- [Orphanet: Myxofibrosarcoma (ORPHA:79105 — distinct entity)](https://www.orpha.net/en/disease/detail/79105)
- [Modern Pathology — Suster et al. 2020](https://www.nature.com/articles/s41379-020-0580-6)
- [JBC — Hori et al., VGLL3/TEAD](https://www.jbc.org/article/S0021-9258(17)49374-4/fulltext)
- [PubMed — VGLL3 induces IL-1α secretion](https://pubmed.ncbi.nlm.nih.gov/34679187/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 88 |
| Resolved | 88 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 49 |
| Quoted claims found in source | 37 |
| Quoted claims **not** found in source | 12 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 88 |
| On topic | 36 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

10 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:9706971` *(abstract only)*: "long asymptomatic histories"
  - Text part not found as substring: 'long asymptomatic histories' (note: only abstract available for PMID:9706971, full text may contain this excerpt)
- `PMID:38256198`: "Occurs in 22–67% of cases, often repeatedly and necessitating amputation"
  - closest text in source: "Local recurrences occur in 22–67% of cases [ 1 , 2 , 9 , 11 ], often repeatedly and necessitating amputation"
- `PMID:38256198`: "Extensive tendon sheath involvement common"
  - closest text in source: "reported that extensive involvement adjacent to the tendon sheath was a common feature [ 18 ]"
- `PMID:28692601` *(abstract only)*: "VGLL3 amplification was also detected by fluorescence in situ hybridization in 4/6 (67%) BRAF-rearranged MIFS"
  - closest text in source: "Interestingly, VGLL3 amplification, a recurrent genetic abnormality coexisting with t(1;10) in some MIFS, was also detected by fluorescence in situ hybridization in 4/6 (67%) BRAF-rearranged MIFS, but not in the BRAF-amplified case"
- `PMID:31898851` *(abstract only)*: "a breakpoint in or near TGFBR3 found in 4 of these tumors"
  - closest text in source: "The most common genomic rearrangements were breakpoints in or around the OGA, NPM3, and FGF8 genes in chromosome band 10q24, and loss of 1p11-p21 and 10q26-qter (all simultaneously present in 6/7 MIFS); a breakpoint in or near TGFBR3 in chromosome 1 was found in four of these tumors"
- `PMID:19199331` *(abstract only)*: "Ring chromosomes contained a commonly amplified 1.44Mb region (3p11-12)"
  - closest text in source: "The ring chromosomes contained a commonly amplified 1.44 Mb region in 3p11-12, which was associated with increased expression of VGLL3 and CHMP2B"
- `PMID:21717526` *(abstract only)*: "the consistent involvement of TGFBR3, but lack of fusion transcripts, suggest that regulatory sequences in TGFBR3 are crucial for malignant transformation"
  - closest text in source: "Fluorescence in situ hybridization (FISH) analysis for rearrangements of TGFBR3 on 1p22 and of MGEA5 on 10q24 was performed in all cases, whereas the status of VGLL3 gene amplification on 3p12.1 was investigated in 12 cases"
- `PMID:35776191` *(abstract only)*: "deregulation of MEK/ERK pathway in the pathogenesis of MIFS"
  - closest text in source: "Our results broaden the molecular genetic spectrum of MIFS and point toward the importance of the VGLL3-TEAD interaction, as well as the deregulation of the MEK/ERK pathway in the pathogenesis of MIFS, and may represent a potential target for therapy of recurrent or advanced disease."
- `PMID:21717526` *(abstract only)*: "Detection of TGFBR3 and/or OGA rearrangements caused by FISH can serve to distinguish MIFS from myxofibrosarcoma"
  - closest text in source: "FISH analysis for TGFBR3 and MGEA5 rearrangements can be applied as a reliable diagnostic molecular test when confronted with limited material or a challenging diagnosis."
- `PMID:26980036` *(abstract only)*: "Detection of TGFBR3 and/or OGA rearrangements caused by FISH can serve to distinguish MIFS from myxofibrosarcoma"
  - closest text in source: "TGFBR3 and MGEA5 rearrangements have also been reported in hemosiderotic fibrolipomatous tumor (HFLT), in pleomorphic hyalinizing angiectatic tumor (PHAT), and in rare tumors allegedly showing features of both HFLT and MIFS (hybrid HFLT-MIFS)"
- `PMID:20737559` *(abstract only)*: "RT in combination with surgery is associated with a lower risk of local recurrence"
  - closest text in source: "CONCLUSIONS: Data were consistent with local control of distal extremity sarcomas with resection and RT, suggesting that limb-sparing surgery with this treatment combination is an appropriate option in the limb-sparing control of patients with AMFS, even those with positive surgical margins."
- `PMID:9578090` *(abstract only)*: "Follow-up is strongly advised"
  - Text part not found as substring: 'Follow-up is strongly advised' (note: only abstract available for PMID:9578090, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:34711412`: "progressed to multi-site metastatic disease despite adjuvant therapy"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 30 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 6 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0100526` (2 mentions) - the report calls it "Neoplasm of the lung (metastasis)"; HP calls it **Neoplasm of the lung**
- `GO:0007179` (3 mentions) - the report calls it "TGF-β receptor signaling pathway"; GO calls it **transforming growth factor beta receptor signaling pathway**, and lists "TGF-beta receptor signaling pathway" among its other names
- `CL:0000057` (3 mentions) - the report calls it "fibroblast (neoplastic cell)"; CL calls it **fibroblast**
- `UBERON:0002398` (2 mentions) - the report calls it "manus (hand)"; UBERON calls it **manus**
- `UBERON:0002387` (2 mentions) - the report calls it "pes (foot)"; UBERON calls it **pes**, and lists "foot" among its other names
- `UBERON:0002072` (2 mentions) - the report calls it "hypodermis (subcutaneous tissue)"; UBERON calls it **hypodermis**, and lists "subcutaneous tissue" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

31 of 32 terms resolved to a current term; the rest could not be looked up either way.
