---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:28:41.742276'
end_time: '2026-12-23T22:38:42.384236'
duration_seconds: 600.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 42
  mondo_id: MONDO:0012326
  category: Mendelian
  causal_genes: ILDR1
  omim_id: OMIM:609646
  synonyms: DFNB42; autosomal recessive deafness 42; deafness, autosomal recessive
    42; autosomal recessive nonsyndromic deafness type 42; ILDR1 autosomal recessive
    nonsyndromic deafness; autosomal recessive nonsyndromic deafness caused by mutation
    in ILDR1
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
  web_search_requests: 7
  num_turns: 28
  total_cost_usd: 2.0632331950000005
  session_id: 64445d4b-9888-4aa9-b55f-65585187313e
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 67
  retrieval_calls: 66
  assistant_text_blocks: 10
citation_count: 12
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 12
  quotes_valid: 7
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:28945813
  - PMID:29849566
  - PMID:25822906
  - PMID:25217574
  quotes_not_checkable: 2
  relevance_assessed: 21
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 18
  verified: 16
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0012326
    reported_labels:
    - OLS
    ontology_label: autosomal recessive nonsyndromic hearing loss 42
  - term_id: HP:0008619
    reported_labels:
    - bilateral
    - Localization / lateralization:** **bilateral
    ontology_label: Bilateral sensorineural hearing impairment
  not_configured: 1
  not_configured_terms:
  - EXT_ID:21255762
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 42
- **MONDO ID:** MONDO:0012326 (if available)
- **Causal gene(s):** ILDR1
- **OMIM:** OMIM:609646
- **Synonyms:** DFNB42; autosomal recessive deafness 42; deafness, autosomal recessive 42; autosomal recessive nonsyndromic deafness type 42; ILDR1 autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness caused by mutation in ILDR1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 42** covering all of the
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

I'll research this disease thoroughly, retrieving primary sources before writing. Let me start with foundational searches.

I'll run several foundational searches in parallel.

Let me retrieve the key primary sources in detail.

PMC is returning bot-check pages. Let me check the proxy README for the recommended fix.

Let me try Europe PMC, which has an open API that usually works without bot-checks.

Europe PMC works well. Let me retry the Borck full text and gather the remaining primary sources and epidemiology.

Let me get the full Borck variant table (via the europepmc HTML page), confirm ontology identifiers, and gather diagnostic/treatment context.

A few targeted gaps remain. Let me fill them: the Borck variant table, gene identifiers (UniProt/Ensembl), and general hereditary-deafness epidemiology.

Good. Let me get the comprehensive variant/population spectrum from two review papers and the protein record via the EBI proteins API.

I now have enough well-sourced material. Writing the report.

---

# Comprehensive Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 42 (DFNB42)

**Scope note / interpretation:** This report covers the disease defined by **MONDO:0012326**, **OMIM #609646** (DEAFNESS, AUTOSOMAL RECESSIVE 42; DFNB42), caused by biallelic loss-of-function variants in the **ILDR1** gene (immunoglobulin-like domain-containing receptor 1, also called angulin-2; gene **OMIM 609739**, **HGNC:28741**). This is a rare Mendelian, nonsyndromic, prelingual sensorineural hearing loss. It is distinct from the many other numbered DFNB/DFNA deafness loci, each with different causal genes. All disease-level content here derives from aggregated resources (OMIM, ontologies, UniProt) and from primary peer-reviewed literature (family studies, mouse models), **not** from individual EHR data.

A note on source access: NCBI/PMC and OMIM pages were blocked by bot-challenges or proxy refusals during this session. I retrieved the underlying content through the **Europe PMC full-text API**, the **EBI Proteins API**, and the **EBI Ontology Lookup Service (OLS)**, plus web search. A few deep-text details (noted in-line) were only available in truncated form; I flag these explicitly rather than assert them.

---

## 1. Disease Information

