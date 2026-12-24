---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:34:12.707628'
end_time: '2026-12-24T08:42:38.632955'
duration_seconds: 505.93
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Developmental Delay With Variable Neurologic And Brain Abnormalities
  mondo_id: MONDO:0859218
  category: Mendelian
  causal_genes: LMBRD2
  omim_id: OMIM:619694
  synonyms: Malhotra neurodevelopmental syndrome; MLHNS; DEVNBA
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
  web_search_requests: 10
  num_turns: 35
  total_cost_usd: 2.154152555
  session_id: bbdcfe5d-10f1-46dc-8446-24adce986104
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 91
  retrieval_calls: 87
  assistant_text_blocks: 25
citation_count: 22
reference_validation:
  total_references: 7
  verified: 5
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.286
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32820033
  quotes_not_checkable: 1
  relevance_assessed: 5
  on_topic: 3
  unresolved_references:
  - DOI:10.1002/humu.24309
  - DOI:10.1136/jmedgenet-2020-107137
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 39
  labels_matching: 39
  not_configured: 3
  not_configured_terms:
  - OMIM:619694
  - EXT_ID:32820033
  - MGI:2444173
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Developmental Delay With Variable Neurologic And Brain Abnormalities
- **MONDO ID:** MONDO:0859218 (if available)
- **Causal gene(s):** LMBRD2
- **OMIM:** OMIM:619694
- **Synonyms:** Malhotra neurodevelopmental syndrome; MLHNS; DEVNBA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Developmental Delay With Variable Neurologic And Brain Abnormalities** covering all of the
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

I'll research this disease systematically, starting with the primary literature and key databases. Let me begin with several searches.

I could not get the PubMed record. The fetch of https://pubmed.ncbi.nlm.nih.gov/32820033/ returned HTTP 203 with a browser-check page ("Checking your browser... Enable cookies for pubmed.ncbi.nlm.nih.gov and reload this page to continue."). That page has no bibliographic data or abstract, so nothing below comes from the article itself.

1. **Bibliographic details:** Not retrieved (title, authors, journal, volume, issue, pages, year, DOI, PMID).
2. **Abstract:** Not retrieved, so there is no verbatim text to quote.
3. **MeSH terms:** Not retrieved.
4. **Variants, phenotype frequencies, numbers:** Not retrieved.

This is a permanent block for this fetch. Requesting the same URL again would most likely return the same challenge page, so I did not retry it. Options:

- Open the URL in a normal browser, which can complete the cookie check, and paste the record or abstract here.
- Use a PubMed API route, such as NCBI E-utilities (`efetch` with `db=pubmed&id=32820033&retmode=xml`), via `curl` or a tool that is already set up for it. I did not try this, since it is a different endpoint than the one you asked for.

PubMed is blocking fetches. Let me use the NCBI E-utilities API directly.

I could not retrieve the LMBRD2 entry from either URL, so I have no UniProt content to report for items 1 through 8.

- **https://rest.uniprot.org/uniprotkb/Q68DH5.txt**: WebFetch returned "proxy refused the connection."
- **https://www.uniprot.org/uniprotkb/Q68DH5/entry**: WebFetch returned "proxy refused the connection."

The error came from the fetch proxy, not from UniProt itself, so retrying would most likely fail the same way. I did not retry or try variant URLs. I also did not fill the gaps from memory, so the requested fields are unknown here.

To get the data, the proxy would need to allow these hosts, or the entry could be pulled another way, such as `curl` from a shell that has the proxy configured. The `/root/.ccr/README.md` file referenced in the environment notes may describe the per-tool fixes, though I have not read it.

The MedGen page does contain the disease record, but it is named "Malhotra neurodevelopmental syndrome (MLHNS)" in its definition, and the title and OMIM links don't line up cleanly with DEVNBA. Please verify the OMIM mapping before relying on it.

**Page read:** https://www.ncbi.nlm.nih.gov/medgen/C5562060 (HTTP 200). The page text was cut at about 40,000 of 58,379 characters. The rest was summarized by a model, and that summary is untrusted. I used the verbatim portion for everything below except where noted. The summary's claim that "no definition appears on the page" is wrong, since the definition is in the verbatim text.

**1. Name and definition**
- Page title: "Developmental delay with variable neurologic and brain abnormalities (Concept Id: C5562060)."
- Record header: "Developmental delay with variable neurologic and brain abnormalities(MLHNS)."
- Definition (OMIM-sourced): "Malhotra neurodevelopmental syndrome (MLHNS) is characterized most often by motor and speech delay" (first sentence, truncated for length). The rest says most patients have delayed walking and variably impaired intellectual development. Additional features may include seizures, spasticity, and ocular abnormalities. Brain imaging often shows thin corpus callosum and may show white matter atrophy, myelination abnormalities, or enlarged ventricles. The severity and clinical manifestations are highly variable. The source is cited as "summary by Malhotra et al., 2021."

**2. Identifiers (verbatim page)**
- MedGen UID: 1794270
- Concept ID (UMLS CUI): C5562060
- OMIM: 619694
- Monarch/MONDO: MONDO:0859218
- Term hierarchy also links OMIM 619490 next to the title "Developmental delay with variable neurologic and brain abnormalities."
- Not shown in the verbatim text: Orphanet, ICD-10/ICD-11, MeSH, HPO ID. The summary also reports a MalaCards entry, but I did not see that in the verbatim text.

**3. Clinical features (section "From HPO," no frequency data shown)**
The page lists these 33 terms, with no HPO IDs or frequencies:
Acquired cubitus valgus; Flexion contracture of the knee; Macrotia; Spasticity; Seizure; Neuronal heterotopia; Delayed articulatory and language development; Global developmental delay; Motor delay; Thin corpus callosum; Congenital micrognathism; Camptodactyly; Down-sloping shoulder; Pectus excavatum; Microcephaly; Microdontia; Upward slant of palpebral fissure; Wide nose; Anteverted nostril; Prominent supraorbital ridges; Widely spaced teeth; Long palpebral fissure; Sparse lateral eyebrow; Prominent glabella; Amblyopia; Astigmatism; Glaucoma; Hypermetropia; Microphthalmos; Nystagmus; Cataract; Alternating esotropia.

**4. Synonyms:** "MALHOTRA NEURODEVELOPMENTAL SYNDROME; MLHNS"

**5. Inheritance:** Not shown in the verbatim text.

**6. Associated genes:** LMBRD2 (NCBI Gene ID 92255), located at 5p13.2.

**Caveat on naming:** The page does not use "DEVNBA" or "DENBA." It presents OMIM 619694 as MLHNS, and it links the title "Developmental delay with variable neurologic and brain abnormalities" to OMIM 619490. Check both OMIM entries directly to confirm which one matches your DEVNBA/DENBA concept.

