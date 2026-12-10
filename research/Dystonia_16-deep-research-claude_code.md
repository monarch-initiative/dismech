---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T19:43:14.108798'
end_time: '2026-12-09T19:52:21.107037'
duration_seconds: 547.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PRKRA-Related Dystonia
  mondo_id: MONDO:0012789
  category: Mendelian
  causal_genes: PRKRA
  omim_id: OMIM:612067
  synonyms: dystonia type 16; DYT-PRKRA; DYT16; PRKRA dystonic disorder; dystonic
    disorder caused by mutation in PRKRA; early-onset dystonia parkinsonism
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
  num_turns: 29
  total_cost_usd: 1.5135916050000002
  session_id: 4efed05e-d352-4b3c-8663-75ae0c7a5860
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 162
  retrieval_calls: 160
  assistant_text_blocks: 6
citation_count: 19
reference_validation:
  total_references: 51
  verified: 33
  not_found: 11
  unverifiable: 7
  confabulation_rate: 0.25
  quotes_checked: 4
  quotes_valid: 4
  quotes_not_checkable: 2
  relevance_assessed: 33
  on_topic: 21
  unresolved_references:
  - DOI:10.1002/mds.30323
  - DOI:10.1002/mdc3.70784
  - DOI:10.1002/ana.25973
  - DOI:10.3389/fphar.2023.1118725
  - DOI:10.1002/mds.29693
  - DOI:10.1016/j.parkreldis.2011.11.024
  - DOI:10.1002/mds.22632
  - DOI:10.1002/mds.70286
  - DOI:10.1242/dmm.050929
  - DOI:10.1016/S1474-4422(08)70022-X
  - DOI:10.3389/dyst.2025.14224
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 76
  verified: 69
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 6
  not_configured_terms:
  - EXT_ID:18420150
  - OMIM:612067
  - ORPHA:210571
  - MGI:1344375
  - MGI:3626341
  - MGI:4442387
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PRKRA-Related Dystonia
- **MONDO ID:** MONDO:0012789 (if available)
- **Causal gene(s):** PRKRA
- **OMIM:** OMIM:612067
- **Synonyms:** dystonia type 16; DYT-PRKRA; DYT16; PRKRA dystonic disorder; dystonic disorder caused by mutation in PRKRA; early-onset dystonia parkinsonism
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PRKRA-Related Dystonia** covering all of the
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

Gathering primary abstracts (PubMed) and ontology IDs next.

The coordinator's list names nine PMIDs but says ten. The tenth is 18785635 (Pankratz 2008), which also has an abstract, so I included it. The Europe PMC query returned five records (18420150, 26990861, 25737287, 33606314, 31538099) and none has abstract text, so there is no abstract content to report for those five.

**1. PMID 18243799** (Camargos S, Lancet Neurol 2008)
- Quote: "a single disease-segregating mutation, c.665C>T (P222L), in the stress-response gene PRKRA"
- Paraphrase: Two unrelated families with apparent autosomal recessive, young-onset generalised dystonia-parkinsonism were studied by autozygosity mapping and candidate-gene sequencing. SNP genotyping found a disease-segregating region of 1.2 Mb at chromosome 2q31.2 (locus named DYT16) containing 277 homozygous markers identical by state across affected members, with 11 genes or predicted transcripts. Sequencing every exon of those transcripts found one segregating variant, c.665C>T (P222L), in PRKRA. Patients had progressive generalised early-onset dystonia with axial involvement, oromandibular (sardonic smile) and laryngeal dystonia, and in some cases parkinsonian features. They did not respond to levodopa. The abstract gives no ages at onset.

**2. PMID 22842711** (Camargos S, J Neurol Neurosurg Psychiatry 2012)
- Quote: "DYT16 is a rare autosomal recessive dystonia characterised by generalised dystonia or dystonia-parkinsonism."
- Paraphrase: All homozygous DYT16 carriers were examined and videotaped to document their movement disorder. Two phenotypes were identified: generalised dystonia, and dystonia-parkinsonism that did not respond to levodopa, with three patients in each group. The abstract reports inter-individual and intra-family phenotypic heterogeneity and says patients are refractory to pharmacological therapy. No ages are given.

**3. PMID 25142429** (Zech M, Mov Disord 2014)
- Quote: "strongly confirms the causal contribution of the PRKRA gene to DYT16"
- Paraphrase: Whole-exome sequencing of two affected siblings from a Polish family with autosomal-recessive early-onset generalised dystonia and slight parkinsonism identified the homozygous p.Pro222Leu (P222L) variant, which segregated with disease within a 1.2 Mb homozygous region at 2q31.2. That region was identical by state with the seven previously reported Brazilian patients. The family's phenotype was young-onset, progressive generalised dystonia with mild parkinsonism. In 339 German patients with various dystonias and 376 population-based controls, PRKRA screening found three novel heterozygous changes (p.Thr34Ser, p.Asn102Ser, c.-14A>G), each in one patient with focal or segmental dystonia. This is described as the first independent replication of the DYT16 locus.

**4. PMID 29279192** (Dos Santos CO, Parkinsonism Relat Disord 2018)
- Quote: "In this cohort, it was responsible for 4.5% of the total of cases (4.9% of the isolated dystonia cases)."
- Paraphrase: PRKRA was sequenced in 153 unrelated Brazilian patients with idiopathic dystonia. Variants were found in seven probands with isolated dystonia, including a novel c.C795A variant in compound heterozygosity with the known c.C665T. Two probands were homozygous for c.C665T and carried heterozygosity in the gene region, which the authors read as independent origins of that variant (a hotspot). Novel variants were checked against healthy Brazilian controls and public databases. The most common phenotype was early-onset focal dystonia that generalised, and parkinsonism was not observed. The authors call this the first report of PRKRA causing adulthood-onset dystonia. The abstract does not give onset ages for the cohort.

**5. PMID 26231208** (Vaughn LS, J Biol Chem 2015)
- Quote: "Our results demonstrate the impact of a dystonia-causing substitution mutation on stress-induced cellular apoptosis."
- Paraphrase: The P222L mutant PACT activated PKR more robustly and for longer under endoplasmic reticulum stress, though with slower kinetics. In patient lymphoblasts, PACT-PACT and PACT-PKR interaction affinity was higher, leading to stronger PKR activation and more cell death. P222L also changed PACT-TRBP binding after stress, which the authors propose explains the delayed PKR activation. The abstract gives no patient numbers or clinical features.

**6. PMID 33049316** (Burnett SB, Neurobiol Dis 2020)
- Quote: "the mutant DYT16 proteins show stronger PACT-PACT interactions and enhanced PKR activation"
- Paraphrase: Five DYT16 substitution mutations in PACT were tested. The mutant proteins showed stronger PACT-PACT interactions and more PKR activation. In patient-derived lymphoblasts, the stronger PACT-PACT and PACT-PKR interactions dysregulated the integrated stress response and increased apoptosis. Heightened sensitivity to ER stress was reversed by luteolin, which disrupts PACT-PKR interactions. The abstract reports no patient counts.

