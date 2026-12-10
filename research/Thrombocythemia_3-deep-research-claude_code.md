---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T02:52:38.485111'
end_time: '2026-12-09T02:56:30.569968'
duration_seconds: 232.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Thrombocythemia 3
  mondo_id: MONDO:0013794
  category: Mendelian
  causal_genes: JAK2
  omim_id: OMIM:614521
  synonyms: thrombocythemia 3, autosomal dominant, somatic mutation; thrombocythemia
    type 3; JAK2 familial thrombocytosis; familial thrombocytosis caused by mutation
    in JAK2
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
  web_search_requests: 14
  num_turns: 27
  total_cost_usd: 1.228221305
  session_id: 5864c878-d126-453f-9747-f8f83668877b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 86
  assistant_text_blocks: 11
citation_count: 27
reference_validation:
  total_references: 37
  verified: 34
  not_found: 2
  unverifiable: 1
  confabulation_rate: 0.056
  quotes_checked: 7
  quotes_valid: 7
  relevance_assessed: 34
  on_topic: 23
  unresolved_references:
  - DOI:10.1007/s12185-019-02725-8
  - DOI:10.1007/s00277-017-3209-1
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 48
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 13
  not_configured_terms:
  - GARD:0024950
  - MEDGEN:482755
  - OMIM:614521
  - UMLS:C3281125
  - EXT_ID:23535062
  - EXT_ID:24398328
  - EXT_ID:41053421
  - EXT_ID:31428969
  - EXT_ID:42891529
  - EXT_ID:29368262
  - EXT_ID:33712866
  - EXT_ID:25189721
  - ORPHA:71493
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Thrombocythemia 3
- **MONDO ID:** MONDO:0013794 (if available)
- **Causal gene(s):** JAK2
- **OMIM:** OMIM:614521
- **Synonyms:** thrombocythemia 3, autosomal dominant, somatic mutation; thrombocythemia type 3; JAK2 familial thrombocytosis; familial thrombocytosis caused by mutation in JAK2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Thrombocythemia 3** covering all of the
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

I'm collecting the primary papers on germline JAK2 thrombocytosis (I have PMIDs for Mead 2012/2013 and Marty 2014). Next I'm pulling the abstracts and checking ontology IDs.

Two lookups are running in the background: one pulls the abstracts from Europe PMC, the other checks ontology IDs. Meanwhile I'm searching for Orphanet and epidemiology information.

I'll start with the direct MONDO lookup and the two MONDO searches, then work through the other ontologies.

The direct lookup for MONDO:0013794 returns the label "thrombocythemia 3", not essential thrombocythemia. Next, the HP searches.

HP terms are done. Next, the GO searches.

GO is done. Next, the CL and UBERON searches.

CL and UBERON are done. Last batch: HGNC, NCIT, NCBITaxon and CHEBI.

All requested lookups returned HTTP 200. One correction first: MONDO:0013794 is labelled "thrombocythemia 3", not "essential thrombocythemia". The essential thrombocythemia term is MONDO:0005029.

## MONDO

**Direct lookup, MONDO:0013794** (not obsolete)
- obo_id: `MONDO:0013794`
- label: `thrombocythemia 3`
- definition: "Familial thrombocytosis in which the cause of the disease is a mutation in the JAK2 gene."
- exact synonyms: "thrombocythemia 3, autosomal dominant, somatic mutation", "thrombocythemia type 3", "JAK2 familial thrombocytosis", "familial thrombocytosis caused by mutation in JAK2", "thrombocythemia 3"
- related synonym: "THCYT3" (abbreviation)
- database cross-references: GARD:0024950, MEDGEN:482755, OMIM:614521, UMLS:C3281125

**Search "essential thrombocythemia"**
- `MONDO:0005029` "essential thrombocythemia" (exact label match)
- `MONDO:1013361` "essential thrombocythemia, non-human animal"
- `MONDO:0014707` "14q32 duplication syndrome"

**Search "hereditary thrombocytosis"**
- `MONDO:0019111` "familial thrombocytosis" (exact synonym "hereditary thrombocytosis")
- `MONDO:0018000` "hereditary thrombocytosis with transverse limb defect"

## HP
- Thrombocytosis: `HP:0001894` (exact)
- Splenomegaly: `HP:0001744` (exact)
- Thrombosis: not found as an exact label. The top 5 of 46 hits were "Deep venous thrombosis" (HP:0002625), "Cerebral venous thrombosis" (HP:0005305), "Recurrent deep vein thrombosis" (HP:0004850), "Hepatic vein thrombosis" (HP:0030243), "Splanchnic vein thrombosis" (HP:0030247). I did not check beyond the top 5.
- Increased megakaryocyte count: `HP:0005513` (exact)
- Erythrocytosis (polycythemia): the label is `HP:0001901` "Polycythemia", with "Erythrocytosis" as an exact synonym. The parenthetical "(polycythemia)" is not a label.
- Myelofibrosis: `HP:0011974` (exact)
- Headache: `HP:0002315` (exact)
- Abnormal bleeding: `HP:0001892` (exact)
- Increased mean platelet volume: `HP:0011877` (exact)

