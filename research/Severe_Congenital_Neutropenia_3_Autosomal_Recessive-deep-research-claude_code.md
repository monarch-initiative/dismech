---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.072755'
end_time: '2026-12-30T17:07:28.360187'
duration_seconds: 744.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 3, Autosomal Recessive
  mondo_id: MONDO:0012548
  category: Mendelian
  causal_genes: HAX1
  omim_id: OMIM:610738
  synonyms: neutropenia, severe congenital 3, autosomal recessive; infantile agranulocytosis;
    severe congenital neutropenia type 3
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 33
  total_cost_usd: 3.100526844999999
  session_id: 1a10a821-de67-40b5-8f53-45d2172465aa
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 293
  retrieval_calls: 291
  assistant_text_blocks: 8
citation_count: 75
reference_validation:
  total_references: 63
  verified: 61
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.032
  quotes_checked: 7
  quotes_valid: 7
  quotes_not_checkable: 3
  relevance_assessed: 61
  on_topic: 51
  unresolved_references:
  - PMID:37193639
  - PMID:28681255
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 95
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 12
  confabulation_rate: 0.0
  labels_checked: 61
  labels_matching: 60
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: NCIT:C166153
    reported_labels:
    - label not looked up
    ontology_label: Severe Congenital Neutropenia Type 3, Autosomal Recessive
  not_configured: 5
  not_configured_terms:
  - OMIM:610738
  - ORPHA:99749
  - DOID:0112133
  - MGI:1346319
  - RGD:727960
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 3, Autosomal Recessive
- **MONDO ID:** MONDO:0012548 (if available)
- **Causal gene(s):** HAX1
- **OMIM:** OMIM:610738
- **Synonyms:** neutropenia, severe congenital 3, autosomal recessive; infantile agranulocytosis; severe congenital neutropenia type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 3, Autosomal Recessive** covering all of the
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

Direct shell network access needs an approval I can't get here, so I'll use the web-fetch stand-in, which this environment provides for reading pages.

The PubMed sweep is still running. I'm fetching the mechanism, model, cohort and treatment literature in parallel.

Next, the full texts and remaining gaps: the registry cohort, epidemiology, guidelines, neurology, and mouse models.

## Result: 96 of 141 PMIDs read; 45 not retrieved

The eSearch returned `count` 141 for `HAX1 AND neutropenia`. I read 8 of the 12 efetch batches, which covered 96 PMIDs. Quotes below are verbatim from the raw efetch text. The source is non-preapproved, so I kept each quote to 125 characters or fewer and used fragments rather than full key sentences.

**Failed batches (45 PMIDs):**
- **Batch 1 (HTTP 500, permanent):** 42817075, 42244541, 42178347, 42086536, 41613507, 41141324, 41037715, 40691563, 40418265, 40270454, 39980410, 39644357
- **Batch 4 (HTTP 429 with Retry-After, retried once, 429 again):** 32623377, 32577841, 32327498, 31788408, 31732620, 31321910, 30775052, 30698159, 30598852, 30473482, 30346863, 30171085
- **Batch 9 (HTTP 500, permanent):** 20693776, 20445326, 20402072, 20220065, 20182745, 20177699, 20165869, 20128427, 20065084, 20008220, 19928538, 19811314
- **Batch 12 (HTTP 429, retry returned HTTP 500):** 18055975, 18043240, 17989524, 17917547, 17601325, 17587155, 17537008, 17360796, 17187068

The 500 errors are server-side, so resending those URLs would likely fail the same way.

**Fallback:** The PubMed search page (`pubmed.ncbi.nlm.nih.gov/?term=HAX1+neutropenia&size=100`) loaded with HTTP 200 and shows 141 results. Only the first part was verbatim; the rest was a model-extracted summary. It gives titles but no abstracts. I did not fetch the roughly 45 individual PubMed pages. The most important ones to retry are 42086536, 39980410, 40691563, 31321910, 17187068, 18055975, 20182745, and 30598852.

## A. Papers focused on HAX1 deficiency / SCN3 (abstract retrieved)

Titles are shortened with "…" where long.

1. **38286463**, Meng X, *Blood Adv*, 2024, "Impact of different genetic mutations on granulocyte development and G-CSF responsiveness in congenital neutropenia."
   - "Our analysis led to the identification of 11 novel mutations in ELANE and 1 each in HAX1, CXCR4, and G6PC3 genes."
   - "SCN1 uniquely impeded neutrophil development, whereas SCN3, CyN, WHIM, and SBDS also affected eosinophils and basophils."
2. **37193639**, Pogozhykh D, *Br J Haematol*, 2023, "HAX1-related congenital neutropenia: Long-term observation in paediatric and adult patients…"
   - "The cohort includes 56 paediatric (<18 years) and 16 adult patients."
   - "including severe secondary manifestations, e.g., high incidence of secondary ovarian insufficiency."
3. **37454914**, Trębińska-Stryjewska A, *Biochim Biophys Acta Mol Cell Res*, 2023, "HAX1: A versatile, intrinsically disordered regulatory protein." (review)
   - "its deficiency leads to neutropenia and its overexpression is associated with cancer."
4. **36168923**, Olofsen PA, *Br J Haematol*, 2023, "Truncated CSF3 receptors induce pro-inflammatory responses in severe congenital neutropenia." (HAX1-SCN iPSC plus ELANE-SCN)
   - "do not show increased proliferation but display elevated levels of inflammatory signalling"
5. **36230905**, Balcerak A, *Cells*, 2022, "The RNA-Binding Landscape of HAX1 Protein Indicates Its Involvement in Translation and Ribosome Assembly."
   - "Mutations in the HAX1 gene cause severe congenital neutropenia through mechanisms that are poorly understood."
6. **35822684**, Arab F, *Iran J Allergy Asthma Immunol*, 2022, "The Clinical and Molecular Assessment of Iranian Families with Severe Congenital Neutropenia…"
   - "We found that two out of six families had mutations in ELANE and HAX1 genes."
   - "HAX1 (c.130_131 insA)"
7. **35499078**, Fan Y, *J Clin Invest*, 2022, "HAX1-dependent control of mitochondrial proteostasis governs neutrophil granulocyte differentiation."
   - "congenital neutropenia in patients with HAX1 deficiency as well as bi- and monoallelic mutations in CLPB"
   - "Cellular defects in HAX1-/- cells can be functionally reconstituted by HSP27."
8. **35379774**, Dong Q, *Cell Death Dis*, 2022, "Anti-apoptotic HAX-1 suppresses cell apoptosis by promoting c-Abl kinase-involved ROS clearance."
   - "HAX-1 (Q190X), a loss-of-function mutant responsible for SCN, fails to bind with and activate c-Abl"
9. **34140661**, Wortmann SB, *Genet Med*, 2021, "Neutropenia and intellectual disability are hallmarks of biallelic and de novo CLPB deficiency." (CLPB; HAX1 as proposed mediator)
   - "neutropenia presumably mediated via HAX1."
10. **33633030**, Tayal A, *J Pediatr Hematol Oncol*, 2022, "A Novel Homozygous HAX1 Mutation in a Child With Cyclic Neutropenia: A Case Report and Review."
    - "detected by next-generation sequencing in an 8-year-old male child"
    - "The patient extends the clinical variability associated with HAX1 variants"
11. **33560082**, Goktas S, *J Pediatr Hematol Oncol*, 2022, "A Novel Intronic Mutation Reduces HAX1 Level and is Associated With Severe Congenital Neutropenia."
    - "a novel homozygous acceptor splice site mutation in intron 3 of HAX1 (c.505-1G>C)"
    - "The Western blot studies showed a complete absence of HAX1 protein."
12. **33381479**, Lyu B, *Front Pediatr*, 2020, "Kostmann Syndrome With Neurological Abnormalities: A Case Report and Literature Review."
    - "He was homozygous for the exon 3 c.430dupG mutation of the HAX1 gene NM-006118."
    - "HAX1 gene mutations affecting both isoforms A and B are associated with additional neurological symptoms."
13. **30040071**, Olcay L, *Turk J Haematol*, 2018, "Both Granulocytic and Non-Granulocytic Blood Cells Are Affected in Patients with Severe Congenital Neutropenia…"
    - "The patients had HAX1 (n=6), ELANE (n=2), G6PC3 (n=2), and unidentified (n=5) mutations."
14. **29296734**, Pittermann E, *Blood Adv*, 2017, "Gene correction of HAX1 reversed Kostmann disease phenotype in patient-specific induced pluripotent stem cells."
    - "Biallelic mutations in HCLS1 associated protein X-1 (HAX1) are frequently detected in affected individuals"
    - "patient-derived HAX1W44X -iPSCs recapitulate the Kostmann disease phenotype in vitro"