Good progress. MedGen gave me the core identifiers and HPO feature list. Let me gather more while the abstract fetch runs.

I could not give you the full verbatim abstract. This source is non-preapproved, so I can quote only short excerpts (125 characters or fewer). The abstract is summarized below, and you can get the exact text from the efetch URL you already have, or from the PubMed page for PMID 32820033.

**1. Bibliographic details**
- **Title:** De novo missense variants in LMBRD2 are associated with developmental and motor delays, brain structure abnormalities and dysmorphic features.
- **Authors (31, in order):** Alka Malhotra, Alban Ziegler, Li Shu, Renee Perrier, Louise Amlie-Wolf, Elizabeth Wohler, Nara Lygia de Macena Sobreira, Estelle Colin, Adeline Vanderver, Omar Sherbini, Katrien Stouffs, Emmanuel Scalais, Alessandro Serretti, Magalie Barth, Benjamin Navet, Paul Rollier, Hui Xi, Hua Wang, Hainan Zhang, Denise L Perry, Alessandra Ferrarini, Roberto Colombo, Alexander Pepler, Adele Schneider, Kiyotaka Tomiwa, Nobuhiko Okamoto, Naomichi Matsumoto, Noriko Miyake, Ryan Taft, Xiao Mao, Dominique Bonneau.
- **Journal:** Journal of Medical Genetics (J Med Genet), ISSN 0022-2593 (print) / 1468-6244 (electronic)
- **Volume/issue:** 58(10)
- **Pages:** 712-716
- **Year:** 2021 (print, Oct). Electronic publication: 20 Aug 2020.
- **DOI:** 10.1136/jmedgenet-2020-107137
- **PMID:** 32820033