## GO
- JAK-STAT signaling pathway: not found as an exact label. Closest is `GO:0007259` "cell surface receptor signaling pathway via JAK-STAT", which has the exact synonym "receptor signaling pathway via JAK-STAT".
- megakaryocyte differentiation: `GO:0030219` (exact)
- thrombopoietin-mediated signaling pathway: `GO:0038163` (exact)
- platelet formation: `GO:0030220` (exact)
- protein tyrosine kinase activity: `GO:0004713` (exact)
- peptidyl-tyrosine phosphorylation: `GO:0018108` (exact)
- cytoplasmic side of plasma membrane: `GO:0009898` (exact)

## CL
- megakaryocyte: `CL:0000556` (exact)
- platelet: `CL:0000233` (exact)
- hematopoietic stem cell: `CL:0000037` (exact)
- megakaryocyte progenitor cell: `CL:0000553` (exact)
- erythrocyte: `CL:0000232` (exact)

## UBERON
- bone marrow: `UBERON:0002371` (exact)
- spleen: `UBERON:0002106` (exact)
- blood: `UBERON:0000178` (exact)

## HGNC (available in OLS as ontology `hgnc`)
- JAK2: `hgnc:6192` (confirmed; the lowercase prefix is how OLS returns it)
- MPL: `hgnc:7217`
- THPO: `hgnc:11795`

## NCIT
- Hydroxyurea: `NCIT:C560` (exact)
- Aspirin: `NCIT:C287` (exact)
- Ruxolitinib: `NCIT:C77888` (exact)
- Anagrelide: `NCIT:C28825` (exact)
- Interferon alfa: no exact label. Closest are `NCIT:C1953` "Recombinant Interferon Alfa-2b" and `NCIT:C2220` "Interferon Alfa-N1" (which has "Interferon Alfa" as an exact synonym).
- Ropeginterferon alfa-2b: `NCIT:C111892` labelled "Ropeginterferon Alfa-2B" (capital B; not an exact match to the query text).
- Antiplatelet agent: `NCIT:C1327` labelled "Antiplatelet Agent" (capitalisation differs).

## NCBITaxon
- Homo sapiens: `NCBITaxon:9606` (exact)
- Mus musculus: `NCBITaxon:10090` (exact)

## CHEBI
- hydroxyurea: `CHEBI:44423` (exact)
- aspirin: no exact label. The label `CHEBI:15365` is "acetylsalicylic acid", and "aspirin" is only a related synonym of it.
- ruxolitinib: `CHEBI:66919` (exact)
- anagrelide: `CHEBI:142290` (exact)

## URLs read
All are `https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=<ont>&exact=false&rows=5` for the terms above, plus `https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013794`.

The ontology lookups are back. MONDO:0013794 is confirmed, along with its definition and cross-references. I'm still waiting on the abstracts.

All ten URLs were read. Every page came back from a non-preapproved source, so each quote is under 125 characters, and the surrounding text is my own. Items 6 and 7 have no abstract in Europe PMC, so they have no abstract quotes.

**1. PMID 23535062**
Mead AJ et al. "Impact of isolated germline JAK2V617I mutation on human hematopoiesis." Blood. 2013;121(20):4156-4165. doi:10.1182/blood-2012-05-430926
- "We recently described a germline JAK2V617I mutation in a family with hereditary thrombocytosis"
- "JAK2V617I is likely to be the sole driver mutation"
- "JAK2V617I demonstrated more activity than wild-type JAK2 but substantially less than JAK2V617F"
- "JAK2V617I induces sufficient cytokine hyperresponsiveness in the absence of other molecular events"
- "Phenotypic hematopoietic stem cells (HSCs) were increased in the blood and bone marrow"

**2. PMID 24398328**
Marty C et al. "Germ-line JAK2 mutations in the kinase domain are responsible for hereditary thrombocytosis and are resistant to JAK2 and HSP90 inhibitors." Blood. 2014;123(9):1372-1383. doi:10.1182/blood-2013-05-504555
- "We have identified 2 families with hereditary thrombocytosis presenting novel heterozygous germ-line mutations of JAK2"
- "induced spontaneous growth of Ba/F3-thrombopoietin receptor (MPL) but not of Ba/F3-human receptor of erythropoietin cells"
- "The JAK2 R867Q and S755R/R938Q proteins had significantly longer half-lives compared with JAK2 V617F"
- "these mutants were less sensitive to JAK2 and HSP90 inhibitors than JAK2 V617F"
- "may confer a weak activation of signaling specifically dependent on MPL"

**3. Search: Etheridge AND JAK2 AND R564Q (6 hits)**
The hits are 41053421 (same record as item 4), 39657124, 33692849, 33712866 (item 8), 23926457, and PMC3563175. Only 39657124 adds new abstract text.
- PMID 39657124: Stewart BL et al. "JAK2 p.R564 germ line variants associated with hereditary thrombocythemia and hematologic neoplasms." Blood Adv. 2025;9(7):1534-1543. doi:10.1182/bloodadvances.2024013661
  - "Recently, there has been a heightened interest in understanding germ line predisposition to hematologic malignancies"
  - "to describe 12 patients with germ line variants at amino acid position 564 of JAK2"
  - "confirmation of JAK2 R564L as a germ line variant associated with MPN"
  - "the symptomatic burden for many of the individuals in this series is comparable with that of individuals"
  - "Continued research is essential to further characterize the penetrance of these conditions"

