---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T19:27:00.753033'
end_time: '2026-12-26T19:31:24.090108'
duration_seconds: 263.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Uncombable Hair Syndrome 3
  mondo_id: MONDO:0014990
  category: Mendelian
  causal_genes: TCHH
  omim_id: OMIM:617252
  synonyms: TCHH uncombable hair syndrome; UHS3; uncombable hair syndrome 3; UHS3;
    uncombable hair syndrome caused by mutation in TCHH; uncombable hair syndrome
    type 3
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
  web_search_requests: 6
  num_turns: 16
  total_cost_usd: 0.8674028349999998
  session_id: c3ed48b7-ae67-41f2-8c41-332151b7e110
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 82
  retrieval_calls: 80
  assistant_text_blocks: 3
citation_count: 15
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 10
  relevance_assessed: 12
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 4
  not_configured_terms:
  - ORPHA:1410
  - MGI:2177944
  - MGI:6392072
  - MP:0001399
  service_unreachable: 6
  obsolescence_unchecked: 8
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Uncombable Hair Syndrome 3
- **MONDO ID:** MONDO:0014990 (if available)
- **Causal gene(s):** TCHH
- **OMIM:** OMIM:617252
- **Synonyms:** TCHH uncombable hair syndrome; UHS3; uncombable hair syndrome 3; UHS3; uncombable hair syndrome caused by mutation in TCHH; uncombable hair syndrome type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Uncombable Hair Syndrome 3** covering all of the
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

Bash network is blocked; I'll use WebSearch.

## Re-fetch report: later part of PMC9434486

**URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486, read from character 39943 onward using the offset parameter. This is verbatim text. Quotes are kept to 125 characters or fewer because the source is non-preapproved. The Figure 4 and Figure 5 captions are included.

### Newly reported TCHH individual
- **Transcript:** "For _TCHH_ ([NM_007113](...).3)", so NM_007113.3.
- **Variants:** compound heterozygous for two novel frameshifts. The text says "there was 1 individual identified with compound heterozygosity for 2 novel TCHH frameshift variants, each of which leads to a premature stop codon":
  - c.2435del (p.Pro812Argfs*67)
  - c.4245del (p.Lys1415Asnfs*9)
- **Figure 4A:** electropherograms for both variants compared with wild type.
- **Origin/country:** not stated for this individual or for any TCHH individual in the text read.
- **Clinical details:** none specific to this individual. The text reports only the variants.

### Other TCHH individuals (verbatim)
- **2016 study:** "1 individual identified with the pathogenic homozygous stop variant c.991C>T (p.Gln331*)."
- **Two new individuals with one heterozygous variant each:** "2 individuals in the present cohort carried only 1 heterozygous loss-of-function variant in TCHH, c.991C>T (p.Gln331*) and the novel frameshift variant c.4005_4008del (p.Asp1335Glufs*88), respectively."
- The authors add: "No second pathogenic variant in the coding sequence was detected for either individual." They suggest "a structural variant on the other allele" as a plausible explanation, and say the cause of these 2 cases "remains unclear."

**Correction to my earlier report:** The abstract and Key Points state that 2 individuals carried TCHH variants, which conflicts with the Results. The Results describe 4 TCHH individuals in total: 1 from 2016 (homozygous c.991C>T), 1 new compound heterozygous, and 2 new single-heterozygous cases. The model summary I relied on earlier was closer to the Results than to the abstract, but I had flagged it as unverified. The Results section is internally consistent with 4 individuals, while the abstract's count is not. The paper's own "TGM3 and TCHH together (2 individuals each) ... 3.8%" also does not match 4 TCHH individuals.

### TGM3 (for context)
- **2016 study:** "1 individual was identified with the pathogenic homozygous stop variant c.1351C>T (p.Gln451*) in TGM3."
- **New individual:** compound heterozygous for c.1966C>T (p.Arg656Trp) and c.1993C>T (p.Arg665Trp), transcript NM_003245.3. Note that the cohort result for TGM3 is listed as "2 individuals" elsewhere in the paper.

### gnomAD statements
- **TCHH:** no gnomAD or population frequency is reported for any TCHH variant.
- **TGM3:** the paper gives gnomAD minor allele frequencies. For c.1966C>T (p.Arg656Trp), rs151074346, the text gives "minor allele frequency in the Genome Aggregation Database [gnomAD] = 5.00 × 10−4". For c.1993C>T (p.Arg665Trp), rs150949349, it gives "3.16 × 10−3."
- **PADI3 (context only):** Figure 2 notes that the PADI3 variant c.60_66delinsTGCTTGG may be a rare haplotype of three SNVs, observed "in the same single individual (minor allele frequency = 6.5 × 10−6) in gnomAD."

