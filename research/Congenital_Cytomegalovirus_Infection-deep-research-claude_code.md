---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:21:36.025921'
end_time: '2026-12-03T15:31:49.447874'
duration_seconds: 613.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Cytomegalovirus Infection
  mondo_id: MONDO:0017409
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: antenatal CMV infection; antenatal cytomegalovirus infection; congenital
    Cytomegaloviral infection; mother-to-child transmission of cytomegalovirus syndrome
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 27
  num_turns: 35
  total_cost_usd: 2.696511675
  session_id: f0b5af2e-97a9-4fbb-b7d3-142a17132cc1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 48
  retrieval_calls: 46
  assistant_text_blocks: 2
citation_count: 68
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 10
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:28291720
  - PMC:PMC6196492
  - PMC:PMC1606573
  - PMC:PMC6793797
  - DOI:10.1515/jpm-2022-0286
  - PMID:19766534
  quotes_not_checkable: 1
  relevance_assessed: 46
  on_topic: 30
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 20
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 9
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0017409
    reported_labels:
    - MONDO
    ontology_label: fetal cytomegalovirus syndrome
  - term_id: HP:0000407
    reported_labels:
    - + onset modifier
    - absent at birth and emerge later
    ontology_label: Sensorineural hearing impairment
  - term_id: HP:0012424
    reported_labels:
    - Chorioretinitis
    - Chorioretinal branch:** retinal infection **leads to** chorioretinitis
    ontology_label: Chorioretinitis
  labels_variant: 4
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Cytomegalovirus Infection
- **MONDO ID:** MONDO:0017409 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** antenatal CMV infection; antenatal cytomegalovirus infection; congenital Cytomegaloviral infection; mother-to-child transmission of cytomegalovirus syndrome
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Cytomegalovirus Infection** covering all of the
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

Still gathering sources (pathogenesis, genetics, diagnostics, animal models); report will follow.

**Interpretation note:** This entry is for an **infectious**, non-Mendelian disease (MONDO:0017409). There is **no causal human gene**; the causal agent is the virus *Human betaherpesvirus 5* / human cytomegalovirus (HCMV), NCBI Taxon 10359 (species name now *Human betaherpesvirus 5*). The "Causal gene(s): not recorded" field in the template is correct and should remain empty. Where the template asks for ACMG variant classification, inheritance pattern, penetrance, carrier frequency, etc., these are **not applicable**; I have instead reported *host genetic susceptibility* and *viral genetic* findings, and flagged the non-applicable fields explicitly. All factual claims below were retrieved in this session; where I could only reach an abstract, a secondary table, or a press release, I say so.

---

# Congenital Cytomegalovirus Infection (MONDO:0017409)

## 1. Disease Information

### Overview