**4. PMID 41053421**
Franco S et al. "Germline JAK2 R564Q variants presenting as hereditary thrombocytosis: case report." BJC Rep. 2025;3(1):69. doi:10.1038/s44276-025-00186-7. PMC12501285
- "The first activating germline JAK2 variant encoding a residue other than V617F"
- "p.Arg564Gln (R564Q), a gain-of-function missense variant"
- "rare variants of low population frequency/high penetrance alleles, often in JAK2"
- "we noted a pattern of familial aggregation, presence of congenital thrombocythemia"
- "should sway consensus regarding the pathogenicity of this variant toward LP"

**5. PMID 31428969**
Yoshimitsu M et al. "Essential thrombocytosis attributed to JAK2-T875N germline mutation." Int J Hematol. 2019;110(5):584-590. doi:10.1007/s12185-019-02725-8
- "identified by exome sequencing in a patient with essential thrombocytosis (ET) who had a family history of suspecting ET"
- "showed increased levels of phosphorylated JAK2 and Erk"
- "Enhanced STAT3 and STAT5 activity was confirmed by promoter assay"
- "JAK2-T875N-transduced Ba/F3 cells showed increased cellular growth without IL-3 stimulation"
- "this is the first case of ET caused by JAK2-T875N mutation with a family history of thrombocytosis"

**6. PMID 42891529**
Beziat G et al. "A Novel Molecular Etiology of Paradoxical Hereditary Thrombocytosis Caused by Germline JAK2 Loss-of-Function." Am J Hematol. Electronic publication 2026-10-17; the record lists the print issue as 2027 Jan, volume 102, pages 114-117. doi:10.1002/ajh.70524
- No abstract is available in Europe PMC; the record is a letter. Only the title is available, so no abstract quotes can be given.

**7. PMID 29368262**
Maie K et al. Ann Hematol. 2018;97(4):737-739. doi:10.1007/s00277-017-3209-1. Title, verbatim, including the typo in the record: "Progression to polythythemia vera from familial thrombocytosis with germline JAK2 R867Q mutation."
- No abstract is available in Europe PMC; the record is a letter.

**8. PMID 33712866**
Stockklausner C et al. "Thrombocytosis in children and adolescents-classification, diagnostic approach, and clinical management." Ann Hematol. 2021;100(7):1647-1665. doi:10.1007/s00277-021-04485-0. Review.
- "Primary hereditary thrombocytosis may be caused by germline mutations"
- "thrombopoietin (THPO) and its receptor c-MPL (MPL) or the receptor's effector kinase Januskinase2 (JAK2)"
- "no consensus guidelines for pediatric thrombocytosis exist"
- "differences in the epidemiology and molecular pathogenesis of childhood thrombocytosis as compared to adults"

**9. PMID 25189721**
Hong WJ, Gotlib J. "Hereditary erythrocytosis, thrombocytosis and neutrophilia." Best Pract Res Clin Haematol. 2014;27(2):95-106. doi:10.1016/j.beha.2014.07.002. Review.
- "are rare inherited syndromes which exhibit Mendelian inheritance"
- "germline mutations in JAK2, distinct from JAK2 V617F"
- "The mutational basis for most hereditary myeloproliferative disorders has yet to be identified"

