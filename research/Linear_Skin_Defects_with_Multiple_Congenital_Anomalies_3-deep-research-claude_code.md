---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:20:45.097635'
end_time: '2026-12-05T01:24:37.908804'
duration_seconds: 232.81
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Linear Skin Defects with Multiple Congenital Anomalies 3
  mondo_id: MONDO:0010494
  category: Mendelian
  causal_genes: NDUFB11
  omim_id: OMIM:300952
  synonyms: linear skin defects with multiple congenital anomalies 3, X-linked dominant;
    linear skin defects with multiple congenital anomalies type 3; NDUFB11 microphthalmia
    with linear skin defects syndrome; microphthalmia with linear skin defects syndrome
    caused by mutation in NDUFB11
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
  web_search_requests: 16
  num_turns: 23
  total_cost_usd: 1.0990049499999999
  session_id: c0e62935-2ad1-4c6a-9d46-91b70724f300
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 34
  retrieval_calls: 32
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 16
  verified: 12
  not_found: 1
  unverifiable: 3
  confabulation_rate: 0.077
  quotes_checked: 12
  quotes_valid: 9
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:25772934
  - PMID:25921236
  quotes_not_checkable: 2
  relevance_assessed: 12
  on_topic: 11
  unresolved_references:
  - PMID:27488349
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0010494
    reported_labels:
    - confirmed on Pharos/GARD
    ontology_label: linear skin defects with multiple congenital anomalies 3
  unresolvable_prefixes:
  - MIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Linear Skin Defects with Multiple Congenital Anomalies 3
- **MONDO ID:** MONDO:0010494 (if available)
- **Causal gene(s):** NDUFB11
- **OMIM:** OMIM:300952
- **Synonyms:** linear skin defects with multiple congenital anomalies 3, X-linked dominant; linear skin defects with multiple congenital anomalies type 3; NDUFB11 microphthalmia with linear skin defects syndrome; microphthalmia with linear skin defects syndrome caused by mutation in NDUFB11
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Linear Skin Defects with Multiple Congenital Anomalies 3** covering all of the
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

I have the core sources now. Two last checks: clinical frequencies and management, then I'll write the report.

# Linear Skin Defects with Multiple Congenital Anomalies 3 (LSDMCA3; MONDO:0010494; OMIM #300952): research report

**How this report was built.** It covers the disease defined by MONDO:0010494 and OMIM #300952, which is caused by heterozygous variants in the X-linked gene **NDUFB11** (gene OMIM *300403). The report also covers other NDUFB11-related conditions (histiocytoid cardiomyopathy, complex I deficiency in males, X-linked sideroblastic anemia) because the literature treats them as allelic with LSDMCA3.

**Limits on the evidence:**
- PubMed and PMC article pages, plus MDPI and CSHL full texts, could not be fetched in this session (cookie checks or the proxy refused them).
- Claims rest on PubMed result listings and abstract snippets (PMIDs confirmed from PubMed search results), plus web-search extracts of PMC, OMIM-mirror, GeneReviews, NORD/GARD, PanelApp and humandiseasegenes.nl pages.
- Quotes are short abstract or page extracts as returned by those tools, not full abstracts.
- Ontology **labels** are suggested, but HPO/GO/CL/UBERON/NCIT **IDs are not given** because none were retrieved. Please map them before entering them into the knowledge base.

---

## 1. Disease Information