**7. PMID 31246344** (Burnett SB, J Cell Biochem 2019)
- Quote: "the FS mutant protein loses its ability to bind dsRNA as well as its ability to interact with PKR"
- Paraphrase: The abstract describes a frameshift (FS) PACT mutation that produces a truncated protein. The truncated protein loses dsRNA binding and PKR interaction but keeps its interactions with PACT and TRBP. As an mCherry-tagged fusion, it aggregates in mammalian cells and induces caspase activation and apoptosis, through both PKR-dependent and PKR-independent routes. The abstract also says the FS mutant can pull PACT away from the TRBP-PACT complex, triggering PKR activation and apoptosis. It describes the inheritance as dominant, which differs from the recessive inheritance in the other records above. No patient counts or ages are given.

**8. PMID 39512178** (Burnett SB, Dis Model Mech 2024)
- Quote: "reduced eIF2α phosphorylation was noted in the cerebellum and Purkinje neurons of the homozygous Prkralear-5J mice"
- Paraphrase: The study used mice homozygous for a naturally arising recessive frameshift mutation (Prkra lear-5J), which causes progressive dystonia. The truncated PACT/RAX protein still binds PKR but inhibits its activation. Homozygous mice had cerebellar developmental abnormalities and a severe lack of dendritic arborization in Purkinje neurons. Their cerebellum and Purkinje neurons showed reduced eIF2α phosphorylation. The authors conclude that PACT/RAX regulation of PKR and eIF2α phosphorylation contributes to cerebellar development and to the dystonia phenotype. The abstract gives no animal numbers.

**9. PMID 35625640** (Vaughn LS, Biomolecules 2022)
- Quote: "Our results indicate that the P222L mutation augments PACT's ability to induce IFN β in response to dsRNA"
- Paraphrase: The abstract describes P222L as the most prevalent substitution in DYT-PRKRA patients. P222L increased PACT's ability to induce IFN-β through RIG-I signalling after dsRNA exposure. Basal IFN-β and interferon-stimulated gene (ISG) expression was higher in patient cells than in control cells. IFN-β and ISGs were also induced to higher levels in patient cells after dsRNA. The cell type is described only as patient cells, and no numbers are given.

