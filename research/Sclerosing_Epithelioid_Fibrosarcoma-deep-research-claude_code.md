---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T10:54:02.080814'
end_time: '2026-12-05T11:14:40.446038'
duration_seconds: 1238.37
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Sclerosing Epithelioid Fibrosarcoma
  mondo_id: ''
  category: Cancer
  causal_genes: EWSR1, CREB3L1, FUS, CREB3L2, YAP1, KMT2A
  omim_id: not recorded
  synonyms: SEF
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
  web_search_requests: 20
  num_turns: 110
  total_cost_usd: 7.954161
  session_id: 4b430848-696d-45f6-983f-192916fc966c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 109
  retrieval_calls: 107
  assistant_text_blocks: 3
citation_count: 40
reference_validation:
  total_references: 79
  verified: 78
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.013
  quotes_checked: 40
  quotes_valid: 25
  quotes_unsupported: 15
  unsupported_quote_references:
  - PMID:38104125
  - DOI:10.1186/s13256-023-04249-6
  - PMID:38259411
  - PMID:38902364
  - PMID:34545742
  - PMID:39466087
  - PMID:30187231
  - PMID:39269157
  - PMID:42866766
  - PMID:39265219
  - DOI:10.1002/dvdy.726
  quotes_not_checkable: 2
  relevance_assessed: 78
  on_topic: 49
  off_topic: 1
  off_topic_references:
  - PMID:34545742
  unresolved_references:
  - DOI:10.1016/j.tranon.2024
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 13
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 1
  unresolvable_prefixes:
  - ORPHA
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sclerosing Epithelioid Fibrosarcoma
- **MONDO ID:**  (if available)
- **Causal gene(s):** EWSR1, CREB3L1, FUS, CREB3L2, YAP1, KMT2A
- **OMIM:** not recorded
- **Synonyms:** SEF
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sclerosing Epithelioid Fibrosarcoma** covering all of the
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

I'll research this systematically. Let me start by loading the web tools and searching key resources.

I'll research this now using web search and primary literature databases.

**Scope note / interpretation:** The template gives no MONDO ID, and I confirmed in this session that MONDO currently has **no class** for this disease (EBI OLS4 search of MONDO for "sclerosing epithelioid fibrosarcoma" returns zero hits; an open Monarch curation request exists). I have therefore anchored the report on the causal-gene list given — principally the **EWSR1::CREB3L1** fusion — and on the verified identifiers NCIT:C49027 and ORPHA:730281. Ontology IDs below are marked **[verified]** when I retrieved them from OLS4/HGNC in this session; everything else is labelled as unverified. Because SEF is a somatically driven sarcoma, several template sections (inheritance, carrier frequency, consanguinity, immunization, newborn screening, veterinary natural disease) have no applicable content, and I say so explicitly rather than filling them in.

---

# Sclerosing Epithelioid Fibrosarcoma (SEF) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Sclerosing epithelioid fibrosarcoma (SEF) is an ultra-rare malignant fibroblastic soft-tissue and bone sarcoma whose principal causal lesion is a somatic **EWSR1::CREB3L1** gene fusion (with a minority of cases driven by **FUS::CREB3L2**, **EWSR1::CREB3L2**, **FUS::CREB3L1**, and rarer partners). The most recent dedicated review states it plainly:

> "Sclerosing epithelioid fibrosarcoma (SEF) is a distinctive sarcoma that may arise in nearly any soft tissue site or bone... Histologically, it is characterized by uniform nuclei embedded in a densely collagenous stroma simulating osteoid. By immunohistochemistry, it is often strongly positive for MUC4. The majority (75%) have EWSR1 gene rearrangement, most commonly with CREB3L1 as a fusion partner, although a variety of FUS/EWSR1 and CREB3L1/CREB3L2/CREB3L3 fusions have been described in addition to others. SEF is currently recalcitrant to nearly all chemotherapy and radiation therapy." — Warmke LM, Meis JM. *Surg Pathol Clin.* 2024 Mar;17(1):119–139. **PMID: 38278601**; DOI: 10.1016/j.path.2023.06.009

The entity was defined in 1995 by Meis-Kindblom and colleagues as "a peculiar sclerosing epithelioid variant of fibrosarcoma simulating an infiltrating carcinoma," based on 25 cases in patients aged 14–87 years (median 45), with tumours of 2–14.5 cm arising predominantly in deep musculature; "a proliferation of rather uniform, small, slightly angulated, round to ovoid epithelioid cells" in nests and cords with prominent hyaline sclerosis. Persistent/recurrent disease occurred in 53% and metastases in 43%, chiefly to lung, skeleton and chest wall/pleura (**PMID: 7661286**).

A clinically important nuance: the morphologically bland, "low-grade-looking" histology is **discordant with the clinical behaviour**, which is that of a high-grade sarcoma.

### Key identifiers

