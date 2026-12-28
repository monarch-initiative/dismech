---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:27:40.153094'
end_time: '2026-12-23T16:47:30.164577'
duration_seconds: 1190.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PERCHING Syndrome
  mondo_id: MONDO:0014890
  category: Mendelian
  causal_genes: KLHL7
  omim_id: OMIM:617055
  synonyms: KLHL7-related bohring-opitz-like/cold-induced sweating-like overlap syndrome;
    cold-induced sweating syndrome type 3; CISS3; KLHL7 cold-induced sweating syndrome;
    PERCHING; cold-induced sweating syndrome caused by mutation in KLHL7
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
  - claude-opus-5-6
  web_search_requests: 13
  num_turns: 39
  total_cost_usd: 4.134581655
  session_id: e759105e-a4b1-4ca1-9356-e207a063e44f
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 297
  retrieval_calls: 294
  assistant_text_blocks: 6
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
citation_count: 38
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:27392078
  quotes_not_checkable: 2
  relevance_assessed: 32
  on_topic: 20
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 144
  verified: 125
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 71
  labels_matching: 69
  labels_variant: 2
  not_configured: 8
  not_configured_terms:
  - OMIM:617055
  - MGI:1196453
  - RGD:1305564
  - MGI:7493229
  - MGI:7526230
  - MGI:4942119
  - DOID:0080331
  - MGI:4942070
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PERCHING Syndrome
- **MONDO ID:** MONDO:0014890 (if available)
- **Causal gene(s):** KLHL7
- **OMIM:** OMIM:617055
- **Synonyms:** KLHL7-related bohring-opitz-like/cold-induced sweating-like overlap syndrome; cold-induced sweating syndrome type 3; CISS3; KLHL7 cold-induced sweating syndrome; PERCHING; cold-induced sweating syndrome caused by mutation in KLHL7
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PERCHING Syndrome** covering all of the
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

Direct shell downloads need approval, and no one can give it in this run. I'll use web search and the page-fetch tool instead.

I've finished the main literature and database searches. I'm making one last try for the full text of the original 2016 paper, then I'll write the report.

The PDF was saved locally, so I can read it directly.

# PERCHING Syndrome (MONDO:0014890; OMIM 617055): Disease Characteristics Report

**Scope.** PERCHING syndrome is caused by biallelic (autosomal recessive) variants in ***KLHL7*** (HGNC:15646 (KLHL7), 7p15.3). It is distinct from retinitis pigmentosa 42 (RP42), the dominant disease caused by heterozygous variants in the same gene. RP42 is covered here only where it helps explain mechanism.