**Overview.** DFNB42 is an autosomal recessive, nonsyndromic sensorineural hearing impairment caused by loss of function of **ILDR1**. It was first mapped as a locus on chromosome 3q13 in a consanguineous Pakistani family (Aslam et al., 2005, reported via OMIM #609646) and molecularly solved by Borck et al. (2011), who "detected linkage of nonsyndromic hearing loss to a 7.6 Mb region on chromosome 3q13.31-q21.1 within the previously reported DFNB42 locus" and identified a homozygous nonsense mutation **c.1135G>T (p.Glu379X)** in ILDR1, plus ILDR1 mutations in 10 further families from Pakistan and Iran (Borck et al., *Am J Hum Genet* 2011; **PMID 21255762**; DOI 10.1016/j.ajhg.2010.12.011). The abstract characterizes the condition as "nonsyndromic prelingual sensorineural hearing impairment."

**Key identifiers.**
- MONDO: **MONDO:0012326** (autosomal recessive nonsyndromic hearing loss 42) — OLS definition: "Any autosomal recessive nonsyndromic deafness in which the cause of the disease is a mutation in the ILDR1 gene."
- OMIM disease: **#609646** (DEAFNESS, AUTOSOMAL RECESSIVE 42; DFNB42)
- OMIM gene: **609739** (ILDR1)
- HGNC: **HGNC:28741** (ILDR1) (EBI Proteins API, Q86SU0 cross-references)
- Orphanet: nonsyndromic genetic deafness is grouped under Orphanet "Rare genetic deafness"; DFNB42 does not have a widely used standalone Orphanet disorder code (not separately verified this session).
- ICD-10/ICD-11, MeSH: No DFNB42-specific code exists; it maps to generic sensorineural/congenital hearing loss categories (ICD-10 H90.3 bilateral sensorineural; not separately verified this session).

**Synonyms:** DFNB42; autosomal recessive deafness 42; deafness, autosomal recessive 42; autosomal recessive nonsyndromic deafness type 42; ILDR1 autosomal recessive nonsyndromic deafness.

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic: biallelic (homozygous or compound heterozygous) loss-of-function variants in **ILDR1**. Borck et al. (2011) reported that the variants "include missense, nonsense, frameshift, and splice-site mutations as well as a start codon mutation in the family that originally defined the DFNB42 locus" (**PMID 21255762**). The disease mechanism is **loss of function** (the paper's title asserts "Loss-of-Function Mutations"); the UAE review concluded "the absence of the ILDR1 protein results in a severe to profound phenotype" (Tlili et al., *PLoS ONE* 2017, **PMID 28945813**; DOI 10.1371/journal.pone.0185281).

**Genetic risk factors.** The only established genetic risk factor is homozygosity/compound heterozygosity for pathogenic ILDR1 variants. **Consanguinity** is a major contributor: most reported families are consanguineous from south/west Asia (Pakistan, Iran, Saudi Arabia, UAE), where homozygosity for a rare recessive allele is far more likely (An et al., *Front Genet* 2019, **PMID 30804975**: DFNB42 "is mostly identified and reported in consanguineous families from west and south Asia").

**Environmental risk factors, protective factors, gene–environment interactions.** None are established for this Mendelian disorder. There are no reported environmental triggers, protective alleles, modifier genes, or GxE interactions specific to DFNB42. (In the mouse, compensatory upregulation of the paralog **angulin-1/LSR** modulates the junctional phenotype — see §6 — but no human modifier gene is documented.) **Not applicable / not available** for human disease.

---

## 3. Phenotypes

The phenotype is essentially a single clinical feature: **bilateral sensorineural hearing loss**, nonsyndromic (no associated malformations, no vestibular dysfunction reported).

| Feature | Characterization | Source |
|---|---|---|
| **Hearing loss type** | Sensorineural (cochlear), bilateral | Borck 2011 (PMID 21255762); Wang 2018 (PMID 29849566) |
| **Onset** | Prelingual / congenital; affected infants "failed the automated auditory brainstem response testing during the neonatal hearing screening" | Wang 2018 (PMID 29849566) |
| **Severity** | Typically severe-to-profound; moderate in some. Wang 2018: severity "ranged from moderate … to profound"; UAE/Frontiers review tables list most variants as "severe to profound" or "moderate to profound" | Borck 2011; Wang 2018; Tlili 2017; An 2019 |
| **Progression** | Classically **nonprogressive**, affecting all frequencies (OMIM #609646). A milder, **postlingual, downsloping, progressive, high-frequency-predominant** variant phenotype exists (p.P69H) | OMIM #609646; Kim et al. 2015 (PMID 25668204) |
| **Frequencies affected** | All frequencies in the typical form; high-frequency-predominant with preserved low-frequency hearing in the p.P69H "partial deafness" family | OMIM; Kim 2015 |
| **Vestibular function** | Normal — "No vestibular symptoms were recorded" | Wang 2018 (PMID 29849566) |
| **Frequency among affected** | Hearing loss is **fully penetrant** (100%) in biallelic individuals across reported families | Multiple family studies above |

**Phenotypic spectrum (genotype-correlated).** Kim et al. (2015) described a Korean family with homozygous **p.P69H** showing "a post-lingual onset and partial deafness" with "preservation of significant low-frequency hearing thresholds," i.e., a "milder auditory phenotype compared with the originally reported DFNB42 profound deafness phenotype," proposing "a wider audiologic phenotypic spectrum of DFNB42" (**PMID 25668204**; DOI 10.1371/journal.pone.0116931).

**Quality-of-life impact.** No DFNB42-specific QoL instruments (EQ-5D/SF-36/PROMIS) data exist. By extension from prelingual bilateral SNHL generally, untreated severe-to-profound congenital hearing loss impairs spoken-language acquisition, education, and communication; Wang 2018 noted "speech perception ability was severely impaired" in two patients. **No disease-specific QoL data available.**

**Suggested HPO terms:**
- **HP:0000407** (Sensorineural hearing impairment) — core
- **HP:0008619** (Bilateral sensorineural hearing impairment)
- **HP:0000399** (Prelingual sensorineural hearing impairment)
- **HP:0008527** (Congenital sensorineural hearing impairment)
- **HP:0012715** (Profound hearing impairment) / **HP:0011476** (Profound sensorineural hearing impairment)
- **HP:0001757** (High-frequency sensorineural hearing impairment) — for the p.P69H spectrum
- **HP:0000408** (Progressive sensorineural hearing impairment) — p.P69H spectrum only
(All verified via EBI OLS this session.)

---

## 4. Genetic / Molecular Information

**Causal gene.** **ILDR1** (immunoglobulin-like domain-containing receptor 1; angulin-2), **HGNC:28741**, **OMIM 609739**, NCBI **GeneID 286676**, Ensembl **ENSG00000145103** (MANE-Select ENST00000344209), UniProt **Q86SU0** (ILDR1_HUMAN), on chromosome **3q13** (within the DFNB42 region 3q13.31–q21.1). Protein length **546 aa** (~62.8 kDa) (EBI Proteins API; Borck 2011).

**Protein structure / topology** (UniProt Q86SU0, EBI Proteins API): single-pass **type I transmembrane** protein — signal peptide aa 1–23; **extracellular Ig-like V-type domain aa 24–162** (extracellular topological domain 24–167; disulfide bond 45–145); transmembrane helix **168–188**; large **cytoplasmic domain aa 189–546**. Subcellular locations: "Cell membrane … Single-pass type I membrane protein," "Cell junction, tight junction," and "Cytoplasm."

**Pathogenic variant spectrum.** More than ~20 DFNB42-associated ILDR1 variants have been reported ("only 20 ILDR1 mutations have been reported to be associated with DFNB42" — An et al. 2019, **PMID 30804975**). Variant types span **missense, nonsense, frameshift (indel), splice-site, in-frame indel, and start-loss**. A consolidated list (from the curated tables in Tlili 2017 **PMID 28945813** and An 2019 **PMID 30804975**; transcript NM_001199799 / Q86SU0):

| cDNA | Protein | Type | Domain affected | Phenotype | Population | First report |
|---|---|---|---|---|---|---|
| c.3G>A | p.Met1? (start-loss) | start-loss | signal/extracellular | moderate–profound | Pakistani | Borck 2011 |
| c.59-5_88del | p.Gly20_Thr31del | splice/in-frame del | signal/extracellular | moderate–profound | Iranian | Borck 2011 |
| c.82delG | p.Val28Serfs*31 | frameshift | extracellular+ | — | Pakistani | Borck 2011 |
| c.206C>A | **p.Pro69His** | missense | extracellular (Ig) | postlingual partial | Korean | Kim 2015 |
| c.290G>A | p.Arg97Gln | missense | extracellular (Ig) | — | Pakistani | Borck 2011 |
| c.305T>A | p.Val102Glu | missense | extracellular (Ig) | severe–profound | Iranian | Mehrjoo 2015 |
| c.325_333dup | p.Asn109_Pro111dup | in-frame dup | extracellular | moderate–profound | Saudi | Ramzan 2014 |
| c.411delG | p.Trp137Cysfs*25 | frameshift | extracellular | — | Pakistani | Borck 2011 |
| c.421G>C | **p.Gly141Arg** | missense | extracellular (Ig) | moderate–profound | Chinese | Wang/Liu 2015/2018 |
| c.427delT | p.Tyr143Ilefs*19 | frameshift | extracellular | moderate–profound | Chinese | An 2019 |
| c.428A>G | p.Tyr143Cys | missense | extracellular | moderate–profound | Iranian | Talebi 2017 |
| c.499+1G>A | p.Trp168Lysfs*47 | splice donor | TM/intracellular | severe | Pakistani | Borck 2011 |
| c.583C>T | p.Gln195* | nonsense | intracellular | severe–profound | Iranian | Borck 2011 |
| c.804delG | p.Glu269Argfs*4 | frameshift | intracellular | severe–profound | UAE | Tlili 2017 |
| c.820C>T | p.Gln274* | nonsense | intracellular | — | Iranian | Diaz-Horta 2012 |
| c.942C>A | p.Cys314* | nonsense | intracellular | — | Iranian | Bademci 2016 |
| c.1032delG | p.Thr345Profs*20 | frameshift | intracellular | severe | Pakistani | Borck 2011 |
| **c.1135G>T** | **p.Glu379*** | nonsense | intracellular | severe–profound | Pakistani (index) | Borck 2011 |
| c.1180delG | p.Glu394Serfs*15 | frameshift | intracellular | severe | — | Borck 2011 |
| c.1217_1218delTC | p.Ser406* | frameshift/nonsense | intracellular | moderate–profound | Iranian | Mehrjoo 2015 |
| c.1358G>A | p.Arg453Gln | missense | intracellular | severe–profound | — | Borck 2011 |

(Caveat: exon numbering and a few population assignments differ between the two review tables; some rows past c.942 in the Frontiers table came from a truncated-text summary and should be verified against the primary tables.)

**Variant classification (ACMG/AMP).** Most are classified pathogenic/likely pathogenic. Example: Wang et al. (2018) classified **p.G141R** as **likely pathogenic** — "it meets with 1 PS4 … and 1 PM2 … criteria," "unanimously predicted to be pathogenic by … PolyPhen-2, SIFT, and MutationTaster" (**PMID 29849566**).

**Allele frequency.** DFNB42 alleles are extremely rare. p.G141R gnomAD MAF "0.00009 in 277,128 alleles" and "absent in 200 ethnically matched normal hearing controls" (Wang 2018, **PMID 29849566**); c.804delG absent from 120 UAE controls (Tlili 2017); c.427delT absent from 100 Chinese controls, HGMD and 1000 Genomes (An 2019).

**Somatic vs germline.** All variants are **germline**, inherited autosomal recessively. No somatic/COSMIC relevance.

**Functional consequence.** **Loss of function** (null/hypomorphic). Truncating variants "likely lead to nonsense mediated decay of the mutated mRNA" (Tlili 2017, **PMID 28945813**). Missense variants in the Ig-like domain (e.g., p.P69H) weaken protein localization at tricellular contacts and tricellulin recruitment rather than abolishing the protein (Kim 2015, **PMID 25668204**).

**Modifier genes.** No validated human modifiers. In mice, the paralog **LSR/angulin-1** is compensatorily upregulated (Higashi 2015; Morozko 2015 — see §6).

**Epigenetic / chromosomal abnormalities.** None reported. DFNB42 is a single-gene sequence-variant disorder; no methylation signature, no aneuploidy/translocation involvement. **Not applicable.**

**Genotype–phenotype correlation.** Tlili et al. (2017) proposed "any mutation disturbing the intracellular domain of the ILDR1 protein will result in a severe deafness" (with exceptions p.Val102Glu, p.S406X), whereas An et al. and Wang et al. note no clean missense-vs-truncating correlation overall (**PMID 28945813**; **PMID 29849566**). The clearest correlation is the Ig-domain missense **p.P69H** → milder/partial, progressive high-frequency loss (Kim 2015, **PMID 25668204**).

**Suggested terms:** **HGNC:28741** (ILDR1).

---

## 5. Environmental Information

**Not applicable.** DFNB42 is a monogenic Mendelian disorder. No environmental factors, toxins, radiation, occupational exposures, lifestyle factors, or infectious agents cause or trigger it. (Of note, the UniProt function annotation records an unrelated role whereby ILDR1 "promotes influenza virus infection by inhibiting viral nucleoprotein NP binding to PLSCR1" — this concerns ILDR1 biology, not DFNB42 etiology.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function ILDR1 variant** (nonsense/frameshift/splice/start-loss, or Ig-domain missense) → **loss or mislocalization of ILDR1/angulin-2 protein** at tricellular contacts; truncating alleles likely trigger nonsense-mediated decay (*demonstrated* for protein loss in mouse nulls and human in-vitro assays; NMD *inferred* — Tlili 2017, **PMID 28945813**).
2. ILDR1/angulin-2 normally localizes to **tricellular tight junctions (tTJs)** of cochlear sensory and non-sensory epithelia and stria vascularis marginal cells; angulins "recruit tricellulin to [tricellular contacts] through direct or indirect interaction" (Higashi 2015, **PMID 25822906**). Loss of ILDR1 → **altered retention and depth-distribution of tricellulin** along the tTJ: in nulls "tricellulin becomes mislocalized in the inner ear sensory epithelia … after the first postnatal week" (Morozko 2015, **PMID 25217574**); "its distribution along the depth of tricellular contacts was affected" (Higashi 2015).
3. → **Compensatory accumulation of angulin-1/LSR** (">three-fold stronger in Ildr1 k-/- mice than in wild-type," Higashi 2015) partially retains tricellulin, but LSR "cannot substitute" for angulin-2's hearing-specific role (Morozko 2015; Higashi 2015).
4. → **Structural/functional compromise of the tTJ barrier.** Freeze-fracture EM shows "ILDR1 contributes to the ultrastructure of inner ear tTJs" (Morozko 2015). *Inferred* downstream: a leaky paracellular barrier at the reticular lamina. The classic model (demonstrated for Cldn9/Cldn14 mice, invoked by analogy for ILDR1) is "leakage of potassium ions through the paracellular pathway of the organ of Corti reticular lamina into the basolateral domain … creates a toxic microenvironment" (Morozko 2015). **This K⁺-leak step is explicitly analogical/inferred for ILDR1, not proven** — Higashi et al. judged the tricellulin-mislocalization explanation "unlikely" as the sole cause because tricellulin still localized at tTJs just before hair-cell apoptosis onset.
5. → **Postnatal degeneration of cochlear hair cells.** Hair cells "develop normally, but begin to degenerate by two weeks after birth" (Higashi 2015). **Outer hair cells (OHCs)** are lost first and predominantly: normal at P3/P10 → "part of OHCs … degenerated or lost" at P12 → "almost all of OHCs were lost" at P15, with inner hair cells (IHCs) retained longer, then OHCs "lost completely" by P35 (Higashi 2015). OHC loss is greater in basal/middle than apical turns (Morozko 2015).
6. → **Apoptotic cell death**: "cleaved caspase-3 signals were observed not only in OHCs but also IHCs" at P12 (apoptosis "begins between P10 and P12," with necrosis not excluded) (Higashi 2015).
7. → **Loss of cochlear amplification and transduction** (no DPOAEs; elevated/absent ABR) → **profound sensorineural hearing loss**, the clinical manifestation. Endocochlear potential is **normal** ("a normal endocochlear potential"), indicating the stria/EP is not the primary lesion (Morozko 2015). Overall: "the loss of cochlear hair cells is the likely main cause of deafness DFNB42 in human patients" (Higashi 2015).

**Branch point:** Ig-domain missense alleles (p.P69H) cause only **partial mislocalization** — "partial mislocalization of the p.P69H variant protein and tricellulin at TCs," versus "a severe mislocalization and complete failure of tricellulin recruitment" for truncating alleles, and the variant "was predicted to disturb homo-trimer formation" (Kim 2015, **PMID 25668204**). This hypomorphic branch yields the milder, progressive high-frequency phenotype.

**Upstream vs downstream.** Upstream: ILDR1 loss → tTJ/tricellulin disorganization (initiating molecular lesion). Downstream: hair-cell (especially OHC) apoptotic degeneration → deafness. The EP remains normal, placing the lesion in the epithelial barrier/hair-cell axis rather than in K⁺ recycling to the endolymph per se.

**Cell types / processes involved:** cochlear **outer hair cells** (**CL:0000601**) and **inner hair cells** (**CL:0000589**), cochlear supporting cells, and stria vascularis marginal cells; the **organ of Corti / spiral organ** (**UBERON:0002227**) and **tunnel of Corti** (**UBERON:0005972**). Biological processes: tight-junction assembly/maintenance and apoptosis.

**Molecular pathways / protein function.** The core pathway is **tricellular tight-junction assembly**: ILDR1/angulin-2 recruits and retains **MARVELD2/tricellulin** at tTJs (UniProt FUNCTION: maintains epithelial barrier by recruiting MARVELD2/tricellulin to tricellular tight junctions, PubMed 23239027). No canonical signaling cascade (Wnt/MAPK/mTOR) is implicated. There is no metabolic, immune, or fibrotic component. (ILDR1 has a separate, non-cochlear function in lipid/fatty-acid-stimulated cholecystokinin secretion in the small intestine — UniProt — irrelevant to the deafness phenotype.)

**Molecular profiling / advanced technologies.** No human transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or CRISPR-screen datasets specific to DFNB42 were retrieved. Mechanistic data come from **mouse models (in vivo)** and **in-vitro cell-line assays (EpH4 epithelial cells)**; evidence is immunolocalization, freeze-fracture EM, ABR/DPOAE, and computational structural modeling. **No human omics available.**

**Suggested GO/CL/UBERON terms:** **GO:0061689** (tricellular tight junction), **GO:0070160** (tight junction); **CL:0000601** (cochlear outer hair cell), **CL:0000589** (cochlear inner hair cell); **UBERON:0002227** (spiral organ of cochlea), **UBERON:0005972** (tunnel of Corti), **UBERON:0001844** (cochlea). (All verified via OLS this session. A CHEBI term for potassium ion is relevant to the inferred K⁺-leak step but was not looked up this session, so none is asserted.)

---

## 7. Anatomical Structures Affected

- **Organ level:** The **inner ear / cochlea** (**UBERON:0001844**) — specifically the auditory sensory epithelium. **Body system:** auditory (special sensory) system. No secondary organ involvement; vestibular organs are clinically spared in humans (Wang 2018), although mouse Ildr1 is expressed in vestibular epithelium (Borck 2011; Higashi/Morozko 2015, vestibular hair cells "intact at 2 months" in one model).
- **Tissue level:** cochlear **neurosensory epithelium** (epithelial tissue) — the **organ of Corti / spiral organ of cochlea** (**UBERON:0002227**), including the **tunnel of Corti** (**UBERON:0005972**); also the stria vascularis (marginal cells) and non-sensory epithelium where ILDR1 localizes.
- **Cell level:** **cochlear outer hair cells** (**CL:0000601**) — primary, earliest-degenerating target; **cochlear inner hair cells** (**CL:0000589**) — later/secondary; supporting cells; stria vascularis marginal cells (Morozko 2015, **PMID 25217574**; Higashi 2015, **PMID 25822906**).
- **Subcellular level:** the **tight junction / tricellular tight junction** at the apical cell–cell contact (GO cellular components: **GO:0061689** tricellular tight junction; **GO:0070160** tight junction); plasma membrane (single-pass type I) and cytoplasm (UniProt Q86SU0).
- **Localization / lateralization:** **bilateral** (HP:0008619). Mouse data indicate a **basal-to-apical gradient** of OHC loss (greater basal/middle), consistent with the high-frequency-predominant losses seen in the milder human phenotype (Morozko 2015; Kim 2015).

---

## 8. Temporal Development

- **Onset:** **Congenital / prelingual** in the typical form — detectable at newborn screening ("failed the automated auditory brainstem response testing during the neonatal hearing screening," Wang 2018, **PMID 29849566**). The hypomorphic **p.P69H** form is **postlingual**, with "near-normal hearing and speech development until 10 years of age" (Kim 2015, **PMID 25668204**).
- **Onset pattern:** congenital-static in the classic form; insidious/progressive in the hypomorphic form.
- **Progression:** Classic DFNB42 is **nonprogressive**, affecting all frequencies (OMIM #609646). The p.P69H family showed "significant progression of hearing loss over 5 years" (Kim 2015).
- **Disease course / duration:** **chronic, lifelong, irreversible** (hair-cell loss is permanent). No spontaneous remission; no relapsing-remitting course.
- **Critical period / intervention window:** In the mouse model, hair cells are **normal at birth and degenerate postnatally** (OHC loss P12–P15; Higashi 2015), defining an early-postnatal therapeutic window exploited by neonatal gene therapy (Isgrig 2023 — see §12). In humans the analogous window would be very early (fetal/perinatal), which is a major translational limitation.

**Natural-history data** are limited to cross-sectional family reports; no longitudinal registry/cohort natural-history study of DFNB42 was retrieved.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (OMIM #609646; MONDO:0012326). All reported affected individuals are homozygous (or compound heterozygous) with heterozygous, unaffected parents (e.g., "all affected individuals being homozygous and all parents … heterozygous," Wang 2018, **PMID 29849566**).
- **Penetrance:** Appears **complete** in biallelic individuals.
- **Expressivity:** **Variable** across genotypes — severe-to-profound congenital (truncating/most missense) vs moderate/partial progressive (p.P69H).
- **Anticipation / germline mosaicism:** Not applicable / not reported (no repeat expansion).
- **Founder effects:** Not formally established; recurrent variants in specific populations (e.g., p.G141R "may be relatively frequent in Chinese Hans," Wang 2018) may reflect founder or recurrent-mutation effects — not confirmed.
- **Consanguinity:** A central feature; most families are consanguineous from south/west Asia (Borck 2011; Tlili 2017; An 2019).
- **Carrier frequency:** Not established; individual pathogenic alleles are very rare in gnomAD (e.g., p.G141R MAF ~0.00009; Wang 2018).

**Epidemiology / prevalence.** No precise population prevalence or incidence for DFNB42 exists. It is a **rare** cause of hearing loss. Contextual relative frequencies: **~1.2% of Chinese Han deaf probands** (2/162 sporadic probands with likely recessive inheritance) carried the p.G141R ILDR1 variant in one study (Wang 2018, **PMID 29849566**); An et al. (2019) note "only 20 ILDR1 mutations have been reported" worldwide. For broader context, congenital hearing loss affects roughly **1–3 per 1,000 newborns** (reported ~1.5–1.62 per 1,000; e.g., a Japanese screening cohort of ~154,000 newborns found 1.62/1,000), of which a large fraction (historically ~50%, more recently estimated up to ~70–80% in high-income settings) is genetic, with autosomal recessive nonsyndromic forms accounting for ~80% of genetic nonsyndromic cases (web-sourced review figures; GJB2/DFNB1 dominates, DFNB42/ILDR1 is a rare contributor). *These are general congenital-HL figures, not DFNB42-specific.*

- **Affected populations / geographic distribution:** Reported families are predominantly **Pakistani, Iranian, Saudi Arabian, Emirati, Chinese Han, and Korean**; "mostly … consanguineous families from west and south Asia," with later reports in "European and Chinese" populations (An 2019, **PMID 30804975**).
- **Variant geography:** p.G141R and c.427delT in Chinese Han; p.P69H in Korean; c.804delG in UAE; index c.1135G>T p.Glu379X and the start-loss c.3G>A in Pakistani families; several (c.583C>T/Q195X, c.820C>T, c.942C>A) in Iranian families (Borck 2011; Diaz-Horta 2012; Bademci 2016; Kim 2015; Tlili 2017; Wang 2018; An 2019).
- **Sex ratio:** No sex bias expected or reported (autosomal); **~1:1**.
- **Age distribution:** Affected from birth (classic form).

---

## 10. Diagnostics

**Clinical/audiologic tests.**
- **Newborn hearing screening** — automated ABR / otoacoustic emissions; DFNB42 infants fail AABR (Wang 2018, **PMID 29849566**).
- **Pure-tone audiometry** (air + bone conduction, 250–8,000 Hz) establishing bilateral sensorineural loss and configuration (flat/all-frequency classic; downsloping high-frequency in p.P69H) (Kim 2015; Wang 2018).
- **Otoacoustic emissions (DPOAE)** — absent (reflecting OHC dysfunction, consistent with mouse DPOAE loss).
- **Tympanometry** — normal middle ear (sensorineural, not conductive).
- **Temporal bone CT** — used to exclude inner-ear malformations; normal in DFNB42 (Wang 2018 performed CT "to exclude inner-ear anomalies").
- **Vestibular testing** — normal (no vestibular symptoms; Wang 2018).

**Laboratory tests / biomarkers / biopsy / pathology / omics diagnostics:** **None applicable.** There are no blood/urine biomarkers, no histopathologic or liquid-biopsy diagnostics for DFNB42; hair-cell pathology is demonstrable only in animal models.

**Genetic testing — the definitive diagnostic modality.**
- **Comprehensive hereditary-hearing-loss gene panels** (next-generation sequencing of dozens–hundreds of deafness genes including ILDR1) are the standard route; Wang 2018 used a 159-gene panel, An 2019 used targeted NGS, Tlili 2017 used whole-exome sequencing.
- **Whole-exome sequencing (WES)** — high utility, especially in consanguineous families/homozygosity mapping (used in Borck 2011, Tlili 2017).
- **Single-gene (ILDR1) testing / Sanger confirmation and segregation** — confirmatory, used in all family studies.
- **Chromosomal microarray, karyotype, FISH, mtDNA, repeat-expansion testing** — **not applicable** (DFNB42 is caused by small sequence variants, not CNVs/aneuploidy/repeats).

**Variant interpretation** follows ACMG/AMP criteria with ClinVar/gnomAD/in-silico support (Wang 2018 classified p.G141R likely pathogenic via PS4+PM2; **PMID 29849566**).

**Clinical criteria / differential diagnosis.** There is no DSM/ICD syndrome-specific criterion set; diagnosis = bilateral nonsyndromic sensorineural hearing loss + biallelic pathogenic ILDR1 variants. **Differential diagnosis:** other nonsyndromic recessive deafness genes — especially **GJB2/GJB6 (DFNB1)** (most common), and other tight-junction deafness genes such as **MARVELD2/tricellulin (DFNB49)** and **CLDN14 (DFNB29)** (both cited as mechanistically related in Morozko 2015); syndromic causes (e.g., Usher, Pendred) must be excluded by the absence of vestibular, visual, thyroid, or other systemic features.

**Screening:** Universal **newborn hearing screening** detects the phenotype; **carrier/cascade genetic screening** of consanguineous families identifies at-risk relatives.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** DFNB42 is **not life-limiting**; normal life expectancy, no disease-specific mortality or complications. **Not applicable.**
- **Morbidity / function:** The morbidity is **permanent bilateral hearing loss** and, if untreated in the prelingual period, impaired spoken-language, educational, and communicative development (Wang 2018 noted severely impaired speech perception). Disability is sensory/communicative, not systemic.
- **Disease course:** Stable (nonprogressive) in the classic form; slowly progressive in the p.P69H form. Hair-cell loss is irreversible, so **spontaneous recovery does not occur**.
- **Recovery with treatment:** With early hearing aids and/or **cochlear implantation** plus habilitation, auditory access and language outcomes can be substantially improved (general SNHL evidence; no DFNB42-specific outcome trial retrieved).
- **Prognostic factors:** Residual hearing/severity (genotype-dependent — Ig-domain hypomorphs retain more low-frequency hearing), and **age at intervention** (earlier = better language outcomes). No molecular prognostic biomarkers beyond genotype.
- **QoL measures:** No DFNB42-specific validated QoL data available.

---

## 12. Treatment

There is **no approved disease-specific or curative pharmacologic therapy**. Management is the standard hearing-habilitation pathway; an experimental gene therapy exists only in mice.

- **Pharmacotherapy / pharmacogenomics:** **None.** No drug targets this disorder. **Not applicable.**
- **Hearing amplification:** **Hearing aids** for moderate (and residual-hearing) cases.
- **Cochlear implantation:** Standard of care for severe-to-profound prelingual SNHL that does not benefit adequately from hearing aids — restores auditory input by bypassing lost hair cells (general SNHL practice; strongly relevant given the OHC-degeneration mechanism).
- **Supportive / rehabilitative:** Early intervention, auditory-verbal/speech-language therapy, educational support, and communication options (including sign language). 
- **Advanced / experimental therapeutics — gene therapy (preclinical, mouse only):** Isgrig et al. (2023, *Mol Ther*; **PMID 37481704**; DOI 10.1016/j.ymthe.2023.07.014) delivered **combined dual-AAV ILDR1 gene replacement** (AAV2.7m8-Cmv-Ildr1-EGFP targeting the organ of Corti + AAV8BP2-Cmv-Ildr1-EGFP targeting the lateral wall) via **posterior semicircular canal injection at P0–P5** in Ildr1^Gt(D178D03)Wrst (Ildr1^w−/−) mice. Outcomes: markedly improved **OHC survival** (apex OHC 46.6±2.69 treated vs 14.8±5.06 untreated; p<0.0001), partial restoration of cochlear structure, and improved ABR thresholds at P14 (8 kHz: 58.6±2.99 vs 74.3±2.97 dB SPL; p<0.01; DPOAEs recovered in 7/21), with ILDR1 "still detected 2 months after injection." However, benefit was **incomplete and not durable** — by P60 only 5/10 treated mice retained recordable ABRs, and the authors state the approach "may not be sufficient to completely restore and sustainably maintain hearing." This is **proof-of-concept preclinical work with no human data**.
- **Cell therapy, RNA therapy, immunotherapy, targeted therapy, surgery (beyond CI):** Not applicable / none reported.

**Treatment outcomes / adverse events:** No DFNB42-specific response-rate or adverse-event data (CI/hearing-aid outcomes follow general SNHL literature).

**NCIT intervention terms:** NCIT terms for "cochlear implantation," "hearing aid," and "gene therapy" are applicable in principle but were **not looked up this session**, so no CURIEs are asserted.

---

## 13. Prevention

- **Primary prevention:** Not possible for the genetic lesion itself. **Genetic counseling** of consanguineous and carrier families is the principal preventive measure; autosomal recessive inheritance confers a **25% recurrence risk** per pregnancy for carrier couples (standard AR risk; general principle).
- **Reproductive options:** Carrier testing, **cascade screening** of relatives, prenatal diagnosis, and **preimplantation genetic testing (PGT)** are available once the family's ILDR1 variants are known.
- **Secondary prevention / early detection:** **Universal newborn hearing screening** (AABR/OAE) enables early identification; **early intervention** (hearing aids/cochlear implants before ~6 months) mitigates the developmental/language consequences (tertiary prevention of disability).
- **Immunization / public-health / environmental interventions:** **Not applicable** (no infectious or environmental cause).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** ILDR1 is evolutionarily conserved — Borck (2011) described "the evolutionarily conserved immunoglobulin-like domain containing receptor 1" and documented orthologs in **mouse (Ildr1)** and **zebrafish (ildr1)**, the latter "prominently expressed in the developing ear and neuromasts of the lateral line" (**PMID 21255762**). NCBI Taxon IDs for human/mouse/zebrafish were not separately verified this session, so no CURIEs are asserted; NCBI GeneID for human ILDR1 is 286676.
- **Breed / natural disease in companion animals or wildlife:** No naturally occurring ILDR1-deafness in domestic animals was retrieved (OMIA not accessed this session). **Not available.**
- **Comparative biology:** The mouse recapitulates the human disease mechanism (postnatal hair-cell degeneration due to tTJ disruption), and the zebrafish inner-ear/neuromast expression supports a **conserved role in vertebrate hearing/mechanosensation** (Borck 2011; Morozko 2015; Higashi 2015).
- **Zoonotic / cross-species transmission:** **Not applicable** (non-infectious genetic disorder).

---

## 15. Model Organisms

**Mouse is the principal model** (mammalian, in vivo). Two independent knockout/knockdown lines and a gene-trap line recapitulate DFNB42:

| Model | Allele / type | Key phenotype | Source |
|---|---|---|---|
| Ildr1^w−/− (Swiss Webster) | **gene trap in intron 2** (null) | Severe HL by 2nd postnatal week, profound by 8 wk; no ABR at 90 dB peSPL; no DPOAE; **normal endocochlear potential**; rapid OHC degeneration; tricellulin mislocalized after week 1; freeze-fracture tTJ aberrations | Morozko et al. 2015, *Hum Mol Genet* (**PMID 25217574**; DOI 10.1093/hmg/ddu474) |
| Ildr1^k−/− (C57BL/6N) | **deletion of exons 3–5** | Profound SNHL at P35 (ABR ~85 dB SPL vs 5–40 dB WT); hair cells normal at birth, OHCs degenerate P12→P15 (IHCs later), caspase-3⁺ apoptosis from P12; tricellulin retained at TCs but depth-shifted; LSR/angulin-1 up >3-fold | Higashi et al. 2015, *PLoS ONE* (**PMID 25822906**; DOI 10.1371/journal.pone.0120674) |
| Ildr1^Gt(D178D03)Wrst | gene-trap (used for therapy) | Used to test dual-AAV ILDR1 gene replacement; partial rescue of OHCs, structure, and ABR | Isgrig et al. 2023, *Mol Ther* (**PMID 37481704**) |

**Genetic model types available:** constitutive knockout (exon deletion), gene-trap (hypomorph/null). No conditional/humanized DFNB42 mouse was retrieved.

**Phenotype recapitulation:** **High** — mouse nulls reproduce the core human features: congenital-onset (early-postnatal in mouse), bilateral, profound sensorineural hearing loss with the mechanistic hallmark of **cochlear hair-cell (especially OHC) degeneration** secondary to tTJ/tricellulin disruption. A key species difference/limitation: hair cells are present at birth and degenerate postnatally in mice, whereas the human loss is congenital/prelingual, and the mouse EP is normal (localizing the defect to the sensory epithelium/barrier, not strial K⁺ recycling).

**Model limitations:** timing differences (postnatal mouse vs prenatal human critical window); mouse vestibular expression without overt human vestibular disease; incomplete understanding of the exact death trigger (the K⁺-leak model is inferred by analogy, and tricellulin mislocalization alone was judged insufficient by Higashi et al.).

**In-vitro models:** **EpH4 mouse mammary epithelial cells** (with LSR/angulin-1 knockdown) expressing wild-type vs mutant ILDR1 were used to show that truncating mutants cause "severe mislocalization and complete failure of tricellulin recruitment," while Ig-domain missense p.P69H causes only "partial mislocalization" (Kim et al. 2015, **PMID 25668204**). **Zebrafish** (ildr1 expression in ear/neuromasts) served as a conservation model (Borck 2011).

**Model resources:** MGI (Ildr1), IMPC/KOMP-derived gene-trap alleles; specific repository IDs were not looked up this session.

---

## Summary of Evidence Types & Key Citations

- **Human clinical/genetic (family studies):** Borck et al. 2011 *AJHG* (**PMID 21255762**) — gene discovery, 11 families, 10 variants; Kim et al. 2015 *PLoS ONE* (**PMID 25668204**) — p.P69H milder phenotype; Tlili et al. 2017 *PLoS ONE* (**PMID 28945813**) — UAE variant + genotype–phenotype review; Wang et al. 2018 *Neural Plasticity* (**PMID 29849566**) — Chinese p.G141R, ~1.2% frequency; An et al. 2019 *Front Genet* (**PMID 30804975**) — Chinese c.427delT, variant-spectrum table.
- **Model organism (in vivo):** Morozko et al. 2015 *Hum Mol Genet* (**PMID 25217574**); Higashi et al. 2015 *PLoS ONE* (**PMID 25822906**); Isgrig et al. 2023 *Mol Ther* (**PMID 37481704**).
- **In vitro / computational:** Kim et al. 2015 (**PMID 25668204**).
- **Aggregated/reference resources:** OMIM #609646 & 609739; UniProt Q86SU0 (EBI Proteins API); OLS (MONDO/HP/GO/CL/UBERON/HGNC).

**Principal ontology annotations (all verified via OLS/EBI this session):** MONDO:0012326; HGNC:28741; HP:0000407, HP:0008619, HP:0000399, HP:0008527, HP:0012715, HP:0011476, HP:0001757, HP:0000408; GO:0061689, GO:0070160; CL:0000601, CL:0000589; UBERON:0001844, UBERON:0002227, UBERON:0005972.

**Gaps / not available this session:** DFNB42-specific prevalence/incidence, carrier frequencies, human omics, biomarkers, QoL instruments, OMIA/veterinary data, and NCIT/CHEBI/NCBITaxon CURIEs (not looked up — not asserted to avoid guessing). OMIM and PMC primary pages were inaccessible directly; their content was obtained via Europe PMC/EBI APIs and web search, and the complete Borck Table 1 (per-family variant assignments) was reconstructed from two independent review tables rather than the primary table itself.

**Sources (key URLs):** [Borck 2011 record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21255762&resultType=core&format=json) · [Morozko 2015](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4291242/fullTextXML) · [Higashi 2015](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4378975/fullTextXML) · [Kim 2015](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4323246/fullTextXML) · [Wang 2018](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5926476/fullTextXML) · [Tlili 2017](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5612695/fullTextXML) · [An 2019](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6370629/fullTextXML) · [Isgrig 2023](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10492026/fullTextXML) · [UniProt Q86SU0](https://www.ebi.ac.uk/proteins/api/proteins/Q86SU0) · [MONDO:0012326 (OLS)](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0012326) · [OMIM #609646](https://omim.org/entry/609646) · [OMIM 609739](https://omim.org/entry/609739)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 12 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 21 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

2 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28945813` *(abstract only)*: "the absence of the ILDR1 protein results in a severe to profound phenotype"
  - closest text in source: "In addition, by reviewing all reported ILDR1 mutations, we attempt to establish a genotype phenotype correlation to explain the phenotypic variability observed at low frequencies."
- `PMID:29849566`: "unanimously predicted to be pathogenic by … PolyPhen-2, SIFT, and MutationTaster"
  - closest text in source: "(4) The p.G141R mutation changes an evolutionarily conserved amino of ILDR1 (Figure 2) and is unanimously predicted to be pathogenic by computational analysis tools PolyPhen-2, SIFT, and MutationTaster"
- `PMID:28945813` *(abstract only)*: "likely lead to nonsense mediated decay of the mutated mRNA"
  - Text part not found as substring: 'likely lead to nonsense mediated decay of the mutated mRNA' (note: only abstract available for PMID:28945813, full text may contain this excerpt)
- `PMID:25822906`: "recruit tricellulin to [tricellular contacts] through direct or indirect interaction"
  - closest text in source: "Importantly, angulins recruit tricellulin to TCs through direct or indirect interaction between the cytoplasmic domain of angulins and the C-terminal cytoplasmic domain of tricellulin [ 8 , 9 ]"
- `PMID:25217574`: "tricellulin becomes mislocalized in the inner ear sensory epithelia … after the first postnatal week"
  - closest text in source: "ILDR1 is not required for recruitment of tricellulin to tTJs in the cochlea in vivo; however, tricellulin becomes mislocalized in the inner ear sensory epithelia of ILDR1 null mice after the first postnatal week"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1371/journal.pone.0185281`: "the absence of the ILDR1 protein results in a severe to profound phenotype"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1371/journal.pone.0116931`: "a wider audiologic phenotypic spectrum of DFNB42"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 18 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0012326` (7 mentions) - the report calls it "OLS"; MONDO calls it **autosomal recessive nonsyndromic hearing loss 42**
- `HP:0008619` (3 mentions) - the report calls it "bilateral", "Localization / lateralization:** **bilateral"; HP calls it **Bilateral sensorineural hearing impairment**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0008619` - called "bilateral", "Localization / lateralization:** **bilateral"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:21255762` (2 mentions)