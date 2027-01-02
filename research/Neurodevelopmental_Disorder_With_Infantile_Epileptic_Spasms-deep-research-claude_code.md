---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T08:17:34.011160'
end_time: '2026-12-26T08:23:00.046031'
duration_seconds: 326.05
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder with Infantile Epileptic Spasms
  mondo_id: MONDO:0859162
  category: Mendelian
  causal_genes: NCDN
  omim_id: OMIM:619373
  synonyms: NEDIES; NCDN-associated neurodevelopmental delay, intellectual disability
    and epilepsy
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
  web_search_requests: 12
  num_turns: 2
  total_cost_usd: 1.3804325100000001
  session_id: 439b5752-7c88-4805-84be-cca48771d762
  stop_reason: end_turn
  tool_calls: 120
  retrieval_calls: 120
  assistant_text_blocks: 14
citation_count: 25
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 15
  quotes_valid: 11
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:15790563
  - PMID:14559245
  - PMID:20007903
  - PMID:35151370
  relevance_assessed: 24
  on_topic: 8
  off_topic: 1
  off_topic_references:
  - PMID:25916936
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 85
  verified: 79
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 69
  labels_matching: 68
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - MGI:1347351
  - ORPHA:88616
  - MGI:2681104
  - MGI:3586335
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder with Infantile Epileptic Spasms
- **MONDO ID:** MONDO:0859162 (if available)
- **Causal gene(s):** NCDN
- **OMIM:** OMIM:619373
- **Synonyms:** NEDIES; NCDN-associated neurodevelopmental delay, intellectual disability and epilepsy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder with Infantile Epileptic Spasms** covering all of the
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

Still gathering sources. Next I'm checking for the 2023 Norbin review, ClinVar data and ontology IDs.

I'll run the OLS4 searches in parallel batches, starting with the HP queries.

HP lookups are done. Next, the GO, CL and UBERON queries.

GO, CL and UBERON are done. Now NCIT, CHEBI, NCBITaxon and the MONDO check.

I've launched three background lookups: ontology IDs, the 2023 Norbin review with the 2022 correction notice, and database records (ClinVar, GenCC, UniProt, MGI). I'm waiting for them to finish.

Waiting on the three background lookups.

The ontology lookups are complete. Last, the HGNC REST lookups for NCDN and GRM5. WebFetch has no header parameter, so the Accept header cannot be set.

Two alternates the caller allowed are still unsearched: Corticotropin and Neurosurgical Procedure. I'll look those up now.

## Report: Norbin review (PMC10586782) and Fatima 2021 correction (PMC8948155)

Read: https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC8948155/

**Reliability note:** The review page was truncated. I read about 40k of 103k characters verbatim. The rest came as a model-extracted summary. Sections (c) through (e), and most of (a) and (d), rest on that summary, not on verbatim text. Those items are marked [S]. PMIDs other than 37503670 and 35245475 also come from the summary's reference list, which I could not check directly. Treat them as unverified.

### Bibliographic data (review)
- **Title:** "Functions and mechanisms of the GPCR adaptor protein Norbin"
- **Authors:** Stephen A Chetwynd, Simon Andrews, Sarah Inglesfield, Christine Delon, Nicholas T Ktistakis, Heidi C E Welch (corresponding: Welch)
- **Journal:** Biochem Soc Trans 2023 Jul 28;51(4):1545–1558
- **PMID:** 37503670 (PMCID PMC10586782)
- **DOI:** 10.1042/BST20221349
- The summary said the year and PMID were not visible. The verbatim page shows both.

### (a) Expression and localisation
- Verbatim: Norbin is "strongly expressed, particularly the hippocampus, cerebral cortex, cerebellum and amygdala." It was first found as a gene up-regulated by LTP induction in rat hippocampus.
- Verbatim: it is found in "multiple types of neurons, localising to somatodendritic regions, but is absent from glial cells." Glia lack expression (GFAP-positive cells).
- Verbatim: "Norbin is mostly cytosolic, in a range of cell types." Neuronal Norbin is regulated by FoxO3a.
- Verbatim, peripheral: detected in the sciatic nerve, brachial plexus, testes, ovaries, heart, lung, kidney and skeletal muscle.
- Verbatim, immune: expressed in the myeloid lineage (neutrophils and macrophages) and thymus. Refs 12 and 24.
- Verbatim, isoforms: canonical 729 aa, plus a 712 aa N-terminally truncated splice variant. The 712 aa form lacks C3 and C4, the palmitoylated cysteines that target Norbin to early endosomes in hippocampal neurons (ref 10). Based on ENCODE transcript data in newborn mice, the 712 aa form may predominate in the brain.
- Verbatim, endosomes: Norbin associates with Rab5-positive endosomes in cortical and hippocampal neurons. Palmitoylation at C3/C4 is by DHHC 1, 3 and 10 (ref 8). Norbin also binds phosphatidic acid, not PIP2 (ref 27).
- Verbatim, dendrites: Figure 6 legend says palmitoylation is "critical for endosomal localisation of Norbin in neuronal dendrites" (ref 10).
- [S] Postsynaptic/spine localisation is supported only by a reference title: "Nanoscopic spine localization of Norbin, an mGluR5 accessory protein" (PMID 24670218).
- Golgi: not mentioned in the visible text or the summary.
- Verbatim: the review says Norbin may be secreted, but notes it has no signal sequence and is largely cytosolic.

### (b) Interactors
- **GPCRs (general):** Verbatim: Norbin was found in a yeast two-hybrid screen for MCH1 (ref 25). It binds the C-terminal tails of 35 of 55 GPCRs tested, including class C mGluRs (refs 25, 34, 40).
- **MCH1 (MCHR1):** Verbatim: Norbin reduces surface levels? No, the review says more MCH1 is at the surface of HEK293 cells expressing Norbin (ref 25). Norbin reduces MCH-stimulated Ca2+ and Gαo/Gα11 activation.
- **mGluR5 and mGluR1:** Verbatim: mGlu5 surface levels rise with Norbin expression in N2a cells. Knockdown in rodent neurons reduces surface mGlu5 and mGlu1 (refs 14, 34). Verbatim: "two adjacent Norbin-binding regions were identified in mGlu5a" (ref 34). A687G blocks mGlu5 binding (ref 14).
- **Other GPCRs:** Verbatim: OX1, TP (thromboxane), CXCR4, C5a1 and FPR1/2 are discussed. Norbin does not interact with CXCR1 or H1.
- **GPR (unspecified):** no specific GPR is named beyond the receptors above.
- **Cannabinoid receptors:** not mentioned in the verbatim text. The summary also does not mention them. Not found.
- **P-Rex1:** Verbatim: Norbin binds P-Rex1 directly at the PH domain (ref 12). Co-expression in endothelial cells moves both to the plasma membrane.
- **PKA:** Verbatim, Figure 6 legend: binding to the PKA regulatory subunit RIIα is mapped (ref 5, PMID 25916936). [S] The summary describes Norbin as an atypical AKAP.
- **CaMKII:** Verbatim: "Mice with neuronal Norbin deficiency showed increased CaMKII activity in hippocampal lysates and impaired spatial learning" (ref 32, PMID 15790563).
- **Calmodulin:** Norbin competes with calmodulin for binding to mGlu5 (refs 41, 42).
- **Other:** Dia1 (FH3 domain, ref 11, PMID 18572016) [S], SMN (ref 15, PMID 29507115) [S], Sema4C (ref 52) [S].