**Evidence base and limits**
- The literature consists of case reports and small series. A 2022 paper counted 18 earlier patients ([Makay 2022, PMID 35670385](https://www.researchgate.net/publication/361140415_PERCHING_syndrome_Clinical_presentation_in_the_first_African_patient_confirmed_by_clinical_whole_genome_sequencing)). All frequencies below rest on very small numbers.
- **Read in full or nearly so:** Angius 2016, Kanthi 2019 (its comparison table only in summary), Heng 2019 and Ghelichi-Ghojogh 2024. Makay 2022 was read in part (case report, discussion).
- **Read as abstracts only:** Bruel 2017, Jeffries 2019, Cheraghi 2020, Horton-Bell 2022, Yilmaz Gulec 2022, Lecoquierre 2023, Turgut 2024 and the Buers 2020 review.
- **Not directly accessible:** the OMIM entry, the Orphanet disease pages and GeneReviews. Statements from these come from search extracts and are marked †.
- Quotes from Angius 2016 were checked against the PDF. Other quotes were extracted from PubMed/PMC records and should be re-checked before being stored as exact evidence strings.

---

## 1. Disease Information

**Overview.** PERCHING syndrome is a congenital or neonatal-onset multisystem neurodevelopmental disorder. OMIM describes global developmental delay, dysmorphic facial features, feeding and respiratory difficulties, poor growth, axial hypotonia and joint contractures. Features vary even within families. They may include retinitis pigmentosa, cardiac or genitourinary anomalies and abnormal sweating† ([OMIM 617055](https://omim.org/entry/617055)).

**Name.** PERCHING was proposed by Jeffries et al., who wrote that their report "offers a new description, PERCHING, for the resulting syndrome" ([PMID 30300710](https://pubmed.ncbi.nlm.nih.gov/30300710/)). It is an acronym in which each letter stands for two clinical features. Examples are postural and palatal abnormalities, exophthalmos and enteral-tube dependency, and respiratory distress and retinitis pigmentosa† ([OMIM 611119](https://omim.org/entry/611119)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0014890 (PERCHING syndrome), not obsolete | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0014890) |
| OMIM (phenotype / gene) | 617055 / 611119 | OLS4; [HGNC](https://rest.genenames.org/fetch/symbol/KLHL7) |
| Orphanet | 603684 (overlap syndrome) | OLS4 |
| Orphanet, related entry | 603689 (KLHL7-related Bohring-Opitz-like syndrome)† | [Orphanet](https://www.orpha.net/en/disease/detail/603689) |
| DOID / GARD / MedGen / UMLS | 0080331 / 0018278 / 934709 / C4310742 | OLS4 |
| MeSH | None listed in Mondo | OLS4 |
| ICD-10 / ICD-11 | Not retrieved | – |

**Synonyms** (Mondo): cold-induced sweating syndrome type 3; CISS3; Crisponi/cold-induced sweating syndrome 3; KLHL7 cold-induced sweating syndrome; KLHL7-related Bohring-Opitz-like/cold-induced sweating-like overlap syndrome.

**Data type.** The information is aggregated from published individual patients and families plus disease-level databases. No registry or EHR cohort was found.

---

## 2. Etiology

- **Cause.** The cause is genetic: biallelic germline *KLHL7* variants.
- **Genetic risk.** Both parents being carriers is the main risk. Parental consanguinity is common. All four families in the first report were "of Turkish origin and consanguineous" ([Angius 2016, PMID 27392078](https://doi.org/10.1016/j.ajhg.2016.05.026)).
- **Consanguinity is not required.** It was absent in the UK siblings ([Heng 2019, PMID 30997404](https://pmc.ncbi.nlm.nih.gov/articles/PMC6440596/)) and in the Central African patient (Makay 2022).
- **Modifier genes, protective variants, environmental risk or protective factors, gene–environment interactions.** None were found in the retrieved literature.

---

## 3. Phenotypes

### 3.1 Per-patient data from the founding series (Angius 2016, Table 1)

| | CS_144 | CS_258 | CS_259 | CS_260 | CS_169 |
|---|---|---|---|---|---|
| Variant (homozygous) | p.Cys421Ser | p.Leu341Trpfs*9 | p.Leu341Trpfs*9 | p.Arg420Cys | p.Arg372Gln |
| Age at diagnosis | 7 mo | 4 y | 6 mo | 11 mo | 5.5 mo |
| Age at death | 21 mo | – | 24 mo | – | 7 mo |
| Hyperthermia | + | + | ? | + | − |
| Retinitis pigmentosa | − (12 mo) | + (6 y) | NA | + (4 y) | NA |
| Joint contractures | + | + | + | NA | − |

CS_258 and CS_259 are sisters.

**Curation warnings**
1. **Cold-induced sweating.** The original table marked CS_258 positive. A 2018 erratum reversed this, stating that "the authors did not observe cold-induced sweating for any individuals in the cohort with mutations in KLHL7" ([PMID 29625027](https://iris.cnr.it/handle/20.500.14243/453970)). The correct count is therefore **0/5**. The [HPO annotation](https://ontology.jax.org/api/network/annotation/OMIM:617055) still shows 1/5.
2. **Fever.** HPO lists 4/4. The published table supports 3/4 (one patient negative, one unknown).
3. **Sex.** For CS_144 and CS_169, the sex shown in Table 1 conflicts with the pedigree symbols in Figure 1.

### 3.2 Phenotype table

Frequencies are from Angius 2016 unless stated otherwise.

| Phenotype | HPO term | Frequency or evidence |
|---|---|---|
| Feeding difficulty | HP:0011968 (Feeding difficulties) | 5/5 |
| Swallowing difficulty | HP:0002015 (Dysphagia) | 5/5 |
| Oropharyngeal muscle contraction | No term assigned | 5/5 |
| Camptodactyly | HP:0012385 (Camptodactyly) | 5/5 |
| Depressed nasal bridge | HP:0005280 (Depressed nasal bridge) | 5/5 |
| High palate | HP:0000218 (High palate) | 4/4 |
| Full cheeks | HP:0000293 (Full cheeks) | 4/5 |
| Contractures | HP:0034392 (Joint contracture) | 3/4; also a shared feature in the 6 Bruel patients ([PMID 29074562](https://pubmed.ncbi.nlm.nih.gov/29074562/)) |
| Hyperthermia / recurrent fever | HP:0001945 (Fever); HP:0001954 (Recurrent fever) | 3/4; also in Kanthi and Makay patients |
| Retinal dystrophy | HP:0000510 (Rod-cone dystrophy) | 2/3 examined |
| Cyanosis | HP:0000961 (Cyanosis) | 1/5 |
| Scoliosis | HP:0002650 (Scoliosis) | 0/4 (contrast with CRLF1 disease) |
| Cold-induced sweating | HP:0025278 (Cold-induced sweating) | 0/5 after erratum; 1 patient in Kanthi; sweating abnormality in 1 of 4 in Yilmaz Gulec |
| Microcephaly | HP:0000252 (Microcephaly) | Reported across the 6 Bruel patients; also Cheraghi, Kanthi, Heng, Makay |
| Severe developmental delay | HP:0011344 (Severe global developmental delay) | Cheraghi siblings ([PMID 31953236](https://pubmed.ncbi.nlm.nih.gov/31953236/)); Kanthi (no head control at 3 y) |
| Absent speech | HP:0001344 (Absent speech) | Makay, at 13 mo |
| Hypotonia | HP:0001252 (Hypotonia); HP:0008936 (Axial hypotonia) | Makay (severe from 4 mo); OMIM† |
| Spasticity / hyperreflexia | HP:0001257 (Spasticity); HP:0001347 (Hyperreflexia) | Kanthi / Makay |
| Seizures | HP:0001250 (Seizure) | Makay: from 9 mo, several daily despite drugs |
| Exophthalmos | HP:0000520 (Proptosis) | Bruel series |
| Glabellar/forehead nevus flammeus | HP:0007413 (Nevus flammeus of the forehead) | Bruel, Kanthi, Heng, Yilmaz Gulec |
| Cleft palate, blepharophimosis | HP:0000175 (Cleft palate); HP:0000581 (Blepharophimosis) | Yilmaz Gulec ([PMID 35699517](https://pubmed.ncbi.nlm.nih.gov/35699517/)) |
| Hypertelorism, low-set ears | HP:0000316 (Hypertelorism); HP:0000369 (Low-set ears) | Heng |
| Growth failure | HP:0001508 (Failure to thrive) | Kanthi at 3 y: length −5 SD, OFC −7 SD, weight −6 SD. Makay at 13 mo: −5.7, −8.3, −7.1 SD |
| Respiratory distress / infections | HP:0002098 (Respiratory distress); HP:0002205 (Recurrent respiratory infections) | Makay, Heng |
| Reflux | HP:0002020 (Gastroesophageal reflux) | Heng |
| Cardiac septal defects | HP:0001671 (Abnormal cardiac septum morphology) | Cheraghi siblings |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | Bruel series; Guatemalan siblings† |
| Polyhydramnios | HP:0001561 (Polyhydramnios) | Horton-Bell ([PMID 36217303](https://pubmed.ncbi.nlm.nih.gov/36217303/)) |

**Neuroimaging**
- HP:0033725 (Thin corpus callosum): Yilmaz Gulec.
- HP:0002079 (Hypoplasia of the corpus callosum), HP:0032388 (Periventricular nodular heterotopia) and HP:0002188 (Delayed CNS myelination), with supratentorial white matter loss: Kanthi ([PMC6386622](https://pmc.ncbi.nlm.nih.gov/articles/PMC6386622/)).

**Retinal detail**
- *Children.* CS_258 at 6 years had chorioretinal atrophy, pale cupped discs and attenuated arterioles. Her maximal estimated acuity was 0.28 (left) and 0.41 (right). ERG failed because she could not cooperate (Angius 2016).
- *Young adults.* Siblings aged 21 and 19 had confluent pale mid-peripheral lesions without bone spicules. The younger had a bull's-eye appearance and the older a perifoveal fibrotic ring (Heng 2019).
- *Terms.* HP:0011504 (Bull's eye maculopathy), HP:0000543 (Optic disc pallor), HP:0007843 (Attenuation of retinal blood vessels), HP:0500087 (Peripapillary atrophy).

**Characteristic posture.** Bruel et al. reported patients "with a suspected BOS posture in five out of six patients". In Makay's patient the posture comprised internally rotated shoulders, flexed elbows, pronated forearms and clenched hands.

**Characteristics and quality of life**
- *Onset:* congenital or neonatal. HPO records HP:0003593 (Infantile onset), 5/5.
- *Severity:* usually severe but variable.
- *Quality of life:* no formal instrument data were found. Reported function indicates near-total dependency in many patients, with tube feeding, absent speech and profound motor delay.

---

## 4. Genetic and Molecular Information

**Gene.** *KLHL7*, kelch like family member 7: HGNC:15646 (KLHL7); NCBI Gene 55975; Ensembl ENSG00000122550; OMIM 611119. The protein has 586 amino acids: BTB (44–111), BACK (146–248) and six Kelch repeats (294–575) ([UniProt Q8IXQ5](https://rest.uniprot.org/uniprotkb/Q8IXQ5.txt)).

### Reported biallelic variants (NM_001031710)

| Variant | Type / domain | Report | [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=KLHL7%5Bgene%5D) |
|---|---|---|---|
| c.1261T>A, p.Cys421Ser | Missense / Kelch | Angius | Pathogenic (no criteria) |
| c.1258C>T, p.Arg420Cys | Missense / Kelch | Angius | Conflicting |
| c.1115G>A, p.Arg372Gln | Missense / Kelch | Angius | VUS |
| c.1022del, p.Leu341Trpfs*9 | Frameshift / Kelch | Angius | Pathogenic (no criteria) |
| c.1051C>T, p.Arg351* | Nonsense / Kelch | Heng | Pathogenic |
| c.976C>T, p.Arg326* | Nonsense / Kelch | Jeffries | Conflicting |
| c.249del, p.Phe83Leufs*3 | Frameshift / BTB | Cheraghi | Pathogenic/Likely pathogenic |
| c.181_183del, p.Val61del | In-frame deletion / BTB | Kanthi | Conflicting |
| c.944del, p.Ser315Thrfs*23 | Frameshift / Kelch | Makay | Likely pathogenic |
| c.793+5G>C | Splice region | Makay | Conflicting |
| c.642G>C, p.Trp214Cys | Missense / BACK | Yilmaz Gulec | Pathogenic (no criteria) |
| c.110T>G, p.Val37Gly | Missense | Ghelichi-Ghojogh | Reported as VUS |
| c.936+3_936+22del | Splice; leaky exon 6–7 skipping | [Jaramillo Oquendo 2026, PMID 41807732](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247170/) | – |
| Homozygous deep-intronic, neoexon | Splicing | [Lecoquierre 2023, PMID 37076692](https://pubmed.ncbi.nlm.nih.gov/37076692/) | Exact variant not in abstract |

**ClinVar summary.** A ClinVar search for *KLHL7* with "PERCHING" returned 29 records: 7 pathogenic, 1 pathogenic/likely pathogenic, 7 likely pathogenic, 5 conflicting, 6 VUS and 3 benign.

**Two weaker cases**
- The Makay patient's compound heterozygosity was assumed. The mother carried c.793+5G>C, but the father was unavailable for testing.
- The Iranian p.Val37Gly case rests on a VUS without functional support ([PMID 38333279](https://pmc.ncbi.nlm.nih.gov/articles/PMC10849426/)).

**Population frequency** (gnomAD exomes via [Ensembl VEP](https://rest.ensembl.org/))

| Variant | Allele frequency |
|---|---|
| p.Arg326* | 2.1×10⁻⁵ (8.9×10⁻⁵ in admixed American) |
| p.Arg420Cys | 2.1×10⁻⁵ |
| p.Arg351* | 1.4×10⁻⁵ |
| c.793+5G>C | 4.8×10⁻⁶ (9.7×10⁻⁵ in African genomes) |
| p.Arg372Gln | 1.4×10⁻⁶ |
| p.Cys421Ser | 6.8×10⁻⁷ |

**Origin and consequence.** All reported variants are germline. The consequence is loss of function: demonstrated for p.Leu341Trpfs*9 (no protein on western blot) and inferred for most others.

**Dominant versus recessive disease**
- RP42 alleles cluster in the BACK domain (p.Ser150Asn, p.Ala153Val, p.Ala153Thr). At least one acts "in a dominant negative manner" ([Kigoshi 2011, PMID 21828050](https://pubmed.ncbi.nlm.nih.gov/21828050/)).
- One review of the alleles placed dominant variants in BTB/BACK and recessive variants in Kelch ([Oh 2019, PMID 31856884](https://pmc.ncbi.nlm.nih.gov/articles/PMC6924004/)). The table above shows this is not absolute, since recessive alleles also occur in BTB and BACK. The better distinction appears to be loss of function versus dominant-negative effect (my synthesis).

**Curation status.** ClinGen has not published a curation for *KLHL7*. GenCC submissions are 1 definitive, 5 strong, 2 moderate and 5 supportive. gnomAD constraint (pLI 0, LOEUF 0.79) is consistent with tolerance of heterozygous loss ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:15646)).

**Modifier genes, epigenetic changes, chromosomal abnormalities.** None reported. Microarray in the Kanthi patient showed no copy-number variant, but the gene lay in a 13.6 Mb region of homozygosity.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause was found. Respiratory infections occur as complications, not causes.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Biallelic *KLHL7* variants** lead to absent or functionally impaired KLHL7. *Demonstrated in HeLa cells for p.Leu341Trpfs\*9; inferred for most others.*
2. **Impaired KLHL7** disrupts a CUL3–RING ubiquitin ligase. The disruption branches by variant type:
   - **2a. Truncating alleles** remove the substrate adaptor, which results in loss of ligase function toward its substrates. *Partly demonstrated.*
   - **2b. Kelch missense alleles** (p.Arg372Gln, p.Arg420Cys, p.Cys421Ser) still co-localize with CUL3, and are proposed to lead to failed substrate recognition. *Co-localization demonstrated; substrate failure inferred.*
   - **2c. The BTB deletion** (p.Val61del) is predicted to impair CUL3 binding. *Modelled only; not tested.*
3. **Loss of ligase function** results in reduced K48-linked ubiquitination and reduced proteasomal degradation. *Inferred for patients; normal activity demonstrated in vitro.*
4. **Reduced degradation** leads to substrate accumulation and altered proteostasis. *Inferred. No accumulated substrate has been shown in patient tissue.*
5. **Substrate accumulation** is proposed to cause tissue-specific dysfunction:
   - **5a. Photoreceptors:** toxicity leads to early retinal degeneration and visual loss. *Inferred.*
   - **5b. Developing brain:** disturbed development leads to microcephaly, callosal hypoplasia, heterotopia, developmental delay and seizures. *Link to KLHL7 loss is genetic; cellular steps unknown.*
   - **5c. Neuromuscular and autonomic function:** leads to contractures, oropharyngeal dysfunction, respiratory distress and hyperthermia. *Mechanism unknown.*
6. **Feeding, respiratory and thermoregulatory failure** contribute to growth failure and early death. *Clinical inference.*

### Supporting detail

**Normal function.** KLHL7 "forms a dimer, assembles with Cul3 through its BTB and BACK domains, and exerts E3 activity". K48-linked polyubiquitin co-localizes with it (Kigoshi 2011, in vitro). The partners are HGNC:2553 (CUL3) and HGNC:9928 (RBX1).

**Structural effects.** Arg372 and Arg420 form internal salt bridges, with Glu401 and Glu452, that stabilize substrate-facing loops. Cys421 is partly exposed in the binding region (Angius 2016, computational). Crystal structures of the KLHL7 Kelch domain exist ([Canning 2013, PMID 23349464](https://pubmed.ncbi.nlm.nih.gov/23349464/)).

**Authors' hypothesis.** "bi-allelic mutations in KLHL7 may lead to complete failure in the ubiquitination of the target substrate(s)". The same authors note that the substrates were unknown at the time and that "our proposed hypothesis is one among several" (Angius 2016).

**Candidate substrates**

| Substrate | Finding | Relevance to PERCHING |
|---|---|---|
| HGNC:26184 (TUT1) | KLHL7 increases TUT1 ubiquitination and alters nucleolar integrity; RP-associated mutants have little effect ([Kim 2017, PMID 29032201](https://pubmed.ncbi.nlm.nih.gov/29032201/)) | Plausible; not tested with recessive alleles in the abstract |
| HGNC:9872 (RASA2) | Degraded through K48-linked ubiquitination in liver cancer models ([Chen 2023, PMID 37378318](https://pubmed.ncbi.nlm.nih.gov/37378318/)) | Untested; suggests possible RAS pathway relevance |

**Dosage evidence.** Heterozygous carriers of p.Arg351* showed no signs of RP at age 60. Heng et al. concluded that "haploinsufficiency is not sufficient alone to disrupt the ubiquitin-proteasome pathway".

**Relation to the CNTF receptor pathway.** Classic cold-induced sweating syndrome results from HGNC:2364 (CRLF1) or HGNC:17412 (CLCF1), which signal through CNTFR and JAK1/STAT3. CNTF/LIF signalling also influences rod differentiation. Whether KLHL7 converges on this pathway is an open question (Angius 2016). No direct link was found.

**Immune, metabolic and omics findings.** No disease-specific immune, metabolomic, proteomic, single-cell or spatial data were found. Transcriptome analysis has been used only to confirm splicing defects or reduced expression in individual patients (Lecoquierre 2023; Jaramillo Oquendo 2026).

**GO terms**
- *Process:* GO:0016567 (protein ubiquitination); GO:0070936 (protein K48-linked ubiquitination); GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process); GO:0007000 (nucleolus organization); GO:0045494 (photoreceptor cell maintenance), inferred; GO:0001659 (temperature homeostasis), inferred.
- *Function:* GO:1990756 (ubiquitin-like ligase-substrate adaptor activity); GO:0042803 (protein homodimerization activity).

**Cell types.** CL:0000604 (retinal rod cell); CL:0000573 (retinal cone cell); CL:0000540 (neuron); CL:0002586 (retinal pigment epithelial cell), possible.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0000955 (brain); UBERON:0000966 (retina); UBERON:0000982 (skeletal joint) |
| Brain sites | UBERON:0002336 (corpus callosum); periventricular region; white matter |
| Eye sites | UBERON:0000053 (macula lutea); UBERON:0001783 (optic disc) |
| Variable | UBERON:0000948 (heart), septa; palate; genitourinary tract† |
| Secondary | Lungs (infection, distress); gastrointestinal tract (reflux, dysphagia) |
| Subcellular | GO:0031463 (Cul3-RING ubiquitin ligase complex); GO:0048471 (perinuclear region of cytoplasm); GO:0005730 (nucleolus); GO:0005829 (cytosol) |

- **Expression.** KLHL7 is widely expressed, with the highest levels in adult and fetal heart, CNS and adult testis (UniProt).
- **Lateralization.** Retinal disease was bilateral and symmetrical (Heng 2019). Heterotopia in the single reported case was along the right frontal horn (Kanthi 2019).

---

## 8. Temporal Development

- **Prenatal.** Abnormalities were visible at 31 weeks in one fetus: mild polyhydramnios and several CNS anomalies (Horton-Bell 2022).
- **Neonatal.** Respiratory distress, feeding failure, contractures and fever. HP:0003577 (Congenital onset) and HP:0003623 (Neonatal onset) both fit.
- **Infancy.** Growth failure, developmental delay and sometimes seizures. This is the period of highest reported mortality.
- **Childhood.** Retinal disease appears. One patient had a normal eye examination at 12 months, while two others were affected at ages 4 and 6. Angius et al. placed onset before 6 years.
- **Adulthood.** Survival into adulthood occurs, with severe intellectual disability and maculopathy (Heng 2019).
- **Course.** Lifelong. The retinopathy appears progressive, inferred from a more advanced picture in the older sibling. Neurological progression is not well documented, and no staging system or remission has been described.

---

## 9. Inheritance and Population

- **Inheritance.** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence.** No estimate was found. Makay et al. counted 19 patients including their own. Later reports add a small number, and exact totals are uncertain because cohorts may overlap.
- **Relative frequency.** *KLHL7* explained about 6.7% of families in a cohort of 64 patients referred for suspected Crisponi/CISS1 (Angius 2016).
- **Penetrance and expressivity.** No non-penetrant biallelic individual was found, but this has not been formally studied. Expressivity is variable, including within sibships (Jeffries 2019).
- **Populations.** Most early patients were of Turkish origin (Makay 2022). Others were Guatemalan, Iranian, British-resident and Congolese. This probably reflects consanguinity and ascertainment as much as true prevalence.
- **Founder effects.** None established for *KLHL7*. The Mardin founder haplotype in the Turkish cohort concerns *CRLF1*, not *KLHL7* (Yilmaz Gulec 2022).
- **Sex ratio.** Both sexes are affected; no reliable ratio is available.
- **Anticipation, germline mosaicism, carrier frequency.** No data. Individual pathogenic alleles are very rare in gnomAD (Section 4).

---

## 10. Diagnostics

**Clinical criteria.** No consensus diagnostic criteria were found. Useful clues are microcephaly, glabellar nevus flammeus, exophthalmos, a Bohring-Opitz-like posture, contractures, tube-dependent feeding, unexplained fevers and retinal dystrophy.

**Genetic testing**
- *First line:* exome or genome sequencing, NCIT:C101295 (Whole Exome Sequencing) or NCIT:C101294 (Whole Genome Sequencing). Most published diagnoses came from exome sequencing.
- *If exome-negative:* genome plus RNA analysis. A homozygous deep-intronic variant was found only this way (Lecoquierre 2023).
- *Panels:* include *KLHL7* with *CRLF1* and *CLCF1* for Crisponi-like neonates. Angius 2019 recommends testing *NALCN*, *MAGEL2* and *SCN2A* if these are negative ([PMID 30859550](https://pubmed.ncbi.nlm.nih.gov/30859550/)).
- *Segregation:* parental testing is needed to confirm that variants are in trans.
- *Microarray:* can show regions of homozygosity but not the causal variant. No published role was found for karyotyping, FISH, mitochondrial or repeat-expansion testing.

**Suggested baseline evaluation** (my synthesis from reported features, not a guideline): brain MRI, EEG if seizures are suspected, dilated eye examination with OCT and ERG where feasible, echocardiogram, swallowing assessment and orthopedic review. The eye examination should be repeated, because early findings can be normal.

**Biomarkers and laboratory tests.** No specific biomarker was found. Blood count and liver function were normal in the Kanthi patient.

### Differential diagnosis

| Condition | Gene | Distinguishing points |
|---|---|---|
| MONDO:0010091 (Cold-induced sweating syndrome 1) | *CRLF1* | Later scoliosis and cold-induced sweating are typical. Retinal disease had not been described (Angius 2016) |
| MONDO:0012467 (cold-induced sweating syndrome 2) | *CLCF1* | As above |
| MONDO:0011510 (Bohring-Opitz syndrome) | HGNC:18318 (ASXL1) | Usually sporadic (de novo) rather than recessive; similar posture, nevus and exophthalmos |
| MONDO:0031280 (Stuve-Wiedemann syndrome) | *LIFR* | Absent corneal reflex, corneal opacities |
| MONDO:0014556 (congenital contractures of the limbs and face, hypotonia, and developmental delay) | HGNC:19082 (NALCN) | Neonatal overlap; needs sequencing |
| MONDO:0014243 (Schaaf-Yang syndrome) | HGNC:6814 (MAGEL2) | Neonatal overlap; needs sequencing |
| MONDO:0013388 (developmental and epileptic encephalopathy, 11) | HGNC:10588 (SCN2A) | Early epilepsy |
| MONDO:0013052 (retinitis pigmentosa 42) | *KLHL7*, heterozygous | Isolated, later-onset retinal disease |

The overlap is reviewed by Buers et al. ([PMID 31497877](https://pubmed.ncbi.nlm.nih.gov/31497877/)).

**Screening.** No newborn screening program was identified. Cascade carrier testing is possible once familial variants are known.

---

## 11. Outcome and Prognosis

- **Early mortality is substantial.** Three of five patients in the founding series died, at 7, 21 and 24 months (Angius 2016). Makay's patient died at 2 years 1 month. His twin sister, clinically similar but untested, died at 4 years of respiratory distress.
- **Long survival is possible.** Siblings were alive at 21 and 19 years (Heng 2019). A 17-year-old with a leaky splice variant was reported as walking (Jaramillo Oquendo 2026, from an extracted summary of the text).
- **Survival rates and life expectancy.** No statistics exist.
- **Morbidity.** Severe intellectual and motor disability, tube dependence, contractures, epilepsy, recurrent infections and visual loss.
- **Prognostic factors.** None validated. Residual normal transcript may predict milder disease, but this is a hypothesis from one patient. One report found "no clear pattern" linking genotype to phenotype (Ghelichi-Ghojogh 2024).
- **Recovery potential.** No recovery has been described.

---

## 12. Treatment

**No disease-specific treatment was found, and no clinical trial was listed for *KLHL7*** ([ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=KLHL7)). Care is supportive.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Supportive care | NCIT:C15747 (Supportive Care) | General |
| Gastrostomy | NCIT:C52006 (Gastrostomy) | Used in the Heng siblings |
| Fundoplication | NCIT:C91834 (Fundoplication) | Used in the Heng siblings for reflux |
| Nasogastric feeding | No exact term found | 8 weeks in the Kanthi patient |
| Neonatal intubation and surfactant | No exact term found | Heng siblings |
| Anticonvulsants | NCIT:C264 (Anticonvulsant Agent) | Valproate and phenobarbital failed to control seizures in Makay's patient |
| Blood transfusion | NCIT:C15192 (Blood Transfusion) | Makay's patient, at 6 and 8 months |
| Rehabilitation | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) | Rational for contractures; no outcome data |

**Drugs mentioned.** CHEBI:39867 (valproic acid); CHEBI:8069 (phenobarbital).

**Approaches borrowed from *CRLF1*/*CLCF1* disease** (extrapolated; no *KLHL7* data). GeneReviews lists cooling blankets for hyperthermia. For cold-induced sweating it lists clonidine alone, clonidine plus amitriptyline, or moxonidine† ([NBK52917](https://www.ncbi.nlm.nih.gov/books/NBK52917/)). The sweating drugs would rarely be relevant, because that symptom is uncommon in *KLHL7* disease.

**Advanced therapies.** No gene, cell or RNA-based therapy was found for PERCHING. Recessive loss of function makes gene replacement conceptually reasonable, but prenatal brain involvement would limit benefit (my inference). KLHL7 inhibition is being explored for liver cancer, which is the opposite of what this disease would need.

**Pharmacogenomics.** No data.

---

## 13. Prevention

- **Primary.** NCIT:C15240 (Genetic Counseling). Carrier parents have a 25% recurrence risk per pregnancy, as expected for autosomal recessive inheritance. Carrier testing and preimplantation testing become possible once variants are known.
- **Prenatal diagnosis.** Demonstrated by rapid trio exome sequencing on amniotic fluid. The authors describe it as "the first published prenatal diagnosis of PERCHING syndrome" (Horton-Bell 2022). *KLHL7* was also among the genes identified in fetuses with lethal multiple congenital contractures ([Turgut 2024, PMID 38278647](https://pubmed.ncbi.nlm.nih.gov/38278647/)).
- **Secondary.** Early sequencing of neonates with a Crisponi-like or Bohring-Opitz-like picture, followed by retinal surveillance.
- **Tertiary.** Aspiration and infection prevention, nutritional support, fever management and contracture care. These are based on general principles, not disease-specific studies.
- **Immunization, behavioral, environmental and public health measures.** No disease-specific measures found.

---

## 14. Other Species / Natural Disease

- **Natural disease.** No naturally occurring *KLHL7* disease in animals was found. OMIA could not be queried successfully, so this is not a definitive negative.
- **Orthologs** ([Alliance of Genome Resources](https://www.alliancegenome.org/gene/MGI:1196453)): mouse *Klhl7* (MGI:1196453, NCBI Gene 52323, NCBITaxon:10090 (Mus musculus)); rat *Klhl7* (RGD:1305564); zebrafish *klhl7* (ZDB-GENE-130212-1); *Xenopus tropicalis* *klhl7* (XB-GENE-971613).
- **Conservation.** The protein is 99% conserved between human and cow and 96% between human and frog (Angius 2016).
- **Transmission.** Not applicable, as this is a genetic disease.

---

## 15. Model Organisms

**No published animal model of PERCHING syndrome was found.** This is a major gap.

| Resource | Status |
|---|---|
| *Klhl7*^tm1Tchi^ ([MGI:7493229](https://www.informatics.jax.org/allele/MGI:7493229)) | Conditional-ready lacZ mouse allele; strain at RIKEN; no phenotype listed |
| *Klhl7*^tm1.1Tchi^ ([MGI:7526230](https://www.informatics.jax.org/allele/MGI:7526230)) | Cre-recombined deletion with reporter; strain available; no phenotype listed |
| *Klhl7*^tm1a(EUCOMM)Hmgu^ ([MGI:4942119](https://www.informatics.jax.org/allele/MGI:4942119)) | Embryonic stem cell lines only; no mouse strain listed |
| IMPC | 0 of 24 physiological systems tested ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1196453)) |

**Database caution.** Alliance links *Klhl7* to brachydactyly mouse models. These genotypes involve *Shh*^Dsh^ or chromosome 5 inversions, so they should not be used as models of PERCHING syndrome.

I now have the full primary text of the defining 2016 paper plus all the ontology IDs and database facts. I have enough to write the report.

The file write wasn't permitted, so I'll deliver the full report inline below.

---

# PERCHING Syndrome — Comprehensive Disease Characteristics Report

**Disease:** PERCHING syndrome · **MONDO:** `MONDO:0014890` · **OMIM:** `#617055` · **Causal gene:** **KLHL7** (`HGNC:15646`, kelch like family member 7)

**Interpretation note (stated up front):** This report covers the autosomal-recessive multisystem disorder caused by **biallelic loss-of-function variants in _KLHL7_**, named "PERCHING syndrome" and also catalogued as Crisponi/cold-induced sweating syndrome type 3 (CISS3) and KLHL7-related Bohring-Opitz-like/Crisponi-overlap syndrome. It must **not** be confused with **retinitis pigmentosa 42 (RP42, `MONDO:0013052`, OMIM 612943)** — a clinically distinct, non-syndromic, _autosomal-dominant_ retinal dystrophy caused by _monoallelic_ _KLHL7_ variants in different protein domains. Both diseases map to the same gene; the identifiers above anchor this report to the recessive multisystem disorder.

**Evidence-sourcing statement:** Every specific claim below was retrieved this session from PubMed/Europe PMC, the **full open-access text of the defining paper (Angius et al. 2016, AJHG, read in full from a repository PDF)**, NCBI E-utilities (ClinVar, Gene), Ensembl VEP, the JAX HPO annotation API, OLS4 (MONDO/HP/GO/CL/UBERON/NCIT/CHEBI), HGNC, UniProt, MGI, IMPC, and the Alliance of Genome Resources. **OMIM.org, Orphanet, GeneReviews, and several publisher sites blocked automated access**, so a few items are flagged as indirectly sourced. The literature is small (≈19–22 reported patients across ~8 primary publications since 2016); where only an abstract was retrievable, this is noted.

---

## 1. Disease Information

PERCHING syndrome is a rare **autosomal-recessive multisystem developmental disorder** characterized by global developmental delay, dysmorphic facial features, feeding and respiratory difficulties with poor overall growth, axial hypotonia, and joint contractures; variable additional features include retinitis pigmentosa, cardiac and genitourinary anomalies, and abnormal sweating (UniProt Q8IXQ5 disease annotation; OMIM 617055).

It was first delineated as a **"Crisponi/CISS1-like phenotype"** by Angius et al. 2016 (PMID 27392078), then expanded to a **"Bohring-Opitz-like phenotype"** by Bruel et al. 2017 (PMID 29074562). The acronym **PERCHING** was proposed by Jeffries et al. 2019 (PMID 30300710); per OMIM each letter denotes paired features — **P**ostural/**P**alatal abnormalities, **E**xophthalmos/**E**nteral-tube dependency, **R**espiratory distress/**R**etinitis pigmentosa, **C**amptodactyly, **H**ypertelorism/**H**irsutism, **I**ntellectual disability, **N**eurologic malformations, **G**rowth/genitourinary anomalies (letter-to-feature mapping approximate; OMIM page could not be read in full).

**Key identifiers (retrieved this session):**
- MONDO `MONDO:0014890` (not obsolete); OMIM `617055` (phenotype), gene _KLHL7_ `611119`.
- Orphanet `603684` and related `603689` ("KLHL7-related Bohring-Opitz-like syndrome"); ClinVar also maps to Orphanet `157820`. (Orphanet pages blocked; IDs from OLS4/ClinVar.)
- DOID `DOID:0080331`; UMLS `C4310742`; MedGen `934709`; GARD `0018278`. **MeSH:** none in the MONDO record.
- **ICD-10/ICD-11:** no specific code retrieved.

**Synonyms (OLS4):** cold-induced sweating syndrome type 3; CISS3; Crisponi/cold-induced sweating syndrome 3; KLHL7 cold-induced sweating syndrome; KLHL7-related Bohring-Opitz-like/cold-induced-sweating-like overlap syndrome; cold-induced sweating syndrome caused by mutation in KLHL7; PERCHING.

**Nature of information:** Derived from **individual patient-level case reports/small series** (not population registries). The JAX HPO disease model for OMIM:617055 is built chiefly on PMID 27392078.

---

## 2. Etiology

**Primary cause — genetic (Mendelian, monogenic).** Caused by **biallelic (homozygous or compound-heterozygous) pathogenic variants in _KLHL7_** at **7p15.3**. Verbatim (Angius 2016, full text): *"exome sequencing and targeted Sanger sequencing identified four homozygous disease-causing mutations in kelch-like family member 7 (KLHL7), affecting the Kelch domains of the protein."* Mechanism = **loss of KLHL7 function** as a CUL3-based E3-ubiquitin-ligase substrate adaptor.

**Genetic risk / susceptibility.** A fully penetrant recessive disorder. The operative risk factor is **biparental carriership**, amplified by **consanguinity** — all four defining families were **consanguineous, Turkish** (Angius 2016: *"All families carrying mutations in KLHL7 were of Turkish origin and consanguineous"*). Later consanguineous Iranian (PMID 31953236, 38333279) and other families, with homozygosity-by-descent (13.6 Mb run of homozygosity around _KLHL7_ in Kanthi 2019, PMID 30142437).

- **Modifier genes:** none established; striking intra-/inter-familial variability unexplained (siblings with identical p.Arg326* differ — PMID 30300710).
- **Allele-domain gradient:** _monoallelic_ BTB/BACK missense → dominant RP42; _biallelic_ Kelch-domain/truncating → severe recessive syndrome.

**Environmental/infectious/lifestyle factors, protective factors, gene–environment interactions:** **Not applicable** as causes. Fever and respiratory infections are manifestations/complications, not exposures. No protective factors reported.

---

## 3. Phenotypes

The authoritative machine-readable set is the **JAX HPO annotation for OMIM:617055** (source mainly PMID 27392078), supplemented by per-patient full-text data. All frequencies are small-denominator estimates (≤~22 patients total).

**HPO-annotated phenotypes (JAX, OMIM:617055):**

| HPO term | Label | Frequency | Source |
|---|---|---|---|
| `HP:0012385` | Camptodactyly | 5/5 | PMID 27392078 |
| `HP:0005280` | Depressed nasal bridge | 5/5 | PMID 27392078 |
| `HP:0011968` | Feeding difficulties | 5/5 | PMID 27392078 |
| `HP:0002015` | Dysphagia | 5/5 | PMID 27392078 |
| `HP:0003593` | Infantile onset | 5/5 | PMID 27392078 |
| `HP:0001945` | Fever (hyperthermia) | 4/4 | PMID 27392078 |
| `HP:0000218` | High palate | 4/4 | PMID 27392078 |
| `HP:0000293` | Full cheeks | 4/5 | PMID 27392078 |
| `HP:0034392` | Joint contracture | 3/4 | PMID 27392078 |
| `HP:0000510` | Rod-cone dystrophy (RP) | 2/3 | PMID 27392078 |
| `HP:0001249` | Intellectual disability | 1/3 | PMID 27392078 |
| `HP:0025278` | Cold-induced sweating | 1/5 | PMID 27392078 (see erratum) |
| `HP:0000961` | Cyanosis | 1/5 | PMID 27392078 |
| `HP:0002098` | Respiratory distress | (unstated) | OMIM:617055 |
| `HP:0002650` | Scoliosis | 0/4 | PMID 27392078 (negative in cohort) |
| `HP:0000007` | Autosomal recessive inheritance | — | PMID 27392078 |

**Additional phenotypes from primary reports (suggested HPO terms):** global/severe developmental delay `HP:0001263`/`HP:0011344`, absent speech `HP:0001344`; axial/severe hypotonia `HP:0008936`/`HP:0006829`; microcephaly `HP:0000252`; seizures `HP:0001250` (Makay 2022 — several/day despite valproate+phenobarbital); **glabellar/forehead nevus flammeus `HP:0007413`** (Bruel 2017; Yilmaz Gulec 2022; Kanthi 2019); proptosis/exophthalmos `HP:0000520`, hypertelorism `HP:0000316`, blepharophimosis `HP:0000581`, micrognathia `HP:0000347`, low-set/dysplastic ears `HP:0000369`, thin upper lip `HP:0000219`, anteverted nares `HP:0000463`; "Bohring-Opitz posture" (ulnar deviation `HP:0003049`); toe syndactyly `HP:0001770`, overlapping toes `HP:0001845`; **thin/hypoplastic corpus callosum `HP:0033725`/`HP:0002079`, periventricular nodular heterotopia `HP:0032388`, delayed myelination `HP:0002188`** (Kanthi 2019); spasticity `HP:0001257`, hyperreflexia `HP:0001347`, or absent deep-tendon reflexes; cleft/narrow palate `HP:0000175`; cardiac septal defects `HP:0001671`/ASD `HP:0001631` (Cheraghi 2020); genitourinary anomalies `HP:0000119`; recurrent fever `HP:0001954`, recurrent respiratory infections `HP:0002205`, GERD `HP:0002020`; IUGR `HP:0001511`, polyhydramnios `HP:0001561`; hirsutism `HP:0001007`; **early/childhood death `HP:0003819`, neonatal death `HP:0003811`**.

**Ophthalmologic phenotype:** RP in the recessive disease is **early-onset (<6 y)** — documented in Angius survivors CS_258 (pigmentary change + pale discs at 6 y) and CS_260 (pigmentary retinopathy at 4 y). Biallelic cases show a **distinctive maculopathy** — bull's-eye maculopathy `HP:0011504`, optic disc pallor `HP:0000543`, peripapillary atrophy `HP:0500087`, attenuated vessels `HP:0007843`, RPE mottling `HP:0007814` (Heng 2019, PMID 30997404). Verbatim: *"This paper expands the retinal phenotype to include a distinctive maculopathy."*

**Characteristics:** onset congenital/neonatal–early-infantile; severity severe and often lethal in infancy, minority surviving with profound disability; course = critical neonatal instability + progressive RP + static/slowly-evolving neurodisability.

**Cold-induced sweating caveat (important).** The **2018 erratum (PMID 29625027)** corrected Table 1: CS_258 was mis-scored positive; **cold-induced sweating was NOT observed in any KLHL7 individual** in that cohort (*"did not observe cold-induced sweating for any individuals in the cohort with mutations in KLHL7"*). First genuine report of cold-induced sweating with biallelic KLHL7 = Kanthi 2019 (PMID 30142437: *"This is the first report of a child with biallelic mutations in KLHL7 manifesting cold induced sweating"*). Sweating is therefore **rare** in KLHL7 disease and distinguishes it from CRLF1/CLCF1 CS/CISS1.

**Quality-of-life impact:** no formal QoL instrument data (none exist). Qualitatively profound: non-verbal, non-ambulatory, enteral-tube-dependent, severely visually impaired survivors (Heng 2019: *"Both patients had severe mental disabilities prohibiting any detailed testing of visual function"*).

---

## 4. Genetic / Molecular Information

**Causal gene:** **_KLHL7_** — `HGNC:15646`; **7p15.3**; Entrez `55975`; Ensembl `ENSG00000122550`; UniProt **Q8IXQ5** (586 aa); gene OMIM `611119`; MANE transcript **NM_001031710.3** (older reports: .2; one used NM_018846). Aliases: RP42, SBBI26.

**Domain architecture (UniProt):** BTB (44–111), BACK (146–248), six Kelch repeats (294–575) forming a β-propeller.

**Genotype–domain correlation (central):** Recessive PERCHING/CISS3 = truncating/missense in or near the **Kelch** (substrate-binding) domain + BTB-domain truncating/in-frame variants (LOF). Dominant RP42 = heterozygous **BTB/BACK ("3-box")** missense (p.Ser150Asn, p.Ala153Thr/Val, p.Asn145Asp/Tyr, p.Cys158Arg) acting **dominant-negatively** on CUL3 binding (Kigoshi 2011 PMID 21828050; Oh 2019 PMID 31856884).

**Defining pathogenic variants (Angius 2016, full text; 5 patients / 4 consanguineous Turkish families; NM_001031710.2):**

| cDNA | Protein | Exon/domain | Family | ClinVar SCV |
|---|---|---|---|---|
| c.1261T>A | p.Cys421Ser | 9 / Kelch | C (CS_144) | SCV000268116 |
| c.1022delT | p.Leu341Trpfs*9 | 8 / Kelch (truncating) | F (CS_258, CS_259) | SCV000268118 |
| c.1258C>T | p.Arg420Cys | 9 / Kelch | G (CS_260) | SCV000268117 |
| c.1115G>A | p.Arg372Gln | 8 / Kelch | L (CS_169) | SCV000268119 |

(OMIM allelic variants `611119.0004–0007`.)

**Additional reported variants (case reports + ClinVar + Ensembl VEP gnomAD AFs):**
- **c.976C>T, p.Arg326*** — Jeffries 2019 (PMID 30300710; "PERCHING" coined). rs77078070; gnomAD exome ~2.1×10⁻⁵ (AMR ~8.9×10⁻⁵, FIN genome ~1.9×10⁻⁴).
- **c.1051C>T, p.Arg351*** — Heng 2019 (biallelic, maculopathy). rs746612410; gnomAD exome ~1.4×10⁻⁵; ClinVar Pathogenic (VCV000804273).
- **c.181_183delTGT, p.Val61del** (in-frame, BTB) — Kanthi 2019 (cold-induced sweating + PVNH); absent from gnomAD/1000G/ESP.
- **c.249del, p.Phe83fs** (=p.Phe83Leufs*3, BTB) — Cheraghi 2020 (Iranian sibs; BOS-like + cardiac septal defects + retinal/optic atrophy); ClinVar P/LP (VCV000691635).
- **c.944delG, p.Ser315Thrfs*23** (LP) + **c.793+5G>C** (intronic VUS) compound-het — Makay 2022 (first African patient). c.793+5G>C = rs375718274, gnomAD genome ~3.3×10⁻⁵ (AFR ~9.7×10⁻⁵); ClinVar conflicting.
- **c.642G>C, p.Trp214Cys** — Yilmaz Gulec 2022 (novel, Turkish); ClinVar Pathogenic (VCV001527856).
- **Deep-intronic/leaky-splice** detectable only by genome+transcriptome: deep-intronic neo-exon (Lecoquierre 2023, PMID 37076692); c.936+3_936+22del → exon 6–7 skipping, r.619_936del/p.(Val207_Lys312del) (Jaramillo Oquendo 2026; patient ambulant at 17).
- **c.110T>G, p.Val37Gly** — Ghelichi-Ghojogh 2024 (first Iranian case); **VUS** (CADD 27.6, GERP 5.78; absent from gnomAD/Iranome) — causal role uncertain.

**Variant classification (ClinVar `KLHL7[gene] AND PERCHING`, 29 records):** 7 Pathogenic, 1 P/LP, 7 Likely-pathogenic, 5 Conflicting, 6 VUS, 3 Benign. Gene-wide: 57 pathogenic variants. Most PERCHING variants are condition-labelled "KLHL7-related Bohring-Opitz-like and Crisponi/cold-induced-sweating-like overlap syndrome."

**Variant types:** nonsense, frameshift, canonical/deep-intronic splice, in-frame deletion, and Kelch-domain missense. All germline; **no somatic origin** relevant (somatic _KLHL7_ events — KLHL7-BRAF fusion in mesoblastic nephroma PMID 32590884, HCC/glioma up-regulation — are unrelated oncologic contexts).

**Allele frequencies (gnomAD):** all pathogenic alleles ~10⁻⁵–10⁻⁶; sub-population peaks (AMR/FIN/AFR/EAS) suggest local ancestral haplotypes rather than a global founder.

**Functional consequence — loss of function (Angius 2016):**
1. Truncating p.Leu341Trpfs*9: *"KLHL7 (c.1022delT [p.Leu341Trpfs*9]) protein is absent, as seen by western blotting, most likely resulting in nonsense-mediated mRNA decay with a loss of function."*
2. Kelch-domain missense (p.Cys421Ser, p.Arg420Cys, p.Arg372Gln): expressed, localize normally, and **still co-localize with CUL3** (unlike dominant-RP BACK mutants) → inferred failure to **recognize/bind substrate**: *"we hypothesize that the loss-of-function mutants identified here in KLHL7 interfere with recognition and binding to the substrate(s)."*

**Modifier genes / epigenetics / chromosomal abnormalities:** none established (single-gene; normal CMA/karyotype; no epigenetic signature).

---

## 5. Environmental Information

**Not applicable.** Monogenic recessive disorder with no established environmental, toxic, infectious, or lifestyle etiologic contributors. The main non-genetic variable is **parental consanguinity** (population-genetic, not environmental). Recurrent fevers/infections are secondary complications.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic LOF variant in _KLHL7_** (truncating → NMD/absent protein; or Kelch-domain missense → substrate-binding-defective protein) **leads to** loss of functional KLHL7 (demonstrated by western blot for p.Leu341Trpfs*9; inferred for missense).
2. Loss of KLHL7 **results in** a non-functional **BCR(KLHL7) = CUL3–RBX1–KLHL7 E3 ubiquitin-ligase complex** — specifically failure of the substrate-recognition arm, since KLHL7 assembles with CUL3 via BTB/BACK and captures substrate via the Kelch β-propeller (UniProt Q8IXQ5; Kigoshi 2011; Canning 2013, PMID 23349464).
3. Defective substrate recognition **leads to** **failure of K48-linked polyubiquitination** of target protein(s) (Kim 2017 shows KLHL7 ubiquitinates nucleolar TUT1, PMID 29032201).
4. Failed ubiquitination **results in** **accumulation of un-degraded substrate(s)**. Verbatim: *"Failure to ubiquitinate target proteins could result in accumulation of the substrate, leading to long-term cellular toxicity within the photoreceptors."* **[The physiologic substrate(s) in affected tissues remain unknown — this step is inferred.]**
5a. **(Retinal branch)** Substrate accumulation **leads to** proteotoxicity in metabolically active **photoreceptors** → **early-onset retinitis pigmentosa/maculopathy** (`HP:0000510`). Kim 2017 links KLHL7 to **nucleolar integrity** via TUT1 (`GO:0007000`).
5b. **(Neurodevelopmental/systemic branch)** Loss of KLHL7-dependent proteostasis in developing CNS/other tissues **results in** global developmental delay, brain malformations (thin corpus callosum, PVNH, delayed myelination), hypotonia, dysmorphism, contractures, and impaired brainstem control of feeding/respiration/thermoregulation → neonatal hyperthermia, dysphagia, respiratory distress driving early mortality. **[This link is inferred; no mechanistic experiments exist. Makay 2022 frames the disorder as an "encephalopathy."]**

**Upstream vs downstream:** upstream = _KLHL7_ LOF + BCR(KLHL7) E3-ligase failure; downstream = tissue-specific substrate accumulation/proteotoxicity → organ phenotypes. One molecular lesion → divergent retinal and neurodevelopmental branches.

**Pathways/processes/terms:** UPS, CUL3-RING (BCR) assembly. GO: `GO:0016567` (protein ubiquitination), `GO:0000209` (polyubiquitination), `GO:0070936` (K48-linked ubiquitination), `GO:0043161` (proteasomal degradation); component `GO:0031463` (Cul3-RING ubiquitin ligase complex); activity `GO:1990756` (ubiquitin-like ligase-substrate adaptor activity); candidate `GO:0007000` (nucleolus organization), `GO:0045494` (photoreceptor cell maintenance), `GO:0001895` (retina homeostasis). Protein dysfunction via absent protein (NMD) or substrate-binding-defective β-propeller (disrupted Arg420–Glu452 and Arg372–Glu401 salt bridges; PDB 3II7). Cell types (CL): `CL:0000604` rod, `CL:0000573` cone, `CL:0000210` photoreceptor, `CL:0002586` RPE, `CL:0000540` neuron, `CL:0000057` fibroblast.

**Metabolic/immune/lipidomic/epigenetic/omics:** no specific metabolic, autoimmune, or lipidomic defect; immune system not primarily involved (infections secondary). No disease-specific transcriptomic/proteomic/metabolomic/single-cell/CRISPR datasets exist for PERCHING. Functional work is limited to transfection/western/co-localization (Angius 2016) and TUT1 assays (Kim 2017).

---

## 7. Anatomical Structures Affected

- **Primary organs/systems:** **brain/nervous system** (`UBERON:0000955`; cerebral cortex `UBERON:0000956`; corpus callosum `UBERON:0002336`; spinal cord `UBERON:0002240`) — developmental delay, hypotonia, seizures, malformations; **eye/retina** (`UBERON:0000966`; neural retina `UBERON:0003902`; macula `UBERON:0000053`; optic disc `UBERON:0001783`) — early-onset RP; craniofacial/palate; **musculoskeletal/joints** (`UBERON:0000982`); **respiratory** and **upper GI/oropharynx** (feeding/swallowing failure → enteral-tube dependence).
- **Secondary/variable:** **heart** (`UBERON:0000948`; interatrial septum `UBERON:0002085`), **genitourinary** (`HP:0000119`), skin/thermoregulation, growth.
- **Tissue/cell:** photoreceptors (rod/cone), CNS neurons, skeletal muscle (`UBERON:0001134`). KLHL7 highest in heart, CNS, testis (`UBERON:0000473`) (UniProt).
- **Subcellular (GO CC, UniProt):** cytoplasm/cytosol `GO:0005737`/`GO:0005829`, perinuclear region `GO:0048471`, nucleolus `GO:0005730`, nucleoplasm `GO:0005654`, Cul3-RING complex `GO:0031463`.
- **Lateralization:** bilateral/symmetric.

---

## 8. Temporal Development

- **Onset:** **congenital/neonatal** (`HP:0003623`); several features prenatal (IUGR, polyhydramnios, CNS anomalies — Horton-Bell 2022 first prenatal diagnosis, PMID 36217303). Acute/critical neonatal crises on a chronic congenital-malformation/encephalopathy background.
- **Progression/mortality:** **high early mortality** — in Angius, **3/5 died in the first years of life** (at **7, 21, and 24 months**; full-text Table 1). Survivors: static-to-slowly-progressive neurodisability + progressive early-onset RP.
- **Duration:** chronic/lifelong in survivors; frequently fatal in infancy/early childhood.
- **Critical period:** the neonatal–early-infantile window (greatest vulnerability and greatest supportive-intervention leverage).
- **Remission:** none.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (`HP:0000007`), biallelic.
- **Penetrance/expressivity:** complete penetrance of the biallelic genotype but **highly variable expressivity**, even within families (*"highlight the high phenotypic heterogeneity associated with mutations in KLHL7"*).
- **Anticipation:** not applicable.
- **Mosaicism/carriers:** no mosaicism reported; carriers asymptomatic. No formal carrier-frequency estimate; gnomAD AFs ~10⁻⁵–10⁻⁶ imply very low carrier rate (raised locally by consanguinity).
- **Founder effects/consanguinity:** no global founder; **consanguinity dominant risk amplifier** (Turkish, Iranian, Guatemalan, Central African, UK families). Sub-population AF peaks suggest local ancestral haplotypes.
- **Epidemiology:** **Ultra-rare.** No prevalence/incidence published (Orphanet record not retrievable). Known from ≈**19–22 patients** across ~8 publications (2016–2026); Makay 2022 cites 18 prior patients since 2016. Angius 2016: KLHL7 explains **~6.7%** of CRLF1-negative CS/CISS1-like cases (5/64 cases, 60 families).
- **Demographics:** both sexes (M and F in defining cohort; no clear sex bias). Congenital/infantile onset; living-patient age distribution skewed young by high early mortality.
- **Taxon context:** _Homo sapiens_ `NCBITaxon:9606`.

---

## 10. Diagnostics

**Diagnosis is molecular**, prompted by clinical gestalt (neonatal hypotonia + feeding/respiratory difficulty + dysmorphism + contractures ± retinopathy).

**Genetic testing:**
- **WES** — historical diagnostic route (Angius 2016; Bruel 2017 + GeneMatcher). `NCIT:C101295`.
- **WGS** — incl. trio/duo clinical WGS (Makay 2022; `NCIT:C101294`). **Genome + RNA-seq (short- and long-read) needed for deep-intronic/leaky-splice variants** missed by exome (Lecoquierre 2023 PMID 37076692: *"We identified three new genetic diagnoses, none of which affected the coding regions"*; Jaramillo Oquendo 2026 HiFi long-read RNA-seq).
- **Panels:** _KLHL7_ on inherited-retinal-dystrophy and arthrogryposis/lethal-multiple-congenital-contracture panels (Turgut 2024 PMID 38278647).
- **Prenatal diagnosis:** rapid trio exome on amniotic fluid + parental blood (Horton-Bell 2022: *"first published prenatal diagnosis of PERCHING syndrome"*).
- CMA/karyotype/FISH/mtDNA/repeat-expansion: **non-diagnostic** (single-gene SNV/indel).

**Transcriptome (RNA-seq):** adjunct to validate non-coding/splice variants (reduced/mono-allelic expression, aberrant splicing).

**Clinical/imaging/electrophysiology:** brain MRI (thin/hypoplastic corpus callosum, PVNH, delayed myelination); ophthalmology (fundoscopy, OCT, fundus autofluorescence, **ERG** — often unobtainable in non-cooperative children, sweep-VEP used instead in Angius 2016); echocardiography (septal defects). Routine labs non-specific (Kanthi 2019: normal CBC/LFTs). No disease-specific biomarker/enzyme assay.

**Differential diagnosis (all overlap neonatally):**
- **Crisponi/CS/CISS1** (`MONDO:0010091`, _CRLF1_ `HGNC:2364`) and **CISS2** (`MONDO:0012467`, _CLCF1_ `HGNC:17412`) — true cold-induced sweating; ~90% CRLF1, ~10% CLCF1. KLHL7 cases usually **lack** cold-induced sweating and **add** retinopathy/brain malformation (Yilmaz Gulec 2022).
- **Bohring-Opitz syndrome** (`MONDO:0011510`, _ASXL1_ `HGNC:18318`) — KLHL7 cases ASXL1-negative, recessive (Bruel 2017).
- **Stüve-Wiedemann** (`MONDO:0031280`, _LIFR_), **Schaaf-Yang** (`MONDO:0014243`, _MAGEL2_), **CLIFAHDD/_NALCN_** (`MONDO:0014556`), **DEE-11/_SCN2A_** (`MONDO:0013388`) — "unpredicted alternative diagnoses" in CS/CISS-like cohorts (Angius 2019 PMID 30859550; Buers 2020 PMID 31497877).

**Screening:** no newborn-screening program; **cascade carrier testing** and **preconception/prenatal counseling** in consanguineous families.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **guarded, high early mortality** — **3/5 (60%) died in first years of life** (7, 21, 24 months; Angius 2016). OMIM notes early death common. No formal survival statistics (cohort too small).
- **Life expectancy:** markedly reduced; broad range — some survive to childhood (Angius survivors), young adulthood (Heng 2019 sibs aged 19 and 21; Jaramillo Oquendo 2026 ambulant at 17).
- **Morbidity/disability:** profound multidomain disability — non-verbal, non-/barely-ambulatory, enteral-tube-dependent, severely visually impaired, contractures (Heng 2019 quote above).
- **Complications:** aspiration/recurrent respiratory infections, feeding failure/malnutrition, hyperthermic crises, seizures, progressive visual loss, growth failure.
- **Prognostic factors:** complete-LOF genotypes + severe neonatal respiratory/feeding compromise → worse; hypomorphic/leaky-splice alleles may allow longer survival with ambulation. No validated prognostic biomarker.
- **Recovery:** none for structural/neurodevelopmental deficits; supportive care only. No QoL-instrument data.

---

## 12. Treatment

**No disease-modifying or curative therapy; management is entirely supportive/multidisciplinary.** No KLHL7-targeted therapy exists; **no registered clinical trials** (ClinicalTrials.gov KLHL7 query returned no studies).

- **Supportive/critical care** (`NCIT:C15747`): cooling for hyperthermic crises; respiratory support/oxygen (`NCIT:C94624`); airway management (mechanical ventilation `NCIT:C70909`, tracheostomy `NCIT:C15341`).
- **Nutrition:** nasogastric → **gastrostomy** (`NCIT:C52006`); **fundoplication** (`NCIT:C91834`) for severe reflux (Heng 2019 sibs).
- **Seizures:** anticonvulsants (`NCIT:C264`) — valproic acid (`NCIT:C29536`; `CHEBI:39867`), phenobarbital (`NCIT:C739`; `CHEBI:8069`); control often incomplete (Makay 2022).
- **Rehabilitation:** physical therapy (`NCIT:C15302`), occupational therapy (`NCIT:C121351`), speech/feeding therapy, contracture management, low-vision support.
- **Transfusion** as indicated (`NCIT:C15192`; Makay 2022).
- **Genetic counseling** (`NCIT:C15240`).
- **Cold-induced sweating (when present):** by analogy to CRLF1/CLCF1 CS/CISS — **clonidine** (`NCIT:C380`), clonidine+amitriptyline, or moxonidine (GeneReviews); applicability to rare KLHL7 sweating unproven.
- Pharmacogenomics/gene/cell/RNA/targeted/immuno/curative-surgical therapy: none applicable.

**Outcomes:** no response-rate data; supportive care does not alter the disorder. Strategy is symptom-directed/palliative given high mortality.

---

## 13. Prevention

- **Primary prevention:** not possible individually; population-level — reduce consanguinity-associated recessive risk via education and **premarital/preconception carrier screening**.
- **Genetic counseling** (`NCIT:C15240`): recurrence risk **25%** per pregnancy; cascade carrier testing; reproductive options; variable/severe prognosis.
- **Secondary prevention/reproductive options:** **prenatal diagnosis** (feasible — Horton-Bell 2022) and **PGT-M** once familial variants known; **carrier screening** of relatives.
- **Tertiary prevention:** anticipatory management — aggressive thermoregulation, aspiration precautions + early enteral feeding, respiratory surveillance/immunization, seizure control, ophthalmologic monitoring/low-vision support.
- **Immunization/public-health/environmental:** not disease-specific (standard pediatric immunization prudent given respiratory vulnerability).

---

## 14. Other Species / Natural Disease

- **Orthologs (Alliance):** mouse _Klhl7_ `MGI:1196453` (NCBI Gene 52323, chr 5); rat `RGD:1305564`; zebrafish `ZFIN:ZDB-GENE-130212-1`; _Xenopus tropicalis_ `Xenbase:XB-GENE-971613`; human `HGNC:15646`. Deep conservation: Angius 2016 reports **~99% human–cow and ~96% human–frog identity**, with substrate-recognition salt-bridge residues conserved to fly/worm/plant.
- **Taxa:** `NCBITaxon:9606` (human), `NCBITaxon:10090` (mouse).
- **Natural disease in other species / veterinary relevance:** **none identified** (OMIA not queryable via E-utilities; no naturally occurring KLHL7 disease retrieved).
- **Zoonosis/transmission:** not applicable.

---

## 15. Model Organisms

**No published animal model recapitulating PERCHING syndrome was found** (a genuine gap, not merely retrieval failure): PubMed/Europe PMC searches returned no _Klhl7_ knockout/mutant mouse, zebrafish, or retina model; IMPC lists **zero significant phenotypes** and no viability call (`marker_symbol:Klhl7` numFound 0); Alliance returns **zero phenotype annotations** for the mouse gene.

- **Available mouse alleles (MGI `MGI:1196453`):** ~21 named alleles — EUCOMM/KOMP knockout-first conditional-ready **_Klhl7^tm1a(EUCOMM)Hmgu_** (`MGI:4942119`; ES cells available, 0 live strains at fetch) and **_Klhl7^tm1e(EUCOMM)Hmgu_** (`MGI:4942070`), RIKEN conditional/reporter **_Klhl7^tm1Tchi_** (`MGI:7493229`) and **_Klhl7^tm1.1Tchi_** (`MGI:7526230`), endonuclease-mediated (em) alleles, and gene-trap alleles — **no phenotype data attached** (several unpublished submissions).
  - *Caution:* MGI "disease model" hits for _Klhl7_ (brachydactyly) stem from linked `Shh^Dsh`/chr-5 inversion genotypes and **do not reflect _Klhl7_ function**.
- **In-vitro/cellular models actually used:** HeLa transfection (WT vs mutant KLHL7 ± CUL3) for localization/co-IP/western (Angius 2016; Kigoshi 2011; Kim 2017 TUT1 ubiquitination) — these established the LOF/dominant-negative mechanisms but are not disease models of the syndrome.
- **Phenotype recapitulation/limitations:** **unknown** — no model phenotyped against human PERCHING features. Absence of a reported constitutive-knockout phenotype may itself be informative (possible embryonic lethality, as for the related _Cul3_ knockout, is a hypothesis only).
- **Resources:** MGI, IMPC/IMSR, Alliance, ZFIN, RGD, Xenbase.

---

## Key references (PMID / identifier)

- **Angius A, et al.** Bi-allelic Mutations in KLHL7 Cause a Crisponi/CISS1-like Phenotype Associated with Early-Onset Retinitis Pigmentosa. Am J Hum Genet 2016;99(1):236–245. **PMID 27392078**; PMC5005468; DOI 10.1016/j.ajhg.2016.05.026 (full text read). **Erratum PMID 29625027** (cold-induced sweating corrected to absent).
- Bruel AL, et al. J Med Genet 2017;54(12):830–835. **PMID 29074562** (Bohring-Opitz-like).
- Jeffries L, et al. Eur J Med Genet 2019;62(9):103551. **PMID 30300710** (coined "PERCHING").
- Kanthi A, et al. Eur J Med Genet 2019;62(6):103528. **PMID 30142437** (BTB in-frame del; cold-induced sweating; PVNH).
- Cheraghi S, et al. Eur J Med Genet 2020;63(4):103849. **PMID 31953236**.
- Heng LZ, et al. BMJ Open Ophthalmol 2019;4(1):e000234. **PMID 30997404** (maculopathy; p.Arg351*).
- Makay P, et al. Am J Med Genet A 2022;188(9):2825–2831. **PMID 35670385** (first African patient; encephalopathy framing).
- Horton-Bell M, et al. Prenat Diagn 2022. **PMID 36217303** (first prenatal diagnosis).
- Yilmaz Gulec E, et al. Clin Genet 2022. **PMID 35699517** (Turkish CS/CISS spectrum).
- Ghelichi-Ghojogh M, et al. Ann Med Surg 2024. **PMID 38333279** (first Iranian case; VUS).
- Lecoquierre F, et al. Hum Genet 2023. **PMID 37076692** (deep-intronic, genome+transcriptome).
- Buers I, et al. Clin Genet 2020;97(1):209–221. **PMID 31497877** (CS/CISS review).
- Mechanism: Kigoshi Y, et al. J Biol Chem 2011 **PMID 21828050**; Kim J, et al. Biochem Biophys Res Commun 2017 **PMID 29032201** (TUT1/nucleolus); Canning P, et al. J Biol Chem 2013 **PMID 23349464** (Cul3–BTB-Kelch structure).
- Dominant RP42 (contrast): Friedman JS, et al. 2009 **PMID 19520207**; Hugosson T, et al. 2010 **PMID 20547956**; Wen Y, et al. 2011 **PMID 22084217**; Oh JK, et al. 2019 **PMID 31856884**.
- Databases: OMIM 617055/611119; MONDO:0014890; UniProt Q8IXQ5; HGNC:15646; ClinVar; Ensembl VEP; JAX HPO (OMIM:617055); MGI:1196453 / IMPC / Alliance.

---

### Coverage gaps (blocked sources)
OMIM full entry/clinical synopsis (403), Orphanet (bot-check), GeneReviews (bot-check), and several publisher full texts (403) could not be read directly; those facts came from abstracts, Europe PMC/NCBI APIs, repository copies, or search snippets as noted. **No disease-specific omics datasets, validated animal model, published prevalence/incidence figure, or interventional trial exists** for PERCHING syndrome in the retrievable literature.

---

A note on process: I attempted to save this as a Markdown file in the working directory, but the write wasn't permitted in this session, so the full report is delivered inline above. If you'd like it as a file, approving a write (or telling me a path you've pre-authorized) will let me save it.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 32 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27392078` *(abstract only)*: "of Turkish origin and consanguineous"
  - Text part not found as substring: 'of Turkish origin and consanguineous' (note: only abstract available for PMID:27392078, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2016.05.026`: "of Turkish origin and consanguineous"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:29625027`: "the authors did not observe cold-induced sweating for any individuals in the cohort with mutations in KLHL7"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 144 |
| Resolved | 125 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 8 |
| Terms whose name was checked | 71 |
| Terms named correctly | 69 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001945` (2 mentions) - the report calls it "Fever (hyperthermia)"; HP calls it **Fever**, and lists "Hyperthermia" among its other names
- `HP:0000510` (3 mentions) - the report calls it "Rod-cone dystrophy", "Rod-cone dystrophy (RP)"; HP calls it **Rod-cone dystrophy**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000510` - called "Rod-cone dystrophy", "Rod-cone dystrophy (RP)"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617055` (7 mentions), reported as "(unstated)"
- `MGI:1196453` (8 mentions)
- `RGD:1305564` (2 mentions), reported as "Klhl7"
- `MGI:7493229` (4 mentions)
- `MGI:7526230` (4 mentions)
- `MGI:4942119` (4 mentions)
- `DOID:0080331` (1 mention)
- `MGI:4942070` (1 mention)

125 of 144 terms resolved to a current term; the rest could not be looked up either way.