**10. Search: "hereditary thrombocytosis" AND JAK2 AND germline (lite, pageSize 40)**
The total hit count is 66. Only the first 40 are listed here, and a next-page cursor exists. Records are listed as PMID, year, title.
1. 42891529, 2027 (epub 2026), A Novel Molecular Etiology of Paradoxical Hereditary Thrombocytosis Caused by Germline JAK2 Loss-of-Function
2. 43048282, 2026, A novel Germline JAK2 Splice-Site Variant Causing Exon 10 Skipping in a Patient with an ET-Like Thrombocytosis Phenotype and Early-Onset Tophaceous Gout
3. 43109068, 2026, Erythromelalgia Unmasking a Triple-Negative Essential Thrombocytosis Phenotype After Recurrent Arterial Thrombosis Misdiagnosed As Peripheral Vascular Disease
4. 41053421, 2025, Germline JAK2 R564Q variants presenting as hereditary thrombocytosis: case report
5. 42846979, 2026, The thrombopoietin receptor S264F mutant drives MPN with marrow fibrosis through a dual mechanism
6. 40841769, 2025, Germline Jak2-R1063H mutation interferes with normal hematopoietic development and increases risk of thrombosis and leukemic transformation
7. 39644028, 2024, Molecular profiling in MPN: who should have it and why?
8. 37278343, 2023, JAK2 p.V617F Variants in Non-Blood DNA from Patients with Polycythemia Vera
9. 37939832, 2024, Germline MPL mutations may be a rare cause of "triple-negative" thrombocytosis
10. 36811253, 2023, Identification of putative noncanonical driver mutations in patients with essential thrombocythemia
11. 38254802, 2024, Myeloproliferative Neoplasms: Diseases Mediated by Chronic Activation of STAT Proteins
12. 36252553, 2022, JAK: Not Just Another Kinase
13. 34350386, 2021, Identification of a JAK2 FERM Domain Variant Associated With Hereditary Thrombocytosis
14. 40507313, 2025, Current Advances in the Diagnosis and Treatment of Major Myeloproliferative Neoplasms
15. 39283476, 2024, A review on the functional characteristics of the c-Myeloproliferative Leukaemia (c-MPL) gene and its isoforms
16. 40104156, 2025, Educational Case: Essential thrombocythemia
17. 33712866, 2021, Thrombocytosis in children and adolescents-classification, diagnostic approach, and clinical management
18. 36347013, 2023, Genetic basis and molecular profiling in myeloproliferative neoplasms
19. 34756243, 2021, The MPL mutation
20. 31808840, 2019, Diagnostic workflow for hereditary erythrocytosis and thrombocytosis
21. 34489506, 2021, Cell-autonomous megakaryopoiesis associated with polyclonal hematopoiesis in triple-negative essential thrombocythemia
22. 34833034, 2021, Genetic Landscape of Myeloproliferative Neoplasms with an Emphasis on Molecular Diagnostic Laboratory Testing
23. 35449633, 2022, Familial Essential Thrombocythemia With Novel MPL L502G and G208K Mutations
24. 31428969, 2019, Essential thrombocytosis attributed to JAK2-T875N germline mutation
25. 29567786, 2018, Germline JAK2 L611S mutation in a child with thrombocytosis
26. 31618985, 2019, Experimental Modeling of Myeloproliferative Neoplasms
27. 28979237, 2017, Identification of MPL R102P Mutation in Hereditary Thrombocytosis
28. 36130297, 2022, Genomic profiling for clinical decision making in myeloid neoplasms and acute leukemia
29. 33880431, 2021, Low-Risk Essential Thrombocythemia: A Comprehensive Review
30. 28955303, 2017, Genetic Alterations of the Thrombopoietin/MPL/JAK2 Axis Impacting Megakaryopoiesis
31. 35819517, 2022, EAHP 2020 workshop proceedings, pediatric myeloid neoplasms
32. 33122102, 2021, Human growth disorders associated with impaired GH action: Defects in STAT5B and JAK2
33. 35205715, 2022, Understanding Aberrant Signaling to Elude Therapy Escape Mechanisms in Myeloproliferative Neoplasms
34. 34097561, 2021, The thrombopoietin receptor: revisiting the master regulator of platelet production
35. 32554558, 2020, Clonal hematopoietic mutations linked to platelet traits and the risk of thrombosis or bleeding
36. 31942538, 2019, Children and Adolescents with Chronic Myeloproliferative Neoplasms: Still an Unmet Biological and Clinical Need?
37. 34502524, 2021, Megakaryopoiesis and Platelet Biology: Roles of Transcription Factors and Emerging Clinical Implications
38. 25195195, 2014, Back to biology: new insights on inheritance in myeloproliferative disorders
39. 33403355, 2021, Challenges and Perspectives for Therapeutic Targeting of Myeloproliferative Neoplasms
40. 33533142, 2021, Clinical utility of targeted next-generation sequencing for the diagnosis of myeloid neoplasms with germline predisposition

**Coverage notes**
- Treatment sensitivity is covered only by items 2 and 3 (JAK2 and HSP90 inhibitor sensitivity). Progression to PV is named only in the title of item 7.
- Inheritance and penetrance appear in items 4, 3, and 9. None of the abstracts give quantitative penetrance.

**URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23535062%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24398328%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Etheridge%20AND%20JAK2%20AND%20R564Q&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41053421%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31428969%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42891529%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29368262%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33712866%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25189721%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22hereditary%20thrombocytosis%22%20AND%20JAK2%20AND%20germline&resultType=lite&format=json&pageSize=40

The abstracts are back: Europe PMC confirms Marty et al. as the authors of PMID 24398328. I'm writing the report now.

# Thrombocythemia 3 (THCYT3; MONDO:0013794; OMIM:614521): research report

**Scope and interpretation.** This report covers **MONDO:0013794 (thrombocythemia 3)**. The causal gene is ***JAK2*** (HGNC:6192). MONDO defines the entity as *"Familial thrombocytosis in which the cause of the disease is a mutation in the JAK2 gene"* (MONDO record retrieved via EBI OLS4).

The OMIM title "thrombocythemia 3, autosomal dominant, **somatic mutation**" combines two different things under one entry:
- the **germline** *JAK2* hereditary thrombocytosis families;
- **somatic** *JAK2* (V617F) essential thrombocythemia, which is a myeloproliferative neoplasm.

Under design-decisions §3a I keep them apart. The germline syndrome is the focus here. Somatic ET appears only where it is needed for contrast, diagnosis or treatment, and is labelled as such. **This is a lump/split decision for you to make:** whether MONDO:0013794 should be curated as germline only, or should also carry somatic ET (which already has its own term, MONDO:0005029 (essential thrombocythemia)).

**Sources and their limits.** PubMed article pages returned a bot-check page, so I read abstracts through the Europe PMC REST API. Quoted passages are exact strings from those abstracts and some are short fragments. I could not open the OMIM entry text, the live Orphanet page, ClinVar, gnomAD or ClinGen. Statements attributed to those resources come from mirrors or search snippets and are marked as such.

---

## 1. Disease information

**Overview.** THCYT3 is autosomal dominant thrombocytosis caused by activating germline variants in *JAK2*, the kinase that signals downstream of the thrombopoietin receptor (MPL). The first family was reported in 2012 with *JAK2* V617I (Mead et al., NEJM 2012, PMID 22397670, a letter with no abstract). Most families have isolated thrombocytosis and a higher thrombotic risk. Some variants give a more MPN-like picture.

**Identifiers**

