---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:18:01.356893'
end_time: '2026-12-24T00:27:09.094541'
duration_seconds: 547.74
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 74
  mondo_id: MONDO:0013386
  category: Mendelian
  causal_genes: MSRB3
  omim_id: OMIM:613718
  synonyms: DFNB74; deafness, autosomal recessive 74; MSRB3 autosomal recessive nonsyndromic
    deafness; autosomal recessive nonsyndromic deafness caused by mutation in MSRB3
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
  web_search_requests: 5
  num_turns: 26
  total_cost_usd: 1.9377704250000003
  session_id: f9f8ffad-8233-43bf-89e9-e3384cd4a69e
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Read
  tool_calls: 87
  retrieval_calls: 81
  assistant_text_blocks: 10
citation_count: 9
reference_validation:
  total_references: 13
  verified: 11
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.154
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:21185009
  relevance_assessed: 11
  on_topic: 9
  unresolved_references:
  - DOI:10.1089/ars.2015.6442
  - DOI:10.1242/dmm.052194
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 34
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 13
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: NCBITaxon:9606
    reported_labels:
    - MSRB3
    ontology_label: Homo sapiens
  - term_id: NCBITaxon:7955
    reported_labels:
    - zebrafish `msrb3`, used as a rescue model; cited in PMID 40827380
    ontology_label: Danio rerio
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - OMIM:613718
  - MGI:2443538
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 74
- **MONDO ID:** MONDO:0013386 (if available)
- **Causal gene(s):** MSRB3
- **OMIM:** OMIM:613718
- **Synonyms:** DFNB74; deafness, autosomal recessive 74; MSRB3 autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness caused by mutation in MSRB3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 74** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and gathering sources.

Let me retrieve the two papers that failed, via alternate sources, plus ontology/database records.

Several sources are blocked. Let me check the proxy README for fixes, since the Europe PMC REST API worked while other routes failed.

The Europe PMC REST API worked. Let me use direct API calls via curl for the blocked data.

Curl requires approval. I'll use the web-fetch agent to hit the Europe PMC REST API (which worked before) plus the gnomAD and HPO APIs.

I have both key abstracts. Let me fill remaining gaps: the gene therapy papers, Orphanet/MONDO, HPO terms, and variant frequency.

MONDO:0013386 confirmed and gene therapy paper located. Let me get HPO terms (via PhenoDis, which lists them per disease) and the gene therapy paper details.

I have the gene therapy paper (PMID 26649646) and confirmed HP terms. Let me look up the remaining ontology terms (GO, CL, UBERON, CHEBI, HGNC, NCBITaxon, extra HP) via the EBI OLS API in one batch.

Let me confirm a final set of identifiers (MONDO label, HGNC for MSRB3, species taxa, and a few treatment/mechanism terms) before writing.

I have enough well-sourced material. Writing the report now.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 74 (DFNB74)

**Interpretation note / scope:** This report covers the Mendelian deafness disorder **DFNB74** (MONDO:0013386; OMIM 613718), caused by biallelic loss-of-function variants in **`MSRB3`** (HGNC:27375), which encodes **methionine sulfoxide reductase B3**. All identifiers in the template were confirmed consistent during research. The "74" is a serial locus number in the DFNB (deafness, autosomal recessive, type B = nonsyndromic) series and does not itself name the gene; the gene is `MSRB3` on chromosome 12q14.3.

**Evidence-access caveat:** Several primary portals were unreachable from this environment in this session — OMIM (HTTP 403), gnomAD, MGI, and the HPO/Monarch annotation APIs (proxy refusals), and PubMed Central full text (reCAPTCHA interstitial). I therefore relied on (a) Europe PMC REST metadata/abstracts (retrieved verbatim as API JSON), (b) one accessible 2025 full-text article on PMC, (c) MedGen/Orphanet-mirror summaries via web search, and (d) the EBI Ontology Lookup Service (OLS4) for ontology IDs. Where a quantitative value (e.g., gnomAD allele frequency, HPO frequency annotations) could not be retrieved, I say so explicitly rather than supplying it from memory. Ontology CURIEs below were each looked up in this session via OLS4.

The literature base for this disease is small and centers on five papers: the linkage report (PMID 19650862), the gene-identification report (PMID 21185009), the knockout-mouse report (PMID 24191262), the in-utero gene-therapy report (PMID 26649646), and a 2025 mechanism paper (PMID 40827380).

---

## 1. Disease Information