### (c) Knockout mouse phenotypes
- **Whole-body KO:** Verbatim: "Whole-mouse knock-out is embryonic lethal" (ref 31, PMID 14559245 [S]).
- **Nervous-system or forebrain conditional KO:** Verbatim: conditional knockout "in parts of the nervous system results in spatial learning defects, epileptic seizures, impaired cognitive functions, and depression- or schizophrenia-like behaviours" (refs 31–33).
- **Seizures:** ref 32 (PMID 15790563) [S]. Verbatim: nervous-system-wide deletion shows no obviously defective neuronal morphology (ref 32).
- **Spatial learning:** verbatim, impaired, linked to increased CaMKII activity (ref 32).
- **LTP:** verbatim: "In mice with Norbin deficiency in postnatal forebrain, hippocampal synaptic plasticity is impaired" (ref 34, PMID 20007903 [S]).
- **Depression-like behaviour:** [S] ref 33, PMID 26195764. Verbatim: hippocampal deficiency affects adult neurogenesis (ref 33).
- **PPI:** not found in the visible text or the summary.
- **mGluR5 surface levels in KO:** Verbatim: knockdown in neurons reduces surface mGlu5 (ref 34). Not specific to a KO mouse.
- **Myeloid-specific KO (NcdnΔmye):** verbatim, 10-fold elevated immunity to pneumococcal infection, driven by neutrophils (ref 24, PMID 34402884 [S]). Surface CXCR4 and C5a1 increase in these neutrophils.
- **Heterozygous cartilage phenotype:** [S] only (ref 31). Not verified.

### (d) Human disease
- **NCDN variants and epilepsy (Fatima 2021):** Verbatim, Figure 6 legend: "E433Q, R478E, W652R and P652L are found in patients with developmental delay, intellectual disability and epilepsy" (ref 50). W652R and P652L affect mGlu5 signalling. All four impair neurite outgrowth. [S] The title of ref 50 is the Fatima paper, PMID 33711248. See the correction below, which changes R478E.
- **Frontotemporal dementia:** verbatim, Figure 6 legend: "P402* is found in a patient with frontotemporal dementia" (ref 54, PMID 35151370). [S] Reduced expression is noted.
- **Anti-neurochondrin autoimmune cerebellar ataxia:** [S] ref 63, PMID 27957508, titled "Neurochondrin is a neuronal target antigen in autoimmune cerebellar degeneration." The summary also lists dystonia, encephalopathy and Alzheimer's disease.
- **Schizophrenia:** [S] reduced Norbin in dorsolateral prefrontal cortex (ref 55, PMID 25778620).
- **Depression:** [S] ref 33, PMID 26195764 (see (c)).
- **Cancer:** the summary says "not covered," but the verbatim text has a speculative sentence: "It is conceivable that Norbin dysregulation contributes to diseases of deregulated proliferation, such as cancer." It is not shown to be a disease association.
- **Stroke:** [S] Norbin detected in patient plasma after ischemic stroke (ref 66, PMID 33939164).

### (e) Structure
- Verbatim: "Norbin is a 79 kDa protein without catalytic activity, homologies to other proteins, or known protein domains."
- Verbatim: no solved structure, but gel filtration shows it is non-globular and CD suggests about 65% α-helix (ref 5).
- Verbatim: AlphaFold predicts "a curved structure like a boomerang," with helices "organising into units resembling HEAT repeats." Refs 2, 6, 7.
- Verbatim: enriched in leucines (about 16%), with low-complexity regions (ref 4).
- AlphaFold UniProt IDs: human Q9UBB6; A. thaliana Q5E911 (figure legend).
- Summary PMIDs for AlphaFold and HEAT references: 34791371, 27802131, 11491282 [S].
- Verbatim: "NCDN" sits on chromosome 4, and the canonical protein is 729 aa (see (a)).

### Fatima et al. 2021 correction (PMC8948155)
- **Corrected article:** Fatima A, et al. "Monoallelic and bi-allelic variants in NCDN cause neurodevelopmental delay, intellectual disability, and epilepsy." Am J Hum Genet 108, 739–748 (April 1, 2021). The original is PMC8059333. The correction notice itself is PMID 35245475, published 2022 Mar 3 (109(3):542–546). The original article's PMID is not shown on this page.
- **Verbatim correction:** "family 2 was assigned an incorrect aa substitution as a result of the G>A transition in codon 478 of the NCDN gene."
- **Corrected statement (verbatim):** "The aa substitution in individual F2: II.1 should read p.Arg478Gln, not p.Arg478Glu."
- **Scope:** "The error appeared consistently throughout the text, in Table 1, and in Figures 1, 2, and 3."
- **Effect:** the variant previously reported as R478E is R478Q.
- **Implication for the review:** its Figure 6 legend still lists "R478E" (ref 50). It appears to carry the uncorrected notation.

### Cautions
- The summary says the review's references include unrelated items (cotton salt tolerance, cattle uterine fluid, honeybee olfaction, avian leukosis virus). These are the review's own citations, not errors established by the page. Verify them against the original before use.
- Several PMIDs and disease claims here rely on the summary, not on verbatim text.

All queries were run against the OLS4 search URLs you specified, plus the HGNC REST endpoint and the MONDO check. Every query returned an exact label match except where marked NOT FOUND (exact) below. For those, the closest hit is shown separately and is not a match.

**HP** (`ontology=hp`)

| Query | CURIE | Exact label |
|---|---|---|
| Epileptic spasm | HP:0011097 | Epileptic spasm |
| Hypsarrhythmia | HP:0002521 | Hypsarrhythmia |
| Global developmental delay | HP:0001263 | Global developmental delay |
| Intellectual disability, mild | HP:0001256 | NOT FOUND (exact). Closest: "Mild intellectual disability" |
| Intellectual disability, moderate | HP:0002342 | NOT FOUND (exact). Closest: "Moderate intellectual disability" |
| Intellectual disability, severe | HP:0010864 | NOT FOUND (exact). Closest: "Severe intellectual disability" |
| Delayed ability to walk | HP:0031936 | Delayed ability to walk |
| Delayed speech and language development | HP:0000750 | Delayed speech and language development |
| Absent speech | HP:0001344 | Absent speech |
| Delayed CNS myelination | HP:0002188 | Delayed CNS myelination |
| High palate | HP:0000218 | High palate |
| Short stature | HP:0004322 | Short stature |
| Focal-onset seizure | HP:0007359 | Focal-onset seizure |
| Myoclonic seizure | HP:0032794 | Myoclonic seizure |
| Febrile seizure (within the age range of 3 months to 6 years) | HP:0002373 | Febrile seizure (within the age range of 3 months to 6 years) |
| Generalized-onset seizure | HP:0002197 | Generalized-onset seizure |
| Esotropia | HP:0000565 | Esotropia |
| Hypertelorism | HP:0000316 | Hypertelorism |
| Epicanthus | HP:0000286 | Epicanthus |
| Microcephaly | HP:0000252 | Microcephaly |
| Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| Infantile spasms | HP:0012469 | Infantile spasms |
| EEG abnormality | HP:0002353 | EEG abnormality |
| Specific learning disability | HP:0001328 | Specific learning disability |
| Reading disability | NOT FOUND (exact). Closest: HP:0010522 "Dyslexia" | |

**GO** (`ontology=go`)

| Query | CURIE | Exact label |
|---|---|---|
| regulation of metabotropic glutamate receptor signaling pathway | NOT FOUND (exact). Closest: GO:0007216 | |
| G protein-coupled glutamate receptor signaling pathway | GO:0007216 | G protein-coupled glutamate receptor signaling pathway |
| neuron projection development | GO:0031175 | neuron projection development |
| dendrite | GO:0030425 | dendrite |
| postsynaptic density | GO:0014069 | postsynaptic density |
| positive regulation of ERK1 and ERK2 cascade | GO:0070374 | positive regulation of ERK1 and ERK2 cascade |
| regulation of synaptic plasticity | GO:0048167 | regulation of synaptic plasticity |
| long-term synaptic potentiation | GO:0060291 | long-term synaptic potentiation |
| protein localization to plasma membrane | GO:0072659 | protein localization to plasma membrane |
| negative regulation of peptidyl-threonine phosphorylation | GO:0010801 | negative regulation of peptidyl-threonine phosphorylation |
| dendritic spine | GO:0043197 | dendritic spine |