| Resource | ID | Source / status |
|---|---|---|
| MONDO | MONDO:0013794 (thrombocythemia 3) | OLS4, verified |
| OMIM | 614521 | MONDO xref, verified |
| MedGen / UMLS | 482755 / C3281125 | MONDO xref, verified |
| GARD | 0024950 | MONDO xref, verified |
| Parent grouping | MONDO:0019111 (familial thrombocytosis), with exact synonym "hereditary thrombocytosis" | OLS4, verified |
| Orphanet | ORPHA:71493 "Familial thrombocytosis". This is the grouping; I found no *JAK2*-specific ORPHA code. | From a Helmholtz PhenoDis mirror ([link](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6212)); the live Orphanet page was not checked |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Gap. D75.83 (thrombocytosis) and D47.3 (ET) are plausible codes but were **not verified** |

**Synonyms (from MONDO):** thrombocythemia 3, autosomal dominant, somatic mutation; thrombocythemia type 3; JAK2 familial thrombocytosis; familial thrombocytosis caused by mutation in JAK2; THCYT3.

**Type of evidence.** All of it is aggregated from case reports and family studies plus disease-level databases. I found no EHR-scale cohort.

## 2. Etiology

**Causal factors.** Heterozygous germline gain-of-function *JAK2* missense variants, all in the pseudokinase (JH2) or kinase (JH1) domain, apart from one FERM-domain report.

| Variant | Domain | Primary source | Key evidence (exact abstract text) |
|---|---|---|---|
| V617I | JH2 | Mead 2012, PMID 22397670 (letter); Mead 2013, PMID 23535062 | "JAK2V617I is likely to be the sole driver mutation"; "JAK2V617I demonstrated more activity than wild-type JAK2 but substantially less than JAK2V617F" |
| R867Q | JH1 | Marty 2014, PMID 24398328 | "We have identified 2 families with hereditary thrombocytosis presenting novel heterozygous germ-line mutations of JAK2" |
| S755R/R938Q (in cis) | JH2 and JH1 | Marty 2014, PMID 24398328 | "induced spontaneous growth of Ba/F3-thrombopoietin receptor (MPL) but not of Ba/F3-human receptor of erythropoietin cells" |
| R564Q | JH2 | Etheridge et al., Blood 2014;123(7):1059–68 (PMID not retrieved); Franco 2025, PMID 41053421 | "p.Arg564Gln (R564Q), a gain-of-function missense variant" (PMID 41053421) |
| R564L and other R564 variants | JH2 | Stewart 2025, PMID 39657124 | "to describe 12 patients with germ line variants at amino acid position 564 of JAK2"; "confirmation of JAK2 R564L as a germ line variant associated with MPN" |
| T875N | JH1 | Yoshimitsu 2019, PMID 31428969 | "this is the first case of ET caused by JAK2-T875N mutation with a family history of thrombocytosis" |
| L611S | JH2 | PMID 29567786, "Germline JAK2 L611S mutation in a child with thrombocytosis" | Title only; abstract not read |
| F556V | JH2 | Meggendorfer et al., Haematologica 2025;110:485, doi:10.3324/haematol.2024.285329 (PMID not retrieved) | Mother and all three siblings were heterozygous, at about 50% VAF in blood (journal page via search snippet) |
| R683G | JH2 | Carreño-Tarragona et al., Leukemia 2021, doi:10.1038/s41375-021-01239-9 | Five family members had "thrombocytosis and massive splenomegaly" (search snippet of the journal page) |
| FERM-domain variant | FERM | PMID 34350386 | Title only |
| Splice-site variant causing exon 10 skipping | — | PMID 43048282 (2026) | Title only |
| G571S, G335D, V625F | — | Described as "classified as germline" in the Meggendorfer letter | Secondary claim only; primary sources not retrieved |

**Two discordant leads to flag:**
- **A germline *JAK2* loss-of-function variant causing "paradoxical" hereditary thrombocytosis.** Beziat et al., Am J Hematol 2026 (epub 17 Oct 2026), PMID 42891529, doi:10.1002/ajh.70524. It is a letter with no abstract; I have only the title. It contradicts the gain-of-function model and needs full-text review before curation.
- ***JAK2* R1063H.** PMID 40841769 (2025) is titled "Germline Jak2-R1063H mutation interferes with normal hematopoietic development and increases risk of thrombosis and leukemic transformation." A review snippet describes R1063H as conferring only weak hypersensitivity and probably not being enough on its own to cause thrombocytosis. I would treat it as a risk allele, not as a THCYT3 cause.

**Environmental, protective and gene–environment factors.** I found no reported environmental, protective or GxE factors for germline THCYT3.

**Hereditary thrombocytosis genes outside this entry:** *THPO* (HGNC:11795) and *MPL* (HGNC:7217), as summarised in the review PMID 33712866. MPL S505N belongs to the *MPL* entry, not THCYT3.

## 3. Phenotypes