### Discussion statements about TCHH
- **Single-family genes:** "we speculate that a large heterogeneity may exist with several other UHS-associated genes, each of which may explain the phenotype in only a single or very few families, as is the case for TCHH and TGM3."
- **Inheritance:** "all of the individuals with pathogenic variants in PADI3, TGM3, or TCHH showed an autosomal recessive mode of inheritance."
- **Limitations:** unexplained cases "may be related to variants that affect the splicing or expression of known UHS-associated genes." The authors note that large structural variants are "difficult to detect via short-read sequencing approaches." They plan "a targeted long-read sequencing approach" for the unexplained cases. This bears directly on the two single-heterozygous TCHH individuals.

### Variant table
- The paper has no separate TCHH variant table in the text read. Supplement eTable 1 covers PADI3 variants only.
- Figure 5A is a stacked bar plot of genetic classes (PADI3, TGM3, TCHH, unsolved). Figure 4 has the TCHH and TGM3 electropherograms.

### Items not found
- Origin or country for any TCHH individual.
- Clinical details, such as hair color, onset, or associated features, for the TCHH individuals.
- Any gnomAD frequency for TCHH variants.
- Any biotin or treatment statement in this section.

**Interpretation:** This report covers **Uncombable Hair Syndrome 3 (UHS3)**, MONDO:0014990 (uncombable hair syndrome 3), OMIM 617252. Its causal gene is **TCHH**, HGNC:11791 (TCHH), which encodes trichohyalin and sits at 1q21.3. UHS3 is the TCHH-related form of uncombable hair syndrome, MONDO:0008621 (uncombable hair syndrome). The other two named forms are UHS1 (PADI3) and UHS2 (TGM3).

**Limits of this report:** Only a small amount of TCHH-specific literature exists. Bash network access was blocked, so every source below was found by web search or by fetching pages. I could not read the OMIM 617252 page, the Orphanet page, or the supplementary case reports of the main paper. Where publishers limited quoting, the quotes are short excerpts.

---

## 1. Disease Information

**Overview.** Uncombable hair syndrome is described as a "rare, autosomal recessive disorder characterized by an abnormal hair shaft." Children have "dry, frizzy, wiry, and often light-colored, shiny hair that stands out from the scalp and cannot be combed flat" (Basmanav et al., 2022, JAMA Dermatol, PMID 36044230, https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486).