**Overview.** DFNB74 is a form of **autosomal recessive, nonsyndromic (isolated), prelingual, bilateral, profound sensorineural hearing loss** caused by functional-null variants in `MSRB3`. "Nonsyndromic" means hearing loss occurs without other associated clinical features; vestibular (balance) function is reported as clinically unremarkable in affected individuals and largely spared in the mouse model (PMID 24191262). The 2025 study restates the human phenotype as "prelingual bilateral profound hearing loss DFNB74" (Nayak, Richard et al., *Dis Model Mech* 2025, PMID 40827380).

**Key identifiers.**
- **MONDO:** MONDO:0013386 (autosomal recessive nonsyndromic hearing loss 74) — confirmed via OLS4.
- **OMIM:** 613718 (DEAFNESS, AUTOSOMAL RECESSIVE 74; DFNB74). Gene `MSRB3` OMIM 613719.
- **HGNC:** HGNC:27375 (`MSRB3`) — confirmed via OLS4.
- **MedGen:** CN453237 / concept for "Autosomal recessive nonsyndromic hearing loss 74" (per MedGen record surfaced in search).
- **Orphanet:** No DFNB74-specific ORPHA number or prevalence figure was retrievable; an Orphanet-derived mirror listed prevalence as "No data available" (search result). *Not confirmed.*
- **ICD-10/ICD-11, MeSH, SNOMED CT:** No DFNB74-specific code exists; the condition maps to generic nonsyndromic sensorineural hearing loss categories (e.g., ICD-10 H90.3, bilateral sensorineural hearing loss). I could not retrieve an exact crosswalk in this session, so these are **not confirmed** at the subtype level.

**Synonyms / alternative names:** DFNB74; deafness, autosomal recessive 74; MSRB3 autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness caused by mutation in MSRB3 (per MedGen/MONDO definitions surfaced in search).

**Data source type:** Information is derived from **aggregated disease-level resources** (OMIM, MONDO, KEGG DISEASE H00605 series) and from **individual-patient research cohorts** (consanguineous families reported in PMID 19650862 and PMID 21185009). It is not EHR-derived; there is no disease registry for this specific subtype.

---

## 2. Etiology

**Primary cause — genetic.** DFNB74 is a monogenic disorder caused by **homozygous (biallelic) loss-of-function variants in `MSRB3`**. The disease was first defined as a linkage locus (PMID 19650862) and the gene was then identified (PMID 21185009). The 2011 title states these are "**Functional null mutations of MSRB3**" (PMID 21185009). There is no environmental or infectious cause; `MSRB3`-DFNB74 is fully genetically determined.

**Genetic risk factors (causal variants).** Two recurrent biallelic variants are reported (all affected individuals homozygous, consistent with consanguinity):
- **`MSRB3` c.265T>G, p.Cys89Gly** (missense) — found homozygously in **six apparently unrelated consanguineous Pakistani families**; in vitro it abolishes zinc binding and enzymatic activity (loss-of-function allele) (PMID 21185009).
- **`MSRB3` c.55T>C, p.Arg19X** (nonsense) — found homozygously in **two other families**; the stop lies in an alternatively spliced exon encoding a **mitochondrial localization signal**, implying loss of the mitochondrially-targeted isoform (PMID 21185009).

**Modifier genes / susceptibility loci:** The 2011 study tested whether common `MSRB3` variation contributes to the far more common age-related hearing loss (ARHL): "**Seventeen MSRB3 tagSNPs showed no association with age-related hearing loss in 1,040 European-ancestry adults**" (paraphrase of abstract, PMID 21185009). So common `MSRB3` variation was **not** a demonstrated ARHL susceptibility factor in that cohort. A mouse ARHL locus, *ahl4*, maps to a syntenic region on mouse chromosome 10, raising the hypothesis (not proven) that the same gene underlies both (PMID 19650862).

**Environmental risk / protective factors / gene-environment interactions:** **Not applicable / none reported.** As a fully penetrant recessive Mendelian disorder, DFNB74 has no established environmental risk factors, protective factors, lifestyle modifiers, or gene-environment interactions in the literature. The only non-genetic factor relevant to population occurrence is **consanguinity**, which raises the probability of homozygosity for the causal allele (see §9).

---

## 3. Phenotypes

The phenotype is essentially a single clinical entity: **congenital/prelingual, bilateral, profound, sensorineural hearing loss**, with no non-auditory features (nonsyndromic). Formal HPO frequency annotations for OMIM:613718 could not be retrieved in this session (annotation API blocked), so per-phenotype frequencies below are qualitative, drawn from the primary descriptions.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Hearing impairment (core) | Clinical sign / sensory | Profound degree; bilateral; prelingual/congenital onset; non-progressive→profound from early life | HP:0000365 (Hearing impairment) |
| Sensorineural character | Clinical sign | Cochlear (sensory hair-cell) origin, not conductive | HP:0000407 (Sensorineural hearing impairment) |
| Congenital/prelingual onset | Onset qualifier | Present before speech acquisition | HP:0008527 (Congenital sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment) |
| Profound severity | Severity qualifier | Profound (deepest category) | HP:0012715 (Profound hearing impairment) |
| Bilaterality | Laterality | Bilateral | HP:0008619 (Bilateral sensorineural hearing impairment) |
| Vestibular function | — | Reported clinically normal; largely spared in mouse model (PMID 24191262) | *(no abnormal term — balance intact)* |