**CL** (`ontology=cl`)

| Query | CURIE | Exact label |
|---|---|---|
| excitatory neuron | NOT FOUND (exact). Closest: CL:4023039 "amygdala excitatory neuron" | |
| glutamatergic neuron | CL:0000679 | glutamatergic neuron |
| pyramidal neuron | CL:0000598 | pyramidal neuron |
| neuron | CL:0000540 | neuron |
| chondrocyte | CL:0000138 | chondrocyte |

**UBERON** (`ontology=uberon`)

| Query | CURIE | Exact label |
|---|---|---|
| cerebral cortex | UBERON:0000956 | cerebral cortex |
| hippocampus | NOT FOUND (exact). Closest: UBERON:0003881 "CA1 field of hippocampus" | |
| brain | UBERON:0000955 | brain |
| forebrain | UBERON:0001890 | forebrain |
| white matter | UBERON:0002316 | white matter |

**NCIT** (`ontology=ncit`)

| Query | CURIE | Exact label |
|---|---|---|
| Valproic Acid | NCIT:C29536 | Valproic Acid |
| Adrenocorticotropic Hormone | NOT FOUND (exact). Closest: NCIT:C74780 "Adrenocorticotropic Hormone Measurement" | |
| Corticotropin | NCIT:C2282 | Corticotropin |
| Topiramate | NCIT:C47764 | Topiramate |
| Perampanel | NCIT:C75029 | Perampanel |
| Zonisamide | NCIT:C47790 | Zonisamide |
| Vigabatrin | NCIT:C87611 | Vigabatrin |
| Epilepsy Surgery | NOT FOUND (0 results) | |
| Neurosurgical Procedure | NCIT:C15656 | Neurosurgical Procedure |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |
| Electroencephalography | NCIT:C38054 | Electroencephalography |
| Magnetic Resonance Imaging | NCIT:C16809 | Magnetic Resonance Imaging |
| Physical Therapy | NCIT:C15302 | Physical Therapy |
| Speech Therapy | NOT FOUND (exact). Closest: NCIT:C19177 "Speech Therapist" | |

**CHEBI** (`ontology=chebi`)

| Query | CURIE | Exact label |
|---|---|---|
| valproic acid | CHEBI:39867 | valproic acid |
| topiramate | CHEBI:63631 | topiramate |
| perampanel | CHEBI:71013 | perampanel |
| zonisamide | CHEBI:10127 | zonisamide |
| 3,5-dihydroxyphenylglycine (DHPG) | CHEBI:29474 | Not an exact match. Label is "(S)-3,5-dihydroxyphenylglycine" |
| L-glutamic acid | CHEBI:16015 | L-glutamic acid |
| retinoic acid | CHEBI:26536 | retinoic acid |

**NCBITaxon** (`ontology=ncbitaxon`)

| Query | CURIE | Exact label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |

**MONDO check**

- MONDO:0859162 is confirmed, with label "neurodevelopmental disorder with infantile epileptic spasms". The same URI and label also appear in the EFO and PRIDE ontologies.

**HGNC**

- NCDN: HGNC:17597, symbol NCDN, approved name "neurochondrin". Source: https://rest.genenames.org/fetch/symbol/NCDN
- GRM5: HGNC:4597, symbol GRM5, approved name "glutamate metabotropic receptor 5". Source: https://rest.genenames.org/fetch/symbol/GRM5
- WebFetch cannot send the Accept: application/json header. The REST endpoints returned XML, but the records are complete. The gene-symbol-report HTML page was not fetched.

**Notes**

- Exact-match gaps: "regulation of metabotropic glutamate receptor signaling pathway", "excitatory neuron", "hippocampus", "Adrenocorticotropic Hormone", "Speech Therapy", "Intellectual disability, mild/moderate/severe" (HP labels are worded "Mild/Moderate/Severe intellectual disability"), and "Reading disability".
- Epilepsy Surgery returned zero results for NCIT. Neurosurgical Procedure is the NCIT:C15656 fallback.

The Norbin review and the correction notice are back. The correction confirms that Family 2's variant is p.Arg478Gln. I'm still waiting on the ontology and database lookups.

Ontology IDs are back. Now only waiting on the ClinVar, GenCC and UniProt lookup.

## NCDN database facts (human, NCBI Gene 23154)