UHS3 is the form caused by biallelic loss-of-function variants in TCHH. It was first reported in one German girl who was homozygous for TCHH c.991C>T (p.Gln331*) (Basmanav et al., 2016, Am J Hum Genet 99:1292–1304, PMID 27866708, DOI 10.1016/j.ajhg.2016.10.004, https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0014990 (uncombable hair syndrome 3); parent MONDO:0008621 (uncombable hair syndrome), which has the exact synonym "pili trianguli et canaliculi" (OLS lookup) |
| OMIM | 617252 (UHS3); gene entry TCHH 190370 (MedGen, https://ncbi.nlm.nih.gov/medgen/934615) |
| Orphanet | ORPHA:1410 (uncombable hair syndrome, not specific to the gene; https://rarediseases.info.nih.gov/assets/singles/5404.json) |
| ICD-10 | Q84.1 (https://www.altmeyers.org/en/dermatology/uncombable-hair-syndrome-120737) |
| KEGG | H01796 (https://www.kegg.jp/entry/H01796) |
| ICD-11 / MeSH | Not retrieved |

**Synonyms.** UHS3; TCHH uncombable hair syndrome; uncombable hair syndrome type 3. Synonyms for the broader syndrome are pili trianguli et canaliculi, cheveux incoiffables, and unmanageable hair syndrome (https://medlineplus.gov/genetics/condition/uncombable-hair-syndrome).

**Source of the information.** Everything here comes from individual case and cohort reports and from aggregated disease-level resources (OMIM, MedGen, MedlinePlus). No EHR-derived data were found.

## 2. Etiology

**Causal factors.** UHS3 is purely genetic. It is caused by biallelic TCHH variants that truncate the protein.

- The 2016 paper states: "All of these individuals carry homozygous or compound heterozygous mutations in one of these three genes" (PMID 27866708).
- The 2022 cohort states: "all of the individuals with pathogenic variants in PADI3, TGM3, or TCHH showed an autosomal recessive mode of inheritance" (PMID 36044230).

**Genetic risk factors.**
- The risk factor is carrying two TCHH loss-of-function alleles.
- The 2016 paper notes: "No homozygous loss-of-function mutations were observed in TGM3 or TCHH in ∼60,000 sequenced individuals" (ExAC data, PMID 27866708).
- **Modifier genes:** none reported.

**Environmental risk factors.** None are known. The 2022 cohort was 76.6% female (82 of 107). That is a feature of the whole UHS cohort, not of TCHH, and it may reflect referral bias (PMID 36044230).

**Protective factors.** No protective variants or environmental protective factors are known.

**Common TCHH variation and normal hair shape (not UHS).** A GWAS found that "common variants in the trichohyalin gene are associated with straight hair in Europeans." In that study, TCHH explained about 6% of variance in hair curl (p = 1.5×10⁻³¹). The four lead SNPs were rs17646946, rs11803731, rs4845418, and rs12130862 (Medland et al., 2009, PMID 19896111, https://pmc.ncbi.nlm.nih.gov/articles/PMC2775823).
- This was replicated in a 2020 twin study, with lead SNP rs11803731 at p = 2.1×10⁻¹⁷ (PMID 33190678).
- TCHH affects hair shape in European and Latin American populations but not East Asian populations (https://pmc.ncbi.nlm.nih.gov/articles/PMC5886212).
- These variants show that TCHH dosage and structure influence hair shape. They do not cause UHS.

**Gene–environment interactions.** None reported.

## 3. Phenotypes

No clinical description specific to the TCHH patient was available in the main article text; it is in the supplementary case reports, which I could not access. The phenotypes below therefore come from UHS in general.

| Phenotype | HPO | Type | Onset | Frequency / notes |
|---|---|---|---|---|
| Uncombable hair: stands out from the scalp, cannot be combed flat | HP:0030056 (Uncombable hair) | Clinical sign | Infancy to early childhood | Defining feature (100%) |
| Dry hair | HP:0011359 (Dry hair) | Sign | Childhood | Common (PMID 36044230) |
| Coarse, wiry hair | HP:0002208 (Coarse hair) | Sign | Childhood | Common |
| Light-colored or blond hair | HP:0002286 (Fair hair) | Sign | Childhood | "often light-colored"; no percentage given |
| Hair shafts with longitudinal grooves (seen by SEM) | HP:0034542 (Hairshafts with longitudinal grooves) | Microscopy finding | — | Diagnostic criterion for UHS |
| Triangular or heart-shaped hair cross-section in ≥50% of hairs | HP:0001595 (Abnormal hair morphology); no specific HPO term found | Microscopy finding | — | Diagnostic criterion for UHS (PMID 27866708) |
| Autosomal recessive inheritance | HP:0000007 (Autosomal recessive inheritance) | — | — | — |
| Onset | HP:0003593 (Infantile onset) / HP:0011463 (Childhood onset) | — | — | — |

- **Onset:** onset in infancy up to age 3 is typical, but it can be as late as 12 years (https://medlineplus.gov/genetics/gene/tchh).
- **Severity and course:** the hair findings are stable to improving. UHS "frequently improves with age, and in some cases, by adulthood the UHS phenotype becomes barely recognizable" (PMID 36044230).
- **Associated features:** "UHS typically manifests as an isolated hair anomaly." Rare syndromic associations have been reported for UHS in general: ectodermal dysplasia, retinitis pigmentosa, juvenile cataract, and polydactyly. None have been reported for TCHH.
- **Quality of life:** UHS "often leaves a lasting imprint on the childhood years" because of "pejorative responses to their unusual appearance" (PMID 36044230). No validated QoL instrument data (EQ-5D, SF-36) exist.

## 4. Genetic / Molecular Information

**Causal gene.** TCHH, trichohyalin.
- HGNC:11791 (TCHH); NCBI Gene 7062; UniProt Q07283; OMIM 190370; 1q21.3, located in the epidermal differentiation complex region (MGI ortholog data, https://www.informatics.jax.org/marker/MGI:2177944).
- Biochemically related UHS genes: PADI3 (HGNC:18337) and TGM3 (HGNC:11779).

**Reported TCHH variants** (transcript NM_007113.3)

| Variant | Type | Zygosity | Source | Notes |
|---|---|---|---|---|
| c.991C>T, p.Gln331* | Nonsense | Homozygous | German female, PMID 27866708 | Predicted "very short protein, probably without any function in KIF interaction"; keratin-interacting domain "almost entirely missing" |
| c.2435del, p.Pro812Argfs*67 + c.4245del, p.Lys1415Asnfs*9 | Frameshift / frameshift | Compound heterozygous | PMID 36044230 | "compound heterozygosity for 2 novel TCHH frameshift variants, each of which leads to a premature stop codon" |
| c.991C>T, p.Gln331* (single allele) | Nonsense | Heterozygous only | PMID 36044230 | Second allele not found; possibly a structural variant; the authors say the cause is unclear |
| c.4005_4008del, p.Asp1335Glufs*88 (single allele) | Frameshift | Heterozygous only | PMID 36044230 | As above |

- **Count discrepancy in the 2022 paper:** the abstract says "2 carried 3 pathogenic variants in TCHH". The Results describe 2 solved TCHH cases plus 2 cases with only one variant found.
- **Classification:** the papers call these variants pathogenic. I did not retrieve ClinVar or ACMG classifications.
- **Allele frequency:** no gnomAD frequencies were reported for the TCHH variants.
- **Origin:** all variants are germline.
- **Functional consequence:** loss of function. All variants are protein-truncating and biallelic.

**Not reported:** epigenetic changes and chromosomal abnormalities. The 2022 authors suggested that missed structural variants could explain the single-heterozygote cases and proposed long-read sequencing to look for them.

## 5. Environmental Information

No environmental factors, lifestyle factors, or infectious agents are implicated. This section does not apply to UHS3.

## 6. Mechanism / Pathophysiology

**Causal chain** (based on PMID 27866708 unless stated otherwise; steps 4–6 are inferred and have not been tested for TCHH directly)

1. Biallelic truncating TCHH variants **lead to** absent or very short trichohyalin that lacks the C-terminal keratin-interacting region. This is predicted from the variants; no patient protein studies were done.
2. Loss of trichohyalin **results in** less substrate for the PADI3→TGM3 cascade in the inner root sheath and medulla. Normally, PADI3 deimination (conversion of arginine residues to citrulline) "reduces the overall charge of TCHH, and that enables its association with the keratin intermediate filaments (KIF)". After that, "TCHH and KIF are crosslinked together by TGM3."
3. The missing TCHH–KIF cross-linking **leads to** a weaker inner root sheath scaffold. Trichohyalin is described as cross-bridging and mechanically strengthening the follicle (Steinert et al., 2003, "Trichohyalin mechanically strengthens the hair follicle", PMID 12853460).
4. A defective inner root sheath mold **results in** a hair shaft that keratinizes into a triangular or heart-shaped cross-section with a longitudinal groove (inferred). MedlinePlus says reduced cross-linking leads to "triangular, heart-shaped, or flat" shafts.
5. Angular, rigid shafts **result in** hair that stands away from the scalp and cannot be combed flat.
6. Improvement with age happens by an unknown mechanism.

The authors propose a convergence point for the three genes: "one of the particular processes in hair shaft formation that leads to UHS when disturbed might be the interaction of TCHH and KIF." Losing any one of the three proteins "would be enough to lead to the same phenotype."

**Supporting animal evidence (indirect, from the other two genes):**
- Padi3 knockout mice: "Most hairs of the knockout mice are rough, with an irregular surface" (PMID 27866708).
- Tgm3−/− mice have irregular, twisted whiskers (cited in PMID 27866708).
- In Trpv3 G568V mice, native TCHH is lost early from the inner root sheath, alongside poor hair canal and shaft formation (PMID 33675791). This supports TCHH's place in follicular keratinocyte maturation.

**Pathway categories:**
- No signaling pathway is involved. The defect is in structural protein post-translational modification and cross-linking.
- No metabolic, immune, or tissue-damage components are known.
- No transcriptomic, proteomic, single-cell, or CRISPR screen data exist for UHS3.

**Suggested GO terms:**
- GO:0018149 (peptide cross-linking)
- GO:0031424 (keratinization)
- GO:0045109 (intermediate filament organization)
- GO:1990254 (keratin filament binding), as a molecular function of TCHH
- GO:0001942 (hair follicle development)
- GO:0042633 (hair cycle)
- GO:0005882 (intermediate filament), cellular component
- GO:0001533 (cornified envelope), cellular component

**Suggested CL terms:** CL:0002560 (inner root sheath cell); CL:0000312 (keratinocyte).

## 7. Anatomical Structures Affected

- **Organ and system:** only the scalp hair, within UBERON:0002416 (integumental system). No other organs are involved.
- **Structures:**
  - UBERON:0002074 (hair shaft)
  - UBERON:0002073 (hair follicle)
  - UBERON:0005941 (hair inner root sheath)
  - UBERON:0005184 (hair medulla)
  - UBERON:0002076 (cuticle of hair)
  - UBERON:8420000 (hair of scalp)
  - UBERON:0000403 (scalp)
- **Cells:** CL:0002560 (inner root sheath cell); medullary keratinocytes (no specific CL term found).
- **Subcellular:** keratin intermediate filaments, GO:0005882 (intermediate filament), and trichohyalin granules (no GO term retrieved).
- **Laterality:** diffuse and bilateral across the scalp.

## 8. Temporal Development

- **Onset:** onset is in infancy or early childhood, usually up to age 3, occasionally as late as 12. It comes on gradually as the hair grows in.
- **Course:** a chronic, non-progressive condition that tends to improve. By adolescence the hair often lies flat and looks nearly normal (MedlinePlus; PMID 36044230). This improvement is spontaneous.
- **Staging:** no stages are defined.
- **Critical periods:** childhood is the period of greatest psychosocial impact.

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive.
- **Penetrance:** presumed complete for biallelic loss-of-function variants. This rests on only 2 solved cases.
- **Expressivity:** unknown. There are too few cases to assess anticipation, mosaicism, founder effects, or consanguinity.
- **Prevalence:** unknown.
  - For UHS overall, "only about 100 known cases have been reported so far" (PMID 36044230).
  - TCHH accounted for 2 of 80 molecularly solved UHS index cases (2.5%) in a worldwide cohort of 107, compared with 76 for PADI3 (PMID 36044230).
  - The 2022 authors note that TCHH explains UHS in "only a single or very few families."
- **Geography:** the one case with known origin was German. The country of the second solved case was not reported.
- **Sex ratio:** not known for UHS3. In the whole UHS cohort, 76.6% were female.
- **Carrier frequency:** not established.

## 10. Diagnostics

**Clinical and microscopy:**
- Diagnosis historically rested on physical examination plus microscopy.
- Scanning electron microscopy shows longitudinal grooves and a triangular or heart-shaped cross-section in at least 50% of hairs (PMID 27866708, PMID 36044230).
- Light microscopy and trichoscopy are also used, but I did not retrieve sources on them.
- No laboratory, imaging, or electrophysiology tests apply.

**Genetic testing:**
- The 2022 authors state that molecular diagnosis "may now be available."
- Recommended approach: a gene panel or exome covering PADI3, TGM3, and TCHH. Start with PADI3, which causes about 71% of cases.
- In the 2022 cohort, exome and Sanger sequencing solved 74.8% of cases.
- If only one TCHH variant is found, consider structural variant or long-read analysis.
- Chromosomal microarray, karyotype, FISH, mitochondrial DNA testing, and repeat-expansion testing are not indicated.

**Differential diagnosis:**
- Autosomal recessive woolly hair or hypotrichosis caused by LIPH or LPAR6. The 2022 cohort found these in referred families who appeared to have UHS. This is reported only in an unverified summary of the paper.
- Other hair shaft dysplasias. I did not retrieve sources for specific ones.

**Screening:** no newborn or population screening exists. Cascade carrier testing is possible once the familial variants are known.

## 11. Outcome / Prognosis

- **Survival:** life expectancy is normal, since UHS3 is an isolated hair anomaly. No mortality has been reported.
- **Morbidity:** cosmetic and psychosocial only, during childhood.
- **Course:** spontaneous improvement by adolescence or adulthood is typical.
- **Prognostic factors and biomarkers:** none are known.

## 12. Treatment

- "No medical therapy is yet available" (PMID 36044230).
- **Supportive care:** gentle hair care, including conditioners, soft brushes, and avoiding harsh chemical or heat treatments. This is described in general sources, but I did not retrieve a primary citation.
- **Biotin:** used anecdotally as NCIT:C309 (Biotin) / CHEBI:15956 (biotin). I did not retrieve evidence that it works in TCHH-related UHS.
- **Other approaches:** no pharmacogenomic, gene, cell, RNA, or surgical therapies exist, and no clinical trials were found.
- **Counseling:** NCIT:C15240 (Genetic Counseling).

## 13. Prevention

- **Primary prevention:** not applicable. There is no environmental component.
- **Genetic options:** carrier testing for relatives, and prenatal or preimplantation testing when the familial variants are known. Given how benign the condition is, these would rarely be considered.
- **Counseling:** genetic counseling should cover the 25% recurrence risk for carrier parents and the benign, often self-improving course.
- **Tertiary prevention:** psychosocial support for affected children.
- **Not applicable:** vaccines and prophylaxis.

## 14. Other Species / Natural Disease

- **Mouse ortholog:** Tchh in NCBITaxon:10090 (Mus musculus); NCBI Gene 99681; MGI:2177944; chr3 (https://www.informatics.jax.org/marker/MGI:2177944).
- **Natural disease:** I found no naturally occurring trichohyalin-related hair disease in animals, and I did not search OMIA.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

**Tchh models:**
- MGI lists one phenotyped IMPC allele, Tchh<em1(IMPC)J> (MGI:6392072), on the C57BL/6NJ background.
- Its only annotated phenotype is "hyperactivity" (MP:0001399). No hair phenotype is recorded (https://www.informatics.jax.org/marker/phenotypes/MGI:2177944).
- So no published Tchh model has been shown to reproduce UHS. This is a gap in the evidence.

**Related-pathway models:**
- **Padi3 knockout (Padi3<tm1a>):** the mice are viable and their skin looks normal, but their coat and whisker hairs are rough, irregular, and sometimes twisted (PMID 27866708).
- **Tgm3−/− mice:** twisted whiskers and a wavy coat that improves by 4 weeks. This parallels the improvement with age seen in UHS (cited in PMID 27866708).
- **Trpv3 G568V knock-in:** shows TCHH processing during follicle keratinocyte maturation (PMID 33675791).

**Limitations:** mouse fur differs from human scalp hair, and the age-related improvement in humans has not been modeled.

---

## Key sources
- Basmanav FB et al. 2016, Am J Hum Genet. PMID 27866708. https://pmc.ncbi.nlm.nih.gov/articles/PMC5142115
- Basmanav FB, Cesarato N, Kumar S et al. 2022, JAMA Dermatol 158:1245–1253. PMID 36044230. https://pmc.ncbi.nlm.nih.gov/articles/PMC9434486
- Medland SE et al. 2009, straight hair GWAS. PMID 19896111. https://pmc.ncbi.nlm.nih.gov/articles/PMC2775823
- Steinert PM et al. 2003. PMID 12853460. https://pubmed.ncbi.nlm.nih.gov/12853460/
- Song Z et al. 2021, J Invest Dermatol. PMID 33675791. https://pmc.ncbi.nlm.nih.gov/articles/PMC8694045
- MedlinePlus TCHH gene page: https://medlineplus.gov/genetics/gene/tchh
- MedlinePlus condition page: https://medlineplus.gov/genetics/condition/uncombable-hair-syndrome
- MedGen: https://ncbi.nlm.nih.gov/medgen/934615
- MGI Tchh: https://www.informatics.jax.org/marker/MGI:2177944
- KEGG H01796: https://www.kegg.jp/entry/H01796
- Twin study, PMID 33190678: https://pubmed.ncbi.nlm.nih.gov/33190678/
- Hair morphology review: https://pmc.ncbi.nlm.nih.gov/articles/PMC5886212
- Ontology IDs were checked with EBI OLS4 and HGNC REST.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MP:0001399` - called "hyperactivity", "Its only annotated phenotype is "hyperactivity"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1410` (1 mention)
- `MGI:2177944` (7 mentions)
- `MGI:6392072` (1 mention)
- `MP:0001399` (1 mention), reported as "hyperactivity", "Its only annotated phenotype is "hyperactivity"

### Terms the ontology service could not be reached for

6 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0014990` (2 mentions)
- `HP:0002208` (1 mention)
- `GO:0045109` (1 mention)
- `GO:1990254` (1 mention)
- `GO:0005882` (2 mentions)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

8 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0011359` (1 mention)
- `HP:0001595` (1 mention)
- `HP:0000007` (1 mention)
- `HP:0003593` (1 mention)
- `GO:0018149` (1 mention)
- `UBERON:0002076` (1 mention)
- `UBERON:8420000` (1 mention)
- `CHEBI:15956` (1 mention)

27 of 40 terms resolved to a current term; the rest could not be looked up either way.