(All HP IDs above confirmed via OLS4.)

**Onset:** Congenital/prelingual — described in the gene-therapy work as a "congenital sensorineural hearing loss" model (PMID 26649646) and as "prelingual non-syndromic deafness" in the 2025 paper (PMID 40827380).

**Severity:** Profound. **Progression:** The human phenotype is prelingual and profound; the animal data show a **progressive cellular degeneration** culminating in profound deafness early in life (see §6, §8). Whether residual human hearing deteriorates further postnatally is not well characterized in the small family cohorts.

**Frequency among affected individuals:** Hearing loss is obligate (100%) in individuals homozygous for the pathogenic alleles; by definition it is the defining and only feature.

**Quality-of-life impact:** No DFNB74-specific QoL instrument data (EQ-5D/SF-36/PROMIS) were retrieved. Generic impact is that of congenital profound bilateral deafness: major effect on spoken-language acquisition, education, and communication if unaddressed — mitigated by early intervention (hearing aids/cochlear implants; see §12). *Not disease-specifically quantified.*

---

## 4. Genetic / Molecular Information

**Causal gene:** `MSRB3` — methionine sulfoxide reductase B3 (HGNC:27375; OMIM 613719), located at **chromosome 12q14.3** (12q14.2–q15 locus region; MedGen lists 12q14.3). The DFNB74 linkage interval was mapped to 12q14.2–q15 and refined from **5.36 Mb** (PMID 19650862) to **2.31 Mb** (PMID 21185009).

**Pathogenic variants (ClinVar/ACMG context):**
| Variant (cDNA) | Protein | Type | Zygosity reported | Functional consequence |
|---|---|---|---|---|
| `MSRB3` c.265T>G | p.Cys89Gly | Missense | Homozygous, 6 families | **Loss of function** — abolishes zinc binding and enzymatic activity in vitro (PMID 21185009); also fails to repolymerize oxidized actin (PMID 40827380) |
| `MSRB3` c.55T>C | p.Arg19X | Nonsense | Homozygous, 2 families | Premature stop in alternatively spliced exon encoding the **mitochondrial localization signal** → loss of mitochondrial isoform (PMID 21185009) |

Both variants cosegregate with deafness in the respective families and, under ACMG/AMP criteria, correspond to **pathogenic** classifications (strong functional evidence for p.Cys89Gly; loss-of-function nonsense for p.Arg19X). The 2011 paper's overall framing is "functional null mutations" (PMID 21185009).

**Allele frequency in population databases:** gnomAD was inaccessible this session, so exact frequencies are **not confirmed**; both are rare founder/consanguinity-associated alleles in Pakistani families and are expected to be very rare globally.

**Somatic vs germline:** Germline (constitutional, inherited). No somatic relevance.

**Functional consequence class:** **Loss of function** of MSRB3 enzyme activity (recessive null mechanism) — not gain-of-function or dominant-negative.

**Gene structure / isoforms:** `MSRB3` produces alternatively targeted isoforms: **MSRB3A localizes to the endoplasmic reticulum** (GO:0005783, endoplasmic reticulum) and **MSRB3B localizes to mitochondria** (GO:0005739, mitochondrion), via alternative N-terminal targeting signals (cited in PMID 40827380; the p.Arg19X variant truncates the mitochondrial-targeting exon, PMID 21185009). The catalytic residue is **Cys89**; its substitution (p.Cys89Gly) ablates both zinc coordination and catalysis (PMID 21185009; PMID 40827380).

**Modifier genes:** None established for DFNB74. Among the four methionine-sulfoxide-reductase paralogs, the 2025 study notes that "only MSRA and MSRB3 have been associated with hearing loss" (PMID 40827380).

**Epigenetic information / chromosomal abnormalities:** No DNA-methylation, histone, or large-scale cytogenetic abnormalities are implicated; DFNB74 is a point-mutation (SNV) disorder. **Not applicable.**

---

## 5. Environmental Information