15. **28681255**, Cekic S, *J Clin Immunol*, 2017, "Delayed Puberty and Gonadal Failure in Patients with HAX1 Mutation."
    - "All female patients were diagnosed with primary ovarian insufficiency (POI) based on amenorrhea and elevated gonadotropins."
16. **28169428**, Karapınar TH, *Br J Haematol*, 2017, "HAX1 mutation positive children presenting with haemophagocytic lymphohistiocytosis."
    - "There were homozygous HAX1 mutations detected in all patients."
    - "This is the first case series of patients with CN caused by HAX1 mutation who presented with HLH."
17. **27943080**, Klein C, *J Clin Immunol*, 2017, "Kostmann's Disease and HCLS1-Associated Protein X-1 (HAX1)." (review)
    - "This review is focused on the SCN variant caused by mutations in HCLS1 Associated Protein X-1 (HAX1)"
18. **26994629**, Aydogmus C, *Asian Pac J Allergy Immunol*, 2016, "HAX-1 deficiency: Characteristics of five cases including an asymptomatic patient."
    - "All of our patients had a HAX1 mutation, and are still alive and none of them has shown malignant transformation yet."
    - "The mean age of diagnosis was 25.8 months (range 2 months-5 years)."
19. **24482108**, Roques G, *Pediatr Blood Cancer*, 2014, "Neurological findings and genetic alterations in patients with Kostmann syndrome and HAX1 mutations."
    - "SCN with HAX1 mutations, is a rare sub type of congenital neutropenia"
    - "A novel large homozygous deletion of the HAX1 gene (exons 2-5) was found in one pedigree"
20. **24341138**, Patiroglu T, *Genet Couns*, 2013, "Severe congenital neutropenia in two siblings related to HAX1 mutation without neurodevelopmental disorders."
    - "Genetic analysis revealed a homozygous mutation in exon 2 c.130-131insA; p.W44X in the HAX1 gene."
21. **23975175**, Morishima T, *Haematologica*, 2014, "Genetic correction of HAX1 in induced pluripotent stem cells from a patient with severe congenital neutropenia…"
    - "showed arrest at the myeloid progenitor stage and apoptotic predisposition"
    - "reversed disease-related abnormal granulopoiesis"
22. **23454784**, Alizadeh Z, *Iran J Allergy Asthma Immunol*, 2013, "Different pattern of gene mutations in Iranian patients with severe congenital neutropenia (including 2 new mutations)."
    - "The results showed different mutations including 4 ELANE mutations, 11 HAX1 mutations and 2 G6PC3 mutations."
23. **23050867**, Carlsson G, *Acta Paediatr*, 2013, "Ovarian failure in HAX1-deficient patients: is there a gender-specific difference in pubertal development…?"
    - "All three patients harbour the same p.Glu190X mutation in the HAX1 gene."
    - "female patients with Kostmann disease display primary gonadal insufficiency."
24. **23001182**, Skokowa J, *Nat Med*, 2012, "Interactions among HCLS1, HAX1 and LEF-1 proteins are essential for G-CSF-triggered granulopoiesis."
    - "lead to profound defects in G-CSF-triggered phosphorylation of HCLS1"
25. **22624626**, Carlsson G, *Br J Haematol*, 2012, "Incidence of severe congenital neutropenia in Sweden and risk of evolution to myelodysplastic syndrome/leukaemia."
    - "Nine (43%) had ELANE mutations, four (19%) HAX1 mutations"
    - "Twenty-one patients were diagnosed as SCN or probable SCN, corresponding to 1·0 per 100,000 live births."
26. **22333123**, Xue SL, *Zhonghua Nei Ke Za Zhi*, 2011, "[Genetic diagnosis of a patient with non-syndromic variants of congenital neutropenia]."
    - "two frame-shift mutations (c. 430-1insG and c. 655-9del5bp)"
27. **21391832**, Simmen T, *Expert Opin Ther Targets*, 2011, "Hax-1: a regulator of calcium signaling and apoptosis progression with multiple roles in human disease." (review)
    - "is an inhibitor of apoptosis, which has been implicated in severe congenital neutropenia (SCN)"
28. **21302289**, Yap SV, *J Cell Physiol*, 2011, "HAX-1: a family of apoptotic regulators in health and disease." (review)
    - "highlighting its direct involvement in the development of congenital neutropenia and neural abnormalities, when absent"
29. **21219176**, Klein C, *Annu Rev Immunol*, 2011, "Genetic defects in severe congenital neutropenia: emerging insights into life and death of human neutrophil granulocytes." (review)
    - "Deficiency of the mitochondrial proteins HAX1 and AK2 cause premature apoptosis of myeloid progenitor cells"
30. **21206270**, Boztug K, *Curr Opin Pediatr*, 2011, "Genetic etiologies of severe congenital neutropenia." (review)
    - "Biallelic mutations in the antiapoptotic gene HAX1 were identified in patients with autosomal recessive SCN."
31. **21108402**, Boztug K, *Am J Med Genet A*, 2010, "HAX1 mutations causing severe congenital neuropenia and neurological disease lead to cerebral microstructural abnormalities…" (sic, "neuropenia" in the record)
    - "mutations affecting isoform A but not B lead to SCN without neurological aberrations"
    - "This study provides first in vivo evidence of aberrant neuroimaging findings associated with HAX1 deficiency in SCN patients."
32. **21072829**, Carlsson G, *Pediatr Blood Cancer*, 2011, "Hematopoietic stem cell transplantation in severe congenital neutropenia."
    - "Three patients harbored ELANE mutations, three HAX1 mutations, and in one patient no causative mutation was identified."
33. **21044107**, Antonio AG, *Spec Care Dentist*, 2010, "The importance of dental care for a child with severe congenital neutropenia: a case report."
    - "She had Kostmann syndrome, which is associated with recessive mutation of the HAX-1 gene."
34. **19524642**, Fadeel B, *Biochim Biophys Acta*, 2009, "HAX-1: a multifunctional protein with emerging roles in human disease." (review)
    - "homozygous mutations in the HAX1 gene are associated with autosomal recessive forms of severe congenital neutropenia"
35. **19499579**, Carlsson G, *Pediatr Blood Cancer*, 2009, "Compound heterozygous HAX1 mutations in a Swedish patient with severe congenital neutropenia and no neurodevelopmental abnormalities."
    - "a nonsense mutation (c.568C > T, p.Glu190X) and a frame-shift mutation (c.91delG, p.Glu31LysfsX54)"
    - "has shown no signs of neurodevelopmental abnormalities"
36. **19120359**, Zeidler C, *Br J Haematol*, 2009, "Clinical implications of ELA2-, HAX1-, and G-CSF-receptor (CSF3R) mutations in severe congenital neutropenia." (review)
    - "with HAX1 mutations in the majority of these patients"
37. **19123440**, Fahimzad A, *J Investig Allergol Clin Immunol*, 2008, "Necrosis of nasal cartilage due to mucormycosis in a patient with severe congenital neutropenia due to HAX1 deficiency."
    - "Molecular studies revealed a homozygous germline HAX1 mutation."
38. **19057199**, Ward AC, *Curr Opin Hematol*, 2009, "Genetic and molecular diagnosis of severe congenital neutropenia." (review)
    - "Genetic lesions in HAX1 have also been identified in the original Kostmann pedigree"
39. **19036076**, Smith BN, *Br J Haematol*, 2009, "Homozygous HAX1 mutations in severe congenital neutropenia patients with sporadic disease: a novel mutation in two unrelated British kindreds."
    - "four kindreds (4%) had three different HAX1 mutations, two of them novel."
    - "The low incidence of HAX1 mutations in our study suggests that the frequency may vary between racial groups"
40. **18611981**, Ishikawa N, *J Med Genet*, 2008, "Neurodevelopmental abnormalities associated with severe congenital neutropenia due to the R86X mutation in the HAX1 gene."
    - "We found five patients with HAX1 deficiency and 11 patients with mutations in the ELA2 gene."
    - "All patients with HAX1 deficiency had experienced developmental delay."
41. **18513342**, Carlsson G, *J Intern Med*, 2008, "Central nervous system involvement in severe congenital neutropenia: neurological and neuropsychological abnormalities associated with specific HAX1 mutations."
    - "All the three patients with Q190X mutations who were alive and available for evaluation developed neurological disease"
    - "three of four patients who reached 10 years developed epilepsy"