### Source status
- **NCBI Gene page** (https://www.ncbi.nlm.nih.gov/gene/23154): **failed**. HTTP 200, but the response was a reCAPTCHA "Checking your browser" page with no gene data. Exon count and the NCBI summary text were not obtained. I did not retry.
- **ClinVar** (eutils esearch and esummary): partial. The esummary output was too large to read in full, so the list below is incomplete.
- **GenCC**: **failed**. search.thegencc.org returned a 301 to https://thegencc.org/genes/NCDN, which returned HTTP 404. No GenCC classifications were obtained.
- **gnomAD**: **failed**. The gene page (https://gnomad.broadinstitute.org/gene/ENSG00000020129) returned only a JavaScript shell with no data. The API (https://gnomad.broadinstitute.org/api) returned HTTP 400. No pLI, LOEUF or missense Z was obtained.
- **UniProt**, **MGI** and **PanelApp**: fetched successfully (URLs below).

### 1. Gene and protein (UniProt Q9UBB6, MGI, PanelApp)
- **Names:** neurochondrin; synonym KIAA0607; HGNC:17597; OMIM 608458 (gene) and 619373 (NEDIES). Source: UniProt, PanelApp.
- **Location:** 1p34.3. GRCh38 chr1:35557456-35567274 (+) per MGI; PanelApp gives 1:35557473-35567274 (GRCh38). Source: MGI, PanelApp, ClinVar (band 1p34.3).
- **Ensembl:** ENSG00000020129. MANE Select is ENST00000373243.7 / ENSP00000362340.2 / NM_014284.3 / NP_055099.1. Source: UniProt DR lines.
- **Exon count:** not obtained.
- **Protein length:** 729 aa, 78,864 Da (UniProt, reviewed entry, sequence version 1).
- **RefSeq isoforms** (from UniProt cross-references):
  - NM_014284.3 → NP_055099.1 (isoform 1, MANE Select)
  - NM_001014839.2 → NP_001014839.1 (isoform 1)
  - NM_001014841.2 → NP_001014841.1 (isoform 2; UniProt feature VSP_032315 removes residues 1-17)
- **Function (UniProt, citing PMID 33711248 and 16945926):** probably involved in nervous-system signal transduction. It increases cell-surface localization of GRM5/mGluR5, negatively regulates CaMK2 phosphorylation, interacts with MCHR1, and may have roles in bone metabolism and neurite outgrowth.
- **Subcellular location (UniProt):** cytosol (PMID 23687301). Endosome membrane, dendrite and postsynapse are listed by similarity. Palmitoylated; endosome localization requires palmitoylation.
- **Tissue specificity (UniProt):** "Abundantly expressed in whole adult brain" and in all brain regions examined. Weak expression in ovary, testis, fetal brain and small intestine. HPA (cross-referenced in UniProt) lists "Tissue enriched (brain)". Bgee lists expression in middle frontal gyrus and 133 other cell types or tissues.
- **GO terms (UniProt):** cytosol GO:0005829; dendrite GO:0030425; endosome membrane GO:0010008; membrane GO:0016020; neuronal cell body GO:0043025; perikaryon GO:0043204; postsynapse GO:0098794; neuron projection development GO:0031175; regulation of neuronal synaptic plasticity GO:0048168. No molecular function terms are listed.
- **Disease (UniProt):** NEDIES (MIM 619373), described as autosomal dominant. Onset of frequent epileptic spasms in the first year of life, with global developmental delay, poor speech and variable growth and myelination features. Source PMID 33711248 (Fatima et al., AJHG 2021). UniProt also cross-references Orphanet 88616 (autosomal recessive non-syndromic intellectual disability).

### 2. ClinVar
- **Total:** 164 records for NCDN[gene] (esearch count).
- **P/LP search:** the query `NCDN[gene] AND (pathogenic OR likely pathogenic)` returned 18 IDs. The query is loose: some hits are Likely benign or VUS.
- **VUS total across the 164 records:** not determined. Of the records I read, 12 were VUS and 12 were Likely benign. Unread records remain.

Records read verbatim (esummary):
- **3363194**, NM_014284.3(NCDN):c.1598C>T (p.Pro533Leu): **Likely pathogenic**, single submitter, trait NEDIES (OMIM 619373).
- **1684580**, c.216dup (p.Arg73fs): **Likely pathogenic**, no assertion criteria, trait NEDIES.
- **2672311**, large inversion (1p35.1-31.3): Likely pathogenic, trait bilateral polymicrogyria. Not NCDN-specific.
- **1808707**, GRCh37 1p34.3 (chr1:35104233-37357913) copy-number loss: **Pathogenic**, trait not provided.
- **1526762**, GRCh37 1p35.1-33 copy-number gain: **Pathogenic**, trait not specified. Large region.
- **2248408**, c.565G>A (p.Gly189Ser): **Uncertain significance**, multiple submitters, traits include NEDIES.
- **1805253**, c.646C>T (p.Pro216Ser): **Likely benign**, trait NEDIES.

Records read only in the model-extracted summary (not verbatim; treat as unverified):
- **984912**, c.1297G>C (p.Glu433Gln): Likely pathogenic, 2024/12/12, NEDIES.
- **984913**, c.1433G>A (p.Arg478Gln): Pathogenic, 2024/12/12, NEDIES.
- **984914**, c.1492T>C (p.Trp498Arg): Pathogenic, 2024/12/12, NEDIES.
- **984915**, c.1955C>T (p.Pro652Leu): Pathogenic, 2024/12/12, NEDIES.
- **1320191**, c.990dup (p.Glu331fs): Likely pathogenic, 2021/10/02, NEDIES.
- **625764**: GRCh37 1p35.1-34.3 region, Pathogenic, not provided.
- **442387**: GRCh37 1p36.33-q44 region, Pathogenic.

Not found: p.Arg478Glu. The four NEDIES variants in the request (Gln433, Gln478, Arg498, Leu652 in UniProt numbering) match the ClinVar summary entries above (Glu433Gln, Arg478Gln, Trp498Arg, Pro652Leu). UniProt annotates these as NEDIES variants from PMID 33711248.

Unread: UIDs 442386, 395434, 149963, 148904 (P/LP search), and 4277995, 4079368, 4079367, 4056641, 3583660, 3384793, 3370494, 3068248, 3067994, 2689542, 2461748, 2434074, 2434073, 2434072, 1333436 (NEDIES search). Some of these may be the remaining NEDIES variants.

### 3. PanelApp (https://panelapp.genomicsengland.co.uk/api/v1/genes/NCDN/)
- **DDG2P** (panel 484, v8.3): confidence_level 3, evidence "DD-Gene2Phenotype" and "Expert Review Green". Phenotypes: "NCDN-associated neurodevelopmental disorder with seizures (monoallelic)" and "(biallelic)". Inheritance: MONOALLELIC, autosomal or pseudoautosomal, imprinted status unknown. Publication PMID 33711248.
- **Early onset or syndromic epilepsy** (panel 402, v9.106): confidence_level 2 (amber), "Expert Review Amber". Phenotypes: intellectual disability, epilepsy.
- **Intellectual disability** (panel 285, v11.112): confidence_level 3 (green), "Expert Review Green". Phenotypes: intellectual disability, epilepsy.

### 4. Mouse Ncdn (MGI:1347351, https://www.informatics.jax.org/marker/MGI:1347351)
- Mouse NCBI Gene 26562. Chr4 (GRCm39) 126637548-126647203, minus strand.
- **Alleles:** 13 alleles in total (targeted 6, gene trap 4, chemically induced 2, radiation induced 1).
- **Phenotypes:** 18 phenotypes from 4 alleles on 4 backgrounds. MGI summary: "Targeted inactivation of this gene results in early embryonic lethality in the homozygous state and impaired chondrocyte proliferation and differentiation in the heterozygous state." Gene-trap mutation gave lacrimal gland hypertrophy.
- MGI lists the human ortholog synonym as "NEDIES".

### Final URLs read
- https://rest.uniprot.org/uniprotkb/Q9UBB6.txt (read)
- https://www.informatics.jax.org/marker/MGI:1347351 (read)
- https://panelapp.genomicsengland.co.uk/api/v1/genes/NCDN/ (read)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NCDN[gene]&retmax=200 (read)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NCDN[gene]+AND+(pathogenic[clinsig]+OR+likely+pathogenic[clinsig]+OR+likely_pathogenic[clinsig])&retmax=200 (read; the field tag clinsig was not recognised, so the query matched free-text terms)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=NCDN[gene]+AND+(Gln433Gln+OR+Glu433Gln+OR+Gln478+OR+Arg478+OR+Trp498Arg+OR+Pro652Leu+OR+NEDIES+OR+infantile+epileptic+spasms)&retmax=200 (read)
- ClinVar esummary for the 164-ID list, the 33-ID list and the 16-ID list (read, partly summarised)
- Failed: https://www.ncbi.nlm.nih.gov/gene/23154 (reCAPTCHA page), https://thegencc.org/genes/NCDN (404), https://gnomad.broadinstitute.org/gene/ENSG00000020129 (JS shell), https://gnomad.broadinstitute.org/api (400)

# Neurodevelopmental Disorder with Infantile Epileptic Spasms (NEDIES; NCDN-related): research report

**Scope.** This report covers MONDO:0859162 (neurodevelopmental disorder with infantile epileptic spasms), OMIM #619373. The causal gene is **NCDN**, which encodes neurochondrin (also called Norbin). Identifiers: HGNC:17597 (NCDN), OMIM gene 608458, NCBI Gene 23154, chromosome 1p34.3. This is not one of the other "infantile spasms" disorders (DEE1/ARX and others).

**Evidence base.** The disease rests on one primary human study plus its 2022 correction: Fatima et al., *Am J Hum Genet* 2021, PMID 33711248, PMC8059333 (six patients), and the correction notice PMID 35245475, PMC8948155. Searches in this session found no later case series. Mechanistic data come mostly from mouse and cell work on Ncdn/Norbin. Many sections below are therefore marked "no data."

**Limits of this session's retrieval.**
- The OMIM pages returned HTTP 403. OMIM content is quoted through NCBI MedGen.
- gnomAD, GenCC and the NCBI Gene page could not be retrieved.
- Some ClinVar records were seen only in machine-summarised form. They are flagged below.

---

## 1. Disease information

**Overview.** MedGen reproduces OMIM's description ([MedGen 1781627](https://www.ncbi.nlm.nih.gov/medgen/1781627)):
- NEDIES "is characterized by onset of severe and frequent epileptic spasms within the first year of life."
- Affected individuals have "global developmental delay with delayed walking and poor or absent speech."
- More variable features "may include poor overall growth, high-arched palate, and delayed myelination on brain imaging."

KEGG describes it as "characterized by variable degrees of developmental delay, intellectual disability, and seizures," noting that "mutations in the NCDN gene, encoding neurochondrin which is an adaptor protein for G-coupled receptors, have been associated with this disorder" ([KEGG H02892](https://www.kegg.jp/entry/H02892)).

**How OMIM scopes the entry.** In an OMIM snippet retrieved by search, the entry is said to be caused by heterozygous mutation in NCDN. It also mentions a milder phenotype in three Pakistani siblings homozygous for E433Q (rare seizures), and a French patient with a heterozygous variant and no seizures ([OMIM 619373](https://omim.org/entry/619373), seen only as a search snippet).

**Identifiers**

| System | ID |
|---|---|
| MONDO | MONDO:0859162 (neurodevelopmental disorder with infantile epileptic spasms), confirmed via OLS |
| OMIM | #619373 (phenotype); *608458 (NCDN) |
| UMLS/MedGen | C5543538 / UID 1781627 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1781627)) |
| ICD-11 | LD90.Y, a residual "other specified" category, per [KEGG H02892](https://www.kegg.jp/entry/H02892) |
| KEGG | H02892 |
| Orphanet | No disease-specific ORPHA code found. UniProt cross-references the broader ORPHA:88616 (autosomal recessive non-syndromic intellectual disability) ([UniProt Q9UBB6](https://rest.uniprot.org/uniprotkb/Q9UBB6.txt)) |
| ICD-10, MeSH | No specific code found. Generic epilepsy or infantile-spasms codes would apply |

**Synonyms.**
- NEDIES.
- NCDN-associated neurodevelopmental delay, intellectual disability and epilepsy.
- In DDG2P: "NCDN-associated neurodevelopmental disorder with seizures (monoallelic)" and "(biallelic)" ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/NCDN/)).

**Data source type.** All of the information comes from published individual-patient case descriptions (six patients, four families) and aggregated resources built on them (OMIM, MedGen/HPO, KEGG, UniProt). No EHR or registry data exist.

---

## 2. Etiology

**Causal factors.** The cause is purely genetic: germline missense variants in NCDN. The abstract of Fatima et al. ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)) concludes that "bi-allelic and de novo variants in NCDN cause a clinically variable form of neurodevelopmental delay and epilepsy."

There are two genetic routes:
- **Monoallelic (de novo heterozygous).** Three unrelated patients: p.Arg478Gln (corrected from p.Arg478Glu), p.Trp498Arg and p.Pro652Leu.
- **Biallelic (homozygous).** p.Glu433Gln in three siblings from a consanguineous Pakistani family.

The infantile epileptic spasms phenotype that gives the disease its name was seen only in the de novo p.Trp498Arg and p.Pro652Leu patients ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

**Genetic risk factors.**
- The causal variants are listed in Section 4.
- Parental consanguinity applies to the recessive form (Family 1's parents were first cousins).
- No susceptibility loci or modifier genes have been reported.

**Environmental risk factors.** None are known. Fever triggered seizures in two homozygous siblings, but this is a seizure trigger, not a disease cause ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

**Protective factors.** None are reported, genetic or environmental.

**Gene–environment interactions.** None are reported. CTD and GxE resources do not cover this disease.

---

## 3. Phenotypes

The cohort has n = 6 ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/), Table 1, with the correction in [PMC8948155](https://pmc.ncbi.nlm.nih.gov/articles/PMC8948155/)). Frequencies are counts out of 6. The full disease-defining phenotype (spasms) occurs in 2 of 6.

| Phenotype | HPO term | Frequency | Onset / severity / course | Notes |
|---|---|---|---|---|
| Global developmental delay / neurodevelopmental delay | HP:0001263 (Global developmental delay) | 6/6 | Noticed at 1 mo to 4 y | Severe in the p.Pro652Leu patient; mild in the homozygous siblings |
| Intellectual disability | HP:0001256 (Mild intellectual disability); HP:0002342 (Moderate intellectual disability); HP:0010864 (Severe intellectual disability) | 6/6 (mild 4, moderate 1, severe 1) | Lifelong, static | Moderate = p.Trp498Arg; severe = p.Pro652Leu |
| Epileptic spasms | HP:0011097 (Epileptic spasm); HP:0012469 (Infantile spasms) | 2/6 | Infancy | About 50/day (p.Trp498Arg) and about 5/day (p.Pro652Leu) before treatment |
| Hypsarrhythmia | HP:0002521 (Hypsarrhythmia) | 2/6 | At 4 mo (p.Trp498Arg) and 1 y (p.Pro652Leu) | EEG finding |
| Focal-onset seizures | HP:0007359 (Focal-onset seizure) | 1/6 | Infancy | p.Trp498Arg |
| Myoclonic seizures | HP:0032794 (Myoclonic seizure) | 1/6 | Infancy/childhood | p.Pro652Leu |
| Generalized seizures | HP:0002197 (Generalized-onset seizure) | 1/6 | 1–2 per month | Homozygous sibling F1:II.1 |
| Febrile seizures | HP:0002373 (Febrile seizure (within the age range of 3 months to 6 years)) | 2/6 | Rare | Homozygous siblings F1:II.2 and F1:II.3 |
| Any seizures | — | 5/6 | — | F2 (p.Arg478Gln) had no seizures |
| EEG abnormality, non-specific | HP:0002353 (EEG abnormality) | 3/6 "slightly abnormal" | — | Homozygous siblings |
| Delayed walking | HP:0031936 (Delayed ability to walk) | About 4/6 | Walked at 3 y and 5 y; one did not walk at 5 y | — |
| Speech delay / absent speech | HP:0000750 (Delayed speech and language development); HP:0001344 (Absent speech) | Delay in most; absent speech 1/6 (p.Pro652Leu at 5 y) | — | F2 had "profound speech problems" at 13 y. The homozygous siblings later had normal speech |
| Learning difficulties | HP:0001328 (Specific learning disability) | 4/6 | School age | Reading and writing difficulties |
| Short stature / poor growth | HP:0004322 (Short stature) | 4/6 (≤ −2.5 SD) | Childhood | Three homozygous siblings plus p.Pro652Leu (−3.2 SD) |
| Small head circumference | HP:0000252 (Microcephaly) | 2/6 below −2 SD (−2.8 and −2.6 SD) | — | Homozygous sisters only; others −0.8 to −1.6 SD |
| Delayed CNS myelination | HP:0002188 (Delayed CNS myelination) | 1/3 imaged | Infancy | p.Trp498Arg; the other imaged patients had normal brain structure |
| High-arched palate | HP:0000218 (High palate) | 1/6 | Congenital | p.Trp498Arg |
| Esotropia, hypertelorism, epicanthus | HP:0000565 (Esotropia); HP:0000316 (Hypertelorism); HP:0000286 (Epicanthus) | 1/6 each | — | p.Pro652Leu |

Vision and hearing were normal in all six. Autism and other behavioural features were not reported in the parts of the paper read.

The MedGen/HPO clinical synopsis lists:
- Byzanthine arch palate
- Epicanthal fold
- Esotropia
- Hypertelorism
- Delayed ability to walk
- Delayed articulatory and language development
- Delayed CNS myelination
- Epileptic spasms
- Focal onset epileptic seizure
- Intellectual disability
- Myoclonic epileptic seizure
- Short stature

([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1781627))

**Quality of life.** No QoL instrument data (EQ-5D, SF-36) exist. Impact can be inferred from the phenotypes:
- High-frequency spasms needing ACTH or surgery.
- Inability to walk or speak in the most severe case.
- Lifelong intellectual disability requiring educational support.

---

## 4. Genetic and molecular information

**Gene.**
- NCDN, HGNC:17597, at 1p34.3, GRCh38 chr1:35,557,456–35,567,274 (+).
- MANE Select transcript NM_014284.3 / NP_055099.1 (ENST00000373243.7).
- Protein: 729 aa, 78.9 kDa. A 712-aa isoform lacks residues 1–17 ([UniProt Q9UBB6](https://rest.uniprot.org/uniprotkb/Q9UBB6.txt)).

**Constraint.** Reported by Fatima et al. ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)):
- Missense Z = 3.76, observed/expected 0.51.
- RVIS = −1.77, "among the 4.2% most intolerant human genes."
- pLI and LOEUF were not retrieved because the gnomAD page did not load.

**Pathogenic variants** (NM_014284.3)

| Variant | Inheritance | Phenotype | ClinVar | Functional data |
|---|---|---|---|---|
| c.1297G>C p.(Glu433Gln) | Homozygous (AR) | Mild ID, rare or febrile seizures | VCV 984912, Likely pathogenic* | Failed neurite rescue; ERK response reportedly preserved* |
| c.1433G>A p.(Arg478Gln), originally published as p.Arg478Glu | De novo heterozygous | Mild ID, speech disorder, no seizures | VCV 984913, Pathogenic* | Failed neurite rescue |
| c.1492T>C p.(Trp498Arg) | De novo heterozygous | Infantile spasms, hypsarrhythmia, moderate ID, delayed myelination | VCV 984914, Pathogenic* | Failed neurite rescue; reduced mGluR5→ERK signalling |
| c.1955C>T p.(Pro652Leu) | De novo heterozygous | Infantile spasms, myoclonus, severe ID, non-ambulatory | VCV 984915, Pathogenic* | Failed neurite rescue; reduced mGluR5→ERK signalling |

\*These ClinVar classifications were read from a machine-summarised extract of ClinVar esummary output and should be checked against ClinVar.

Other ClinVar records were read directly:
- c.1598C>T p.(Pro533Leu): Likely pathogenic, NEDIES, single submitter (VCV 3363194).
- c.216dup p.(Arg73fs): Likely pathogenic, NEDIES, no assertion criteria (VCV 1684580).
- c.565G>A p.(Gly189Ser): VUS.

A further frameshift, c.990dup p.(Glu331fs), was reported as Likely pathogenic in the summarised output only. ClinVar holds 164 NCDN records in total.

Truncating variants have been submitted as pathogenic for NEDIES. This is not yet clearly reconciled with the missense-only published cohort.

**Variant class and conservation.**
- All published variants are missense.
- phastCons is 1.0 for the three de novo variants and 0.884 for c.1297G.
- MetaDome rates p.Arg478, p.Trp498 and p.Pro652 as "intolerant" and p.Glu433 as "slightly tolerant."
- p.Glu433Gln was predicted tolerated by SIFT and benign by PolyPhen-2 ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).
- gnomAD allele frequencies were not retrieved.

**Origin.** All variants are germline. Three are reported de novo.

**Functional consequence.**
- All four variants failed to rescue neurite length and number in NCDN-knockout SH-SY5Y cells.
- p.Trp498Arg and p.Pro652Leu "showed markedly reduced levels" of DHPG/mGluR5-induced ERK1/2 phosphorylation.
- The abstract states that two variants "associated with severe neurodevelopmental features and epilepsy, were unable to restore mGluR5-induced ERK phosphorylation."
- NCDN-depleted cells showed "altered membrane potential and impaired action potentials at repolarization" ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)).

The functional class (loss of function in the recessive allele; dominant-negative or hypomorphic effect for the de novo alleles) has not been resolved. The authors' discussion of this could not be read verbatim.

**Modifier genes and epigenetics.** None are reported.

**Chromosomal abnormalities.** ClinVar contains large 1p34.3 copy-number losses that span NCDN and are classified as pathogenic (e.g., VCV 1808707). They are not specific to NEDIES. Whether NCDN haploinsufficiency alone causes the disease is unresolved.

---

## 5. Environmental information

No environmental, lifestyle or infectious cause is known. Fever can provoke seizures in the homozygous form ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. A germline NCDN missense variant (biallelic p.Glu433Gln, or de novo p.Arg478Gln, p.Trp498Arg or p.Pro652Leu) **results in** an altered neurochondrin. The protein has no catalytic activity and acts as a curved, HEAT-repeat-like α-helical GPCR adaptor ([Chetwynd et al. 2023, PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)). *Demonstrated in humans (genetics).*
2. The altered protein **leads to** loss of NCDN's normal adaptor function in neurons. NCDN is brain-enriched and somatodendritic, sits on Rab5 endosomes when palmitoylated, and is highly expressed in maturing excitatory neurons of fetal cortex ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/); [PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)). *Inferred from expression data.*
3. Branch A, mGluR5 signalling: loss of NCDN **results in** less mGluR5 at the cell surface and weaker signalling. Norbin "physically interacts with mGluR5 in vivo, increases the cell surface localization of the receptor, and positively regulates mGluR5 signaling" ([Wang et al. 2009, PMID 20007903](https://www.pubmed.gov/20007903/)). The p.Trp498Arg and p.Pro652Leu variants **lead to** failed restoration of mGluR5-induced ERK1/2 phosphorylation (in vitro, [PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)). In forebrain Norbin knockout mice this **results in** impaired hippocampal synaptic plasticity and LTP ([PMID 20007903](https://www.pubmed.gov/20007903/)).
4. Branch B, CaMKII: loss of NCDN **leads to** loss of its brake on CaMKII Thr286 phosphorylation. Neurochondrin "is a negative regulator of Ca(2+)/calmodulin-dependent protein kinase II phosphorylation and essential for the spatial learning process" ([PMID 15790563](https://pubmed.ncbi.nlm.nih.gov/15790563/), mouse).
5. Branch C, neuronal maturation and excitability: NCDN depletion **results in** reduced neurite outgrowth and abnormal membrane potential and action-potential repolarization (SH-SY5Y, [PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)). It also reduces adult hippocampal neurogenesis through a niche effect (mouse, [PMID 26195764](https://www.pubmed.gov/26195764/)).
6. Branches A–C together **lead to** cortical network hyperexcitability and abnormal circuit maturation. *This is inferred.* It is supported by the finding that "nervous system-specific homozygous gene disruption resulted in epileptic seizure" ([PMID 15790563](https://pubmed.ncbi.nlm.nih.gov/15790563/)).
7. These changes **result in** the clinical picture:
   - Epileptic spasms with hypsarrhythmia, plus focal or myoclonic seizures in severe de novo cases.
   - Global developmental delay and intellectual disability, speech delay, and delayed walking.
   - Milder disease with rare febrile seizures in the homozygous p.Glu433Gln form.

   How genotype determines severity is unexplained. One hypothesis is that variants in the mGluR5-interacting region (p.Trp498, p.Pro652) cause more severe disease. Short stature and delayed myelination have no established mechanism.

### Checklist detail

**Molecular pathways and binding partners.** Reviewed in [PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/):
- Group I mGluR (mGluR5, mGluR1) signalling, giving ERK1/2 activation.
- CaMKII signalling.
- Binding to the C-terminal tails of many GPCRs (35 of 55 tested), including MCHR1, OX1, CXCR4 and C5a1.
- Binding to P-Rex1 (Rac GEF), the PKA RIIα subunit, Dia1 and phosphatidic acid.

**Protein dysfunction.** These are missense changes in a non-globular helical-repeat adaptor. The main defect is likely impaired binding to partners. The structural effect of each variant has not been determined.

**Suggested GO terms**
- GO:0007216 (G protein-coupled glutamate receptor signaling pathway)
- GO:0070374 (positive regulation of ERK1 and ERK2 cascade)
- GO:0072659 (protein localization to plasma membrane)
- GO:0010801 (negative regulation of peptidyl-threonine phosphorylation)
- GO:0031175 (neuron projection development)
- GO:0048167 (regulation of synaptic plasticity)
- GO:0060291 (long-term synaptic potentiation)
- GO:0048168 (regulation of neuronal synaptic plasticity), from UniProt annotation

**Suggested CL terms**
- CL:0000679 (glutamatergic neuron), standing in for the "maturing excitatory neurons" described in the paper.
- CL:0000598 (pyramidal neuron).
- CL:0000540 (neuron).

**Not reported for this disease.** Metabolic, immune, tissue-damage and epigenetic mechanisms. Myeloid Norbin regulates neutrophil GPCRs in mice, but this has no known role in NEDIES.

**Molecular profiling.** The only data are fetal-cortex single-cell transcriptomes showing NCDN expression in maturing excitatory neurons ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)). No patient transcriptomic, proteomic or metabolomic data exist.

---

## 7. Anatomical structures affected

**Organ and system.**
- Primary: the central nervous system, UBERON:0000955 (brain), particularly UBERON:0000956 (cerebral cortex) and UBERON:0001890 (forebrain).
- Hippocampus: high NCDN expression and the mouse LTP and neurogenesis phenotypes involve it. A specific UBERON label was not confirmed (the closest found was UBERON:0003881 (CA1 field of hippocampus)).
- White matter: UBERON:0002316 (white matter), because of delayed myelination in one patient.
- Secondary: growth (short stature) and eye alignment (esotropia).

**Cells.**
- Neurons (CL:0000540 (neuron)), especially excitatory or glutamatergic neurons (CL:0000679 (glutamatergic neuron)).
- NCDN is absent from glia ([PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)).
- In heterozygous knockout mice, NCDN affects chondrocytes (CL:0000138 (chondrocyte)) ([MGI summary; PMID 14559245](https://pubmed.ncbi.nlm.nih.gov/14559245/)). Whether this is relevant to human short stature is speculative.

**Subcellular** (GO cellular component; [UniProt](https://rest.uniprot.org/uniprotkb/Q9UBB6.txt)):
- Cytosol.
- GO:0030425 (dendrite).
- Endosome membrane.
- Postsynapse. Postsynaptic density (GO:0014069 (postsynaptic density)) and dendritic spine (GO:0043197 (dendritic spine)) are plausible, based on nanoscopic spine localization, PMID 24670218, as cited in the review.

**Laterality.** Bilateral and diffuse. Spasms with hypsarrhythmia are a generalized EEG pattern.

---

## 8. Temporal development

**Onset.**
- Infantile in severe de novo cases: neurodevelopmental onset at 1 mo and 4 mo, hypsarrhythmia at 4 mo and 1 y.
- Later in milder cases: about 2.5 y (p.Arg478Gln) and about 4 y (homozygous siblings).
- OMIM/MedGen: spasms begin "within the first year of life" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1781627)).

**Course.**
- Static, lifelong neurodevelopmental impairment. No regression or neurodegeneration has been reported.
- Seizures can respond to treatment. Both spasms patients became seizure-free, one after ACTH plus zonisamide and one after neurosurgery.
- Some milder patients improved developmentally; the homozygous siblings had normal speech by 14–16 y ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

**Critical period.** Infancy, when epileptic spasms with hypsarrhythmia occur. This inference comes from general infantile-spasms practice and has no NCDN-specific data behind it.

**Formal staging and natural-history data.** None exist.

---

## 9. Inheritance and population

**Inheritance.** Two patterns are reported:
- **Autosomal dominant via de novo variants** (HP:0000006 (Autosomal dominant inheritance)). This is the pattern used by OMIM, UniProt and DDG2P (MONOALLELIC).
- **Autosomal recessive** (HP:0000007 (Autosomal recessive inheritance)). One consanguineous family, milder phenotype ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/); [PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/NCDN/)).

**Penetrance and expressivity.**
- Expressivity is highly variable, from mild ID without seizures to severe DEE-like disease.
- Penetrance of the published variants appears complete: no unaffected carriers of the de novo variants are known. The heterozygous parents and the unaffected sibling in the recessive family are unaffected.
- Anticipation, germline mosaicism and founder effects are not reported.

**Epidemiology.**
- Six published patients from four families of Pakistani, French, Chinese and Japanese origin.
- Sex: 3 male, 3 female.
- Prevalence and incidence: unknown (ultra-rare).
- Carrier frequency: not determined (gnomAD not retrieved).

---

## 10. Diagnostics

**Genetic testing.** The diagnosis is molecular.
- Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) identified all published cases. Trio exome sequencing is appropriate for de novo variants; the consanguineous family was solved with exome sequencing plus homozygosity analysis ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).
- Gene panels: NCDN is on Genomics England PanelApp panels for Intellectual disability (green), DDG2P (green) and Early onset or syndromic epilepsy (amber) ([PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/NCDN/)). Commercial epilepsy panels may or may not include it.
- Chromosomal microarray detects 1p34.3 deletions, but their relevance to NEDIES is unclear.
- Karyotype, FISH, mtDNA testing and repeat-expansion testing have no role.

**EEG** (NCIT:C38054 (Electroencephalography)). Hypsarrhythmia in the spasms patients; "slightly abnormal" EEGs in the milder form.

**MRI** (NCIT:C16809 (Magnetic Resonance Imaging)). Structurally normal or showing delayed myelination.

**Laboratory and biomarkers.** No disease-specific biochemical biomarker exists.

**Differential diagnosis.** Other monogenic causes of infantile epileptic spasms syndrome and DEE. Examples from the searches: SETD1A, SPTBN1 and CHD3 case reports ([PMC10620521](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10620521/), [PMC12385928](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12385928/), [PMC12173265](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12173265/)). Structural, metabolic and acquired causes of spasms should also be considered.

Anti-neurochondrin antibody cerebellar degeneration is an autoimmune disorder of the same protein. It is a different disease: adult-onset, rapidly progressive cerebellar ataxia ([Miske et al. 2017, *Neurol Neuroimmunol Neuroinflamm* 4:e307, MEDLINE mdl-27957508](https://pmc.ncbi.nlm.nih.gov/articles/PMC5141526)).

**Screening.** No newborn or carrier screening exists. Targeted testing of relatives is possible in the recessive family.

---

## 11. Outcome and prognosis

**Survival.** No deaths were reported. The oldest patients were 14–16 y at last exam. Life expectancy is unknown.

**Morbidity.** Lifelong intellectual disability, ranging from mild to severe. In the most severe case: absent speech and inability to walk at 5 y. In mild cases: learning difficulties and short stature.

**Seizure outcome.** Both spasms patients became seizure-free, after ACTH plus zonisamide (p.Pro652Leu) or after neurosurgery that followed failure of valproate, topiramate, perampanel and ACTH (p.Trp498Arg) ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

**Prognostic factors (tentative).** Genotype: de novo variants affecting mGluR5–ERK signalling (p.Trp498Arg, p.Pro652Leu) occurred with the severe spasms phenotype. This rests on n = 2.

**QoL data.** None.

---

## 12. Treatment

There is no disease-specific therapy. The treatments below were reported in the six patients ([PMC8059333](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059333/)).

| Treatment | NCIT / CHEBI | Use and outcome |
|---|---|---|
| Valproic acid | NCIT:C29536 (Valproic Acid); CHEBI:39867 (valproic acid) | Two homozygous siblings; also tried in p.Trp498Arg |
| Corticotropin (ACTH) | NCIT:C2282 (Corticotropin) | p.Trp498Arg (not sufficient alone); p.Pro652Leu (seizure-free together with zonisamide) |
| Zonisamide | NCIT:C47790 (Zonisamide); CHEBI:10127 (zonisamide) | p.Pro652Leu, seizure-free |
| Topiramate | NCIT:C47764 (Topiramate); CHEBI:63631 (topiramate) | p.Trp498Arg, insufficient |
| Perampanel | NCIT:C75029 (Perampanel); CHEBI:71013 (perampanel) | p.Trp498Arg, insufficient |
| Epilepsy neurosurgery | NCIT:C15656 (Neurosurgical Procedure) | p.Trp498Arg, seizure-free after surgery. The type of surgery was not stated in the text read |

**Other first-line spasms treatment.** Vigabatrin (NCIT:C87611 (Vigabatrin)) is standard for infantile spasms generally. It was not reported in NCDN patients.

**Supportive care.** Physical therapy (NCIT:C15302 (Physical Therapy)), speech and language therapy, special education, and growth monitoring. These are inferred from the phenotype; no NCDN-specific outcome data exist.

**Not available.**
- Pharmacogenomics, gene therapy, ASOs and cell therapy.
- Clinical trials: none found.
- Precision approaches: mGluR5-directed modulation is a theoretical idea suggested by the mechanism and has not been tested.

---

## 13. Prevention

- **Primary prevention.** Not applicable for de novo cases. For the recessive form, carrier testing in at-risk relatives and prenatal or preimplantation diagnosis are possible once the familial variants are known.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)):
  - De novo dominant cases: recurrence risk is low but not zero, because parental germline mosaicism is possible.
  - Recessive form: 25% recurrence risk per pregnancy.
- **Secondary prevention.** Early genetic diagnosis and rapid treatment of infantile spasms. This is general infantile-spasms practice.
- **Tertiary prevention.** Seizure control and developmental therapies.
- Vaccination, public-health and environmental measures do not apply.

---

## 14. Other species and natural disease

- No naturally occurring NCDN disease was found in animals (OMIA not searched in depth).
- Orthologs:
  - Mouse *Ncdn*: MGI:1347351, NCBI Gene 26562, chr4 (NCBITaxon:10090 (Mus musculus)).
  - Rat Norbin was first identified as a gene upregulated by hippocampal LTP (NCBITaxon:10116 (Rattus norvegicus)) ([PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)).
  - The review notes an *A. thaliana* AlphaFold model (UniProt Q5E911), so the protein family is conserved beyond vertebrates.
- No zoonotic potential.

---

## 15. Model organisms

| Model | Phenotype | Relevance |
|---|---|---|
| Whole-body *Ncdn*−/− mouse; exon 3–7 replaced by lacZ/neo (MGI:2681104) | "early embryonic death between 3.5 and 6.5 dpc." Heterozygotes show possible chondrocyte differentiation defects ([Mochizuki et al., BBRC 2003, PMID 14559245](https://pubmed.ncbi.nlm.nih.gov/14559245/)) | Complete loss is incompatible with life. This supports the idea that patient alleles are hypomorphic or partial-function |
| Nervous-system conditional KO (conditional-ready allele *Ncdn^tm2Afu*, MGI:3586335) | **Epileptic seizures**, impaired spatial learning, increased CaMKII Thr286 phosphorylation, normal neuron morphology ([PMID 15790563](https://pubmed.ncbi.nlm.nih.gov/15790563/)) | Best match to the human epilepsy and ID phenotype |
| Postnatal forebrain conditional KO (Norbin) | Reduced surface mGluR5, impaired synaptic plasticity, altered prepulse inhibition and psychostimulant responses ([Wang et al., *Science* 2009, PMID 20007903](https://www.pubmed.gov/20007903/)) | Mechanism of mGluR5 trafficking |
| Neuron-specific KO (two Cre lines) | Reduced adult hippocampal neurogenesis; depressive-like behaviour (more immobility in forced-swim and tail-suspension tests, lower sucrose preference) ([Wang et al., PNAS 2015, PMID 26195764](https://www.pubmed.gov/26195764/)) | Neurodevelopmental and behavioural features |
| Myeloid-specific KO (Ncdn^Δmye) | Raised neutrophil-driven immunity to pneumococcus, PMID 34402884 as cited in the review ([PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)) | Not relevant to the neurological disease |
| Human SH-SY5Y CRISPR NCDN KO (KO#2, KO#9) | Fewer and shorter neurites, abnormal electrophysiology. Used for variant rescue assays ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)) | In vitro test of variant function |

**Limitations of the models.**
- No knock-in mouse carries a patient variant (p.Trp498Arg, p.Pro652Leu, etc.).
- Infantile spasms and hypsarrhythmia have not been specifically modelled.
- No zebrafish, Drosophila, iPSC or organoid models were found.

**Resources.** MGI lists 13 *Ncdn* alleles, 18 phenotypes from 4 alleles ([MGI](https://www.informatics.jax.org/marker/MGI:1347351)).

---

## Key evidence quotes

- "bi-allelic and de novo variants in NCDN cause a clinically variable form of neurodevelopmental delay and epilepsy" ([PMID 33711248](https://pubmed.ncbi.nlm.nih.gov/33711248/)). Human, plus in vitro.
- "The aa substitution in individual F2: II.1 should read p.Arg478Gln, not p.Arg478Glu" ([PMID 35245475 / PMC8948155](https://pmc.ncbi.nlm.nih.gov/articles/PMC8948155/)).
- "nervous system-specific homozygous gene disruption resulted in epileptic seizure" ([PMID 15790563](https://pubmed.ncbi.nlm.nih.gov/15790563/)). Mouse.
- "Norbin, a neuron-specific protein, physically interacts with mGluR5 in vivo, increases the cell surface localization of the receptor, and positively regulates mGluR5 signaling" ([PMID 20007903](https://www.pubmed.gov/20007903/)). Mouse and in vitro.
- "the disruption of the neurochondrin/norbin gene leads to early embryonic death between 3.5 and 6.5 dpc" ([PMID 14559245](https://pubmed.ncbi.nlm.nih.gov/14559245/)). Mouse.

**Discrepancies in secondary sources**
- The 2023 Norbin review ([PMID 37503670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10586782/)) lists the patient variants as "E433Q, R478E, W652R and P652L." It uses the uncorrected R478E and appears to mis-number W498R. Use the primary paper and its correction.
- The same review places NCDN on chromosome 4. That is the mouse locus; human NCDN is at 1p34.3.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 15 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 24 |
| On topic | 8 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15790563` *(abstract only)*: "Mice with neuronal Norbin deficiency showed increased CaMKII activity in hippocampal lysates and impaired spatial learning"
  - closest text in source: "Our results showed that neurochondrin is a negative regulator of Ca(2+)/calmodulin-dependent protein kinase II phosphorylation and essential for the spatial learning process but not for the differentiation or neurite outgrowth of the neuron"
- `PMID:14559245` *(abstract only)*: "Whole-mouse knock-out is embryonic lethal"
  - closest text in source: "In homozygous (-/-) mutant mice, the disruption of the neurochondrin/norbin gene leads to early embryonic death between 3.5 and 6.5 dpc"
- `PMID:20007903`: "In mice with Norbin deficiency in postnatal forebrain, hippocampal synaptic plasticity is impaired"
  - closest text in source: "To further evaluate the role of Norbin in regulation of mGluR5 signaling, we generated Norbin conditional knockout (KO) mice (Fig.S6A and ( 26 )), with deletion of the Norbin gene specifically in the postnatal forebrain (Fig"
- `PMID:35151370` *(abstract only)*: "P402* is found in a patient with frontotemporal dementia"
  - closest text in source: "Frontotemporal dementia (FTD) is a heterogeneous clinical disorder characterized by progressive abnormalities in behavior, executive functions, personality, language and/or motricity"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:25916936` (1 mention) - Neurochondrin is an atypical RIIα-specific A-kinase anchoring protein.
  - shared terms: protein

Weighed against this report's own most characteristic terms: `ncdn`, `variant`, `gene`, `seizure`, `norbin`, `spasm`, `patient`, `disease`, `found`, `verbatim`, `phenotype`, `epileptic`, `protein`, `disability`, `epilepsy`, `infantile`, `intellectual`, `neurodevelopmental`, `homozygous`, `neuron`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 85 |
| Resolved | 79 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 69 |
| Terms named correctly | 68 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:29474` (1 mention) - the report calls it "3,5-dihydroxyphenylglycine (DHPG)"; CHEBI calls it **(S)-3,5-dihydroxyphenylglycine**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1347351` (6 mentions), reported as "read"
- `ORPHA:88616` (1 mention), reported as "autosomal recessive non-syndromic intellectual disability"
- `MGI:2681104` (1 mention)
- `MGI:3586335` (1 mention)

79 of 85 terms resolved to a current term; the rest could not be looked up either way.