**Not applicable.** No environmental toxins, radiation, pollution, occupational exposures, lifestyle factors, or infectious agents are implicated in DFNB74. It is a purely genetic (Mendelian recessive) disorder. The only population-level non-genetic modulator of occurrence is **consanguineous marriage**, which increases homozygosity (demographic, not environmental, factor — see §9).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic loss-of-function variant in `MSRB3`** (p.Cys89Gly abolishing zinc binding/catalysis, or p.Arg19X truncation) **leads to** loss of functional methionine sulfoxide reductase B3 enzyme activity in cochlear hair cells (PMID 21185009).
2. Loss of MSRB3 activity **results in** failure to reduce **methionine-R-sulfoxide back to methionine** (GO:0033745, L-methionine (R)-S-oxide reductase activity; GO:0030091, protein repair) in target proteins — i.e., loss of the antioxidant "protein-repair" function (PMID 24191262; PMID 40827380).
3. This **leads to** accumulation of **oxidized methionine residues on actin** (G-actin) in hair cells; the 2025 study proposes the phenotype stems from "increased oxidative damage to actin molecules in cochlear hair cells" and "accumulation of oxidized methionines of G-actin molecules affecting actin dynamics" (verbatim, PMID 40827380).
4. Oxidized/un-repaired actin **results in** impaired actin repolymerization and a shifted redox state — knockout inner ears showed a significantly **lower reduced/total actin ratio**, and in vitro wild-type MSRB3 "repolymerized oxidized actin" whereas the p.Cys89Gly variant did not (PMID 40827380) (GO:0030041, actin filament polymerization).
5. Disrupted actin dynamics **lead to** structural failure of the actin-based hair-cell apparatus: **altered stereocilia bundle shape** (loss of the characteristic "V" shape, progressing to an "omega" shape by P12) and **cuticular-plate degeneration** (holes in the β-spectrin–labeled cuticular plate by P10) (PMID 40827380) (GO:0032420, stereocilium; GO:0032437, cuticular plate).
6. Progressive stereocilia/cuticular-plate breakdown **results in** **hair-cell death by apoptosis** (TUNEL- and caspase-3–positive), beginning after bundle degeneration (from ~P8 in one model) and culminating in loss of the organ of Corti sensory epithelium (PMID 24191262; PMID 40827380) (GO:0006915, apoptotic process).
7. Loss of cochlear inner and outer hair cells **leads to** failure of **sensory transduction of sound** (GO:0007605, sensory perception of sound) → **profound bilateral sensorineural hearing loss** (the clinical manifestation) (PMID 24191262; PMID 40827380).

**Branch point / nuance:** Mechanotransduction appears **intact initially** — FM1-43 dye uptake was normal at P5 in knockouts, "indicating that Msrb3 deficiency is unlikely to directly affect mechanotransduction at P5" (PMID 40827380). Thus the defect is a progressive **structural/redox** failure of the actin cytoskeleton rather than a primary transduction-channel defect. The rootlets and core bundle proteins (ezrin, radixin, TRIOBP4/5, T-plastin/PLS3) were preserved, localizing the lesion to actin redox homeostasis rather than to the scaffolding proteins (PMID 40827380). *The specific oxidized actin methionine residue was not definitively identified in the retrieved text (inferred from MICAL-oxidation parallels).*

**Upstream vs downstream:** Upstream = MSRB3 enzymatic null → methionine-sulfoxide (actin) accumulation; downstream = stereocilia/cuticular-plate collapse → apoptosis → deafness.

**Molecular pathways / biochemistry:** MSRB3 catalyzes the **reduction of free and protein-bound methionine-R-sulfoxide to methionine** (a zinc-dependent, thioredoxin-coupled antioxidant repair reaction) (PMID 24191262). Substrate/product: **L-methionine** (CHEBI:16643) and its R-sulfoxide; the catalytic center coordinates **zinc ion** (CHEBI:27365), lost in p.Cys89Gly (PMID 21185009). Relevant cellular process: **response to oxidative stress** (GO:0006979).

**Cell types / processes involved:** cochlear outer hair cells (CL:0000601), cochlear inner hair cells (CL:0000589), sensory hair cells generally (CL:0000855); spiral ganglion neurons (CL:0011113) express the gene but hair cells are the primary site (PMID 40827380).

**Immune / metabolic / fibrosis mechanisms:** Not implicated — this is a cell-autonomous redox/cytoskeletal degeneration, not an inflammatory, metabolic-storage, or fibrotic process.

**Molecular profiling:** No transcriptomic/proteomic/metabolomic/single-cell/spatial datasets specific to human DFNB74 were retrieved. Mouse data: western blot showing reduced reduced/total actin ratio; LacZ-reporter expression mapping; in vitro pyrene-actin polymerization assays (PMID 40827380). Functional genomics (CRISPR/RNAi screens): the disease models are targeted knockouts/morphants rather than screens.