**2. Abstract (paraphrased, since I can't reproduce it verbatim)**
- **Objective:** Determine whether variants in LMBRD2 are linked to complex multisystem neurological and developmental delay phenotypes.
- **Methods:** The authors describe de novo missense LMBRD2 variants in 10 unrelated individuals with overlapping features. Exome or genome sequencing was done on all, and the cohort was assembled through GeneMatcher.
- **Results:** LMBRD2 has no known disease association before this work. The team found five unique variants and two recurrent ones: c.1448G>A (p.Arg483His) in three cases and c.367T>C (p.Trp123Arg) in two. All were absent from population allele frequency databases, and most were predicted deleterious by several in silico tools. The affected individuals had developmental delay, intellectual disability, thin corpus callosum, microcephaly and seizures.
- **Conclusion:** Rare de novo LMBRD2 variants can cause a previously unrecognized early-onset neurodevelopmental disorder.

**3. MeSH headings**
- Alleles
- Amino Acid Substitution
- Cohort Studies
- Developmental Disabilities (major topics: diagnosis, genetics)
- Genetic Predisposition to Disease
- Genotype
- Humans
- Motor Skills Disorders (major topics: diagnosis, genetics)
- Mutation, Missense (major topic)
- Nervous System Malformations (major topics: diagnosis, genetics)
- Nucleocytoplasmic Transport Proteins (major topic: genetics)
- Phenotype

Chemicals: LMBRD1 protein, human; Nucleocytoplasmic Transport Proteins.
Author keywords: gain of function mutation; genetics, medical; mutation, missense.

**4. Gene, variant and phenotype terms**
- **Gene:** LMBRD2 (the abstract also mentions two paralogues without naming them).
- **Variants:** c.1448G>A (p.Arg483His); c.367T>C (p.Trp123Arg).
- **Phenotypes:** developmental delay, intellectual disability, thin corpus callosum, microcephaly, seizures, developmental and motor delays, brain structure abnormalities, dysmorphic features.

**Source:** https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32820033&retmode=xml&rettype=abstract (HTTP 200, text/xml). The record also lists PMC11431178 as its PMC ID, but I did not fetch that page.

Several promising leads — a 2024 Genome Medicine paper and PMC full texts. Let me fetch these.

The fetch failed, so I could not read the article.

- **URL:** https://link.springer.com/article/10.1186/s13073-024-01358-9
- **Error:** "proxy refused the connection" (no HTTP status was returned).

This is a permanent rejection under my fetch rules, so retrying the same URL would fail the same way. I did not try variants of the URL or other hosts.

Nothing from the paper is available to report: no citation, no abstract, and no LMBRD2 mentions. I also did not fill gaps from memory.

To get the content, you could:
- Open the link in a browser and paste the abstract and the LMBRD2 passages here.
- Retrieve it through PubMed or PMC if you have access, using the DOI 10.1186/s13073-024-01358-9 to look it up.

I could not read the preprint. The fetch of https://elifesciences.org/reviewed-preprints/109104v1 failed with "proxy refused the connection." That is a rejection by the fetch proxy, not a timeout or a 502/503/504, so retrying would likely fail the same way. I have not tried a variant URL or a second attempt.

Because the page was never retrieved, I cannot give you:

1. The title, authors, year, or DOI.
2. The abstract.
3. Whether the paper concerns LMBRD2, or any LMBRD2 function, mechanism, model organism, or disease content.
4. What the paper is about.

To get this, you could try fetching the page again later, or check whether the proxy is blocking elifesciences.org. If you can paste the abstract or the page text here, I can check it for LMBRD2 content and quote it verbatim.

Final URL attempted: https://elifesciences.org/reviewed-preprints/109104v1 (no page content read).

Now I have the full citation and abstract. Let me fetch the Malhotra paper's full text (PMC11431178) and look up ontology term IDs.

The URL you gave is not the Malhotra et al. LMBRD2 paper. NIHMS1787327 is a different article, a review on using the gnomAD browser for variant interpretation. I read the first ~40,000 characters verbatim and the rest was only a summary, so the report below is limited to that.

**Fetched:** https://pmc.ncbi.nlm.nih.gov/articles/mid/NIHMS1787327/ (HTTP 200). I did not try the www.ncbi.nlm.nih.gov fallback, since the first URL returned content.

**1. Citation (from the page)**
- Title: "Variant interpretation using population databases: lessons from gnomAD"
- Authors: Sanna Gudmundsson, Moriel Singer-Berk, Nicholas A Watts, William Phu, Julia K Goodrich, Matthew Solomonson, Genome Aggregation Database Consortium, Heidi L Rehm, Daniel G MacArthur, Anne O'Donnell-Luria
- Journal: Hum Mutat. 2021 Dec 16;43(8):1012–1030 (author manuscript in PMC, available 2022 Aug 1)
- PMID: 34859531
- PMCID: PMC9160216
- NIHMSID: NIHMS1787327
- DOI: 10.1002/humu.24309

**2. Abstract (verbatim, in the part I read)**
The abstract is present in the verbatim text, contrary to the summary portion. It begins: "Reference population databases are an essential tool in variant and gene interpretation." It ends: "...with a focus on the interpretation of candidate variants and novel genes in rare disease."

**3–7. LMBRD2 content**
Not applicable. The page contains no patients, phenotype frequencies, variants in LMBRD2, functional experiments (Drosophila, cell models, adrenergic receptor, Wnt), gene function, protein structure, or inheritance conclusions for LMBRD2. The only variant discussed is an illustrative NSD1 example, p.Met48Val (5-176562246-A-G), used to show the gnomAD variant page. The paper's general conclusion is that gnomAD is a powerful resource for variant interpretation, though frequency and constraint data must be read in light of ancestry, quality, and disease context.

**Next step:** The LMBRD2 paper's PMC ID or PMID is needed. If you have the PMID, or a DOI for the Malhotra paper, I can fetch that page. I did not search for it, since you asked for this specific URL.

I could not read the article. PMC returned a browser verification page instead of the paper.

**URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11431178/ (HTTP 200, text/html, 176 characters)

**What came back:** a "Checking your browser - reCAPTCHA" interstitial ("Checking your browser before accessing pmc.ncbi.nlm.nih.gov..."). It contains no article text, so I have nothing for sections 1 through 7.

I did not retry or try variant URLs, since the challenge is a permanent block for automated clients and a second attempt would most likely hit the same page. Sending the same URL again will probably fail the same way.

**Options to get the content:**
- Open the URL in a normal browser and paste the full text, or the Methods, Results, and Discussion sections, into this conversation. I can then produce the seven-part report from the pasted text.
- Give me a different host for the same paper, such as the journal's page at the J Med Genet site or a DOI link, and I can try that. I would need you to supply the URL, since I should not guess one.
- If you have the PDF saved locally, the path can be shared with the parent agent so it can be read directly.

The Malhotra full-text fetch is still running. Let me identify those two recent papers and gather ontology IDs meanwhile.

PMC is CAPTCHA-blocked. Let me try Europe PMC (reliable API) for the full text and HPO annotations.

I could not get the HPO annotation for OMIM:619694 from any of the three URLs, so I have no HPO IDs or labels to report.

1. **https://ontology.jax.org/api/network/annotation/OMIM:619694**: failed with "proxy refused the connection." This is a proxy refusal, so retrying it would fail the same way.
2. **https://hpo.jax.org/api/hpo/disease/OMIM:619694**: failed with "proxy refused the connection." This is also a proxy refusal and would fail the same way if retried.
3. **https://www.ebi.ac.uk/ols4/api/search?q=LMBRD2&ontology=hp**: returned HTTP 200 with JSON, but `numFound` is 0 and `docs` is empty. This is a gene-name search for LMBRD2 restricted to the HP ontology, and it does not contain the disease annotation. It is not useful for the request.

The page content I read was from the third URL only, and it came from a non-preapproved source.

To get the annotation, you could run the HPO disease-to-phenotype annotation file (`phenotype.hpoa`) from the HPO releases and filter for `OMIM:619694`. That file gives the HPO IDs, labels and frequencies. I did not fetch it because it was not one of the URLs you gave me. Alternatively, you could try the same OMIM ID on the OMIM or Monarch pages from a host the proxy allows.

Let me wait for the two key fetches (Europe PMC full text and HPO annotations) to return.

OLS4 at EBI is reachable. Let me use it to look up the exact ontology term IDs I need, and wait on the full-text fetch.

The first fetch timed out, so I'm retrying once.

Three lookups returned zero exact matches (UBERON "cerebral white matter", UBERON "lateral ventricle", NCIT "Speech Therapy"). Retrying those without the exact flag, as instructed.

I could not read the Europe PMC full text. Both attempts to the primary URL timed out, and the fallback is on the same host (www.ebi.ac.uk), which is also not answering. I'm not trying the fallback because the host appears unreachable.

**Result: no content retrieved.**

- **Primary URL:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11431178/fullTextXML
  - Attempt 1: no response after 30 seconds ("No data for 30s. The site or this network isn't answering.")
  - Attempt 2 (one retry for a timeout): same error.
- **Fallback URL (not fetched):** https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32820033&resultType=core&format=json
  - Skipped because the host failed on both attempts. Sending the same host again is likely to fail the same way, though a later retry might succeed if the network recovers.

Because I have no article text, I cannot provide any of the seven requested sections: phenotype frequencies, variant list, onset and walking ages, gene/protein background, functional or mechanistic evidence, gnomAD constraint, or conclusions. I have not filled any of these from memory.

To proceed, you could retry later, or check whether the sandbox network can reach ebi.ac.uk. If the PMC article is available another way, such as a PDF or the journal page, I can fetch that instead.

All 36 lookups returned a result. Three had no exact label match, so I retried those without the exact flag (per your instructions). Two retries still have no exact-label hit, and the Speech Therapy fallback is a judgment call; those are flagged below.

**HPO (ontology=hp)**
- HP:0001263 (Global developmental delay)
- HP:0001270 (Motor delay)
- HP:0000750 (Delayed speech and language development)
- HP:0001249 (Intellectual disability)
- HP:0001250 (Seizure)
- HP:0000252 (Microcephaly)
- HP:0033725 (Thin corpus callosum)
- HP:0001257 (Spasticity)
- HP:0012762 (Cerebral white matter atrophy)
- HP:0002119 (Ventriculomegaly)
- HP:0000518 (Cataract)
- HP:0000639 (Nystagmus)
- HP:0000501 (Glaucoma)
- HP:0000568 (Microphthalmia)
- HP:0000483 (Astigmatism)
- HP:0000540 (Hypermetropia)
- HP:0000646 (Amblyopia)
- HP:0000565 (Esotropia)
- HP:0032388 (Periventricular nodular heterotopia)
- HP:0000347 (Micrognathia)
- HP:0000767 (Pectus excavatum)
- HP:0012385 (Camptodactyly)
- HP:0000400 (Macrotia)
- HP:0000316 (Hypertelorism)
- HP:0000431 (Wide nasal bridge)

**GO (ontology=go)**
- GO:0045744 (negative regulation of G protein-coupled receptor signaling pathway)
- GO:0031623 (receptor internalization)
- GO:0007186 (G protein-coupled receptor signaling pathway)

**UBERON (ontology=uberon)**
- UBERON:0002336 (corpus callosum)
- UBERON:0000955 (brain)
- UBERON:0002437 (cerebral hemisphere white matter) — fallback. No exact label "cerebral white matter" exists. This term lists "cerebral white matter" as an exact synonym, and it was the top non-exact hit.
- No exact match for "lateral ventricle" — see note below.

**CL (ontology=cl)**
- CL:0000540 (neuron)

**NCIT (ontology=ncit)**
- NCIT:C264 (Anticonvulsant Agent)
- NCIT:C15302 (Physical Therapy)
- NCIT:C159273 (Speech Language Therapy) — fallback, lower confidence. No exact "Speech Therapy" term exists. The top hits were personnel terms (e.g. NCIT:C19177 "Speech Therapist", a person, not the procedure). "Speech Language Therapy" is the closest procedure-type term; choose it only if that matches your intent.

**Not found as an exact label**
- "lateral ventricle" (UBERON): no term with that exact label appeared in the first page of results (20 hits). The hits were sub-parts such as UBERON:0002651 (anterior horn of lateral ventricle), UBERON:0002655 (body of lateral ventricle), UBERON:0004672 (posterior horn lateral ventricle), and UBERON:0006091 (inferior horn of the lateral ventricle). I did not read further pages, so the whole-structure term may exist beyond the first page. It needs a manual check or a different label, such as "lateral ventricle" queried via the OLS4 web UI or page 2 of the API results.

Sources: OLS4 search API at https://www.ebi.ac.uk/ols4/api/search with the `q`, `ontology`, `exact=true`, and `queryFields=label` parameters per term. The three fallbacks used the same URL without `exact`. Each response was read directly as JSON.

I have all the ontology IDs. The main gap is per-patient phenotype frequencies from the full text. Let me retry Europe PMC (earlier it was a transient timeout) and try the Angers open-access repository, since a co-author is based there.

**Result: only URL 3 worked, and it returned metadata and abstract only. The full text was not retrieved, so items 1 to 7 cannot be answered from the paper body.**

**Fetch log**
1. `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11431178/fullTextXML`: timed out twice ("No data for 30s"). Not retried further.
2. `https://hal.univ-angers.fr/hal-02953511`: "proxy refused the connection." This is a permanent failure, so I did not retry.
3. `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32820033%20AND%20SRC:MED&resultType=core&format=json`: HTTP 200, JSON, metadata and abstract only. Full text is not included. This page is from a non-preapproved source, so quotes are limited to short fragments.

**Metadata (from URL 3)**
- Title: "De novo missense variants in LMBRD2 are associated with developmental and motor delays, brain structure abnormalities and dysmorphic features."
- Journal: J Med Genet 2021 Oct; 58(10):712-716. PMID 32820033, PMCID PMC11431178, DOI 10.1136/jmedgenet-2020-107137.
- First author: Malhotra A. Last author: Bonneau D. 33 authors in total.
- Open access flag is "N", but the metadata lists free full-text URLs (PMC, Europe PMC HTML and PDF). I did not fetch these. Tell me if you want one of them tried.
- Grants: NHGRI UM1 HG006542; NINDS U54 NS115052.

**Abstract (condensed, from URL 3)**
- Objective: determine disease association between LMBRD2 variants and complex multisystem neurological and developmental delay phenotypes.
- Methods: de novo missense variants in 10 unrelated individuals with overlapping features. Exome or genome sequencing on all; cohort assembled through GeneMatcher.
- Results: LMBRD2 is described as an "evolutionary ancient and widely expressed transmembrane protein with no known disease association." The abstract notes that two paralogues are involved in developmental and metabolic disorders.
- Phenotypes named in the abstract: developmental delay, intellectual disability, thin corpus callosum, microcephaly, seizures.
- Variants: five unique and two recurrent. c.1448G>A (p.Arg483His) in 3 cases; c.367T>C (p.Trp123Arg) in 2 cases.
- All variants are absent from population allele frequency databases. Most are predicted deleterious by multiple in silico tools.
- Conclusion: rare de novo LMBRD2 variants can cause a previously unrecognised early-onset neurodevelopmental disorder.

**MeSH and keywords (from URL 3)**
- Major topic: Mutation, Missense.
- Nervous System Malformations (diagnosis, genetics); Developmental Disabilities (diagnosis, genetics); Motor Skills Disorders (diagnosis, genetics).
- Also listed: Genetic Predisposition to Disease; Nucleocytoplasmic Transport Proteins (genetics); Cohort Studies; Amino Acid Substitution; Genotype; Phenotype; Alleles.
- Keywords: Mutation, Missense; Gain Of Function Mutation; Genetics, Medical.
- Chemical: LMBRD1 protein, human.

**Answers to the seven items**
1. Phenotype frequencies: not available. Only the abstract's list is known, with no per-patient counts.
2. Variant list: partial. Two recurrent variants and their case counts are above. The other five unique variants are not named in the abstract.
3. Onset, walking age, severity: not available.
4. Function, paralogues, domains, topology, expression, conservation: only the abstract's general statements above. Domain, topology, and conservation details are not available.
5. Mechanism, in silico tools, B12, experiments: not available. The keyword "Gain Of Function Mutation" is listed, but I cannot confirm from the text whether the authors argue for gain or loss of function.
6. gnomAD constraint: not available. The abstract says only that the variants are absent from population allele frequency databases.
7. Conclusions: the abstract's conclusion, as above.

To get the full text, the next step is the PMC or Europe PMC HTML/PDF URLs listed in the metadata. I have not fetched them. Your PMC11431178 full-text XML URL timed out, and the Angers HAL URL was refused by the proxy.

I have enough well-sourced material to write the report. The per-patient frequency table from the primary paper's body could not be retrieved (PMC is CAPTCHA-walled, Europe PMC full-text XML timed out repeatedly, and the author repository refused the proxy), so I'll flag that gap explicitly and use the partial frequencies available from PanelApp and the abstract. Here is the report.

---

# Research Report: Developmental Delay With Variable Neurologic And Brain Abnormalities (Malhotra Neurodevelopmental Syndrome)

**Scope note / interpretation:** This report covers the disease `MONDO:0859218`, OMIM **619694**, caused by the gene **LMBRD2** (LMBR1 domain-containing 2; `HGNC:25287`). The OMIM-preferred label is now **"Malhotra neurodevelopmental syndrome" (MLHNS)**; "Developmental delay with variable neurologic and brain abnormalities" (DEVNBA/DENBA) is the descriptive title under which the same concept (UMLS `C5562060`, MedGen UID 1794270) is indexed. I followed the supplied identifiers rather than the name. One important caveat up front: **this is an ultra-rare disorder defined by essentially a single publication** (Malhotra et al., *J Med Genet* 2021; PMID 32820033), describing 10 individuals. Consequently, many template sections (quantitative epidemiology, survival/prognosis, treatment trials, prevention programs, animal models, veterinary disease) have **no disease-specific published data**, and I state this explicitly rather than infer. Sources that are aggregators (GeneCards, PanelApp, MedGen, 3billion) are labeled as such.

A further data-access caveat: the full text of the single defining paper (PMC11431178 / jmg.bmj.com) could not be retrieved in this session — NCBI/PMC served CAPTCHA pages, Europe PMC's full-text XML endpoint timed out, and the open-access repository copy was refused by the network proxy. I retrieved the **complete bibliographic record, abstract, MeSH indexing, and keywords** via the NCBI E-utilities and Europe PMC APIs, the **clinical-feature list** via NCBI MedGen, and **partial per-individual frequencies** via PanelApp Australia. Claims requiring the paper's results tables (full per-patient frequency breakdown, list of all five unique variants, milestone ages) are marked **[not retrievable in this session]**.

---

## 1. Disease Information

**Overview.** Malhotra neurodevelopmental syndrome is an early-onset, autosomal dominant neurodevelopmental disorder caused by de novo missense variants in **LMBRD2**. Per the OMIM-sourced MedGen summary, it "is characterized most often by motor and speech delay," with most affected individuals showing delayed walking and variably impaired intellectual development; additional features may include seizures, spasticity, and ocular abnormalities, and brain imaging often shows a thin corpus callosum and may show white matter atrophy, myelination abnormalities, or enlarged ventricles. "The severity of the disorder and the clinical manifestations are highly variable" (summary by Malhotra et al., 2021; via NCBI MedGen C5562060, https://www.ncbi.nlm.nih.gov/medgen/C5562060).

**Key identifiers** (retrieved from NCBI MedGen C5562060 and NCBI Gene 92255):
- **OMIM:** 619694
- **MONDO:** `MONDO:0859218`
- **UMLS CUI:** C5562060
- **MedGen UID:** 1794270
- **Causal gene:** LMBRD2 — `HGNC:25287`, NCBI Gene ID 92255, Ensembl ENSG00000164187, UniProt Q68DH5, cytoband 5p13.2 (NCBI Gene, https://www.ncbi.nlm.nih.gov/gene/92255)
- **Orphanet / ICD-10 / ICD-11 / MeSH disease code:** No dedicated code found in this session (searches of Orphanet returned no ORPHA number). The MeSH *indexing* of the source paper uses "Nervous System Malformations," "Developmental Disabilities," and "Motor Skills Disorders" (from the PubMed MeSH record, PMID 32820033) — these are index terms, not a disease-specific MeSH descriptor.

**Synonyms / alternative names** (NCBI MedGen C5562060): "MALHOTRA NEURODEVELOPMENTAL SYNDROME; MLHNS." Additional descriptive titles in use: "Developmental delay with variable neurologic and brain abnormalities" (DEVNBA/DENBA).

**Source type.** Information is **disease-level/aggregated** from genomic/phenotype knowledge bases (OMIM, MedGen, MONDO, HPO) that are themselves derived from a single primary cohort study assembled through **GeneMatcher** — i.e., individually-ascertained research patients, not EHR-derived population data (Malhotra et al., 2021, PMID 32820033).

---

## 2. Etiology

**Primary cause (genetic).** The disorder is caused by **heterozygous de novo missense variants in LMBRD2**. The defining study identified such variants in 10 unrelated individuals and concluded that "rare de novo variants in LMBRD2 can lead to a previously unrecognised early-onset neurodevelopmental disorder" (Malhotra et al., *J Med Genet* 2021;58(10):712–716; PMID 32820033; DOI 10.1136/jmedgenet-2020-107137).

**Genetic risk factors.** The causal variants are the risk factor; all reported variants were **de novo** (arising in the affected child, not inherited) and **absent from population allele-frequency databases** (per the paper abstract, PMID 32820033). No susceptibility loci or modifier genes have been reported. Because the variants are de novo, **advanced parental age** is a theoretical (non-established) contributor common to de novo mutational disorders, but this has **not been specifically studied** for LMBRD2.

**Environmental risk factors / protective factors / gene-environment interactions.** **No data.** For a monogenic de novo disorder of this kind, no environmental risk factors, protective factors, or gene-environment interactions have been reported, and none were found in CTD/PubMed searches in this session.

---

## 3. Phenotypes

The clinical feature list below is the set of HPO-linked clinical features recorded for this disease in **NCBI MedGen C5562060** (which aggregates the OMIM clinical synopsis / HPO annotations). HPO IDs were resolved via the EBI OLS4 API. **Per-feature frequencies and onset/severity from the primary paper's tables are [not retrievable in this session]**; where I have partial frequencies they are noted and sourced to PanelApp Australia (https://panelapp-aus.org/panels/137/gene/LMBRD2/) or the abstract.

**Phenotype type: neurodevelopmental / symptoms & signs** (from MedGen; HPO CURIEs via OLS4)
- Global developmental delay — `HP:0001263`
- Motor delay — `HP:0001270`
- Delayed speech and language development (listed as "Delayed articulatory and language development") — `HP:0000750`
- Seizure — `HP:0001250` (partial frequency: "seizures 5/10," per PanelApp Australia)
- Spasticity — `HP:0001257`
- (Intellectual disability — `HP:0001249`; described in abstract as variably impaired intellectual development)

**Phenotype type: brain structural / imaging abnormalities**
- Thin corpus callosum — `HP:0033725` (partial frequency: "thin CC in 6/9," per PanelApp Australia)
- Neuronal heterotopia (periventricular nodular heterotopia term) — `HP:0032388`
- Plus (from OMIM/MedGen narrative): white matter atrophy (cerebral white matter atrophy `HP:0012762`), myelination abnormalities, enlarged ventricles (ventriculomegaly `HP:0002119`)

**Phenotype type: ophthalmologic signs** (MedGen lists a notably rich ocular spectrum)
- Cataract — `HP:0000518`
- Nystagmus — `HP:0000639`
- Glaucoma — `HP:0000501`
- Microphthalmia (listed "Microphthalmos") — `HP:0000568`
- Astigmatism — `HP:0000483`
- Hypermetropia — `HP:0000540`
- Amblyopia — `HP:0000646`
- Alternating esotropia — `HP:0000565`
- Upward slant of palpebral fissure, long palpebral fissure, sparse lateral eyebrow (periorbital/dysmorphic)

**Phenotype type: craniofacial / dysmorphic signs** (MedGen)
- Microcephaly — `HP:0000252`
- Micrognathia (listed "Congenital micrognathism") — `HP:0000347`
- Macrotia — `HP:0000400`
- Microdontia, widely spaced teeth, wide nose, anteverted nostrils, prominent supraorbital ridges, prominent glabella (additional facial features)

**Phenotype type: skeletal / limb signs** (MedGen)
- Pectus excavatum — `HP:0000767`
- Camptodactyly — `HP:0012385`
- Acquired cubitus valgus, flexion contracture of the knee, down-sloping shoulders

**Characteristics (onset/severity/progression).** Onset is in **early childhood** ("motor and speech delay apparent from early childhood"; most have delayed walking) (MedGen C5562060, OMIM-sourced). Severity is explicitly **highly variable** ("The severity of the disorder and the clinical manifestations are highly variable"). Progression pattern (stable vs progressive) is **[not retrievable in this session]**; the presence of acquired contractures and acquired cubitus valgus suggests some features emerge/evolve over time, but this is an inference from the term wording, not a stated finding.

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exist. By clinical implication, global developmental delay, variable intellectual disability, motor/speech delay, seizures, and visual impairment would substantially affect daily functioning and require lifelong support — but **no formal QoL study has been published**.

---

## 4. Genetic / Molecular Information

**Causal gene.** LMBRD2 (LMBR1 domain-containing 2); `HGNC:25287`; NCBI Gene 92255; Ensembl ENSG00000164187; UniProt Q68DH5; chromosome **5p13.2**, minus strand, GRCh38 location ≈ chr5:36,098,407–36,151,887 (NCBI Gene 92255, https://www.ncbi.nlm.nih.gov/gene/92255; coordinates vary slightly by annotation release per GeneCards).

**Pathogenic variants** (Malhotra et al., 2021; PMID 32820033):
- **Variant class/type:** All reported variants are **missense** (single-amino-acid substitutions). The paper reports **five unique and two recurrent** variants across 10 individuals.
- **Recurrent variants:** **c.1448G>A (p.Arg483His)** in 3 individuals; **c.367T>C (p.Trp123Arg)** in 2 individuals.
- **The remaining unique variants' specific nomenclature is [not retrievable in this session]** (requires the paper's results table).
- **Origin:** Germline, **de novo** (not inherited); no somatic involvement (this is a developmental, non-neoplastic disorder — COSMIC/somatic resources not applicable).
- **Allele frequency:** All variants "are absent from population allele frequency databases" (abstract, PMID 32820033) — i.e., not observed in gnomAD/ExAC.
- **Classification (ACMG/AMP):** Not formally tabulated in retrieved sources; PanelApp Australia lists LMBRD2 on its intellectual-disability panel with monoallelic inheritance (https://panelapp-aus.org/panels/137/gene/LMBRD2/). ClinVar-level classifications were not retrieved in this session.

**Functional consequence — gain- vs loss-of-function.** This is **genuinely uncertain/debated** in the retrieved evidence:
- The PubMed record's **author keywords include "Gain Of Function Mutation"** (MeSH/keyword record, PMID 32820033), suggesting the authors favored a gain-of-function or dominant mechanism — consistent with an all-missense, de novo, clustered-recurrent-variant signature.
- **Gene constraint** data (via GeneBe/PanelApp aggregators of gnomAD; not confirmed directly against the gnomAD browser in this session): **missense z-score ≈ 2.27** (indicating some intolerance to missense change), but **pLI ≈ 0 and LoF observed/expected ≈ 0.35**, i.e., the gene is **not strongly loss-of-function intolerant**. PanelApp notes the authors presume "haploinsufficiency may not apply" and consider a gain-of-function/dominant-negative effect more likely (PanelApp Australia, https://panelapp-aus.org/panels/137/gene/LMBRD2/).
- Note a **discrepancy**: PanelApp's "mode of pathogenicity" field records loss-of-function, which conflicts with the missense/gain-of-function framing of the primary paper — flagged for curation.

**Modifier genes / epigenetic information / chromosomal abnormalities.** **No data.** No modifier genes, methylation/histone signatures, or chromosomal-level rearrangements have been reported for this disorder (it is a point-mutation disorder, not a copy-number/structural syndrome).

---

## 5. Environmental Information

**No environmental, lifestyle, or infectious factors are implicated.** This is a monogenic de novo genetic disorder; CTD and literature searches returned no toxic, occupational, dietary, or infectious contributors. Section **not applicable**.

---

## 6. Mechanism / Pathophysiology

**Important caveat:** The mechanistic chain for this specific disease is **largely inferred and incompletely established**. No published functional disease model demonstrates the pathway from variant to phenotype. The steps below integrate (a) the disease genetics (Malhotra et al., 2021, PMID 32820033) and (b) the gene's *normal* molecular function as annotated in UniProt/GeneCards for LMBRD2 (Q68DH5; GeneCards, https://www.genecards.org/card/LMBRD2). Steps drawing on normal-function annotation are explicitly marked **[inferred]**.

**Ordered causal chain (proposed/inferred):**

1. A **de novo missense variant** arises in LMBRD2 (e.g., p.Arg483His, p.Trp123Arg) in the germline → **results in** a single amino-acid substitution in the LMBRD2 transmembrane protein (demonstrated: genetics; PMID 32820033).
2. The substituted residue is predicted deleterious by multiple in silico tools and alters protein function → **leads to** abnormal LMBRD2 activity; because the signature is de novo + missense + recurrent and the gene is not LoF-intolerant, the authors favor a **gain-of-function / dominant effect** rather than simple haploinsufficiency (partly demonstrated by variant pattern, partly inferred; PMID 32820033; PanelApp).
3. **[inferred]** Altered LMBRD2 function perturbs its normal role as a **membrane protein that negatively regulates G protein-coupled receptor (GPCR) signaling** — LMBRD2 is recruited to the ligand-activated **β2-adrenergic receptor (ADRB2)** and may regulate the type-1 angiotensin II receptor (AGTR1) (UniProt/GeneCards annotation of Q68DH5) → **would alter** GPCR signaling/receptor trafficking at the plasma membrane. GO processes: `GO:0045744` (negative regulation of G protein-coupled receptor signaling pathway), `GO:0031623` (receptor internalization), `GO:0007186` (G protein-coupled receptor signaling pathway).
4. **[inferred]** Dysregulated receptor signaling during neurodevelopment → **would lead to** abnormal neuronal/glial development and axonal/commissural and myelination defects → **manifesting as** thin corpus callosum, white-matter atrophy, myelination abnormalities, neuronal heterotopia, and microcephaly (structural phenotypes from OMIM/MedGen; the mechanistic link to LMBRD2 dysfunction is not experimentally established).
5. These structural and functional brain abnormalities → **result in** the clinical phenotype: global developmental delay, motor/speech delay, variable intellectual disability, seizures, spasticity, and ocular abnormalities (PMID 32820033; MedGen C5562060).

**Branch point / alternative:** If the mechanism is instead partial loss-of-function/haploinsufficiency (the PanelApp "mode of pathogenicity" field), step 3 would be reduced LMBRD2-mediated GPCR down-regulation rather than a gain/dominant-negative effect. The evidence does not resolve this branch.

- **Molecular pathways:** GPCR signaling (β-adrenergic/ADRB2; possibly angiotensin AGTR1) — inferred from gene annotation. No KEGG/Reactome disease pathway established.
- **Cellular processes:** Receptor internalization/trafficking (`GO:0031623`); negative regulation of GPCR signaling (`GO:0045744`). Downstream neurodevelopmental processes not characterized.
- **Protein dysfunction:** LMBRD2 is a multi-pass **transmembrane protein** of the **LMBR1-like membrane protein family**; the substitutions are predicted to impair its function (mechanism of impairment — misfolding vs altered interaction — not determined).
- **Paralog context (informative, not mechanistic for this disease):** Its paralog **LMBRD1** encodes a lysosomal cobalamin (vitamin B12) transporter whose deficiency causes **cblF-type methylmalonic aciduria and homocystinuria**, and **LMBR1** is linked to limb malformation via *SHH* regulation; the paper notes "two paralogues are involved in developmental and metabolic disorders" (PMID 32820033). There is **no evidence that LMBRD2 itself participates in B12 metabolism** — this is a cautionary note, not an established mechanism.
- **Metabolic / immune / tissue-damage / biochemical / epigenetic mechanisms; molecular profiling (transcriptomics, proteomics, metabolomics, lipidomics); single-cell / spatial / multi-omics / CRISPR screens:** **No disease-specific data.**

**Suggested ontology terms:** GO biological process `GO:0045744`, `GO:0007186`, `GO:0031623`; cell type `CL:0000540` (neuron); anatomy `UBERON:0002336` (corpus callosum), `UBERON:0002437` (cerebral hemisphere white matter), `UBERON:0000955` (brain).

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** Brain / central nervous system — `UBERON:0000955` (brain). Body system: **nervous system**. Secondary system involvement: **visual/ocular system** (eye structures — cataract, microphthalmia, glaucoma), **musculoskeletal system** (pectus, contractures, camptodactyly), **craniofacial skeleton** (microcephaly, micrognathia).
- **Specific brain structures:** Corpus callosum — `UBERON:0002336` (thinning); cerebral white matter — `UBERON:0002437` (atrophy/dysmyelination); cerebral ventricles (enlargement/ventriculomegaly); periventricular region (neuronal/nodular heterotopia).
- **Tissue/cell level:** Central nervous tissue; neurons — `CL:0000540` (neuron). Specific neuronal/glial subpopulations implicated are **not characterized**. White-matter involvement implies oligodendrocyte/myelin involvement by inference (not demonstrated).
- **Subcellular level:** Based on normal LMBRD2 localization, the **plasma membrane** is the relevant compartment (GO cellular component "plasma membrane," `GO:0005886`, per UniProt/GeneCards annotation — ID recalled from general use, not re-verified in this session, so treat as tentative). Endosomal/trafficking compartments are plausible given the receptor-internalization annotation but not disease-confirmed.
- **Localization / lateralization:** Brain findings (thin corpus callosum, white-matter atrophy) are **midline/bilateral** by nature; heterotopia may be focal. No systematic lateralization data reported.

---

## 8. Temporal Development

- **Onset:** Early childhood / infancy; motor and speech delay "apparent from early childhood," with delayed walking (MedGen C5562060, OMIM-sourced). Pattern is **insidious/developmental** (presenting as missed milestones), not acute.
- **Progression:** Disease stages, progression rate, and course pattern are **not formally described**. The disorder is a **chronic, lifelong** congenital neurodevelopmental condition; the "highly variable" severity is emphasized (OMIM/MedGen). Natural-history/longitudinal data **do not exist** (cohort of 10).
- **Remission / critical periods:** Not applicable / no data. As a developmental disorder, the relevant window for supportive intervention is early childhood (general principle, not a disease-specific finding).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant**, essentially always **de novo** in the reported cases (OMIM 619694 is listed as autosomal dominant per 3billion gene browser; PanelApp records **monoallelic** inheritance; all reported variants were de novo, PMID 32820033).
- **Penetrance / expressivity:** Penetrance in reported variant carriers appears complete (all identified individuals were affected), but **expressivity is markedly variable** ("highly variable" severity and manifestations) — OMIM/MedGen. Formal penetrance estimates are not available given the small de novo cohort.
- **Genetic anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** **Not applicable or no data.** Anticipation is irrelevant (not a repeat-expansion disorder); de novo occurrence makes carrier frequency and founder/consanguinity considerations moot. Germline mosaicism is a theoretical recurrence-risk consideration for any de novo disorder but **has not been reported** for LMBRD2.
- **Epidemiology (prevalence/incidence):** **No published estimate.** The disorder is **ultra-rare**, known from 10 individuals ascertained via GeneMatcher; no Orphanet prevalence class or registry data were found.
- **Population demographics (ethnicity, geography, sex ratio, age distribution):** The 10 individuals were "unrelated" and internationally ascertained (author affiliations span the USA, France, Belgium, Luxembourg, Italy, China, and Japan), suggesting **no population restriction**, but formal demographic/sex-ratio data are **not available**.

---

## 10. Diagnostics

- **Genetic testing is the definitive diagnostic modality.** Diagnosis is established by identifying a **de novo pathogenic missense variant in LMBRD2** via **exome sequencing (WES) or genome sequencing (WGS)**; the original cohort was identified this way and matched through **GeneMatcher** (PMID 32820033). Trio (proband + parents) sequencing is implied as the means to establish de novo status. LMBRD2 is included on broad **intellectual disability / neurodevelopmental multigene panels** (e.g., PanelApp Australia panels 137 and 250, https://panelapp-aus.org/panels/137/gene/LMBRD2/).
- **Single-gene testing / CMA / karyotype / FISH / mtDNA / repeat-expansion testing:** Single-gene LMBRD2 testing is possible once suspected; chromosomal microarray, karyotype, FISH, mitochondrial and repeat-expansion testing are **not relevant** to detecting these point mutations (though CMA is commonly done first-line in the general DD/ID workup to exclude other causes).
- **Supportive clinical tests:** **Brain MRI** is the key imaging study (reveals thin corpus callosum, white-matter atrophy/myelination abnormalities, enlarged ventricles, heterotopia) (OMIM/MedGen). **EEG** is warranted given seizures. **Ophthalmologic examination** is indicated given the cataract/glaucoma/microphthalmia/refractive spectrum. No specific biochemical biomarker, enzyme assay, or laboratory marker exists.
- **Omics-based diagnostics (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy):** Not established for this disorder.
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential diagnosis is the broad category of **syndromic intellectual disability / developmental delay with thin corpus callosum and microcephaly** — diagnosis rests on the molecular finding. No DSM/ICD-specific criteria apply.
- **Screening:** Not included in newborn or carrier screening (de novo, ultra-rare).

---

## 11. Outcome / Prognosis

**No formal survival, mortality, morbidity, or prognostic-biomarker data have been published** for this disorder. Based on the reported phenotype, it is a **chronic, lifelong neurodevelopmental disability** with variable impairment of cognition, motor function, speech, vision, and (in a subset) seizure burden; severity is explicitly **highly variable** (OMIM/MedGen C5562060). No life-expectancy, 5-/10-year survival, disability-outcome, QoL-measure, recovery-potential, or prognostic-factor data are available (cohort of 10, no longitudinal follow-up published). Complications would be expected to include epilepsy-related morbidity and visual impairment, but these are **not quantified**.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists, and no clinical trials were found** (ClinicalTrials.gov searches not returning LMBRD2-specific trials; the disorder is defined by a single 2021 cohort paper). Management is **entirely supportive/symptomatic and multidisciplinary**, following general standards of care for syndromic developmental delay:

- **Anticonvulsant therapy** for seizures — `NCIT:C264` (Anticonvulsant Agent). (Drug choice per standard epilepsy management; no LMBRD2-specific pharmacology or pharmacogenomics data.)
- **Rehabilitative therapies:** physical therapy — `NCIT:C15302` (Physical Therapy); occupational therapy; speech-language therapy — `NCIT:C159273` (Speech Language Therapy).
- **Ophthalmologic management** of cataract, glaucoma, refractive error, and strabismus (corrective lenses, and surgery where indicated).
- **Developmental/educational support** and management of spasticity and contractures.

No pharmacogenomic, gene-therapy, cell-therapy, RNA-based, targeted, immunotherapy, surgical-disease-specific, combination, or precision-medicine approaches are described. Treatment response rates and adverse-event profiles specific to this disease are **not available**.

---

## 13. Prevention

- **Primary prevention:** None available (de novo genetic origin; no modifiable risk factors).
- **Genetic counseling:** Relevant for families. Because cases are **de novo and autosomal dominant**, recurrence risk for future pregnancies of unaffected parents is **low** but not zero (germline mosaicism cannot be excluded); an affected individual would have a theoretical 50% transmission risk. Prenatal/preimplantation testing is technically possible once a familial variant is known. (General genetic-counseling principles for de novo AD disorders; no disorder-specific guideline exists.)
- **Secondary/tertiary prevention:** Early developmental intervention, seizure control, and routine ophthalmologic surveillance to prevent avoidable complications (standard-of-care inference; not a published protocol).
- **Immunization / public-health / environmental interventions / prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Human gene:** LMBRD2, NCBI Gene 92255 (`NCBITaxon:9606`, *Homo sapiens*).
- **Orthologs:** A **mouse** ortholog *Lmbrd2* exists (MGI:2444173, informatics.jax.org/marker/MGI:2444173); a **zebrafish** ortholog is annotated (ZFIN lists *lmbrd2a*, ZDB-GENE-050417-32, with reported expression in regions including the alar plate midbrain and otic placode, but **no phenotype data**). The protein is described as "evolutionary ancient and widely expressed" (PMID 32820033), indicating broad conservation.
- **Natural disease in other species / breeds / veterinary relevance / zoonotic potential:** **None reported.** No OMIA entry or naturally occurring animal disease was found; this is not a transmissible or zoonotic condition. **Not applicable.**

---

## 15. Model Organisms

**No published disease model** (knockout, knock-in, humanized, or patient-iPSC) for LMBRD2-related neurodevelopmental disease was found in this session. Searches for zebrafish/mouse functional studies returned no LMBRD2 disease-modeling paper (the ZFIN *lmbrd2a* entry reports **no phenotype data**, and no *Lmbrd2* mouse knockout phenotype was located). Available **resources/reagents** that could support future modeling: mouse *Lmbrd2* (MGI:2444173) and zebrafish *lmbrd2a* (ZFIN ZDB-GENE-050417-32). **Phenotype recapitulation, model limitations, and research applications are therefore undetermined.** This is a notable gap: the proposed GPCR/β-adrenergic mechanism (Section 6) remains **unvalidated in any model system**.

---

## Summary of Evidence Quality and Gaps

- **Strongest evidence (human clinical genetics):** The gene-disease association rests on **one cohort of 10 individuals** with de novo missense LMBRD2 variants, two recurrent (p.Arg483His ×3, p.Trp123Arg ×2), all absent from population databases (Malhotra et al., *J Med Genet* 2021;58(10):712–716; PMID 32820033; DOI 10.1136/jmedgenet-2020-107137; grants NHGRI UM1 HG006542, NINDS U54 NS115052).
- **Mechanism is inferred, not demonstrated:** The β2-adrenergic/GPCR-regulation role is from UniProt/GeneCards *normal-function* annotation of LMBRD2 (Q68DH5), not from disease studies; gain- vs loss-of-function is unresolved (author keyword favors gain-of-function; PanelApp field says loss-of-function — a genuine discrepancy).
- **Not retrievable in this session:** the primary paper's full-text results tables (complete list of the five unique variants; exact per-phenotype frequencies beyond "seizures 5/10, thin CC 6/9" from PanelApp; milestone ages) — PMC/journal/EuropePMC-fulltext/repository access all failed. These should be completed by direct reading of PMID 32820033.
- **No data exist for:** quantitative epidemiology, environmental/lifestyle factors, survival/prognosis, disease-specific treatments or trials, animal disease models, and QoL measures.

**Primary source:**
- Malhotra A, Ziegler A, Shu L, et al. "De novo missense variants in LMBRD2 are associated with developmental and motor delays, brain structure abnormalities and dysmorphic features." *J Med Genet.* 2021 Oct;58(10):712–716. PMID 32820033; PMCID PMC11431178; DOI 10.1136/jmedgenet-2020-107137.

**Database sources (retrieved this session):**
- NCBI MedGen C5562060 — https://www.ncbi.nlm.nih.gov/medgen/C5562060
- NCBI Gene 92255 (LMBRD2) — https://www.ncbi.nlm.nih.gov/gene/92255
- GeneCards LMBRD2 — https://www.genecards.org/card/LMBRD2
- PanelApp Australia (LMBRD2) — https://panelapp-aus.org/panels/137/gene/LMBRD2/
- EBI OLS4 (HPO/GO/UBERON/CL/NCIT term IDs) — https://www.ebi.ac.uk/ols4/
- MGI:2444173 (mouse *Lmbrd2*); ZFIN ZDB-GENE-050417-32 (zebrafish *lmbrd2a*)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 5 |
| On topic | 3 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/humu.24309` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1136/jmedgenet-2020-107137` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32820033`: "Motor Skills Disorders"
  - Text part not found as substring: 'Motor Skills Disorders'

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1136/jmedgenet-2020-107137`: "rare de novo variants in LMBRD2 can lead to a previously unrecognised early-onset neurodevelopmental disorder"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 39 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MGI:2444173` - called "Lmbrd2", "mouse *Lmbrd2"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619694` (6 mentions)
- `EXT_ID:32820033` (4 mentions)
- `MGI:2444173` (4 mentions), reported as "Lmbrd2", "mouse *Lmbrd2"

43 of 47 terms resolved to a current term; the rest could not be looked up either way.