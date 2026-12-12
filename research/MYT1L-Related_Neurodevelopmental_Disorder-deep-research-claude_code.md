---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T22:38:08.612584'
end_time: '2026-12-03T22:42:30.686389'
duration_seconds: 262.07
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: MYT1L-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0014678
  category: Mendelian
  causal_genes: MYT1L
  omim_id: OMIM:616521
  synonyms: autosomal dominant intellectual disability 39; intellectual disability,
    autosomal dominant type 39; MRD39; MYT1L autosomal dominant non-syndromic intellectual
    disability; autosomal dominant non-syndromic intellectual disability caused by
    mutation in MYT1L; intellectual disability, autosomal dominant 39; mental retardation,
    autosomal dominant type 39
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
  web_search_requests: 24
  num_turns: 30
  total_cost_usd: 1.3315166449999998
  session_id: 89269e9c-e6ea-406f-b629-327c55d27c6b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 45
  retrieval_calls: 43
  assistant_text_blocks: 3
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 13
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 16
  quotes_valid: 15
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC8668036
  relevance_assessed: 23
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014678
    reported_labels:
    - MONDO
    ontology_label: intellectual developmental disorder, autosomal dominant 39
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** MYT1L-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0014678 (if available)
- **Causal gene(s):** MYT1L
- **OMIM:** OMIM:616521
- **Synonyms:** autosomal dominant intellectual disability 39; intellectual disability, autosomal dominant type 39; MRD39; MYT1L autosomal dominant non-syndromic intellectual disability; autosomal dominant non-syndromic intellectual disability caused by mutation in MYT1L; intellectual disability, autosomal dominant 39; mental retardation, autosomal dominant type 39
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **MYT1L-Related Neurodevelopmental Disorder** covering all of the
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

Still gathering sources; next I'm checking PMIDs for the key mechanism and mouse-model papers.

Page fetches are being blocked, so I'm using search snippets. A few more searches, then I'll write the report.

**MYT1L-Related Neurodevelopmental Disorder (MRD39 / "MYT1L syndrome"): Disease Characteristics Report**

**Scope and limitations.** This report covers the disease defined by MONDO:0014678 and OMIM #616521. Its causal gene is ***MYT1L*** (myelin transcription factor 1-like) at 2p25.3. Here "MYT1L syndrome" means the condition caused by loss-of-function variants or deletions of MYT1L. Partial MYT1L microduplications, which are linked mainly to schizophrenia, are covered separately as a related but distinct genotype class.

Retrieval constraints:
- Direct page fetches of PubMed, Orphanet, OMIM, ClinicalTrials.gov, SFARI and HAS were refused by the network proxy. Facts below come from search-engine abstracts and snippets, plus two PMC pages read in full: PMC8668036 and PMC11702819.
- I could not retrieve the following: an Orphanet ORPHA code, ICD-10/ICD-11 codes, a MeSH descriptor, the HGNC ID, UniProt and NCBI Gene IDs, or HPO, GO, CL and UBERON term IDs. Ontology terms are therefore given as **labels only**, to be mapped to IDs during curation.
- Where a PMID was not retrieved, the paper is cited by PMC ID or DOI.
- Quotes are taken from abstract text as returned by search snippets.

---

## 1. Disease Information