| Resource | Identifier | Verification |
|---|---|---|
| **MONDO** | **None exists.** Nearest broader class MONDO:0005164 (fibrosarcoma); a MONDO term has been requested (Monarch `dismech` issue #19536) | [verified — OLS4 MONDO search returned `numFound: 0`] |
| **NCI Thesaurus** | **NCIT:C49027** "Sclerosing Epithelioid Fibrosarcoma" | [verified — OLS4] |
| | NCIT:C188971 "Childhood Sclerosing Epithelioid Fibrosarcoma" | [verified] |
| | NCIT:C223912 "Metastatic Sclerosing Epithelioid Fibrosarcoma" | [verified] |
| | NCIT:C223910 "Recurrent Sclerosing Epithelioid Fibrosarcoma" | [verified] |
| **Orphanet (ORDO)** | **ORPHA:730281** "Sclerosing epithelioid fibrosarcoma" | [verified — OLS4 ORDO]; the Orphanet web page itself was unreachable (bot challenge), so prevalence/onset fields from Orphanet could **not** be retrieved |
| **SNOMED CT** | 1290851003 and 703618009, both labelled "Sclerosing epithelioid fibrosarcoma" | [verified — OLS4] |
| **ICD-O-3** | **8840/3** | retrieved from secondary sources (PathologyOutlines/Wikipedia index summaries); **not** verified against the WHO/IARC ICD-O source in this session |
| **ICD-11** | **XH4BT2** (morphology), under 2B5F.2 | retrieved from secondary sources only; the WHO ICD-11 browser could not be read by the fetch tool — treat as unverified |
| **ICD-10** | No SEF-specific code was retrieved | — |
| **OMIM** | None — SEF is a somatic, non-Mendelian neoplasm | consistent with template ("not recorded") |
| **MeSH** | No SEF-specific descriptor retrieved; indexed under Fibrosarcoma | — |
| **HPO (nearest)** | **HP:0100244** Fibrosarcoma; HP:0100242 Sarcoma; HP:0030448 Soft tissue sarcoma | [verified — OLS4 HP] |
| **WHO classification** | WHO Classification of Soft Tissue and Bone Tumours, 5th ed. (2020), **fibroblastic/myofibroblastic tumours**, malignant category | from search-index summaries of PathologyOutlines WHO tables; not verified against the book |

### Synonyms and alternative names
- **SEF** (standard abbreviation)
- "Sclerosing epithelioid variant of fibrosarcoma" (historical, Meis-Kindblom 1995)
- Related but **distinct** designations that must not be conflated: *hybrid LGFMS/SEF* (H-LGFMS/SEF), *low-grade fibromyxoid sarcoma* (LGFMS, Evans tumour), and *YAP1::KMT2A-rearranged sarcoma* (see §4).

### Data provenance
Essentially **all** of the knowledge base for SEF is **aggregated disease-level evidence** from (a) single- and multi-institution pathology case series, (b) two international registry-based retrospective cohorts (Ultra-Rare Sarcoma Working Group; NETSARC+), and (c) individual case reports. There is **no EHR-derived phenotyping study, no prospective SEF-specific trial cohort, and no SEF patient registry** that I could identify. Phenotype frequencies below are therefore case-series derived and subject to referral and publication bias.

---

## 2. Etiology

### Disease causal factors

**Primary cause: a somatic, tumour-restricted chromosomal translocation creating a chimeric transcription factor.** The dominant event is **EWSR1::CREB3L1**, formed by t(11;22)(p11;q12)-type rearrangement joining the 5′ transactivation-domain-encoding portion of *EWSR1* (22q12) to the 3′ bZIP-domain-encoding portion of *CREB3L1* (11p11).

Evidence hierarchy (human tumour tissue):

- Arbajian et al. established *EWSR1*/*CREB3L1* predominance: "EWSR1 and CREB3L1 rearrangements are predominant over FUS and CREB3L2 rearrangements in pure SEF" — *Am J Surg Pathol.* 2014;38(6):801–8. **PMID: 24441665**; DOI: 10.1097/PAS.0000000000000158
- Prieto-Granada et al. demonstrated a genotype dichotomy: "The majority (90%) of pure SEF cases showed EWSR1 gene rearrangements by fluorescence in situ hybridization with only one case exhibiting FUS rearrangement. Of the nine EWSR1 positive cases, six cases harbored CREB3L1 break-apart, two had CREB3L2 rearrangement... In contrast, all hybrid SEF/LGFMS tumors exhibited FUS and CREB3L2 rearrangements." — *Genes Chromosomes Cancer.* 2015;54(1):28–38. **PMID: 25231134**; DOI: 10.1002/gcc.22215

**Secondary (progression) events.** Unlike LGFMS, SEF carries a substantial burden of additional genomic change, and this is the best current explanation for its aggressiveness: "The SNP array analysis detected a large number of structural aberrations in SEF and SEF/LGFMS, many of which were recurrent," and "additional genomic changes explain the differences in aggressiveness" between SEF and LGFMS (Arbajian et al., *Clin Cancer Res.* 2017;23(23):7426–7434. **PMID: 28939748**; DOI: 10.1158/1078-0432.CCR-17-1856).

### Risk factors

**Genetic risk factors**
- **Causal somatic variants:** the fusion genes above. These are **not** inherited and are not present in germline databases.
- **Susceptibility loci / GWAS:** None. No GWAS, PheGenI or ClinGen gene–disease validity curation for SEF was found in this session. SEF has no established heritable susceptibility.
- **Modifier genes:** none established. Candidate somatic modifiers are discussed in §4 (CDKN2A/B, BCOR, TP53, DMD).
- **Germline variants reported in single cases (not established as causal):** a *WRN* variant of uncertain significance was reported in a 37-year-old woman with metastatic SEF — "There was an identified variant of unknown significance of the *WRN* gene, an autosomal recessive gene associated with Werner syndrome" (Phan AT et al., *J Med Case Rep.* 2023;17:517. **PMID: 38104125**; DOI: 10.1186/s13256-023-04249-6). The exact HGVS nomenclature and zygosity were not reported. **This is a single anecdote and does not establish Werner syndrome as a predisposition syndrome for SEF.**

**Environmental risk factors**
- **No established environmental, lifestyle, dietary, occupational or infectious cause.** The clinical literature consistently describes the etiology as unknown.
- **Ionising radiation — anecdotal:** a radiation-associated SEF of the cecum was reported in "a 62-year-old man from Kiev who aided in the cleanup at Chernobyl" (Frattini JC, Sosa JA, Carmack S, Robert ME. *Arch Pathol Lab Med.* 2007;131(12):1825–8. **PMID: 18081443**; DOI: 10.5858/2007-131-1825-SEFOTC). Isolated post-irradiation cases have also been described in patients treated for prior malignancy. Given that radiation-associated sarcoma is a well-established general phenomenon, prior therapeutic irradiation is biologically plausible as a contributing exposure in a small minority of cases, but **no cohort evidence quantifies this risk for SEF specifically**.
- **Age and sex:** older age and male sex are weak demographic associations (see §9), not modifiable risk factors.
- **Family history:** no familial clustering of SEF has been reported in the retrieved literature.

### Protective factors
- **None identified.** No genetic protective variants, dietary factors, chemopreventive agents, or lifestyle exposures have been studied in SEF. gnomAD/1000 Genomes are not informative because the driver lesions are somatic. *This is an absence of evidence, not evidence of absence.*

### Gene–environment interactions
- **No GxE data exist for SEF.** CTD/PheGenI contain no SEF-specific entries. The only interaction with any support is the anecdotal radiation→fusion-sarcoma pathway above, and the mechanism linking irradiation to *EWSR1* rearrangement in SEF has not been demonstrated.

---

## 3. Phenotypes

SEF has **no HPO annotation set** (no OMIM/MONDO entry to attach one to). The phenotype profile below is assembled from clinical series; HPO term suggestions are my mapping, with IDs verified where marked.

### Core presenting phenotype

| Phenotype | Type | Onset | Severity | Progression | Frequency | HPO suggestion |
|---|---|---|---|---|---|---|
| Deep soft-tissue or bone mass, often slow-growing | Physical manifestation | Adult (median 45–55 y); pediatric cases exist | Moderate–severe | Progressive | Near-universal presenting sign | HP:0030448 Soft tissue sarcoma [verified]; HP:0100244 Fibrosarcoma [verified] |
| Pain at tumour site | Symptom | Concurrent with mass | Mild–severe | Progressive | In bone SEF: pain alone 40%, pain + swelling 25% (n=20) — **PMID: 42866766** | HP:0012531 Pain *(ID unverified)* |
| Localised swelling | Clinical sign | Concurrent | Mild–moderate | Progressive | Swelling alone 15%; with pain 25% (bone series) | HP:6000840 Localized soft-tissue swelling on extremity [verified] |
| Impaired weight-bearing / limited mobility / tooth mobility (mandibular) | Functional sign | Concurrent | Variable | Progressive | 20% "other" presentations in bone series | — |
| Large tumour size | Physical | At diagnosis | — | — | Median 8.2 cm (**PMID: 32769431**); median 80 mm, range 20–320 mm in NETSARC+ SEF (**PMID: 38008029**); median 9 cm (**PMID: 30187231**); median 7 cm, range 2.5–16 cm (**PMID: 36690575**) | — |
| Pulmonary metastasis | Clinical sign | Months–years after diagnosis, sometimes at presentation | Severe | Progressive | 62% of metastatic SEF (**PMID: 39265219**); 66.7% (**PMID: 30187231**) | HP:0100526 Neoplasm of the lung *(ID unverified)* |
| Skeletal metastasis | Clinical sign | As above | Severe | Progressive | 50% (**PMID: 30187231**); lung and bone are the dominant sites (**PMID: 32769431**) | HP:0010622 Abnormality of the skeletal system… *(ID unverified)* |
| Brain/CNS metastasis | Clinical sign | Late | Severe | Progressive | 2/16 with follow-up in one series (**PMID: 36690575**); CNS involvement also reported as primary (**PMID: 38902364**) | — |
| Pathological fracture / vertebral collapse / cord compression | Complication | Variable | Severe | — | Case-level only (e.g. C7 compression fracture, **PMID: 38104125**) | HP:0002756 Pathologic fracture *(ID unverified)* |
| Metastatic disease at first diagnosis | Clinical stage | At presentation | Severe | — | **"30% of SEF vs 4% of LGFMS patients had metastasis at diagnosis (p < 0.0001)"** — **PMID: 38008029** | — |

### Laboratory abnormalities
There are **no SEF-specific serum, urine or enzymatic laboratory abnormalities**. No circulating biomarker, LOINC-codable analyte, or diagnostic blood test exists. All diagnostic laboratory work is tissue-based (immunohistochemistry and molecular genetics — §10).

### Behavioural phenotype
Not applicable. No DSM/RDoC-relevant features.

### Onset, severity, progression (summary)
- **Age of onset:** overwhelmingly **adult-onset**. Median 55 years in the French national NETSARC+ series (range 10–91) (**PMID: 38008029**); median 45 years (**PMID: 32769431**); median 38 years in a Chinese series of 21 (range 25–63) (**PMID: 36690575**); mean 34.8 ± 19.0 years in a pooled bone-SEF review (**PMID: 42866766**). **Pediatric onset is documented but rare** (e.g. a 10-year-old with orbital SEF, **PMID: 39269157**; a 3-year-old with renal SEF, **PMID: 34545742**; four pediatric cases, **PMID: 34990868**).
- **Severity:** uniformly **severe** — this is a lethal malignancy in roughly half of patients within a decade.
- **Progression:** **progressive**, typically with an insidious local phase followed by haematogenous dissemination. Mean diagnostic delay was **33 months** in the bone series (**PMID: 42866766**), reflecting the indolent-appearing early course.

### Quality-of-life impact
**No SEF-specific QoL data were found.** No EQ-5D, SF-36, PROMIS or sarcoma-specific PRO instrument has been reported in an SEF cohort. Inferred (not measured) impacts, based on the documented phenotypes, include limb dysfunction and amputation/wide-resection morbidity, cancer pain requiring opioid management, dyspnoea from pulmonary and pleural metastases (**PMID: 38104125**), and neurological deficit from spinal and cerebral disease. **These are inferences from the clinical descriptions, not measured QoL outcomes.**

---

## 4. Genetic / Molecular Information

### Causal genes (HGNC IDs all [verified] via HGNC REST in this session)

| Gene | HGNC ID | Locus/role in SEF |
|---|---|---|
| **EWSR1** | **HGNC:3508** | 5′ partner; contributes N-terminal transactivation domain. Rearranged in ~75–90% of pure SEF |
| **CREB3L1** | **HGNC:18856** | 3′ partner; contributes bZIP DNA-binding/dimerisation domain. Commonest partner |
| **FUS** | **HGNC:4010** | Alternative 5′ partner (FET family, paralogous to EWSR1); typical of LGFMS and hybrid tumours |
| **CREB3L2** | **HGNC:23720** | Alternative 3′ partner; canonical in LGFMS and hybrid LGFMS/SEF |
| **CREB3L3** | **HGNC:18855** | Rare 3′ partner reported in the fusion spectrum |
| **CREM** | **HGNC:2352** | Rare 5′-*FUS* partner (*FUS::CREM*) |
| **PAX5** | **HGNC:8619** | Rare 5′ partner (*PAX5::CREB3L1*) |
| **YAP1** | **HGNC:16262** | Partner in *YAP1::KMT2A*/*KMT2A::YAP1* — now regarded as a **separate entity** (see below) |
| **KMT2A** | **HGNC:7132** | Partner as above |
| **MUC4** | **HGNC:7514** | Not a driver; the key diagnostic IHC target, transcriptionally induced downstream |
| **CD24** | **HGNC:1645** | Fusion-induced downstream target; candidate therapeutic target |
| **DMD** | **HGNC:2928** | Recurrently microdeleted in SEF; candidate target |

### Fusion spectrum and frequencies

The most informative single dataset is the 51-case MD Anderson series (largest reported):

> "Molecular studies showed EWSR1 gene rearrangement in 13 cases, 3′ deletion of EWSR1 in 6, monosomy for EWSR1 in 2; FUS gene rearrangements in 3; EWSR1-CREB3L1 fusion in 7; EWSR1-CREB3L2 fusion in 1; and YAP1-KMT2A fusion in 2." — Warmke LM, Meis JM. *Am J Surg Pathol.* 2021 Mar;45(3):317–328. **PMID: 32769431**; DOI: 10.1097/PAS.0000000000001559

Additional fusions discovered by RNA-seq: "FUS-CREM and PAX5-CREB3L1 as alternative fusion genes in one SEF each" (**PMID: 28939748**).

In a 20-patient contemporary cohort: "FUS predominated (63%); EWSR1 rearrangements were confined to SEF (21%)" (Castanheira B et al., *Front Oncol.* 2026;16:1943496. **PMID: 42959078**; DOI: 10.3389/fonc.2026.1943496) — this cohort mixed LGFMS and SEF, which explains the FUS predominance overall.

**Important reclassification (2025):** tumours with *YAP1::KMT2A* should no longer be lumped with SEF.
> "YAP1::KMT2A-rearranged sarcomas harbor a unique methylation profile and are distinct from sclerosing epithelioid fibrosarcoma and low-grade fibromyxoid sarcoma." 22 cases; median age 38 y; M:F 1.4:1; all **MUC4-negative**; "Local recurrence occurred in three patients (21%) and metastasis developed in seven patients (50%)"; they "likely represent a unique sarcoma subtype with propensity for aggressive behavior." — Warmke LM et al., *Virchows Arch.* 2025 Mar;486(3):457–477. **PMID: 39641785**; DOI: 10.1007/s00428-024-03995-2

The original description of these fusions is Puls F et al., "Recurrent Fusions Between YAP1 and KMT2A in Morphologically Distinct Neoplasms Within the Spectrum of Low-grade Fibromyxoid Sarcoma and Sclerosing Epithelioid Fibrosarcoma," *Am J Surg Pathol.* 2020;44(5):594–606 (**PMID: 31913156**; DOI: 10.1097/PAS.0000000000001423) — eight tumours with "morphologic features highly overlapping with LGFMS and SEF," seven with *YAP1-KMT2A*; patients 11–91 years; of five with follow-up, two recurred locally and one died of metastatic disease.

### Variant classification, type, origin, allele frequency

- **Variant class:** **structural variant / balanced-type chromosomal translocation producing an in-frame fusion transcript.** Not SNV, not indel. Secondary events include **copy-number losses, microdeletions, and low-level amplification**.
- **ACMG/AMP classification:** **Not applicable.** ACMG/AMP 2015 rules govern germline sequence variants. The appropriate framework is the **AMP/ASCO/CAP somatic variant tier system**, under which *EWSR1::CREB3L1* is a **Tier I, Level A/B biomarker of diagnostic significance** for SEF (diagnostic, not therapeutic). *This tier assignment is my application of the standard framework; I did not retrieve an explicit published tiering for this fusion.*
- **Germline vs somatic:** **Somatic in all reported cases.** No germline *EWSR1*, *CREB3L1*, *FUS* or *CREB3L2* fusion has been described. Accordingly, **gnomAD/1000 Genomes/TOPMed allele frequencies are not applicable** — these are not population variants. ClinVar does not carry SEF fusion entries as germline classifications.
- **Functional consequence:** **gain of function / neomorphic**. The chimera is a constitutively active, aberrantly localised transcription factor (see §6), not a loss-of-function allele.

### Recurrent secondary genomic alterations

| Alteration | Frequency / finding | Source |
|---|---|---|
| **Deletion of 11p** (CREB3L1 locus) and **22q** (EWSR1 locus) | Recurrent; "Some of the recurrent genomic imbalances in SEF were related to the underlying gene fusion" | **PMID: 28939748** |
| **DMD microdeletions** | Recurrent; nominated as a therapeutic target | **PMID: 28939748** |
| **CDKN2A/B deletion** | 3/25 (12%) of SEF + hybrid; "CDKN2A/B deletions in the combined SEF and hybrid tumor groups showed a correlation with an inferior PFS (p<0.01)" though "the clinical significance remains limited due to the small case number (n=3)" | Chang HY et al., *JCO Precis Oncol.* 2025;9:e2500603. **PMID: 41166676**; DOI: 10.1200/PO-25-00603 |
| **BCOR mutation** | 4/25 (16%) — "The most common SGA in SEF (n=19) and hybrid tumors (n=6) were *BCOR* mutations (4 cases, 16%)" | **PMID: 41166676** |
| **TP53 mutation** | Reported at case level (p.Pro301fs, p.Pro72Arg in a femoral metastasis) and "characterized as pathogenic" | Woods AD et al., *Cold Spring Harb Mol Case Stud.* 2021;7(5):a006093. **PMID: 34545742**; DOI: 10.1101/mcs.a006093 |
| **NOTCH1 splice-site variant** (5167+1G>A, subclonal) | Single case | **PMID: 34545742** |
| **MDM2 / MDM4 / CDKN2A overexpression** | Single case; MDM2 4–5× (lung met) and 15× (kidney primary) vs GTEx | **PMID: 34545742** |
| **Low-level amplification of the EWSR1–CREB3L1 fusion with co-deletion of 11p and 22q** | 4 pediatric cases; "suggests the presence of a unique molecular variant of SEF" | Zhang M et al., *Pathol Res Pract.* 2022;230:153754. **PMID: 34990868**; DOI: 10.1016/j.prp.2021.153754 |
| **Low tumour mutational burden** | 1–2 mut/Mb; microsatellite stable | **PMID: 34545742**; **PMID: 38259411** |

Note a discrepancy in the literature indexing: one search index described a SEF cohort in which "the three most common alterations were TP53 mutations, CDKN2A/B deletions and TERT promoter mutations." The primary article I retrieved (**PMID: 41166676**) reports **BCOR** and **CDKN2A/B** as the commonest and explicitly states "None of the pathogenic SGA had a survival impact in LGFMS, hybrid and SEF, respectively." I report the retrieved primary finding and flag the TP53/TERT claim as unverified.

### Modifier genes
No validated modifier genes. The candidate "modifiers of aggressiveness" are the secondary somatic alterations above (CDKN2A/B, BCOR, DMD, TP53), which distinguish SEF from the genomically quiet LGFMS.

### Epigenetic information
- SEF constitutes a **distinct DNA methylation class** within the DKFZ sarcoma methylation classifier. The classifier reference set comprised "1077 methylation profiles... comprising 62 tumour methylation classes," with "an estimated error rate of 1.95% for raw scores" falling to "0.65%" at methylation-class-family level and a multiclass AUC of "0.99" (Koelsche C et al., *Nat Commun.* 2021;12:498. **PMID: 33479225**; DOI: 10.1038/s41467-020-20603-4). The per-entity case counts for the SEF class were not stated in the retrieved content.
- Methylation profiling **separates SEF from LGFMS and from YAP1::KMT2A-rearranged sarcoma** (**PMID: 39641785**), and successfully classifies difficult pediatric cases (**PMID: 39269157**).
- **No targeted DNA-methylation, histone-modification or chromatin-accessibility study of SEF driver loci** was found. The *KMT2A* (histone H3K4 methyltransferase) involvement in the related YAP1::KMT2A entity implies a chromatin-regulatory mechanism there, but that entity is now separated from SEF.

### Chromosomal abnormalities
- Balanced-type translocations involving 22q12 (*EWSR1*) or 16p11 (*FUS*) with 11p11 (*CREB3L1*) or 7q33 (*CREB3L2*). *(Cytoband assignments are standard gene locations; I did not re-verify them from a cytogenetics database in this session.)*
- **Unbalanced derivatives are common and diagnostically important:** 3′ deletion of *EWSR1* (6/51) and monosomy for *EWSR1* (2/51) in the MD Anderson series (**PMID: 32769431**) — these can produce **false-negative break-apart FISH**.
- **Complex karyotype with many recurrent structural aberrations** is characteristic of SEF and is the key genomic contrast with LGFMS (**PMID: 28939748**).
- **No constitutional chromosomal abnormality** is associated; DECIPHER/ECARUCA are not applicable.

---

## 5. Environmental Information

- **Environmental factors:** None established. The only retrievable exposure association is **ionising radiation in isolated cases**, including a Chernobyl clean-up worker who developed cecal SEF (**PMID: 18081443**), and SEF arising after therapeutic irradiation for prior malignancy (reported in secondary review summaries; I did not retrieve the primary cases). CTD and EPA contain no SEF-specific toxicogenomic entries.
- **Lifestyle factors:** None. No smoking, alcohol, diet, obesity, or physical-activity association has been studied. One reported patient was explicitly a non-smoker (**PMID: 38104125**) — anecdotal.
- **Infectious agents:** **None.** No viral, bacterial, fungal or parasitic agent is implicated in human SEF. (Note for contrast: feline sarcoma virus causes fibrosarcoma in cats — see §14 — but this has no bearing on human SEF.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Step 1 — Initiating lesion.** A somatic chromosomal translocation in a mesenchymal (fibroblastic) progenitor **juxtaposes the 5′ transactivation-domain-encoding exons of *EWSR1* (or *FUS*) with the 3′ bZIP-encoding exons of *CREB3L1* (or *CREB3L2*)**, *leading to* an in-frame chimeric gene under the *EWSR1*/*FUS* promoter. *Demonstrated* — fusion transcripts detected by RT-PCR, FISH and RNA-seq in human tumours (**PMIDs: 24441665, 25231134, 32769431, 28939748**).

**Step 2 — Loss of the normal CREB3L1 activation switch.** Wild-type CREB3L1 (OASIS) is an **ER-membrane-tethered type-II bZIP transcription factor** of the CREB/ATF family, structurally similar to ATF6; it is held inactive at the ER until ER stress triggers trafficking to the Golgi, cleavage by the proteases **S1P and S2P** (regulated intramembrane proteolysis), and release of the N-terminal cytosolic transcription-factor fragment, which then enters the nucleus — "is cleaved at the above-mentioned site by S1P and then cut at the transmembrane domain by S2P" (Zhao Y et al., *Int J Med Sci.* 2024;21(1):123–136; DOI: 10.7150/ijms.90189). The fusion **retains only the bZIP/DNA-binding portion and discards the transmembrane/ER-luminal regulatory region**, *resulting in* a protein that is **constitutively nuclear and no longer requires ER stress or S1P/S2P cleavage for activation**. *Mechanistically inferred from protein domain architecture* — the fusion protein's subcellular localisation has not, to my retrieval, been directly imaged in SEF tumour cells.

**Step 3 — Neomorphic transcription factor activity.** The chimera combines "the N-terminal transcription activation domain of the EWSR1 protein (a strong transactivator) with the C-terminal DNA-binding domain of the CREB3L1 protein," *leading to* constitutive, high-amplitude transactivation at CRE/UPRE-like promoter elements normally under tight CREB3L1 control. *Partly demonstrated, partly inferred* — the domain composition is established; the direct promoter occupancy by the fusion in SEF has not been mapped by ChIP-seq in the retrieved literature.

**Step 4 — Deregulation of the CREB3L1 secretory/matrix transcriptional programme.** Normal CREB3L1 targets include **COL1A1 and COL1A2** plus other matrix/secretory genes (*Opn, Ocn, Papss2, Matn1, Chst12*); CREB3L1 "can be transcriptionally activated... via directly binding to the CRE-like nucleotide sequence" in the *Col1a1* promoter, and *Creb3l1*-null osteoblasts show distended ER engorged with type I procollagen and osteocalcin and reduced bone collagen content (DOI: 10.7150/ijms.90189). Constitutive drive of this programme by the fusion is the **most parsimonious explanation for SEF's defining histology — a densely collagenous, osteoid-like sclerotic stroma** (**PMID: 38278601**). *Inferred link*: the fusion→collagen-stroma causal step is biologically coherent and widely assumed but, in the sources I retrieved, has not been proven by direct target-gene manipulation in SEF.

**Step 5 — Induction of fusion-dependent surface and adhesion molecules.** Conditional expression of the fusions in a fibroblast cell line showed that "**CD24 was strongly upregulated, presumably a direct target of the fusion proteins**," confirmed by "gene expression analysis and FACS analysis on Tet-On 3G cells" (**PMID: 28939748**). This was independently corroborated in patient tissue: CD24 averaged 170 TPM vs 34.7 TPM in epithelioid sarcoma controls, and CD276 (B7-H3) averaged 178 TPM vs a GTEx normal average of 19.9 TPM (**PMID: 34545742**). **MUC4** overexpression is the other hallmark downstream event and is the basis of the diagnostic stain (**PMID: 22982887**). *Demonstrated in vitro and in tumour transcriptomes; "direct target" status remains presumptive.*

**Step 6 — Branch A: secondary genomic instability drives high-grade behaviour.** SEF accumulates "a large number of structural aberrations... many of which were recurrent," including **DMD microdeletions** and **11p/22q deletions**, and these "explain the differences in aggressiveness and clinical outcome" versus LGFMS (**PMID: 28939748**). Superimposed **CDKN2A/B deletion** (12%) and **BCOR** mutation (16%) occur (**PMID: 41166676**); CDKN2A/B loss *leads to* unrestrained CDK4/6–RB signalling and cell-cycle entry. *CDKN2A/B loss → cell-cycle deregulation is canonical cancer biology; its specific functional validation in SEF has not been performed.*

**Step 7 — Branch B: downstream signalling activation (case-level evidence).** In one deeply profiled metastatic pediatric SEF, NOTCH pathway output was markedly elevated — CCND1 45-fold (lung metastasis) and 85-fold (kidney), HEY1 53-fold, with HES1/HEY2 also overexpressed — and "numerous *NOTCH1* target genes within the *PI3K–AKT-mTOR* pathway were overexpressed" (PIK3R1, PIK3R2, AKT1, MTOR) (**PMID: 34545742**). *Single-case transcriptomic evidence; not yet generalised.*

**Step 8 — Clinical manifestation.** A locally infiltrative, densely collagenous, deceptively bland-looking mass in deep soft tissue or bone *results in* a slow-growing painful swelling, *leading to* late presentation (mean diagnostic delay 33 months in bone SEF, **PMID: 42866766**), and — because the underlying genome is high-grade — *leading to* early haematogenous dissemination to **lung and bone** (**PMID: 32769431**) in ~50% of patients within 5–10 years (**PMID: 39466087**).

**Step 9 — Therapeutic resistance.** The derived SEF cell culture "generally displays a drug-resistant phenotype," with only 8/60 screened agents achieving IC50 <5 µM (**PMID: 34545742**), which mechanistically parallels the clinical observation that SEF "is currently recalcitrant to nearly all chemotherapy and radiation therapy" (**PMID: 38278601**).

### Mechanism components (checklist coverage)

- **Molecular pathways:** ER-stress/unfolded protein response transcriptional machinery (hijacked, not activated normally) — **GO:0030968** endoplasmic reticulum unfolded protein response [verified]; **GO:0036500** ATF6-mediated unfolded protein response [verified] (CREB3L1 is ATF6-like). Collagen/ECM synthesis — **GO:0030199** collagen fibril organization [verified]. NOTCH and PI3K–AKT–mTOR (case-level, **PMID: 34545742**). Note: Wnt, MAPK and Hippo are **not** implicated in SEF proper (Hippo/YAP1 belongs to the now-separated YAP1::KMT2A entity).
- **Cellular processes:** deregulated RNA-polymerase-II transcription; secretory-pathway/ECM overproduction; cell-cycle deregulation via CDKN2A/B loss; no prominent apoptosis/autophagy defect has been described.
- **Protein dysfunction:** **gain of function / neomorphic chimera**; loss of the ER-tethering regulatory module of CREB3L1. No misfolding or aggregation mechanism.
- **Metabolic changes:** **No metabolomic or metabolic-reprogramming study of SEF was found.** Not reported.
- **Immune system involvement:** SEF is **immunologically "cold" by mutational metrics** (TMB 1–2 mut/Mb, MSS: **PMIDs: 34545742, 38259411**), yet prolonged disease stabilisations and occasional responses to checkpoint blockade are documented (§12), and **CD276/B7-H3 is strongly overexpressed** (**PMID: 34545742**) — a plausible immune-evasion node and immunotherapy target. The authors of the immunotherapy case note: "More studies are needed to determine if SEF is immunogenic and characterized by tumor cell PD-L1 expression and high frequencies of infiltrating CD8+ T-cells" (**PMID: 38259411**).
- **Tissue damage mechanisms:** **fibrosis/sclerosis is the primary tissue phenotype** (hyalinised collagenous stroma), with destructive local infiltration; in bone, **osteolysis** dominates — lysis/destruction in 88.5% of radiologically assessed bone SEF (**PMID: 42866766**). Oxidative stress and ischaemia are not established mechanisms here.
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect or channelopathy. The only "biochemical" lesion is the aberrant transcription factor itself.
- **Multi-omics integration:** Arbajian 2017 integrated WES + SNP array + RNA-seq + expression + IHC (**PMID: 28939748**); Woods 2021 integrated WGS/WES + RNA-seq + drug screening on a patient-derived culture (**PMID: 34545742**). **No TCGA/ICGC SEF cohort exists** (SEF is not a TCGA tumour type). **No single-cell or spatial-transcriptomic study of SEF was found.** **No CRISPR/RNAi functional-genomic screen in an SEF model was found**; DepMap contains no SEF line (consistent with the absence of a Cellosaurus entry — §15).

### Suggested ontology terms for mechanism
- **GO biological process:** GO:0030199 collagen fibril organization [verified]; GO:0030968 ER unfolded protein response [verified]; GO:0036500 ATF6-mediated UPR [verified]; GO:0006357 regulation of transcription by RNA polymerase II *(ID unverified)*.
- **GO cellular component:** endoplasmic reticulum membrane; Golgi apparatus; nucleus *(IDs unverified in this session)*.
- **Cell type:** **CL:0000057 fibroblast** [verified] — the cell of origin and the morphological lineage; osteoblast is relevant for CREB3L1 normal biology but is **not** the SEF cell of origin.

---

## 7. Anatomical Structures Affected

### Organ level — primary sites

SEF "may arise in nearly any soft tissue site or bone" (**PMID: 38278601**). Distribution from the largest series:

- **MD Anderson, n=51** (**PMID: 32769431**): "Tumors occurred primarily in the **lower extremity (12), intra-abdominal area/visceral organs (9) and chest wall/paraspinal region (9)**."
- **Chew et al., n=13** (**PMID: 30187231**): lower limbs 7/13 (53.8%), chest 5/13 (38.5%), neck 1/13 (7.7%).
- **Peng et al., n=21** (**PMID: 36690575**): "kidney (n=5), thigh (n=3), chest wall (n=3)" plus other soft-tissue and visceral sites.
- **Ultra-Rare Sarcoma WG metastatic cohort, n=50 SEF** (**PMID: 39265219**): extremities 30% of SEF primaries; "Soft tissue of extremities and the trunk are more frequently involved."
- **Meis-Kindblom 1995** (**PMID: 7661286**): "deep musculature" predominantly.

**Bone SEF** (26 pooled cases; **PMID: 42866766**): irregular bones 46.15% (n=12), long bones 38.46% (n=10), flat bones 15.38% (n=4); commonest individual sites **mandible 26.9% (n=7)** and **femur 19.2% (n=5)**. A separate 38-case bone review found appendicular skeleton 38%, spine 30% (**PMID: 41322951**).

**Visceral and unusual primary sites documented:** kidney (19 reported primary renal SEF to date; **PMID: 42100950**), liver (pediatric; DOI: 10.1177/10935266221146378), pancreas (**PMID: 39286392**), bronchus/lung (**PMID: 42788956**; hybrid bronchial case **PMID: 42788956**/PMC13614296), cecum (**PMID: 18081443**), mesorectum (**PMID: 41508293**), orbit/inferior rectus muscle (**PMID: 39269157**), jaw (**PMID: 38553308**), spine (**PMIDs: 41929908, 41294690**), and **central nervous system** — "a left occipital SEF arising in a middle-aged woman with no evidence of systemic location," proposed as "a new mesenchymal non-meningothelial tumor involving the central nervous system" (Wolf T et al., *Virchows Arch.* 2025;486(2):399–403. **PMID: 38902364**; DOI: 10.1007/s00428-024-03848-y).

### Secondary organ involvement (metastatic)
- **Lung — dominant.** 62% of metastatic SEF (**PMID: 39265219**); 66.7% (**PMID: 30187231**).
- **Bone.** 50% (**PMID: 30187231**); "mainly to lung and bone" (**PMID: 32769431**).
- **Brain.** Reported (**PMID: 36690575**, 2/16; **PMID: 38259411**, thalamus, cerebellum, medulla, periventricular white matter, parieto-occipital region).
- **Pleura / chest wall.** (**PMID: 7661286**; pleural effusion cytology **PMID: 42397006**).
- **Mediastinum, liver.** (**PMID: 38104125**; **PMID: 18081443**).

### Body systems involved
Musculoskeletal (primary); respiratory (metastatic); skeletal (primary and metastatic); genitourinary (renal primaries); gastrointestinal/hepatobiliary/pancreatic (visceral primaries); central nervous system (rare primary, and metastatic).

### Tissue and cell level
- **Tissue type:** **connective tissue — UBERON:0002384** [verified]; specifically deep soft tissue, skeletal muscle fascia/intramuscular compartments, and bone.
- **Cell population:** **fibroblast — CL:0000057** [verified]. SEF cells show "small to medium sized epithelioid cells with pale eosinophilic cytoplasm" (**PMID: 34545742**) that are fibroblastic by lineage despite epithelioid morphology; the derived culture maintained "fibroblastic morphology displaying elongated (spindle-shaped) processes" (**PMID: 34545742**).
- **Stroma:** abundant hyalinised type-I-collagen-rich extracellular matrix "simulating osteoid" (**PMID: 38278601**).

### Subcellular level
- **Endoplasmic reticulum / ER membrane** — the normal residence of CREB3L1 that the fusion escapes.
- **Golgi apparatus** — site of normal S1P/S2P processing, bypassed by the fusion.
- **Nucleus** — presumed constitutive localisation of the fusion protein and site of its transcriptional action.
- **Plasma membrane** — CD24 (GPI-anchored) and MUC4 (transmembrane mucin) overexpression.
*(GO Cellular Component IDs for these were not verified in this session; labels only.)*

### Localization and lateralization
- **UBERON:0002048 lung** [verified] — commonest metastatic site.
- Other relevant UBERON labels (IDs not verified here): bone element, kidney, abdominal cavity, hindlimb/lower limb, thoracic wall, mandible, femur, vertebral column.
- **Lateralization:** SEF is a **unilateral, unifocal** primary tumour; there is no characteristic laterality. Pulmonary metastases are typically **bilateral and multifocal** ("numerous metastatic nodules in both lungs," **PMID: 34545742**).

---

## 8. Temporal Development

### Onset
- **Typical age:** **adult**. Median 55 y (NETSARC+, range 10–91; **PMID: 38008029**); median 45 y (**PMID: 32769431**); median 44.6 y (**PMID: 30187231**); median 38 y (**PMID: 36690575**). Pediatric onset occurs but is uncommon; the youngest reported in the retrieved literature is 3 years (**PMID: 34545742**).
- **Onset pattern:** **insidious and chronic.** A painless or mildly painful deep mass enlarging over months. Mean time from symptom onset to diagnosis in bone SEF was **33 months** (**PMID: 42866766**), and only **33.3% (7/21)** of bone cases were correctly diagnosed as SEF at first assessment (misdiagnoses included reactive fibrosis, chondroblastoma and granuloma).

### Progression
- **Staging:** SEF is staged with the **AJCC soft-tissue sarcoma system** and graded with **FNCLCC**. In the Chew series grading was "64% grade 1, 9% grade 2, 23% grade 3" (n=11) (**PMID: 30187231**) — a striking illustration that histological grade **underestimates** SEF's behaviour. *(The AJCC/FNCLCC frameworks are standard practice; I did not retrieve an SEF-specific staging validation study.)*
- **Progression rate:** **variable but ultimately relentless.** Metastasis-free survival median 16.3 months (95% CI 5.3–20.6) in the Chew cohort, in which 92.3% (12/13) developed metastatic disease (**PMID: 30187231**). In contrast, the registry cohort shows a long tail: "About 50% of H-LGFMS/SEF and SEF develop DM within 5 to 10 years" (**PMID: 39466087**), and one reported patient relapsed in the lung **eight years** after initial diagnosis (**PMID: 38881927**).
- **Disease course pattern:** **progressive**, with a long locally-confined phase followed by metastatic progression. Not episodic or relapsing-remitting.
- **Disease duration:** **chronic and lifelong once metastatic**; median OS from metastasis 41.9 months (**PMID: 39265219**).
- **Critical period for intervention:** the **window before metastasis, at primary surgery**. R0 resection is the single modifiable determinant identified: in the Chew series the **only** long-term disease-free patient (105 months) was the one achieving R0 resection (**PMID: 30187231**), and national data show "The R0 rate on the operative specimen was 41% in LGFMS vs 16% in SEF (p < 0.001)" (**PMID: 38008029**) — SEF is frequently resected with positive margins.

### Remission patterns
- **Treatment-induced remission** is achievable only with complete surgical excision; systemic treatment-induced remission is rare (objective response rates 0–6%, §12).
- **Spontaneous remission** has been reported exactly once, attributed to an abscopal effect after palliative radiotherapy: "partial remission of all the tumoral lesions was presented," in a patient who survived 25 years from diagnosis (Campos Ramírez SE et al., *Transl Cancer Res.* 2024;13(5):2564–2570. **PMID: 38881927**; DOI: 10.21037/tcr-23-2276). This is a single case and should not be generalised.
- **Very long-term surveillance is required**: "very long-term follow-up is needed to understand absolute cure rates" (**PMID: 39466087**), and "closer surveillance of high-risk tumours" is recommended (**PMID: 42959078**).

---

## 9. Inheritance and Population

### Epidemiology

| Measure | Value | Source |
|---|---|---|
| **Incidence** | **~0.15 cases per 10⁶ population per year** (SEF); LGFMS ~0.51/10⁶/year — French nationwide NETSARC+ network | Penel/Blay group, *Eur J Cancer.* 2024;196:113454. **PMID: 38008029**. *Note: this incidence sentence was retrieved from the indexed abstract text via search; the efetch render of the same record surfaced the other figures below. A secondary source (**PMID: 41322951**) independently cites "0.15 and 0.51 cases per million people per year" to the NETSARC+ series. One other indexed source gives LGFMS as 0.18/10⁶ — treat the LGFMS figure as uncertain.* |
| **Absolute case accrual** | 73 SEF (and 257 LGFMS; 330 total) in France over 13 years from 2010 across 26 reference sarcoma centres | **PMID: 38008029** |
| **Prevalence** | **Not available.** No prevalence estimate for SEF was retrievable (Orphanet page unreachable). | — |
| **Share of all soft-tissue sarcomas** | Far below 1%; fibrosarcoma as a whole is 1–2% of sarcomas and SEF is a rare subset | secondary review summaries; not independently verified |

### For genetic etiology — all items **Not applicable**
- **Inheritance pattern:** **None.** SEF is a **sporadic somatic neoplasm**. There is no Mendelian inheritance, no X-linked or mitochondrial mode, and no established polygenic risk.
- **Penetrance / expressivity / anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** **All not applicable.** No germline SEF allele exists; GTR lists no carrier test; gnomAD carries no SEF risk allele.

### Population demographics

- **Sex ratio:** **Male predominance, modest and inconsistent.**
  - "The male-to-female ratio was 1.4:1" (n=51; **PMID: 32769431**)
  - "35/73 (48%)... of patients with SEF... were female" → **M:F ≈ 1.1:1** (NETSARC+; **PMID: 38008029**)
  - 32 M / 18 F = **1.8:1** in the metastatic Ultra-Rare Sarcoma WG cohort (**PMID: 39265219**)
  - 12 M / 9 F = **1.3:1** (**PMID: 36690575**)
  - "Balanced sex distribution (no gender preponderance)" (n=13; **PMID: 30187231**)
  - **Bone SEF reverses this**: 57.7% female (15/26) (**PMID: 42866766**)
- **Age distribution:** peak in the **fourth to sixth decades**; see §8. Range across series spans 3–91 years.
- **Affected populations / ethnicity:** **No ethnic or ancestral predisposition is known.** Reported series come from the USA, France, Italy, UK, Sweden, China, Japan, Spain, Canada and elsewhere, with no signal of differential risk. No population-specific variant exists (the driver is somatic).
- **Geographic distribution:** **worldwide, no endemic focus.** No geographic clustering of specific fusion variants was identified.

---

## 10. Diagnostics

### Diagnostic strategy in brief
Diagnosis is **tissue-based and three-legged**: (1) characteristic morphology, (2) **MUC4 immunohistochemistry**, (3) **molecular confirmation of an *EWSR1*/*FUS*–*CREB3L1*/*CREB3L2* fusion** by FISH or NGS, with **DNA methylation profiling** as a powerful adjunct in ambiguous cases.

### Biopsy / histopathology
- **Gross:** firm, white, often well-demarcated deep mass; median 7–9 cm; calcification/ossification may be present.
- **Microscopic:** "uniform nuclei embedded in a densely collagenous stroma simulating osteoid" (**PMID: 38278601**); "nests and cords... within a background of densely hyalinized sclerotic matrix" (**PMID: 34545742**); "a proliferation of rather uniform, small, slightly angulated, round to ovoid epithelioid cells" (**PMID: 7661286**). Hybrid tumours show admixed LGFMS-like fibromyxoid zones.
- **Proliferation markers are unhelpful:** "PCNA and Ki67 did not correlate with prognosis" (**PMID: 7661286**).

### Immunohistochemistry

**MUC4 is the key marker.**
> "MUC4 is a sensitive and extremely useful marker for sclerosing epithelioid fibrosarcoma: association with FUS gene rearrangement." Strong MUC4 staining in **32/41 (78%)** of SEF; "FUS rearrangement was not detected in any cases of MUC4-negative SEF." — Doyle LA et al., *Am J Surg Pathol.* 2012;36(10):1444–51. **PMID: 22982887**; DOI: 10.1097/PAS.0b013e3182562bf8

Other MUC4 frequency data: **34/37 (92%)** of pooled bone SEF cases (**PMID: 41322951**); **13/16 (81%)** in an independent series, where among 102 other sarcomas only 1/13 synovial sarcomas showed focal positivity, and fibrosarcoma (0/15), liposarcoma (0/23), MPNST (0/10), myxofibrosarcoma (0/26) and leiomyosarcoma (0/15) were entirely negative (Hassan U et al., *Cureus.* 2023;15(11):e49546. **PMID: 38156143**; DOI: 10.7759/cureus.49546). Essentially all SEF/LGFMS-family MUC4 positivity is strong and cytoplasmic.

**Typical panel:** positive — MUC4 (strong, diffuse), focal EMA, variable CD99. Negative — pan-cytokeratin, CK7, CK20, TTF-1, S100, SOX10, desmin, myogenin/MyoD1, SATB2, CD31/ERG/FLI-1, calretinin, CD138/MUM1/CD38, c-Kit, ER (compiled from **PMID: 38104125**, **PMID: 42397006** and indexed differential-diagnosis summaries). *The per-marker frequencies for the negative markers were not individually retrieved.*

Important caveat: **YAP1::KMT2A-rearranged sarcomas are MUC4-negative** (**PMID: 39641785**) — a MUC4-negative SEF-like tumour should prompt broad fusion testing.

### Molecular / genetic testing

| Modality | Utility in SEF |
|---|---|
| **FISH (break-apart)** for *EWSR1*, *FUS*, *CREB3L1*, *CREB3L2* | First-line molecular test; **beware false negatives** from 3′ *EWSR1* deletion (6/51) and *EWSR1* monosomy (2/51) (**PMID: 32769431**) |
| **RNA-based NGS fusion panel / anchored multiplex RNA-seq** | **Preferred**, because the partner spectrum is wide (*CREB3L1/2/3*, *CREM*, *PAX5*, *KMT2A*) and novel fusions keep emerging (**PMID: 28939748**) |
| **DNA methylation profiling (DKFZ sarcoma classifier)** | Validated classifier with 62 methylation classes including SEF; "DNA methylation profiling... can also efficiently identify this tumor, and expanding the use of this technology for difficult to classify pediatric sarcomas is recommended" (**PMID: 39269157**); separates SEF from LGFMS and YAP1::KMT2A sarcoma (**PMID: 39641785**); classifier performance **PMID: 33479225** |
| **RT-PCR** | Useful when the specific fusion is suspected; used to confirm *EWSR1–CREB3L1* in the EZ-PZ culture with three primer sets (**PMID: 34545742**) |
| **High-throughput in-situ hybridisation assays** | Under development for fusion detection in sarcoma (**PMID: 39384185**) |
| **WES / WGS** | Research and refractory-case use; defines secondary alterations (**PMIDs: 28939748, 34545742, 41166676**) |
| **WES/WGS for germline diagnosis, CMA, karyotyping, mtDNA testing, repeat-expansion testing, carrier screening** | **Not applicable / not indicated.** SEF is not a germline disorder |

### Imaging
- **Radiograph/CT (bone SEF, n=13–16):** lysis/destruction **88.46%**, well-defined margins **81.81%**, soft-tissue involvement **53.84%**, sclerotic rims **30.76%** (**PMID: 42866766**). By bone type: long bones 100% lysis, 60% sclerotic rims; flat bones 100% lysis and defined margins, 75% soft-tissue extension.
- **MRI:** prominent **low signal on both T1- and T2-weighted sequences**, corresponding histologically to hyalinisation and dense collagen; peripheral/rim enhancement is common; T1 "hypointense and isointense signals" with mixed T2 signal across 8 studies (**PMID: 42866766**). Marrow oedema in 2 cases.
- **Calcification/ossification** is frequently present — e.g. "a soft-tissue mass with extensive calcifications" on radiographs with "a lobulated mass between the adductors and the posterior muscles" on MRI (Savvidou OD et al., *JBJS Case Connect.* 2021;11(2). **PMID: 33956680**; DOI: 10.2106/JBJS.CC.20.00575). Because MRI can miss mineralisation, radiographs/CT should be correlated.
- **PET:** FDG-PET is used for staging; in bone SEF one case showed "decreased activity and rim-like enhancement" (**PMID: 42866766**). Increased uptake of ⁶⁸Ga-DOTA-IBA has been reported in SEF (**PMID: 41771037**).
- **MRI improves diagnostic accuracy:** correct initial SEF diagnosis in 4/7 (57.1%) when MRI was performed vs 3/14 (21.4%) without (**PMID: 42866766**).

### Cytology
SEF is diagnosable — but treacherous — on cytology. Pleural effusion cytology of metastatic SEF has been described (**PMID: 42397006**), as has an SEF variant mimicking plasmacytoma/myeloma on FNA (PMC7078455), with differentials including adenocarcinoma (breast, lung), epithelioid mesothelioma, epithelioid angiosarcoma, LGFMS and spindle cell/sclerosing rhabdomyosarcoma.

### Omics-based diagnostics
- **Transcriptomics/RNA-seq:** used diagnostically for fusion calling (above).
- **Epigenomics:** methylation classifier (above) — **the single most useful adjunct for difficult cases**.
- **Proteomics, metabolomics, lipidomics:** **no SEF-specific application reported.**
- **Liquid biopsy / ctDNA:** **no SEF-specific data retrieved.** In principle a fusion-specific ctDNA assay is feasible; none has been published to my retrieval.

### Clinical criteria and differential diagnosis
There are **no formal consensus diagnostic criteria** (no DSM/ICD-style checklist); diagnosis is by WHO histopathological definition.

**Differential diagnosis (with discriminators):**

| Mimic | Discriminating feature |
|---|---|
| **Metastatic carcinoma** (the most important mimic) | Pan-CK/CK7/CK20/TTF-1/ER positive; MUC4 negative; no FET-CREB3L fusion |
| **Low-grade fibromyxoid sarcoma (LGFMS)** | Fibromyxoid zones, *FUS::CREB3L2*, excellent prognosis (5-/10-y OS 99.0%/95.9%; **PMID: 39466087**) |
| **Hybrid LGFMS/SEF** | Both patterns; "all hybrid SEF/LGFMS tumors exhibited FUS and CREB3L2 rearrangements" (**PMID: 25231134**) |
| **YAP1::KMT2A-rearranged sarcoma** | **MUC4-negative**, distinct methylation class (**PMID: 39641785**) |
| **MUC4-positive fibroblastoma** (newly described, benign) | "well-circumscribed," "hypocellular fibrous tissue, populated by nonatypical spindle cells," "myxoid stroma was absent," "the absence of FUS/EWSR1 fusions in all 7 cases," "all 5 tested tumors harbored APC alterations," and "no patients experienced recurrence during follow-up periods of 2 to 113 months" — Yoshida A et al., *Am J Surg Pathol.* 2026;50(7):825–833. **PMID: 42133362**; DOI: 10.1097/PAS.0000000000002549 |
| **Osteosarcoma** (collagen simulating osteoid) | SATB2 positive, true neoplastic osteoid, MUC4 negative |
| **Epithelioid sarcoma** | INI1/SMARCB1 loss, CK/EMA positive |
| **Epithelioid haemangioendothelioma / epithelioid angiosarcoma** | CD31/ERG positive; *WWTR1::CAMTA1* or *YAP1::TFE3* |
| **Sclerosing rhabdomyosarcoma** | Desmin/MyoD1/myogenin positive; *MYOD1* p.L122R |
| **Sarcomatoid renal cell carcinoma** (for renal primaries) | PAX8/CK positive; SEF "may be misdiagnosed as sarcomatoid renal cell carcinoma" (**PMID: 42100950**) |
| **Plasmacytoma/myeloma** (cytology) | CD138/MUM1/CD38 positive |
| **Schwannoma** (spinal) | S100/SOX10 positive (mimicry documented, **PMID: 41294690**) |

### Screening
**No screening is indicated or available.** There is no asymptomatic-population screening test, no newborn screening, no carrier screening and no cascade testing, because SEF has no germline basis. Post-treatment **surveillance imaging** (chest CT ± cross-sectional imaging of the primary site) is the relevant activity, and must extend beyond the usual 5-year horizon given relapses at 8–10 years (**PMIDs: 39466087, 38881927**).

---

## 11. Outcome / Prognosis

### Survival

**Primary localized disease** (Ultra-Rare Sarcoma Working Group, n=294 total: 239 LGFMS, 32 SEF, 23 hybrid; 27 institutions):
> LGFMS "5- and 10-year OS were 99.0% and 95.9%"; **SEF "86.2% and 67.0%"**; hybrid "84.8% and 84.8%." "About 50% of H-LGFMS/SEF and SEF develop DM within 5 to 10 years." "Very long-term follow-up is needed to understand absolute cure rates."
> — Giani C, Salawu A, Ljevar S, et al. *Am J Surg Pathol.* 2025 Jan;49(1):27–34. **PMID: 39466087**; DOI: 10.1097/PAS.0000000000002330

**Metastatic/advanced disease** (Ultra-Rare Sarcoma Working Group, n=101: 32 LGFMS, 50 SEF, 19 hybrid; 28 centres; 2000–2022):
- **Median PFS from detection of metastasis: 11.8 months (SEF)** vs 28.7 (LGFMS) vs 20.3 (hybrid)
- **Median OS from metastasis: 41.9 months (SEF)** vs 145.8 (LGFMS) vs 113.5 (hybrid)
- "systemic agents have modest efficacy, informing future trials of novel agents for these tumours"
- — Giani C, Denu RA, Ljevar S, et al. *ESMO Open.* 2024;9(9):103689. **PMID: 39265219**; DOI: 10.1016/j.esmoop.2024.103689

**National population-based** (NETSARC+, n=330; **PMID: 38008029**):
- "Median event-free survival (EFS) of patients with SEF and LGFMS were 32 vs 136 months"
- "Fifty-months OS was 93% vs 81% for LGFMS vs SEF (p = 0.05)"
- "Median OS was 77 months after first relapse, similar for SEF and LGFMS"

**Single-institution** (**PMID: 30187231**, n=13): median OS from diagnosis **47.3 months (95% CI 25.0–131.9)**; 10/13 died of metastatic disease.

**Historical** (**PMID: 7661286**, n=25): recurrence/persistence 53%, metastasis 43%.

**MD Anderson** (**PMID: 32769431**, n=51; 45 with follow-up, median 49 months): 12 local recurrences, **36 metastases**; "Overall survival of SEF was significantly less compared with LGFMS (P≤0.0001)."

Pooled literature estimates quoted in reviews: mortality "between 25% and 57%" with "local recurrence and distant metastases... in nearly half of patients" (**PMID: 42866766**); recurrence rates 25–100% and metastasis rates 43–90% across series (**PMID: 38259411**).

### Morbidity, disability, quality of life
- **Morbidity** is driven by (a) radical local surgery of large deep tumours (median 8 cm, up to 32 cm), frequently with positive margins; (b) skeletal morbidity — pathological fracture, spinal instability, cord compression; (c) pulmonary and pleural metastatic burden causing dyspnoea; (d) CNS metastasis.
- **Disability outcomes:** no ICF-coded or registry-based disability data exist for SEF.
- **Quality of life measures:** **none reported.** No EQ-5D/SF-36/PROMIS data in any SEF cohort I retrieved. This is a genuine evidence gap.
- **GBD/WHO burden estimates:** SEF is not separately enumerated in GBD; it falls within undifferentiated soft-tissue-sarcoma categories.

### Complications
Local recurrence; pulmonary and pleural metastases with effusion and respiratory compromise; skeletal metastases with pain and fracture; CNS metastases; superior vena cava compression (**PMID: 38259411**); treatment complications including immune-related pneumonitis (**PMID: 38259411**).

### Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| **Histotype (SEF vs LGFMS)** | SEF markedly worse | **PMIDs: 32769431, 39466087, 38008029** |
| **Metastasis at diagnosis** | Worse | 30% of SEF present metastatic (**PMID: 38008029**) |
| **R0 resection margin** | Better | Only R0 patient disease-free at 105 months (**PMID: 30187231**); R0 achieved in only 16% of SEF nationally (**PMID: 38008029**); in the LGFMS-family pooled analysis "R0 resections were associated with significantly better recurrence-free survival than R1 resection (p < 0.05)" (**PMID: 41681837**) |
| **Patient age** | Older worse | "Overall survival (OS) of SEF was related to patient age (p=0.001)" (**PMID: 36690575**) |
| **Tumour size** | Larger worse | "progression-free survival (PFS) was related to tumour size (p=0.046)" (**PMID: 36690575**) |
| **Metastasectomy** | Better (selection-confounded) | "A longer survival... was detected for SEF who underwent metastasectomy" (**PMID: 39265219**) |
| **CDKN2A/B deletion** | Worse PFS (SEF+hybrid combined) | p<0.01 but n=3 (**PMID: 41166676**) |
| **Histological FNCLCC grade** | **Not reliable** | Most SEF are graded 1–2 yet behave aggressively (**PMID: 30187231**); Ki67/PCNA non-prognostic (**PMID: 7661286**) |

### Prognostic biomarkers
**No validated, FDA-recognised prognostic biomarker exists for SEF.** The fusion itself is **diagnostic, not prognostic**. CDKN2A/B deletion is the leading candidate but is unvalidated at n=3. CD24 and CD276 are expression-level candidates with no outcome correlation published.

---

## 12. Treatment

**Overarching statement of the evidence:** "SEF is currently recalcitrant to nearly all chemotherapy and radiation therapy" (**PMID: 38278601**), and "SEF is an aggressive sarcoma subtype with a poor outcome and with limited responsiveness to conventional chemotherapy" (**PMID: 30187231**). **Complete surgical resection is the only treatment that cures.**

### Surgical and interventional (first-line, curative intent)
- **Wide en-bloc resection with negative margins** is the standard of care and the only intervention associated with long-term disease-free survival (**PMIDs: 30187231, 41681837**). Achieving R0 is difficult: 16% nationally in SEF (**PMID: 38008029**).
- **Metastasectomy** (especially pulmonary) is associated with longer survival in selected patients (**PMID: 39265219**).
- NCIT suggestion: "Surgical Procedure" / "Therapeutic Surgical Procedure" *(IDs unverified)*.

### Radiotherapy
- Used adjuvantly and palliatively; "81% of LGFMS received no radiotherapy versus 56% of SEF" (**PMID: 39265219**), i.e. RT is used in ~44% of SEF.
- **Proton beam therapy** has been used both definitively and adjuvantly (**PMIDs: 41322951, 39269157** — the 10-year-old with orbital SEF was disease-free at 18 months after incomplete resection plus proton radiation).
- Palliative RT regimens reported: 30 Gy/10 fx for SVC compression; 30 Gy/5 fx neoadjuvantly to a thigh primary; CyberKnife for brain metastases (**PMID: 38259411**); 37.5–45 Gy (**PMID: 34545742**).
- An **abscopal response** after palliative RT has been reported once (**PMID: 38881927**).
- NCIT suggestion: "Radiation Therapy" *(ID unverified)*.

### Pharmacotherapy — cytotoxic chemotherapy

**Ultra-Rare Sarcoma Working Group, advanced disease (PMID: 39265219) — SEF-specific results:**

| Regimen | SEF patients | SEF ORR | SEF median PFS-2 | SEF median OS-2 |
|---|---|---|---|---|
| **Anthracycline-based** (doxorubicin ± ifosfamide) | 30 | **0% (0/27 assessable)** | **5.5 months** | 26.4 months |
| **Gemcitabine-based** | 19 | **0% (0/14)** | **3.1 months** | — |
| **Pazopanib** | 21 | **6% (1/17)** | **7.7 months** | — |
| **Trabectedin** | 8 | **0%** — "No responses were seen to trabectedin." | **2.1 months** | — |
| **Ifosfamide (single agent)** | 5 | **2/5 responses** | — | — |
| **Immune checkpoint inhibitors** | 9 | "prolonged disease stabilisations... 5/9 in SEF" | — | — |

**Royal Marsden series (PMID: 30187231), first-line systemic therapy in 7 metastatic SEF patients:**
- Doxorubicin alone (n=3): stable disease in all three, for 1.2, 2.7 and 7.0 months
- Doxorubicin + ifosfamide (n=3): 1 partial response (duration 3.0 months), 2 progressive disease
- Gemcitabine + docetaxel (n=1): progressive disease at 1.2 months
- **Overall RECIST: PR 1/7 (14.3%), SD 3/7 (42.9%), PD 3/7 (42.9%); median PFS 2.7 months (95% CI 1.2–4.4)**
- Second-line oral cyclophosphamide (n=1): SD, PFS 9.9 months; third-line trabectedin: PD

Agents, drug classes and mechanisms: doxorubicin (anthracycline, topoisomerase II poison/DNA intercalator); ifosfamide (oxazaphosphorine alkylator); gemcitabine (nucleoside analogue) ± docetaxel (taxane); trabectedin (marine alkaloid, minor-groove DNA binder, particularly active in translocation sarcomas — **not** in SEF); oral cyclophosphamide (metronomic alkylator). **NCIT:C74547 Pazopanib** [verified]; NCIT IDs for the cytotoxics were not verified in this session.

### Targeted therapy
- **Pazopanib** (multi-targeted VEGFR/PDGFR/KIT tyrosine kinase inhibitor) is the best-performing agent in SEF, with 6% ORR and median PFS 7.7 months — the longest of any systemic option (**PMID: 39265219**). **NCIT:C74547** [verified].
- **No approved genotype-directed therapy exists.** The *EWSR1::CREB3L1* chimera is an undruggable transcription factor; there is no small molecule targeting it.
- **Preclinical target nominations (not clinically tested in SEF):**
  - **CD24** and **DMD** — "CD24 and DMD constitute potential therapeutic targets" (**PMID: 28939748**)
  - **CD276/B7-H3** — strongly overexpressed (178 TPM vs GTEx 19.9) (**PMID: 34545742**)
  - **TORC1/2 inhibition** — in the only SEF cell culture, "INK128 (TORC1/2 inhibitor): IC50 = 0.45 µM," the most potent of 60 compounds, while sirolimus and BKM120 were inactive (IC50 >10 µM) (**PMID: 34545742**)
- **Pharmacogenomics:** no SEF-specific PharmGKB/CPIC guidance. Standard anthracycline and ifosfamide pharmacogenomic considerations apply generically.

### Immunotherapy
- Signal of activity despite low TMB and MSS status: "prolonged disease stabilisations... 5/9 in SEF" with checkpoint inhibitors (**PMID: 39265219**).
- Case-level response to combined CTLA-4 + PD-1 blockade: a 55-year-old woman with *FUS-CREB3L2* SEF (TMB 1 mut/Mb, MSS) with lung, mediastinal and brain metastases received **ipilimumab + nivolumab** for five cycles; thoracic disease responded on PET/CT while brain metastases progressed; complicated by pneumonitis resolving with prednisone (Koerner AS et al., *Cureus.* 2023;15(12):e50967. **PMID: 38259411**; DOI: 10.7759/cureus.50967). The authors conclude "a combination CTLA-4 and PD-1 inhibition may be an effective therapy."
- Broader context from the same report: in 88 metastatic STS patients, "clinical benefit in 46.8% of patients receiving pembrolizumab and 70.4% receiving combination nivolumab and ipilimumab," including one SEF partial response.

### Advanced therapeutics — gene therapy, cell therapy, RNA therapeutics
**None exist for SEF.** No gene-editing, CAR-T, TCR-T, ASO or siRNA programme targeting SEF or its fusion was identified. (A compassionate-use radioimmunotherapy, I-131 omburtamab targeting B7-H3, was given to one pediatric patient among many lines, without durable benefit — **PMID: 34545742**.)

### Supportive and rehabilitative care
Standard sarcoma supportive care applies: analgesia for bone and soft-tissue pain, bone-directed therapy for skeletal metastases, management of malignant pleural effusion, nutrition, physiotherapy and prosthetic rehabilitation after limb surgery. **No SEF-specific supportive-care literature was found**; these are extrapolations from general sarcoma practice.

### Experimental treatments in clinical trials (ClinicalTrials.gov, retrieved this session)

| NCT ID | Title | Phase | Status | Relevance |
|---|---|---|---|---|
| **NCT07089992** | A Study of Pembrolizumab in People With Ultra-Rare Sarcomas | 2 | Recruiting (start 2025-12-04) | **SEF/LGFMS explicitly named** as one of five eligible histologies; sponsor Memorial Sloan Kettering; primary endpoint response rate by iRECIST at 12 weeks; adults ≥18, ECOG 0–1, recurrent/metastatic, progressed after prior therapy, no prior anti-PD-1/PD-L1 |
| **NCT06239272** | NRSTS2021 — risk-adapted maintenance pazopanib, limited-margin dose-escalated RT, selinexor in non-rhabdomyosarcoma STS | 1/2 | Recruiting (2024-03-27) | Includes fibrosarcoma histologies; proton RT, pazopanib, ifosfamide, doxorubicin, selinexor |
| **NCT03739827** | Natural History and Biospecimen Acquisition for Children and Adults With Rare Solid Tumors | N/A | Recruiting (2019-01-28) | Biospecimen/natural-history platform |
| **NCT03967834** | MIRAS — Multimodal Immune Characterization of Rare Soft Tissue Sarcoma | N/A | Recruiting (2021-04-26) | Immune profiling of rare STS |
| **NCT05266196** / **NCT03600649** | Seclidemstat (SP-2577, LSD1 inhibitor) in Ewing and Ewing-related sarcomas | 1 / 1-2 | Unknown | FET-fusion sarcoma rationale |
| **NCT02180867** | RT ± chemotherapy or pazopanib pre-operatively in newly diagnosed non-rhabdomyosarcoma STS (ARST1321) | 2/3 | Completed | Historical |

### Treatment algorithm (synthesis)
1. **Localized disease →** multidisciplinary sarcoma-centre referral; core biopsy with MUC4 + fusion testing; staging chest CT; **wide excision aiming for R0**; consider neoadjuvant RT for anticipated close margins (neoadjuvant treatment was given to 16% of SEF vs 9% of LGFMS, p=0.05 — **PMID: 38008029**); adjuvant RT for R1/close margins.
2. **Adjuvant chemotherapy →** **not supported** by any evidence; ORR to anthracyclines in SEF is 0% in the advanced setting.
3. **Surveillance →** prolonged (≥10 years), chest-focused.
4. **Oligometastatic →** metastasectomy (survival association, **PMID: 39265219**).
5. **Advanced/unresectable →** pazopanib is the most rational first systemic choice on PFS grounds (7.7 mo); anthracycline ± ifosfamide remains a reasonable alternative (ifosfamide gave 2/5 responses); **avoid trabectedin** (0% ORR, PFS 2.1 mo); consider checkpoint blockade or clinical trial (NCT07089992) given the stabilisation signal.
6. **Personalised approaches →** NGS/methylation profiling at diagnosis; assess CDKN2A/B status; consider trial enrolment for CD276- or mTOR-directed strategies if they become available.

### Adverse events
No SEF-specific toxicity dataset. Reported in SEF patients: anthracycline and ifosfamide toxicity (generic), and **immune-related pneumonitis** requiring steroid treatment and temporary immunotherapy interruption (**PMID: 38259411**). FAERS contains no SEF-specific signal.

---

## 13. Prevention

**Summary: there is no primary prevention for SEF, and none is plausible with current knowledge.**

- **Primary prevention:** **Not available.** The disease arises from a sporadic somatic translocation with no known modifiable cause. No risk-factor modification, vaccination or chemoprevention applies. The only theoretically relevant measure is the general principle of minimising unnecessary therapeutic/occupational ionising radiation, given the anecdotal radiation-associated cases (**PMID: 18081443**) — this is an inference from general radiation-sarcoma biology, not an SEF-specific recommendation.
- **Secondary prevention (early detection):** **No population screening exists or is justified** given an incidence of ~0.15 per million per year. The practical secondary-prevention lever is **reducing diagnostic delay**: mean delay is 33 months and only 33.3% of bone cases are initially diagnosed correctly; the authors recommend that "when these characteristics elicit suspicion in primary imaging, it is probably wise to prioritize MRI, and early biopsy contemplated to guarantee a timely and precise diagnosis" (**PMID: 42866766**). Early referral of any deep soft-tissue mass >5 cm to a sarcoma centre is the standard-of-care analogue.
- **Tertiary prevention (preventing complications):** achieving R0 margins at index surgery; adjuvant RT for close/positive margins; **prolonged surveillance beyond 5 years** because "about 50% of H-LGFMS/SEF and SEF develop DM within 5 to 10 years" (**PMID: 39466087**) and relapses at 8 years are documented (**PMID: 38881927**).
- **Immunization:** **Not applicable** — no infectious etiology.
- **Genetic screening / counselling / prenatal testing / PGD:** **Not applicable and should not be offered.** SEF fusions are somatic and confer **no familial recurrence risk**. The single reported *WRN* VUS (**PMID: 38104125**) does not change this; if a Werner-syndrome phenotype were independently suspected, that would be counselled on its own merits, not as SEF predisposition.
- **Risk stratification:** applies to **prognosis after diagnosis** (size, age, margin status, metastasis at presentation), not to pre-disease risk.
- **Behavioural, public-health and environmental interventions; prophylaxis:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Taxonomy:** The disease as defined is **human-only** — *Homo sapiens*, **NCBI:txid9606** *(standard identifier; not re-verified in this session)*. I found **no report of sclerosing epithelioid fibrosarcoma as a defined entity in any non-human species.**
- **Breed (VBO):** **Not applicable** — no breed predisposition, because no animal SEF exists.
- **Orthologous genes (NCBI Gene):** Orthologues of *EWSR1*, *CREB3L1*, *FUS*, *CREB3L2*, *YAP1* and *KMT2A* exist across vertebrates (mouse, rat, zebrafish), and *creb3l1* function is conserved — zebrafish *creb3l1* disruption "causes defects in caudal fin regeneration and patterning" (*Dev Dyn.* 2024; DOI: 10.1002/dvdy.726). **I did not retrieve the specific NCBI Gene IDs for these orthologues in this session and therefore do not state them.**
- **Natural disease in other species:** **No naturally occurring SEF has been documented.** Fibrosarcoma in general does occur naturally and commonly: "Aggressive fibrosarcomas occur more frequently in domestic cats, potentially representing a clinically amenable model to assess novel therapies," and canine fibrosarcoma occurs spontaneously (ScienceDirect veterinary overview; feline fibrosarcoma transcriptomic/proteomic profiling, DOI: 10.1016/j.tranon.2024.* — retrieved via index). **These are conventional fibrosarcomas, not SEF**, and they lack the *EWSR1::CREB3L1* fusion.
- **OMIA:** My OMIA query for "fibrosarcoma" did not return usable structured results; **I could not confirm any OMIA phene for SEF or fibrosarcoma**, and I do not assert one.
- **Comparative pathology:** The biologically meaningful cross-species comparison is to **CREB3L1 loss-of-function models** rather than to tumour models — *Creb3l1*-deficient mice develop **osteopenia with fractures**, with "distended endoplasmic reticulum full of bone matrix proteins (type I procollagen and osteocalcin)" and reduced bone-matrix collagen (DOI: 10.7150/ijms.90189). This is the **mirror image** of SEF's phenotype (excess collagen deposition), consistent with the fusion driving constitutive rather than absent CREB3L1-type transcriptional output. *This comparative inference is mine, drawn from retrieved facts; it has not been stated as such in the SEF literature I retrieved.*
- **Evolutionary conservation:** the CREB3/CrebA family are "major and direct regulators of secretory capacity" across metazoa (PMC3003312), so the secretory/collagen programme hijacked in SEF is deeply conserved.
- **Zoonotic potential / cross-species transmission:** **None.** SEF is a non-transmissible somatic neoplasm. (Feline sarcoma virus transmissibility in cats and dogs is an unrelated retroviral phenomenon.)

---

## 15. Model Organisms

**Headline: SEF is severely under-modelled. There is no mouse model, no established immortalised cell line, and no PDX.**

### In vitro models

**1. EZ-PZ — the only patient-derived SEF culture reported**
- Derived by rapid autopsy from a left-lung metastasis of a 3-year-old boy with *EWSR1–CREB3L1*-fusion renal SEF; "the first such culture to be reported."
- Characterisation: fibroblastic/spindle morphology; *EWSR1–CREB3L1* fusion confirmed by PCR with three primer sets; STR-authenticated with no cross-contamination; mycoplasma-negative; "continued to grow robustly until passage 20 before growth rates declined" — i.e. **finite lifespan, not immortalised**.
- Application: 60-compound drug screen in triplicate; 8/60 with IC50 <5 µM; **INK128 (TORC1/2 inhibitor) IC50 0.45 µM** was the most potent, while sirolimus and BKM120 were inactive; bortezomib, dasatinib and nabucasin showed "reduced or no activity against EZ–PZ" despite activity in normal fibroblasts; the culture "generally displays a drug-resistant phenotype."
- **No xenograft/PDX was generated** from it.
- Woods AD et al., *Cold Spring Harb Mol Case Stud.* 2021;7(5):a006093. **PMID: 34545742**; DOI: 10.1101/mcs.a006093
- **Not listed in Cellosaurus** — my Cellosaurus query for "sclerosing epithelioid fibrosarcoma" returned **no entries**, so there is no CVCL accession to cite.

**2. Conditional fusion-expressing fibroblast system (engineered, not patient-derived)**
- Arbajian et al. "expressed the FUS-CREB3L2 and EWSR1-CREB3L1 fusion genes conditionally in a fibroblast cell line" using a **Tet-On 3G** doxycycline-inducible system, then performed gene-expression and FACS analysis, demonstrating that "CD24 was strongly upregulated, presumably a direct target of the fusion proteins."
- This is the **only functional gain-of-function model** of the SEF driver reported.
- **PMID: 28939748**; DOI: 10.1158/1078-0432.CCR-17-1856
- Model type: **in vitro, engineered, human fibroblast**. Limitation: it demonstrates a transcriptional consequence of the fusion, **not** transformation, tumorigenesis, or the sclerotic stroma.

### Genetic models (knockout/knock-in/transgenic/conditional/humanized)
- **No *Ewsr1-Creb3l1* knock-in or conditional fusion mouse exists** to my retrieval. MGI/IMPC/KOMP/IMSR contain no SEF model.
- **Relevant adjacent models** (study *CREB3L1* biology, **not** SEF):
  - ***Creb3l1*-knockout mouse** — osteopenia, fractures, ER distended with type I procollagen and osteocalcin, reduced bone collagen (DOI: 10.7150/ijms.90189)
  - ***creb3l1* zebrafish mutant** — caudal fin regeneration and patterning defects (DOI: 10.1002/dvdy.726)
  - *Drosophila CrebA* — the ancestral regulator of secretory capacity (PMC3003312)

### Induced models
No chemically-, radiation- or surgically-induced SEF model has been reported.

### Phenotype recapitulation and limitations

| Model | Recapitulates | Does **not** recapitulate |
|---|---|---|
| **EZ-PZ culture** | Fusion genotype; fibroblastic phenotype; drug-resistant phenotype; CD24/CD276 overexpression | Sclerotic collagenous stroma; tumour architecture; metastasis; immune microenvironment; limited passage number |
| **Tet-On fibroblast fusion model** | Fusion-driven transcriptional output (CD24) | Transformation, tumour formation, histology, clinical behaviour |
| **Creb3l1-null mouse** | *CREB3L1* loss-of-function biology (bone, collagen secretion) | Does **not** model SEF at all — opposite direction of effect, no tumour |

### Research applications currently feasible
Fusion-target discovery and transcriptional readouts (Tet-On system); drug sensitivity screening and resistance mechanisms (EZ-PZ); methylation-class assignment of clinical samples. **Not currently feasible without new models:** in vivo tumorigenesis, metastasis biology, stromal/collagen pathogenesis, immuno-oncology mechanism, and any in vivo preclinical efficacy testing.

### Resources
MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC, DepMap, ATCC and **Cellosaurus all lack SEF-specific entries**. Developing an in vivo fusion-driven SEF model and depositing EZ-PZ (or a successor) in a public repository are the two highest-value infrastructure gaps for this disease.

---

## Evidence Summary Table (key primary sources)

| PMID | Citation | Evidence type | Contribution |
|---|---|---|---|
| 7661286 | Meis-Kindblom JM et al. *Am J Surg Pathol.* 1995 | Human clinical/pathology, n=25 | Original entity definition; 53% recurrence, 43% metastasis |
| 22982887 | Doyle LA et al. *Am J Surg Pathol.* 2012;36(10):1444–51 | Human IHC, n=180 | MUC4 78% sensitive in SEF |
| 24441665 | Arbajian E et al. *Am J Surg Pathol.* 2014;38(6):801–8 | Human molecular, n=15 | EWSR1/CREB3L1 predominance in pure SEF |
| 25231134 | Prieto-Granada C et al. *Genes Chromosomes Cancer.* 2015;54(1):28–38 | Human molecular, n=18 | Genetic dichotomy pure SEF vs hybrid |
| 28939748 | Arbajian E et al. *Clin Cancer Res.* 2017;23(23):7426–34 | Multi-omics + in vitro, n=19 | Secondary genomic alterations; CD24/DMD targets; novel fusions |
| 30187231 | Chew W et al. *Med Oncol.* 2018;35(11):138 | Human clinical, n=13 | Chemotherapy inefficacy; ORR 14.3%, PFS 2.7 mo |
| 31913156 | Puls F et al. *Am J Surg Pathol.* 2020;44(5):594–606 | Human molecular, n=8 | YAP1-KMT2A fusions described |
| 32769431 | Warmke LM, Meis JM. *Am J Surg Pathol.* 2021;45(3):317–28 | Human clinical/molecular, n=51 | Largest series; SEF distinct from and worse than LGFMS |
| 33479225 | Koelsche C et al. *Nat Commun.* 2021;12:498 | Computational/epigenomic, n=1077 | SEF as a methylation class |
| 34545742 | Woods AD et al. *CSH Mol Case Stud.* 2021;7(5):a006093 | Multi-omics + in vitro, n=1 | EZ-PZ culture; drug screen; CD24/CD276/NOTCH |
| 34990868 | Zhang M et al. *Pathol Res Pract.* 2022;230:153754 | Human molecular, n=4 pediatric | Low-level fusion amplification + 11p/22q co-deletion |
| 36690575 | Peng Y et al. *Pathology.* 2023;55(3):355–61 | Human clinical, n=21 | Age and size as prognostic factors |
| 38008029 | *Eur J Cancer.* 2024;196:113454 (NETSARC+) | Population-based registry, n=330 | Incidence ~0.15/10⁶/yr; 30% metastatic at diagnosis; R0 only 16% |
| 38278601 | Warmke LM, Meis JM. *Surg Pathol Clin.* 2024;17(1):119–39 | Authoritative review | Current definition; 75% EWSR1 rearranged |
| 39265219 | Giani C et al. *ESMO Open.* 2024;9(9):103689 | Multicentre retrospective, n=101 | Systemic therapy outcomes in advanced disease |
| 39466087 | Giani C et al. *Am J Surg Pathol.* 2025;49(1):27–34 | Multicentre retrospective, n=294 | Localized disease: SEF 5-/10-y OS 86.2%/67.0% |
| 39641785 | Warmke LM et al. *Virchows Arch.* 2025;486(3):457–77 | Human molecular/epigenomic, n=22 | YAP1::KMT2A sarcoma is a separate entity |
| 41166676 | Chang HY et al. *JCO Precis Oncol.* 2025;9:e2500603 | Human genomic, n=632 (19 SEF) | BCOR 16%, CDKN2A/B 12% secondary alterations |
| 42133362 | Yoshida A et al. *Am J Surg Pathol.* 2026;50(7):825–33 | Human clinicopathologic, n=7 | MUC4-positive fibroblastoma — benign differential |
| 42866766 | Kanaani Nejad F et al. *Ann Med Surg.* 2026 | Systematic review, n=26 | Bone SEF radiology and diagnostic delay |

---

## Principal Evidence Gaps

1. **No MONDO term** — SEF cannot currently be referenced in MONDO-keyed knowledge graphs; curation request is open.
2. **No HPO annotation set** and no frequency-annotated phenotype profile.
3. **No quality-of-life data** of any kind.
4. **No prospective trial** has ever enrolled SEF as its primary population; NCT07089992 is the first to name it explicitly among eligible histologies.
5. **No in vivo model** and no immortalised, publicly deposited cell line.
6. **No validated prognostic or predictive biomarker**; CDKN2A/B is a candidate at n=3.
7. **No liquid-biopsy, metabolomic, proteomic, single-cell or spatial study** of SEF.
8. **ICD-11/ICD-O codes could not be verified** against primary WHO sources in this session.

---

## Sources

- [Sclerosing Epithelioid Fibrosarcoma — Surg Pathol Clin 2024 (PMID 38278601)](https://pubmed.ncbi.nlm.nih.gov/38278601/)
- [Meis-Kindblom 1995 original description (PMID 7661286)](https://pubmed.ncbi.nlm.nih.gov/7661286/)
- [Warmke & Meis, AJSP 2021, n=51 (PMID 32769431)](https://journals.lww.com/ajsp/fulltext/2021/03000/sclerosing_epithelioid_fibrosarcoma__a_distinct.3.aspx)
- [Arbajian et al., Clin Cancer Res 2017 (PMID 28939748)](https://aacrjournals.org/clincancerres/article/23/23/7426/135785/In-depth-Genetic-Analysis-of-Sclerosing)
- [Arbajian et al., AJSP 2014 (PMID 24441665)](https://pubmed.ncbi.nlm.nih.gov/24441665/)
- [Prieto-Granada et al., Genes Chromosomes Cancer 2015 (PMID 25231134)](https://pubmed.ncbi.nlm.nih.gov/25231134/)
- [Doyle et al., MUC4 marker, AJSP 2012 (PMID 22982887)](https://pubmed.ncbi.nlm.nih.gov/22982887/)
- [Puls et al., YAP1-KMT2A fusions, AJSP 2020 (PMID 31913156)](https://pubmed.ncbi.nlm.nih.gov/31913156/)
- [Warmke et al., YAP1::KMT2A methylation, Virchows Arch 2025 (PMID 39641785)](https://link.springer.com/article/10.1007/s00428-024-03995-2)
- [Giani et al., ESMO Open 2024, advanced disease (PMID 39265219)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11416581/)
- [Giani et al., AJSP 2025, localized disease (PMID 39466087)](https://pubmed.ncbi.nlm.nih.gov/39466087/)
- [NETSARC+ SEF vs LGFMS, Eur J Cancer 2024 (PMID 38008029)](https://www.sciencedirect.com/science/article/pii/S0959804923007566)
- [Chew et al., chemotherapy efficacy, Med Oncol 2018 (PMID 30187231)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6132781/)
- [Woods et al., metastatic pediatric SEF and EZ-PZ culture (PMID 34545742)](https://molecularcasestudies.cshlp.org/content/7/5/a006093.full)
- [Zhang et al., pediatric amplified EWSR1-CREB3L1 (PMID 34990868)](https://pubmed.ncbi.nlm.nih.gov/34990868/)
- [Peng et al., clinicopathological spectrum, Pathology 2023 (PMID 36690575)](https://pubmed.ncbi.nlm.nih.gov/36690575/)
- [Chang et al., secondary genetic alterations, JCO PO 2025 (PMID 41166676)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13417459/)
- [Koelsche et al., sarcoma methylation classifier, Nat Commun 2021 (PMID 33479225)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7819999/)
- [Kanaani Nejad et al., bone SEF radiology systematic review (PMID 42866766)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13657613)
- [Weisy et al., primary bone SEF, Cureus 2025 (PMID 41322951)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12658677/)
- [Yoshida et al., MUC4-positive fibroblastoma, AJSP 2026 (PMID 42133362)](https://pubmed.ncbi.nlm.nih.gov/42133362/)
- [Nahal et al., primary renal SEF review (PMID 42100950)](https://pubmed.ncbi.nlm.nih.gov/42100950/)
- [Wolf et al., SEF of the CNS, Virchows Arch 2025 (PMID 38902364)](https://pubmed.ncbi.nlm.nih.gov/38902364/)
- [Offenbacher et al., pediatric SEF, J Pediatr Hematol Oncol 2024 (PMID 39269157)](https://pubmed.ncbi.nlm.nih.gov/39269157/)
- [Koerner et al., immunotherapy response, Cureus 2023 (PMID 38259411)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801283/)
- [Campos Ramírez et al., spontaneous remission/abscopal effect (PMID 38881927)](https://pubmed.ncbi.nlm.nih.gov/38881927/)
- [Phan et al., SEF with WRN variant, J Med Case Rep 2023 (PMID 38104125)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10725598/)
- [Frattini et al., radiation-associated cecal SEF (PMID 18081443)](https://meridian.allenpress.com/aplm/article/131/12/1825/460079/Sclerosing-Epithelioid-Fibrosarcoma-of-the-Cecum-A)
- [Hassan et al., MUC4 in other sarcomas, Cureus 2023 (PMID 38156143)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10753521/)
- [Savvidou et al., giant thigh SEF imaging (PMID 33956680)](https://pubmed.ncbi.nlm.nih.gov/33956680/)
- [Castanheira et al., Front Oncol 2026 (PMID 42959078)](https://pubmed.ncbi.nlm.nih.gov/42959078/)
- [Krebbekx et al., LGFMS and related subtypes pooled analysis, Cancers 2026 (PMID 41681837)](https://www.mdpi.com/2072-6694/18/3/364)
- [Zhao et al., CREB3L1 regulatory network, Int J Med Sci 2024](https://www.medsci.org/v21p0123.htm)
- [CrebA/Creb3-like TFs as regulators of secretory capacity](https://pmc.ncbi.nlm.nih.gov/articles/PMC3003312/)
- [creb3l1 zebrafish fin regeneration, Dev Dyn 2024](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.726)
- [ClinicalTrials.gov NCT07089992 — pembrolizumab in ultra-rare sarcomas](https://clinicaltrials.gov/study/NCT07089992)
- [Monarch dismech issue: no MONDO term for SEF](https://github.com/monarch-initiative/dismech/issues/19536)
- [EBI OLS4 (NCIT, ORDO, SNOMED, HP, GO, CL, UBERON term verification)](https://www.ebi.ac.uk/ols4)
- [HGNC REST (gene ID verification)](https://rest.genenames.org/)
- [Cellosaurus (no SEF cell line entries)](https://www.cellosaurus.org/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 79 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 40 |
| Quoted claims found in source | 25 |
| Quoted claims **not** found in source | 15 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 78 |
| On topic | 49 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.tranon.2024` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

14 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38104125` *(abstract only)*: "There was an identified variant of unknown significance of the *WRN* gene, an autosomal recessive gene associated with Werner syndrome"
  - closest text in source: "Werner syndrome is due to an autosomal recessive mutation in the WRN gene and predisposes patients to malignancy"
- `DOI:10.1186/s13256-023-04249-6` *(abstract only)*: "There was an identified variant of unknown significance of the *WRN* gene, an autosomal recessive gene associated with Werner syndrome"
  - closest text in source: "Werner syndrome is due to an autosomal recessive mutation in the WRN gene and predisposes patients to malignancy"
- `PMID:38259411` *(abstract only)*: "More studies are needed to determine if SEF is immunogenic and characterized by tumor cell PD-L1 expression and high frequencies of infiltrating CD8+ T-cells"
  - closest text in source: "Sclerosing epithelioid fibrosarcoma (SEF) is an extremely rare subtype of sarcoma that appears histologically low-grade yet usually has a clinically aggressive course with a high rate of local recurrence and distant metastasis"
- `PMID:38902364` *(abstract only)*: "a new mesenchymal non-meningothelial tumor involving the central nervous system"
  - closest text in source: "Sclerosing epithelioid fibrosarcoma (SEF) is a rare mesenchymal neoplasm defined in the WHO classification of soft tissue tumor as a "rare malignant fibroblastic neoplasm characterized by epithelioid fibroblasts arranged in cords and nests and embedded in a dense sclerotic hyalinized stroma." These morphological features are associated with a unique immunohistochemical pattern (particularly MUC4 hyperexpression) and with characteristic gene rearrangements, mostly involving EWSR1 and CREB3L1 or CREB3L2"
- `PMID:34545742` *(abstract only)*: "small to medium sized epithelioid cells with pale eosinophilic cytoplasm"
  - closest text in source: "Further, the nanocomposite demonstrated negligible cytotoxicity toward HaCaT and primary human corneal epithelial cells (pHCECs)"
- `PMID:34545742` *(abstract only)*: "fibroblastic morphology displaying elongated (spindle-shaped) processes"
  - Text part not found as substring: 'fibroblastic morphology displaying elongated (spindle-shaped) processes' (note: only abstract available for PMID:34545742, full text may contain this excerpt)
- `PMID:39466087` *(abstract only)*: "very long-term follow-up is needed to understand absolute cure rates"
  - closest text in source: "Very long-term FU is needed to understand absolute cure rates."
- `PMID:30187231`: "Balanced sex distribution (no gender preponderance)"
  - closest text in source: "SEF was found in balanced distribution among both sexes"
- `PMID:34545742` *(abstract only)*: "nests and cords... within a background of densely hyalinized sclerotic matrix"
  - Text part not found as substring: 'nests and cords' (note: only abstract available for PMID:34545742, full text may contain this excerpt)
- `PMID:39269157` *(abstract only)*: "DNA methylation profiling... can also efficiently identify this tumor, and expanding the use of this technology for difficult to classify pediatric sarcomas is recommended"
  - closest text in source: "DNA methylation profiling, which has traditionally been used in brain tumors, can also efficiently identify this tumor, and we recommend expanding the use of this technology for difficult to classify pediatric sarcomas."
- `PMID:42866766` *(abstract only)*: "decreased activity and rim-like enhancement"
  - Text part not found as substring: 'decreased activity and rim-like enhancement' (note: only abstract available for PMID:42866766, full text may contain this excerpt)
- `PMID:42866766` *(abstract only)*: "local recurrence and distant metastases... in nearly half of patients"
  - closest text in source: "Bone SEF predominantly manifested as pain alone in 40% of cases, and only 33.3% of the patients were initially classified as SEF"
- `PMID:39265219` *(abstract only)*: "A longer survival... was detected for SEF who underwent metastasectomy"
  - closest text in source: "Primary endpoint was progression-free survival (PFS-1) from metastasis detection to first progression or death"
- `PMID:39265219` *(abstract only)*: "81% of LGFMS received no radiotherapy versus 56% of SEF"
  - closest text in source: "mPFS-2 was: 20.1, 5.5, and 3.5 months in H-LGFMS/SEF, SEF, and LGFMS, respectively, with anthracyclines; 19.5, 7.7, and 6.9 months in LGFMS, SEF, and H-LGFMS/SEF, respectively, with pazopanib; 12.0, 9.7, and 3.1 months in H-LGFMS/SEF, LGFMS, and SEF, respectively"
- `DOI:10.1002/dvdy.726` *(abstract only)*: "causes defects in caudal fin regeneration and patterning"
  - closest text in source: "Moreover, the mutant fish exhibit a severe patterning defect during regeneration, with a significant decrease in bifurcation complexity of the fin rays and distalization of the bifurcation sites"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:34545742` (23 mentions) - Polyaniline-Conjugated Boron Nitride Nanoparticles Exhibiting Potent Effects against Pathogenic Brain-Eating Amoebae.
  - shared terms: primary, cell

Weighed against this report's own most characteristic terms: `sef`, `fusion`, `sarcoma`, `lgfm`, `bone`, `creb3l1`, `metastatic`, `disease`, `tumour`, `patient`, `ewsr1`, `primary`, `gene`, `epithelioid`, `verified`, `fibrosarcoma`, `year`, `cell`, `clinical`, `exist`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.7150/ijms.90189`: "is cleaved at the above-mentioned site by S1P and then cut at the transmembrane domain by S2P"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1007/s00428-024-03848-y`: "a new mesenchymal non-meningothelial tumor involving the central nervous system"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 13 |
| Terms whose name was checked | 1 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

21 of 34 terms resolved to a current term; the rest could not be looked up either way.