42. **18337561**, Germeshausen M, *Blood*, 2008, "Novel HAX1 mutations in patients with severe congenital neutropenia reveal isoform-dependent genotype-phenotype associations."
    - "By screening 88 patients with CN, we identified 6 additional patients with HAX1 mutations carrying 4 novel mutations."
    - "Mutations affecting transcript variant 1 only were associated with CN (23 of 23 patients)"
43. **18330843**, Rezaei N, *Neuropediatrics*, 2007, "Association of HAX1 deficiency with neurological disorder."
    - "caused by a homozygous mutation (R86X) in the antiapoptotic molecule HAX1"

## B. HAX1-negative, or HAX1 only as a comparator

- **38600884**, Yeshareem L, *Eur J Haematol*, 2024: "…characterized by a high prevalence of G6PC3 variants and an absence of HAX1 mutations."
- **37993852**, Komvilaisak P, *BMC Pediatr*, 2023: "ELANE gene mutation was found in only four patients (6.7%)"; "the rest (56 patients) showed no mutations in the HAX1 and GFI1 genes."
- **36223592**, Linder MI, *Blood*, 2023 (SRP19/SRPRA): "patients with variants in the SRP genes, HAX1, and ELANE" (HAX1 as a comparator group).
- **33560392**, Olofsen PA, *Blood Adv*, 2021 (ELANE focus): "patients with SCN that have mutations in ELANE (n = 2) or HAX1 (n = 1)".
- **29564582**, Cipe FE, *J Clin Immunol*, 2018 (CECR1/ADA2): "No mutations in other known neutropenia genes such as ELA, G6PC3, HAX1…" (HAX1 excluded).
- **25284454**, Lebel A, *Pediatr Blood Cancer*, 2015 (Israeli SCN cohort): "No patients had mutations in HAX1 or WAS." and "HAX1 mutations, reported mainly in Sweden and Iran, were absent."
- **23114152**, Qiao M, *Zhongguo Shi Yan Xue Ye Xue Za Zhi*, 2012: "sequencing results revealed no mutation occurred in ELA2, GFI1, HAX1 and WASp"
- **21796505**, Ye Y, *J Clin Immunol*, 2011 (periodontitis): "ELANE mutations correlated with more severe periodontal status than the HAX1 or unknown mutations in patients with SCN."
- **19775295**, Xia J, *Br J Haematol*, 2009: "no mutations of HAX1 were detected"
- **19620402**, Skokowa J, *Blood*, 2009: "markedly reduced in patients with CN harboring mutations in either ELA2 or HAX-1 genes"
- **19398129**, Valera ET, *Leuk Res*, 2009 (ALL after SCN): "Molecular analyses for SCN causing mutations (ELA-2, HAX-1 and G6PC3)" were negative.
- **18594157**, Rezaei N, *Int Arch Allergy Immunol*, 2008 (CD40LD mimicking SCN): "However, no mutations were found in the ELA2 and HAX1 genes."
- **18278570**, Tesfa D, *Med Oncol*, 2008 (rituximab-related neutropenia): "none carried mutations in HAX1"

## C. HAX1 mentioned mainly in background, mechanism, or general reviews

Abstract retrieved, but HAX1 deficiency is not the main subject. No quotes given.

- 38589208 (Parisi X, 2024, review), 38270563 (Baker MJ, 2024, CLPB–HAX1 cell study), 38049194 (Oyarbide U, 2024, review), 28593997 (Skokowa J, 2017, review), 28137643 (Sun Y, 2017, MLF1/HOP, Hax1-/- mice), 26637693 (Touw IP, 2015, review), 25597510 (Wortmann SB, 2015, CLPB), 27335634 (Cavnar P, 2015, HAX1 antibody validation), 24192702 (Glaubach T, 2014, review), 24145314 (Hauck F, 2013, review), 23351989 (Skokowa J, 2013, review), 22827267 (Li B, 2012, Hax-1 degradation; "Hax-1 is a short-lived protein"), 22053285 (Vandenberghe P, 2011, review), 21518791 (Cavnar PJ, 2011, Hax1 and RhoA in PLB-985 cells), 21052952 (Dale DC, 2011, chapter), 19782549 (Boztug K, 2009, review), 19440858 (Klein C, 2010, review), 19327585 (Welte K, 2009, review), 18334177 (Donadieu J, 2008, French review)

## D. Abstract not in the fetched record (title only)

- **34102700**, Kandemir T, *Klin Padiatr*, 2021, "Severe congenital neutropenia with mastoidectomy: A case report of HAX1." (PubMed search page: "No abstract available.")
- **26319127**, Bartocci A, *Acta Neurol Belg*, 2016, "Epilepsy in Kostmann syndrome: report of a case and review of the literature."
- **22102707**, Xue SL, *Haematologica*, 2012, "A novel compound heterozygous HAX1 mutation in a Chinese patient with severe congenital neutropenia and chronic myelomonocytic leukemia transformation…"
- **21344642**, Kurnikova M, *Am J Med Genet A*, 2011, "Alu-mediated recombination in the HAX1 gene as the molecular basis of severe congenital neutropenia."
- **19796188**, Faiyaz-Ul-Haque M, *Clin Genet*, 2009, "A novel missense mutation in the HAX1 gene in severe congenital neutropenia patients (Kostmann disease)."
- **18354489**, Yetgin S, *Leukemia*, 2008, "Transformation of severe congenital neutropenia to early acute lymphoblastic leukemia in a patient with HAX1 mutation…"
- **25297787**, Watanabe K, *Rinsho Ketsueki*, 2014 (Japanese title), relevance unclear.

## Excluded

Papers where HAX-1 appears only in a non-neutropenia context or not at all: 34101878 and 34075619 (Meng L, cyclophosphamide leukopenia), 30028820 (CSF3R), 24352879 (SLPI), 21618407 (ELA-2), 21891829 (G6PC3), 18483861 (carboplatin cardiotoxicity), 23351987 (no HAX1 in abstract), 23206890 (ELANE vs autoimmune neutropenia), 19118300 (no abstract).

## Titles seen for failed PMIDs (abstracts not retrieved)

Titles from the PubMed search page. Entries marked (S) come from the model-extracted summary part, so check them before relying on them.

- 42086536, Wakula M, *Cell Death Dis*, 2026: "Granulocyte differentiation arrest in HAX1-deficient cells…" (HAX1 deficiency; high priority)
- 42244541, Fahie MAV, bioRxiv preprint, 2026: "HAX1 drives assembly and activation of the mitochondrial intermembrane space chaperone CLPB."
- 40691563, Yue H, *Cell Commun Signal*, 2025: "HAX1 inhibits apoptosis and promotes maturation of neutrophils."
- 39980410, Kızılay DÖ, *Pediatr Blood Cancer*, 2025: "A Little Known but Very Common Phenotype in Patients With Severe Congenital Neutropenia Due to HAX1 Deficiency: Premature Ovarian Insufficiency." (high priority)
- 31321910, Yılmaz Karapınar D, *Pediatr Blood Cancer*, 2019: "Homozygous c.130-131 ins A (pW44X) mutation in the HAX1 gene as the most common cause of congenital neutropenia in Turkey…" Verbatim snippet: "The most frequently observed mutation was HAX1 mutation (n = 78, 36.1%)."
- 30598852, Tran TT, *Case Rep Pediatr*, 2018: "Novel HAX1 Gene Mutation in a Vietnamese Boy with Severe Congenital Neutropenia."
- 32327498, Doll L, *Haematologica*, 2021: "A zebrafish model for HAX1-associated congenital neutropenia."
- 20182745, Faiyaz-Ul-Haque M, *Eur J Pediatr*, 2010: "A novel HAX1 gene mutation in severe congenital neutropenia (SCN) associated with neurological manifestations."
- 20402072, Eghbali A, *Turk J Pediatr*, 2010 (S): "HAX1 mutation in an infant with severe congenital neutropenia."
- 20128427, Mamishi S, *J Investig Allergol Clin Immunol*, 2009 (S): "Severe congenital neutropenia in 2 siblings of consanguineous parents. The role of HAX1 deficiency."
- 18055975, Matsubara K, *Haematologica*, 2007 (S): "Severe developmental delay and epilepsy in a Japanese patient with severe congenital neutropenia due to HAX1 deficiency."
- 17187068, Klein C, *Nat Genet*, 2007: "HAX1 deficiency causes autosomal recessive severe congenital neutropenia (Kostmann disease)." (foundational paper)
- 30698159 (S), 30346863 (S), 20220065 (S), 32577841 (S), 40418265 (review), 41141324 (review), 42178347 (S; "bone mineral density in patients with severe congenital neutropenia")