Congenital cytomegalovirus infection (cCMV) is infection of the fetus with human cytomegalovirus (HCMV), a betaherpesvirus, acquired transplacentally after maternal primary infection, non-primary (reinfection or reactivation) infection, during pregnancy, and detected in the neonate within the first ~2–3 weeks of life. It is the most common congenital infection worldwide and the leading non-genetic cause of childhood sensorineural hearing loss. The authoritative international framing comes from the International Congenital Cytomegalovirus Recommendations Group (Rawlinson WD et al., *Lancet Infect Dis* 2017;17(6):e177–e188, **PMID 28291720**, DOI 10.1016/S1473-3099(17)30143-3, https://pubmed.ncbi.nlm.nih.gov/28291720/) and, for Europe, the European Congenital Cytomegalovirus Initiative (ECCI) consensus (Leruez-Ville M et al., *Lancet Reg Health Eur* 2024;40:100892, DOI 10.1016/j.lanepe.2024.100892, https://eprints.soton.ac.uk/489414/1/1-s2.0-S2666776224000589-main.pdf; corrigendum https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11266519/).

The 2017 consensus abstract states that the group "do[es] not support universal screening of mothers and the routine use of cytomegalovirus immunoglobulin for prophylaxis or treatment of infected mothers," that "treatment guidelines for infected neonates were recommended," and that "[c]onsideration must be given to universal neonatal screening for cytomegalovirus to facilitate early detection and intervention" (PMID 28291720).

### Key identifiers

| Resource | Identifier | Source retrieved |
|---|---|---|
| MONDO | **MONDO:0017409** | GARD record pairing MEDGEN:578789 + MONDO:0017409 + ORPHA:294 (https://rarediseases.info.nih.gov/assets/singles/1480.json) |
| Orphanet | **ORPHA:294** ("Fetal cytomegalovirus syndrome") | same GARD record; Orphanet-derived page https://iegext02.helmholtz-munich.de/phenodis/disease/show/4045 |
| ICD-10 | **P35.1** "Congenital cytomegalovirus infection" | CDC Birth Defects Surveillance Manual ch. 5.3 (https://www.cdc.gov/ncbddd/birthdefects/surveillancemanual/chapters/chapter-5/chapter5-3.html); https://gesund.bund.de/en/icd-code-search/p35-1 |
| MedGen | **578789** | GARD record above |
| NCBI Taxonomy (agent) | **10359** (*Human betaherpesvirus 5* / HCMV) — widely used ID; I did **not** retrieve the NCBI Taxonomy page itself in this session, so treat the numeral as unverified here | — |
| OMIM | **Not applicable** — no Mendelian entry; cCMV is not a monogenic disorder | — |
| ICD-11 | Not retrieved in this session | — |
| MeSH | "Cytomegalovirus Infections" is the relevant MeSH tree entry; I did not retrieve the exact MeSH unique ID in this session | — |

### Synonyms (as given plus retrieved)

Antenatal CMV infection; antenatal cytomegalovirus infection; congenital cytomegaloviral infection; mother-to-child transmission of cytomegalovirus syndrome; **fetal cytomegalovirus syndrome**; **CMV antenatal infection** (last two from the Orphanet-derived record, https://iegext02.helmholtz-munich.de/phenodis/disease/show/4045). Clinical shorthand: **cCMV**. Historical: "cytomegalic inclusion disease."

### Information provenance

The content of this report is **aggregated disease-level** evidence: randomized trials, universal-newborn-screening cohorts, systematic reviews/meta-analyses, and consensus guidelines. Population-based EHR/claims data also exist — e.g., a German claims-database study identified infants by **ICD-10-GM P35.1** and classified them by whether the diagnosis was recorded within 90 days of birth (https://doi.org/10.1371/journal.pone.0293869) — and state newborn-screening surveillance provides individual-level ascertainment (Minnesota; see §10).

---

## 2. Etiology

### Disease causal factor

**Infectious, single agent:** human cytomegalovirus (HCMV; *Human betaherpesvirus 5*), a ~235 kb double-stranded DNA betaherpesvirus. There is **no causal human gene**. Transmission is **vertical/transplacental**, following:

1. **Maternal primary infection** during pregnancy (seronegative woman acquires HCMV), or
2. **Maternal non-primary infection** — reactivation of latent virus or reinfection with a different HCMV strain in a seropositive woman.

Vertical transmission risk is strongly gestational-age dependent. The meta-analysis by Chatzakis et al. (*Am J Obstet Gynecol* 2020, 17 studies; abstract retrieved via https://pmc.ncbi.nlm.nih.gov/articles/PMC6963523 and secondary summaries) reports pooled vertical transmission of **5.5% preconception, 21.0% periconception, 36.8% first trimester**, rising further in later trimesters, and concludes that "vertical transmission after maternal primary CMV infection increases with advancing pregnancy, starting from the preconceptional period. However, severe fetal consequences are rare after first-trimester infection" — with **sensorineural hearing loss in 22.8% after first-trimester maternal infection, 0.1% second trimester, 0% third trimester**. (I reached abstract fragments only; the full numeric table for each timing stratum was truncated in the retrieved text.)

Severity depends on maternal serostatus. Fowler KB et al. (*N Engl J Med* 1992;326:663–667) followed 125 infants born after primary maternal infection and 64 after recurrent infection (mean follow-up 4.7 years): **sequelae in 25% vs 8%**; **IQ ≤70 in 13% vs 0%**; **sensorineural hearing loss in 15% vs 5%**; the authors concluded that maternal antibody present before conception substantially protects against damaging congenital infection (abstract/reference records retrieved at https://m.jci.org/references/scholar/32372/B3 and https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_223950503).

Importantly, pre-existing immunity is **not fully protective**: a *J Pediatr* 2006 study of children with cCMV born to mothers with pre-existing immunity found that preexisting maternal immunity does not prevent hearing loss (**PMID 16615962**, https://pubmed.ncbi.nlm.nih.gov/16615962). Because seropositive women vastly outnumber seroconverters in high-seroprevalence populations, non-primary infection contributes a large absolute share of cCMV cases.

### Risk factors

**Environmental / behavioral / demographic (human clinical evidence):**

- **Contact with young children**, especially toddlers in group care, who shed HCMV in saliva and urine — the basis of the hygiene-intervention literature (Revello MG et al., *EBioMedicine* 2015;2(9):1205–1210, **PMID 26501119**, https://pmc.ncbi.nlm.nih.gov/articles/PMC4588434).
- **Low socioeconomic status; non-white race; preterm birth; NICU admission** — identified as risk factors in the universal-screening meta-analysis, which also found that **maternal seroprevalence accounted for 29% of the variance** in cCMV birth prevalence between populations (*Rev Med Virol* 2007, **PMID 17579921**, https://pubmed.ncbi.nlm.nih.gov/17579921/).
- **Living in a low- or middle-income country**, and **country-level HIV prevalence**: Ssentongo P et al., *JAMA Netw Open* 2021;4(8):e2120736 (77 studies, 515,646 infants, 36 countries) found pooled cCMV birth prevalence **3-fold greater in LMICs (1.42%; 95% CI 0.97–2.08) than HICs (0.48%; 95% CI 0.40–0.59)**, and identified population HIV prevalence and low socioeconomic status as risk factors (https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2783304; https://pmc.ncbi.nlm.nih.gov/articles/PMC8383138).
- **Earlier gestational age at maternal infection** — the dominant determinant of *severe* outcome (Chatzakis 2020, above).

**Host genetic susceptibility factors (NOT causal; suggestive only).** A systematic review of host genetics in congenital/childhood CMV concluded that "polymorphisms of the TLR2 (rs3804100, rs1898830), TLR4 (rs4986791), and TLR9 (rs352140) were shown to have a role in congenital CMV infection" (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5048223/). Individual studies:

- *TLR2* **2258 G>A** with *TLR9* 2848 combined genotype: OR 11.58, 95% CI **1.19–112.59** (20 infected vs 31 controls) — the authors called TLR2 2258 G>A "an important factor associated with increased risk of congenital HCMV infection" (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5260049/). The CI width makes this essentially hypothesis-generating.
- *TLR2* **1350 T>C (rs3804100)** homozygous CC associated with cCMV, with "no associations between TLR4 and TLR9 SNPs with HCMV infection and disease in infants" in that study (https://pmc.ncbi.nlm.nih.gov/articles/PMC5207783).
- *TLR9* **−1486T/C and 2848C/T**: authors concluded these "could be a genetic risk factor for the development of HCMV disease" (72 symptomatic infants vs 70 controls).
- A neonatal viral-load study genotyping 8 variants (*IL1B* rs16944, *IL12B* rs3212227, *IL28B* rs12979860, *CCL2* rs1024611, *DC-SIGN* rs735240, *TLR2* rs5743708, *TLR4* rs4986791, *TLR9* rs352140; n=233, 92 infected) found the viral-load association with *IL12B*, **not** with the TLR variants (https://pmc.ncbi.nlm.nih.gov/articles/PMC8330360).

**Assessment:** findings are inconsistent across studies, cohorts are small (tens of cases), different variants are implicated in different studies, and no genome-wide significant locus has been established. I found **no GWAS Catalog entry** for cCMV in this session. These should be entered in a knowledge base as *low-confidence candidate modifiers*, not risk alleles.

### Protective factors

- **Pre-conception maternal seropositivity** reduces severe disease ~3-fold (Fowler 1992, above) but is incomplete (PMID 16615962).
- **Maternal neutralizing antibody titer** appears to determine placental outcome mechanistically (see §6; Maidji/Pereira work, https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573).
- **Hygiene behavior** (not sharing food/utensils, hand hygiene after diaper changes and saliva contact): Revello 2015 reported seroconversion in **4/331 (1.2%) in the intervention arm vs 24/315 (7.6%) in the comparison group (P<0.001)**, with 3 vs 8 congenitally infected newborns, and 93% of women judging the recommendations worth giving to all at-risk pregnant women (PMID 26501119, https://pmc.ncbi.nlm.nih.gov/articles/PMC4588434). The accompanying editorial by Adler noted efficacy of hygienic precautions "> 75%" across reports. **Caveat stated by the authors:** the study was not fully randomized — the comparison group comprised women neither tested for nor informed about CMV — and one intervention-arm seroconversion "was most likely already infected at the time of enrolment."
- **Maternal valaciclovir** in periconceptional/first-trimester primary infection — pharmacologic, not environmental (see §12/§13).
- **Genetic protective variants:** none established. Not applicable as currently evidenced.

### Gene–environment interactions

The only plausible G×E axis supported by retrieved evidence is **host innate-immune genotype × viral exposure timing/dose** (TLR2/TLR9/IL12B studies above) and **maternal antibody quality × placental viral load** (Pereira group). Neither has been formally tested as an interaction term in an adequately powered study. I retrieved **no CTD or PheGenI G×E records** specific to cCMV. **Mark as not established.**

---

## 3. Phenotypes

cCMV is conventionally dichotomized at birth into **symptomatic (clinically apparent)** and **asymptomatic (clinically inapparent)** — a split that drives both treatment eligibility and prognosis.

### Frequency of symptomatic status and sequelae

Dollard SC, Grosse SD, Ross DS, "New estimates of the prevalence of neurological and sensory sequelae and mortality associated with congenital cytomegalovirus infection," *Rev Med Virol* 2007;17(5):355–363 (**PMID 17542052**, DOI 10.1002/rmv.544; https://www.qxmd.com/r/17542052) — restricted to universal-newborn-screening studies ("[t]his review used data solely from studies in which children with congenital CMV were identified through universal screening"):

- Overall CMV birth prevalence **~0.7%** (15 studies, ~118,000 screened infants)
- **~12.7%** of infected infants symptomatic at birth
- **40–58%** of symptomatic children develop permanent sequelae
- **13.5%** of asymptomatic infants develop permanent sequelae
- Authors caution these are **probable underestimates** (no visual-impairment data; follow-up too short for late-onset sequelae)

A corroborating two-country study (Sweden/UK, *Clin Infect Dis* 2013, **PMID 23334811**, https://pubmed.ncbi.nlm.nih.gov/23334811/) found sequelae in **42% of symptomatic vs 14% of asymptomatic** children, with all moderate/severe outcomes apparent by age 1.

### Neonatal clinical phenotype (symptomatic cCMV)

Boppana SB et al., *Pediatr Infect Dis J* 1992 (106 symptomatic neonates): "Petechiae, jaundice and hepatosplenomegaly were each noted in 70% or more patients" (abstract retrieved via https://mobile.jci.org/references/scholar/28590/B3). A later CDC-linked Congenital CMV Longitudinal Study table (n=76, births 1983–2005) gives somewhat lower frequencies — petechiae/purpura 55 (72%), jaundice 30 (39%), hepatosplenomegaly 38 (50%) (https://pmc.ncbi.nlm.nih.gov/articles/PMC5562509/table/T1). I could **not** retrieve microcephaly frequency or mortality for the 1992 cohort; flag as not retrieved.

### Phenotype table with HPO terms

HPO IDs below were verified against the HPO API (ontology.jax.org/api/hp/search) in this session. Frequencies are drawn from the retrieved sources named; where no frequency was retrieved I say so.

| Phenotype | HPO term (verified) | Type | Onset | Severity | Course | Frequency | QoL impact |
|---|---|---|---|---|---|---|---|
| Sensorineural hearing loss | **HP:0000407** Sensorineural hearing impairment | Clinical sign / audiologic | Congenital or **delayed-onset** through early childhood | Mild→profound; uni- or bilateral | **Progressive and/or fluctuating** | **7.4%** of asymptomatic vs **40.7%** of symptomatic (Dahle et al., *J Am Acad Audiol* 2000;11(5):283–290, 860 children; https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-0042-1748054.pdf) | Dominant QoL driver: language, education, social participation |
| Delayed-onset hearing loss | HP:0000407 (+ onset modifier) | Audiologic | Post-neonatal, months–years | Variable | Progressive | **31%** of cases; **54%** progressive SNHL; 60% bilateral / 40% unilateral — figures from a review table citing Dahle 2000 (https://pmc.ncbi.nlm.nih.gov/articles/PMC8584481/table/jcm-10-05056-t001). **Caveat: secondary table, not the primary paper's results section.** | Requires years of audiologic surveillance |
| Microcephaly | **HP:0000252** | Physical manifestation | Congenital | Moderate–severe | Static structural | Not retrieved for a specific cohort | Strongest predictor group for cognitive disability |
| Intracerebral periventricular calcifications | **HP:0007229** | Imaging/radiologic | Congenital | — | Static | Not retrieved | Marker of CNS involvement |
| Ventriculomegaly | **HP:0002119** | Imaging | Fetal/congenital | Variable | Static or progressive | Reported in MCMV models and human imaging (https://pmc.ncbi.nlm.nih.gov/articles/PMC8765053) | — |
| Polymicrogyria / cortical malformation | **HP:0002126** | Imaging/structural | Fetal (1st-trimester infection) | Severe | Static | Frequency not retrieved; **mechanistic link to cCMV not confirmed by a source retrieved in this session** | Severe cognitive/motor disability |
| Cerebral cortical atrophy | **HP:0002120** | Imaging | Fetal/neonatal | Variable | — | Linked to impaired progenitor proliferation/migration in mouse models | — |
| Chorioretinitis | **HP:0012424** | Clinical sign (ocular) | Congenital/neonatal | Variable | Can be progressive | Not retrieved; Dollard 2007 explicitly notes visual-impairment data were lacking | Visual impairment |
| Petechiae | **HP:0000967** | Physical sign | Neonatal | Transient | Self-limited | **≥70%** (Boppana 1992); 72% (CDC cohort table) | Transient |
| Hepatosplenomegaly | **HP:0001433** | Physical sign | Neonatal | Variable | Usually resolves | **≥70%** (Boppana 1992); 50% (CDC table) | Transient |
| Conjugated hyperbilirubinemia / cholestatic jaundice | **HP:0002908** | Laboratory + sign | Neonatal | Variable | Usually resolves | **≥70%** (Boppana 1992); 39% (CDC table) | Transient |
| Thrombocytopenia | **HP:0001873** | Laboratory | Neonatal | Mod–severe | Resolves | Not retrieved as a frequency; **fetal platelet count ≤114,000/mm³ is a prognostic marker** (*Am J Obstet Gynecol*/*Ultrasound* study, **PMID 27063062**, https://www.pubmed.gov/27063062/) | Bleeding risk |
| Elevated hepatic transaminases | **HP:0002910** | Laboratory | Neonatal | Mild–mod | Resolves | Not retrieved | — |
| Small for gestational age / IUGR | **HP:0001518** (also HP:0001511) | Physical | Fetal/congenital | Variable | — | Not retrieved | — |
| Global developmental delay | **HP:0001263** | Behavioral/developmental | Infancy–childhood | Variable | Can be progressive/static | Within the 40–58% (symptomatic) / 13.5% (asymptomatic) sequelae envelope (PMID 17542052) | Major lifelong impact |
| Seizures | **HP:0001250** | Clinical sign | Neonatal–childhood | Variable | Episodic | Not retrieved | Substantial |
| Cerebral palsy | **HP:0100021** | Clinical | Infancy | Variable | Static with secondary change | Not retrieved | Major motor disability |

**Quality-of-life evidence gap:** I did not retrieve any EQ-5D, SF-36, PROMIS, or cCMV-specific QoL instrument study in this session. The QoL column above is clinical inference from functional outcome, not measured utility data. **Flag for follow-up retrieval.**

**Ontology note on onset:** HPO onset modifiers for this disease should centre on *Congenital onset* and *Neonatal onset*, with explicit allowance for post-neonatal emergence of hearing loss — the clinically distinctive temporal feature of cCMV.

---

## 4. Genetic / Molecular Information

**This section is largely NOT APPLICABLE as framed, because cCMV has no human causal gene.** Explicitly:

- **Causal genes:** none. No OMIM Mendelian entry. Do not populate.
- **Pathogenic variants / ACMG-AMP classification / variant type / allele frequency in gnomAD / germline vs somatic / LoF-GoF:** **not applicable.** No ClinVar pathogenic variant set exists for MONDO:0017409.
- **Chromosomal abnormalities:** not applicable. cCMV is not a copy-number or cytogenetic disorder; DECIPHER/dbVar have no role here. (CMA/karyotype do appear in the *differential* workup of a dysmorphic or microcephalic neonate — see §10.)
- **Carrier frequency, penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity:** **not applicable.**

**What *is* genetically relevant:**

1. **Viral genome and genotype.** HCMV has a ~235 kb dsDNA genome with extensive interstrain variation, particularly in the glycoprotein genes. The tropism-determining **pentameric complex (gH/gL/UL128/UL130/UL131A)** mediates entry into epithelial, endothelial, and myeloid cells via **neuropilin-2 (NRP2)**; cryo-EM shows two NRP2 contact sites, site 2 formed "between the b2 domain of NRP2 and the C-terminal strand of UL130 and UL131A," with "the majority of the binding interface from the Pentamer … composed of the tropism-determining UL proteins, particularly UL128 and UL131"; charge-reversal mutations at either site disrupted binding (*Sci Adv* 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC8916728). The **trimer (gH/gL/gO)** uses **PDGFRα**: in fibroblasts PDGFRα "is needed for entry of virions containing the trimer but not pentamer complex, point[ing] to an unidentified cell-surface receptor for the pentamer complex" (*PNAS* 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6196492). In placental trophoblasts the dependency is strain- and cell-type-specific: "Blocking of PDGFRα in extravillous trophoblasts, which naturally express PDGFRα, inhibited entry of pentameric complex-deficient CMV strains, but not the entry of pentameric positive CMV strains" (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6978357/). Reviewers note "the roles of PDGFRα in CMV cell entry have been inconsistent between studies of different cell types and virus strains."
2. **Host susceptibility polymorphisms** — TLR2/TLR4/TLR9/IL12B, low-confidence (§2).
3. **Modifier genes:** no validated human modifier gene. Candidates are the innate-immune loci above.
4. **Epigenetics:** I retrieved **no** cCMV-specific DNA-methylation, histone-modification, ENCODE, Roadmap, MethBase, or DiseaseMeth dataset in this session. HCMV biology does involve chromatin-level control of latency (heterochromatinization of the major immediate-early promoter), but I did not retrieve a primary source for this in-session and so do not assert it as sourced. **Mark as not retrieved.**

---

## 5. Environmental Information

- **Infectious agent (the etiology):** Human cytomegalovirus / *Human betaherpesvirus 5*, family *Herpesviridae*, subfamily *Betaherpesvirinae*. Reservoir: humans only — HCMV is strictly species-specific. The 2014 review by Schleiss states that "CMVs are highly adapted to their specific species, precluding the evaluation of HCMV vaccines in animal models prior to clinical trials" (https://pmc.ncbi.nlm.nih.gov/articles/PMC3919633). Transmission to the mother is via saliva, urine, genital secretions, breast milk, blood; to the fetus, transplacentally.
- **Lifestyle/behavioral factors:** the modifiable exposure is **close contact with young children's saliva and urine**, which hygiene counselling targets with large measured effect (1.2% vs 7.6% seroconversion; PMID 26501119).
- **Toxins, radiation, pollution, occupational chemical exposure:** no evidence retrieved linking chemical/physical environmental exposures to cCMV. **Not applicable** — though *occupational* exposure in the childcare/health-care sense is a genuine risk setting (the Revello cohort explicitly enrolled women "at risk of primary CMV infection through personal or occupational contact with young children").
- **Country-level structural factors:** LMIC residence, population HIV prevalence, low SES (Ssentongo 2021, https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2783304).
- **CHEBI entities relevant to the disease entry** (therapeutic, not causal): ganciclovir, valganciclovir, valaciclovir, letermovir. I did not retrieve CHEBI IDs in this session; retrieve before populating.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Maternal arm → placental arm → fetal arm, with a branch point at maternal antibody.**

1. **Maternal exposure** to HCMV in saliva/urine of a young child (or sexual/blood exposure) **leads to** maternal primary infection (seronegative host) or reinfection/reactivation (seropositive host). *Demonstrated* — the hygiene-intervention trial causally implicates this route (PMID 26501119).
2. Maternal infection **results in** systemic viremia with monocyte/myeloid-associated dissemination, **leading to** virus reaching the uterine decidua. *Demonstrated in human tissue:* "cytomegalovirus DNA and infected cell proteins were found more often in the decidua than in the placenta, suggesting that the uterus functions as a reservoir for infection" (https://pmc.ncbi.nlm.nih.gov/articles/PMC296088).
3. **Branch point — maternal antibody quality.** In early gestation, "the neonatal Fc receptor transcytoses IgG and some immune complexes of virions across syncytiotrophoblasts that contain CMV glycoprotein B (gB) in caveolae **without** infection," whereas with low neutralizing titer the transcytosed virion–IgG complexes productively infect the underlying cytotrophoblasts of chorionic villi; "[w]ith moderate neutralizing titers, cytotrophoblast infection is reduced in the decidua, and occasional focal infection is found in the placenta" (Maidji/Pereira, https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573). The authors frame the in vivo route as a **proposal**: "[o]ur results suggest that CMV virions could disseminate to the placenta by co-opting the receptor-mediated transport pathway for IgG" — FcRn-mediated transcytosis was blocked by the IgG Fc fragment but not by F(ab′)₂. **This step is the mechanistic explanation for why pre-conception immunity is partially protective (Fowler 1992) yet not fully (PMID 16615962).**
   - **Branch 3a (low/absent neutralizing titer):** antibody-facilitated transcytosis **leads to** cytotrophoblast and villous infection.
   - **Branch 3b (high neutralizing titer):** complexes are transcytosed without productive infection, or infection is confined to the decidua → **no fetal transmission**.
4. **Cell entry into placental and fetal cell types** is governed by viral glycoprotein complex composition: **trimer gH/gL/gO + PDGFRα** for fibroblast-type entry; **pentamer gH/gL/UL128-130-131A + NRP2** for epithelial, endothelial, and myeloid entry (https://pmc.ncbi.nlm.nih.gov/articles/PMC6196492; https://pmc.ncbi.nlm.nih.gov/articles/PMC8916728). In extravillous trophoblasts, PDGFRα blockade inhibits entry of pentamer-deficient but not pentamer-positive strains, **implying** redundant entry routes at the maternal–fetal interface (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6978357/).
5. **Placental infection itself causes placental dysfunction** — this is an independent, upstream contributor to fetal injury rather than merely a conduit. The Pereira group argues that in cases where "the placenta, but not the fetus, shows evidence of infection … placental involvement is important in its own right and precedes virus transmission to the fetus" (https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573). Mechanistically this is proposed to **lead to** impaired placental perfusion/nutrient transport and thus **IUGR / small-for-gestational-age (HP:0001518)**. *Partly inferred.*
6. **Fetal viremia leads to hematogenous dissemination** to liver, spleen, bone marrow, and CNS, **resulting in** the neonatal "cytomegalic inclusion disease" phenotype: hepatitis with conjugated hyperbilirubinemia (HP:0002908) and transaminitis (HP:0002910), hepatosplenomegaly (HP:0001433), and marrow/reticuloendothelial involvement producing thrombocytopenia (HP:0001873) and petechiae (HP:0000967). *Clinically demonstrated association (Boppana 1992); the organ-level cellular mechanism is largely inferred from histopathology.*
7. **CNS branch — the key disabling pathway.** Virus reaching the fetal brain preferentially infects **neural stem/progenitor cells**. In human fetal tissue, "HCMV-positive cells were mostly neural stem/progenitor and committed neuronal cells, and not mature neurons" (study retrieved via the review set, https://pmc.ncbi.nlm.nih.gov/articles/PMC6793797). A single-cell study of neonatal mouse brain identified **neural progenitors and macrophages as the most commonly infected cells** and reported that **type II interferon helps control cortical damage and calcification** (*PMID 41250226*, https://pubmed.ncbi.nlm.nih.gov/41250226/).
8. **Progenitor infection leads to suppressed proliferation and aberrant differentiation.** The 2019 review states cCMV "can infect the fetal encephalon during early gestation and compromise neurodevelopment" and that it "can also inhibit neuronal migration and synapse formation" (https://pmc.ncbi.nlm.nih.gov/articles/PMC6793797). A mouse model links **ventriculomegaly and cortical atrophy to impaired progenitor proliferation and migration** (https://pmc.ncbi.nlm.nih.gov/articles/PMC8765053).
9. **Molecular step within 8 (partly inferred / preprint-level):** the viral immediate-early protein **IE1** interferes with the host **DISC1–PML** interaction, attenuating cortical progenitor proliferation; **deleting IE1 rescued the deficit in fetal mouse brain** (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12424648/). **This source is a preprint/early-access and has not been peer reviewed** — label accordingly.
10. **Impaired progenitor expansion + disturbed migration + disturbed Ca²⁺ signaling lead to the structural brain phenotype.** Human iPSC-derived brain organoids infected with HCMV show **reduced growth, impaired cortical layer formation, and abnormal calcium signaling**, and the authors conclude HCMV-induced microcephaly results from infection of progenitors (**PMID 33205055**, https://pubmed.ncbi.nlm.nih.gov/33205055/; see also *Cell Reports* 2020, https://www.med.upenn.edu/songlab/assets/user-content/documents/Cell%20Reports_Apr2020.pdf). **Result:** microcephaly (HP:0000252), cortical atrophy (HP:0002120), ventriculomegaly (HP:0002119).
11. **Inflammation/necrosis with dystrophic calcification leads to periventricular calcification (HP:0007229)**; the interferon-γ dependence of calcification control is demonstrated in mice (PMID 41250226). *Human step inferred from imaging + model data.*
12. **Cochlear branch:** virus in the inner ear (stria vascularis, spiral ganglion) **leads to** progressive and fluctuating damage, **resulting in** sensorineural hearing loss that may be **absent at birth and emerge later** (HP:0000407) — the clinical signature of delayed-onset/progressive SNHL documented by Dahle 2000 (31% delayed-onset, 54% progressive, per the secondary review table https://pmc.ncbi.nlm.nih.gov/articles/PMC8584481/table/jcm-10-05056-t001). **The cellular mechanism of cochlear injury in humans is inferred**; I did not retrieve a human cochlear-pathology primary source in this session. That delayed-onset loss is **partially preventable by antiviral therapy** (Kimberlin 2003; see §12) is strong indirect evidence that **ongoing viral replication, not only a fixed prenatal lesion, drives progression** — mechanistically the single most consequential inference in this disease.
13. **Chorioretinal branch:** retinal infection **leads to** chorioretinitis (HP:0012424) and potential visual impairment. Frequency and mechanism not retrieved in-session.

### Checklist coverage

- **Molecular pathways:** NRP2- and PDGFRα-dependent entry/fusion; FcRn-mediated transcytosis; type II interferon signaling (protective, PMID 41250226); DISC1–PML nuclear-body signaling perturbed by IE1 (preprint); intracellular Ca²⁺ signaling dysregulation in organoids (PMID 33205055). I did **not** retrieve cCMV-specific KEGG/Reactome/WikiPathways pathway IDs — retrieve before annotating.
- **Cellular processes (suggested GO terms, to be confirmed against current GO):** `viral entry into host cell`, `receptor-mediated endocytosis`, `transcytosis`, `neural precursor cell proliferation`, `neuron migration`, `synapse assembly`, `type II interferon-mediated signaling pathway`, `calcium ion transport`, `apoptotic process`, `inflammatory response`. **Verify each GO ID in the live ontology before entry — I did not retrieve GO IDs in this session.**
- **Protein dysfunction:** this is not a host protein-misfolding disease. The relevant "protein dysfunction" is **viral protein–host protein interference** (IE1 vs DISC1/PML) and **viral glycoprotein–host receptor engagement** (pentamer/NRP2, trimer/PDGFRα).
- **Metabolic changes:** no cCMV-specific metabolomic/HMDB signature retrieved. **Not retrieved.**
- **Immune system involvement:** fetal immune immaturity permits replication; maternal humoral immunity is the main protective determinant and paradoxically supplies the FcRn transcytosis route; type II IFN limits CNS damage in mice; no autoimmunity or primary immunodeficiency mechanism is implicated in cCMV itself.
- **Tissue damage mechanisms:** direct cytopathic infection, inflammation, necrosis with dystrophic calcification, impaired neurogenesis/migration, placental insufficiency. Oxidative-stress and fibrosis mechanisms were **not** sourced in-session.
- **Biochemical abnormalities:** no enzyme deficiency or channelopathy. Laboratory abnormalities are secondary (hyperbilirubinemia, transaminitis, thrombocytopenia).
- **Molecular profiling:** single-cell RNA-seq of neonatal mouse brain defines infected cell populations (PMID 41250226); human iPSC organoid transcriptomic/functional work (PMID 33205055; *Cell Reports* 2020). I retrieved **no** human cCMV proteomics (PRIDE), metabolomics (MetaboLights), lipidomics (LIPID MAPS), spatial transcriptomics, or CRISPR/DepMap screen dataset. **Mark as not retrieved / likely absent.**

### Upstream vs downstream summary

**Upstream:** maternal infection timing and serostatus → decidual/placental infection → fetal viremia. **Midstream:** neural progenitor and cochlear infection. **Downstream:** microcephaly, calcification, SNHL, developmental delay. Therapeutic leverage exists at the two upstream nodes (hygiene; maternal valaciclovir) and at the midstream node (postnatal valganciclovir reduces *progression* of SNHL), but not at the downstream structural lesions, which are fixed.

### Cell Ontology terms (suggested; verify IDs before entry)

`neural progenitor cell` / `radial glial cell`; `neuron`; `macrophage` / `microglial cell`; `cytotrophoblast`; `extravillous trophoblast`; `syncytiotrophoblast`; `endothelial cell`; `epithelial cell`; `monocyte`; `hepatocyte`; `megakaryocyte`. I did not retrieve CL numeric IDs in this session.

---

## 7. Anatomical Structures Affected

**Organ level — primary:**
- **Brain** (the disabling target): cerebral cortex, periventricular white matter, lateral ventricles, germinal matrix/ventricular zone (progenitor niche), cerebellum.
- **Inner ear / cochlea** — SNHL.
- **Eye** — retina and choroid (chorioretinitis).
- **Liver and spleen** — hepatitis, hepatosplenomegaly.
- **Bone marrow / reticuloendothelial system** — thrombocytopenia, petechiae.
- **Placenta and decidua** — target in their own right; the decidua appears to be a reservoir with more frequent viral detection than the placenta (https://pmc.ncbi.nlm.nih.gov/articles/PMC296088).

**Secondary involvement:** growth restriction (whole-organism), pneumonitis, enteritis and kidney (virus is shed in urine; renal tubular epithelium is a classic site of HCMV replication — I did not retrieve a cCMV-specific renal pathology source in-session, so flag as inferred).

**Body systems:** nervous (central and special-sensory), hepatobiliary/digestive, hematologic/reticuloendothelial, ocular/visual, auditory/vestibular, reproductive (placenta/uterus, maternal side), immune.

**Tissue and cell level:** neuroepithelium (neural stem/progenitor cells — the dominant infected population in human fetal brain and neonatal mouse brain: https://pmc.ncbi.nlm.nih.gov/articles/PMC6793797; PMID 41250226); brain mononuclear phagocytes; trophoblastic epithelium (cytotrophoblast, extravillous trophoblast, syncytiotrophoblast); vascular endothelium; glandular/secretory epithelium (salivary gland, renal tubule — transmission-relevant); hepatic parenchyma; marrow hematopoietic tissue; cochlear stria vascularis and spiral ganglion (inferred).

**Subcellular level (GO Cellular Component, suggested — verify IDs):** `nucleus` (viral replication, IE1/PML nuclear bodies — the DISC1–PML work localizes the perturbation to PML nuclear bodies, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12424648/); `PML body`; `caveola` (gB-containing caveolae in syncytiotrophoblast, https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573); `endosome` (FcRn transcytosis); `plasma membrane` (NRP2, PDGFRα); `cytoplasmic vesicle` / viral assembly compartment; `intranuclear and cytoplasmic inclusion bodies` are the classic histologic correlate ("cytomegalic inclusion disease").

**Localization and lateralization:** brain involvement is typically **bilateral** though often **asymmetric**; periventricular calcification is characteristically bilateral and periventricular. SNHL per Dahle 2000 (via the review table) is **60% bilateral / 40% unilateral** (https://pmc.ncbi.nlm.nih.gov/articles/PMC8584481/table/jcm-10-05056-t001) — a clinically important point, since unilateral loss is easily missed and progression to bilateral loss is common.

**UBERON terms (suggested; numeric IDs not retrieved in-session):** `brain`, `cerebral cortex`, `lateral ventricle`, `periventricular white matter`, `ventricular zone`, `cochlea`, `inner ear`, `retina`, `choroid`, `liver`, `spleen`, `bone marrow`, `placenta`, `chorionic villus`, `decidua`, `uterus`.

---

## 8. Temporal Development

**Onset.** **Congenital by definition.** Fetal infection occurs at the gestational age of maternal transmission; clinical onset is at birth for symptomatic disease. Case definitions require virologic detection within the first ~2–3 weeks of life to distinguish congenital from perinatal/postnatal acquisition — operationally reflected in the Minnesota program, where "[m]ost detections (174 of 184) came in the first 21 days of life" (CDC MMWR 2024, https://www.cdc.gov/mmwr/volumes/73/wr/mm7332a2.htm).

**Onset pattern.** Acute neonatal presentation in symptomatic disease; **clinically silent at birth in ~87%** (inverse of the 12.7% symptomatic figure, PMID 17542052), with **insidious, delayed emergence** of hearing loss and developmental impairment thereafter. This dissociation between birth presentation and ultimate outcome is the defining temporal feature of cCMV and the entire rationale for universal newborn screening.

**Progression.**
- Visceral/hematologic manifestations (petechiae, hepatitis, thrombocytopenia) are **self-limited**, typically resolving over weeks.
- CNS structural lesions (microcephaly, calcification, cortical malformation) are **fixed** at birth.
- **SNHL is the progressive component:** delayed-onset in ~31% and progressive in ~54% of affected cases per the review table citing Dahle 2000; Dahle's own abstract describes "latent effects consisting of delayed onset of loss, threshold fluctuations, and/or progressive loss of hearing" in both symptomatic and asymptomatic groups (https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-0042-1748054.pdf).
- Rate: variable; fluctuating as well as monotonic trajectories occur.
- **Duration: chronic, lifelong** for established sequelae.

**Remission.** No spontaneous remission of established sequelae. **Treatment-induced attenuation of hearing deterioration is demonstrated:** in Kimberlin 2003, "5 (21%) of 24 ganciclovir recipients had worsening of hearing between baseline and ≥1 year versus 13 (68%) of 19 control patients (P<.01)" (*J Pediatr* 2003;143(1):16–25). HCMV itself establishes **lifelong latency**, so the infection is never cleared.

**Critical periods.**
1. **Periconception and first trimester** — the window in which transmission produces severe outcomes (Chatzakis 2020: SNHL 22.8% after first-trimester vs 0.1% second / 0% third). This is the window for maternal prevention.
2. **Maternal treatment window** — valaciclovir given after periconceptional/first-trimester primary infection reduced fetal infection (Shahar-Nissan et al., *Lancet*; see §12).
3. **First month of postnatal life** — the window for effective neonatal antiviral therapy. The critical negative finding: a randomized placebo-controlled trial found that "[i]nitiating antiviral therapy beyond the first month of age did not improve hearing outcomes in children with congenital cytomegalovirus-associated sensorineural hearing loss" (Kimberlin et al., trial of valganciclovir in infants/children with cCMV and hearing loss, NCT01649869, n=35 randomized; https://clinicaltrials.gov/study/NCT01649869).
4. **First 5–6 years** — the surveillance window for delayed-onset SNHL, requiring serial audiology.

---

## 9. Inheritance and Population

### Epidemiology

| Measure | Value | Source |
|---|---|---|
| Global pooled birth prevalence | **0.67%** of live births (77 studies, 515,646 infants, 36 countries) | Ssentongo et al., *JAMA Netw Open* 2021;4(8):e2120736 (https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2783304) |
| HIC birth prevalence | **0.48%** (95% CI 0.40–0.59; 54 studies) | same |
| LMIC birth prevalence | **1.42%** (95% CI 0.97–2.08; 23 studies) — 3-fold higher | same |
| Earlier pooled estimate | **0.64%** overall | *Rev Med Virol* 2007, PMID 17579921 |
| Universal-screening-only estimate | **~0.7%** (15 studies, ~118,000 infants) | PMID 17542052 |
| Developing-country range | **0.6%–6.1%** | Lanzieri, Dollard, Bialek, Grosse systematic review (retrieved as a secondary summary) |
| US state program, real-world | **184/60,115 (0.31%)** detected by dried-blood-spot qPCR, Feb 2023–Feb 2024 | CDC MMWR 2024 (https://www.cdc.gov/mmwr/volumes/73/wr/mm7332a2.htm) |

The Minnesota figure (0.31%) sits **below** the screening-based pooled estimates, consistent with the program's own estimate of **~75% average dried-blood-spot sensitivity**, and the MMWR notes three cCMV cases occurred in infants with negative screens. Methodologic sensitivity also shows up in the meta-analysis: "[s]creening methods with blood samples demonstrated lower rates of cCMV than urine or saliva samples (OR 0.38; 95% CI 0.23–0.66)" (Ssentongo 2021). **Any prevalence figure entered into a knowledge base must be annotated with the specimen type used.**

Incidence per 100,000/year is not the conventional metric; birth prevalence per live births is. At 0.5–0.7% of births, cCMV is roughly 1 in 150–200 live births in high-income settings.

### Genetic etiology fields

- **Inheritance pattern:** **not applicable** (infectious). The only "vertical" element is *vertical transmission of a pathogen*, which must not be coded as Mendelian inheritance. Note the given synonym "mother-to-child transmission of cytomegalovirus syndrome" captures this.
- **Penetrance / expressivity:** not applicable in the genetic sense. The analogous concepts are **transmission probability** (5.5%→36.8%+ by timing, Chatzakis 2020) and **symptomatic fraction** (~12.7%, PMID 17542052) with **highly variable phenotypic expression**.
- **Anticipation, germline mosaicism, founder effects, consanguinity, carrier frequency:** **all not applicable.**
- **Geographic distribution of specific variants:** the relevant analogue is **HCMV strain/genotype geographic distribution**; I did not retrieve a source on this in-session.

### Population demographics

- **Affected populations:** higher prevalence with high maternal seroprevalence, low SES, non-white race, LMIC residence, and high population HIV prevalence (PMID 17579921; Ssentongo 2021). Maternal seroprevalence explained **29%** of between-population variance (PMID 17579921).
- **Preterm infants and NICU admissions** are over-represented (PMID 17579921) — though reverse causation (cCMV causing preterm birth/NICU admission) is plausible and the review treats them as associated risk factors.
- **Geographic distribution:** worldwide, no endemic restriction; gradient tracks seroprevalence and socioeconomic conditions rather than geography per se.
- **Sex ratio:** I retrieved **no** source establishing a sex difference in cCMV prevalence or outcome. Record as **not retrieved / no established sex predilection.**
- **Age distribution:** by definition birth; sequelae accrue through early childhood (Sweden/UK cohort: all moderate/severe outcomes apparent by age 1, PMID 23334811 — though delayed-onset SNHL continues to emerge later, Dahle 2000).

---

## 10. Diagnostics

### Neonatal confirmation

**Reference standard: HCMV detection in urine or saliva by PCR (or rapid culture) within the first 2–3 weeks of life.** From the CHIMES screening study (Boppana SB et al., *N Engl J Med* 2011; **PMID 21631323**, https://pmc.ncbi.nlm.nih.gov/articles/PMC3153859, https://www.qxmd.com/r/21631323):

- **Liquid saliva PCR:** 17,662 newborns screened; sensitivity **100%**, specificity **99.9%**.
- **Dried saliva PCR:** sensitivity **97.4%** (95% CI 90.8–99.7), specificity **99.9%**.
- Authors' conclusion: "real-time PCR assays of both liquid- and dried-saliva specimens showed high sensitivity and specificity for detecting CMV infection and should be considered potential screening tools for CMV in newborns."
- **Caveat:** these sensitivities rest on small numbers of infected infants (85 and 76 culture-positive), so CIs are wide. Sixteen samples were saliva-PCR-positive but rapid-culture-negative; three of those were confirmed positive on follow-up — so **confirmatory urine PCR after a positive saliva screen is required**, partly because of breast-milk CMV contamination of saliva.
- **Dried blood spot (DBS) PCR performed far worse in CHIMES: sensitivity 28.3% for the single-primer assay**, which the authors judged limited its value as a screening test. **However**, real-world programs using modern qPCR do better: Minnesota estimates ~75% average DBS sensitivity, and a September 2025 University of Minnesota study reported DBS PCR "performs about as well as other methods for identifying infants who need cCMV follow-up" (https://med.umn.edu/news/new-study-finds-dried-blood-spot-test-reliably-detects-congenital-cmv-birth). **This is an active, unsettled methodological controversy and should be flagged as such in a knowledge base.**

### Prenatal diagnosis

- **Maternal serology** — IgG seroconversion, IgM, and **IgG avidity** to date primary infection. The ECCI 2024 consensus "emphasizes early, accurate maternal diagnosis through serology" (https://eprints.soton.ac.uk/489414/1/1-s2.0-S2666776224000589-main.pdf).
- **Amniocentesis with amniotic fluid HCMV PCR** — the fetal diagnostic standard, performed ≥17–21 weeks and ≥6–8 weeks after maternal infection. In the Shahar-Nissan trial the endpoint was fetal infection on amniocentesis at 22 weeks.
- **Fetal blood sampling** for prognostic markers (below).

### Imaging

- **Prenatal ultrasound/neurosonography** and **fetal brain MRI**. The ENSO study found "fetal brain MRI can detect additional anomalies in a significant proportion of fetuses with congenital CMV infection and negative neurosonography" (https://iris.unibs.it/retrieve/c1336c74-17e6-4510-8e63-3f5f0f3cc1df/CMV%20MRI%20ENSO.pdf; *J Perinat Med* 2022, https://www.degruyterbrill.com/document/doi/10.1515/jpm-2022-0286/html).
- A 2021 meta-analysis (26 studies, 2,603 fetuses) concluded that "in fetuses with congenital CMV infection in which no anomalies are detected on prenatal ultrasound or MRI, the risk of adverse postnatal outcome is lower than that reported previously in the published literature" — an important counselling point.
- **Neonatal:** cranial ultrasound/MRI for calcification, ventriculomegaly, white-matter abnormality, cortical malformation; ophthalmologic exam for chorioretinitis.

### Prognostic laboratory markers (prenatal)

From the prenatal prognosis study (**PMID 27063062**, https://www.pubmed.gov/27063062/): "nonsevere ultrasound features, higher DNA load in amniotic fluid, **fetal platelet count ≤114,000/mm³**, and **DNA load ≥4.93 log₁₀ IU/mL in fetal blood** were associated with a symptomatic status at birth," and "both fetal blood parameters were better predictors than amniotic fluid viral load." The authors concluded "risk assessment of infected fetuses for being symptomatic at birth is possible as early as the time of diagnosis using ultrasound together with viral load in amniotic fluid and fetal blood." A 2022 study found "high viral load in the amniotic fluid, defined as ≥100,000 copies/mL" was the only independent predictor of anomalies detected only at follow-up ultrasound/MRI. A 2024 study reported that "the combination of thrombocytes, β2-microglobulin, and cytomegalovirus viral load in fetal blood can be used for prognosis determination, particularly in cytomegalovirus-infected fetuses without severe brain abnormalities" (https://pubmed.ncbi.nlm.nih.gov/38527603/ — I retrieved this as a search-result abstract fragment; verify PMID assignment before citing).

### Other clinical tests

- **Laboratory:** CBC with platelets (thrombocytopenia, HP:0001873); conjugated bilirubin (HP:0002908); ALT/AST (HP:0002910); CSF CMV PCR in CNS disease; head circumference percentile.
- **Audiology:** newborn hearing screen (ABR/OAE) — **insufficient alone**; the Minnesota program found that **of 11 infants identified with permanent hearing loss, four had passed the newborn hearing screen** (CDC MMWR 2024). Serial behavioral/ABR audiometry through early childhood is mandatory.
- **Ophthalmology:** dilated fundoscopy.
- **Electrophysiology:** ABR for hearing; EEG where seizures occur. No cCMV-specific EMG/nerve conduction role.
- **Biopsy/pathology:** not used diagnostically in living infants; placental histopathology and autopsy show characteristic cytomegalic cells with intranuclear inclusions (classic description; I did not retrieve a primary pathology source in-session).
- **LOINC codes:** not retrieved in this session; retrieve for "Cytomegalovirus DNA [Presence] in Urine/Saliva by NAA" before populating.

### Genetic testing

**Human genetic testing has no role in diagnosing cCMV.** WGS, WES, gene panels, single-gene testing, CMA, karyotyping, FISH, mtDNA testing, and repeat-expansion testing are all **not applicable** to establishing this diagnosis. They are relevant only in the *differential* — e.g., when a neonate with microcephaly, calcifications, or SNHL has a negative CMV PCR and a genetic syndrome, an interferonopathy (Aicardi–Goutières), or a non-syndromic genetic hearing-loss gene is being considered. There is **no ClinVar/GTR test registry entry for MONDO:0017409 as a Mendelian condition.**

The "genetic testing" that matters here is **viral genomic testing**: HCMV quantitative PCR (diagnostic/prognostic) and, in treatment-refractory cases, **antiviral resistance genotyping** (*UL97* for ganciclovir/valganciclovir, *UL54* for broader DNA-polymerase resistance). I did not retrieve a cCMV-specific resistance-genotyping source in this session; flag as clinically standard but unsourced here.

### Omics-based diagnostics

No validated RNA-seq, proteomic, metabolomic, epigenomic, or liquid-biopsy diagnostic for cCMV was retrieved. **Not applicable / not retrieved.** (Amniotic fluid and fetal blood HCMV DNA quantification is a molecular diagnostic but conventional qPCR, not omics.)

### Clinical criteria and differential diagnosis

Diagnostic criteria are consensus-based: Rawlinson 2017 (PMID 28291720) and Leruez-Ville/ECCI 2024. Essential elements: virologic confirmation in the right time window, plus classification as symptomatic vs asymptomatic, plus isolated SNHL as a distinct category.

**Differential diagnosis** (other congenital infections and mimics): toxoplasmosis, rubella, HSV, syphilis, Zika virus, LCMV, HIV; genetic microcephaly syndromes; **Aicardi–Goutières syndrome** (intracranial calcification + interferon signature — the most important genetic mimic); other causes of congenital SNHL (e.g., *GJB2*-related). Distinguishing features: CMV PCR positivity in the neonatal window; periventricular (rather than basal-ganglia-predominant) calcification pattern; characteristic temporal-lobe cysts and white-matter changes. I did not retrieve a dedicated differential-diagnosis source in this session — the list above is partly clinical convention and should be re-sourced.

### Screening

- **Targeted (hearing-triggered) screening:** testing infants who fail newborn hearing screening. Known to miss a substantial fraction — 4 of 11 Minnesota infants with permanent hearing loss had **passed** the hearing screen.
- **Universal newborn CMV screening:** recommended for consideration by Rawlinson 2017 ("[c]onsideration must be given to universal neonatal screening for cytomegalovirus to facilitate early detection and intervention," PMID 28291720). **Minnesota became the first US state to screen all newborns, in February 2023**, using qPCR on the routine dried blood spot with parental opt-out. First-year results: 60,115 screened, 184 (0.31%) CMV-detected, **11 (6.3%) with permanent hearing loss**, **15 (8.5%) treated with antivirals**, 2 deaths (both attributed to causes other than cCMV) (CDC MMWR 2024, https://www.cdc.gov/mmwr/volumes/73/wr/mm7332a2.htm; Minnesota Department of Health, https://www.health.state.mn.us/people/newbornscreening/program/cmv/results.html).
- **Universal maternal serologic screening:** explicitly **not** supported by the 2017 international group (PMID 28291720). The 2024 ECCI consensus takes a more favorable view of early maternal serologic diagnosis; I did not retrieve its exact first-trimester screening recommendation text, so **do not assert a specific ECCI screening threshold without fetching the full text** (DOI 10.1016/j.lanepe.2024.100892).
- **Carrier/cascade/preimplantation genetic screening:** **not applicable.**

---

## 11. Outcome / Prognosis

### Survival and mortality

I did **not** retrieve a reliable population-level cCMV case-fatality or life-expectancy figure in this session. What was retrieved:

- Dollard 2007 (PMID 17542052) is titled as addressing "neurological and sensory sequelae **and mortality**," but the mortality figure itself did not appear in the retrieved abstract text. **Fetch the full text before populating a mortality field.**
- Minnesota's first screening year recorded **2 deaths among 184 CMV-detected infants, both with causes other than cCMV listed** (CDC MMWR 2024) — not a disease-specific mortality estimate.
- Boppana 1992's mortality figure for symptomatic disease could not be retrieved.
- Children with cCMV and no severe CNS disease have essentially normal life expectancy; severe symptomatic disease with profound CNS involvement carries neonatal mortality. **This is clinical consensus, not a figure I sourced.**

**Record mortality as "not retrieved" rather than estimating.**

### Morbidity, disability, and function

- **Symptomatic at birth: 40–58% develop permanent sequelae** (PMID 17542052); **42%** in the Sweden/UK cohort (PMID 23334811).
- **Asymptomatic at birth: 13.5%** develop permanent sequelae (PMID 17542052); **14%** (PMID 23334811).
- **Hearing:** **7.4% of asymptomatic (48/651) and 40.7% of symptomatic (85/209) children developed SNHL** (Dahle 2000, 860 children, https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-0042-1748054.pdf).
- **Cognitive:** IQ ≤70 in **13%** after primary maternal infection vs **0%** after recurrent infection (Fowler 1992).
- **Dollard 2007 authors' explicit caveat:** these are "probably underestimates, because visual impairment data were lacking and follow-up was too short to capture late-onset sequelae."
- Because cCMV affects ~1 in 150–200 births, even a 13.5% sequelae rate among the asymptomatic majority makes **asymptomatic cCMV the larger absolute contributor to total cCMV disability burden** — a point with direct implications for the value of universal screening.
- **Quality-of-life instruments:** no EQ-5D, SF-36, or PROMIS data for cCMV retrieved. **Not retrieved.**
- **GBD-specific cCMV DALY estimates:** not retrieved.

### Complications

Progressive/delayed SNHL requiring amplification or cochlear implantation; language delay; cerebral palsy; epilepsy; intellectual disability; visual impairment from chorioretinitis; vestibular dysfunction. Frequencies not individually retrieved.

### Recovery potential

Visceral/hematologic manifestations resolve. **CNS structural damage does not recover.** Hearing loss does not recover but its *progression* is partially modifiable by neonatal antiviral therapy (Kimberlin 2003; Kimberlin 2015) — and is **not** modifiable when therapy starts after the first month of life (NCT01649869).

### Prognostic factors

1. **Gestational timing of maternal infection** — strongest determinant of severe outcome (Chatzakis 2020: SNHL 22.8% first trimester vs 0.1% second vs 0%).
2. **Maternal serostatus** — primary vs non-primary (Fowler 1992: 25% vs 8% sequelae).
3. **Symptomatic vs asymptomatic at birth** (40–58% vs 13.5%).
4. **CNS involvement** — microcephaly, calcification, abnormal neuroimaging.
5. **Normal prenatal ultrasound AND MRI** — favorable; 2021 meta-analysis of 2,603 fetuses found the risk of adverse postnatal outcome lower than previously reported in that group.
6. **Prognostic biomarkers:** fetal platelet count ≤114,000/mm³; fetal blood HCMV DNA ≥4.93 log₁₀ IU/mL; amniotic fluid viral load (≥100,000 copies/mL predicted later-detected anomalies); β2-microglobulin in combination (PMID 27063062 and the 2022/2024 studies above). All observational; results are not uniform across studies.

---

## 12. Treatment

### Neonatal pharmacotherapy — the established intervention

**Ganciclovir (IV)** — NCIT suggested: *Ganciclovir*. Kimberlin DW et al., "Effect of ganciclovir therapy on hearing in symptomatic congenital cytomegalovirus disease involving the central nervous system: a randomized, controlled trial," *J Pediatr* 2003;143(1):16–25 (NIAID Collaborative Antiviral Study Group; enrollment 1991–1999; 6 weeks IV ganciclovir vs no treatment):
- Hearing at 6 months: "[t]wenty-one (84%) of 25 ganciclovir recipients had improved hearing or maintained normal hearing between baseline and 6 months versus 10 (59%) of 17 control patients (P=.06)."
- Hearing at ≥1 year: "[f]ive (21%) of 24 ganciclovir recipients had worsening of hearing between baseline and ≥1 year versus 13 (68%) of 19 control patients (P<.01)."
- Conclusion: treatment begun in the neonatal period "prevents hearing deterioration at 6 months and may prevent hearing deterioration at ≥1 year."

**Valganciclovir (oral)** — NCIT suggested: *Valganciclovir*. Kimberlin DW et al., "Valganciclovir for symptomatic congenital cytomegalovirus disease," *N Engl J Med* 2015;372(10):933–943 (**PMID 25738669**, https://pmc.ncbi.nlm.nih.gov/articles/PMC4401811; NCT00466817):
- Design: "[n]inety-six infants with symptomatic congenital CMV disease were randomized to receive oral valganciclovir, **16 mg per kg orally twice daily**, either for 6 months or for 6 weeks, plus placebo for an additional 4.5 months."
- Primary endpoint (best-ear hearing at 6 months): similar between arms — 2 improved / 36 unchanged / 5 worse (6-month arm) vs 3 / 37 / 3 (6-week arm), P=0.41.
- Total-ear hearing improved or normal: **73% vs 57% at 12 months (P=0.01)**; **77% vs 64% at 24 months (P=0.04)**.
- Neurodevelopment at 24 months: better Bayley-III **language composite (P=0.004)** and **receptive communication (P=0.003)** in the 6-month arm.
- Safety: grade 3/4 neutropenia **21% (6-month) vs 27% (6-week)** during the extended period (P=0.64).
- Conclusion: the longer course "did not improve hearing in the short term but appeared to improve hearing and developmental outcomes modestly in the longer term."
- **Interpretive caution noted in the retrieved sources:** the trial was small, the hearing and developmental benefits were **secondary** endpoints, and NEJM commentary described the effect as moderate.

**Treatment of isolated/clinically inapparent disease — unsettled.**
- A randomized placebo-controlled trial in infants/children with cCMV-associated SNHL starting therapy **beyond the first month of age** was negative: "[i]nitiating antiviral therapy beyond the first month of age did not improve hearing outcomes"; n=35 randomized; saliva and urine viral loads fell on valganciclovir but did not track hearing change (NCT01649869, https://clinicaltrials.gov/study/NCT01649869).
- A **nonrandomized** controlled Dutch study in infants with hearing loss and clinically inapparent cCMV — described by its authors as the first prospective controlled study in that group — concluded valganciclovir "may help prevent further hearing deterioration" (*J Pediatr*, 2024 DOI; https://discovery.ucl.ac.uk/10187646/1/1-s2.0-S0022347624000374-main.pdf). **Nonrandomized; treat as low-certainty.** Note: a nationwide open-label randomized phase 3 Dutch trial (CONCERT) began enrolling September 2012; I could not confirm in this session whether its primary randomized results have been published, so **do not cite CONCERT results**.
- A 2009 *J Clin Virol* review cautioned that existing data "only address the treatment of symptomatic congenital CMV disease involving the CNS, so they should not be extended to other presentations" (https://pubmed.ncbi.nlm.nih.gov/19766534/).

### Maternal / prenatal pharmacotherapy

**Valaciclovir (oral, high-dose)** — NCIT suggested: *Valacyclovir*. Shahar-Nissan K et al., "Valaciclovir to prevent vertical transmission of cytomegalovirus after maternal primary infection during pregnancy," *Lancet* (randomized, double-blind, placebo-controlled; NCT02351102, https://clinicaltrials.gov/study/NCT02351102):
- Population: women with serologically confirmed periconceptional or first-trimester primary CMV infection.
- Endpoint: fetal CMV infection on amniocentesis at 22 weeks.
- Result: **fetal infection in 11% (valaciclovir) vs 30% (placebo); OR 0.29, 95% CI 0.09–0.90.**
- **Sample-size discrepancy across the sources I retrieved:** one reports 90 women randomized 1:1, another 100 randomized with 90 analyzable pregnancies. I did **not** retrieve the full Lancet article; verify n and the exact primary-outcome definition from the primary text before populating.
- Supporting observational data: an Italian study reported "valacyclovir treatment was significantly associated with a reduction of the diagnosis of congenital cytomegalovirus infection by the time of amniocentesis."
- **The 2024 ECCI consensus "names valaciclovir as a way to prevent vertical transmission"** (https://eprints.soton.ac.uk/489414/1/1-s2.0-S2666776224000589-main.pdf). I did not retrieve ECCI's exact dosing recommendation; **do not state a dose without fetching the full text.**

**CMV hyperimmune globulin (HIG) — NOT recommended.** Two randomized trials:
- Revello MG et al., *N Engl J Med* 2014 (**PMID 24693891**, https://pubmed.ncbi.nlm.nih.gov/24693891/; NCT00881517): phase 2, randomized, placebo-controlled, double-blind. Congenital infection **30% (18/61) HIG vs 44% (27/62) placebo; difference 14 points, 95% CI −3 to 31, P=0.13**. "The number of obstetrical adverse events was higher in the hyperimmune globulin group than in the placebo group" (13% vs 2%). Designed to test an earlier uncontrolled 2005 report claiming reduction of transmission "from 40% to 16%."
- Hughes BL et al., *N Engl J Med* 2021 (n=399; NICHD MFMU; https://pmc.ncbi.nlm.nih.gov/articles/PMC8363945): monthly HIG **100 mg/kg** vs placebo from <24 weeks' gestation until delivery; **stopped early for futility**. Primary composite (congenital CMV infection or fetal/neonatal death): **22.7% HIG (46/203) vs 19.4% placebo (37/191)** — no reduction. Death 4.9% vs 2.6% (not significant). More headaches and shaking chills during infusions with HIG. Authors noted the findings contradict earlier smaller positive studies (NICHD summary: https://www.nichd.nih.gov/newsroom/news/082421-maternal-antibody-treatment).
- 2-year follow-up (NEJM correspondence 2023): "CMV hyperimmune globulin did not improve 2-year hearing or developmental outcomes," and the authors concluded the results "do not support using maternal CMV hyperimmune globulin to improve outcomes in children of women with primary CMV infection in early pregnancy" (https://www.nichd.nih.gov/newsroom/news/112223-antibody-treatment-cytomegalovirus; https://pmc.ncbi.nlm.nih.gov/articles/PMC10683876).
- Consistent with Rawlinson 2017, which does not support "the routine use of cytomegalovirus immunoglobulin for prophylaxis or treatment of infected mothers" (PMID 28291720).

**This HIG evidence trajectory — positive uncontrolled study → equivocal phase 2 → definitively negative large RCT → negative 2-year follow-up — is a clean example of why the knowledge base should encode trial design, not just direction of effect.**

### Pharmacogenomics

No CPIC guideline or PharmGKB annotation for ganciclovir/valganciclovir/valaciclovir in cCMV was retrieved. **Not retrieved / likely not established.** Ganciclovir dosing is renally adjusted (pharmacokinetic, not pharmacogenomic).

### Advanced therapeutics

- **Gene therapy, CRISPR, cell therapy, CAR-T, RNA-based therapy (ASO/siRNA), checkpoint inhibitors:** **not applicable** — no human genetic lesion to correct. I retrieved no such trial for cCMV.
- **mRNA vaccine** — see §13 (prevention, not treatment).
- **Letermovir / maribavir:** licensed for CMV in transplant settings; I retrieved **no** evidence for use in cCMV in this session. **Do not populate as cCMV treatments.**
- **CMV-specific T-cell therapy:** used in transplant recipients; no cCMV evidence retrieved.

### Surgical and interventional

- **Cochlear implantation** and **hearing aids** for SNHL — standard of care, and the principal functional intervention. NCIT suggested: *Cochlear Implantation*, *Hearing Aid*. I did not retrieve a cCMV-specific cochlear-implant outcome study in this session; flag as clinical convention.
- No cCMV-specific obstetric surgical intervention. Termination of pregnancy is discussed in prenatal counselling after severe fetal brain findings; I retrieved no guideline text on this in-session.

### Supportive and rehabilitative

Early intervention services; speech-language therapy; auditory-verbal habilitation; physical and occupational therapy for cerebral palsy; antiepileptic management; ophthalmologic and low-vision support; nutritional support. Suggested NCIT: *Speech Therapy*, *Physical Therapy*, *Occupational Therapy*, *Rehabilitation Therapy*, *Supportive Care*. I did not retrieve cCMV-specific rehabilitation trial data; the justification is the documented disability profile rather than direct trial evidence.

### Treatment strategy / algorithm (synthesizing the above)

1. **Confirm diagnosis** by urine or saliva PCR within 2–3 weeks of birth (CHIMES, PMID 21631323).
2. **Stage** the infant: symptomatic with CNS involvement / symptomatic without CNS involvement / isolated SNHL / asymptomatic. Baseline audiology, ophthalmology, neuroimaging, CBC, LFTs.
3. **Treat symptomatic disease (especially with CNS involvement) starting within the first month of life**: oral valganciclovir 16 mg/kg BID for **6 months** (PMID 25738669); IV ganciclovir where oral is not feasible (*J Pediatr* 2003).
4. **Monitor on therapy** for neutropenia (grade 3/4 in ~21–27%, PMID 25738669); serial CBC; hepatic and renal monitoring.
5. **Do not initiate antiviral therapy after the first month solely for hearing loss** — randomized evidence is negative (NCT01649869). Treatment of isolated SNHL detected in the neonatal window, and of asymptomatic infection, remains **not established**.
6. **Serial audiology through early childhood** regardless of treatment, given 31% delayed-onset and 54% progressive SNHL (Dahle 2000 via review table).
7. **Habilitation**: amplification, cochlear implantation, early intervention.
8. **Prenatally identified primary maternal infection in periconception/first trimester**: consider valaciclovir (Shahar-Nissan, *Lancet*; endorsed by ECCI 2024). **Do not use HIG** (PMID 24693891; Hughes 2021).

**Combination therapy and genotype-guided/personalized dosing:** no evidence retrieved. **Not established.**

---

## 13. Prevention

### Primary prevention

**Behavioral/hygiene — the best-evidenced primary prevention currently available.** Revello 2015 (*EBioMedicine* 2;9:1205–1210, PMID 26501119): seroconversion **4/331 (1.2%) intervention vs 24/315 (7.6%) comparison, P<0.001**; 3 vs 8 congenitally infected newborns; **93% of women felt the hygiene recommendations were worth suggesting to all at-risk pregnant women**. Adler's accompanying editorial called it "a hopefully final and definitive report" and noted efficacy of hygienic precautions "> 75%" across reports. **Design limitation stated by the authors:** not fully randomized; the comparison group was women neither tested for nor informed about CMV; one intervention seroconversion was "most likely already infected at the time of enrolment." The authors proposed hygiene counselling as "a responsible and acceptable primary prevention strategy while a vaccine is unavailable."

Practical content: avoid sharing food, drinks, and utensils with young children; avoid kissing young children on the mouth; wash hands after diaper changes and handling saliva/toys.

**Vaccination — no licensed vaccine; the leading candidate failed phase 3.** Moderna's **mRNA-1647** announced topline phase 3 results on **22 October 2025**: efficacy against primary CMV infection in healthy women **ranged from 6% to 23% depending on case definition**, far below target, in a trial enrolling **~7,500 women aged 16–40**. Moderna **stopped further testing of the vaccine for CMV prevention**, continuing only a phase 2 study in bone-marrow-transplant patients (https://www.modernatx.com/media-center/all-media/blogs/phase-3-cmv-vaccine-readout-reflections; https://www.modernatx.com/media-center/all-media/blogs/ir-insights-cmv-program-update; https://biopharmadive.com/news/moderna-cytomegalovirus-vaccine-study-failure/803560). **Note:** the full dataset had not been released at announcement, so the 6–23% range is the only efficacy figure available; the primary peer-reviewed publication was not retrievable in this session. **This is a major, recent negative development that any current cCMV knowledge base entry must reflect.** NIAID has described a newer candidate that "generates stronger response in key immune cells than previous candidate" (https://www.niaid.nih.gov/node/20202) — early-stage.

**Maternal antiviral prophylaxis/treatment:** valaciclovir after documented periconceptional/first-trimester primary infection (Shahar-Nissan, *Lancet*) is best classified as **secondary** prevention of *fetal* infection — it requires that maternal infection already be detected.

### Secondary prevention (early detection)

- **Maternal serologic screening:** **not** supported universally by Rawlinson 2017 (PMID 28291720) — a position premised partly on the then-absence of effective maternal intervention. The valaciclovir trial and the 2024 ECCI consensus have shifted this calculus toward earlier maternal serologic diagnosis; **the ECCI document's precise screening recommendation was not retrieved and must be read directly** (DOI 10.1016/j.lanepe.2024.100892).
- **Universal newborn CMV screening:** recommended for consideration (PMID 28291720); implemented statewide in **Minnesota from February 2023**, first US state, DBS qPCR with opt-out; first year 60,115 screened, 184 (0.31%) positive, 11 (6.3%) with permanent hearing loss of whom 4 had passed the hearing screen, 15 (8.5%) treated (CDC MMWR 2024, https://www.cdc.gov/mmwr/volumes/73/wr/mm7332a2.htm). Minnesota also noted a disease-reporting mandate underway to improve case ascertainment. Specimen choice is the key design trade-off: saliva PCR has the best measured sensitivity (97–100%, PMID 21631323) but DBS integrates into existing newborn screening infrastructure at ~75% sensitivity.
- **Targeted screening of infants failing newborn hearing screening:** inadequate alone (4/11 Minnesota cases passed the hearing screen).
- **Prenatal amniocentesis** after documented maternal infection.

### Tertiary prevention

Serial audiologic surveillance through early childhood to catch delayed-onset/progressive SNHL (31%/54% per the Dahle-derived table); timely amplification/cochlear implantation; early-intervention enrollment; ophthalmologic surveillance; neurodevelopmental follow-up. Neonatal valganciclovir itself functions as tertiary prevention of hearing deterioration (PMID 25738669; *J Pediatr* 2003).

### Genetic screening and counseling

**Not applicable.** Carrier screening, preimplantation genetic diagnosis, and cascade genetic testing have **no role**. Genetic counseling is **not indicated** for recurrence-risk estimation; recurrence risk in a subsequent pregnancy depends on maternal serostatus and exposure, not genotype, and should be addressed through **infectious-disease and obstetric counseling** (hygiene, serostatus, exposure to toddlers). **This is a field where a template-driven knowledge base is at high risk of mis-annotation.**

### Public health interventions

Health education for pregnant women and childcare/health-care workers; awareness campaigns (cCMV awareness is documented as low, though I did not retrieve an awareness-survey source in-session); blood-product leukoreduction/CMV-safe products for at-risk neonates (transplant/neonatal practice; not retrieved in-session for cCMV specifically); addressing the structural drivers identified in Ssentongo 2021 (SES, HIV prevalence). No vector control or sanitation analogue applies — transmission is person-to-person via secretions.

### Prophylaxis

No licensed pre- or post-exposure prophylaxis for pregnant women. HIG is **not** recommended (PMID 24693891; Hughes 2021). Valaciclovir is the only pharmacologic agent with randomized evidence for reducing vertical transmission.

---

## 14. Other Species / Natural Disease

**Taxonomy.** HCMV (*Human betaherpesvirus 5*) is **strictly human-specific**. The authoritative statement retrieved: "CMVs are highly adapted to their specific species, precluding the evaluation of HCMV vaccines in animal models prior to clinical trials" (Schleiss, 2014 review, https://pmc.ncbi.nlm.nih.gov/articles/PMC3919633). Other species have their own species-specific cytomegaloviruses: murine CMV (MCMV), guinea pig CMV (GPCMV), rat CMV, porcine CMV, and rhesus CMV (RhCMV).

**Zoonotic potential: NONE.** HCMV is not zoonotic, and animal CMVs do not infect humans. **Cross-species susceptibility: none for HCMV.** This should be explicitly recorded as a negative, because the template's zoonosis fields would otherwise be left ambiguous.

**Breed (VBO):** **not applicable.** No breed predisposition; these are not heritable animal diseases but experimental or natural viral infections.

**Orthologous genes:** **not applicable** in the host-gene sense (no causal human gene). The meaningful cross-species comparison is **viral genome homology**: RhCMV's genome is approximately **97% identical to HCMV** across sequenced strains (Roark HK et al., 2020 review, https://pmc.ncbi.nlm.nih.gov/articles/PMC7057791). Host receptor orthologs relevant to entry mechanism are *NRP2* and *PDGFRA* (NCBI Gene IDs not retrieved in this session).

**Natural disease in other species.** Natural congenital CMV transmission occurs in rhesus macaques — RhCMV is described as "a natural pathogen of rhesus macaques" and "an emerging, highly relevant, accessible experimental model" (Roark 2020). Vertical transmission of MCMV was first demonstrated in **1979** (Frontiers in Virology mini-review 2023, https://www.frontiersin.org/journals/virology/articles/10.3389/fviro.2023.1106634/full). I retrieved **no OMIA entry** for cCMV in companion animals, and **no veterinary-economic significance**: cytomegalovirus congenital infection is not a recognized clinical problem in dogs, cats, or livestock (porcine CMV exists but I retrieved no evidence of congenital veterinary disease burden). **Veterinary relevance: minimal; research relevance: high.**

**Comparative pathology and evolutionary conservation.** Species-specific CMVs are strongly conserved in genome architecture, immune-evasion gene repertoire, and the strategy of lifelong latency, and they reproduce congenital transmission and CNS/inner-ear pathology to varying degrees. The critical shared criterion for model validity, per Roark 2020: "the animal model in question must be one in which vertical transmission of virus occurs to the fetus."

---

## 15. Model Organisms

### Guinea pig (GPCMV) — the principal small-animal congenital model

One retrieved review calls GPCMV in the guinea pig "the best small animal model of CMV transmission," because the guinea pig placenta is hemomonochorial (structurally more human-like) and GPCMV crosses it to infect the fetus. Primary use: **vaccine and antiviral testing**. A two-dose live attenuated GPCMV vaccine series protected against maternal viremia in this model (Frontiers in Virology 2023 mini-review, https://www.frontiersin.org/journals/virology/articles/10.3389/fviro.2023.1106634/full; Schleiss 2014, https://pmc.ncbi.nlm.nih.gov/articles/PMC3919633). Guinea pigs also permit study of **CMV-associated hearing loss**, which is why the model is prominent in cCMV research. *(The specific guinea-pig hearing-loss outcome literature was not successfully retrieved in this session — flag for follow-up.)*

### Mouse (MCMV)

- Vertical MCMV transmission demonstrated since 1979, but the Frontiers review notes that "unlike the guinea pig model, the murine CMV model has been limited" (the retrieved snippet is truncated before the stated reason — likely the mouse placenta's different structure and poor transplacental transmission efficiency, but **I did not retrieve that explanation and should not assert it**).
- Workaround widely used: **direct intracerebral/intraventricular MCMV inoculation of neonatal mice**, which recapitulates CNS disease. A murine model study links **ventriculomegaly and cortical atrophy to impaired progenitor proliferation and migration** (https://pmc.ncbi.nlm.nih.gov/articles/PMC8765053); a dedicated review covers "Murine Models of Central Nervous System Disease following Congenital Human Cytomegalovirus Infections" (*Pathogens* 2021;10(8):1062, https://mdpi.com/2076-0817/10/8/1062).
- **Single-cell resolution:** "Molecular features of congenital cytomegalovirus infection in neonatal mouse brain at single-cell resolution" identified **neural progenitors and macrophages as the most commonly infected cells** and showed **type II interferon** helps control cortical damage and calcification (**PMID 41250226**, https://pubmed.ncbi.nlm.nih.gov/41250226/).
- **Genetic model use:** *IE1*-deletion recombinant virus rescued the cortical progenitor proliferation deficit in fetal mouse brain, implicating viral IE1 interference with host DISC1–PML (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12424648/) — **preprint/early-access, not peer reviewed**. Note this is a *viral* genetic manipulation, not a host knockout. Host-gene knockouts in this field target immune pathways (e.g., interferon signaling) rather than disease-causing genes.

### Rhesus macaque (RhCMV) — the most translationally relevant model

Roark HK et al. 2020 (https://pmc.ncbi.nlm.nih.gov/articles/PMC7057791) describe RhCMV as a natural macaque pathogen and "an emerging, highly relevant, accessible experimental model," with a genome ~97% identical to HCMV. A 2017 *Current Opinion* review argues rhesus monkeys are "the most practical NHP model because they are accessible and closely parallel HCMV" (https://escholarship.org/content/qt342203zd/qt342203zd.pdf). Used for vaccine immunogenicity/efficacy against congenital transmission and for antibody-mediated protection studies. Limitations: cost, throughput, ethical review burden, and CD4-depletion protocols often required to achieve reliable vertical transmission *(the latter is standard in the field but was not confirmed in the sources I retrieved — flag)*.

### Other species

Schleiss 2014 covers **murine, porcine, rhesus macaque, rat, and guinea pig** CMV models, framed around utility for congenital-infection vaccine testing (https://pmc.ncbi.nlm.nih.gov/articles/PMC3919633).

### Cellular, in vitro, and organoid models

- **Human iPSC-derived brain organoids:** "Modeling Human Cytomegalovirus-Induced Microcephaly in Human iPSC-Derived Brain Organoids" (**PMID 33205055**, https://pubmed.ncbi.nlm.nih.gov/33205055/) — infected organoids show **reduced growth, impaired cortical layer formation, and abnormal calcium signaling**; the authors attribute microcephaly to progenitor infection. See also the *Cell Reports* 2020 study (https://www.med.upenn.edu/songlab/assets/user-content/documents/Cell%20Reports_Apr2020.pdf) reporting disrupted calcium regulation and cortical layering.
- **Primary human neural stem/progenitor cell cultures** — the cell type shown to be the dominant target in human fetal brain (https://pmc.ncbi.nlm.nih.gov/articles/PMC6793797).
- **Primary human trophoblast and placental explant models** — Pereira group work on FcRn transcytosis and cytotrophoblast infection (https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573); PDGFRα dependency in extravillous trophoblasts (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6978357/).
- **Human fibroblasts (incl. PDGFRA-knockout)** and **epithelial/endothelial cells** for entry mechanism (https://pmc.ncbi.nlm.nih.gov/articles/PMC6196492).

### Phenotype recapitulation and limitations

| Model | Recapitulates | Does not capture |
|---|---|---|
| Guinea pig / GPCMV | Transplacental transmission, fetal loss, hearing loss; vaccine/antiviral efficacy | Different virus; limited reagents/immunological toolkit |
| Mouse / MCMV (neonatal intracerebral) | CNS pathology: ventriculomegaly, cortical atrophy, calcification, progenitor infection; single-cell tropism | **Poor natural transplacental transmission**; route is non-physiologic; different virus |
| Rhesus / RhCMV | Natural congenital transmission; 97% genome identity; vaccine/antibody efficacy | Cost, throughput; usually needs immune manipulation for reliable transmission (flagged as unverified) |
| Human iPSC brain organoids | Microcephaly, impaired cortical layering, progenitor infection, Ca²⁺ dysregulation — with the **actual human virus** | No placenta, no immune system, no cochlea, no vasculature, limited maturation |
| Trophoblast/placental explants | Entry route, FcRn transcytosis, antibody modulation | No fetal outcome readout |

**The unavoidable structural limitation of this entire field, and the single most important caveat for the knowledge base:** because HCMV is strictly species-specific, **no animal model can test an HCMV vaccine or HCMV-directed antiviral directly** (Schleiss 2014). Every animal result is a cross-virus inference, and every human-virus result comes from a system lacking a placenta, an immune system, or a cochlea. This is a principal reason the vaccine field has advanced slowly and why the mRNA-1647 phase 3 failure was not predicted from preclinical data.

### Resources

Alliance of Genome Resources; MGI, IMPC, KOMP, IMSR (mouse); RGD (rat); Cellosaurus/ATCC (cell lines). I retrieved **no cCMV-specific model repository record** (no OMIA, MGI, or IMSR entry for this disease) in this session — expected, since the models are infection-based rather than genotype-based, and therefore are catalogued in the primary literature rather than in genotype-indexed model databases.

---

## Summary of evidence gaps (flagged for follow-up retrieval)

1. **Mortality / case fatality / life expectancy** — no figure retrieved; fetch PMID 17542052 full text.
2. **Quality of life** — no EQ-5D/SF-36/PROMIS or cCMV-specific instrument data retrieved.
3. **Chorioretinitis and ocular outcome frequencies** — Dollard 2007 explicitly notes visual-impairment data were lacking.
4. **Polymicrogyria / cortical malformation as a cCMV mechanism** — asserted clinically but **not confirmed by any source retrieved in this session**.
5. **Human cochlear pathology** of cCMV-related SNHL — mechanism is inferred.
6. **ECCI 2024 exact recommendations** (maternal screening criteria, valaciclovir dosing) — full text not retrieved; DOI 10.1016/j.lanepe.2024.100892.
7. **Dahle 2000 delayed-onset (31%) / progressive (54%) figures** — taken from a secondary review table, not the primary results section.
8. **Shahar-Nissan trial enrollment** — sources disagree (90 vs 100 randomized).
9. **mRNA-1647 phase 3 full dataset** — only a press-release efficacy range (6–23%) available.
10. **CONCERT randomized trial results** — could not confirm publication status; do not cite.
11. **Epigenomics, proteomics, metabolomics, lipidomics, spatial transcriptomics, CRISPR screens** — none retrieved for cCMV; likely genuinely absent.
12. **Ontology numeric IDs for GO, CL, UBERON, CHEBI, NCIT, LOINC, MeSH, ICD-11** — only HPO IDs were verified in-session (against ontology.jax.org). **Verify all others in the live ontologies before populating the knowledge base.**
13. **Sex ratio** — no source found; record as not established.

---

## Sources

- [Rawlinson et al. 2017, Lancet Infect Dis — PMID 28291720](https://pubmed.ncbi.nlm.nih.gov/28291720/)
- [Leruez-Ville et al. 2024, ECCI consensus, Lancet Reg Health Eur](https://eprints.soton.ac.uk/489414/1/1-s2.0-S2666776224000589-main.pdf) · [corrigendum](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11266519/)
- [Dollard, Grosse, Ross 2007 — PMID 17542052](https://www.qxmd.com/r/17542052)
- [Epidemiology meta-analysis 2007 — PMID 17579921](https://pubmed.ncbi.nlm.nih.gov/17579921/)
- [Ssentongo et al. 2021, JAMA Netw Open](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2783304) · [PMC8383138](https://pmc.ncbi.nlm.nih.gov/articles/PMC8383138)
- [Chatzakis et al. 2020 — PMC6963523](https://pmc.ncbi.nlm.nih.gov/articles/PMC6963523)
- [Fowler et al. 1992, NEJM — reference record](https://m.jci.org/references/scholar/32372/B3)
- [Hearing loss with pre-existing maternal immunity — PMID 16615962](https://pubmed.ncbi.nlm.nih.gov/16615962)
- [Boppana et al. 1992, Pediatr Infect Dis J — abstract record](https://mobile.jci.org/references/scholar/28590/B3) · [CDC cohort table](https://pmc.ncbi.nlm.nih.gov/articles/PMC5562509/table/T1)
- [Dahle et al. 2000, J Am Acad Audiol](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-0042-1748054.pdf) · [review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC8584481/table/jcm-10-05056-t001)
- [Sweden/UK long-term outcomes — PMID 23334811](https://pubmed.ncbi.nlm.nih.gov/23334811/)
- [Boppana et al. 2011, NEJM (CHIMES) — PMID 21631323](https://pmc.ncbi.nlm.nih.gov/articles/PMC3153859)
- [CDC MMWR 2024, Minnesota universal newborn cCMV screening](https://www.cdc.gov/mmwr/volumes/73/wr/mm7332a2.htm) · [MDH results](https://www.health.state.mn.us/people/newbornscreening/program/cmv/results.html) · [UMN DBS study 2025](https://med.umn.edu/news/new-study-finds-dried-blood-spot-test-reliably-detects-congenital-cmv-birth)
- [Kimberlin et al. 2015, NEJM valganciclovir — PMC4401811](https://pmc.ncbi.nlm.nih.gov/articles/PMC4401811) · [NCT00466817](https://clinicaltrials.gov/study/NCT00466817)
- [Kimberlin valganciclovir in cCMV with hearing loss — NCT01649869](https://clinicaltrials.gov/study/NCT01649869)
- [Dutch nonrandomized valganciclovir study, J Pediatr 2024](https://discovery.ucl.ac.uk/10187646/1/1-s2.0-S0022347624000374-main.pdf) · [J Clin Virol 2009 review](https://pubmed.ncbi.nlm.nih.gov/19766534/)
- [Shahar-Nissan valaciclovir trial — NCT02351102](https://clinicaltrials.gov/study/NCT02351102)
- [Revello et al. 2014, NEJM HIG — PMID 24693891](https://pubmed.ncbi.nlm.nih.gov/24693891/) · [NCT00881517](https://clinicaltrials.gov/study/NCT00881517)
- [Hughes et al. 2021, NEJM HIG — PMC8363945](https://pmc.ncbi.nlm.nih.gov/articles/PMC8363945) · [NICHD 2021](https://www.nichd.nih.gov/newsroom/news/082421-maternal-antibody-treatment) · [NICHD 2023 follow-up](https://www.nichd.nih.gov/newsroom/news/112223-antibody-treatment-cytomegalovirus) · [PMC10683876](https://pmc.ncbi.nlm.nih.gov/articles/PMC10683876)
- [Revello et al. 2015, EBioMedicine hygiene — PMID 26501119](https://pmc.ncbi.nlm.nih.gov/articles/PMC4588434) · [Adler editorial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4588411)
- [Moderna mRNA-1647 phase 3 readout](https://www.modernatx.com/media-center/all-media/blogs/phase-3-cmv-vaccine-readout-reflections) · [CMV program update](https://www.modernatx.com/media-center/all-media/blogs/ir-insights-cmv-program-update) · [BioPharma Dive](https://biopharmadive.com/news/moderna-cytomegalovirus-vaccine-study-failure/803560) · [NIAID new candidate](https://www.niaid.nih.gov/node/20202)
- [Maidji/Pereira placental transcytosis — PMC1606573](https://pmc.ncbi.nlm.nih.gov/articles/PMC1606573) · [decidua as reservoir — PMC296088](https://pmc.ncbi.nlm.nih.gov/articles/PMC296088)
- [Pentamer–NRP2 structure, Sci Adv 2022 — PMC8916728](https://pmc.ncbi.nlm.nih.gov/articles/PMC8916728) · [PDGFRα/trimer, PNAS 2018 — PMC6196492](https://pmc.ncbi.nlm.nih.gov/articles/PMC6196492) · [trophoblast PDGFRα — PMC6978357](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6978357/)
- [Neural progenitor pathogenesis review — PMC6793797](https://pmc.ncbi.nlm.nih.gov/articles/PMC6793797) · [brain organoid microcephaly — PMID 33205055](https://pubmed.ncbi.nlm.nih.gov/33205055/) · [Cell Reports 2020](https://www.med.upenn.edu/songlab/assets/user-content/documents/Cell%20Reports_Apr2020.pdf) · [single-cell neonatal mouse brain — PMID 41250226](https://pubmed.ncbi.nlm.nih.gov/41250226/) · [IE1–DISC1–PML preprint](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12424648/) · [murine CNS models, Pathogens 2021](https://mdpi.com/2076-0817/10/8/1062) · [MCMV ventriculomegaly model — PMC8765053](https://pmc.ncbi.nlm.nih.gov/articles/PMC8765053)
- [Schleiss 2014 animal models — PMC3919633](https://pmc.ncbi.nlm.nih.gov/articles/PMC3919633) · [Roark et al. 2020 — PMC7057791 / PMID 32134481](https://pmc.ncbi.nlm.nih.gov/articles/PMC7057791) · [Frontiers in Virology 2023 mini-review](https://www.frontiersin.org/journals/virology/articles/10.3389/fviro.2023.1106634/full) · [NHP model review 2017](https://escholarship.org/content/qt342203zd/qt342203zd.pdf)
- [Host genetics systematic review — PMC5048223](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5048223/) · [TLR2 2258 G>A — PMC5260049](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5260049/) · [TLR2 1350 T>C — PMC5207783](https://pmc.ncbi.nlm.nih.gov/articles/PMC5207783) · [neonatal viral load SNPs — PMC8330360](https://pmc.ncbi.nlm.nih.gov/articles/PMC8330360)
- [Prenatal prognostic markers — PMID 27063062](https://www.pubmed.gov/27063062/) · [fetal MRI/ENSO](https://iris.unibs.it/retrieve/c1336c74-17e6-4510-8e63-3f5f0f3cc1df/CMV%20MRI%20ENSO.pdf) · [J Perinat Med 2022](https://www.degruyterbrill.com/document/doi/10.1515/jpm-2022-0286/html) · [2024 fetal blood markers](https://pubmed.ncbi.nlm.nih.gov/38527603/)
- [GARD/MONDO/ORPHA record](https://rarediseases.info.nih.gov/assets/singles/1480.json) · [Orphanet-derived ORPHA:294 page](https://iegext02.helmholtz-munich.de/phenodis/disease/show/4045) · [CDC surveillance manual ch. 5.3 (ICD-10 P35.1)](https://www.cdc.gov/ncbddd/birthdefects/surveillancemanual/chapters/chapter-5/chapter5-3.html) · [ICD-10 P35.1](https://gesund.bund.de/en/icd-code-search/p35-1) · [German claims study using P35.1](https://doi.org/10.1371/journal.pone.0293869)
- HPO IDs verified via the HPO API (ontology.jax.org/api/hp/search) for all HP terms listed in §3 and §7.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 6 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 46 |
| On topic | 30 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28291720` *(abstract only)*: "[c]onsideration must be given to universal neonatal screening for cytomegalovirus to facilitate early detection and intervention"
  - closest text in source: "Consideration must be given to universal neonatal screening for cytomegalovirus to facilitate early detection and intervention for sensorineural hearing loss and developmental delay, where appropriate"
- `PMC:PMC6196492` *(abstract only)*: "is needed for entry of virions containing the trimer but not pentamer complex, point[ing] to an unidentified cell-surface receptor for the pentamer complex"
  - closest text in source: "In contrast to trimer-only virus, wild-type HCMV virions containing both trimeric and pentameric complexes entered PDGFRα knockout cells, reinforcing the view that fibroblasts contain a second, independent receptor for the pentameric complex"
- `PMC:PMC1606573` *(abstract only)*: "the placenta, but not the fetus, shows evidence of infection … placental involvement is important in its own right and precedes virus transmission to the fetus"
  - closest text in source: "The major viral cause of congenital disease, CMV infects the uterine-placental interface with varied outcomes depending on the strength of maternal humoral immunity and gestational age"
- `PMC:PMC6793797` *(abstract only)*: "HCMV-positive cells were mostly neural stem/progenitor and committed neuronal cells, and not mature neurons"
  - closest text in source: "Such abnormalities were also caused by suppression of the proliferation and differentiation of neural progenitor cells by CMV's gene products"
- `DOI:10.1515/jpm-2022-0286` *(abstract only)*: "fetal brain MRI can detect additional anomalies in a significant proportion of fetuses with congenital CMV infection and negative neurosonography"
  - closest text in source: "Methods In a multicenter study fetuses with congenital CMV infection diagnosed by PCR on amniotic fluid and normal prenatal imaging at the time of diagnosis were included"
- `PMID:19766534` *(abstract only)*: "only address the treatment of symptomatic congenital CMV disease involving the CNS, so they should not be extended to other presentations"
  - closest text in source: "Since existing data only address the treatment of symptomatic congenital CMV disease involving the CNS, these data cannot be extrapolated to neonates with other manifestations of CMV disease, including asymptomatic babies and symptomatic babies who do not have CNS involvement."

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC10683876`: "do not support using maternal CMV hyperimmune globulin to improve outcomes in children of women with primary CMV infection in early pregnancy"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 20 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 16 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0017409` (6 mentions) - the report calls it "MONDO"; MONDO calls it **fetal cytomegalovirus syndrome**
- `HP:0000407` (3 mentions) - the report calls it "+ onset modifier", "absent at birth and emerge later"; HP calls it **Sensorineural hearing impairment**
- `HP:0012424` (2 mentions) - the report calls it "Chorioretinitis", "Chorioretinal branch:** retinal infection **leads to** chorioretinitis"; HP calls it **Chorioretinitis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0007229` (2 mentions) - the report calls it "Intracerebral periventricular calcifications", "Inflammation/necrosis with dystrophic calcification leads to periventricular calcification"; HP calls it **Intracerebral periventricular calcifications**
- `HP:0002126` (1 mention) - the report calls it "Polymicrogyria / cortical malformation"; HP calls it **Polymicrogyria**
- `HP:0002908` (3 mentions) - the report calls it "Conjugated hyperbilirubinemia / cholestatic jaundice"; HP calls it **Conjugated hyperbilirubinemia**
- `HP:0002910` (3 mentions) - the report calls it "Elevated hepatic transaminases"; HP calls it **Elevated circulating hepatic transaminase concentration**, and lists "Elevated transaminases" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000407` - called "+ onset modifier", "absent at birth and emerge later"
- `HP:0007229` - called "Intracerebral periventricular calcifications", "Inflammation/necrosis with dystrophic calcification leads to periventricular calcification"
- `HP:0012424` - called "Chorioretinitis", "Chorioretinal branch:** retinal infection **leads to** chorioretinitis"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.