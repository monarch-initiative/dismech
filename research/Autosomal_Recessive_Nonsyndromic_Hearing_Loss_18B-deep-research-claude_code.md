---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:30:00.577729'
end_time: '2026-12-23T22:38:39.995449'
duration_seconds: 519.42
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 18B
  mondo_id: MONDO:0013985
  category: Mendelian
  causal_genes: OTOG
  omim_id: OMIM:614945
  synonyms: DFNB18B; deafness, autosomal recessive 18B; autosomal recessive deafness
    18B; autosomal recessive nonsyndromic deafness caused by mutation in OTOG; OTOG
    autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness
    type 18B; autosomal recessive nonsyndromic deafness 18B; deafness, autosomal recessive
    type 18B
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
  num_turns: 20
  total_cost_usd: 1.5869775499999998
  session_id: 65202d7a-7336-41bc-959c-d2eebbcf791e
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 70
  retrieval_calls: 66
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 15
  verified: 13
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.133
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:39858607
  - PMID:11178734
  relevance_assessed: 13
  on_topic: 8
  unresolved_references:
  - DOI:10.3390/genes16010060
  - DOI:10.1038/s41439-019-0068-4
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 28
  not_found: 1
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.034
  labels_checked: 28
  labels_matching: 23
  labels_variant: 5
  unresolved_terms:
  - MONDO:13985
  not_configured: 2
  not_configured_terms:
  - OMIM:614945
  - DOID:0110474
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 18B
- **MONDO ID:** MONDO:0013985 (if available)
- **Causal gene(s):** OTOG
- **OMIM:** OMIM:614945
- **Synonyms:** DFNB18B; deafness, autosomal recessive 18B; autosomal recessive deafness 18B; autosomal recessive nonsyndromic deafness caused by mutation in OTOG; OTOG autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness type 18B; autosomal recessive nonsyndromic deafness 18B; deafness, autosomal recessive type 18B
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 18B** covering all of the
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

Follow-up results below. All eight lookups returned HTTP 200 JSON.

1. **uberon "inner ear" (exact=true)**: UBERON:0001846 (internal ear). The label is "internal ear", and "inner ear" is an exact synonym. This is the only exact result, so it is the answer for item 12.
2. **go "extracellular space" (exact=true)**: No exact-label match (numFound 0). I did not confirm the GO ID for the cellular component "extracellular space" term.
3. **go "extracellular region" (exact=true)**: GO:0005576 (extracellular region). Exact match, and "extracellular" is an exact synonym. This is likely the term you want in place of "extracellular space".
4. **ncit "Hearing Aid"**: NCIT:C183182 (Hearing Aid). Exact match.
5. **ncit "Cochlear Implant"**: NCIT:C157820 (Cochlear Implant). Exact match. The related "Cochlear Implant Revision Surgery" (NCIT:C219863) is a different concept.
6. **go "detection of mechanical stimulus involved in sensory perception of sound"**: GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound). Exact match, and the only result. "sensory perception of sound" is GO:0007605, as reported earlier.
7. **hp "Sensorineural hearing loss, progressive"**: This is the alternate label for HP:0000408 (Progressive sensorineural hearing impairment). The exact synonym "Sensorineural hearing loss, progressive" is listed on that record. There is no separate term.
8. **hp "Prelingual sensorineural hearing impairment"**: HP:0000399 is confirmed as "Prelingual sensorineural hearing impairment", the only result. Its exact synonyms are "Prelingual sensorineural deafness" and "Deafness, sensorineural, prelingual".

Final URLs read:
- https://www.ebi.ac.uk/ols4/api/search?q=inner%20ear&ontology=uberon&exact=true&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=extracellular%20space&ontology=go&exact=true&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=extracellular%20region&ontology=go&exact=true&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=hearing%20aid&ontology=ncit&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=cochlear%20implant&ontology=ncit&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=detection%20of%20mechanical%20stimulus%20involved%20in%20sensory%20perception%20of%20sound&ontology=go&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=Sensorineural%20hearing%20loss%2C%20progressive&ontology=hp&exact=false&rows=5
- https://www.ebi.ac.uk/ols4/api/search?q=Prelingual%20sensorineural%20hearing%20impairment&ontology=hp&exact=false&rows=5

# Comprehensive Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 18B (DFNB18B)

**Interpretation note:** This report concerns the OTOG-gene form of autosomal recessive nonsyndromic hearing loss, designated DFNB18B, MONDO:0013985 / OMIM:614945. This is distinct from the serially similar **DFNB18A** (OMIM 602092), which maps to the *same chromosomal region (11p15)* but is caused by a different gene, *USH1C* (harmonin). Throughout, the causal gene is **OTOG** (HGNC:8516, otogelin), and all claims are tied to that locus. A recurring difficulty in this literature is that OTOG is also written about alongside its paralog **OTOGL** (DFNB84B); I have excluded OTOGL-specific findings.