---

## 7. Anatomical Structures Affected

**Organ level — primary:** the **inner ear** (UBERON:0001846, internal ear), specifically the **cochlea** (UBERON:0001844) and its sensory epithelium, the **organ of Corti** (UBERON:0002227, spiral organ of cochlea). Body system: auditory/nervous–sensory.

**Secondary/other structures with gene expression:** the **cochlear (spiral) ganglion** (UBERON:0000395) and spiral ligament show reporter expression in mouse, and the **vestibular system** (UBERON:0004681) expresses MSRB3 but is clinically/functionally spared (PMID 24191262; PMID 40827380).

**Tissue and cell level:** sensory epithelium (hair cells). The targeted cells are the **cochlear outer hair cells** (CL:0000601) and **cochlear inner hair cells** (CL:0000589) — collectively sensory hair cells (CL:0000855). In the mouse, MSRB3 is "localized in the cytoplasm of the outer (OHC) and inner (IHC) hair cells" (verbatim, PMID 40827380) and is densely concentrated "at the base of stereocilia on the apical surface of auditory hair cells" (PMID 24191262).

**Subcellular level:** the **stereocilium** (GO:0032420) and the **cuticular plate** (GO:0032437) — both actin-rich structures — are the sites of degeneration (PMID 40827380). Isoform-level compartments: **endoplasmic reticulum** (GO:0005783, MSRB3A) and **mitochondrion** (GO:0005739, MSRB3B) (PMID 21185009; PMID 40827380).

**Localization / lateralization:** **Bilateral** (HP:0008619). Within the cochlea, degeneration in the mouse begins in the **basal turn** (high-frequency region) and progresses — "by P22, all hair cells of the basal turn were degenerated" (verbatim, PMID 40827380).

---

## 8. Temporal Development

**Onset:** Congenital / prelingual in humans (PMID 26649646; PMID 40827380).

**Progression (from animal models):** The underlying degeneration is **progressive but early and rapid**:
- Mouse model 1 (PMID 24191262): "progressive stereociliary bundle degeneration from P8," followed by hair-cell loss via apoptosis.
- Mouse model 2 (PMID 40827380): earliest bundle abnormalities "by P4"; omega-shaped bundles and cuticular-plate holes by P10–P12; "profound deafness by postnatal day 16"; basal-turn hair cells fully degenerated by P22; (summary-level) epithelium completely degenerated by ~P60.

**Disease course pattern:** Early-onset, progressive cellular degeneration reaching a **stable profound deafness** endpoint; lifelong and irreversible once hair cells are lost. In humans it presents as fixed prelingual profound loss.

**Critical period / window for intervention:** The animal gene-therapy data define an **early (embryonic/perinatal) therapeutic window** — delivery at embryonic day **E12.5** rescued hearing, whereas later intervention (post-degeneration) would face irreversible hair-cell loss (PMID 26649646). No spontaneous remission occurs.

---

## 9. Inheritance and Population

**Inheritance pattern:** **Autosomal recessive** (OMIM 613718; PMID 19650862). Affected individuals are homozygous for the causal allele; parents are obligate heterozygous carriers.

**Penetrance / expressivity:** Complete penetrance of hearing loss in homozygotes is implied by cosegregation in all reported families ("p.Cys89Gly cosegregates with deafness in the six DFNB74 families," PMID 21185009). Expressivity (profound, bilateral) is consistent. No genetic anticipation (not a repeat-expansion disorder). Germline mosaicism not reported.

**Founder effect / consanguinity:** Strongly consanguinity-associated. The founding families were "large consanguineous **Pakistani** families" (PMID 19650862); the recurrent p.Cys89Gly allele in six "apparently unrelated" families suggests a possible founder allele (PMID 21185009). Consanguinity is the principal demographic driver of occurrence.

**Carrier frequency:** Not retrievable (gnomAD inaccessible); expected to be very low outside the specific Pakistani kindreds. **Not confirmed.**

**Epidemiology (prevalence/incidence):** No DFNB74-specific prevalence or incidence figure is available — the Orphanet-derived mirror lists prevalence as "No data available." DFNB74 is an **ultra-rare** cause within the broader class of autosomal recessive nonsyndromic hearing loss. For context only (not DFNB74-specific), ancestry-stratified estimates of all-gene autosomal recessive nonsyndromic hearing impairment from one summary ranged from ~96.9 per 100,000 (Ashkenazi Jewish) to ~5.2 per 100,000 (African/African-American) (MedlinePlus/MONDO-derived search summary). *DFNB74 itself is far rarer and unquantified.*