Frequencies are not quantifiable. No cohort reports a percentage for germline *JAK2*.

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Thrombocytosis | HP:0001894 (Thrombocytosis) | Defining; essentially all affected carriers | PMIDs 22397670, 24398328, 41053421 |
| Thrombosis (arterial or venous) | No exact HP "Thrombosis" label found; nearest are HP:0002625 (Deep venous thrombosis) and HP:0005305 (Cerebral venous thrombosis) | Hereditary *JAK2*/*MPL* patients typically present with "isolated thrombocytosis and an increased risk of thrombosis" (snippet of the R683G letter) | doi:10.1038/s41375-021-01239-9 |
| Splenomegaly | HP:0001744 (Splenomegaly) | Uncommon; "massive" in the R683G family | Same |
| Increased megakaryocyte count | HP:0005513 (Increased megakaryocyte count) | Marrow finding; frequency unknown | Inferred from MPN biology, not documented for germline cases |
| Polycythemia (progression) | HP:0001901 (Polycythemia) | Single case: R867Q progressing to PV | PMID 29368262 (title only) |
| Hematologic neoplasm / MPN | — | Reported among R564 carriers | PMID 39657124 |
| Symptom burden | — | "the symptomatic burden for many of the individuals in this series is comparable with that of individuals" with MPN | PMID 39657124 |
| Congenital thrombocythemia (onset in infancy) | — | "presence of congenital thrombocythemia" | PMID 41053421 |
| Gout (2026 splice-site case) | — | Single case | PMID 43048282 (title) |

Other HP terms that may apply (all verified IDs): HP:0011974 (Myelofibrosis), HP:0002315 (Headache), HP:0001892 (Abnormal bleeding), HP:0011877 (Increased mean platelet volume). None of these is documented for germline *JAK2* in the abstracts I read.

**Quality of life.** I found no EQ-5D, SF-36 or MPN-SAF data specific to THCYT3. The only relevant statement is the symptom-burden comparison in PMID 39657124.

## 4. Genetic and molecular information

- **Gene:** *JAK2*, HGNC:6192, 9p24.1 (MedGen mirror). The OMIM gene MIM number was not retrieved.
- **Mechanism:** gain of function. V617I signals more than wild type but much less than V617F (PMID 23535062). Kinase-domain mutants "may confer a weak activation of signaling specifically dependent on MPL" (PMID 24398328).
- **Variant class:** germline heterozygous missense variants, plus one splice-site variant (PMID 43048282).
- **ACMG classification:** the R564Q case report argues the evidence "should sway consensus regarding the pathogenicity of this variant toward LP" (PMID 41053421). ClinVar and ClinGen were not queried; there is no ClinGen validity assertion I could verify.
- **Population allele frequency:** gnomAD not checked. The R564Q paper describes these as "rare variants of low population frequency/high penetrance alleles, often in JAK2" (PMID 41053421).
- **Germline vs somatic:** several of the same residues are also somatic driver or passenger events. R867Q has been reported in acute leukemia (PMID 31199972) and R938Q somatically in pediatric ALL (PMID 29025600); both are titles from the search listing, and I did not read the abstracts. Germline status needs non-hematopoietic tissue or segregation. The F556V study confirmed it in a second tissue at about 50% VAF.
- **Modifiers, epigenetics, chromosomal changes:** none reported for germline THCYT3.

## 5. Environmental information

Not applicable or not reported. There is no known environmental, lifestyle or infectious trigger.

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous germline gain-of-function *JAK2* variant, usually in JH2 (V617I, R564Q/L, F556V, R683G) or JH1 (R867Q, S755R/R938Q, T875N), **leads to** mildly increased JAK2 kinase activity. This is demonstrated in vitro (PMIDs 23535062, 24398328, 31428969).
2. Mutant JAK2 bound to MPL **results in** cytokine-independent or hypersensitive signalling that is preferentially MPL-dependent. Ba/F3-MPL cells grew spontaneously; Ba/F3-EPOR cells did not (PMID 24398328). For kinase-domain mutants, longer protein half-life and HSP90 binding **lead to** increased MPL surface expression (Marty 2014 abstract, as summarised in the search snippet).
3. Downstream STAT3, STAT5 and ERK activation follows (T875N: "Enhanced STAT3 and STAT5 activity was confirmed by promoter assay", PMID 31428969). This **leads to** proliferation and survival of the megakaryocytic lineage. R564Q suppressed apoptosis in Ba/F3-MPL cells (Etheridge 2014, per search snippet).
4. **Branch A (most families).** Hyperresponsive megakaryopoiesis with polyclonal hematopoiesis and no clonal second hit ("JAK2V617I induces sufficient cytokine hyperresponsiveness in the absence of other molecular events", PMID 23535062) **results in** lifelong thrombocytosis. The rise in phenotypic HSCs (PMID 23535062) contributes.
5. **Branch B (some variants and families).** Stronger or broader signalling **results in** an MPN-like phenotype: R683G with massive splenomegaly and signalling through IFNGR; progression to PV with R867Q (PMID 29368262); neoplasms in R564 carriers (PMID 39657124). It is not known whether somatic second hits are needed. That point is inferred, not demonstrated.
6. Thrombocytosis, likely together with platelet activation, **results in** thrombotic events. This step is **inferred** by analogy with ET; I retrieved no germline-specific mechanistic data.

**Ontology terms (all verified)**
- **GO:** GO:0007259 (cell surface receptor signaling pathway via JAK-STAT), GO:0038163 (thrombopoietin-mediated signaling pathway), GO:0030219 (megakaryocyte differentiation), GO:0030220 (platelet formation), GO:0004713 (protein tyrosine kinase activity), GO:0018108 (peptidyl-tyrosine phosphorylation)
- **CL:** CL:0000037 (hematopoietic stem cell), CL:0000553 (megakaryocyte progenitor cell), CL:0000556 (megakaryocyte), CL:0000233 (platelet)

**Omics, single-cell and CRISPR screens:** none specific to germline THCYT3 found.

## 7. Anatomical structures affected

- **Primary:** UBERON:0002371 (bone marrow), the megakaryocytic lineage.
- **Expressed in:** UBERON:0000178 (blood).
- **Secondary:** UBERON:0002106 (spleen), in the R683G family. The vascular system is affected through thrombosis.
- **Subcellular:** JAK2 acts at the receptor's cytoplasmic face, GO:0009898 (cytoplasmic side of plasma membrane). That is my mechanistic inference, not taken from a cited abstract.
- **Lateralization:** not applicable.

## 8. Temporal development

- **Onset:** can be congenital or in childhood ("presence of congenital thrombocythemia", PMID 41053421; the L611S child, PMID 29567786). Many cases are found as adults on an incidental blood count. No onset distribution has been published.
- **Course:** usually stable and lifelong. Rarely it progresses to PV or MPN (PMIDs 29368262, 39657124).
- **Pediatric framing:**
  - "no consensus guidelines for pediatric thrombocytosis exist" (PMID 33712866).
  - The same review stresses "differences in the epidemiology and molecular pathogenesis of childhood thrombocytosis as compared to adults."
  - Children with apparent ET who are negative for *JAK2* V617F, *CALR* and *MPL* should be tested for germline variants.
  - The review's recommendation, "Testing for alternative THPO or MPL mutations is recommended in the setting of presumed hereditary thrombocytosis," is a search snippet of PMID 33712866, not abstract text.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (OMIM/MedGen; family segregation in PMIDs 24398328 and 41053421; the F556V family).
- **Penetrance:** apparently high, but not quantified. "Continued research is essential to further characterize the penetrance of these conditions" (PMID 39657124).
- **Expressivity:** variable, from isolated thrombocytosis to an MPN-like syndrome with massive splenomegaly.
- **Anticipation, mosaicism, founder effects, carrier frequency:** none reported.
- **Prevalence:** unknown. Orphanet ORPHA:71493 lists "No data available" (mirror only).
- **Share of hereditary thrombocytosis:** a search-snippet review claims driver mutations explain 10–20% of hereditary thrombocytosis. The figure is unverified and not *JAK2*-specific.
- **Sex ratio, geography:** not reported. Families come from the UK, France, the US, Japan, Spain and Germany, judging by the authors' affiliations; this is an inference.

## 10. Diagnostics

**Laboratory.** Persistent platelet count above 450 × 10⁹/L (ET threshold from the WHO/ICC criteria as cited in reviews; not separately verified). Look for a family history. Somatic *JAK2* V617F, *CALR* and *MPL* tests are usually negative (that is, "triple-negative"), or the result shows an atypical *JAK2* variant at about 50% VAF.

**Genetic testing**
- Run an NGS myeloid or hereditary thrombocytosis panel covering *JAK2*, *MPL* and *THPO*, and include *SH2B3* (germline loss of function is an emerging cause of triple-negative thrombocytosis; Haematologica 2026 search snippet).
- Confirm germline status in non-hematopoietic DNA (skin fibroblasts, hair, nails) or by segregation in relatives. A VAF near 50% suggests germline origin but does not prove it.
- Exome sequencing found T875N (PMID 31428969). A diagnostic workflow review exists (PMID 31808840, title only).
- CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.

**Differential diagnosis**
- Somatic ET: MONDO:0005029 (essential thrombocythemia), with *CALR* and *MPL* drivers.
- *MPL*- or *THPO*-related hereditary thrombocytosis.
- Reactive thrombocytosis, which is common in children with infection, iron deficiency or inflammation (PMID 33712866 scope).
- Triple-negative ET with polyclonal megakaryopoiesis (PMID 34489506, title).
- PV / MPN.

**Screening:** cascade testing of relatives is reasonable. The F556V authors suggested family surveillance be discussed (journal page snippet). No guideline exists.

## 11. Outcome and prognosis

- No survival or mortality data exist for germline THCYT3.
- **Complications:** thrombosis; rarely progression to PV, MPN or myelofibrosis. Leukemia was reported in the F556V family (B-ALL after CML in the mother), and PMID 40841769 links R1063H to leukemic transformation risk in a model. It is unclear whether this is a true malignancy predisposition, which matters for counselling.
- **Prognostic factors:** unknown. The ET risk scores (age, prior thrombosis, *JAK2* status; Tefferi/Vannucchi/Barbui 2024, PMID 38269572) were built on somatic ET and have **not been validated** for germline *JAK2*.

## 12. Treatment

There are no germline-specific trials. Management is extrapolated from ET (PMID 38269572; search snippets of the 2024 AJH update):

| Intervention | NCIT / CHEBI | Evidence |
|---|---|---|
| Low-dose aspirin | NCIT:C287 (Aspirin); CHEBI:15365 (acetylsalicylic acid) | ET guidance, PMID 38269572 |
| Hydroxyurea, the first-line cytoreductive agent for high-risk patients | NCIT:C560 (Hydroxyurea); CHEBI:44423 (hydroxyurea) | PMID 38269572 |
| Pegylated interferon-α, also first-line; ropeginterferon | NCIT:C111892 (Ropeginterferon Alfa-2B) | PMID 38269572 |
| Anagrelide | NCIT:C28825 (Anagrelide); CHEBI:142290 (anagrelide) | Austrian ET recommendations, PMID 33215234 (snippet) |
| Ruxolitinib (JAK1/2 inhibitor) | NCIT:C77888 (Ruxolitinib); CHEBI:66919 (ruxolitinib) | Genotype-dependent; see below |

**Genotype-guided observations from in vitro work only:**
- Kinase-domain germline mutants "were less sensitive to JAK2 and HSP90 inhibitors than JAK2 V617F" (PMID 24398328).
- R564Q cells were *more* sensitive to ruxolitinib than V617F cells (Etheridge 2014, per search snippet).
- Hydroxyurea in children raises long-term safety concerns. That is general pediatric knowledge, not taken from a retrieved source here.

Gene, cell and RNA therapies: none. Allogeneic HSCT is reserved for neoplastic progression; I retrieved no data on it.

## 13. Prevention

- **Primary:** none.
- **Secondary:** cascade testing and blood-count surveillance of at-risk relatives, including children.
- **Tertiary:** thromboprophylaxis with aspirin; manage cardiovascular risk factors (extrapolated from ET).
- **Genetic counselling:** 50% recurrence risk per pregnancy (autosomal dominant). PGT or prenatal testing is technically feasible; no source addresses it.

## 14. Other species

- I found no naturally occurring germline *JAK2* thrombocytosis in animals.
- MONDO has MONDO:1013361 (essential thrombocythemia, non-human animal); its OMIA and species links were not checked.
- Orthologs (mouse *Jak2*, etc.) were not retrieved from NCBI Gene.

## 15. Model organisms

- **Germline-equivalent models:**
  - The *Jak2* R1063H germline mouse (NCBITaxon:10090 (Mus musculus); PMID 40841769, title only).
  - Ba/F3-MPL and Ba/F3-EPOR cell systems (PMIDs 24398328, 31428969).
  - Human carrier HSC studies (PMID 23535062).
- **Somatic ET models, for contrast:**
  - The Li et al. 2010 conditional human *JAK2* V617F knock-in produces an ET-like phenotype: "modest increases in hemoglobin and platelet levels reminiscent of human JAK2 V617F-positive essential thrombocythemia" (search snippet; PMID not retrieved).
  - The Mullally and Marty 2010 *Jak2* V617F knock-ins are PV-like.
- **Limitation:** no knock-in mouse for a classic germline THCYT3 allele (V617I, R564Q, R867Q) was found.

---

## Summary of gaps

1. I could not read the OMIM 614521 text, the live Orphanet page, ClinVar, ClinGen or gnomAD.
2. PMIDs are missing for Etheridge 2014 (R564Q), Meggendorfer 2025 (F556V), Carreño-Tarragona 2021 (R683G) and Li 2010. These citations rest on DOIs or journal pages.
3. The germline *JAK2* loss-of-function letter (PMID 42891529) is title-only, and it conflicts with the gain-of-function model.
4. No quantitative penetrance, frequency, prevalence or outcome data exist.
5. Curation decision: should THCYT3 cover germline only, or keep OMIM's somatic ET content?

Sources: [Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/), [EBI OLS4](https://www.ebi.ac.uk/ols4/), [PhenoDis Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6212), [MedGen C3281125 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C3281125/index.html), [Haematologica F556V](https://haematologica.org/article/view/haematol.2024.285329/77543), [Leukemia R683G](https://www.doi.org/10.1038/s41375-021-01239-9), [Stony Brook R564Q record](https://researchconnect.stonybrook.edu/en/publications/a-novel-activating-germline-jak2-mutation-jak2rsub564subq-causes-/), [PMC4752213](https://pmc.ncbi.nlm.nih.gov/articles/PMC4752213), [PMC10646774 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC10646774/table/tbl2), [PMC8195939](https://pmc.ncbi.nlm.nih.gov/articles/PMC8195939), [PMC3145111](https://pmc.ncbi.nlm.nih.gov/articles/PMC3145111), [PubMed 38269572](https://pubmed.ncbi.nlm.nih.gov/38269572/), [PubMed 33215234](https://pubmed.ncbi.nlm.nih.gov/33215234/), [CKB 24398328](https://ckb.jax.org/reference/show/3844), [Oxford Mead 2012](https://www.imm.ox.ac.uk/publications/321010/modal).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 1 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 34 |
| On topic | 23 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/s12185-019-02725-8` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s00277-017-3209-1` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 48 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Not in the configured ontologies | 13 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `GARD:0024950` (1 mention)
- `MEDGEN:482755` (1 mention)
- `OMIM:614521` (2 mentions)
- `UMLS:C3281125` (1 mention)
- `EXT_ID:23535062` (2 mentions)
- `EXT_ID:24398328` (2 mentions)
- `EXT_ID:41053421` (2 mentions)
- `EXT_ID:31428969` (2 mentions)
- `EXT_ID:42891529` (2 mentions)
- `EXT_ID:29368262` (2 mentions)
- `EXT_ID:33712866` (2 mentions)
- `EXT_ID:25189721` (2 mentions)
- `ORPHA:71493` (2 mentions)

48 of 64 terms resolved to a current term; the rest could not be looked up either way.