**10. PMID 18785635** (Pankratz N, Mov Disord 2008; not in the coordinator's list)
- Quote: "stage of illness, motor impairment, and functional disability are strongly correlated with depressive symptoms"
- Paraphrase: This study analysed 840 people with verified Parkinson's disease and no cognitive decline, drawn from 1,378 PD cases in 632 families. Depressive symptoms were defined as a Geriatric Depression Scale score of 10 or more. Depression was linked to Hoehn and Yahr stage and other clinical measures, but not to parkin, LRRK2 or APOE variants after correction for multiple testing. The best predictors were the Blessed score, education, a first-degree relative with depressive signs, and UPDRS Part II (R² = 0.33; P = 4 × 10^-48).

Source URLs read:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18243799,22842711,25142429,29279192,26231208,26990861,25737287,25914261,33606314,33049316,31246344,39512178,35625640,31538099,18420150,18785635&rettype=abstract&retmode=text
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:18420150%20OR%20EXT_ID:26990861%20OR%20EXT_ID:25737287%20OR%20EXT_ID:33606314%20OR%20EXT_ID:31538099&resultType=core&format=json

Answers below come from the text already fetched. Quotes are kept under 125 characters, and everything else is paraphrased. None of these abstracts states ACMG criteria explicitly, and I have noted that where it applies.

**Correction to my previous summary:** 10 of the 17 records have an abstract and 7 do not. The 10 with abstracts are 40879515, 42604811, 23893446, 21956287, 22172551, 19441135, 33236446, 25643588, 36874028 and 38214203. The 7 without are 41873774, 41817085, 43096068, 42802673, 35914940, 35844287 and 32373670.

**PMID 40879515** (Soleymani F et al., Mov Disord 2025;40(10):2257-2261; DOI 10.1002/mds.30323)
(a) "A homozygous PRKRA c.74A>G (p.Lys25Arg) variant co-segregated with the DYT-PRKRA phenotype."
(b) The proband was a 4.5-year-old girl born to consanguineous, healthy parents. She had progressive neurodevelopmental regression, similar to two affected relatives. Whole-exome sequencing was done, and segregation was analysed across two generations. The homozygous variant PRKRA c.74A>G (p.Lys25Arg) segregated with the phenotype. Unaffected relatives were heterozygous carriers. The authors describe this as the first DYT-PRKRA report in the Iranian population. They argue the variant, previously a VUS, should be reclassified as likely pathogenic, based on familial segregation and in silico analyses. The abstract does not state ACMG criteria or a point count. No treatment information is given.

**PMID 42604811** (Ledingham D et al., Mov Disord Clin Pract, epub 2026 Aug 16; DOI 10.1002/mdc3.70784)
(a) "Neurophysiology revealed non-habituating pathological startle responses, with short-latency EMG bursts across proximal and distal muscles" is too long, so use: "two siblings with genetically confirmed DYT-PRKRA (homozygous pathogenic PRKRA variant p.Pro222Leu)." (about 100 characters)
(b) The report covers two siblings with biallelic PRKRA p.Pro222Leu. Case 1 was a 37-year-old man with childhood-onset dystonia and persistent pathological startle. Case 2 was a 33-year-old woman with milder dystonia and disabling startle episodes that affected her psychosocially. Neurophysiology showed non-habituating startle, with short-latency EMG bursts across proximal and distal muscles, which the authors link to brainstem hyperexcitability. The review notes that startle is classically linked to hyperekplexia and that brainstem hyperexcitability is also recognised in DYT-SGCE and idiopathic dystonias. The authors suggest PRKRA's role in the integrated stress response, through PKR, may make stress-sensitive reflex circuits vulnerable. The abstract reports no treatment response, and no ACMG criteria are stated.

**PMID 33236446** (Kuipers DJS et al., Ann Neurol 2021;89(3):485-497; DOI 10.1002/ana.25973)
(a) "These 3 missense variants are absent from gnomAD, and are located in functional domains of the encoded protein." (about 110 characters)
(b) Linkage analysis and exome or Sanger sequencing were used. A heterozygous EIF2AK2 c.388G>A (p.Gly130Arg) variant segregated with early-onset isolated generalized dystonia in 5 patients of a Taiwanese family. Sequencing of EIF2AK2 in 191 unrelated patients with unexplained dystonia found three further variants. Two unrelated Caucasian patients carried the same heterozygous p.Gly130Arg variant, and one of them arose de novo. One patient carried a different heterozygous variant, c.413G>C (p.Gly138Ala). One patient, from consanguineous parents, was homozygous for c.95A>C (p.Asn32Thr). The authors state that all three missense variants are absent from gnomAD. In three patients, additional neurological features were present, including intellectual disability and spasticity. Fibroblasts from patients with EIF2AK2 variants showed more activation of the stress response, measured by PKR-mediated phosphorylation of eIF2α. The authors interpret the variants as being inherited dominantly, inherited recessively, or arising de novo. They mention that PRKRA also regulates PKR. ACMG criteria are not stated in the abstract.

**PMID 36874028** (Frederick K and Patel RC, Front Pharmacol 2023;14:1118725; DOI 10.3389/fphar.2023.1118725)
(a) "luteolin is markedly effective in disrupting the pathological PACT-PKR interactions to protect DYT-PRKRA cells" (about 110 characters)
(b) This is a cell-based study. The authors previously identified luteolin, a plant flavonoid, as an inhibitor of PACT-PKR binding through high-throughput screening. They report that PRKRA mutations linked to DYT-PRKRA increase PACT-PKR interaction, which disrupts the integrated stress response and makes cells more prone to apoptosis. Luteolin disrupted the pathological interaction and protected DYT-PRKRA cells from apoptosis. The abstract gives no concentrations, cell counts, or effect sizes, and it reports no clinical treatment response. ACMG criteria do not apply to this study.

**PMID 38214203** (Thomsen M et al., Mov Disord 2024;39(3):526-538; DOI 10.1002/mds.29693)
(a) "Pathogenic biallelic variants in PRKRA were not found." (about 57 characters)
(b) The study screened 2,036 patients with a next-generation sequencing gene panel: 1,207 patients with dystonia from Germany (DysTract consortium), Spain and South Korea, and 1,036 patients with Parkinson disease from Germany. It found 171 carriers of 131 rare variants (minor allele frequency below 0.005). There were 109 dystonia carriers (9.0%) and 62 PD carriers (6.0%). A total of 52 patients carried 33 different (likely) pathogenic variants: 48 dystonia patients (4.0%) and 4 PD patients (0.4%), all with GCH1 variants. Seventeen of the 33 variants had not been reported before. No pathogenic biallelic PRKRA variants were found. An episignature analysis of 48 KMT2B variants showed that only two should be considered (likely) pathogenic. The authors conclude that GCH1, GNAL, KMT2B, SGCE, THAP1 and TOR1A are relevant causes of dystonia. Likely pathogenic GCH1 variants were also found in PD. The abstract does not name the ACMG criteria used.

**PMID 22172551** (Newman JR et al., Parkinsonism Relat Disord 2012;18(4):351-7; DOI 10.1016/j.parkreldis.2011.11.024)
(a) "our findings do not support the hypothesis that common TOR1A variants affect susceptibility for sporadic primary dystonia" (121 characters)
(b) The study used a haplotype-tagging approach. It compared 230 sporadic primary dystonia cases with 228 controls, matched for age and sex. Participants came from movement disorder clinics in Brisbane and the Australian electoral roll. They were genotyped at 56 tagging SNPs across eight DYT genes: TOR1A, TAF1, GCH1, THAP1, MR-1 (PNKD), SGCE, ATP1A3 and PRKRA. Overall, three GCH1 SNPs (rs12147422, rs3759664 and rs10483639) showed modest associations (P<0.05). Associations were also seen in stratified subgroups. The authors conclude that common TOR1A variants do not appear to affect susceptibility, and that common variants around the DYT genes are unlikely to confer substantial risk. The study reports no treatment outcomes or ACMG criteria.

**PMID 19441135** (Ritz K et al., Mov Disord 2009;24(9):1390-2; DOI 10.1002/mds.22632)
(a) "No DYT11 and DYT16 mutations were identified." (about 45 characters)
(b) The study screened 43 patients whose presenting symptom was writer's cramp. It looked for mutations in DYT11 and DYT16 (PRKRA), and for the DYT1 GAG deletion. No DYT11 or DYT16 mutations were found. One patient carried the DYT1 GAG deletion, and the authors conclude that writer's cramp can be the only feature in DYT1 GAG deletion carriers. The abstract gives no ages, variant details, ACMG criteria or treatment information.

Fetching the MDSGene review, GeneReviews, and the 2026 Bradley letter for cohort-level numbers.

The Casagrande and de Carvalho Aguiar full texts could not be fetched, so the DBS and 2015 case-report details are missing. The Bradley 2026 and Burnett 2024 texts were read.

**1. Casagrande 2019, DBS for PRKRA generalized dystonia (PMC6749865): not retrieved**
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6749865/fullTextXML` returned HTTP 500. That is a permanent failure under the fetch rules, so I did not retry.
- No ages, variants, BFMDRS scores, or % improvement were obtained.

**2. de Carvalho Aguiar 2015, compound heterozygous PRKRA (PMC4439278): not retrieved**
- First attempt timed out after 30 s with no data. The one allowed retry returned HTTP 500, so I stopped.
- No ages, variants, sex, ethnicity, or copy-number findings were obtained.

**3. Bradley 2026, "Pathogenic Variants in the PRKRA Gene Can Result in a Rapid-Onset Dystonia-Parkinsonism-like Phenotype" (PMC13307234; PMID 41873774; DOI 10.1002/mds.70286)**
Letter, Mov Disord 2026;41(6):1602-1604. Full text was read.
- **Single case, no cohort.** The patient is a 22-year-old man. The letter is about one video-documented patient and reports no cohort or literature percentages.
- **Background:** the classical phenotype is a "slowly progressive childhood-onset generalized dystonia with prominent oromandibular involvement." Parkinsonism "is typically milder," and MRI is normal in most patients.
- **Literature:** "In four reported cases, DYT-PRKRA has presented acutely with encephalopathy, axial hypotonia, pyramidal signs" (acute febrile presentation). All four had bilateral striatal T2 hyperintensities. The letter gives no percentages.
- **Biotin and thiamine:** two of the previous reports described improvement with biotin. Insidious-onset cases have reported responses to high-dose thiamine.
- **Patient history:**
  - Normal birth and early milestones.
  - Febrile viral illness at age 3, then somnolence, confusion, inability to walk, and loss of sitting.
  - Exam showed axial hypotonia, slurred speech, severe ataxia, and limb spasticity.
  - CSF, metabolic, and infectious screens were normal. Mitochondrial genetics were negative, and muscle biopsy showed no ragged red fibers.
  - Some developmental skills returned but not to baseline. Progressive generalized dystonia followed.
  - Levodopa and a biotin/thiamine cocktail gave no improvement.
  - In adolescence, prominent oromandibular dystonia caused dysarthria and dysphagia.
- **Genetics:** whole-exome sequencing at age 16 found homozygous likely pathogenic c.665C>T p.(Pro222Leu) in PRKRA. High-dose biotin and thiamine were retried with no improvement.
- **MRI:** T2 putaminal hyperintensity at first, then progressive putaminal atrophy (Fig. 1A). Authors note that DAT SPECT in normal-MRI patients shows putaminal involvement.
- **Proposal:** the authors suggest adding PRKRA and SLC19A3 to ATP1A3 as genes associated with rapid-onset dystonia-parkinsonism-like presentations.
- Verbatim quotes:
  - "classical phenotype is a slowly progressive childhood-onset generalized dystonia" (about 80 chars).
  - "In four reported cases, DYT-PRKRA has presented acutely with encephalopathy, axial hypotonia, pyramidal signs" (about 108 chars).
  - "homozygous likely pathogenic variants in PRKRA [c.665C>Tp. (Pro222Leu)]" (about 72 chars).

**4. Burnett 2024, mouse Prkra^lear-5J (PMC11625895; PMID 39512178; DOI 10.1242/dmm.050929)**
Dis Model Mech 2024;17(11):dmm050929. Only the first 39,913 of 202,024 characters were read verbatim. The rest came from a model-generated summary, and its final 62,111 characters were not read. The summary's details are marked below.
- **Allele (verbatim):** a single adenine insertion in codon 178 of Prkra, causing a frameshift and a premature stop after 7 extraneous amino acids inside dsRBM2. The mutation is recessive.
- **Origin (verbatim):** spontaneous mutation on BTBR T+ Itpr3tf/J background, reported by Palmer et al. 2016.
- **Phenotype (intro, verbatim):** "ascending dystonia that progresses until becoming fatal at 3-6 weeks of age." Also small ears, reduced body size, and kinked tails.
- **Survival:** the intro cites death at 3-6 weeks. The summary says survival was not reported in the portion it read.
- **Onset and histology (summary only):** dystonia onset about 2 weeks. Day 28 cerebellum shows reduced folial complexity, absent lobules IXa-IXc, smaller brains, and marked loss of Purkinje dendritic arborization.
- **Molecular, verbatim:** PACT/RAX dsRNA binding about 40% for wild type vs about 23% for mutant (P = 0.003). Co-IP with PKR was equal for mutant and wild type.
- **Molecular, verbatim:** the mutant inhibits PKR activation. It did not activate PKR at 400 pg, and inhibited dsRNA- and PACT-driven activation in a dose-dependent way.
- **Molecular, summary only:** truncated protein detected in brain but not MEFs. Prkra mRNA reduced, most in homozygotes. Reduced phospho-eIF2α and ATF4, elevated CreP in homozygote cerebellum. MEFs resist tunicamycin-induced apoptosis.
- **Sample size, summary only:** four homozygous cerebella examined, though the figure legend mentions six mutant cerebella.
- **Protein sizes, summary only:** 34 kDa wild type vs 22 kDa truncated. I did not verify these in the verbatim text.
- Verbatim quote: "ascending dystonia that progresses until becoming fatal at 3-6 weeks of age" (about 76 chars).
- Verbatim quote: "Approximately 40% of the wt PACT/RAX protein bound to the dsRNA-agarose beads, but only ∼23% of" (about 98 chars).
- Verbatim quote: "a single adenine insertion in codon 178 of the Prkra gene" (about 58 chars).
- Read-on option: the remaining text starts at offset 139913. I can fetch it if you want the discussion or any survival data.

**Final URLs read**
- `https://pmc.ncbi.nlm.nih.gov/articles/PMC8248007/` was refused by the proxy.
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13307234/fullTextXML` (Bradley 2026) was read.
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11625895/fullTextXML` (Burnett 2024) was partly read.
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6749865/fullTextXML` and `.../PMC4439278/fullTextXML` returned HTTP 500.

**PRKRA-related dystonia (DYT-PRKRA / DYT16; MONDO:0012789): research report**

**Scope and limitations:** This report covers the disorder with MONDO:0012789 (dystonia 16), OMIM:612067, caused by variants in **PRKRA** (HGNC:9438), the gene for the PKR activator protein PACT. I could not open the PubMed and PMC web pages, OMIM, Orphanet, MedlinePlus, GeneReviews or most publisher sites during this run. I got abstracts and metadata through NCBI E-utilities and Europe PMC, plus two full texts (PMIDs 41873774 and 39512178). The publisher limited verbatim quotes to 125 characters or fewer per source, so I quote short fragments and paraphrase the rest. ICD-10, ICD-11 and MeSH codes were not retrieved, and I did not invent them. Where a section has little or no data, it says so.

---

## 1. Disease information

**Overview.** DYT-PRKRA is a rare monogenic dystonia caused by variants in **PRKRA** on chromosome 2q31.2. The protein product, PACT (also called RAX), is a double-stranded RNA-binding protein that activates the kinase PKR (EIF2AK2) under stress.
- The original report described *"a single disease-segregating mutation, c.665C>T (P222L), in the stress-response gene PRKRA"* in two unrelated Brazilian families with young-onset generalised dystonia-parkinsonism. Patients had axial, oromandibular ("sardonic smile") and laryngeal dystonia, parkinsonism in some, and no response to levodopa (Camargos et al., Lancet Neurol 2008; PMID 18243799; DOI 10.1016/S1474-4422(08)70022-X).
- A later review of the original cases described it as *"a rare autosomal recessive dystonia characterised by generalised dystonia or dystonia-parkinsonism"* (Camargos et al., J Neurol Neurosurg Psychiatry 2012; PMID 22842711).
- A 2026 letter describes the *"classical phenotype is a slowly progressive childhood-onset generalized dystonia"* with prominent oromandibular involvement (Bradley et al., Mov Disord 2026; PMID 41873774; PMC13307234).

**Identifiers**

| Resource | Identifier | Status |
|---|---|---|
| MONDO | MONDO:0012789 (dystonia 16) | Verified in EBI OLS4 |
| OMIM | 612067 | As given in the request; OMIM page not opened |
| Orphanet | ORPHA:210571 | Taken from a mirror of Orphanet data ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2065)); Orphanet itself not opened |
| MedGen | 436979 | From the [MedGen](https://ncbi.nlm.nih.gov/medgen/436979) URL; page not opened |
| ICD-10 / ICD-11 / MeSH | Not retrieved | — |
| Gene | PRKRA: HGNC:9438; NCBI Gene 8575; UniProt O75569; Ensembl ENSG00000180228 | [GeneCards](https://www.genecards.org/card/PRKRA), [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/8575) |

**Synonyms** (MONDO exact synonyms, verified in OLS4): dystonia type 16; DYT-PRKRA; DYT16; PRKRA dystonic disorder; dystonic disorder caused by mutation in PRKRA; early-onset dystonia parkinsonism. MONDO also lists "Young-onset dystonia-(parkinsonism)" as a related synonym. The parent class is MONDO:0003441 (dystonic disorder).

**Data source type.** All information comes from aggregated case reports, family studies and small case series. No EHR-based cohorts or registries were found.

---

## 2. Etiology

**Causal factors**
- The disease is genetic, caused by biallelic (sometimes reported as monoallelic) **PRKRA** variants.
- Altered PACT protein dysregulates PKR, eIF2α signalling and the integrated stress response (Section 6).

**Genetic risk factors**
- **p.Pro222Leu (c.665C>T)** is the recurrent variant (Section 4).
- Common variation in dystonia genes does not appear to raise risk. In 230 sporadic primary dystonia cases versus 228 controls, tagging SNPs in eight DYT genes including PRKRA showed only modest GCH1 associations. The authors concluded that common variants around these genes are unlikely to confer substantial risk (Newman et al., Parkinsonism Relat Disord 2012; PMID 22172551).

**Environmental and triggering factors**
- **Febrile illness** is a recognised trigger for acute onset or worsening:
  - Bhowmick et al., "Early-Onset Dystonia, Exacerbation With Fever, and Striatal Signal Changes: Emerging Phenotype of DYT-PRKRA" (Neurology 2022; PMID 35914940; no abstract available).
  - Masnada et al., "PRKRA-Related Disorders: Bilateral Striatal Degeneration in Addition to DYT16 Spectrum" (Mov Disord 2021; PMID 33606314; no abstract available).
  - Roshwanth et al., "Fever Triggered Early-Onset Dystonia, Parkinsonism, and Striatal Degeneration: Think of DYT-PRKRA" (Neurol India 2026; PMID 41817085).
  - Bradley 2026 (full text): *"In four reported cases, DYT-PRKRA has presented acutely with encephalopathy, axial hypotonia, pyramidal signs,"* all with bilateral striatal T2 hyperintensities (PMID 41873774).
- Age, sex and occupational risk factors: none reported.

**Protective factors**
- None identified, genetic or environmental.
- Luteolin protects patient cells in vitro (Section 12), but this is a cell-culture finding, not evidence of protection in people.

**Gene–environment interaction**
- The proposed interaction is that fever or infection, which produces dsRNA and cellular stress, acts on a PACT-PKR axis already sensitised by the PRKRA variant. This is an inference from the clinical reports above and from cell data:
  - Patient cells show amplified type I interferon responses to dsRNA (Vaughn et al., Biomolecules 2022; PMID 35625640).
  - Patient cells are more vulnerable to ER stress (PMIDs 26231208, 33049316).
- No CTD or other GxE database entries were retrieved.

---

## 3. Phenotypes

Cohort-level frequencies for PRKRA were not retrievable. The MDSGene systematic review (Lange et al., Mov Disord 2021; PMID 33502045) reports in its abstract that PRKRA carriers *"commonly developed generalized dystonia,"* that onset was frequently in an extremity (upper or lower), and that onset was mostly in childhood or adolescence. A search snippet of the same review gave 82.6% homozygous carriers and laryngeal dystonia in "almost all" PRKRA/KMT2B patients; I could not verify those figures from the full text. Qualitative frequencies below follow these sources.

| Phenotype | HPO term | Onset / course | Frequency | Key source |
|---|---|---|---|---|
| Generalized dystonia (often begins in a limb and spreads) | HP:0007325 (Generalized dystonia); HP:0002451 (Limb dystonia) | Childhood or adolescence; progressive | Most patients | PMIDs 18243799, 33502045, 29279192 |
| Oromandibular dystonia ("sardonic smile") | HP:0012048 (Oromandibular dystonia) | Progressive | Frequent | PMIDs 18243799, 41873774 |
| Laryngeal dystonia (spasmodic dysphonia) | HP:0012049 (Laryngeal dystonia) | Progressive | Very frequent (MDSGene snippet, unverified) | PMID 18243799 |
| Axial dystonia, torticollis, retrocollis, opisthotonus | HP:0002530 (Axial dystonia); HP:0000473 (Torticollis); HP:0002544 (Retrocollis); HP:0002179 (Opisthotonus) | Progressive | Frequent | PMID 18243799 |
| Parkinsonism / bradykinesia (mild, levodopa-unresponsive) | HP:0001300 (Parkinsonism); HP:0002067 (Bradykinesia) | Variable | About half of patients (2025 review, via search); absent in the Brazilian isolated-dystonia cohort | PMIDs 22842711, 29279192 |
| Dysarthria, dysphagia | HP:0001260 (Dysarthria); HP:0002015 (Dysphagia) | Adolescence onward | Common in severe cases | PMID 41873774 |
| Postural tremor | HP:0002174 (Postural tremor) | — | Some patients (review) | 2025 review |
| Gait disturbance, falls | HP:0001288 (Gait disturbance); HP:0002527 (Falls) | Progressive | Common | PMID 31538099 |
| Pyramidal signs (hyperreflexia, Babinski sign), mostly in febrile/striatal cases | HP:0001347 (Hyperreflexia); HP:0003487 (Babinski sign) | Acute after fever | Rare | PMIDs 41873774, 33606314 |
| Fever-triggered decompensation or encephalopathy | HP:0001954 (Recurrent fever), as context | Episodic, then a stepwise decline | Rare (4 reported acute cases before 2026) | PMID 41873774 |
| Cognitive impairment / developmental regression | — | Early childhood | Rare (febrile and striatal cases; Iranian family) | PMIDs 33606314, 40879515 |
| Pathological startle (non-habituating) | — | Childhood onset | 2 siblings | PMID 42604811 |

Supporting detail and quotes:
- **Phenotypic split.** The original cases fell into two phenotypes: generalised dystonia, and levodopa-unresponsive dystonia-parkinsonism (3 patients each). The authors reported heterogeneity within families and refractoriness to drugs (PMID 22842711).
- **Adult onset.** In the Brazilian cohort, *"In this cohort, it was responsible for 4.5% of the total of cases (4.9% of the isolated dystonia cases)."* The usual phenotype was early-onset focal dystonia that generalised, with no parkinsonism. This was the first report of adult-onset PRKRA dystonia (Dos Santos et al., Parkinsonism Relat Disord 2018; PMID 29279192). An adult-onset case with cerebellar and striatal atrophy and dopaminergic denervation was published in 2026 (Comolli et al., Mov Disord Clin Pract; PMID 43096068; no abstract available).
- **Pathological startle.** Two siblings were homozygous for *"PRKRA variant p.Pro222Leu"*. One was a 37-year-old man with childhood-onset dystonia; the other a 33-year-old woman with milder dystonia and disabling startle. Neurophysiology showed non-habituating startle with short-latency EMG bursts, consistent with brainstem hyperexcitability (Ledingham et al., Mov Disord Clin Pract 2026; PMID 42604811).
- **Psychiatric features.** HP:0000739 (Anxiety) and HP:0000716 (Depression) are not established for this disease. The only related report is the psychosocial impact of startle in PMID 42604811.

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. The functional burden described in case reports comes from:
- laryngeal and oromandibular involvement (communication and feeding);
- axial dystonia and gait impairment (mobility);
- refractoriness to drug treatment.

---

## 4. Genetic and molecular information

**Causal gene: PRKRA (HGNC:9438)**
- Full name: "protein activator of interferon induced protein kinase EIF2AK2".
- Location: 2q31.2. NCBI Gene 8575; UniProt O75569.
- Aliases: PACT, RAX, DYT16.
- GO annotations include double-stranded RNA binding and protein kinase activator activity ([GeneCards](https://www.genecards.org/card/PRKRA); [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/8575)).

**Reported variants** (germline, mostly missense)

| Variant | Zygosity / population | Classification / notes | Source |
|---|---|---|---|
| c.665C>T p.Pro222Leu (rs121434410) | Homozygous in Brazilian, Polish, Italian and other families; also compound heterozygous | ClinVar Variation ID 6346, 10 submissions, all pathogenic (ClinVar Miner); GeneBe shows the aggregate as likely pathogenic, so the current aggregate needs checking. gnomAD allele frequency about 0.00008–0.00009, no homozygotes ([GeneBe](https://genebe.net/variant/hg38/rs121434410)). Independent haplotypes suggest a mutational **hotspot** rather than a single founder (PMID 29279192). | PMIDs 18243799, 25142429, 26990861, 29279192, 42604811, 41873774 |
| c.795C>A (novel) | Compound heterozygous with c.665C>T, Brazil | — | PMID 29279192 |
| c.230G>C p.Cys77Ser + c.638G>T p.Cys213Phe | Compound heterozygous siblings with isolated ("pure") dystonia | Reported via search summary | PMID 25737287 |
| c.74A>G p.Lys25Arg | Homozygous, consanguineous Iranian family | Proposed reclassification from VUS to likely pathogenic (segregation plus in silico): *"A homozygous PRKRA c.74A>G (p.Lys25Arg) variant co-segregated with the DYT-PRKRA phenotype."* | PMID 40879515 |
| c.127G>A p.Gly43Ser + c.665C>T p.Pro222Leu | Compound heterozygous, febrile striatal degeneration | Secondary review table | PMID 33606314 |
| Heterozygous frameshift | German patient with generalised dystonia (possible dominant effect) | Exact nomenclature not verified | Seibler et al., Lancet Neurol 2008; PMID 18420150 |
| p.Thr34Ser, p.Asn102Ser, c.-14A>G | Heterozygous, each in one German patient with focal or segmental dystonia; pathogenicity uncertain | — | PMID 25142429 |
| c.809A>G p.Tyr270Cys | Homozygous, 4-year-old | VUS | PMID 41817085 (search summary) |
| C213R (with P222L) | Compound heterozygous, studied functionally | — | Patel-lab functional papers |

**Variant consequences**
- Missense variants are thought to act as **hypermorphic or dysregulating**: PACT-PACT and PACT-PKR binding is enhanced, PKR activation is prolonged, and apoptosis increases (PMIDs 26231208, 33049316).
- The frameshift truncated protein *"loses its ability to bind dsRNA as well as its ability to interact with PKR,"* aggregates, and triggers caspase activation. The authors propose a dominant mechanism in which the truncated protein pulls PACT away from the TRBP-PACT complex (Burnett et al., J Cell Biochem 2019; PMID 31246344).

**Diagnostic pitfall.** The pseudogene **PRKRAP1** can complicate sequencing-based diagnosis (Afonso Ribeiro et al., Mov Disord Clin Pract 2022; PMID 35844287).

**Not found or not applicable**
- Modifier genes: none established.
- Epigenetics: no data.
- Chromosomal abnormalities: none reported.
- Somatic origin: not applicable (germline disease).

**Related gene.** Variants in **EIF2AK2** (the gene for PKR) cause a related early-onset generalized dystonia. *"These 3 missense variants are absent from gnomAD, and are located in functional domains of the encoded protein"* (Kuipers et al., Ann Neurol 2021; PMID 33236446).

---

## 5. Environmental information

- **Infectious and febrile triggers.** Viral or febrile illness precedes acute presentations, for example the patient with a febrile viral illness at age 3 described in PMID 41873774 (also PMIDs 35914940, 33606314). No specific pathogen has been implicated.
- **Toxins and lifestyle.** No data.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. Biallelic PRKRA missense variants (e.g., p.Pro222Leu) **result in** a PACT protein with stronger PACT-PACT homodimerisation and stronger PACT-PKR binding. Demonstrated in patient lymphoblasts (PMIDs 26231208, 33049316).
   - *Branch:* P222L also alters PACT-TRBP binding after stress, which **leads to** delayed PKR activation, because TRBP normally inhibits PKR (PMID 26231208).
2. Under stress (ER stress, or dsRNA/viral infection), this **leads to** delayed but stronger and longer PKR activation and eIF2α phosphorylation. Demonstrated in cells: *"the mutant DYT16 proteins show stronger PACT-PACT interactions and enhanced PKR activation"* (PMID 33049316).
3. A dysregulated integrated stress response **results in** increased apoptosis of stressed cells: *"Our results demonstrate the impact of a dystonia-causing substitution mutation on stress-induced cellular apoptosis"* (PMID 26231208). Demonstrated in lymphoblasts; not shown in neurons in vivo.
   - *Parallel branch:* P222L enhances RIG-I-dependent IFN-β induction. *"Our results indicate that the P222L mutation augments PACT's ability to induce IFN β in response to dsRNA"*, and patient cells have higher basal IFN-β and interferon-stimulated gene expression (PMID 35625640). This plausibly connects fever and infection to acute decompensation; the link is inferred.
4. In the brain, the result is assumed to be dysfunction or loss of vulnerable neurons in striatal and cerebellar circuits. This step is inferred, supported by:
   - imaging evidence of nigrostriatal degeneration (Pinto et al., Mov Disord Clin Pract 2020; PMID 32373670);
   - bilateral striatal T2 lesions that progress to putaminal atrophy after fever (PMIDs 41873774, 33606314);
   - cerebellar and Purkinje-cell developmental defects in the *Prkra* lear-5J mouse (PMID 39512178).
5. Disrupted basal ganglia–cerebellar motor network function **leads to** dystonia (often generalized, with laryngeal and oromandibular involvement) and parkinsonism. Inferred at the circuit level.

**Point of uncertainty.** In the lear-5J mouse, a truncated PACT that **inhibits** PKR causes **reduced** eIF2α phosphorylation in the cerebellum and Purkinje neurons. Human missense variants instead **enhance** PKR activation. Both directions of ISR dysregulation are therefore associated with dystonia. That suggests a need for tightly balanced eIF2α signalling, but this is an interpretation (PMID 39512178).

**Molecular pathways and GO terms**
- GO:0140467 (integrated stress response signaling)
- GO:0043558 (regulation of translational initiation in response to stress)
- GO:0034976 (response to endoplasmic reticulum stress)
- GO:0070059 (intrinsic apoptotic signaling pathway in response to endoplasmic reticulum stress)
- GO:0045860 (positive regulation of protein kinase activity)
- GO:0030295 (protein kinase activator activity)
- GO:0003725 (double-stranded RNA binding)
- GO:0042803 (protein homodimerization activity)
- GO:0031054 (pre-miRNA processing) and GO:0016442 (RISC complex): context for PACT-TRBP-Dicer biology only; no disease link has been shown.
- GO:0021680 (cerebellar Purkinje cell layer development) and GO:0048813 (dendrite morphogenesis): from the mouse model.

**Cell types (CL)**
- CL:0000121 (Purkinje cell), from the mouse model.
- CL:1001474 (medium spiny neuron) and CL:0000700 (dopaminergic neuron): inferred from striatal and nigrostriatal imaging.
- CL:0000057 (fibroblast): used in EIF2AK2 studies.
- Patient-derived lymphoblastoid cells: CL:0017005 (lymphoblast) is the closest term found, but its definition (an antigen-stimulated lymphocyte) is not an exact fit.

**Not found:** immune-cell involvement beyond interferon signalling, metabolic changes, transcriptomic, proteomic or single-cell data, and CRISPR screens.

---

## 7. Anatomical structures affected

- **System:** nervous system (central motor control). Secondary involvement of the larynx (UBERON:0001737), muscles of the neck (UBERON:0000974), and oromandibular musculature.
- **Brain regions:**
  - UBERON:0010011 (collection of basal ganglia), UBERON:0002435 (striatum), UBERON:0001874 (putamen): striatal and putaminal lesions and atrophy (PMIDs 41873774, 33606314, 35914940).
  - UBERON:0002038 (substantia nigra): nigrostriatal denervation on dopamine transporter (DAT) imaging (PMIDs 32373670, 43096068).
  - UBERON:0002037 (cerebellum): cerebellar atrophy in some patients (PMIDs 33606314, 43096068) and in the mouse model (PMID 39512178).
  - UBERON:0001875 (globus pallidus): the deep brain stimulation (DBS) target.
- **Subcellular:** GO:0005737 (cytoplasm) and GO:0048471 (perinuclear region of cytoplasm), where PACT interacts with PKR. Aggregates of the truncated protein in vitro (PMID 31246344).
- **Lateralization:** generalized and bilateral; striatal lesions are bilateral.

---

## 8. Temporal development

- **Onset:**
  - Mostly childhood or adolescence (HP:0011463, Childhood onset; HP:0003621, Juvenile onset) (PMID 33502045).
  - Can be in infancy or early childhood, often acute after fever (1–3 years in febrile cases; PMIDs 33606314, 41873774).
  - Adult onset also occurs (PMIDs 29279192, 43096068, 42802673).
- **Pattern:**
  - Usually insidious, focal or limb onset with gradual generalisation (HP:0003676, Progressive).
  - Less often acute or subacute, with encephalopathy after fever, followed by stepwise progression (PMID 41873774).
- **Duration:** lifelong. Patients have been described into their 30s, with no formal natural-history data (PMID 42604811).
- **Remission:** no spontaneous remission reported. After acute febrile episodes, partial recovery of skills has been described (PMID 41873774).
- **Critical periods:** febrile illness in early childhood is a window of vulnerability. This is inferred from case reports.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (HP:0000007, Autosomal recessive inheritance). Possible autosomal dominant contribution (HP:0000006, Autosomal dominant inheritance) from the heterozygous frameshift and heterozygous missense reports (PMIDs 18420150, 25142429); this remains unproven.
- **Consanguinity:** present in the original Brazilian families and the Iranian family (PMIDs 18243799, 40879515).
- **Penetrance and expressivity:**
  - Expressivity is variable within and between families (PMID 22842711).
  - Heterozygous carriers in the Iranian family were unaffected (PMID 40879515).
  - Penetrance has not been quantified.
- **Founder effect versus hotspot:** P222L is recurrent across Brazil, Poland and Italy. In the Polish family it lay on a homozygous region identical by state with the Brazilian patients (PMID 25142429). Brazilian probands showed independent origins, consistent with a hotspot (PMID 29279192).
- **Epidemiology:**
  - Prevalence unknown. Orphanet (via the mirror) lists "7 cases", which reflects reported patients at that time rather than a population rate.
  - In a 2024 panel screen of 1,207 dystonia patients from Germany, Spain and South Korea, *"Pathogenic biallelic variants in PRKRA were not found"* (Thomsen et al., Mov Disord 2024; PMID 38214203).
  - About 4.5% of a Brazilian idiopathic dystonia cohort of 153 carried variants (PMID 29279192).
  - No PRKRA mutations among 43 writer's cramp patients (PMID 19441135).
- **Geography:** Brazil, Poland, Germany, Italy, Spain, Iran, India, the UK and Turkey (PMID 42308683, Turkish paediatric cohort).
- **Sex ratio and carrier frequency:** not established. gnomAD frequency of P222L is about 9×10⁻⁵ (GeneBe).

---

## 10. Diagnostics

- **Genetic testing:**
  - Multigene dystonia panels, whole exome sequencing (NCIT:C101295, Whole Exome Sequencing) or genome sequencing. Exome sequencing identified the variants in several families (PMIDs 25142429, 26990861, 40879515, 41873774).
  - Watch for **PRKRAP1** pseudogene interference (PMID 35844287).
  - Single-gene testing is reasonable in families with known variants.
  - CMA, karyotype, mitochondrial DNA testing and repeat-expansion testing are not indicated for PRKRA itself, though they may be part of the differential work-up.
- **Imaging:**
  - MRI is normal in most classical cases.
  - Febrile or acute cases show bilateral putaminal or striatal T2 hyperintensity that progresses to atrophy (PMIDs 41873774, 35914940, 33606314).
  - DAT SPECT can show presynaptic striatal denervation (PMIDs 32373670, 43096068).
- **Electrophysiology:** EMG and startle studies can show non-habituating startle (PMID 42604811).
- **Laboratory tests:** no specific biomarker. Metabolic, CSF and mitochondrial work-up is used to exclude mimics (PMID 41873774).
- **Differential diagnosis:**
  - DYT-TOR1A, DYT-THAP1 and DYT-KMT2B (laryngeal and oromandibular involvement).
  - DYT-EIF2AK2 (same pathway, febrile triggers; PMID 33236446).
  - ATP1A3 rapid-onset dystonia-parkinsonism and SLC19A3 biotin-thiamine-responsive basal ganglia disease, which mimic the acute febrile presentation (PMID 41873774).
  - Dopa-responsive dystonia (GCH1), which is excluded by a levodopa trial.
  - Leigh syndrome and other mitochondrial causes of striatal necrosis.
- **Formal diagnostic criteria and screening programmes:** none.

---

## 11. Outcome and prognosis

- **Survival:** no data on survival or mortality. No deaths attributed to the disease were found in the retrieved literature.
- **Morbidity:**
  - Progressive generalized dystonia causing gait, speech and swallowing disability (PMIDs 18243799, 41873774).
  - Patients are often refractory to drugs (PMID 22842711).
- **Prognostic factors:**
  - Adult onset is reported as *"A Predictor of Favorable Deep Brain Stimulation Outcome"* (title only; Gomes et al., Mov Disord Clin Pract 2026; PMID 42802673).
  - Febrile-onset cases with striatal necrosis appear to have more severe and incomplete recovery (PMIDs 41873774, 33606314).
- **Biomarkers and QoL instruments:** none.

---

## 12. Treatment

- **Drug therapy:** generally poor response.

| Treatment | NCIT / CHEBI | Reported response | Source |
|---|---|---|---|
| Levodopa | NCIT:C611 (Levodopa); CHEBI:15765 (L-dopa) | No response | PMIDs 18243799, 22842711, 41873774 |
| Trihexyphenidyl (anticholinergic) | NCIT:C61988 (Trihexyphenidyl); CHEBI:9720 (Trihexyphenidyl) | Poor (MDS congress abstract) | [MDS abstract](https://www.mdsabstracts.org/abstract/deep-brain-stimulation-in-generalized-dystonia-caused-by-prkra-mutation/) |
| Botulinum toxin type A | NCIT:C82623 (Botulinum Toxin Type A); CHEBI:3160 (Botulinum toxin type A) | Symptomatic for focal components | No PRKRA-specific data retrieved |
| Baclofen, clonazepam | NCIT:C28858 (Baclofen); NCIT:C28935 (Clonazepam) | General dystonia practice | No PRKRA-specific data retrieved |

  - Biotin and thiamine: improvement reported in two earlier acute cases and some insidious cases, but no benefit in the Bradley patient (PMID 41873774).
- **Surgery:** globus pallidus internus deep brain stimulation (NCIT:C21024, Deep Brain Stimulation).
  - Two patients with isolated generalized dystonia improved: one in dystonia and posture, the other in dystonia and gait speed (Casagrande et al., Mov Disord Clin Pract 2019; PMID 31538099).
  - A 2022 MDS congress abstract (3 patients, Burke-Fahn-Marsden Dystonia Rating Scale before and 6 months after surgery) reported improved gait, balance and posture, unchanged speech, and no adverse effects.
  - Adult-onset disease may predict better DBS outcome (PMID 42802673).
- **Experimental, preclinical only:** luteolin (CHEBI:15864, luteolin). *"luteolin is markedly effective in disrupting the pathological PACT-PKR interactions to protect DYT-PRKRA cells"* (Frederick & Patel, Front Pharmacol 2023; PMID 36874028). It also reversed ER-stress hypersensitivity in patient lymphoblasts (PMID 33049316). Tunicamycin (CHEBI:29699) was used as the ER stressor in these experiments.
- **Gene, RNA and cell therapies; clinical trials:** none found. No NCT identifiers were found.
- **Rehabilitation:** physical therapy (NCIT:C15302, Physical Therapy) and speech and swallowing therapy. These are general dystonia practice; there are no PRKRA-specific data. No exact NCIT term for speech therapy was found.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counselling** (NCIT:C15240, Genetic Counseling):
  - With autosomal recessive inheritance, each sibling of an affected person has a 25% recurrence risk.
  - Cascade carrier testing is possible in consanguineous families.
  - Prenatal or preimplantation testing is possible once familial variants are known. These are standard implications of recessive inheritance; there is no PRKRA-specific guideline.
- **Tertiary prevention:** prompt management of fever and infection in known carriers is a reasonable inference from the febrile-trigger reports (PMIDs 35914940, 41873774). It has not been validated.
- **Newborn screening, vaccines, public-health measures:** none.

---

## 14. Other species and natural disease

- **Mouse ortholog:** *Prkra* (MGI:1344375; NCBITaxon:10090, Mus musculus) ([MGI](https://www.informatics.jax.org/marker/MGI:1344375)).
- **Naturally occurring disease:** no OMIA entry or veterinary disease was found.
- **Spontaneous mouse alleles:** spontaneous *lear* ("little ears") alleles arose in laboratory colonies (see Section 15).

---

## 15. Model organisms

**Prkra lear-5J mouse** (spontaneous, recessive; Burnett et al., Dis Model Mech 2024; PMID 39512178; PMC11625895; preprint PMID 38895245)
- **Allele:** *"a single adenine insertion in codon 178 of the Prkra gene"*, causing truncation within the second dsRNA-binding motif (dsRBM2).
- **Phenotype:** *"ascending dystonia that progresses until becoming fatal at 3-6 weeks of age"*, with small ears, small body size and kinked tails.
- **Cerebellum:** abnormal cerebellar foliation and *"severe lack of dendritic arborization"* of Purkinje cells.
- **Molecular findings:**
  - dsRNA binding about 40% for wild type versus about 23% for the mutant.
  - The mutant still binds PKR but inhibits its activation.
  - *"reduced eIF2α phosphorylation was noted in the cerebellum and Purkinje neurons"*.
- **How well it models the human disease:** it reproduces progressive dystonia and ISR dysregulation. Its limitations are a truncating rather than missense allele, the opposite direction of PKR effect, lethality, and extra developmental phenotypes.

**Other mouse alleles**
- *Pact⁻/⁻* knockout: reduced size, severe microtia, and postnatal anterior pituitary hypoplasia; dystonia was not the focus (Rowe et al., PNAS 2006; [PMC1458657](https://pmc.ncbi.nlm.nih.gov/articles/PMC1458657)).
- ENU allele *rep* (S130P, in dsRBM2): ear, craniofacial, growth and ovarian defects ([PMC3237451](https://pmc.ncbi.nlm.nih.gov/articles/PMC3237451); PMID 22194846).

**Cellular models**
- Patient-derived lymphoblastoid lines carrying P222L, or P222L with C213R (PMIDs 26231208, 33049316, 35625640, 36874028).
- Overexpression systems for frameshift and missense PACT in mammalian cells (PMID 31246344).
- iPSC-derived neurons: none reported.
- Zebrafish, Drosophila and *C. elegans*: no models found.

**Resources:** MGI (*Prkra*, MGI:1344375; allele records MGI:3626341 and MGI:4442387); JAX holds the lear strains.

---

### Key references (all retrieved via E-utilities or Europe PMC)
- **Clinical and genetic:** PMID 18243799 (Camargos 2008); PMID 18420150 (Seibler 2008); PMID 22842711 (Camargos 2012); PMID 25142429 (Zech 2014); PMID 25737287 (de Carvalho Aguiar 2015); PMID 26990861 (Quadri 2016); PMID 29279192 (Dos Santos 2018); PMID 33502045 (Lange 2021, MDSGene); PMID 33606314 (Masnada 2021); PMID 35914940 (Bhowmick 2022); PMID 35844287 (Afonso Ribeiro 2022); PMID 32373670 (Pinto 2020); PMID 38214203 (Thomsen 2024); PMID 40879515 (Soleymani 2025); PMID 41873774 (Bradley 2026); PMID 42604811 (Ledingham 2026); PMID 43096068 (Comolli 2026); PMID 41817085 (Roshwanth 2026).
- **Treatment:** PMID 31538099 (Casagrande 2019, DBS); PMID 42802673 (Gomes 2026, DBS).
- **Mechanism:** PMID 26231208 (Vaughn 2015); PMID 31246344 (Burnett 2019); PMID 33049316 (Burnett 2020); PMID 35625640 (Vaughn 2022); PMID 36874028 (Frederick 2023); PMID 33236446 (Kuipers 2021, EIF2AK2).
- **Models:** PMID 39512178 (Burnett 2024).
- **Population screens (negative):** PMID 22172551 (Newman 2012); PMID 19441135 (Ritz 2009).
- **Other web sources used:** [ClinVar Miner P222L](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_003690.5%28PRKRA%29%3Ac.665C%3ET%20%28p.Pro222Leu%29); [GeneBe rs121434410](https://genebe.net/variant/hg38/rs121434410); [MedlinePlus](https://medlineplus.gov/genetics/condition/dystonia-16); [GeneReviews NBK1155](https://ncbi.nlm.nih.gov/sites/books/NBK1155/); [Dystonia 2025 review](https://www.frontierspartnerships.org/journals/dystonia/articles/10.3389/dyst.2025.14224/full) (only seen through search summaries); [MDS DBS abstract](https://www.mdsabstracts.org/abstract/deep-brain-stimulation-in-generalized-dystonia-caused-by-prkra-mutation/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 51 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 11 |
| Unverifiable | 7 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 33 |
| On topic | 21 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/mds.30323` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mdc3.70784` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/ana.25973` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fphar.2023.1118725` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mds.29693` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.parkreldis.2011.11.024` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mds.22632` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/mds.70286` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1242/dmm.050929` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/S1474-4422(08)70022-X` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/dyst.2025.14224` (2 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1002/mds.70286`: "Pathogenic Variants in the PRKRA Gene Can Result in a Rapid-Onset Dystonia-Parkinsonism-like Phenotype"
  - Reference did not resolve, so the quote could not be checked
- `PMC:PMC13307234`: "Pathogenic Variants in the PRKRA Gene Can Result in a Rapid-Onset Dystonia-Parkinsonism-like Phenotype"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 76 |
| Resolved | 69 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:18420150` (2 mentions)
- `OMIM:612067` (1 mention)
- `ORPHA:210571` (1 mention), reported as "Orphanet"
- `MGI:1344375` (4 mentions)
- `MGI:3626341` (1 mention)
- `MGI:4442387` (1 mention)

69 of 76 terms resolved to a current term; the rest could not be looked up either way.