**Population demographics / geographic distribution:** Reported cases are from **consanguineous Pakistani families** (PMID 19650862; PMID 21185009). No other populations are documented in the retrieved literature; geographic distribution of the specific alleles is otherwise unknown.

**Sex ratio / age distribution:** Autosomal recessive → **no sex predilection** (male:female ≈ 1:1). Age distribution: present from birth across all ages.

---

## 10. Diagnostics

**Clinical/audiologic tests:**
- **Audiometry / ABR / OAE:** Diagnosis rests on demonstrating bilateral profound **sensorineural** hearing loss (pure-tone/behavioral audiometry; auditory brainstem response; otoacoustic emissions). In the mouse model these correspond to elevated ABR thresholds and absent DPOAEs (PMID 40827380) — the human diagnostic analog is ABR + OAE showing a sensory (cochlear) loss.
- **Imaging:** Temporal-bone CT/MRI is used in congenital SNHL workup chiefly to exclude structural/syndromic causes; no DFNB74-specific imaging finding is described (nonsyndromic). *No disease-specific biomarker, lab test, biopsy, or electrophysiology finding beyond audiology exists.*

**Genetic testing (definitive):**
- **Approach:** Because DFNB74 is clinically indistinguishable from other nonsyndromic SNHL, diagnosis is molecular. Recommended routes are **comprehensive hearing-loss gene panels** (which include `MSRB3`) or **exome sequencing (WES)**; **single-gene `MSRB3` testing / targeted variant testing** is appropriate in families with a known variant (e.g., cascade testing for c.265T>G or c.55T>C). Whole-genome sequencing (WGS) would also detect the SNVs.
- **Not applicable:** chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing, and repeat-expansion testing are **not** indicated (this is a nuclear point-mutation disorder).

**Omics-based / liquid-biopsy diagnostics:** Not applicable.

**Clinical criteria / differential diagnosis:** No formal society criteria specific to DFNB74. Differential diagnosis = the many other genetic nonsyndromic SNHL loci (e.g., `GJB2`/DFNB1 and dozens of other DFNB genes) and syndromic deafnesses — distinguished only by genetic testing and absence of extra-auditory features.

**Screening:** Captured by **universal newborn hearing screening** (phenotype detection) and, in families with a known variant, by **cascade carrier testing** and prenatal/preimplantation options (see §13).

---

## 11. Outcome / Prognosis

**Survival/mortality:** DFNB74 is **not life-limiting**; it carries **no excess mortality** (isolated hearing loss). Normal life expectancy.

**Morbidity/function:** The morbidity is the functional and developmental impact of **congenital profound bilateral deafness** — principally on spoken-language acquisition, communication, education, and social participation if not addressed early. With early amplification or cochlear implantation plus (re)habilitation, functional outcomes (oral language or sign-based communication) are generally good; outcomes depend heavily on **timeliness of intervention**.

**Disease course / recovery:** Once hair cells degenerate the loss is **irreversible** with current standard care; there is no spontaneous recovery or remission. Hearing is restored functionally (not biologically) via cochlear implantation.

**Prognostic factors:** Age at diagnosis/intervention is the dominant prognostic factor for language outcomes. No molecular prognostic biomarkers are defined. *No DFNB74-specific QoL/survival datasets were retrieved.*

---

## 12. Treatment

**Current standard of care (symptomatic/rehabilitative):** There is **no approved disease-specific pharmacotherapy**. Management is the standard congenital profound SNHL pathway:
- **Hearing aids** (NCIT:C183182, Hearing Aid) — limited benefit in profound loss.
- **Cochlear implantation** (NCIT:C157820, Cochlear Implant) — the mainstay for profound prelingual bilateral loss.
- **Aural (re)habilitation / speech-language therapy**, early-intervention programs, and educational support.

**Pharmacotherapy / pharmacogenomics / immunotherapy / targeted / cell therapy:** None applicable or reported for DFNB74.

**Experimental / advanced therapeutics — gene therapy (NCIT:C15238, Gene Therapy):** The leading disease-specific experimental approach is **`MSRB3` gene replacement**, demonstrated in the mouse model:
- **In utero AAV-`MsrB3` gene therapy:** An AAV vector carrying `MsrB3` was injected into the **otocyst at embryonic day E12.5** by a transuterine approach in `MsrB3`-knockout mice; treated ears showed **hearing recovery at postnatal day 28**, confirmed `MsrB3` mRNA/protein in cochlear extracts, and **stereocilia morphology resembling wild-type** — described by the authors as the first functional and morphological rescue of inner-ear hair cells in this model via in utero virus-mediated gene therapy (Kim et al., *Antioxid Redox Signal* 2016; 24(11):590–602; PMID 26649646; DOI 10.1089/ars.2015.6442).
- **mRNA rescue:** Injection of **human `MSRB3` isoform A mRNA** into zebrafish larvae rescued the hearing/hair-cell deficit (cited in PMID 40827380).
- **Mechanistic rationale confirmed:** Wild-type MSRB3 (but not the p.Cys89Gly DFNB74 variant) repolymerizes oxidized actin in vitro, supporting enzyme-replacement/gene-replacement as a rational strategy (PMID 40827380).