A practical caveat on sourcing: NCBI PMC, PubMed, and publisher pages were blocked by bot-challenge/proxy interstitials during this session. I retrieved primary content through the **Europe PMC REST API** (bibliographic + abstract fields, full-text XML where available) and ontology IDs through the **EBI Ontology Lookup Service (OLS4) API**. Where only an abstract or a secondhand citation (e.g., a variant quoted in another paper's table) was retrievable, I say so explicitly rather than filling from memory.

---

## 1. Disease Information

**Overview.** Autosomal recessive nonsyndromic hearing loss 18B (DFNB18B) is a Mendelian, non-syndromic sensorineural hearing impairment caused by biallelic pathogenic variants in **OTOG**, which encodes **otogelin**, a non-collagenous glycoprotein of the acellular gelatinous matrices (notably the tectorial membrane) that overlie the sensory epithelia of the inner ear. The characteristic clinical picture is **bilateral, mild-to-moderate, largely non-progressive sensorineural hearing loss**, usually of congenital or early-childhood onset, with a flat or slightly downsloping audiogram and, in a minority, mild vestibular involvement (Schraders et al. 2012, PMID 23122587; Ganaha et al. 2019, PMID 31645975; Arai et al. 2025, PMID 39858607).

**Key identifiers.**
- **MONDO:** MONDO:0013985 (autosomal recessive nonsyndromic hearing loss 18B) — confirmed via OLS4.
- **OMIM (phenotype):** 614945 (DEAFNESS, AUTOSOMAL RECESSIVE 18B; DFNB18B).
- **OMIM (gene):** OTOG, 604487; locus 11p15.1 (OMIM gene-phenotype table mirror).
- **Disease Ontology:** DOID:0110474.
- **MedGen:** C3554163 ("any autosomal recessive nonsyndromic deafness in which the cause of the disease is a mutation in the OTOG gene"; gene at 11p15.1) — [MedGen C3554163](https://ncbi.nlm.nih.gov/medgen/C3554163/).
- **ICD-10-CM:** H90.3 (sensorineural hearing loss, bilateral), per Disease Ontology — [DOID:0110474](https://disease-ontology.org/term/DOID:0110474). *(ICD-11 and a DFNB18B-specific MeSH descriptor were not separately retrieved; H90.3 is a generic SNHL code, not disease-specific.)*
- **HGNC (gene):** HGNC:8516 (OTOG; "otogelin") — confirmed via OLS4.
- **NCBI Gene:** 340990 (OTOG).

**Synonyms / alternative names:** DFNB18B; deafness, autosomal recessive 18B; autosomal recessive deafness 18B; autosomal recessive nonsyndromic deafness caused by mutation in OTOG; OTOG autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness type 18B. Gene aliases include **OTGN, OTG**, and the disease alias **MLEMP** appears on some gene records (from NCBI Gene/GeneCards aggregation — [GeneCards OTOG](https://genecards.org/card/OTOG)).

**Information provenance:** The knowledge base here is derived almost entirely from **aggregated disease-level resources and published clinical cohorts** (OMIM, MONDO, ClinGen, and three primary case-series/cohort papers), not from individual EHR records. The largest clinical dataset is the Japanese cohort of Arai et al. 2025 (31 cases from 26 families within 7,065 sequenced probands).

---

## 2. Etiology

**Primary cause — genetic.** DFNB18B is caused by **biallelic (homozygous or compound heterozygous) loss-of-function or damaging variants in OTOG**. ClinGen classifies the OTOG–autosomal recessive nonsyndromic hearing loss relationship as **"Definitive"** (gene–disease validity, case-level data), as summarized on [GeneBe](https://genebe.net/gene/hg38/OTOG). There is no infectious, toxic, or environmental cause of this specific Mendelian entity; it is monogenic.

**Genetic risk factors.**
- **Causal variants:** see Section 4. The disease requires two defective OTOG alleles.
- **Consanguinity / founder alleles** are the principal factors that raise the chance of two defective alleles meeting (see Sections 4 and 9). The Okinawan/Japanese **c.330C>G (p.Tyr110\*)** is a founder allele that recurs across unrelated families (Ganaha et al. 2019, PMID 31645975; Arai et al. 2025, PMID 39858607).

**Environmental / modifier factors.** No validated environmental risk factors, protective factors, modifier genes, epigenetic modifiers, or gene–environment interactions specific to DFNB18B were retrievable. This is expected for a rare monogenic deafness; I found no CTD/GWAS/PheGenI entries assigning environmental contributors to this specific OTOG phenotype. *(Not available / not applicable.)*

**Gene–environment interaction.** Not documented for DFNB18B. *(Not available.)*

---

## 3. Phenotypes

The core phenotype is **bilateral sensorineural hearing impairment**; otherwise affected individuals are non-syndromic. Phenotype characteristics below are drawn chiefly from the Japanese cohort (Arai et al. 2025, PMID 39858607; n=29–31 with data), the Okinawan families (Ganaha et al. 2019, PMID 31645975; n=7), and the original report (Schraders et al. 2012, PMID 23122587).

| Phenotype | Type | Characteristics | Frequency | Suggested ontology term |
|---|---|---|---|---|
| Bilateral sensorineural hearing impairment | Clinical sign / lab (audiometry) | Onset congenital–childhood (range 0–30 y, mean onset/awareness 4.3 y; 15/~29 congenital in Arai 2025); **bilateral and symmetrical** | ~100% (defining) | HP:0008619 (bilateral sensorineural hearing impairment); HP:0000407 (sensorineural hearing impairment) |
| Moderate hearing impairment | Severity descriptor | 65.5% moderate; **no severe-to-profound cases** in Arai 2025; "moderate hearing impairment" in Schraders 2012 | 65.5% (19/29) | HP:0012713 (moderate hearing impairment); HP:0008504 (moderate sensorineural hearing impairment) |
| Mild hearing impairment | Severity descriptor | 34.5% mild in Arai 2025 | 34.5% (10/29) | HP:0012712 (mild hearing impairment) |
| Congenital/prelingual onset | Onset timing | 15 congenital; most childhood-onset | ~52% congenital (Arai 2025) | HP:0008527 (congenital sensorineural hearing impairment); HP:0000399 (prelingual sensorineural hearing impairment) |
| Flat / gently downsloping audiogram | Audiometric configuration | Flat-type 79.3%; gently sloping high-frequency 20.7% (Arai 2025); "slightly downsloping, low-frequency threshold especially increased" (Ganaha 2019); "flat to shallow 'U' or slightly downsloping" resembling TECTA (Schraders 2012) | 79.3% flat (Arai 2025) | *(no single audiogram-shape HP term retrieved)* |
| Progression | Course | Mostly **non-progressive / stable**; "Progressive hearing loss was not observed over the long-term in any patient" over 100±68 months (Ganaha 2019); 26.9% showed some progression at testing but "relatively stable" with age (Arai 2025) | ≤27% any progression | HP:0000408 (progressive sensorineural hearing impairment) — applies to a minority |
| Absent DPOAE (otoacoustic emissions) | Lab abnormality | "DPOAE showed no response in any patient" (Ganaha 2019) — consistent with outer-hair-cell/cochlear-amplifier dysfunction | 7/7 (Ganaha 2019) | *(no specific HP term retrieved)* |
| Vestibular dysfunction / vertigo | Symptom/sign | Generally absent; Schraders 2012 noted HL "can be associated with vestibular dysfunction"; Arai 2025 reported vertigo in only 1/31 (with reduced caloric response); Ganaha 2019 found no vertigo in 7/7 | Rare (~3%) | HP:0002321 (vertigo) |
| Tinnitus | Symptom | Marked present in some cohort rows (Arai 2025) | Minority | HP:0000360 (tinnitus) |

**Inheritance phenotype term:** HP:0000007 (autosomal recessive inheritance).

**Quality-of-life impact.** No DFNB18B-specific EQ-5D/SF-36/PROMIS data were retrievable. Qualitatively, the loss is mild-to-moderate, bilateral, and stable, and is amenable to hearing aids (5/7 in Ganaha 2019 used them, with articulation improving with age), so functional impact is typically manageable with amplification. A clinically important QoL risk flagged in the literature is **delayed diagnosis**: because the loss is mild/moderate, affected newborns can *pass* universal newborn hearing screening (see Sections 10/13), delaying intervention (Ganaha et al. 2019, PMID 31645975).

---

## 4. Genetic / Molecular Information

**Causal gene.** **OTOG** — HGNC:8516; NCBI Gene 340990; OMIM 604487; locus **11p15.1**; encodes **otogelin** (UniProt human otogelin; a large von Willebrand factor D-domain-containing secreted glycoprotein). Transcript used in the Japanese studies: **NM_001277269**.

**Pathogenic variants (confirmed, retrieved).** As of January 2024, **44 causative OTOG variants** had been reported for non-syndromic hearing loss (HGMD snapshot cited by Arai et al. 2025, PMID 39858607). Representative variants from the three primary reports:

- **Schraders et al. 2012 (PMID 23122587):**
  - Dutch family — **c.5508delC (p.Ala1838Profs\*31)**, homozygous (**frameshift**). *(The 1-bp deletion c.5508delC is confirmed from the Europe PMC abstract; the protein consequence p.Ala1838Profs\*31 is as tabulated by Ganaha et al. 2019.)*
  - Spanish family — **c.6347C>T (p.Pro2116Leu)** [**missense**] + **c.6559C>T (p.Arg2187\*)** [**nonsense**], compound heterozygous (confirmed, abstract).
- **Ganaha et al. 2019 (PMID 31645975):** **c.330C>G (p.Tyr110\*)**, exon 4, **homozygous nonsense**, in four Okinawan families (founder allele).
- **Arai et al. 2025 (PMID 39858607):** 14 variants in 26 probands (31 cases), 13/14 novel — "three missense variants, four nonsense variants, one splicing variant, and five frameshift deletion variants." Examples (all NM_001277269): c.330C>G/p.Tyr110\* (nonsense, pathogenic, previously reported); c.1196G>T/p.Cys399Phe (missense, VUS); c.2940delC/p.Pro981Leufs\*43 (frameshift, likely pathogenic); c.3431delG/p.Ala1145Leufs\*17 (LP); c.5219delC/p.His1742Thrfs\*127 (LP); c.6281delC/p.Val2095Cysfs\*24 (LP); c.7021C>T/p.Gln2341\* (nonsense, LP); c.7588C>T/p.Gln2530\* (LP); c.7722C>G/p.Tyr2574\* (LP); c.7971+3A>G (splice, VUS); c.7523A>G/p.Asn2508Ser (missense, VUS).
- Other literature families tabulated by Ganaha 2019: an **Arab** family with **c.7453C>T (p.Arg2485\*)** homozygous (Danial-Farran et al.); a **Korean** family with **c.330C>G** homozygous (Yu et al. 2018).

**Variant classification (ACMG/AMP).** Pathogenic/likely pathogenic for the truncating (nonsense/frameshift/splice) alleles; several missense alleles are **VUS**. In Arai 2025, 8 novel variants were likely pathogenic and 5 were VUS (PMID 39858607). ClinVar/ClinVar Miner host OTOG variant interpretations under "Nonsyndromic genetic hearing loss" — [ClinVar Miner / MONDO:13985](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/13985).

**Variant type distribution.** Predominantly **truncating loss-of-function** (nonsense, frameshift deletions, splice-site), with a minority of missense alleles — consistent with a loss-of-function disease mechanism.

**Allele frequency / population databases.** The founder allele **c.330C>G (p.Tyr110\*)** is enriched in Japanese: **ToMMo 38KJPN ≈ 0.00388** (and ~0.0039 in 54KJPN) versus **gnomAD ≈ 0.00001** (Arai et al. 2025, PMID 39858607); ~**0.5%** in Okinawan controls (1/200) and ~0.5% in 1000 Genomes Japanese (Ganaha et al. 2019, PMID 31645975). Most other causative alleles have MAF < 0.0007.

**Somatic vs germline.** All variants are **germline**. No somatic relevance (not a neoplastic disease).

**Functional consequence.** **Loss of function** — biallelic defective OTOG alleles result in absence/deficiency of functional otogelin in the inner-ear acellular membranes. Arai et al. 2025 propose "biallelic loss-of-function variants leading to lack of functional otogelin" (PMID 39858607). The twister mouse (an Otog allele) shows **no detectable Otog transcript** (Simmler et al. 2000, PMID 11178734), consistent with a null mechanism.

**Modifier genes / epigenetics / chromosomal abnormalities.** No modifier genes, epigenetic mechanisms, or chromosomal/structural abnormalities specific to DFNB18B were retrievable. *(Not available / not applicable — this is a point-variant monogenic disorder.)*

**Gene constraint.** GeneBe reports OTOG with **blank pLI** and a **LoF observed/expected ratio of 0.62** — i.e., OTOG is **not strongly loss-of-function-intolerant** at the heterozygous level ([GeneBe OTOG](https://genebe.net/gene/hg38/OTOG)), consistent with a purely recessive disease in which heterozygotes are unaffected. *(I recommend confirming pLI/o-e directly against the gnomAD gene page; it could not be retrieved live in this session.)*

---

## 5. Environmental Information

Not applicable as a cause. DFNB18B is a monogenic recessive disorder with no established environmental, lifestyle, or infectious contributors. No CTD/TOXNET/NHANES associations specific to OTOG hearing loss were retrievable. *(Not applicable.)* (General ototoxic/noise/age factors could in principle add to any baseline hearing loss, but no study has demonstrated such interaction specifically for DFNB18B.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic OTOG loss-of-function variant** (nonsense/frameshift/splice, or damaging missense) **leads to** absence or severe deficiency of functional **otogelin** protein (loss of function; demonstrated at the transcript level in the twister/Otog-null mouse, PMID 11178734; inferred in humans — Arai et al. 2025, PMID 39858607).
2. Loss of otogelin **results in** defective organization of the **fibrillar network of the acellular gelatinous membranes of the inner ear** — otogelin is "a non-collagenous component of the acellular gelatinous matrices that envelop the sensory epithelia of the inner ear," one of three major non-collagenous tectorial-membrane components alongside α- and β-tectorin (Arai et al. 2025, PMID 39858607; Schraders et al. 2012, PMID 23122587).
3. **In the cochlea**, disorganized tectorial membrane **leads to** impaired mechanical coupling between the tectorial membrane and the stereocilia of the outer hair cells, **impairing cochlear amplification** (Simmler et al. 2000 showed otogelin is required to organize the tectorial membrane's fibrillar network and is involved in its resistance to sound-induced stimulation, PMID 10655058). *(Branch A → hearing loss.)*
4. Impaired outer-hair-cell/cochlear-amplifier function **results in** reduced/absent otoacoustic emissions (clinically: "DPOAE showed no response in any patient," Ganaha et al. 2019, PMID 31645975) **and** a **mild-to-moderate, flat/gently-sloping bilateral sensorineural hearing loss** (the clinical manifestation).
5. **In the vestibule (branch B)**, otogelin "is required for the anchoring of the otoconial membranes and cupulae to the neuroepithelia" (Simmler et al. 2000, PMID 10655058); its loss **leads to** detachment/instability of these membranes and **vestibular dysfunction** — severe in the mouse null, but typically **subclinical or absent in humans** (only ~1/31 with vertigo; Arai et al. 2025, PMID 39858607). The human–mouse discrepancy in vestibular severity is notable and not fully explained.

**Upstream vs downstream.** Upstream = OTOG LoF → otogelin deficiency → acellular-membrane disorganization. Downstream = hair-cell transduction/amplification failure → audiometric loss (cochlear branch) and otoconial/cupular detachment → balance signs (vestibular branch).

**Molecular pathways / biochemistry.** The mechanism is **structural/extracellular-matrix**, not a classical signaling cascade; no Wnt/MAPK/mTOR pathway is implicated. Relevant processes are extracellular-matrix assembly and sound mechanotransduction.

**Cell types and biological processes involved.** Cochlear **outer hair cells** (CL:0000601) and inner hair cells (CL:0000589) / sensory hair cells (CL:0000855); supporting epithelium of the organ of Corti. Suggested GO terms: **GO:0030198 (extracellular matrix organization)**, **GO:0007605 (sensory perception of sound)**, **GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)**, **GO:0042472 (inner ear morphogenesis)**; cellular component **GO:0005576 (extracellular region)** (otogelin is a secreted/extracellular protein).

**Protein dysfunction.** Loss of a large secreted matrix glycoprotein (otogelin) → loss of its structural/anchoring role in acellular membranes. No gain-of-function or dominant-negative mechanism is described (disease is recessive).

**Immune, metabolic, oxidative, omics.** Not implicated / not retrievable. No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or CRISPR-screen datasets specific to DFNB18B were found. *(Not available.)*

---

## 7. Anatomical Structures Affected

- **Organ/system (primary):** the **inner ear** (UBERON:0001846, "internal ear"), specifically the **cochlea** (UBERON:0001844) of the **auditory (vestibulocochlear) system**; secondarily the **vestibular apparatus** (otolithic organs/semicircular canals) in rare cases.
- **Key acellular structure:** the **tectorial membrane of the cochlea** (UBERON:0002233) — otogelin's principal site of action; in the vestibule, the otoconial (otolithic) membranes and cupulae (no separate UBERON CURIE retrieved for these).
- **Sensory epithelium:** the **spiral organ of cochlea / organ of Corti** (UBERON:0002227).
- **Tissue/cell level:** sensory **hair cells** — **cochlear outer hair cells** (CL:0000601), cochlear inner hair cells (CL:0000589), general sensory hair cells (CL:0000855); the affected matrix is epithelium-associated extracellular/acellular tissue rather than the cells themselves (otogelin is secreted).
- **Subcellular / localization:** **extracellular region** (GO:0005576) — otogelin is a secreted glycoprotein deposited in the acellular membranes overlying the epithelium, not an intracellular organelle protein.
- **Lateralization:** **bilateral and symmetrical** ("All individuals exhibited bilateral and symmetrical HL," Arai et al. 2025, PMID 39858607).

---

## 8. Temporal Development

- **Onset:** congenital to early childhood predominantly; awareness/onset age range 0–30 years, **mean 4.3 years**, with ~15/29 congenital (Arai et al. 2025, PMID 39858607). Ganaha et al. (2019) note "hearing loss immediately after birth may be genetically determined" while also describing it as not strictly congenital in their series (PMID 31645975). Onset pattern is **insidious/chronic**, not acute.
- **Progression:** predominantly **stable/non-progressive**. "Progressive hearing loss was not observed over the long-term in any patient" over a mean follow-up of 100 ± 68 months (Ganaha et al. 2019, PMID 31645975); Arai et al. report ~26.9% with some progression documented at testing but that "the hearing levels were relatively stable and did not deteriorate with age" (PMID 39858607). The 2019 Japanese family report earlier in the literature suggested possible early progression then stabilization.
- **Course / duration:** **chronic, lifelong**; no spontaneous remission; no relapsing-remitting pattern.
- **Critical window:** the key intervention window is **early infancy/childhood** for amplification and language development — important because mild-moderate cases may pass newborn screening and be diagnosed late (Ganaha et al. 2019, PMID 31645975).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **autosomal recessive** (HP:0000007); ClinGen "Definitive" for the AR relationship ([GeneBe](https://genebe.net/gene/hg38/OTOG)).
- **Penetrance / expressivity:** Appears **high/complete** for biallelic truncating genotypes within the mild-to-moderate severity band, though severity is somewhat variable (mild vs moderate). No formal penetrance estimate retrieved.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effects:** **Yes** — **c.330C>G (p.Tyr110\*)** is a founder allele shared across unrelated Japanese/Okinawan (and Korean) families; "considered to be the result of a founder effect by a common ancestor" (Ganaha et al. 2019, PMID 31645975); recurrent in 2025 cohort (PMID 39858607).
- **Consanguinity:** Contributes to homozygous cases (as in the original Dutch homozygous family and Arab homozygous family) — general to rare AR deafness.
- **Carrier frequency:** For the Japanese founder allele, carrier frequency ≈ **0.5% (1/200)** in Okinawan controls and in 1000 Genomes Japanese (Ganaha et al. 2019, PMID 31645975); ~0.39% allele frequency in ToMMo (Arai 2025). No global DFNB18B carrier frequency is established.
- **Epidemiology (prevalence/incidence):** No absolute population prevalence/incidence for DFNB18B was retrievable. The best available denominator-based figure is the **proportion among genetically-tested non-syndromic hearing loss**: **26/7,065 families (~0.37%)** carried disease-causing OTOG variants in the Japanese cohort (Arai et al. 2025, PMID 39858607). It is thus a **rare cause** of hereditary hearing loss, but non-trivial in populations carrying the founder allele.
- **Population demographics:** Reported in Dutch, Spanish, Japanese/Okinawan, Korean, and Arab families (Schraders 2012; Ganaha 2019; Arai 2025; Yu 2018; Danial-Farran et al.). Japanese/East Asian populations show enrichment via the p.Tyr110\* founder allele.
- **Sex ratio:** No sex bias expected (autosomal); cohort was mixed-sex (2,988 M / 3,855 F overall, not OTOG-specific; Arai 2025).
- **Age distribution:** Typically identified in childhood; cases ascertained across ages in cohorts.

---

## 10. Diagnostics

**Audiological / clinical tests (phenotype definition).** Pure-tone audiometry showing **bilateral, symmetrical, mild-to-moderate SNHL with flat/gently downsloping configuration**; **otoacoustic emissions (DPOAE) absent** (Ganaha et al. 2019, PMID 31645975). Temporal-bone high-resolution CT was **normal** ("no abnormal findings in the middle or inner ear") in the Okinawan series — i.e., no gross malformation (Ganaha et al. 2019). Caloric/vestibular testing is usually normal; rarely reduced caloric response (Arai 2025).

**Biomarkers / labs.** No blood/urine/metabolite biomarker exists; diagnosis is genetic. *(Not applicable beyond audiometry.)*

**Genetic testing (the definitive diagnostic).**
- **Approach:** Because non-syndromic hearing loss is extremely genetically heterogeneous, **multi-gene deafness NGS panels** (Arai et al. used a **158-gene** massively parallel sequencing panel; PMID 39858607) or **whole-exome sequencing** are the standard route; OTOG is included on comprehensive hearing-loss panels.
- **Single-gene / targeted testing:** Useful in populations with the **p.Tyr110\* founder allele** (targeted genotyping) and for cascade/segregation testing (Sanger confirmation of parents was performed in Ganaha et al. 2019, PMID 31645975).
- **CMA/karyotype/FISH/mtDNA/repeat-expansion testing:** Not relevant — DFNB18B is caused by small sequence variants, not structural/chromosomal/mitochondrial changes. *(Not applicable.)*

**Clinical criteria / differential diagnosis.** Diagnosis = audiometric SNHL + biallelic OTOG variants. **Key differential:** **TECTA-related hearing loss (DFNB21/DFNA8/12)** — audiograms are closely similar; "flat to shallow 'U' or slightly downsloping shaped audiograms closely resembled audiograms of individuals with recessive mutations in the gene encoding α-tectorin" (Schraders et al. 2012, PMID 23122587). Other mid-frequency/flat recessive SNHL genes (e.g., OTOGL/DFNB84B, STRC) are also differentials. Distinguishing feature: molecular genotype.

**Screening caveat.** "Among the three patients who underwent newborn hearing screening, two patients passed the test," and the authors warn "there is a risk that patients with OTOG variants may pass the NHS and miss the opportunity to receive early medical intervention" (Ganaha et al. 2019, PMID 31645975).

**Omics-based diagnostics:** none specific. *(Not available.)*

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB18B carries **no excess mortality**; it is a sensory, non-life-limiting, non-syndromic condition. Life expectancy is normal. *(Disease-specific mortality: not applicable.)*
- **Morbidity/function:** Disability is limited to hearing (and rarely balance); the loss is mild-to-moderate and typically **stable**, so with amplification, functional outcomes are generally good. Articulation/speech **improved with age** in aided children (Ganaha et al. 2019, PMID 31645975).
- **Disease course / complications:** Main avoidable complication is **delayed language/educational development** from late diagnosis (NHS pass). No progression to profound deafness was observed long-term (Ganaha et al. 2019; Arai et al. 2025).
- **Recovery potential:** The sensory deficit is permanent (no spontaneous recovery), but well **compensated** by hearing aids / (rarely needed) cochlear implants.
- **Prognostic factors:** Severity band (mild vs moderate), audiogram configuration, and timeliness of amplification. No molecular prognostic biomarker beyond genotype.
- **QoL measures:** No DFNB18B-specific EQ-5D/SF-36/PROMIS data retrievable. *(Not available.)*

---

## 12. Treatment

There is **no disease-specific or molecular therapy** for DFNB18B; management is the standard pathway for bilateral SNHL, individualized to severity.

- **Amplification / devices (mainstay):** **Hearing aids** — NCIT:C183182 (Hearing Aid); used by 5/7 patients in Ganaha et al. 2019 (PMID 31645975), appropriate for the mild-to-moderate loss. **Cochlear implant** — NCIT:C157820 (Cochlear Implant) — generally *not* required given the absence of severe-to-profound loss in reported cohorts (Arai et al. 2025, PMID 39858607), reserved for the rare severe case.
- **Supportive/rehabilitative:** Speech-language therapy / auditory-verbal habilitation (articulation improved with age in aided children — Ganaha 2019); educational support.
- **Pharmacotherapy / pharmacogenomics:** None applicable. *(Not applicable.)*
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** No approved or trial-stage OTOG-directed gene therapy, ASO, or cell therapy was retrievable; none identified for DFNB18B. *(Not available.)* (Inner-ear gene therapy is an active field for other deafness genes, but I found no OTOG program in this session.)
- **Surgical:** None specific beyond cochlear implantation if ever indicated.
- **Treatment outcomes / adverse events:** No disease-specific trial outcome data; device outcomes follow general audiological evidence.

---

## 13. Prevention

- **Primary prevention:** Not applicable to disease occurrence (genetic). Prevention operates through **reproductive genetic counseling**.
- **Secondary prevention / early detection:** The central, literature-supported message is **vigilance around newborn hearing screening** — because mild-to-moderate OTOG loss can **pass NHS**, audiological follow-up and genetic testing are advised when there is family history or later-noticed hearing difficulty, to avoid "miss[ing] the opportunity to receive early medical intervention" (Ganaha et al. 2019, PMID 31645975). Comprehensive deafness gene panels enable molecular diagnosis and timely amplification.
- **Genetic counseling / reproductive options:** Standard autosomal-recessive counseling — 25% recurrence risk for carrier couples; **carrier screening** (especially targeted founder-allele screening in at-risk Japanese/Okinawan/Korean populations), cascade testing of relatives, and options including prenatal/preimplantation genetic testing where appropriate (general AR practice; founder allele data from Ganaha et al. 2019, PMID 31645975).
- **Immunization / public-health / environmental measures:** Not applicable. *(Not applicable.)*

---

## 14. Other Species / Natural Disease

- **Taxonomy / ortholog:** Mouse **Otog** is the orthologous gene; **Mus musculus** = **NCBITaxon:10090**. Schraders et al. noted "the murine orthologous gene was already known to cause hearing loss when defective" (PMID 23122587).
- **Natural/spontaneous mutant:** The **twister (twt)** mouse is a spontaneous **Otog** mutant — "Twister mutant mice are defective for otogelin" and are allelic to the engineered Otog knockout, with "no Otog transcript detected" (Simmler et al. 2000, Mammalian Genome, PMID 11178734).
- **Comparative biology:** Otogelin's role in the acellular inner-ear membranes is **evolutionarily conserved** between mouse and human; the human phenotype (hearing loss ± vestibular dysfunction) parallels the mouse. **Notable species difference:** vestibular/balance involvement is **severe in mice** ("severe imbalance") but **usually mild or absent in humans**.
- **Veterinary relevance / zoonosis:** No documented naturally occurring OTOG deafness of veterinary importance was retrieved (OMIA not directly accessed). Not zoonotic. *(Not available / not applicable.)*

---

## 15. Model Organisms

**Primary model: the mouse (Mus musculus, NCBITaxon:10090).**

- **Otog knockout (Otog^tm1Prs):** Simmler MC, Cohen-Salmon M, El-Amraoui A, Guillaud L, Benichou JC, Petit C, Panthier JJ. **"Targeted disruption of otog results in deafness and severe imbalance."** *Nature Genetics* 2000;24(2):139–143. **PMID 10655058**, DOI 10.1038/72793. Key findings (abstract): "In Otog-/- mice, both the vestibular and the auditory functions were impaired"; "in the vestibule, otogelin is required for the anchoring of the otoconial membranes and cupulae to the neuroepithelia"; in the cochlea otogelin organizes the tectorial-membrane fibrillar network and contributes to its resistance to sound-induced stimulation. The authors explicitly proposed OTOG as a human nonsyndromic deafness candidate — later confirmed by Schraders et al. 2012.
- **Spontaneous allele — twister (twt):** Simmler MC, Zwaenepoel I, Verpy E, Guillaud L, Elbaz C, Petit C, Panthier JJ. *Mammalian Genome* 2000;11(11):961–966. **PMID 11178734**, DOI 10.1007/s003350010197. "Mutant mice resulting from the knock-out of Otog … present deafness and severe imbalance"; twister is allelic to Otog^tm1Prs and shows "a severe vestibular phenotype and moderate to severe form of deafness"; no Otog transcript detected.
- **Expression mapping:** El-Amraoui A, Cohen-Salmon M, Petit C, Simmler MC. **"Spatiotemporal expression of otogelin in the developing and adult mouse inner ear."** *Hearing Research* 2001;158(1–2):151–159. **PMID 11506947**, DOI 10.1016/s0378-5955(01)00312-4. Otogelin expressed from ~E10; required for attaching otoconial membranes and cupulae to sensory epithelia (as shown in Otog-/- mice); long-lived in the tectorial membrane.

**Model types available:** engineered **knockout** (Otog^tm1Prs) and a **spontaneous null** (twister); both are whole-body nulls. *(Conditional/humanized OTOG models were not retrieved; the MGI record for Otog could not be loaded live — the MGI marker ID should be confirmed directly at informatics.jax.org.)*

**Phenotype recapitulation.** The mouse models **recapitulate the auditory deficit** (deafness from tectorial-membrane disorganization) and establish otogelin's structural role, strongly supporting the human loss-of-function mechanism. **Limitation:** mice show **severe vestibular/balance dysfunction** that is largely **absent in human patients**, so the model over-represents the vestibular component and the human loss is **milder** overall than the mouse null — a caveat for translational interpretation.

---

## Summary of Suggested Ontology Annotations (all looked up this session via OLS4)

- **Disease:** MONDO:0013985 (autosomal recessive nonsyndromic hearing loss 18B); OMIM:614945; DOID:0110474
- **Gene:** HGNC:8516 (OTOG); NCBI Gene 340990; OMIM 604487
- **Phenotypes (HP):** HP:0000407 (sensorineural hearing impairment); HP:0008619 (bilateral sensorineural hearing impairment); HP:0012713 (moderate hearing impairment); HP:0008504 (moderate sensorineural hearing impairment); HP:0012712 (mild hearing impairment); HP:0000408 (progressive sensorineural hearing impairment); HP:0008527 (congenital sensorineural hearing impairment); HP:0000399 (prelingual sensorineural hearing impairment); HP:0002321 (vertigo); HP:0000360 (tinnitus); HP:0000007 (autosomal recessive inheritance)
- **Anatomy (UBERON):** UBERON:0001846 (internal ear); UBERON:0001844 (cochlea); UBERON:0002233 (tectorial membrane of cochlea); UBERON:0002227 (spiral organ of cochlea)
- **Cell types (CL):** CL:0000601 (cochlear outer hair cell); CL:0000589 (cochlear inner hair cell); CL:0000855 (sensory hair cell)
- **Processes/components (GO):** GO:0030198 (extracellular matrix organization); GO:0007605 (sensory perception of sound); GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound); GO:0042472 (inner ear morphogenesis); GO:0005576 (extracellular region)
- **Treatments (NCIT):** NCIT:C183182 (Hearing Aid); NCIT:C157820 (Cochlear Implant)
- **Taxon:** NCBITaxon:10090 (Mus musculus)

---

## Key References (retrieved this session)

1. **Schraders M, et al.** "Mutations of the gene encoding otogelin are a cause of autosomal-recessive nonsyndromic moderate hearing impairment." *Am J Hum Genet.* 2012;91(5):883–889. **PMID 23122587**; DOI 10.1016/j.ajhg.2012.09.012; PMC3487128. (Disease-defining paper; Dutch c.5508delC homozygous; Spanish c.6347C>T/p.Pro2116Leu + c.6559C>T/p.Arg2187X.)
2. **Arai Y, Nishio S-y, … Usami S-i, et al.** "Novel OTOG Variants and Clinical Features of Hearing Loss in a Large Japanese Cohort." *Genes (Basel).* 2025;16(1):60. **PMID 39858607**; DOI 10.3390/genes16010060; PMC11765236. (7,065-patient cohort; 14 variants/26 probands; detailed phenotype.)
3. **Ganaha A, Kaname T, Yanagi K, Tono T, Higa T, Suzuki M.** "Clinical characteristics with long-term follow-up of four Okinawan families with moderate hearing loss caused by an OTOG variant." *Hum Genome Var.* 2019;6:37. **PMID 31645975**; DOI 10.1038/s41439-019-0068-4; PMC6804730. (Founder p.Tyr110\*; non-progressive; NHS caveat.)
4. **Simmler MC, Cohen-Salmon M, El-Amraoui A, et al.** "Targeted disruption of otog results in deafness and severe imbalance." *Nat Genet.* 2000;24(2):139–143. **PMID 10655058**; DOI 10.1038/72793. (Otog knockout mouse.)
5. **Simmler MC, Zwaenepoel I, Verpy E, et al.** "Twister mutant mice are defective for otogelin, a component specific to inner ear acellular membranes." *Mamm Genome.* 2000;11(11):961–966. **PMID 11178734**; DOI 10.1007/s003350010197.
6. **El-Amraoui A, Cohen-Salmon M, Petit C, Simmler MC.** "Spatiotemporal expression of otogelin in the developing and adult mouse inner ear." *Hear Res.* 2001;158(1–2):151–159. **PMID 11506947**; DOI 10.1016/s0378-5955(01)00312-4.

**Aggregator/database sources:** [MedGen C3554163](https://ncbi.nlm.nih.gov/medgen/C3554163/); [Disease Ontology DOID:0110474](https://disease-ontology.org/term/DOID:0110474); [GeneCards OTOG](https://genecards.org/card/OTOG); [GeneBe OTOG (constraint, ClinGen validity)](https://genebe.net/gene/hg38/OTOG); [ClinVar Miner (MONDO:13985)](https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/13985); ontology CURIEs via EBI OLS4.

---

### Gaps / not-retrievable items (stated for transparency)
- Absolute population prevalence/incidence of DFNB18B (only the 0.37%-of-tested-NSHL denominator figure is available).
- Live gnomAD pLI/o-e page (used GeneBe's values instead); exact ClinVar counts.
- MGI marker ID for mouse Otog (could not load MGI live).
- Full verbatim text of Schraders et al. 2012 (abstract retrieved via Europe PMC; full text was behind a bot-challenge). Variant protein nomenclature p.Ala1838Profs*31 for the Dutch allele is as tabulated by Ganaha et al. 2019, not directly from Schraders' full text.
- No QoL instrument data, no modifier/epigenetic/omics data, and no OTOG-directed advanced therapeutics were found — these appear genuinely unstudied for this specific disease rather than merely unretrieved.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 13 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3390/genes16010060` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41439-019-0068-4` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:39858607`: "biallelic loss-of-function variants leading to lack of functional otogelin"
  - closest text in source: "Thus, the underlying disease-causing mechanism for OTOG-associated HL appears to be biallelic loss of function variants leading to the lack of production of the functional otogelin protein"
- `PMID:11178734` *(abstract only)*: "no Otog transcript detected"
  - Text part not found as substring: 'no Otog transcript detected' (note: only abstract available for PMID:11178734, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 28 |
| Terms named correctly | 23 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 5 |

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `MONDO:13985` (2 mentions) - MONDO does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005576` (4 mentions) - the report calls it "extracellular region", "Subcellular / localization:** **extracellular region"; GO calls it **extracellular region**
- `HP:0000007` (3 mentions) - the report calls it "autosomal recessive inheritance", "autosomal recessive", "Inheritance pattern:** **autosomal recessive"; HP calls it **Autosomal recessive inheritance**
- `CL:0000601` (3 mentions) - the report calls it "outer hair cells", "cochlear outer hair cells", "cochlear outer hair cell"; CL calls it **cochlear outer hair cell**
- `UBERON:0002233` (2 mentions) - the report calls it "tectorial membrane of the cochlea", "tectorial membrane of cochlea"; UBERON calls it **tectorial membrane of cochlea**
- `UBERON:0002227` (2 mentions) - the report calls it "spiral organ of cochlea / organ of Corti", "spiral organ of cochlea"; UBERON calls it **spiral organ of cochlea**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005576` - called "extracellular region", "Subcellular / localization:** **extracellular region"
- `HP:0000408` - called "Progressive sensorineural hearing impairment", "progressive sensorineural hearing impairment"
- `HGNC:8516` - called "OTOG; "otogelin", "OTOG"
- `HP:0000007` - called "autosomal recessive inheritance", "autosomal recessive", "Inheritance pattern:** **autosomal recessive"
- `CL:0000601` - called "outer hair cells", "cochlear outer hair cells", "cochlear outer hair cell"
- `UBERON:0002233` - called "tectorial membrane of the cochlea", "tectorial membrane of cochlea"
- `UBERON:0002227` - called "spiral organ of cochlea / organ of Corti", "spiral organ of cochlea"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614945` (2 mentions)
- `DOID:0110474` (7 mentions)