**Overview.** MYT1L syndrome is an autosomal dominant neurodevelopmental disorder caused by heterozygous loss of function of *MYT1L*, either through point variants or through 2p25.3 deletions that include *MYT1L*.
- Core features: global developmental delay with speech delay, intellectual disability (ID) or learning disability, behavioural disorders (ADHD-like features, autism spectrum disorder, aggression), and overweight or obesity that is frequent but not universal. Epilepsy and microcephaly are less common.
- The largest series (Coursimault et al., *Hum Genet* 2022, **PMID 34748075**) pooled 40 new patients with 22 published patients (n = 62). Reported frequencies: "developmental delay with language delay (95%), intellectual disability (ID, 70%), overweight or obesity (58%), behavioral disorders (98%) and epilepsy (23%)". The study also noted "learning disabilities without ID (30%) and feeding difficulties during infancy (18%)" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/34748075/)).
- A French summary for general practitioners describes the symptoms as nonspecific, so diagnosis usually comes from genetic testing rather than clinical recognition ([HAS synthesis](https://www.has-sante.fr/upload/docs/application/pdf/2026-01/dir3/synthese_mg_syndrome_myt1l.pdf)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| OMIM | #616521 (intellectual disability, autosomal dominant 39) | Provided; cited by secondary sources |
| MONDO | MONDO:0014678 | Provided in the template; not independently retrieved |
| ClinGen dosage | *MYT1L*: "Sufficient Evidence for Haploinsufficiency", linked to MRD39 | Retrieved ([ClinGen](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=MYT1L)) |
| ClinGen gene–disease validity | "Syndromic complex neurodevelopmental disorder", approved by the ID/Autism Gene Curation Expert Panel on 18 Aug 2020 (classification level not shown in snippet) | Via GeneBe summary ([genebe](https://genebe.net/gene/hg38/MYT1L)) |
| French national protocol (PNDS) | "Syndrome MYT1L", HAS, January 2026 (CHU Rouen / AnDDI-Rares) | Retrieved ([HAS](https://www.has-sante.fr/jcms/p_3840763/fr/syndrome-myt1l)) |
| Orphanet, ICD-10/11, MeSH | — | **Not retrieved** |

**Synonyms.** The template lists: MRD39; autosomal dominant intellectual disability 39; mental retardation, autosomal dominant 39; and MYT1L autosomal dominant non-syndromic intellectual disability. Literature names include "MYT1L syndrome", "MYT1L-associated neurodevelopmental disorder" and "2p25.3 deletion syndrome" (the deletion form) (PMID 34748075; PMC12588991).
- Although the disease is labelled "non-syndromic" in some ontologies, the clinical literature describes a syndromic picture with obesity, behaviour problems and mild dysmorphism.

**Source of information.** The evidence is aggregated, disease-level data from case series and literature reviews (PMIDs 25232846, 28859103, 32065501, 34748075), an expert-consensus national protocol (HAS 2026), and parent-facing registries (Simons Searchlight; humandiseasegenes.nl). It is not EHR-derived.

---

## 2. Etiology

**Primary cause (genetic).** Heterozygous loss of function of *MYT1L* through one of three routes:
- De novo truncating variants (nonsense, frameshift, splice).
- Missense variants clustered in the zinc-finger domains.
- Whole- or intragenic 2p25.3 deletions.

Historical evidence:
- **Stevens et al. 2011** (*AJMG A*, **PMID 21990140**) found 2p25.3 deletions of 0.37–3.13 Mb in patients with "ID, obesity or overweight and/or a square-shaped stature" and proposed *MYT1L* as the candidate gene.
- **De Rocker et al. 2015** (*Genet Med*, **PMID 25232846**): "Complete MYT1L deletion, intragenic deletion, or duplication was observed in all sporadic patients, in addition to two patients with a de novo point mutation in MYT1L." The authors concluded the data "strongly strengthen the hypothesis that MYT1L is the causal gene."
- **Blanchet et al. 2017** (*PLoS Genet*, **PMID 28859103**) searched exomes from 4,296 parent–child trios and found 9 patients: 4 with loss-of-function and 5 with missense variants. They noted that "the smallest region of overlap for deletions at 2p25.3 contains PXDN and MYT1L."

**Genetic risk factors.** There is one causal locus. Heterozygous LoF is sufficient (ClinGen: sufficient evidence for haploinsufficiency).
- Microduplications that partly involve *MYT1L* are a separate, lower-penetrance risk factor for schizophrenia, ASD and ID (Bouassida et al., *Eur J Hum Genet* 2023, **PMID 37188826**; see §4).

**Environmental risk factors.** None are known. No environmental cause has been described.

**Protective factors.** No genetic or environmental protective factors are known.
- Bouassida et al. attribute the variable expressivity of microduplications to "as-yet unknown genetic and nongenetic modifiers" (PMID 37188826).

**Gene–environment interactions.** None reported. Obesity probably reflects an interaction between a hypothalamic predisposition and food environment, but this is inferred, not demonstrated in humans.

---

## 3. Phenotypes

Frequencies come from Coursimault 2022 (n = 62, **PMID 34748075**) unless stated otherwise. Suggested HPO labels are given in italics; IDs were not retrieved.

| Phenotype | Type | Frequency | Onset / course | Notes and HPO label(s) |
|---|---|---|---|---|
| Global developmental delay with speech/language delay | Sign | 95% | Infancy/early childhood; static, with developmental gains | *Global developmental delay*; *Delayed speech and language development* |
| Intellectual disability (mostly mild–moderate) | Sign | 70% | Childhood; lifelong | *Intellectual disability*; *Intellectual disability, mild* / *moderate* |
| Learning disability without ID | Sign | 30% | School age | *Specific learning disability* |
| Behavioural disorders (any) | Behavioural | 98% | Childhood | *Behavioral abnormality*. Hyperactivity and aggressiveness are common (Chen 2021 summary, PMC8668036) |
| Autism spectrum disorder (suspected or diagnosed) | Behavioural | ~43% | Childhood | *Autism*; *Autistic behavior* ([The Transmitter](https://thetransmitter.org/spectrum/cluster-of-traits-tied-to-rare-mutations-in-autism-linked-gene)) |
| ADHD / hyperactivity | Behavioural | Frequent (no exact % retrieved) | Childhood | *Attention deficit hyperactivity disorder*; *Hyperactivity* (PMC11702819) |
| Aggression | Behavioural | Frequent | Childhood–adolescence | *Aggressive behavior*. Outcome measure in NCT07008612 |
| Overweight/obesity, often childhood-onset; hyperphagia | Physical/behavioural | 58% overweight/obese | Childhood-onset; may progress | *Obesity*; *Hyperphagia*. "Not an obligatory feature" (Carvalho et al., **PMID 33622623**). De Rocker: 17 of 22 overweight/obese (PMID 25232846) |
| Feeding difficulties in infancy | Sign | 18% | Infancy | *Feeding difficulties* |
| Epilepsy / seizures | Sign | 23% | Childhood | *Seizure* |
| Microcephaly | Sign | Reported; recapitulated in mice (no human % retrieved) | Congenital/postnatal | *Microcephaly* (PMC8668036) |
| Hypotonia | Sign | Reported in case series (no % retrieved) | Infancy | *Hypotonia*. Mouse model shows muscle weakness |
| Mild/nonspecific facial dysmorphism | Physical | Variable | Congenital | *Abnormal facial shape*. Stevens 2011 noted "without overt facial dysmorphic features" |
| Square-shaped stature | Physical | Described in early deletion cases | Childhood | Stevens 2011 (PMID 21990140) |
| Neuroendocrine disruption | Lab/sign | Reported | — | Listed among features in the Schreiber 2024 preprint (PMID 39764117) |

**Quality of life.** No EQ-5D, SF-36 or PedsQL data were retrieved.
- A Sheffield PhD thesis (Stokes, 2023) used caregiver interviews and standardised measures (Conners 3, Spence Children's Anxiety Scale, Short Sensory Profile 2, CCC-2) to characterise behaviour and cognition ([White Rose eTheses](https://etheses.whiterose.ac.uk/33318)).
- Behaviour problems and hyperphagia or obesity are the features most likely to limit daily function, but quantitative data were not retrieved.

---

## 4. Genetic / Molecular Information

**Gene.** *MYT1L*, myelin transcription factor 1-like, at chromosome 2p25.3. It is a pan-neuronal C2HC-type zinc-finger transcription factor of the MYT/NZF family ("DNA binding C2HC-type zinc fingers, and a MYT1 domain, which is hypothesized to function as a transcriptional repressor", review PMC9307810). The HGNC, NCBI Gene and UniProt IDs were not retrieved.

**Variant spectrum**
- **Truncating variants** (nonsense, frameshift, splice) and **whole/intragenic deletions** are predominantly de novo: "most MYT1L variants associated with DD are predicted heterozygous loss-of-function, suggesting haploinsufficiency as the primary mechanism" (Chen 2021, PMC8668036).
- **Missense variants** cluster in zinc fingers 2–3: "missense mutations from clinical but not general-population studies cluster in the central zinc finger domains and the MYT1 domain" (PMC9307810). "Patients harboring highly clustered missense variants in the 2-3-ZNF domains are not clinically distinguishable from patients with truncating variants" (PMID 34748075).
  - Example variants: p.(His516Gln), de novo at a highly conserved residue, and c.1695G>T p.(Arg565Ser), de novo, in a patient with ID and ASD (PMC12588991).
- **Partial microduplications** (mostly 3′-end, mostly inherited) form a distinct class. Bouassida 2023 studied 16 new and 27 published patients. Features were developmental/speech delay (33%), ASD (23%), mild–moderate ID (21%), schizophrenia (23%) and behavioural disorders (16%). Of 18 patients with known inheritance, 13 inherited the duplication, and "all parents but one had normal phenotype." The authors conclude "incomplete penetrance and variable expressivity" (**PMID 37188826**).
  - A 2020 systematic review (*AJMG B*; PMC7605444) found that all 27 duplications were partial, about one-third were associated only with schizophrenia, and 50 of 51 heterozygous LoF variants were associated with ID and/or autism. It found "no reports of schizophrenia associated with loss of function variants." It proposed that MYT1L may be a "reciprocal" locus.
  - Caveat: nearly all duplications also include the neighbouring gene *PXDN* (PMC9307810).

**Classification.** Pathogenic and likely pathogenic variants are classified under ACMG/AMP criteria in the cohort studies. Coursimault included only pathogenic and likely pathogenic variants. ClinVar counts were not retrieved.

**Population frequency.** Disease variants are absent from or ultra-rare in gnomAD; the gene is LoF-intolerant. Specific gnomAD pLI/LOEUF values were not retrieved.

**Origin.** Germline, usually de novo. Rare familial deletions occur: De Rocker reported "a 6-Mb deletion in a father and his three children," and Stevens reported three affected adult siblings. Somatic: not applicable.

**Functional consequence.** Loss of function / haploinsufficiency. Dominant-negative or gain-of-function effects of missense variants have not been established; missense variants are generally considered LoF-equivalent (PMC9307810). I did not retrieve functional assays of patient missense variants.

**Modifier genes.** None identified.

**Epigenetics.** No disease-specific methylation episignature for MYT1L was retrieved. MYT1L acts through chromatin: it recruits SIN3B (see §6).

**Chromosomal abnormalities.** 2p25.3 terminal or interstitial deletions, 0.37–6 Mb (PMIDs 21990140, 25232846). *TMEM18*, an obesity GWAS gene in the region, had been proposed to explain the obesity. De Rocker argued that *MYT1L* haploinsufficiency itself "might predispose to weight problems with childhood onset."
- A letter to the editor disputed the obesity claim, noting that only one MYT1L-only patient strictly met WHO obesity criteria (*Genet Med*, [gim201586](https://www.nature.com/articles/gim201586)).

---

## 5. Environmental Information

No environmental, lifestyle or infectious causes apply. Diet and activity environment plausibly modify obesity expression, but no study has tested this. Not applicable for infectious agents.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **A heterozygous LoF variant or deletion of *MYT1L*** leads to **about 50% MYT1L protein dosage** in postmitotic neurons. This is haploinsufficiency (ClinGen; PMC8668036). For missense variants in zinc fingers 2–3, impaired DNA binding is *inferred*, not demonstrated.
2. **Reduced MYT1L** leads to **failure to recruit the SIN3B co-repressor complex** to target loci. In Mall et al. 2017 (*Nature*, **PMID 28379941**): "The repressive function of Myt1l is mediated via recruitment of a complex containing Sin3b by binding to a previously uncharacterized N-terminal domain."
3. **Loss of repression** results in **de-repression of non-neuronal and progenitor programmes**, including Notch (Hes1), Wnt, proliferation genes and other lineage specifiers. "Depletion of Myt1l in primary postmitotic neurons de-repressed non-neuronal programs and impaired neuronal gene expression and function" (PMID 28379941). In human neurons, "MYT1L target genes, including WNT and NOTCH, are activated upon MYT1L depletion" (Weigel 2023, **PMID 36782060**).
   - **3a. Developmental branch.** In the embryonic cortex this leads to **disrupted neurogenesis and maturation**.
     - Knockdown "mimicked a Notch gain-of-function phenotype" (PMID 28379941).
     - In the mouse model, Chen 2021 "identified precocious neuronal differentiation as the mechanism for microcephaly" (PMC8668036). Weigel reports *delayed* neurogenesis in vitro, which was rescued by WNT/NOTCH inhibition (PMID 36782060). The timing direction is therefore model-dependent.
     - Single-nucleus RNA-seq of 412,132 forebrain nuclei found that MYT1L deficiency "primarily impacts excitatory neurons" and alters excitatory-neuron proportions at E14 and P21 (**PMID 39604385**).
     - Together these lead to **microcephaly and white-matter thinning** in mice, and in humans by inference.
   - **3b. Mature-neuron branch.** In postmitotic neurons this leads to **ectopic expression of non-neuronal genes such as SCN5A**, which results in **neuronal network hyperactivity**. This hyperactivity was rescued by SCN5A knockdown, MYT1L re-expression or lamotrigine (PMID 36782060).
     - It is *inferred* to contribute to epilepsy, hyperactivity and ASD-like behaviour.
   - **3c. Neuroendocrine branch.** In the hypothalamus, loss of function leads to **reduced oxytocin and vasopressin neurons**. Zebrafish *myt1la/myt1lb* morphants "manifested loss of oxytocin expression in the preoptic neuroendocrine area" (PMID 28859103). This is *inferred* to cause **hyperphagia and obesity**, recapitulated in mice (PMIDs 34614421, 35538503).
4. **Altered cortical circuitry, excitability and neuroendocrine output** together produce **developmental delay, ID, behavioural disorders and ASD, epilepsy, and obesity**. Human cellular causality for each of these links is *inferred* from animal and in vitro data.

**Ongoing debate.** Whether MYT1L acts mainly as a repressor or also as an activator is unresolved. Chen 2021 reports "loss of Myt1l gene-target activation" in brain development, and a review calls for reassessing "the role of MYT1L as a transcriptional activator and/or repressor based on the biological context" (PMC9307810).

**Pathways and processes (suggested GO labels)**
- *negative regulation of transcription by RNA polymerase II*
- *neuron differentiation*
- *neuron maturation*
- *negative regulation of Notch signaling pathway*
- *regulation of Wnt signaling pathway*
- *cerebral cortex development*
- *regulation of neuronal action potential / membrane excitability*
- *hypothalamus development*
- *energy homeostasis / regulation of feeding behavior*

**Cell types (suggested CL labels)**
- *glutamatergic (excitatory) neuron* (primary)
- *neural progenitor cell / radial glial cell*
- *oxytocin-secreting / neurosecretory cell of hypothalamus*
- *oligodendrocyte*, for white-matter thinning (role inferred)

**Other checklist items**
- Metabolic changes: obesity in mice. No human metabolomics.
- Immune involvement and tissue damage: none reported.
- Biochemical defects: transcription-factor insufficiency.
- Proteomics, metabolomics and lipidomics: not retrieved.
- Functional screens: Myt1l was found in the 19-factor screen that yielded the BAM neuronal reprogramming cocktail (Ascl1, Brn2, Myt1l; Vierbuchen 2010, **PMID 20107439**).

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain, especially the cerebral cortex and forebrain (PMIDs 39604385, 34614421). Also the hypothalamus, including the preoptic area and paraventricular neuroendocrine neurons (PMID 28859103).
- **Secondary involvement:** adipose tissue (obesity, a secondary effect); skeletal muscle (weakness and fatigue in mice; human hypotonia).
- **Body systems:** nervous and endocrine.
- **Tissue and cells:** neural tissue; cerebral white matter (thinning in mice); excitatory cortical neurons.
- **Subcellular (GO Cellular Component):** *nucleus*; *chromatin*; *transcription repressor complex* (SIN3-type complex).
- **Suggested UBERON labels:** *brain*, *cerebral cortex*, *hypothalamus*, *preoptic area*, *white matter*, *adipose tissue*.
- **Lateralization:** bilateral and diffuse; not applicable.

---

## 8. Temporal Development

- **Onset:** congenital and developmental. Feeding difficulties appear in infancy (18%), and developmental and speech delays become evident in early childhood. Obesity is typically childhood-onset (PMID 25232846). The Coursimault cohort spanned ages 1–34 years (The Transmitter).
- **Course:** chronic and lifelong, a static encephalopathy with developmental progress. No neurodegeneration has been reported.
  - Weight gain in heterozygous mice progressed "across their lifespan," but lifespan was unaffected (Schreiber et al., Research Square 2024, **PMID 39764117**; published version in *Sci Rep* 2025, PMC11811182).
- **Remission:** none.
- **Critical periods:** embryonic cortical neurogenesis is the vulnerable window (PMID 39604385).
  - Weigel 2023 showed that "acute intervention can normalise resulting electrophysiological and behavioural phenotypes in adulthood" in mice (PMID 36782060). This suggests a post-developmental therapeutic window, which remains unproven in humans.

---

## 9. Inheritance and Population

- **Prevalence and incidence:** unknown. About 51 individuals had been reported by 2020 (Windheuser et al., **PMID 32065501**) and 62 by 2022 (PMID 34748075). No Orphanet prevalence was retrieved.
- **Inheritance:** autosomal dominant. Most cases are de novo; rare familial deletions occur (PMIDs 21990140, 25232846).
- **Penetrance:** the HAS summary describes "complete penetrance" for LoF ([HAS synthesis](https://www.has-sante.fr/upload/docs/application/pdf/2026-01/dir3/synthese_mg_syndrome_myt1l.pdf)). Microduplications show incomplete penetrance (PMID 37188826).
- **Expressivity:** variable. Severity ranges from learning disability without ID to moderate ID, and obesity is not obligatory (PMID 33622623).
- **Anticipation:** none.
- **Germline mosaicism:** not quantified in retrieved sources. Prenatal diagnosis for later pregnancies is covered in the PNDS table of contents.
- **Founder effects, consanguinity, carrier frequency:** not applicable.
- **Demographics:** reported worldwide (Europe, US, Brazil, Saudi Arabia and elsewhere), with no ethnic predilection reported.
- **Sex ratio:** not reported for humans. Mouse phenotypes were "more severe ... in males" (PMC8668036).

---

## 10. Diagnostics

- **Approach:** molecular diagnosis, because the clinical picture is nonspecific (HAS).
  - Exome or genome sequencing, or ID/ASD gene panels, detect SNVs and indels. Most cases were found through trio exome sequencing (PMID 28859103).
  - Chromosomal microarray detects 2p25.3 deletions and duplications (PMIDs 21990140, 25232846, 37188826).
  - Karyotype and FISH have limited utility; FISH can be used to confirm a deletion.
  - Mitochondrial and repeat-expansion testing are not relevant.
- **Imaging and EEG:** MRI and EEG are clinically indicated for microcephaly or seizures. Specific human MRI findings (for example white-matter changes) were not retrieved.
- **Laboratory and biomarkers:** no disease-specific biomarker. No validated DNA-methylation episignature was retrieved.
- **Diagnostic criteria:** none standardised. Diagnosis rests on a P/LP *MYT1L* variant with a compatible phenotype.
- **Differential diagnosis** (syndromic obesity with ID):
  - Prader–Willi syndrome: neonatal hypotonia, imprinting defect, methylation test.
  - 16p11.2 deletion.
  - SIM1-, MC4R- and POMC-related obesity: usually without ID.
  - Smith–Magenis syndrome.
  - Other monogenic ID/ASD disorders.
  - (Distinguishing features are standard clinical genetics knowledge, not specifically sourced here.)
- **Screening:** no newborn screening. Cascade testing of parents is used to determine de novo status.

---

## 11. Outcome / Prognosis

- **Survival:** no human mortality data. In mice, there was "no significant difference in lifespan, apparent cause of death, or end of life histopathological findings" between heterozygous and wildtype animals. The authors conclude the mutation "does not strongly impact other organ systems" (PMID 39764117). Human life expectancy is presumed near-normal, but this is unconfirmed.
- **Morbidity:** lifelong ID or learning disability, behavioural disorders and obesity with its metabolic sequelae (inferred). Epilepsy affects about 23%.
- **Quality of life:** no instrument-based data.
- **Prognostic factors:** none established. Truncating and ZNF2–3 missense genotypes are clinically similar (PMID 34748075).

---

## 12. Treatment

- **Curative treatment:** none. The HAS summary states "currently no specific curative treatment." Simons Searchlight notes there are no medicines designed to treat the syndrome ([Simons Searchlight](https://www.simonssearchlight.org/gene-guide/myt1l/)).
- **Symptomatic management** (general standard of care; specific drug recommendations from the PNDS were not retrieved):
  - Antiseizure medication for epilepsy (NCIT label: *anticonvulsant agent*).
  - ADHD medication or behavioural interventions.
  - Dietary and weight management (*dietary intervention*, *nutritional counseling*).
- **Rehabilitation:** speech-language therapy (a focus of NCT07008612), physiotherapy and occupational therapy, special education, and behavioural therapy. NCIT labels: *speech therapy*, *physical therapy*, *occupational therapy*, *behavioral therapy*.
- **Experimental and preclinical:**
  - Lamotrigine, a sodium-channel blocker, "rescued the electrophysiological phenotypes in postmitotic mouse and human neurons, as well as behaviour phenotypes in adult mice" (PMID 36782060). This is preclinical only; a press release said clinical studies were at an early planning stage ([EurekAlert](https://www.eurekalert.org/news-releases/979365)).
  - WNT/NOTCH inhibition rescued delayed neurogenesis in vitro.
- **Clinical studies:** **NCT07008612** (CHU Rouen) is an observational natural-history study of language, prosody, cognition and behaviour. It targets n = 50 participants aged 6 years and over, with a primary outcome of speech-language profile. Status is shown inconsistently across listings ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT07008612)). No interventional trials were found.
- **Gene, cell and RNA therapies:** none.
- **Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** not applicable, since most cases are de novo.
- **Genetic counseling:** recurrence risk is low for de novo cases but not zero because of possible germline mosaicism. Offspring of an affected individual have a 50% risk.
- **Prenatal and preimplantation testing:** prenatal diagnosis for later pregnancies is addressed in the HAS PNDS.
- **Tertiary prevention:** early weight surveillance and dietary control to prevent obesity complications, seizure monitoring, and early developmental intervention. These are standard recommendations; the PNDS details were not retrieved.
- **Vaccination, public health and prophylaxis:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring animal disease is reported; no OMIA entry was retrieved.
- Orthologues:
  - Mouse *Myt1l*.
  - Zebrafish *myt1la* and *myt1lb*, both expressed across the CNS (ZFIN ZDB-PUB-170901-1; [ZFIN figure](https://zfin.org/ZDB-FIG-171016-36)).
- NCBI Gene and Taxon IDs were not retrieved.
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

| Model | Design | Recapitulation | Source |
|---|---|---|---|
| Mouse *Myt1l*+/− (Chen et al., *Neuron* 2021) | Heterozygous LoF | "Develops obesity, white-matter thinning, and microcephaly." Also hyperactivity, muscle weakness/fatigue and social-orientation deficits; males more severe; precocious differentiation | **PMID 34614421**; PMC8668036 |
| Mouse *Myt1l*+/− (Wöhr et al., *Mol Autism* 2022) | Heterozygous; homozygotes not viable beyond 24 h | Increasingly overweight. Hyperactivity "due to impaired habituation learning"; reduced motor performance; reduced anxiety; increased startle; impaired contextual fear memory; mild changes in pup ultrasonic vocalisations | **PMID 35538503**; correction 2025 |
| Mouse *Myt1l* exon-6 frameshift + human ESC conditional het (exon 7) | Germline and conditional | Neuronal hyperactivity via SCN5A; ASD-like behaviour; rescued by lamotrigine | **PMID 36782060**; PMC10575775 |
| Mouse lifespan cohort | Heterozygous | Lifelong weight gain; normal lifespan and histopathology | **PMID 39764117**; *Sci Rep* 2025 PMC11811182 |
| Mouse snRNA-seq forebrain atlas | Heterozygous/deficient | Excitatory-neuron trajectory defects | **PMID 39604385** (preprint PMID 38496654) |
| Zebrafish morphants (*myt1la/b*) | Morpholino knockdown | Loss of oxytocin and vasopressin in the preoptic area | **PMID 28859103** |
| Mouse in utero knockdown / primary neurons | shRNA | Notch gain-of-function phenotype; de-repressed non-neuronal genes | **PMID 28379941** |
| Human iPSC/ESC-derived cortical neurons (2025) | Patient-like mutation | Altered differentiation trajectory; increased neuronal gene expression and morphological complexity | WashU profile ([link](https://profiles.wustl.edu/en/publications/autism-and-intellectual-disability-associated-myt1l-mutation-alte/)); PMID not retrieved |

**Limitations of models**
- Mice do not capture human language or ID.
- Zebrafish data come from morpholinos, which carry off-target risk.
- Conflicting results on neurogenesis timing (precocious vs delayed) depend on the model.
- Missense-variant models were not identified.

**Resources:** MGI, ZFIN and IMSR entries were not retrieved.

---

### Key references (retrieved)
- Stevens 2011, PMID 21990140
- De Rocker 2015, PMID 25232846
- Blanchet 2017, PMID 28859103
- Mall 2017, PMID 28379941
- Vierbuchen 2010, PMID 20107439
- Windheuser 2020, PMID 32065501
- Carvalho 2021, PMID 33622623
- Chen 2021, PMID 34614421
- Coursimault 2022, PMID 34748075
- Wöhr 2022, PMID 35538503
- Weigel 2023, PMID 36782060
- Bouassida 2023, PMID 37188826
- snRNA-seq forebrain atlas 2024, PMID 39604385
- Schreiber 2024, PMID 39764117
- Systematic review 2020, PMC7605444
- "MYT1L in the making" review, PMC9307810
- Case reports: PMC10742566, PMC12588991
- HAS PNDS 2026: https://www.has-sante.fr/jcms/p_3840763/fr/syndrome-myt1l
- NCT07008612

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 23 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC8668036` *(abstract only)*: "most MYT1L variants associated with DD are predicted heterozygous loss-of-function, suggesting haploinsufficiency as the primary mechanism"
  - closest text in source: "During brain development we discovered disrupted gene expression, mediated in part by loss of Myt1l gene-target activation, and identified precocious neuronal differentiation as the mechanism for microcephaly"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014678` (2 mentions) - the report calls it "MONDO"; MONDO calls it **intellectual developmental disorder, autosomal dominant 39**