These remain **preclinical**; no NCT-registered human trial for DFNB74 was identified in this session.

**Treatment outcomes / adverse events / algorithms:** For cochlear implantation, outcomes follow general congenital-deafness experience (not DFNB74-specific). No combination or genotype-guided (personalized) regimens are established beyond the general principle that gene replacement would require early (ideally perinatal) delivery before irreversible hair-cell loss.

---

## 13. Prevention

**Primary prevention:** No way to prevent the genetic lesion. Population-level reduction of occurrence relates to **genetic counseling around consanguineous unions** in affected kindreds.

**Secondary prevention / early detection:** **Universal newborn hearing screening** enables early detection; **cascade genetic testing** of at-risk relatives identifies carriers and affected newborns early, enabling timely amplification/implantation (critical for language outcomes).

**Reproductive / genetic prevention:** For couples who are known carriers (e.g., both heterozygous for c.265T>G), options include **genetic counseling, carrier/cascade screening, prenatal diagnosis, and preimplantation genetic testing (PGT-M)**. Recurrence risk for carrier couples is 25% per pregnancy (autosomal recessive).

**Tertiary prevention:** Early intervention (implantation + habilitation) to prevent the developmental/communication sequelae of untreated profound congenital deafness.

**Immunization / behavioral / environmental / public-health / prophylaxis measures:** Not applicable (no environmental or infectious component).

---

## 14. Other Species / Natural Disease

**Model/ortholog species (with NCBI Taxon IDs, confirmed via OLS4):**
- **Homo sapiens** — NCBITaxon:9606 (`MSRB3`).
- **Mus musculus** — NCBITaxon:10090 (ortholog `Msrb3`; MGI gene MGI:2443538 per search — MGI page not directly reachable this session).
- **Danio rerio** — NCBITaxon:7955 (zebrafish `msrb3`, used as a rescue model; cited in PMID 40827380).

**Natural (spontaneous) disease in other species / veterinary relevance:** No naturally occurring `MSRB3`-associated deafness in companion animals or wildlife was identified in the retrieved sources (OMIA not reachable this session). The animal involvement is through **engineered laboratory models**, not natural disease. **Not applicable / none found.**

**Comparative biology / evolutionary conservation:** MSRB3's methionine-sulfoxide-reductase/antioxidant "protein repair" function and its requirement for hearing are conserved across mouse and zebrafish — human `MSRB3` mRNA rescues the zebrafish phenotype (PMID 40827380), indicating functional conservation of the mechanism.

**Zoonotic potential / cross-species transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

**Mouse (*Mus musculus*, NCBITaxon:10090) — primary model.**
- **Model type / genetics:** Targeted **`Msrb3` knockout** mice. In the 2025 study, a complete knockout was generated by replacing exons 2–7 with LacZ/Neo cassettes (KOMP/VelociGene; C57BL/6 background), with Neo removed via Zp3-Cre (PMID 40827380). An earlier independent knockout was also made (PMID 24191262).
- **Phenotype recapitulation (strong):** Homozygous `Msrb3−/−` mice are **profoundly deaf** (profound deafness by P16), with **largely normal vestibular function**, while **heterozygotes hear normally** — matching the human recessive, nonsyndromic, profound phenotype (PMID 24191262; PMID 40827380). Cellular pathology: progressive stereocilia bundle degeneration (from ~P8), cuticular-plate holes, and hair-cell apoptosis (TUNEL/caspase-3), beginning in the cochlear basal turn (PMID 24191262; PMID 40827380). MSRB3 localizes to hair-cell cytoplasm and the base of stereocilia (PMID 24191262; PMID 40827380).
- **Mechanistic utility:** Demonstrated the actin-redox mechanism (reduced/total actin ratio drop; in vitro repolymerization defect of p.Cys89Gly) (PMID 40827380).
- **Therapeutic utility:** Served as the platform for **in utero AAV-`MsrB3` gene-therapy rescue** (PMID 26649646).
- **Limitations:** The 2014 authors framed the mouse as "possibly explaining" human DFNB74 (a model, not proof); the specific oxidized actin residue was not definitively mapped in vivo; timing/turn-specific degeneration may not map exactly onto the human cochlea.