**Overview.** LSDMCA3 is an X-linked dominant disorder caused by heterozygous loss-of-function variants in **NDUFB11**, a supernumerary subunit of mitochondrial respiratory chain complex I (NADH:ubiquinone oxidoreductase).
- OMIM #300952 defines it as "characterized by linear skin defects mostly on the face and neck, ocular anomalies without microphthalmia or sclerocornea, and early-onset cardiomyopathy" (OMIM mirror, https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/300952).
- It belongs to the microphthalmia with linear skin defects (MLS) syndrome group, together with:
  - LSDMCA1 (HCCS; OMIM #309801, https://omim.org/entry/309801)
  - LSDMCA2 (COX7B; Indrieri et al. 2012, PMID 23122588)
- The MONDO description calls it "a microphthalmia with linear skin defects syndrome caused by a mutation in the NDUFB11 gene" (GARD/MONDO page, https://rarediseases.org/mondo-disease/linear-skin-defects-with-multiple-congenital-anomalies-3/; Pharos https://pharos.nih.gov/idg/diseases/MIM:300952).

**Identifiers.**

| Resource | ID |
|---|---|
| MONDO | MONDO:0010494 (confirmed on Pharos/GARD) |
| OMIM (phenotype) | #300952 (LSDMCA3) |
| OMIM (gene) | *300403 (NDUFB11) |
| Orphanet | Umbrella MLS entry ORPHA:2556, from an Orphanet data mirror (https://iegext02.helmholtz-munich.de/phenodis/disease/show/3084). No LSDMCA3-specific ORPHA code was found. |
| KEGG DISEASE | H01904, "Microphthalmia with linear skin defects syndrome" (https://www.kegg.jp/entry/H01904) |
| DOID | DOID:0111876 appeared in a ZFIN link (https://zfin.org/DOID:0111876). Its mapping to LSDMCA3 is unverified. |
| ICD-10 / ICD-11 / MeSH | Not retrieved |

**Synonyms.** As given in the template: LSDMCA3; linear skin defects with multiple congenital anomalies 3, X-linked dominant; NDUFB11 microphthalmia with linear skin defects syndrome; MLS caused by mutation in NDUFB11. NORD groups it under "NDUFB11-related disorders" (https://rarediseases.org/rare-diseases/ndufb11-related-disorders/).

**Data source type.** All information comes from aggregated case reports and small series (individual patients described in publications) and curated disease-level resources (OMIM, GeneReviews, Orphanet, GARD). No EHR-based cohorts exist.

---

## 2. Etiology

**Causal factors.**
- The disease is genetic: heterozygous (female) loss-of-function variants in NDUFB11 at Xp11.23.
- van Rahden et al. 2015 found "a de novo nonsense mutation in NDUFB11 (Xp11.23) in one female individual and a heterozygous 1-bp deletion in a second individual, her asymptomatic mother, and an affected aborted fetus of the subject's mother" (PMID 25772934; abstract via https://folia.unifr.ch/global/documents/278266).

**Genetic risk factors.**
- **Female sex plus a truncating variant.** Hemizygous males with null alleles are presumed non-viable, as in MLS generally: "MLS syndrome is inherited in an X-linked manner and is generally lethal in males" (GeneReviews, PMID 20301767).
- **Skewed X-chromosome inactivation (XCI)** is the main determinant of whether a carrier is affected and in which tissue.
- **Hemizygous males with hypomorphic alleles** (in-frame deletions, missense or splice variants) develop allelic, non-LSDMCA phenotypes (see §4).

**Environmental risk factors.** None identified.

**Protective factors.**
- No genetic or environmental protective factors are known.
- Favourable XCI skewing toward the wild-type X in a tissue appears to protect that tissue. It explains asymptomatic carrier mothers (PMID 25772934) and unaffected female carriers of p.F93del (PanelApp, https://panelapp.genomicsengland.co.uk/panels/518/gene/NDUFB11/).

**Gene-environment interactions.** None documented. Shehata et al. proposed a synergy with "additional unknown mtDNA variants" for the histiocytoid cardiomyopathy phenotype. That is a hypothesis, not a demonstrated finding (PMID 25921236).

---

## 3. Phenotypes

The NDUFB11-MLS cohort is very small (about 3–5 reported females with skin-defect phenotypes), so frequencies are qualitative unless stated otherwise.

| Phenotype (suggested HPO label) | Type | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Linear skin defects / aplasia cutis of the face and neck (HPO: "Aplasia cutis congenita"; "Abnormality of the skin of the face") | Physical sign | Congenital | Core feature. Present in "2 of the three cases" on humandiseasegenes.nl. In Rea's MLS patient, lesions on the nose, chin and neck "present at birth… disappeared in the first few months of life" | OMIM #300952; https://humandiseasegenes.nl/ndufb11/professionals/clinical-characteristics; PMID 28050600 |
| Cardiomyopathy: histiocytoid/oncocytic, hypertrophic or dilated (HPO: "Hypertrophic cardiomyopathy"; "Dilated cardiomyopathy"; "Cardiomyopathy") | Clinical sign | Neonatal/early infancy | "Early-onset cardiomyopathy" is part of the OMIM definition. Histiocytoid CM is "fatal unless treated early in life" | OMIM #300952; PMID 25921236; PMID 28050600 |
| Ocular anomalies **without** microphthalmia or sclerocornea; lacrimal duct agenesis in one case (HPO: "Abnormality of the lacrimal duct") | Physical sign | Congenital | The van Rahden females showed "typical features of MLS syndrome, except for the absence of microphthalmia and sclerocornea" | PMID 25772934; PanelApp structural eye disease https://panelapp.genomicsengland.co.uk/panels/509/gene/NDUFB11 |
| Microphthalmia (HPO: "Microphthalmia") | Physical sign | Congenital | Present in Rea's MLS patient with c.262C>T. This shows that microphthalmia can occur, despite OMIM's summary | PMID 28050600 |
| CNS anomalies, developmental delay, seizures (HPO: "Global developmental delay"; "Seizure"; "Abnormality of the corpus callosum") | Neurologic / behavioural | Infancy | Listed for MLS generally. Not confirmed for each NDUFB11 case | GeneReviews PMID 20301767 |
| Arrhythmia, septal defects (HPO: "Arrhythmia"; "Atrial septal defect"; "Ventricular septal defect") | Clinical sign | Neonatal | Listed for MLS generally | GeneReviews PMID 20301767 |
| Lactic acidosis (HPO: "Lactic acidosis") | Laboratory | Neonatal | Mainly in hemizygous males (allelic disorder) | PMID 30423443; PMID 36675256; PMID 27102574 |
| Sideroblastic anemia (HPO: "Sideroblastic anemia") | Laboratory | Early childhood | Males with p.F93del (allelic disorder) | PMID 27488349; PMID 27102574 |
| Decreased complex I activity (HPO: "Decreased activity of mitochondrial complex I") | Laboratory | n/a | Patient cells/tissues | PMID 30423443; PMID 27488349 |

**Severity and progression.**
- Expressivity is "extreme[ly] variable" (humandiseasegenes.nl).
- Skin lesions tend to heal and improve with age (PMID 28050600).
- Cardiomyopathy may be lethal in infancy.
- Reinson et al.: "the clinical manifestation of the same mutation can be highly variable" (PMID 30423443).

**Quality of life.** No EQ-5D, SF-36 or other QoL data exist. Impact is inferred from vision problems, disfiguring scars, neurodevelopmental disability and cardiac morbidity.

---

## 4. Genetic / Molecular Information

**Causal gene.**
- NDUFB11, NADH:ubiquinone oxidoreductase subunit B11; OMIM *300403; Xp11.23.
- It encodes "one of 30 poorly characterized supernumerary subunits of NADH:ubiquinone oxidoreductase" (PMID 25772934).
- A paralog-like mouse gene record, Ndufb11b (NCBI Gene 66346), and a zebrafish ndufb11 record (NCBI Gene 562219) were retrieved. HGNC and human NCBI Gene IDs were not retrieved.

**Reported variants.**

| Variant | Type | Sex / zygosity | Phenotype | Source |
|---|---|---|---|---|
| c.262C>T, p.Arg88* | Nonsense, de novo | Female, heterozygous | MLS (one case) **and** histiocytoid CM without skin defects (another case) | PMID 25772934; PMID 28050600 |
| c.402delG, p.Arg134Serfs*3 | Frameshift (1-bp deletion) | Female, heterozygous; asymptomatic mother; affected fetus | MLS | PMID 25772934 (nomenclature from the review at PMC7918533) |
| De novo nonsense variants in exon 2 (2 probands) | Nonsense | Female | Histiocytoid CM | PMID 25921236 |
| c.276_278del, p.F93del (p.Phe93del) | In-frame deletion; recurrent; de novo in one case | Male, hemizygous | Congenital sideroblastic anemia ± lactic acidosis | PMID 27488349; PMID 27102574 |
| c.286C>T; c.328C>T | De novo hemizygous | Male | Lactic acidosis, HCM, isolated complex I deficiency, no skin signs | PMID 30423443 |
| c.338G>A, p.(Arg113Lys); last nucleotide of exon 2, acts on splicing | Splice | Male, hemizygous | Fatal neonatal HCM, lactic acidosis | PMID 36675256 |
| De novo variant (details not retrieved) | Not retrieved | Female neonate | Severe HCM | PMID 39132302 |

- **Pattern.** "All females carry a loss-of-function heterozygous variant, whereas males carry a hemizygous missense or in-frame deletion" (LSDMCA review, PMC7918533).
- **Classification.** ClinVar ACMG classifications were not retrieved. In Genomics England PanelApp, NDUFB11 is rated "Amber (moderate evidence)" on the structural eye disease panel, after an upgrade from Red.
- **Allele frequency.** gnomAD data were not retrieved. The truncating alleles are de novo or private.
- **Origin.** Germline. Variants are often de novo, and one is maternally inherited from an unaffected carrier with skewed XCI.
- **Functional consequence.** Loss of function. Knockdown "demonstrate[d] that NDUFB11 is essential" for complex I assembly and activity and for cell growth and survival (PMID 25772934). Reinson et al. showed reduced NDUFB11 protein and rescue by lentiviral complementation (PMID 30423443).

**Modifier genes.**
- None established.
- One proband with histiocytoid CM carried inherited NDUFAF2 and NDUFB9 variants instead (PMID 25921236).
- NDUFB11 was shown *not* to be a modifier in Leber hereditary optic neuropathy (PMID 17292333).

**Epigenetics.**
- XCI is the key epigenetic determinant: affected females have "a highly skewed XCI pattern in peripheral blood cells" (PMID 25772934).
- Alternative splicing of NDUFB11 produces short (462 bp) and long (492 bp) transcripts. The long transcript appears to be "a non-functional, unprocessed splicing intermediate" (PMID 36675256). Splicing mechanism and rotenone effects are described in PMID 23246602.

**Chromosomal abnormalities.** No Xp11.23 deletions involving NDUFB11 were retrieved. Large Xp22.2 deletions/rearrangements cause the HCCS form (LSDMCA1), not this one (GeneReviews, PMID 20301767).

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. Not applicable.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. A heterozygous truncating NDUFB11 variant (germline, often de novo) **leads to** loss of the NDUFB11 protein from the X chromosome that carries it (PMID 25772934; 28050600).
2. In cells where the mutant X is active, loss of NDUFB11 **results in** failed complex I assembly, reduced complex I activity and impaired oxidative phosphorylation. This was shown by knockdown in HeLa cells and in patient fibroblasts (PMID 25772934; 27488349; 30423443).
3. Respiratory chain failure **leads to** a growth/survival disadvantage of the mutant-X-active cells (demonstrated in vitro: "essential for… cell growth and survival," PMID 25772934).
4. Selection against those cells during embryogenesis **results in** skewed XCI in surviving tissue. Mutant cells are outcompeted, "leading to skewed XCI and high clinical variability" (review PMC7918533). That this happens in vivo is inferred from the blood XCI data.
5. Branch, depending on tissue and timing of selection (inferred):
   - **5a. Skin / ectoderm.** Where mutant cells persist along developmental lines (Blaschko-like pattern, inferred), cell death or depletion **leads to** linear aplastic skin defects at birth. Later outgrowth by normal cells **results in** healing (PMID 28050600).
   - **5b. Eye / CNS.** Cell loss during organogenesis **leads to** ocular anomalies, microphthalmia in some cases, and CNS malformations. In MLS models for COX7B, medaka knockdown "resulted in microcephaly and microphthalmia" (PMID 23122588). This is analogous, not shown for NDUFB11.
   - **5c. Heart.** Energy-deficient cardiomyocytes persist, with mitochondrial proliferation that produces histiocytoid/oncocytic cells, and **lead to** histiocytoid, hypertrophic or dilated cardiomyopathy and arrhythmia (PMID 25921236; 28050600). Zebrafish ndufb11 morpholino knockdown produced "defective cardiac tissue with looping defects" (PMID 25921236).
6. In hemizygous males with hypomorphic alleles, there is no mosaic rescue. Systemic complex I deficiency **leads to** lactic acidosis and HCM, or, with p.F93del, a proliferation defect in erythroid cells that **results in** sideroblastic anemia (PMID 27488349; 30423443; 36675256).

**Checklist coverage:**
- **Pathway.** Mitochondrial respiratory electron transport, complex I (Reactome/KEGG oxidative phosphorylation).
- **Protein dysfunction.** Loss of function; loss of complex I stability.
- **Metabolic.** OXPHOS deficit; lactate accumulation.
- **Cellular processes.** Selection against cells by growth disadvantage or cell death. The apoptotic mechanism was not confirmed in the sources retrieved.
- **Immune.** No role described.
- **Omics.** RT-PCR and transcript analysis only (PMID 36675256). No single-cell, proteomic or metabolomic studies were found.

**Suggested GO labels.** "mitochondrial respiratory chain complex I assembly"; "mitochondrial electron transport, NADH to ubiquinone"; "aerobic respiration"; "cell population proliferation"; "heart development"; "camera-type eye development".

**Suggested CL labels.** "keratinocyte"; "cardiac muscle cell"; "erythroblast" (allelic anemia); "fibroblast" (study material).

---

## 7. Anatomical Structures Affected

**Organs.**
- Primary: skin of face and neck, eye/lacrimal apparatus, heart, brain.
- In allelic male disease: bone marrow / erythroid lineage.

**Body systems.** Integumentary, visual, cardiovascular, nervous, hematopoietic (allelic forms).

**Tissue and cell level.** Epidermis/dermis, myocardium (cardiomyocytes), neural tissue, erythroid precursors.

**Subcellular level.** Mitochondrial inner membrane; respiratory chain complex I. Suggested GO CC labels: "mitochondrial inner membrane"; "respiratory chain complex I".

**Localization.**
- Suggested UBERON labels: "skin of face", "neck", "nose", "chin", "eye", "lacrimal drainage system", "heart", "brain".
- Lateralization: skin lesions are typically asymmetric (humandiseasegenes.nl), consistent with X-mosaic patterning.

---

## 8. Temporal Development

- **Onset.** Congenital. Skin defects are present at birth; cardiomyopathy appears in the neonatal period or early infancy; an affected fetus was reported (PMID 25772934; 28050600).
- **Course.**
  - Skin lesions improve or heal over the first months (PMID 28050600).
  - Cardiac disease can be rapidly fatal in neonates (PMID 25921236; 36675256).
  - Neurodevelopmental outcome is variable.
  - No staging systems exist.
- **Critical period.** Embryogenesis, when XCI-based cell selection occurs. Neonatal cardiac surveillance is the window for intervention.

---

## 9. Inheritance and Population

**Epidemiology.**
- No prevalence or incidence data exist for LSDMCA3 specifically.
- For MLS overall, Orphanet (mirror) lists "<50 cases" and MedlinePlus says prevalence is "unknown… more than 50 affected individuals" (https://medlineplus.gov/genetics/condition/microphthalmia-with-linear-skin-defects-syndrome).
- GeneReviews attributes about 3% of MLS to NDUFB11, versus about 92% to HCCS and about 5% to COX7B (PMID 20301767; the table extract was garbled, so this needs verification).

**Genetics.**

| Attribute | Finding |
|---|---|
| Inheritance | X-linked dominant (OMIM) |
| Male lethality | Presumed for null alleles |
| Penetrance | Incomplete in females: an asymptomatic mother was a carrier (PMID 25772934), and p.F93del carrier females were unaffected (PanelApp) |
| Expressivity | Highly variable, even for the identical variant p.Arg88* (MLS vs histiocytoid CM) (PMID 28050600) |
| Anticipation | None |
| Germline mosaicism | Not reported |
| Founder effects | None. p.F93del recurs in unrelated families (PMID 27488349) |
| Consanguinity | No role |
| Carrier frequency | Not available |

**Demographics.**
- The MLS-type disease is reported almost exclusively in females.
- Hemizygous males show complex I deficiency or anemia phenotypes.
- No ethnic or geographic clustering has been reported.
- Histiocytoid CM (all causes) has about 150 reported cases and is "observed predominantly in newborn females" (PMID 25921236; 28050600).

---

## 10. Diagnostics

**Clinical criteria.**
- GeneReviews: the diagnosis is established with "microphthalmia and/or anophthalmia AND linear skin defects," or with a pathogenic variant in COX7B, HCCS or NDUFB11 (PMID 20301767).
- NDUFB11 patients may lack microphthalmia, so the gene should be tested even when there are skin, cardiac and other findings without microphthalmia.

**Laboratory.**
- Plasma lactate.
- Spectrophotometric assay of respiratory chain enzymes in muscle, heart or fibroblasts (isolated complex I deficiency).
- Blue-native PAGE for complex I assembly.
- Western blot for NDUFB11 (PMID 30423443).
- XCI assay (e.g. methylation-based) in blood.
- Complete blood count and bone marrow examination for ring sideroblasts in allelic forms (PMID 27488349).

**Imaging and electrophysiology.** Echocardiography, ECG/Holter monitoring, brain MRI and ophthalmologic examination (GeneReviews surveillance list).

**Pathology.** Histiocytoid (oncocytic) cardiomyocytes on cardiac histology (PMID 25921236). Skin biopsy findings were not retrieved.

**Genetic testing.**
- Exome sequencing identified the original cases (PMID 25772934; 25921236).
- Gene panels: NDUFB11 is on the Genomics England PanelApp "Structural eye disease" and "Rare anaemia" panels, and should be on MLS, mitochondrial and cardiomyopathy panels.
- Chromosomal microarray or MLPA is useful mainly to rule out Xp22.2 (HCCS) deletions.
- RNA analysis helps with splice variants (PMID 36675256).
- mtDNA testing is part of the differential for complex I deficiency.

**Differential diagnosis.**
- LSDMCA1 (HCCS) and LSDMCA2 (COX7B).
- Goltz syndrome (focal dermal hypoplasia; not retrieved in this session).
- Aicardi syndrome (not retrieved).
- Incontinentia pigmenti (not retrieved).
- Other causes of histiocytoid cardiomyopathy (NDUFAF2/NDUFB9, PMID 25921236).
- ALAS2-related X-linked sideroblastic anemia (for male presentations).

**Screening.** No newborn or carrier screening exists. Cascade testing of mothers is warranted because an asymptomatic carrier mother has been documented (PMID 25772934).

---

## 11. Outcome / Prognosis

- **Survival.** No survival statistics exist. Lethality includes:
  - A presumed lethal effect of null alleles in male embryos.
  - An affected aborted fetus (PMID 25772934).
  - Neonatal death from cardiomyopathy (PMID 36675256; 25921236).
- **Prognostic factors (inferred).** Presence and type of cardiomyopathy, CNS involvement, and the degree of XCI skewing in critical tissues.
- **Recovery potential.** Skin lesions heal (PMID 28050600). Structural eye and brain anomalies are permanent.
- **Morbidity, disability and QoL.** No quantitative data exist.

---

## 12. Treatment

No disease-modifying therapy exists, and no NDUFB11-specific clinical trials were found.

**Supportive care (GeneReviews, PMID 20301767):**
- "Use of a prosthesis under the guidance of an oculoplastics specialist for severe microphthalmia and anophthalmia" (suggested NCIT label: "Ocular Prosthesis").
- "Routine dermatologic care for significant skin lesions" (wound care).
- Neurologic and developmental care (antiseizure medication; physical, occupational and speech therapy).
- Cardiac management:
  - Heart failure therapy, antiarrhythmics and devices.
  - Histiocytoid CM is "fatal unless treated early in life" (PMID 25921236). Surgical or ablation approaches for histiocytoid CM were not retrieved for NDUFB11 cases.

**Allelic anemia.** A 2025 case report described successful treatment of NDUFB11 c.276_278del congenital sideroblastic anemia with low-dose decitabine (PMID 41014913; title only retrieved). It has no established relevance to LSDMCA3.

**Mitochondrial cocktail** (riboflavin, CoQ10, etc.). No evidence was retrieved for NDUFB11.

**Pharmacogenomics, gene, cell and RNA therapy.** None.

---

## 13. Prevention

- **Primary prevention.** Not applicable.
- **Genetic counseling.**
  - "Women who are affected or have an MLS syndrome-associated pathogenic variant have a 50% chance of passing the genetic alteration to each offspring" (PMID 20301767).
  - Male conceptions with null alleles are likely lost, so pregnancy loss is possible.
  - Because penetrance in carrier females is reduced, testing the mother is advised.
- **Reproductive options.** Prenatal diagnosis and preimplantation genetic testing are possible once the familial variant is known.
- **Tertiary prevention.** Cardiac surveillance (echocardiography/ECG) and ophthalmology, dermatology and neurology follow-up (PMID 20301767).
- **Vaccination, public health and environmental measures.** Not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring NDUFB11 disease was found in animals. OMIA was not queried successfully.
- Orthologs exist in vertebrates, including zebrafish ndufb11 (NCBI Gene 562219, annotated to "heart development" and "vasculature development"). The mouse record retrieved was Ndufb11b (NCBI Gene 66346); the primary mouse Ndufb11 ID was not retrieved.
- Caution: the *C. elegans* nduf-11 knockout (PMC8277142) concerns the NDUFA11 homolog, not NDUFB11.
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

| Model | Type | Findings | Recapitulation / limits |
|---|---|---|---|
| Zebrafish ndufb11 morpholino | Transient knockdown | "Defective cardiac tissue with looping defects" (PMID 25921236) and vasculature defects (PMC4753789 figure) | Models the cardiac part. Does not model the female mosaicism or the skin and eye features; morpholino off-target concerns apply |
| HeLa shRNA knockdown | In vitro | Complex I assembly and activity, cell growth and survival depend on NDUFB11 (PMID 25772934) | Cellular mechanism only |
| Patient fibroblasts (p.F93del; c.286C>T/c.328C>T) | Ex vivo | Respiratory insufficiency; loss of complex I stability; rescue by complementation (PMID 27488349; 30423443) | Hemizygous hypomorphs, not the female LoF situation |
| K562 cells with p.F93del | Engineered cell line | Proliferation defect, little effect on erythroid differentiation (PMID 27488349) | Anemia phenotype |
| Mouse | Not found | No characterized Ndufb11 knockout phenotype was retrieved (MGI/IMPC not checked) | Gap |
| Medaka cox7b knockdown (related gene, LSDMCA2) | Analogous model | Microcephaly and microphthalmia (PMID 23122588) | Supports the MLS mechanism generally, not NDUFB11 |

---

## Key references (PMIDs confirmed via PubMed search listings)

- 25772934: van Rahden et al., Am J Hum Genet 2015;96:640–50. NDUFB11 causes MLS.
- 25921236: Shehata et al., Am J Med Genet A 2015;167A:2114–21. Histiocytoid CM; de novo NDUFB11 nonsense; zebrafish.
- 28050600: Rea et al., Cold Spring Harb Mol Case Stud 2017;3:a001271. HCM and MLS are allelic; p.Arg88*.
- 27488349: Lichtenstein et al., Blood 2016;128:1913–17. p.F93del X-linked sideroblastic anemia.
- 27102574: Torraco et al., Clin Genet 2017;91:441–7. Lactic acidosis and sideroblastic anemia.
- 30423443: Reinson et al., Eur J Med Genet 2019;62:103572. Males with HCM and complex I deficiency.
- 36675256: Amate-García et al., Int J Mol Sci 2023;24:1743. c.338G>A splicing; neonatal lethal HCM.
- 39132302: Tariq et al., Eur Heart J Case Rep 2024. De novo NDUFB11; female neonatal HCM.
- 41014913: Wang et al., Curr Res Transl Med 2025. Decitabine in NDUFB11 sideroblastic anemia.
- 20301767: Morleo, D'Alessio, Franco. GeneReviews: MLS syndrome.
- 23122588: Indrieri et al., Am J Hum Genet 2012. COX7B in MLS; medaka model.
- 23246602: Panelli et al., BBA 2013. NDUFB11 alternative splicing.
- 17292333: Petruzzella et al., BBRC 2007. Not a modifier of LHON.
- Review: "Linear Skin Defects with Multiple Congenital Anomalies (LSDMCA): An Unconventional Mitochondrial Disorder," Genes 2021;12(2):263. PMC7918533; PMID not retrieved.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 3 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 12 |
| On topic | 11 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:27488349` (8 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25772934` *(abstract only)*: "a highly skewed XCI pattern in peripheral blood cells"
  - closest text in source: "The majority of MLS-affected females have severe skewing of X chromosome inactivation, suggesting that mutations in HCCS, COX7B, and other as-yet-unidentified X-linked gene(s) cause selective loss of cells in which the mutated X chromosome is active"
- `PMID:25921236`: "defective cardiac tissue with looping defects"
  - closest text in source: "Although NDUFB11 has not been implicated before in cardiac pathology, morpholino-mediated knockdown of ndufb11 in zebrafish embryos generated defective cardiac tissue with cardiomegaly, looping defects, and arrhythmia which suggests the role of NDUFB11 in the pathogenesis of this abnormal cardiac pathology"
- `PMID:25921236`: "Defective cardiac tissue with looping defects"
  - closest text in source: "Although NDUFB11 has not been implicated before in cardiac pathology, morpholino-mediated knockdown of ndufb11 in zebrafish embryos generated defective cardiac tissue with cardiomegaly, looping defects, and arrhythmia which suggests the role of NDUFB11 in the pathogenesis of this abnormal cardiac pathology"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC7918533`: "All females carry a loss-of-function heterozygous variant, whereas males carry a hemizygous missense or in-frame deletion"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC7918533`: "leading to skewed XCI and high clinical variability"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010494` (3 mentions) - the report calls it "confirmed on Pharos/GARD"; MONDO calls it **linear skin defects with multiple congenital anomalies 3**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MIM`, `ORPHA`.