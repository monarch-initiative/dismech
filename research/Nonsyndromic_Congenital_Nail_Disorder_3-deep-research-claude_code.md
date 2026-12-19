---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T00:39:20.679516'
end_time: '2026-12-04T00:44:35.123084'
duration_seconds: 314.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Congenital Nail Disorder 3
  mondo_id: MONDO:0007900
  category: Genetic
  causal_genes: PLCD1
  omim_id: OMIM:151600
  synonyms: nail disorder, nonsyndromic congenital, 3, (leukonychia); nail disorder,
    nonsyndromic congenital, type 3; nonsyndromic congenital nail disorder type 3;
    PLCD1 inherited isolated nail anomaly; inherited isolated nail anomaly caused
    by mutation in PLCD1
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
  web_search_requests: 2
  num_turns: 14
  total_cost_usd: 1.0097749550000001
  session_id: 299d8006-4f03-4903-9f97-5a2d59141094
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 43
  retrieval_calls: 41
  assistant_text_blocks: 1
citation_count: 9
reference_validation:
  total_references: 25
  verified: 25
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 2
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:30425913
  - PMID:33786625
  - PMID:21665001
  relevance_assessed: 25
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:11964166
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 8
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 4
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0007900
    reported_labels:
    - 'nonsyndromic congenital nail disorder 3*; OMIM #151600'
    - MONDO
    ontology_label: nonsyndromic congenital nail disorder 3
  labels_variant: 3
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Congenital Nail Disorder 3
- **MONDO ID:** MONDO:0007900 (if available)
- **Causal gene(s):** PLCD1
- **OMIM:** OMIM:151600
- **Synonyms:** nail disorder, nonsyndromic congenital, 3, (leukonychia); nail disorder, nonsyndromic congenital, type 3; nonsyndromic congenital nail disorder type 3; PLCD1 inherited isolated nail anomaly; inherited isolated nail anomaly caused by mutation in PLCD1
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Congenital Nail Disorder 3** covering all of the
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