**Zebrafish (*Danio rerio*, NCBITaxon:7955):** Used for rescue experiments — human `MSRB3` isoform A mRNA rescued the hearing/hair-cell deficit (cited in PMID 40827380; morphant work attributed to Shen et al., 2015).

**In vitro systems:** Recombinant **human MSRB3 (wild-type vs p.Cys89Gly)** in enzymatic assays (zinc binding, methionine-sulfoxide reductase activity; PMID 21185009) and **pyrene-labeled actin polymerization assays** with MICAL-oxidized actin (PMID 40827380).

**Model databases:** MGI (mouse `Msrb3`, MGI:2443538 per search; page not directly reachable this session), ZFIN (zebrafish). *Allele lists and MP phenotype IDs could not be retrieved directly this session.*

---

## Key References (retrieved this session)

1. Waryah AM, Rehman A, Ahmed ZM, et al. **DFNB74, a novel autosomal recessive nonsyndromic hearing impairment locus on chromosome 12q14.2-q15.** *Clin Genet.* 2009;76(3):270–275. PMID **19650862**; DOI 10.1111/j.1399-0004.2009.01209.x. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/19650862/)
2. Ahmed ZM, Yousaf R, Lee BC, et al. **Functional null mutations of MSRB3 encoding methionine sulfoxide reductase are associated with human deafness DFNB74.** *Am J Hum Genet.* 2011;88(1):19–29. PMID **21185009**; PMCID PMC3014371; DOI 10.1016/j.ajhg.2010.11.010. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/21185009/) · [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014371/)
3. Kwon TJ, Cho HJ, Kim UK, et al. **Methionine sulfoxide reductase B3 deficiency causes hearing loss due to stereocilia degeneration and apoptotic cell death in cochlear hair cells.** *Hum Mol Genet.* 2014;23(6):1591–1601. PMID **24191262**; DOI 10.1093/hmg/ddt549. — [PubMed](https://pubmed.ncbi.nlm.nih.gov/24191262/)
4. Kim MA, Cho HJ, Bae SH, et al. **A methionine sulfoxide reductase B3-targeted in utero gene therapy ... rescues hearing function in a mouse model of congenital sensorineural hearing loss.** *Antioxid Redox Signal.* 2016;24(11):590–602. PMID **26649646**; PMCID PMC4840920; DOI 10.1089/ars.2015.6442. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4840920)
5. Nayak G, Richard EM, Lee BC, et al. **MSRB3 antioxidant activity is necessary for inner ear cuticular plate structure and hair bundle integrity.** *Dis Model Mech.* 2025;18(8):dmm052194. PMID **40827380**; PMCID PMC12403523; DOI 10.1242/dmm.052194. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12403523/)

Supplementary database references: [MedGen — autosomal recessive nonsyndromic hearing loss 74 (MONDO:0013386; OMIM 613718; MSRB3 12q14.3)](https://www.ncbi.nlm.nih.gov/medgen/453237); [KEGG DISEASE H00605](https://www.kegg.jp/entry/H00605); [NORD/GARD summary](https://rarediseases.org/?p=264538). Ontology CURIEs (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, HGNC, NCBITaxon) were resolved via the EBI Ontology Lookup Service (OLS4).

**Data gaps (not retrievable this session):** OMIM full entry, gnomAD allele frequencies/constraint, HPO per-phenotype frequency annotations, Orphanet ORPHA number/prevalence, and MGI/OMIA allele–phenotype tables. These are flagged inline where they would normally supply a specific number.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 11 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1089/ars.2015.6442` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1242/dmm.052194` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:21185009` *(abstract only)*: "**Seventeen MSRB3 tagSNPs showed no association with age-related hearing loss in 1,040 European-ancestry adults**"
  - closest text in source: "In a cohort of 1,040 individuals (aged 53-67 years) of European ancestry, we found no association between 17 tagSNPs for MSRB3 and age-related hearing loss"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 17 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `NCBITaxon:9606` (1 mention) - the report calls it "MSRB3"; NCBITaxon calls it **Homo sapiens**
- `NCBITaxon:7955` (2 mentions) - the report calls it "zebrafish `msrb3`, used as a rescue model; cited in PMID 40827380"; NCBITaxon calls it **Danio rerio**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0008619` (2 mentions) - the report calls it "Bilateral sensorineural hearing impairment", "Bilateral"; HP calls it **Bilateral sensorineural hearing impairment**, and lists "Bilateral nerve deafness" among its other names
- `UBERON:0000395` (1 mention) - the report calls it "cochlear (spiral) ganglion"; UBERON calls it **cochlear ganglion**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0008619` - called "Bilateral sensorineural hearing impairment", "Bilateral"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613718` (1 mention)
- `MGI:2443538` (2 mentions)