One last round covers the remaining key abstracts, the publisher copies of the reviews, and the guidelines.

Institutional repository copies of the registry paper and guidelines exist, so I'm reading those.

The PDFs were saved locally, so I can read them directly.

# Severe Congenital Neutropenia 3, Autosomal Recessive (HAX1 deficiency; Kostmann disease): Research Report

**Scope.** This report covers MONDO:0012548 (Kostmann syndrome) / OMIM:610738, caused by biallelic variants in **HAX1**, HGNC:16915 (HAX1). It does not cover ELANE-related SCN1 or other numbered SCN types. "Kostmann syndrome" is sometimes used loosely for ELANE neutropenia, which a 2011 review calls inappropriate ([Donadieu 2011, PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)).

**Evidence labels and limits**
- Labels used: **[H]** human clinical, **[M]** model organism, **[V]** in vitro, **[R]** review, guideline or database.
- Most primary papers were read as abstracts. The 2025 European treatment guideline was read in full. Pages 2–17 of the 28-page 2011 Orphanet review were read.
- I could not open the full text of the key 72-patient registry paper (PMID 37193639), GeneReviews, OMIM, Orphanet, or the 2023 European diagnostic guideline. Items known only from search excerpts are marked **[excerpt]** and need checking.
- Quotation marks indicate short extracts from abstracts or from the full texts read.

---

## 1. Disease Information

**Overview.** SCN3 is an autosomal recessive bone marrow failure disorder. It features severe neutropenia, recurrent bacterial infection, and marrow myeloid arrest with increased promyelocytes. Mondo defines it by an absolute neutrophil count (ANC) below 500/mm³ ([Mondo via OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012548)). Some genotypes add developmental delay and epilepsy. Ovarian insufficiency and progression to myelodysplasia or leukaemia are major later problems.

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0012548 (Kostmann syndrome) |
| OMIM phenotype / gene | 610738 / 605998 |
| Orphanet | ORPHA:99749 |
| MeSH | C537592 |
| ICD-11 foundation | 421553273 |
| UMLS / MedGen | C5235141 / 1713491 |
| DOID / GARD | DOID:0112133 / 0000302 |
| NCIT | NCIT:C166153 (label not looked up) |
| SNOMED CT | 770942003 |
| ICD-10 | Not retrieved |