**Scope note:** This report covers MONDO:0007900 (*nonsyndromic congenital nail disorder 3*; OMIM #151600), which is caused by variants in **PLCD1**. That is the gene for phospholipase C delta-1 (OMIM 602142; HGNC:9060; NCBI Gene 5333; UniProt P51178). It is a different disease from MONDO:0016557 ("leukonychia totalis", Orphanet 2387) and from the syndromic leukonychias. Where those overlap, I say so.

**How the sources were retrieved, and what is missing:** Records came from OLS4 (MONDO and ORDO), the CISMeF mirror of OMIM, KEGG, MeSH, MGI, UniProt, the Europe PMC REST API, and the PMC full texts of PMID 21665001, 30425913 and 33786625. ClinVar, NCBI Gene, HGNC, PubMed and some publisher pages blocked automated access. As a result:
- **No ClinVar classifications** were retrieved.
- **No gnomAD data** was retrieved directly. The one allele frequency below is quoted from a paper.
- **Several 2023–2026 letters** were seen only as titles and metadata.
- **Ontology IDs (HPO, GO, CL, UBERON, NCIT)** are given only where a retrieved source showed them. Otherwise I give term labels only, and the IDs still need to be checked.

---

## 1. Disease information

**Overview.** NDNC3 is an inherited isolated nail anomaly, also called hereditary leukonychia or "porcelain nails". Nail plates are chalky white from birth, usually on all 20 nails, and there are no other skin, hair or systemic findings. MONDO defines it as *"Any inherited isolated nail anomaly in which the cause of the disease is a mutation in the PLCD1 gene"* (MONDO:0007900, via OLS4: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0007900). The OMIM summary (CISMeF mirror) says: *"One of the rare causes of whitening of the nail plate is hereditary leukonychia (summary by Kiuru et al., 2011)"*. It lists inheritance as *"Autosomal dominant; Autosomal recessive"* and the cause as *"mutation in the delta-1 phospholipase C gene (PLCD1, 602142.0001)"* (https://www.cismef.org/page/detail/en/MIM_PH_151600).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0007900 | OLS4 |
| OMIM | #151600 (phenotype); 602142 (gene) | OLS4, CISMeF, UniProt |
| DOID | DOID:0080081. Definition: "characterized by white discoloration of the nails" | MGI (https://www.informatics.jax.org/disease/OMIM:151600) |
| MeSH | C537289 (MONDO xref). C535889 "Leukonychia totalis" also maps to OMIM 151600, with entry terms "Hereditary white nails" and "Porcelain nails" (https://meshb.nlm.nih.gov/record/ui?ui=C535889). KEGG gives C562907 for the NDNC group. | OLS4, MeSH, KEGG |
| UMLS / MedGen / GARD / SNOMED CT | C0544855 / 107463 / 0002555 / 74102009 | OLS4 |
| ICD | ICD-9 703.8 (related); ICD-11 EC22.0 (KEGG, for the NDNC group) | OLS4; KEGG H01307 (https://www.kegg.jp/entry/H01307) |
| Orphanet | No direct MONDO→ORPHA mapping. The closest is ORPHA:2387 "Leukonychia totalis", which UniProt cross-references for this disease. | OLS4 ORDO; UniProt |
| KEGG | H01307 (nonsyndromic congenital nail disorder group: NDNC1 FZD6, NDNC3 PLCD1, NDNC4 RSPO4, NDNC8 COL7A1) | KEGG |

**Synonyms**
- NDNC3; hereditary leukonychia; porcelain nails.
- Leukonychia totalis and/or partialis. Leukonychia striata and punctata are OMIM "included titles".
- Hereditary white nails.
- PLCD1 inherited isolated nail anomaly.
- MONDO also lists the related synonyms "Gorlin-Bushkell-Jensen syndrome" and "leukonychia totalis multiple sebaceous cysts renal calculi". This reflects OMIM's historical inclusion of a family in which leukonychia totalis came with sebaceous cysts and renal calculi (Bushkell and Gorlin 1975, cited in the OMIM text). It is not the classic PLCD1 phenotype.

**Type of evidence.** All of it is aggregated disease-level resources (OMIM, MONDO, Orphanet, MeSH) plus family-based case reports. There are no EHR or registry data.

---

## 2. Etiology

**Causal factor: germline PLCD1 variants (monogenic).** Kiuru et al. (2011) mapped four Pakistani families to 3p21.3–p22 (LOD 5.1) and found PLCD1 mutations in all four. They also showed PLCD1 in the nail matrix and lower activity of a mutant protein (PMID 21665001; https://pmc.ncbi.nlm.nih.gov/articles/PMC3113240). Khan et al. (2018) state: *"To date, the only gene, phospholipase C, δ1 (PLCD1), on chromosome 3p22.2 has been reported to be involved in hereditary leukonychia"* (PMID 30425913).

**Genetic risk factors**
- **Biallelic truncating variants** cause recessive disease.
- **Heterozygous missense variants** cause dominant disease (see §4).
- **Consanguinity** matters in recessive families. Kiuru notes *"Two of the families included consanguineous marriages or other features consistent with recessively inherited leukonychia"* (PMID 21665001).
- **Locus heterogeneity:** an earlier dominant leukonychia family mapped to the type II keratin locus on 12q13 (Norgett et al., as cited in PMID 21665001; the primary paper was not retrieved).

**Environmental risk factors.** None are known. This is a congenital Mendelian trait.

**Protective factors.** None are known for genes or environment.

**Gene–environment interactions.** None are documented. A curated CTD search was not done.

---

## 3. Phenotypes

| Phenotype (HPO label; ID only where retrieved) | Type | Onset | Severity / course | Frequency | Evidence |
|---|---|---|---|---|---|
| **Leukonychia**, total: chalky white, porcelain nails on all 20 nails, including the lunula | Physical sign | Congenital ("present since birth") | Stable for life; does not blanch on pressure | Nearly all affected people (core feature) | PMID 21665001; 30425913 ("Whiteness of the nails involved the entire nail, including the lunula, and was present since birth"); 33786625 |
| **Partial/incomplete leukonychia**: distal nail plate translucent or yellowish | Physical sign | Congenital | Mild variant | Some individuals in a family | PMID 21665001; 30425913 (III-2 only); 30033443 ("complete or partial leukonychia") |
| **Koilonychia** (OMIM HPO term "Concave nail"): spoon-shaped, thin, soft or brittle nails | Physical sign | Childhood | Often improves with age, sometimes back to normal in adulthood | Reported mainly in Chinese and Pakistani dominant families with missense variants | PMID 33786625 ("most of the affected members had koilonychia during their childhood"; "hereditary leukonychia may initially present as koilonychia"); 30003652; 30033443 |
| Brown or hyperpigmented, rough distal nail edges | Physical sign | Childhood | Moves centripetally with age | Single family | PMID 33786625 |
| Normal nail growth rate | — | — | — | Reported | PMID 30425913 ("All 20 nails had normal growth rates") |
| **Absence** of skin, hair, teeth and sweating abnormalities | Negative finding | — | — | Expected | PMID 21665001 ("No other skin, hair, dermatologic, or systemic findings were detected"); 30425913 |
| Trichilemmal (pilar) or sebaceous cysts | Physical sign | Not stated | — | In some PLCD1 families (see §4); OMIM historically included a family with cysts | PMID 41126744 (title: "Familial Trichilemmal Cysts With Leukonychia"); OMIM/Gorlin-Bushkell-Jensen |
| Nephrolithiasis (HP:0000787) | Lab/imaging finding | Adult | — | Historical OMIM family only. Not shown to be PLCD1-related. | CISMeF HPO list; MONDO synonym |

The OMIM-linked HPO list retrieved from CISMeF contains: Leukonychia; Concave nail; Congenital onset; Abnormal hair morphology; Abnormal skin morphology; Nephrolithiasis (HP:0000787); and autosomal dominant and recessive inheritance. Only HP:0000787 had its ID shown, so the other IDs need checking.

**Quality of life.** No validated QoL data exist (EQ-5D, SF-36 and similar were not found). The impact is cosmetic and psychosocial. Koilonychia or brittle nails may cause minor functional problems. One case was found incidentally at a haemangioma visit (PMID 36987828).

---

## 4. Genetic and molecular information

**Gene.** PLCD1 (HGNC:9060; Entrez 5333; OMIM 602142; UniProt P51178).
- Located at 3p22.2, with 15 exons spanning about 22.17 kb, encoding isoforms of 777 or 756 amino acids (PMID 33786625). UniProt's canonical protein is 756 aa (85.7 kDa).
- **Domains (UniProt):** PH domain 21–130; EF-hands 140–175 and 176–211; PI-PLC X-box 296–440; Y-box 492–609; C2 domain 611–737. The catalytic residues are His311 and His356.
- **Function (UniProt):** *"The production of the second messenger molecules diacylglycerol (DAG) and inositol 1,4,5-trisphosphate (IP3) is mediated by activated phosphatidylinositol-specific phospholipase C enzymes."*

**Reported pathogenic variants**

| Variant | Type | Zygosity / inheritance | Population | Reference |
|---|---|---|---|---|
| c.1309C>T, p.Arg437* | Nonsense, in the X-box | Homozygous / AR | Pakistani (Kiuru family A; Mir 2012) | PMID 21665001; 23149345 |
| c.1792-10_1792-1del (written "c.1792-10delTGTAGTGGCC") | 10-bp deletion at the intron 11/exon 12 junction, causing missplicing or frameshift and a premature stop | Homozygous / AR | Pakistani | PMID 21665001 |
| c.2220_2223dupAGAG, p.Ser740Argfs*19 | Frameshift duplication | AR | Pakistani | PMID 23149345; 30425913 |
| Novel splice-altering variant (cDNA not retrieved) | Splicing | AR | Not retrieved. Some sources say a Jordanian family, but I could not confirm this. | Farooq et al. 2012, PMID 22458588 |
| c.1720C>T, p.Ala574Thr | Missense, in the Y-box | Heterozygous / AD | Pakistani | PMID 21665001 |
| c.625T>C, p.Cys209Arg | Missense, in EF-hand 2 | Heterozygous / AD | Pakistani; Pashtun | PMID 21665001; 30425913 (gnomAD frequency given in the paper as 0.00006095) |
| c.1390G>A, p.Glu464Lys | Missense, between the X- and Y-boxes | Heterozygous / AD | Pakistani | PMID 30033443 |
| c.1384G>A, p.Glu462Lys | Missense, exon 9 | Heterozygous / AD (6 affected) | Chinese Han | PMID 33786625 |
| c.770G>A, p.Arg257His | Missense, exon 5 | Heterozygous, sporadic | Chinese | PMID 33786625. **Caution:** UniProt lists R257H only as dbSNP rs933135, not as a disease variant. An earlier paper reported that this variant *increased* enzyme activity about 2-fold in coronary artery spasm (PMID 11980680). Its pathogenicity for leukonychia is therefore doubtful. |
| c.1451A>G (protein change not given) | Missense, exon 9 | Heterozygous; mother to son | Chinese Han | PMID 30003652 |
| Novel homozygous missense | Missense | Homozygous | Middle Eastern | PMID 38179038 (title only) |
| Novel variant | — | Father and daughter | Danish | PMID 36987828 |
| Recurrent heterozygous variant | — | AD | Chinese | PMID 36794559 (title only) |
| Novel variant with trichilemmal cysts | — | "Monoallelic two-hit" | Japanese | PMID 41126744 (title only) |

**Discrepancy to resolve.** UniProt lists Kiuru's dominant variants as p.Thr209Arg and p.Ile574Thr. The papers say p.Cys209Arg and p.Ala574Thr. Shen et al. also attribute a c.1055G>A (p.A285Gfs*70) recessive variant to Kiuru 2011, but the Kiuru tables I retrieved do not contain it. Check both points against the primary papers and ClinVar.

- **ACMG/ClinVar classification:** not retrieved because ClinVar was blocked. None of the case reports read here stated an ACMG class.
- **Germline vs somatic:** leukonychia variants are germline.
- **Mosaicism and cysts:** a mosaic *hotspot* PLCD1 variant detectable in blood is linked to nevus trichilemmocysticus (PMID 40071348). A "recurrent monoallelic mutational mechanism" causes familial trichilemmal cysts (PMID 38963301). A common or rare PLCD1 coding variant is associated with sebaceous cysts in a UK Biobank GWAS: *"5 protein-coding variants… including… PLCD1 for sebaceous cysts"* (PMID 39624183). This suggests PLCD1 is a tumour-suppressor-like gene in follicular cysts, with a second somatic hit in each cyst (PMID 41126744 title: "Per-Cyst Second Hits Support a Monoallelic Two-Hit Mechanism").
- **Functional consequence:** truncating variants cause loss of function, and Kiuru showed lower IP1 production for p.Arg437*. For missense variants, Shen et al. *proposed* a dominant-negative effect: "the missense mutations exert a dominant-negative effect on the wild-type allele". This has not been tested experimentally (PMID 33786625).
- **Genotype–phenotype pattern:** "protein truncation mutations cause the recessive forms, while the autosomal dominant forms are caused by missense mutations" (PMID 30425913). Koilonychia seems to occur with dominant missense variants (PMID 30003652, 30033443, 33786625).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. In the Shen proband, fungal microscopy was negative and serum iron, zinc and Ca²⁺ were normal (PMID 33786625). This excludes common acquired causes of white or spoon-shaped nails.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A germline PLCD1 variant (biallelic truncating, or heterozygous missense) **leads to** loss of PLCδ1 protein or enzyme activity.
   - *Demonstrated* for p.Arg437*: lower IP1 in HEK293 cells, p<0.01 (PMID 21665001).
   - *Inferred, not tested*, for missense variants, possibly through a dominant-negative effect (PMID 33786625).
2. Loss of PLCδ1 activity **results in** less PIP2 hydrolysis into IP3 and DAG in nail matrix keratinocytes. This is *inferred*: only IP1, a downstream metabolite of IP3, was measured. PIP2, IP3 and calcium were not measured directly.
3. Less IP3/Ca²⁺ and DAG/PKC signalling **probably leads to** abnormal terminal differentiation and keratinisation of nail matrix onychocytes. This is *inferred* by analogy with mice:
   - Plcd1-null mouse skin shows "disturbed differentiation of epidermis" (PMID 29793503).
   - Plcd1 acts downstream of Foxn1, which controls hair keratin expression (PMID 17938256: "expression of hair keratins was remarkably decreased in skin of PLC-delta1 knockout mice").
   - Kiuru noted that Foxn1-null nude mice have nail dystrophy and that "Further studies are needed to examine the link between Plcd1 and the nail dystrophy in nude mice".
4. Abnormal keratinisation, probably with retained parakeratotic nuclei or altered keratin composition in the nail plate, **results in** light scattering and an opaque, chalky-white plate (true leukonychia). This is *inferred*: there are no histological studies of PLCD1 patients, and Shen et al. cite only general literature on "hyperkeratosis and parakeratosis from the nail bed to the nail plate".
   - **Branch A, recessive (null alleles):** total leukonychia of all 20 nails.
   - **Branch B, dominant missense:** total or partial leukonychia, often with thin, soft, concave nails in childhood (koilonychia) that improve with age (PMID 33786625).
   - **Branch C, somatic second hit in hair follicle (isthmus) keratinocytes on a monoallelic germline background:** trichilemmal or sebaceous cysts in some families (PMID 41126744, 38963301, 40071348). The mechanism comes from titles and was not checked in full text.
5. There is no systemic involvement, probably because of compensation by other PLC isoforms (Kiuru's hypothesis, PMID 21665001).

**Detail by category**
- **Pathway:** phosphoinositide signalling (PIP2 → IP3 + DAG; IP3-mediated Ca²⁺ release). PLCδ1 is Ca²⁺-sensitive (EF-hand and C2 domains), and its PH domain binds PIP2 specifically, so it is used as a PIP2 probe (PMID 11964166). Suggested GO terms (labels only; IDs not retrieved): phosphatidylinositol phospholipase C activity; phosphatidylinositol-mediated signaling; inositol trisphosphate biosynthetic process; keratinocyte differentiation; keratinization; hair follicle development.
- **Cell types (CL labels):** keratinocyte; nail matrix keratinocyte (onychocyte); hair follicle keratinocyte; dermal papilla cell. The last is from a rabbit DPC model, PMID 42500936.
- **Expression:** immunohistochemistry of fetal nail showed "prominent localization" in the nail matrix and nail bed, with cytoplasmic and membranous staining (PMID 21665001).
- **Immune involvement:** in mice only. Plcd1-KO skin shows "increased dermal cellularity, leukocyte infiltration", and anti-inflammatory treatment reversed the epidermal hyperplasia (PMID 17397799). This has not been seen in patients.
- **Metabolic, epigenetic, omics, single-cell, CRISPR screens:** no disease-specific data were found.

---

## 7. Anatomical structures affected

- **Organ level:** the nails (fingernails and toenails) are the only primary organ, in the integumentary system. Hair follicle cysts are a possible secondary feature in some lineages.
- **Tissues and cells:** nail matrix and nail bed epithelium (keratinocytes), which produce the nail plate (PMID 21665001).
- **Subcellular level (GO-CC labels):** cytoplasm and plasma membrane (immunohistochemistry staining pattern). The PH domain binds PIP2 at the inner leaflet of the plasma membrane.
- **UBERON labels (IDs not retrieved):** nail; nail plate; nail matrix; nail bed; lunula of nail; fingernail; toenail; hair follicle (for cysts).
- **Laterality:** bilateral and symmetric, usually all 20 nails. Toenails can be less affected in some dominant families (PMID 33786625).

---

## 8. Temporal development

- **Onset:** congenital. Whiteness is present at birth (PMID 21665001, 30425913, 33786625). Koilonychia appears in childhood.
- **Course:** chronic and lifelong. Leukonychia is stable. Koilonychia and brown distal edges improve with age, and in one adult the nails became normal: "became normal during adulthood" (PMID 33786625).
- **Stages, remission, critical windows:** no formal stages exist. Partial remission occurs only for the koilonychia component, and it is spontaneous.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (truncating and splice variants) and autosomal dominant (missense variants) (OMIM; PMID 21665001, 30425913).
- **Penetrance:** complete within the reported pedigrees. No formal estimates exist.
- **Expressivity:** variable within families. Some members have total and others partial leukonychia; some have koilonychia (PMID 21665001, 30033443, 33786625).
- **Anticipation:** none.
- **Germline mosaicism:** not reported for leukonychia. Somatic mosaicism is reported for PLCD1-related nevus trichilemmocysticus (PMID 40071348).
- **Founder effects:** p.Arg437* and p.Cys209Arg each recur in unrelated Pakistani families, which suggests a possible regional founder allele, though no haplotype analysis was retrieved (PMID 21665001, 23149345, 30425913).
- **Consanguinity:** important in recessive Pakistani families.
- **Epidemiology:** no prevalence or incidence data exist. Khan et al. called it rare, citing "only five distinct mutations" by 2018 (PMID 30425913). Since 2011, roughly 15 families or sporadic cases have been reported.
- **Populations reported:**
  - Pakistani, including Pashtun: PMID 21665001, 23149345, 30425913, 30033443
  - Chinese Han: PMID 30003652, 33786625, 36794559
  - Middle Eastern: PMID 38179038
  - Danish: PMID 36987828
  - Japanese: PMID 41126744
- **Sex ratio:** both sexes affected (for example, 2 males and 4 females in the Shen pedigree).
- **Carrier frequency:** unknown.

---

## 10. Diagnostics

- **Clinical diagnosis:** congenital, bilateral, porcelain-white nails that do not blanch on pressure, with a positive family history, and no systemic or skin disease.
- **Excluding other causes:** mycology was negative and serum iron, zinc and calcium were normal in PMID 33786625.
- **Genetic testing:**
  - Single-gene PLCD1 sequencing of all 15 exons and splice sites (PMID 30425913).
  - Exome sequencing worked well in families where the cause was unknown (PMID 30033443, 30003652).
  - A genodermatosis or nail panel that includes PLCD1, FZD6, RSPO4, GJB2 and keratin genes is reasonable for the differential diagnosis. This is my suggestion; no GTR panel listing was retrieved.
  - CMA, karyotype, FISH, mtDNA and repeat expansion testing are not indicated.
- **Histopathology and biomarkers:** no disease-specific findings exist in patients.
- **Differential diagnosis:**
  - Acquired leukonychia: trauma, fungal infection, hypoalbuminaemia.
  - Pseudoleukonychia.
  - Syndromic leukonychia: Bart-Pumphrey syndrome (MONDO:0007866); the peeling skin–leukonychia–acral punctate keratoses–cheilitis–knuckle pads syndrome (ORPHA 444138); leukonychia totalis with acanthosis nigricans-like lesions and abnormal hair (ORPHA 210133); FLOTCH syndrome (ORPHA 2045); palmoplantar keratoderma–deafness (ORPHA 2202). These IDs are from the OLS4 searches.
  - Other NDNC types (FZD6, RSPO4, COL7A1; KEGG H01307).
  - Isolated hereditary koilonychia, which "does not progress to leukonychia" (PMID 33786625).
- **Screening:** there is no newborn or population screening. Cascade testing of relatives is possible once a family variant is known.

---

## 11. Outcome and prognosis

- **Survival:** normal life expectancy. No disease-related mortality has been reported, and "Family history was negative for malignancy" (PMID 21665001).
- **Morbidity:** cosmetic. There can be brittle or thin nails in childhood with koilonychia (PMID 30033443). Possible cysts in some lineages need excision.
- **Prognostic factors:** dominant missense genotypes may carry childhood koilonychia that improves over time (PMID 33786625).
- **QoL instruments:** no data.

---

## 12. Treatment

- **No disease-modifying therapy exists.** An oral multivitamin (Theragran Junior) did not help (PMID 33786625).
- **Management:** reassurance, cosmetic camouflage (nail polish), nail care for brittle or koilonychic nails, and surgical excision of symptomatic trichilemmal cysts where present. These are general measures; no trials were retrieved.
- Suggested NCIT intervention labels (IDs not retrieved): Genetic Counseling; Cosmetic procedure; Surgical excision (for cysts).
- **Gene, cell, RNA and targeted therapies, pharmacogenomics, clinical trials (NCT):** none exist. No trials were found.

---

## 13. Prevention

- **Primary and secondary prevention:** not applicable beyond reproductive genetic counseling.
- **Counseling:**
  - For dominant forms, the recurrence risk for each child of an affected parent is 50%.
  - For recessive forms, the risk for each child of two carrier parents is 25%. This matters especially in consanguineous unions.
  - Prenatal or preimplantation testing is technically possible but rarely justified given the benign phenotype.
- **Tertiary prevention:** watch for and excise cysts in families where PLCD1-related cysts have been reported.
- **Vaccines, prophylaxis, public health measures:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring PLCD1 leukonychia in animals was found. An OMIA search was not done.
- **Orthologues:** mouse *Plcd1* (knockouts described below); rabbit PLCD1, studied for hair follicle and dermal papilla function (PMID 42500936).
- The function in hair and skin keratinisation is conserved across mouse, rabbit and human.

---

## 15. Model organisms

| Model | Phenotype | Recapitulation | Reference |
|---|---|---|---|
| Plcd1 knockout mouse (conventional) | Progressive hair loss, epidermal hyperplasia, hair canal occlusion, sebaceous gland hyperplasia and cysts. "A nail phenotype was not described." | Cyst and hair phenotypes overlap with PLCD1 follicular cysts. Leukonychia is not reproduced. | As summarised in PMID 21665001 |
| Plcd1 KO and Foxn1 (nude) comparison | "mice lacking… PLC-delta1… and nude mice show similar hair abnormalities"; "PLC-delta1 is an essential molecule downstream of Foxn1 in normal hair formation" | Mechanistic link to keratin expression | PMID 17938256 (FASEB J 2008) |
| Plcd1 KO skin inflammation | "typical inflammatory phenotypes, including increased dermal cellularity, leukocyte infiltration" | Not seen in patients | PMID 17397799 (BBRC 2007) |
| CRISPR/Cas9 Plcd1 KO mouse | "Homozygous PLCD1-deficient mice (F1) displayed baldness in abdomen and hair sparse in dorsa"; "epidermal hyperplasia and disturbed differentiation of epidermis" | Partial (skin and hair); no nail phenotype reported | PMID 29793503 (J Transl Med 2018) |
| Plcd1/Plcd3 double KO | Embryonic death at E11.5–E13.5 from placental defects | Not relevant to the nails | PMID 16314520 (Mol Cell Biol 2005) |
| PLCD1⁻/⁻ rabbit dermal papilla cells (in vitro) | Impaired DPC function through the HIF-1/MAPK pathway | Hair-follicle biology only | PMID 42500936 (FASEB J 2026) |

- **MGI:** the DO term DOID:0080081 has "Models (0)", so no curated mouse model exists for the disease.
- **Main limitation:** nails in Plcd1 knockout mice have not been characterised. A detailed nail-unit phenotype study of the mutant mice is the main gap in research.

---

### Key references (retrieved this session)
- Kiuru M et al. *Am J Hum Genet* 2011;88:839–44. PMID 21665001. https://pmc.ncbi.nlm.nih.gov/articles/PMC3113240
- Farooq M et al. *Br J Dermatol* 2012;167:946–9. PMID 22458588 (metadata only)
- Mir H et al. *Eur J Dermatol* 2012;22:736–9. PMID 23149345
- Khan AK et al. *Balkan J Med Genet* 2018;21:69–72. PMID 30425913. https://pmc.ncbi.nlm.nih.gov/articles/PMC6231310
- Khan T et al. *J Hum Genet* 2018;63:1071–6. PMID 30033443
- Xue K et al. *J Cosmet Dermatol* 2019;18:912–5. PMID 30003652
- Shen S et al. *Mol Med Rep* 2021;23:413. PMID 33786625. https://pmc.ncbi.nlm.nih.gov/articles/PMC8025461/
- Zhang F et al. *J Dermatol* 2023. PMID 36794559 (metadata only)
- Lieberoth S et al. *Skinmed* 2023. PMID 36987828
- Conway J et al. *JAAD Case Rep* 2024. PMID 38179038 (metadata only)
- Aoki Y et al. *J Dermatol* 2024. PMID 38963301 (metadata only)
- de Kock L et al. *Am J Med Genet A* 2025. PMID 40071348 (metadata only)
- Klein JC et al. *JID Innov* 2025. PMID 39624183
- Lei X et al. *J Dermatol* 2026. PMID 41126744 (metadata only)
- Yousaf A et al. *J Invest Dermatol* 2021. PMID 34116061 (metadata only)
- Mouse and other model papers: PMID 17938256, 17397799, 29793503, 16314520, 42500936
- Other: PMID 11980680 (R257H, coronary spasm); PMID 11964166 (PH domain as a PIP2 probe)
- Database records:
  - OLS4 MONDO: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0007900
  - OMIM 151600 via CISMeF: https://www.cismef.org/page/detail/en/MIM_PH_151600
  - KEGG H01307: https://www.kegg.jp/entry/H01307
  - MeSH C535889: https://meshb.nlm.nih.gov/record/ui?ui=C535889
  - MGI: https://www.informatics.jax.org/disease/OMIM:151600
  - UniProt P51178: https://rest.uniprot.org/uniprotkb/P51178.txt

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 25 |
| On topic | 11 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30425913` *(abstract only)*: "protein truncation mutations cause the recessive forms, while the autosomal dominant forms are caused by missense mutations"
  - closest text in source: "Inheritance pattern is both autosomal dominant and recessive"
- `PMID:33786625` *(abstract only)*: "became normal during adulthood"
  - Text part not found as substring: 'became normal during adulthood' (note: only abstract available for PMID:33786625, full text may contain this excerpt)
- `PMID:21665001` *(abstract only)*: "Family history was negative for malignancy"
  - Text part not found as substring: 'Family history was negative for malignancy' (note: only abstract available for PMID:21665001, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11964166` (2 mentions) - Subcellular localization of phosphatidylinositol 4,5-bisphosphate using the pleckstrin homology domain of phospholipase C delta1.
  - shared terms: none

Weighed against this report's own most characteristic terms: `nail`, `leukonychia`, `plcd1`, `cyst`, `dominant`, `variant`, `hair`, `familie`, `koilonychia`, `disease`, `recessive`, `missense`, `gene`, `cause`, `skin`, `family`, `normal`, `congenital`, `exist`, `ids`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 8 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 4 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0007900` (6 mentions) - the report calls it "nonsyndromic congenital nail disorder 3*; OMIM #151600", "MONDO"; MONDO calls it **nonsyndromic congenital nail disorder 3**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0016557` (1 mention) - the report calls it "leukonychia totalis", Orphanet 2387"; MONDO calls it **leukonychia totalis**
- `HP:0000787` (3 mentions) - the report calls it "Nephrolithiasis"; HP calls it **Kidney stone**, and lists "Nephrolithiasis" among its other names
- `MONDO:0007866` (1 mention) - the report calls it "Syndromic leukonychia: Bart-Pumphrey syndrome"; MONDO calls it **Bart-Pumphrey syndrome**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0007900` - called "nonsyndromic congenital nail disorder 3*; OMIM #151600", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.