Sources: [Mondo](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012548), [MedGen](https://ncbi.nlm.nih.gov/medgen/1713491), [HGNC](https://rest.genenames.org/fetch/symbol/HAX1).

**Synonyms:** SCN3; Kostmann disease or syndrome; infantile agranulocytosis; infantile genetic agranulocytosis; severe congenital neutropenia type 3; neutropenia, severe congenital 3, autosomal recessive.

**Data origin.** The information comes from aggregated resources, registries, case series and case reports. No EHR-derived data were found.

---

## 2. Etiology

**Primary cause [H].** Germline biallelic HAX1 variants. The discovery study states: "we identified a recurrent homozygous germline mutation in HAX1 in three pedigrees." It found 19 further affected individuals, including three from the original Kostmann pedigree ([Klein 2007, PMID 17187068](https://pubmed.ncbi.nlm.nih.gov/17187068/)).

**Genetic risk factors**
- Parental consanguinity and founder ancestry (Section 9).
- Possible digenic inheritance. Four patients carried variants in two of ELANE, G6PC3 and HAX1 ([Germeshausen 2010, PMID 20220065](https://pubmed.ncbi.nlm.nih.gov/20220065/)).

**Environmental risk factors.** None are known to cause the disease. Microbial exposure drives the complications.

**Protective factors.** No protective alleles or environmental factors were found.

**Gene–environment interaction.** No formal studies were found. Three interactions are plausible:
- Infection exposure with neutropenia.
- G-CSF dose and duration with leukaemia risk (Section 11).
- Chemotherapy with gum barrier damage. HAX1 knockout plus cisplatin increased permeability to bacterial products in a gingival model ([Tanigaki 2025, PMID 40881345](https://pubmed.ncbi.nlm.nih.gov/40881345/)) [V].

---

## 3. Phenotypes

Denominators are small and overlap between reports. The "HPO n/N" values come from [HPO annotations for OMIM:610738](https://ontology.jax.org/api/network/annotation/OMIM:610738).

| Phenotype | HPO term | Frequency and characteristics |
|---|---|---|
| Severe neutropenia | HP:0001875 (Decreased total neutrophil count); HP:0025826 (Severely decreased neutrophil count) | 6/6 and 2/2 (HPO). Congenital, persistent |
| Myeloid arrest | HP:0410253 (Myeloid maturation arrest) | Characteristic; arrest around the promyelocyte stage |
| Recurrent bacterial infection | HP:0002718 (Recurrent bacterial infections) | 6/6 (HPO); episodic, potentially fatal |
| Monocytosis | HP:0012311 (Increased total monocyte count) | Described as a main feature, with reactive eosinophilia ([PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)) |
| Gum and periodontal disease | HP:0000230 (Gingivitis); HP:0000704 (Periodontitis) | All but one (transplanted) of 6 patients in one study ([PMID 12387964](https://pubmed.ncbi.nlm.nih.gov/12387964/)) |
| Mouth ulcers | HP:0000155 (Oral ulcer) | Seen in an index case ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)) |
| Lung abscess | HP:0025044 (Lung abscess) | Case-level (same report) |
| Sepsis | HP:0100806 (Sepsis) | Case-level fatal sepsis at age 6 (same report) |
| Global developmental delay | HP:0001263 (Global developmental delay) | 3/8 (HPO); strongly genotype-dependent |
| Intellectual disability | HP:0001249 (Intellectual disability) | 2/2 in one family (HPO) |
| Seizures | HP:0001250 (Seizure) | 2/8 (HPO); 3 of 4 Q190X patients reaching age 10 |
| Clumsiness | HP:0002312 (Clumsiness) | 2/2 in one family |
| Impaired vibration sense | HP:0002495 (Impaired vibratory sensation) | 1/2 in one family |
| Hearing loss | HP:0000407 (Sensorineural hearing impairment); HP:0000405 (Conductive hearing impairment) | 2/2 and 1/2 in one family |
| Ovarian insufficiency | HP:0008209 (Premature ovarian insufficiency) | 12/13 (92.3%) of pubertal females |
| Delayed puberty | HP:0000823 (Delayed puberty) | Reported in females |
| Short stature | HP:0004322 (Short stature) | 3/8 in one series |
| Low bone density | HP:0000938 (Osteopenia) | 39.5% of a mixed SCN cohort (60.5% HAX1) |
| Myelodysplasia | HP:0002863 (Myelodysplasia) | 1/6 (HPO); see Section 11 |
| Acute myeloid leukaemia | HP:0004808 (Acute myeloid leukemia) | See Section 11 |
| Acute lymphoblastic leukaemia | HP:0006721 (Acute lymphoblastic leukemia) | 1/6 (HPO); rare |
| Haemophagocytosis / HLH | HP:0012156 (Hemophagocytosis) | 4 HLH episodes in 3 children |

**Infections.** Across congenital neutropenias, the most frequent sites are skin and mucosa, the ENT region and lungs. Oral disease is almost always present after age two in profound central neutropenia. Typical organisms are staphylococci, streptococci, enterococci, pneumococci, *Pseudomonas aeruginosa* and Gram-negative bacilli. Most fungal infections involve *Candida* or *Aspergillus* ([PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)) [R]. Nasal mucormycosis has been reported in HAX1 deficiency ([PMID 19123440](https://pubmed.ncbi.nlm.nih.gov/19123440/)) [H].

**Neurological disease [H]**
- **Sweden (Q190X):** all three evaluable living patients "developed neurological disease", and "three of four patients who reached 10 years developed epilepsy" ([PMID 18513342](https://pubmed.ncbi.nlm.nih.gov/18513342/)).
- **Japan (R86X):** "All patients with HAX1 deficiency had experienced developmental delay" (5/5). Three had seizures, and none of the ELANE patients were affected ([PMID 18611981](https://pubmed.ncbi.nlm.nih.gov/18611981/)).
- **Severe end:** one R86X patient had a developmental quotient of 21–26 at age 7 ([PMID 18055975](https://pubmed.ncbi.nlm.nih.gov/18055975/)).
- **Literature review:** 7 of 13 published neurological cases had seizures by my count of the paper's table. The paper's text totals are internally inconsistent ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)).

**Endocrine disease [H].** In 45 patients from seven Turkish centres, FSH was raised in 10/11 (90.9%) prepubertal and 12/13 (92.3%) pubertal females. All females had low AMH, and males were unaffected ([Kızılay 2025, PMID 39980410](https://pubmed.ncbi.nlm.nih.gov/39980410/)). An earlier series found ovarian insufficiency in all 7 females ([PMID 28681255](https://pubmed.ncbi.nlm.nih.gov/28681255/)). It also occurs with Q190X ([PMID 23050867](https://pubmed.ncbi.nlm.nih.gov/23050867/)). The current HPO annotation set for this disease lacks this phenotype, so it is worth adding.

**Bone [H].** Low bone density was found in 30/76 (39.5%) SCN patients, with no HAX1–ELANE difference (p = 0.60) ([PMID 42178347](https://pubmed.ncbi.nlm.nih.gov/42178347/)).

**Mild presentations [H].** An asymptomatic patient ([PMID 26994629](https://pubmed.ncbi.nlm.nih.gov/26994629/)) and a child with a cyclic pattern ([PMID 33633030](https://pubmed.ncbi.nlm.nih.gov/33633030/)) are described.

**Quality of life [R].** No HAX1-specific instrument data were found. For SCN overall, patients on G-CSF report better perceived health and activity despite the burden of injections. The guideline notes that HAX1 neutropenia may need psychological support or rehabilitation for developmental delay ([Fioredda 2025, PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)).

---

## 4. Genetic / Molecular Information

**Gene.** HAX1, HGNC:16915 (HAX1); NCBI Gene 10456; 1q21.3; Ensembl ENSG00000143575; UniProt O00165; MANE transcript NM_006118.4 ([HGNC](https://rest.genenames.org/fetch/symbol/HAX1)). The canonical protein has 279 amino acids ([UniProt](https://rest.uniprot.org/uniprotkb/O00165.txt)).

**Key variants (NM_006118.4)**

| Variant | Type | Transcripts affected | ClinVar | Allele frequency shown in ClinVar |
|---|---|---|---|---|
| c.130_131insA, p.Trp44Ter | Nonsense | Isoform A only | Pathogenic (VCV000004651) | gnomAD exomes ~0.00000 |
| c.568C>T, p.Gln190Ter | Nonsense | A and B | Pathogenic (VCV000004650) | gnomAD exomes 0.00002–0.00004 |
| c.256C>T, p.Arg86Ter | Nonsense | A and B | **Conflicting** (VCV000004654) | gnomAD exomes 0.00002 |
| c.430dup, p.Val144fs | Frameshift | A and B | Pathogenic (VCV000578906) | None shown |
| c.91del, p.Glu31fs | Frameshift | Not established here | Pathogenic/Likely pathogenic (VCV000419887) | gnomAD exomes 0.00019–0.00051 |
| c.505-1G>C | Splice | Protein absent | Pathogenic (VCV002907291) | None shown |

Sources: [ClinVar HAX1 search](https://www.ncbi.nlm.nih.gov/clinvar/?term=HAX1%5Bgene%5D); isoform assignments from [PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/); absent protein from [PMID 33560082](https://pubmed.ncbi.nlm.nih.gov/33560082/).

**Curation cautions**
- p.Arg86Ter is classified "conflicting" in ClinVar despite repeated reports in affected patients. Review the individual submissions before using the label.
- Some Swedish papers write "p.Glu190X". ClinVar's name for c.568C>T is p.Gln190Ter.
- Turkish reports describe p.Trp44* as both c.130_131insA and c.132G>A.

**Variant spectrum.** I retrieved 77 single-gene ClinVar records, of which 67 are pathogenic or likely pathogenic. By my reading all 67 are truncating, splice-site or deletion alleles. This conflicts with an old [MedlinePlus page (2010)](https://medlineplus.gov/genetics/gene/hax1/) stating that most mutations change single amino acids. Missense variants are uncommon: UniProt lists L130R and F141L (mild form), with V172I as likely benign. Large deletions occur, including exons 2–5 ([PMID 24482108](https://pubmed.ncbi.nlm.nih.gov/24482108/)) and exons 4–7 ([PMID 21108402](https://pubmed.ncbi.nlm.nih.gov/21108402/)).

**Origin and consequence.** Disease variants are germline and act by loss of function. Acquired CSF3R and RUNX1 mutations are somatic events in leukaemic progression.

**Genotype–phenotype relationship**
- **Original rule [H]:** "Mutations affecting transcript variant 1 only were associated with CN (23 of 23 patients)". Variants hitting both transcripts gave neutropenia plus neurological symptoms in 6 of 6. Transcript variant 2 is markedly expressed in brain ([PMID 18337561](https://pubmed.ncbi.nlm.nih.gov/18337561/)).
- **Exceptions [H]:** a compound heterozygote with c.568C>T and c.91del "has shown no signs of neurodevelopmental abnormalities" ([PMID 19499579](https://pubmed.ncbi.nlm.nih.gov/19499579/)). The 72-patient registry study found "clinical overlaps between all genotypes" ([PMID 37193639](https://pubmed.ncbi.nlm.nih.gov/37193639/)).
- **Conclusion:** treat the isoform rule as a strong tendency, not a certainty.

**Modifier genes.** None are validated in humans. In Hax1-knockout mice, deleting Mlf1 reversed lymphopenia, eased neurodegeneration and roughly doubled lifespan ([PMID 28137643](https://pubmed.ncbi.nlm.nih.gov/28137643/)) [M].

**Epigenetic information and chromosomal abnormalities.** No HAX1-specific epigenetic data were found, and no constitutional chromosomal abnormality is typical. In SCN generally, monosomy 7, trisomy 8 and trisomy 21 are high-risk acquired changes ([PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)).

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** no causal role was found. Oral hygiene affects gum disease outcomes ([PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)).
- **Infectious agents:** not causal. They produce the main complications (organisms in Section 3).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic HAX1 loss-of-function variants** lead to absent or truncated HAX1 protein. *Demonstrated* for c.505-1G>C, where protein is completely absent ([PMID 33560082](https://pubmed.ncbi.nlm.nih.gov/33560082/)).
2. **HAX1 loss** disrupts the mitochondrial chaperone partnership with CLPB and disturbs mitochondrial protein balance. *Demonstrated in cells* ([PMID 35499078](https://pubmed.ncbi.nlm.nih.gov/35499078/)).
3. **Disturbed protein balance** results in reduced PRKD2 and phosphorylated HSP27. *Demonstrated in cells*; HSP27 restores function.
4. **Mitochondrial dysfunction** leads to loss of inner membrane potential. *Demonstrated in patient cells* ([PMID 17187068](https://pubmed.ncbi.nlm.nih.gov/17187068/)). The link from step 3 to step 4 is partly *inferred*.
5. **Membrane potential loss** triggers cytochrome c release and caspase-9-type apoptosis. *Demonstrated* in Kostmann-kindred progenitors and in mouse and HL-60 models.
   - **Branch 5a, signalling:** HAX1 loss also impairs G-CSF-triggered HCLS1 phosphorylation, which reduces LEF-1. Lower LEF-1 reduces C/EBPα and granulocytic differentiation. *Demonstrated* ([PMID 23001182](https://pubmed.ncbi.nlm.nih.gov/23001182/), [PMID 17063141](https://pubmed.ncbi.nlm.nih.gov/17063141/)).
   - **Branch 5b, metabolism:** HAX1 loss impairs lipid-droplet autophagy and fatty acid uptake, contributing to differentiation arrest. *Demonstrated in a cell line only* ([PMID 42086536](https://pubmed.ncbi.nlm.nih.gov/42086536/)).
6. **Progenitor death and blocked maturation** cause marrow arrest at the promyelocyte–myelocyte stage, resulting in severe neutropenia.
7. **Severe neutropenia** leads to recurrent bacterial infection. LL-37 deficiency and possibly a gum barrier defect contribute to periodontitis (*associative or inferred*).
   - **Branch 7a, brain:** loss of the brain-expressed isoform is *inferred* to cause neuronal apoptosis, then developmental delay and epilepsy. It is supported by knockout mice and genotype data.
   - **Branch 7b, ovary:** HAX1 loss results in primary ovarian insufficiency. The association is *demonstrated*; the mechanism is unknown.
   - **Branch 7c, leukaemia:** chronic marrow stress and G-CSF exposure are *inferred* to favour clones with acquired CSF3R and then RUNX1 mutations, leading to MDS or AML.

### Supporting detail

**CLPB–HAX1 axis (the main recent advance)**
- **2022 [V]:** "CLPB and HAX1 control the balance of mitochondrial protein synthesis and persistence", and "Cellular defects in HAX1-/- cells can be functionally reconstituted by HSP27" ([Fan 2022, PMID 35499078](https://pubmed.ncbi.nlm.nih.gov/35499078/)).
- **CLPB keeps HAX1 soluble [V]:** cells lacking CLPB (Skd3) show reduced solubility of mitochondrial proteins including HAX1 ([PMID 32573439](https://pubmed.ncbi.nlm.nih.gov/32573439/)). CLPB loss in mouse myeloid cells increases insoluble HAX1 aggregates ([PMID 39644357](https://pubmed.ncbi.nlm.nih.gov/39644357/)).
- **Shared disease biology [H]:** CLPB variants also cause neutropenia with intellectual disability ([PMID 34140661](https://pubmed.ncbi.nlm.nih.gov/34140661/)).
- **2024 [V]:** CLPB, HAX1, HTRA2 and the SPY protease complex interact at the intermembrane space ([PMID 38270563](https://pubmed.ncbi.nlm.nih.gov/38270563/)). MIA40 acts as a holdase that prevents HAX1 aggregation ([PMID 39564806](https://pubmed.ncbi.nlm.nih.gov/39564806/)).
- **2026 preprint [V], not peer reviewed:** "HAX1 is a direct stimulatory cofactor of CLPB" ([bioRxiv](https://doi.org/10.64898/2026.05.24.727526)).

**Apoptosis**
- **[H]** Kostmann-kindred marrow had low Bcl-2 and cytochrome c release in progenitors. G-CSF "restored Bcl-2 expression and improved survival of myeloid progenitor cells" ([PMID 14764541](https://pubmed.ncbi.nlm.nih.gov/14764541/)).
- **[V]** The disease mutant "HAX-1 (Q190X) … fails to bind with and activate c-Abl", impairing clearance of reactive oxygen species ([PMID 35379774](https://pubmed.ncbi.nlm.nih.gov/35379774/)).

**Contested point: HTRA2 and PARL.** One study proposed that HAX1 presents HTRA2 to PARL for activation ([PMID 18288109](https://pubmed.ncbi.nlm.nih.gov/18288109/)) [M]. Another concluded that HAX1 and PARL sit in different compartments and "their interaction in vitro is an artifact" ([PMID 19680265](https://pubmed.ncbi.nlm.nih.gov/19680265/)) [V]. The latter also argues HAX1 is not a Bcl-2 family member. Do not record this step as settled.

**G-CSF response bypass [H/V].** G-CSF raises NAMPT and NAD⁺, activating a sirtuin-1 pathway that supports granulopoiesis ([PMID 19182797](https://pubmed.ncbi.nlm.nih.gov/19182797/)). This may help explain why patients respond to G-CSF despite the LEF-1 defect (*inferred*).

**Other functions [V].** HAX1 depletion lowers RhoA activity and impairs neutrophil detachment and directed migration ([PMID 21518791](https://pubmed.ncbi.nlm.nih.gov/21518791/)). HAX1 also binds RNA, with links to translation and ribosome assembly ([PMID 36230905](https://pubmed.ncbi.nlm.nih.gov/36230905/)).

**Molecular profiling**
- **Proteomics:** SILAC data underpin the CLPB/HAX1 model above.
- **Transcriptomics:** RNA-seq in myeloid Hax1-knockout mice implicated TLR2-mediated PU.1 signalling ([PMID 40691563](https://pubmed.ncbi.nlm.nih.gov/40691563/)).
- **Single-cell, spatial, metabolomic and lipidomic patient datasets:** none found.

**Suggested terms**
- **Biological process:** GO:0030223 (neutrophil differentiation); GO:0030851 (granulocyte differentiation); GO:0097193 (intrinsic apoptotic signaling pathway); GO:0001836 (release of cytochrome c from mitochondria); GO:0051881 (regulation of mitochondrial membrane potential); GO:0141164 (mitochondrial protein quality control); GO:0032543 (mitochondrial translation); GO:0061724 (lipophagy).
- **Cell types:** CL:0000836 (promyelocyte); CL:0000775 (neutrophil); CL:0000557 (granulocyte monocyte progenitor cell); CL:0000049 (common myeloid progenitor); CL:0000540 (neuron); CL:0000236 (B cell).
- **Chemicals:** CHEBI:15846 (NAD(+)); CHEBI:17154 (nicotinamide).
- **Genes:** HGNC:30664 (CLPB); HGNC:4844 (HCLS1); HGNC:6551 (LEF1); HGNC:5246 (HSPB1); HGNC:17293 (PRKD2); HGNC:14348 (HTRA2); HGNC:18253 (PARL); HGNC:990 (BCL2); HGNC:30092 (NAMPT); HGNC:2439 (CSF3R); HGNC:10471 (RUNX1).

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organ | UBERON:0002371 (bone marrow); UBERON:0000178 (blood) |
| Genotype-dependent | UBERON:0000955 (brain) |
| Females | UBERON:0000992 (ovary) |
| Infection sites | UBERON:0001828 (gingiva); UBERON:0000167 (oral cavity); UBERON:0002048 (lung); UBERON:0002097 (skin of body) |
| Cells | Myeloid progenitors, promyelocytes, neutrophils, neurons (CL terms in Section 6) |
| Subcellular | GO:0005758 (mitochondrial intermembrane space); GO:0005743 (mitochondrial inner membrane); GO:0005759 (mitochondrial matrix); GO:0005811 (lipid droplet) |

- **Brain imaging [H]:** quantitative MRI showed generalised changes in cerebral proton density in two siblings, and changes in an R86X patient ([PMID 21108402](https://pubmed.ncbi.nlm.nih.gov/21108402/)).
- **Lateralization:** no lateralised pattern was reported. Marrow disease is systemic.

---

## 8. Temporal Development

- **Onset:** congenital. HPO records infantile onset in 5/6 and childhood onset in 1/6. In five Turkish patients, mean age at diagnosis was 25.8 months (range 2 months to 5 years) ([PMID 26994629](https://pubmed.ncbi.nlm.nih.gov/26994629/)).
- **Course:** chronic and lifelong neutropenia with episodic infections. No spontaneous remission was found in the sources.
- **Neurology:** delay appears in early childhood. Seizures may come later; the index case in one review was diagnosed at age 6 ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)).
- **Later phases:** ovarian failure becomes evident from puberty, but raised FSH precedes it. Leukaemia risk accumulates over years.
- **Critical windows:** infancy, for infection control. The prepubertal years, for ovarian assessment, are my inference from the FSH data.
- **Staging:** no formal staging system was found.

---

## 9. Inheritance and Population

**Inheritance.** Autosomal recessive. Most reported patients are homozygous: 68 of 72 in the registry, with 3 compound heterozygous and 1 digenic ([PMID 37193639](https://pubmed.ncbi.nlm.nih.gov/37193639/)). Penetrance has not been formally measured. It appears high for neutropenia, with variable expressivity. Anticipation and germline mosaicism were not reported.

**Epidemiology**

| Measure | Value | Source |
|---|---|---|
| SCN, all genes, Sweden | 1.0 per 100,000 live births | [PMID 22624626](https://pubmed.ncbi.nlm.nih.gov/22624626/) |
| SCN, all genes | ~1 in 200,000 | [MedlinePlus](https://medlineplus.gov/genetics/condition/severe-congenital-neutropenia/) |
| Congenital neutropenia, France | ~6.2 per million | [PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/) |
| HAX1-specific prevalence | Not available; "not precisely known" | Same review |

Multiplying the Swedish figures (4 of 21 cases HAX1) suggests about 0.2 HAX1 cases per 100,000 births there. This is my estimate from very small numbers and should not be generalised.

**HAX1 share of SCN varies widely**

| Population | HAX1 share |
|---|---|
| Turkey | 78/216 (36.1%), the most common cause ([PMID 31321910](https://pubmed.ncbi.nlm.nih.gov/31321910/)) |
| Sweden | 4/21 (19%) ([PMID 22624626](https://pubmed.ncbi.nlm.nih.gov/22624626/)) |
| Iran | 11 HAX1, 4 ELANE and 2 G6PC3 mutations ([PMID 23454784](https://pubmed.ncbi.nlm.nih.gov/23454784/)) |
| UK-based series | 4/109 kindreds (4%) ([PMID 19036076](https://pubmed.ncbi.nlm.nih.gov/19036076/)) |
| France | 5/759 (0.7%) ([PMID 24482108](https://pubmed.ncbi.nlm.nih.gov/24482108/)) |
| Israel | None ([PMID 25284454](https://pubmed.ncbi.nlm.nih.gov/25284454/)) |
| 162-patient cohort | None detected in the subset tested ([PMID 19775295](https://pubmed.ncbi.nlm.nih.gov/19775295/)) |

**Founder and regional variants.** p.Trp44Ter predominates in Turkey (42/45, 93.3%, in one series, [PMID 39980410](https://pubmed.ncbi.nlm.nih.gov/39980410/)). p.Gln190Ter occurs in the northern Swedish Kostmann kindred, and p.Arg86Ter recurs in Japan. p.Glu31LysfsX54 is a possible British founder allele, based on a shared haplotype.

**Consanguinity.** Central to the disease. One excerpt gives confirmed consanguinity in 57 of 72 registry patients (79.2%) **[excerpt]**.

**Sex and age.** The registry had 39 males and 33 females, with median age 10.4 years (range 1.0–40.8) **[excerpt]**. It included 56 paediatric and 16 adult patients.

**Carrier frequency.** No overall estimate was retrieved.

---

## 10. Diagnostics

**Laboratory and marrow**
- **Blood count:** severe neutropenia is ANC below 0.5 × 10⁹/L, and chronic means longer than 3 months. Ideally, confirm with repeated counts over about 6 weeks when not urgent ([PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)).
- **Marrow aspirate:** NCIT:C15644 (Bone Marrow Aspiration), with cytogenetics. It shows promyelocyte-stage arrest, often with eosinophilia and monocytosis, and excludes leukaemia.
- **Additional tests:** antineutrophil antibodies, immunoglobulins, lymphocyte subsets and pancreatic markers.

**HAX1-specific assessments.** These are suggested from the evidence above, not taken from a guideline:
- Developmental and neurological review, with EEG if seizures are suspected.
- FSH and AMH in females.
- Bone density and hearing tests.

**Biomarkers.** No validated HAX1-specific circulating biomarker exists. LL-37 is absent from patient plasma and saliva in Kostmann disease ([PMID 12387964](https://pubmed.ncbi.nlm.nih.gov/12387964/)), but this is a research finding.

**Genetic testing: NCIT:C15709 (Genetic Testing)**
- **Panel or exome sequencing** is the sensible first step, because SCN types overlap clinically.
- **Targeted testing** for the family or founder variant is reasonable in high-prevalence groups.
- **Copy-number analysis** should be included, since exon-level deletions occur. A single sequencing-negative allele does not exclude disease.
- **Karyotype or FISH** is for acquired marrow clones, not constitutional diagnosis.
- **Mitochondrial DNA and repeat expansion testing** are not indicated. RNA studies can help with splice variants.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| MONDO:0042490 (neutropenia, severe congenital, 1, autosomal dominant) | ELANE; dominant; no recurrent extra-haematopoietic disease |
| MONDO:0008090 (cyclic neutropenia) | Periodic counts, about every 21 days |
| MONDO:0012930 (autosomal recessive severe congenital neutropenia due to G6PC3 deficiency) | Prominent veins, cardiac and urogenital defects |
| MONDO:0009833 (Shwachman-Diamond syndrome) | Exocrine pancreatic insufficiency; no maturation arrest |
| MONDO:0009288 (glycogen storage disease Ib) | Hypoglycaemia, liver glycogen overload |
| MONDO:0014561 (3-methylglutaconic aciduria, type VIIB) | CLPB; cataracts, movement disorder, brain atrophy |
| MONDO:0010543 (Barth syndrome) | Cardiomyopathy; X-linked |
| Autoimmune neutropenia of infancy | Antineutrophil antibodies, usually benign and self-limited |

**HLH overlap.** Persistent neutropenia after HLH treatment should prompt HAX1 testing ([PMID 28169428](https://pubmed.ncbi.nlm.nih.gov/28169428/)).

**Screening.** Cascade testing of siblings is appropriate and is essential before using a sibling as stem cell donor. No routine newborn screening programme for SCN3 was identified.

---

## 11. Outcome / Prognosis

**Survival [H]**
- **Before antibiotics and G-CSF:** 11 of the 14 patients first described died before age 1 ([PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)).
- **Modern Turkish registry (all SCN genes):** overall survival at age 15 was 96.8% (CI 94.4–99.1%). Two patients died of infection and five developed MDS/AML ([PMID 31321910](https://pubmed.ncbi.nlm.nih.gov/31321910/)).
- **HAX1-specific life expectancy:** not available.

**Leukaemia risk [H]**

| Cohort | Finding |
|---|---|
| HAX1 registry (n = 72) | 12 needed transplant, 8 for leukaemia ([PMID 37193639](https://pubmed.ncbi.nlm.nih.gov/37193639/)); MDS/AML in 8 (11%) **[excerpt]** |
| Sweden, all SCN (n = 21) | 4 (19%) developed MDS/leukaemia; cumulative incidence 31% ([PMID 22624626](https://pubmed.ncbi.nlm.nih.gov/22624626/)) |
| International, all SCN (n = 374), 2006 | At 10 years: 21% MDS/AML and 8% sepsis death ([PMID 16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/)) |
| International, all SCN (n = 374), 2010 | Annual MDS/AML risk plateaued at 2.3% after 10 years ([PMID 20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/)) |

The 2006 analysis reported a rising hazard, reaching 8.0% per year after 12 years. The 2010 report found a plateau, so the later figure is preferable.

Lymphoid leukaemia has also been reported, including an infant with a HAX1 mutation and no G-CSF exposure ([PMID 18354489](https://pubmed.ncbi.nlm.nih.gov/18354489/)). G-CSF is therefore not a necessary condition for transformation.

**Prognostic factors**
- **G-CSF requirement:** 15-year MDS/leukaemia incidence was 34% in patients needing more than 8 µg/kg/day and 15% in those needing less (all SCN; [PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)).
- **Somatic mutations:** among 31 patients with leukaemia or MDS, 64.5% had RUNX1 mutations, and 80.5% of those also had CSF3R mutations ([PMID 24523240](https://pubmed.ncbi.nlm.nih.gov/24523240/)).
- **Genotype:** variants affecting both isoforms raise neurological risk.

**Morbidity.** Main burdens are infection, tooth loss, epilepsy and intellectual disability, infertility risk in women, and low bone density. One patient at age 19 had no voluntary spontaneous movement but could smile and communicate ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)).

---

## 12. Treatment

**G-CSF (first line): NCIT:C1474 (Filgrastim); CHEBI:749461 (filgrastim); CHEBI:754020 (lenograstim)**

European consensus for severe congenital neutropenia, not HAX1-specific ([PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)):
- Start at 5 µg/kg/day.
- Aim for ANC of at least 1.0 × 10⁹/L, using the lowest effective dose.
- Up to 90% of patients respond.
- NCIT:C1854 (Pegfilgrastim) may be considered when adherence is poor.
- Side effects include bone pain, rash, osteopenia, splenomegaly and occasional vasculitis.

**HAX1 response**
- In the 72-patient registry, "All patients were initially treated with G-CSF with a sufficient increase in absolute neutrophil counts" ([PMID 37193639](https://pubmed.ncbi.nlm.nih.gov/37193639/)). Median dose was 3.59 µg/kg/day (range 0.24–21.29) **[excerpt]**.
- A smaller 2024 comparison instead described poor G-CSF response in both SCN1 and SCN3 ([PMID 38286463](https://pubmed.ncbi.nlm.nih.gov/38286463/)). The registry evidence is larger.
- Neurological problems persist despite blood count recovery ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)).

**Stem cell transplant: NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation)**

It is the only current cure for the blood disease. Strong indications in the 2025 guideline are:
- MDS or acute leukaemia, or marrow dysplasia with high-risk cytogenetics or combined somatic mutations.
- Intrinsically high-risk genotypes. The examples given are GATA2, certain ELANE variants and TP53 clones in Shwachman-Diamond syndrome. HAX1 is not listed.
- No response at more than 20 µg/kg/day, poor response at 10–20 µg/kg/day, or poor infection control.
- CSF3R mutations alone are **not** an indication.

Outcomes:
- 136 transplanted SCN patients had 82% three-year survival and 17% transplant-related mortality ([PMID 26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/)).
- Outcomes were better under age 10 and after 2000.
- Transplant is not expected to correct brain disease. One patient's neurological symptoms worsened after transplant at age 3 ([PMID 33381479](https://pubmed.ncbi.nlm.nih.gov/33381479/)). An EBMT-group review says neurological impairment "should be taken into account when considering alloHSCT" ([Bakhtiar 2019](https://www.frontiersin.org/journals/pediatrics/articles/10.3389/fped.2019.00436/full)).

**Supportive care**
- **Fever or infection:** prompt broad-spectrum antibiotics, NCIT:C15620 (Antibiotic Therapy). Initial empirical options are piperacillin–tazobactam or cefepime.
- **Dental:** NCIT:C203584 (Dental Care), with frequent periodontal review.
- **Neurological:** NCIT:C264 (Anticonvulsant Agent) for epilepsy, plus rehabilitation. No HAX1-specific drug trials were found.
- **Endocrine:** hormone management for ovarian insufficiency is a reasonable referral, but no HAX1-specific treatment data were found.
- **Not recommended:** corticosteroids, or granulocyte transfusions outside trials.

**Experimental**

| Approach | Status |
|---|---|
| HAX1 gene correction, NCIT:C15238 (Gene Therapy) | Laboratory only. CRISPR correction rescued neutrophil differentiation in W44X iPSCs ([PMID 29296734](https://pubmed.ncbi.nlm.nih.gov/29296734/)). Lentiviral ([PMID 23975175](https://pubmed.ncbi.nlm.nih.gov/23975175/)) and retroviral ([PMID 30698159](https://pubmed.ncbi.nlm.nih.gov/30698159/)) gene addition also improved granulopoiesis |
| NCIT:C126660 (Mavorixafor) | Phase 3 4WARD trial, NCT06056297, listed as recruiting ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT06056297)). It enrols congenital, idiopathic and autoimmune neutropenia from age 12; data expected 2028 **[excerpt]** ([OncLive, Nov 2026](https://www.onclive.com/view/4ward-trial-aims-to-build-the-case-for-mavorixafor-in-primary-chronic-neutropenia)) |
| High-dose nicotinamide | May reduce G-CSF dose and infections in SCN, per the 2025 guideline |
| Empagliflozin | For G6PC3 and GSD-Ib neutropenia; no rationale found for HAX1 |

No HAX1-specific interventional trial appeared among the 31 studies returned for severe congenital neutropenia. No HAX1 pharmacogenomic guidance, RNA therapy, immunotherapy or surgical treatment was found.

---

## 13. Prevention

**Primary prevention.** The disease itself is preventable only through reproductive options.
- NCIT:C15240 (Genetic Counseling): carrier parents have a 25% recurrence risk per pregnancy.
- Antenatal diagnosis "may be offered" for HAX1 after family study ([PMID 21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)). Preimplantation testing is possible in principle when variants are known; no HAX1-specific reports were found.
- Carrier testing is most useful in known families and consanguineous or founder populations.

**Secondary prevention.** Early blood count in infants with severe infection or an affected sibling. Yearly marrow examination is recommended in SCN to detect transformation ([PMID 28593997](https://pubmed.ncbi.nlm.nih.gov/28593997/)).

**Tertiary prevention**
- **Vaccination:** routine inactivated and live vaccines are advised once T-, B- and NK-cell deficiency is excluded. Annual-type influenza and COVID-19 vaccines are also advised, and vaccination of close contacts should be considered (100% consensus, [PMID 40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)).
- **Antibiotic prophylaxis: guidance has changed.** The 2011 review favoured daily NCIT:C909 (Trimethoprim-Sulfamethoxazole). The 2025 consensus suggests avoiding routine prophylaxis (87% agreement), with individual exceptions for recurrent infection. Primary antifungal prophylaxis is not recommended.
- **Fertility:** early ovarian assessment and fertility counselling follow logically from the 2025 ovarian data. No guideline on this was found.

**Public health and environmental interventions.** Not applicable beyond general infection control.

---

## 14. Other Species / Natural Disease

- **Natural disease:** OMIA returned no phenotype records for HAX1 ([OMIA](https://omia.org/results/?gene_symbol=HAX1&search_type=advanced)). No affected breeds were identified.
- **Orthologs** ([Alliance](https://alliancegenome.org/api/gene/HGNC:16915/orthologs?limit=50)):
  - NCBITaxon:10090 (Mus musculus): Hax1, MGI:1346319, NCBI Gene 23897
  - Rat: Hax1, RGD:727960
  - NCBITaxon:7955 (Danio rerio): hax1, ZDB-GENE-040718-26
  - *Xenopus laevis*: hax1.L; *Xenopus tropicalis*: hax1
  - *Drosophila melanogaster*: CG4230
- **Comparative biology:** the neutrophil role is conserved in zebrafish. Constitutive mouse knockouts are dominated by neuronal and lymphocyte loss.
- **Transmission:** not applicable; this is a genetic, non-infectious disease.

---

## 15. Model Organisms

| Model | Recapitulates | Limitations |
|---|---|---|
| Constitutive Hax1⁻/⁻ mouse [M] | Neuronal and lymphocyte apoptosis ([PMID 18288109](https://pubmed.ncbi.nlm.nih.gov/18288109/)); death around 12 weeks with B-cell loss ([PMID 20865787](https://pubmed.ncbi.nlm.nih.gov/20865787/)) | Reported to have normal granulopoiesis **[excerpt]**; lymphopenia is not typical of human disease |
| Myeloid-specific Hax1 knockout mouse [M], 2025 | Reduced neutrophils, apoptosis, loss of membrane potential ([PMID 40691563](https://pubmed.ncbi.nlm.nih.gov/40691563/)) | No brain or ovarian disease expected |
| Zebrafish hax1 knockdown [M] | Impaired neutrophil development, reversed by G-CSF ([PMID 32327498](https://pubmed.ncbi.nlm.nih.gov/32327498/)) | Transient knockdown |
| Patient iPSCs [V] | "arrest at the myeloid progenitor stage and apoptotic predisposition" ([PMID 23975175](https://pubmed.ncbi.nlm.nih.gov/23975175/)); W44X lines ([PMID 29296734](https://pubmed.ncbi.nlm.nih.gov/29296734/)) | No whole-organism features |
| HAX1-knockout promyelocytic (HL-60) cells [V], 2026 | Differentiation arrest, lipid-droplet autophagy defect ([PMID 42086536](https://pubmed.ncbi.nlm.nih.gov/42086536/)) | Leukaemic cell line |

**Curation cautions**
- [MGI](https://www.informatics.jax.org/marker/MGI:1346319) summarises Hax1-null mice as losing both lymphocytes **and neutrophils**, plus neuronal apoptosis in striatum and cerebellum. This conflicts with excerpts describing normal granulocyte counts. Check the primary data before annotating neutropenia to the constitutive knockout.
- A 2014 *Experimental Hematology* paper on the haematological and neurological phenotype of Hax1-knockout mice (PMID 25448489) has been **withdrawn** and should not be cited as evidence.

**Resources.** MGI lists 29 Hax1 alleles: 5 targeted, 16 gene-trapped, 6 endonuclease-mediated, 1 chemically induced and 1 radiation-induced.

**Applications.** iPSC and cell models suit gene correction and granulopoiesis work. The constitutive mouse suits neurodegeneration studies. No model of the ovarian phenotype was found.

---

## Main Gaps and Conflicts

1. **Genotype–neurology rule:** strong in early series, weaker in the largest cohort.
2. **Registry detail:** neurological, ovarian and mortality rates by genotype in PMID 37193639 need full-text extraction.
3. **Mechanism:** the CLPB axis is well supported in cells, while the PARL/HTRA2 step is disputed. The causes of brain and ovarian disease remain unproven.
4. **Leukaemia risk:** HAX1-specific cumulative incidence by age was not retrieved, and most figures pool all SCN genes.
5. **HAX1-specific prevalence, carrier frequency and quality-of-life data:** not found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 63 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 61 |
| On topic | 51 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:37193639` (11 mentions) - Identifier did not resolve to a record
- `PMID:28681255` (3 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:37193639`: "clinical overlaps between all genotypes"
  - Reference did not resolve, so the quote could not be checked
- `PMID:37193639`: "All patients were initially treated with G-CSF with a sufficient increase in absolute neutrophil counts"
  - Reference did not resolve, so the quote could not be checked
- `DOI:10.3389/fped.2019.00436`: "should be taken into account when considering alloHSCT"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 95 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 12 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 61 |
| Terms named correctly | 60 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCIT:C166153` (1 mention) - the report calls it "label not looked up"; NCIT calls it **Severe Congenital Neutropenia Type 3, Autosomal Recessive**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:610738` (4 mentions)
- `ORPHA:99749` (1 mention), reported as "Orphanet"
- `DOID:0112133` (1 mention)
- `MGI:1346319` (3 mentions)
- `RGD:727960` (1 mention)