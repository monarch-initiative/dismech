---
provider: claude_code
cached: false
start_time: '2026-12-23T19:49:08.455500'
end_time: '2026-12-23T20:00:07.596527'
duration_seconds: 659.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Desmosterolosis
  mondo_id: MONDO:0011217
  category: Mendelian
  causal_genes: DHCR24
  omim_id: OMIM:602398
  synonyms: DHCR24-related desmosterolosis; DHCR24 deficiency; 24-dehydrocholesterol
    reductase deficiency; 3beta-hydroxysterol delta24-reductase deficiency; DHCR24-related
    sterol biosynthesis disorder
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
  web_search_requests: 4
  num_turns: 31
  total_cost_usd: 2.2354128600000003
  session_id: 7d0e000d-8894-4076-a13f-73c0e90090f6
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_pubmed_PubMed__search_articles
  tool_calls: 199
  retrieval_calls: 194
  assistant_text_blocks: 5
citation_count: 53
reference_validation:
  total_references: 113
  verified: 104
  not_found: 9
  unverifiable: 0
  confabulation_rate: 0.08
  quotes_checked: 11
  quotes_valid: 8
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:36985615
  - PMID:32415867
  - PMID:42589509
  relevance_assessed: 104
  on_topic: 55
  unresolved_references:
  - DOI:10.1172/JCI208000
  - DOI:10.1126/science.1090776
  - DOI:10.1186/1477-7525-1-48
  - DOI:10.1007/s00774-011-0303-7
  - DOI:10.1097/dad.0b013e318196f10c
  - DOI:10.1021/acschemneuro.0c00042
  - DOI:10.1038/s41398-025-03785-7
  - DOI:10.1159/000362363
  - DOI:10.1194/jlr.m600141-jlr200
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 102
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 85
  labels_matching: 84
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - EXT_ID:14577835
  - EXT_ID:16410790
  - EXT_ID:10905631
  - OMIM:602398
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Desmosterolosis
- **MONDO ID:** MONDO:0011217 (if available)
- **Causal gene(s):** DHCR24
- **OMIM:** OMIM:602398
- **Synonyms:** DHCR24-related desmosterolosis; DHCR24 deficiency; 24-dehydrocholesterol reductase deficiency; 3beta-hydroxysterol delta24-reductase deficiency; DHCR24-related sterol biosynthesis disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Desmosterolosis** covering all of the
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

The PubMed connector and curl aren't permitted here, so I'll use web search and page fetching instead.

The second pass covered more of each page, but the reference lists for some claims are still missing. I'll read the remaining verbatim tails of the two pages that still have unread sections.

None of the three pages is a desmosterolosis study. Akhmetzyanova (IJMS 2026) reviews models of sterol disorders. Peeples (JCI 2026) reviews sterol synthesis in brain development and drug effects. Zhu (Lipids Health Dis 2026) reviews DHCR24 in neurological disease. Across all three I found no desmosterolosis treatment trial, no gene therapy, no triparanol, no iPSC, zebrafish or rat-inhibitor disease model, and no DHCR24-heterozygote gene-environment study. The gene-environment work I found is on DHCR7.

Tags: [V] verbatim text read, [T] title read in a reference list, [S] model summary only, not verified.

**Pages read**
- Akhmetzyanova, PMID 42589509, doi 10.3390/ijms27156853: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13466753/fullTextXML. Verbatim: characters 0–39,913, 139,913–179,826. Summary only: 39,913–139,913 and 179,826–end.
- Peeples, PMID 42454491, doi 10.1172/JCI208000: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13367958/fullTextXML. Verbatim: 0–39,913 and 139,913–end. Summary only: 39,913–139,913.
- Zhu, PMID 41987278, doi 10.1186/s12944-026-02954-x: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13192087/fullTextXML. Verbatim: 0–39,913, 139,913–179,826, 279,826–end. Summary only: 39,913–139,913 and 179,826–279,826. The Table 1 case summary sits in the summary-only sections.

Reference numbers below use each article's own numbering. The same number refers to different papers on different pages.

**1. Number of patients**
- Akhmetzyanova [V]: "approximately 14 unrelated cases caused by biallelic pathogenic variants in the DHCR24 gene". Cites B36, Cocciadiferro et al. 2024, Front Genet, PMID 38239854.
- Akhmetzyanova [V]: a 2026 report by Kose et al. (B37, PMID 41500862) "reported the first patient with desmosterolosis identified in the Turkish population".
- Peeples [V]: gives no count. Says "many cases might never be diagnosed" (uncited).
- Zhu [S]: Table 1 lists 12 cases, 7 female and 5 male. This conflicts with the 14 above and I could not verify it.
- Schaaf et al. 2011, PMID 21671375 [T]: the title reads "...Characterization of a Third Case...", implying three cases by 2011.

**2. Phenotype**
- Peeples [V], cites B72 (not visible): desmosterolosis includes "corpus callosum agenesis or hypoplasia, white matter loss", plus arthrogryposis, spasticity, cleft palate, microcephaly or macrocephaly, and seizures. Intellectual disability, delayed motor development and failure to thrive "are reported across all cases".
- Akhmetzyanova [V]: psychomotor delay, intellectual disability, spasticity, feeding difficulty and failure to thrive (cites B14, not visible). The Kose case (B37) had severe psychomotor delay, hypotonia then spasticity, and corpus callosum agenesis.
- Zolotushko et al. 2011, PMID 21559050 [T]: the title names spasticity, microcephaly, micrognathia, corpus callosum agenesis and white matter loss.
- Zhu [S]: case-level detail, including FitzPatrick 1998 and Rohanizadegan and Sacharow 2018. Not verified.

**3. Mechanisms**
- Hedgehog: no page links desmosterolosis to Hedgehog. Peeples [V] says "SLOS can be considered a sonic hedgehog (SHH) pathway disease", which concerns DHCR7.
- Myelination: Peeples [V, general, not desmosterolosis]: "Production of myelin membranes requires exceptionally high cholesterol levels" (B42, not visible). Zhu [T]: Li et al. 2024, Clin Transl Med, PMID 38649789, on TREM2 and white-matter injury after traumatic brain injury through a DHCR24/LXR pathway in microglia. Study body not read.
- LXR: Peeples [V, uncited]: desmosterol "serves as a ligand for liver X receptors". Zhu [V]: the DHCR24 gene's second intron "contains a functional liver X receptor (LXR) response element". This concerns gene regulation, not disease.
- Membranes and lipid rafts: Akhmetzyanova [V, uncited]: desmosterol "can partially substitute for cholesterol in some membrane contexts". Raft roles are described only in general terms. Zhu [S]: DHCR24 knockdown raises raft and caveolae formation (cites CR84/85, unverified).
- Akhmetzyanova [V, uncited]: "total cholesterol concentrations may remain within or close to the normal range in some patients".

**4. Treatments**
- Cholesterol supplementation: Peeples [V]: "cholesterol supplementation might benefit some patients". This is a general statement about inborn errors, citing B67–B68, which are not visible.
- Statins and cholesterol for desmosterolosis: none found in verbatim text. Akhmetzyanova [S] reports cholesterol plus lovastatin for CHILD syndrome (Zeyrek 2026, ref 17). Not verified.
- Paller et al. 2011, PMID 21753784 [T], is a CHILD (NSDHL) therapy study, not desmosterolosis.
- Gene therapy: none for desmosterolosis. Akhmetzyanova's B32 [T] is the authors' own review on lipid-disorder gene therapy targets, PMID 42211151.
- Zhu [V]: HDAC inhibitors are suggested "as potential therapeutic agents to restore its expression" in Alzheimer's contexts. Zhu [V]: Irbesartan "potently inhibits DHCR24 enzymatic activity" (Wang et al. 2023, Molecules, PMID 36985615). This is a lipid-lowering idea, not a disease treatment.
- Zhu [S]: AAV CYP46A1, adenovirus DHCR24 knock-in, bepridil, baicalein, agomelatine and ketogenic diet. Not verified. Zeng et al. 2021, PMID 33962394 [T] is a ketogenic-diet study in spinal cord injury; its DHCR24 link is not verified.

**5. Models**
- Mouse: Akhmetzyanova [S] describes a Dhcr24-/- mouse (Wechsler, ref 54). The verbatim reference is Wechsler et al. 2003, Science, PMID 14684813, titled "Generation of Viable Cholesterol-Free Mice". The title does not confirm the genotype, and the phenotype details are summary-only.
- Cell lines: Akhmetzyanova B73 [T] is Skubic et al. 2024, iScience, PMID 39262789, on knockouts of CYP51A1, DHCR24 and SC5D. The HepG2 proliferation results are [S].
- Patient cells: Waterham et al. 2001, PMID 11519011 [T], shows DHCR24 mutations cause desmosterolosis. Schaaf et al. 2011, PMID 21671375 [T], is a patient characterisation. Cell types are [S].
- iPSC and organoids: Akhmetzyanova [V]: "analogous models for inherited cholesterol biosynthesis disorders remain largely unavailable".
- Zebrafish: none on any page.
- Rat: Zhu [V] cites Battista et al. 2009, PMID 19520779, on DHCR24 expression in rat adrenal tissue. No rat inhibitor model found.
- Mouse brain tool: Zhu [V] notes that AAV-delivered miR-7 reduced DHCR24 in mouse brain. Frutos et al. 2023, PMID 37086967 [T].

**6. DHCR24 inhibitors**
- Amiodarone: Zhu [V]: "amiodarone directly inhibits DHCR24 enzymatic activity" (Simonen et al. 2020, J Intern Med, PMID 32415867, cited as CR29, title verified). Peeples [V] lists amiodarone among medications that inhibit sterol synthesis, citing B39 and B85–B93, which are not visible.
- Triparanol: not mentioned in any page I read.
- U18666A: Zhu [V]: "the small molecule U18666A acts as an allosteric inhibitor". Quan et al. 2016, J Mol Model, PMID 26815033. This comes from molecular-dynamics work.
- SH42 probe: Körner et al. 2019, PNAS, on DHCR24 inhibition and inflammation resolution [T]. PMID not visible.
- Irbesartan: see section 4.
- Allen 2020 (PMID 32286791), which covers amiodarone and DHCR24 inhibition in tissues, appears only in a Peeples summary [S], unverified.
- Phosphorylated DHCR24 raises desmosterol: Zhu [V] cites Luu et al. 2014, PMID 24363437.

**7. Gene-environment interaction and heterozygotes**
- DHCR24 heterozygotes: none found on any page.
- DHCR7 heterozygotes (Peeples [V]): carriers are asymptomatic but have "mildly elevated 7-DHC" in peripheral tissue. In carriers' fibroblasts exposed to DHCR7-inhibiting drugs, "they react with a much sharper rise in 7-DHC levels". Korade et al. 2017, J Lipid Res, PMID 28972118 [T].
- Mouse DHCR7 model (Peeples [V], B111): the sharpest 7-DHC rise was in brains of Dhcr7+/- embryos from Dhcr7+/- dams exposed to aripiprazole, cariprazine or trazodone. Korade et al. 2022, PMID 33820938 [T].
- Pregnancy and autism (Peeples [V], B23, own study, reference not visible): prenatal exposure to at least one sterol-inhibiting drug gave a hazard ratio of 1.47 (95% CI 1.45–1.49). Four or more gave 2.33 (2.09–2.61). These are drug exposures, not genotype.
- Prenatal malnutrition (Zhu [V], CR43, author and PMID not visible): "DHCR24 expression was significantly upregulated in malnourished offspring" in rat hippocampus.
- Genetic association (Zhu [V], CR34): "a genome-wide significant association of rs588709 in the vicinity of DHCR24". This is not a gene-environment study. The PMID in Zhu's summary is unverified.
- Gene-protein interaction in patients (Zhu [T], CR130): Shi et al. 2024, PMID 39578712, on a DHCR24 interaction with a circular RNA in cerebral small vessel disease. The body was not read.

**Caveats**
- Patient count conflicts: 14 in Akhmetzyanova versus 12 in Zhu's table.
- Summary-only claims should not be cited as findings until checked against the text.
- The PMIDs for Körner, Sliz and Zeng's DHCR24 link are not confirmed by visible text.

**Europe PMC REST results (5 queries, all HTTP 200)**

URLs read:
1. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:14577835%20OR%20(TITLE:%22cholesterol%22%20AND%20AUTH:%22Wechsler%20A%22%20AND%20PUB_YEAR:2003)%20OR%20(TITLE:%22amiodarone%22%20AND%20TITLE:%22sterol%22%20AND%20AUTH:%22Korade%20Z%22))%20AND%20SRC:MED&resultType=core&format=json
2. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:16410790%20OR%20EXT_ID:16513830%20OR%20EXT_ID:12652302%20OR%20EXT_ID:30891795)&resultType=core&format=json
3. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:10905631%20OR%20EXT_ID:21845517%20OR%20EXT_ID:19542918%20OR%20EXT_ID:18241265)%20AND%20SRC:MED&resultType=core&format=json
4. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DHCR24%20AND%20amiodarone%20AND%20Korade&resultType=core&format=json
5. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(DHCR24%20AND%20(hydrops%20OR%20fetal%20OR%20prenatal))%20AND%20SRC:MED&resultType=core&format=json

Notes on sources:
- Queries 1 to 3 were returned in full. Their abstracts are verbatim, so quotes are exact.
- Queries 4 and 5 were cut at about 39,000 characters. The rest of each response came back only as a model-extracted summary, so those facts are unverified and I have no verbatim quotes for them. A re-fetch returns the same split, so I did not retry.
- The fetched source is non-preapproved, so quotes are kept under 125 characters and paraphrase is kept separate from quoted text.

---

## Query 1: hitCount 2

**PMID 14684813** (Wechsler query clause)
- Citation: Wechsler A, Brafman A, Shafir M, Heverin M, Gottlieb H, Damari G, Gozlan-Kelner S, Spivak I, Moshkin O, Fridman E, Becker Y, Skaliter R, Einat P, Faerman A, Björkhem I, Feinstein E. Generation of viable cholesterol-free mice. *Science*. 2003 Dec 1;302(5653):2087. DOI 10.1126/science.1090776.
- Abstract: none in the Europe PMC record. The record has only MeSH and chemical index terms, such as Desmosterol and Cholesterol (deficiency), which are not abstract facts.
- Quotes (title and affiliation, since there is no abstract):
  - "Generation of viable cholesterol-free mice."
  - "Quark Biotech, Inc., 10265 Carnegie Avenue, Cleveland, OH 44106, USA."

**PMID 14577835** (EXT_ID clause)
- Citation: Solomon L, Nisenbaum R, Reyes M, Papanicolaou DA, Reeves WC. Functional status of persons with chronic fatigue syndrome in the Wichita, Kansas, population. *Health Qual Life Outcomes*. 2003;1:48. DOI 10.1186/1477-7525-1-48. PMC239865.
- This is not a sterol paper. It matched only on its EXT_ID, so the EXT_ID clause does not point to a sterol article.
- Abstract facts:
  - Background: little research has examined how chronic fatigue syndrome (CFS) affects daily activities and quality of life. This study looked at functional status in a population-based sample.
  - Methods: a random telephone survey in Wichita, Kansas identified people with severe fatigue lasting at least a month, plus randomly chosen non-fatigued controls. Participants were interviewed about symptoms, illnesses, and function. Those meeting the 1994 CFS case definition were invited for clinical evaluation. Outcomes were unemployment due to fatigue, weekly hours on work, chores, and other activities, and energy level.
  - Results: CFS and CFS-like groups did not differ on any outcome except unemployment due to fatigue. That rate was 15% in CFS versus 40% in the comparison group (P <.01). Both fatigued groups had much less energy and spent less time on hobbies, school, or volunteering than non-fatigued controls (P <.01).
  - Conclusions: CFS patients are as impaired as fatigued people with an explained medical or psychiatric cause, and have less energy than non-fatigued controls.
- Quotes:
  - "except for unemployment due to fatigue (15% vs. 40%, P <.01)"
  - "they have less energy than non-fatigued controls"

---

## Query 2: hitCount 4

**PMID 30891795**
- Citation: Allen LB, Genaro-Mattos TC, Porter NA, Mirnics K, Korade Z. Desmosterolosis and desmosterol homeostasis in the developing mouse brain. *J Inherit Metab Dis*. 2019;42(5):934-943. DOI 10.1002/jimd.12088. PMC6739189.
- Abstract facts:
  - Cholesterol is a membrane building block and a metabolic participant. The brain makes its own cholesterol, starting in embryonic development.
  - Cholesterol is made from two precursors, desmosterol and 7-dehydrocholesterol (7-DHC).
  - DHCR24 converts desmosterol to cholesterol. Its mutations cause desmosterolosis, an autosomal recessive developmental disorder.
  - The study measured brain desmosterol, 7-DHC, and cholesterol from development to adulthood by HPLC-MS/MS. It also examined a Dhcr24 mutant mouse model and heterozygous carriers.
  - By postnatal day 0 (P0), desmosterol had nearly fully taken the place of cholesterol in the knockout brain.
  - Desmosterol stayed elevated in heterozygous brains regardless of maternal genotype, and this persisted into adulthood.
  - Knockout brains showed complex changes in lipid and sterol transcripts, nuclear receptor transcripts, and synaptic plasticity transcripts.
  - Cultured knockout neurons had more arborization, and the same change appeared in knockout brains.
  - The authors describe a mechanism shared with mouse models of Smith-Lemli-Opitz syndrome.
- Quotes:
  - "by P0 desmosterol almost entirely replaced cholesterol in the Dhcr24-KO brain"
  - "Cultured Dhcr24-KO neurons showed increased arborization"

**PMID 16513830**
- Citation: Lu X, Kambe F, Cao X, Yoshida T, Ohmori S, Murakami K, Kaji T, Ishii T, Zadworny D, Seo H. DHCR24-knockout embryonic fibroblasts are susceptible to serum withdrawal-induced apoptosis because of dysfunction of caveolae and insulin-Akt-Bad signaling. *Endocrinology*. 2006;147(6):3123-3132. DOI 10.1210/en.2005-1426. Not open access in Europe PMC.
- Abstract facts:
  - DHCR24 catalyzes the last step of cholesterol synthesis, converting desmosterol to cholesterol.
  - Knockout (DHCR24-/-) mouse embryonic fibroblasts (MEFs) grew normally in serum, as wild-type MEFs did.
  - Serum withdrawal induced apoptosis in knockout MEFs. This came with lower intracellular and plasma membrane cholesterol, Akt inactivation, and Bad dephosphorylation.
  - In cholesterol-depleted MEFs, the insulin receptor and caveolin-1 were reduced in the caveolae fraction. Insulin receptor was also found away from caveolin-1 on the plasma membrane.
  - Insulin-dependent phosphorylation of IRS-1, Akt, and Bad was impaired, but only partially.
  - Insulin restored Akt activation and prevented apoptosis. Cholesterol supply also prevented apoptosis.
  - Conclusion: cellular cholesterol biosynthesis is needed for the Akt-Bad survival pathway driven by growth factors such as insulin.
- Quotes:
  - "Both DHCR24(-/-) and wild-type MEFs proliferated in the presence of serum in culture media."
  - "Cholesterol supply also prevented apoptosis."

**PMID 16410790**
- Citation: Mirza R, Hayasaka S, Takagishi Y, Kambe F, Ohmori S, Maki K, Yamamoto M, Murakami K, Kaji T, Zadworny D, Murata Y, Seo H. DHCR24 gene knockout mice demonstrate lethal dermopathy with differentiation and maturation defects in the epidermis. *J Invest Dermatol*. 2006;126(3):638-647. DOI 10.1038/sj.jid.5700111.
- Abstract facts:
  - Desmosterolosis is an autosomal recessive disorder from DHCR24 mutations. Only two patients with severe developmental defects had been reported.
  - All DHCR24-/- mice died within hours of birth. Their skin was wrinkle-free and less pliable, which limited movement and prevented sucking, leaving the stomach empty.
  - DHCR24 was abundant in control epidermis but absent from knockout epidermis.
  - Knockout epidermis had no detectable cholesterol and abundant desmosterol.
  - Knockout skin histology showed thickened epidermis with fewer and smaller keratohyaline granules.
  - Keratin 6 and keratin 14 expression was abnormal, which suggests hyperproliferative hyperkeratosis with undifferentiated keratinocytes. Filaggrin, loricrin, and involucrin expression was also altered.
  - Knockout mice had higher transepidermal water loss and higher permeability to Lucifer yellow, which indicates impaired barrier function.
  - Conclusion: DHCR24 is essential for skin development and its normal function.
- Quotes:
  - "cholesterol was not detected whereas desmosterol was abundant in the epidermis of DHCR24-/- mice"
  - "All DHCR24-/- mice died within a few hours after birth."

**PMID 12652302**
- Citation: Cooper MK, Wassif CA, Krakowiak PA, Taipale J, Gong R, Kelley RI, Porter FD, Beachy PA. A defective response to Hedgehog signaling in disorders of cholesterol biosynthesis. *Nat Genet*. 2003;33(4):508-513. DOI 10.1038/ng1134. PMC not available. The record lists an erratum, Nat Genet 2003 May;34(1):113.
- Abstract facts:
  - Smith-Lemli-Opitz syndrome (SLOS), desmosterolosis, and lathosterolosis are caused by defects in the final steps of cholesterol synthesis. Many of their malformations involve tissues that depend on Hedgehog (Hh) signaling.
  - Response to Hh was impaired in mutant cells from mouse models of SLOS and lathosterolosis. It was also impaired in normal cells depleted of sterols pharmacologically.
  - Lower cellular sterol levels correlated with weaker Hh response.
  - The impairment occurred at sterol levels still sufficient for normal autoprocessing of Hh protein, which needs cholesterol as a cofactor and covalent adduct.
  - Sterol depletion affected the activity of Smoothened (Smo), a required component of Hh signal transduction.
  - The abstract gives no numeric values.
- Quotes:
  - "response to the Hh signal is compromised in mutant cells from mouse models of SLOS"
  - "We further find that sterol depletion affects the activity of Smoothened (Smo)"

---

## Query 3: hitCount 4

**PMID 10905631**
- Citation: Fliesler SJ, Richards MJ, Miller C, Peachey NS, Cenedella RJ. Retinal structure and function in an animal model that replicates the biochemical hallmarks of desmosterolosis. *Neurochem Res*. 2000;25(5):685-694. DOI 10.1023/a:1007519321917. PMC2844951.
- Abstract facts:
  - Desmosterolosis is a rare autosomal recessive disease with multiple congenital anomalies. Tissues show high desmosterol and low cholesterol.
  - The model used pregnant rats and their offspring treated with U18666A, a desmosterol reductase inhibitor.
  - Treated rats had cataracts, were substantially smaller, and had much higher desmosterol and much lower cholesterol in retina and other tissues than age-matched controls.
  - Retinas looked histologically normal and were electrophysiologically functional.
  - Desmosterol may be able to replace cholesterol in the retina, both structurally and functionally. The authors discuss this in terms of "sterol synergism."
- Quotes:
  - "Treated rats had cataracts, were substantially smaller, and had markedly high levels of desmosterol"
  - "their retinas were histologically normal and electrophysiologically functional"

**PMID 21845517**
- Citation: Mirza R, Qiao S, Tateyama K, Miyamoto T, Xiuli L, Seo H. 3β-Hydroxysterol-Delta24 reductase plays an important role in long bone growth by protecting chondrocytes from reactive oxygen species. *J Bone Miner Metab*. 2012;30(2):144-153. DOI 10.1007/s00774-011-0303-7.
- Abstract facts:
  - Desmosterolosis from DHCR24 mutations includes severe anomalies such as short limbs. Knockout mice died within hours of birth, so newborn metatarsal bones were cultured instead.
  - Knockout bones grew significantly more slowly after 1 week in culture.
  - Knockout growth plates lacked proliferating chondrocytes, and prehypertrophic chondrocytes were abnormally hypertrophic.
  - Hypertrophy markers were higher: Indian hedgehog, alkaline phosphatase, and matrix metalloproteinase 13.
  - The authors proposed that reduced reactive oxygen species (ROS) scavenging caused these defects, since DHCR24 acts as a ROS scavenger.
  - The antioxidant N-acetylcysteine corrected the knockout bone abnormalities.
  - Wild-type bones treated with U18666A, a DHCR24 inhibitor, became short and broad with a disrupted proliferative zone.
  - In ATDC cells, hydrogen peroxide induced hypertrophy. Adenoviral DHCR24 prevented this.
  - Insulin-induced differentiation raised ROS, and DHCR24 siRNA increased that rise further.
  - Conclusion: DHCR24 protects chondrocytes from ROS and is important for long bone growth.
- Quotes:
  - "The growth of bones from KO mice was significantly retarded after 1 week of culture."
  - "could correct the abnormalities observed in the bones from KO mice"

**PMID 19542918**
- Citation: Mirza R, Qiao S, Murata Y, Seo H. Requirement of DHCR24 for postnatal development of epidermis and hair follicles in mice. *Am J Dermatopathol*. 2009;31(5):446-452. DOI 10.1097/dad.0b013e318196f10c.
- Abstract facts:
  - Desmosterolosis is an autosomal recessive disorder from DHCR24 mutations, with severe developmental anomalies.
  - Knockout mice were born with taut, wrinkle-free skin and impaired epidermal development.
  - Because knockouts die within hours of birth, their skin was grafted onto nude mice.
  - Forty days after grafting, knockout epidermis still showed the birth phenotype.
  - Hair follicles in knockout grafts were fewer and developed more slowly than in controls.
  - Conclusion: DHCR24 is needed for normal epidermal and hair follicle development after birth.
- Quotes:
  - "epidermis from the KO mice revealed the characteristic phenotype observed at birth"
  - "the number of hair follicles in the skin graft from KO mice to the nude mice was significantly less"

**PMID 18241265**
- Citation: Mirza R, Hayasaka S, Kambe F, Maki K, Kaji T, Murata Y, Seo H. Increased expression of aquaporin-3 in the epidermis of DHCR24 knockout mice. *Br J Dermatol*. 2008;158(4):679-684. DOI 10.1111/j.1365-2133.2007.08424.x.
- Abstract facts:
  - DHCR24 converts desmosterol to cholesterol. Desmosterolosis shows low cholesterol and high desmosterol.
  - Knockout mice die soon after birth. Their features include less wrinkled skin, a shiny surface, restrictive dermopathy-like features, and poor epidermal maturation and barrier function.
  - Markedly increased transepidermal water loss led the authors to study aquaporin-3 (AQP3), the only water and glycerol channel in the epidermis.
  - Methods: Western blot and immunohistochemistry on newborn epidermis, glycerol uptake in isolated keratinocytes, and an enzymatic glycerol assay.
  - Controls expressed AQP3 only in the stratum basale. Knockouts expressed it throughout the epidermis, colocalized with keratin 14-positive immature keratinocytes.
  - Knockout epidermis had higher glycerol uptake and glycerol content, and higher epidermal water content.
  - Conclusion: elevated AQP3 retains epidermal water, which produces the taut, wrinkle-free knockout skin.
- Quotes:
  - "In DHCR24-/- mice, AQP3 was expressed throughout the epidermis"
  - "This is the first demonstration that elevated AQP3 results in the retention of epidermal water"

---

## Query 4: DHCR24 AND amiodarone AND Korade. hitCount 9 (from the verbatim JSON)

Relevant hits are those with amiodarone or Korade in the record and DHCR24-related content. Amiodarone is named in the abstract for PMIDs 32286791 and 41298375, and in the summary for 33820938 and 33528983.

**PMID 32286791** (strongest hit)
- Citation: Allen LB, Genaro-Mattos TC, Anderson A, Porter NA, Mirnics K, Korade Z. Amiodarone Alters Cholesterol Biosynthesis through Tissue-Dependent Inhibition of Emopamil Binding Protein and Dehydrocholesterol Reductase 24. *ACS Chem Neurosci*. 2020;11(10):1413-1423. DOI 10.1021/acschemneuro.0c00042. PMC7970401.
- Abstract facts:
  - Amiodarone treats irregular heartbeats. Long-term use has cardiac, pulmonary, hepatic, and neurological toxicity.
  - The study examined effects on cholesterol metabolism in cultured neuronal and non-neuronal cells and in amiodarone users.
  - Amiodarone raised distinct cholesterol precursors in each cell type, in a dose-dependent way.
  - In liver and kidney cell lines, desmosterol rose.
  - In primary cortical neurons and astrocytes, zymosterol, zymostenol, and 8-dehydrocholesterol (8-DHC) rose.
  - Conclusion: amiodarone inhibits two enzymes, emopamil binding protein (EBP) and DHCR24.
  - Cortical neurons and astrocytes were more sensitive than liver and kidney lines.
  - EBP inhibition was confirmed in EBP-deficient Neuro2a cells compared with amiodarone-treated control cells.
  - In patient serum samples with detectable amiodarone, zymosterol, 8-DHC, and desmosterol were elevated. The authors call for close blood biochemistry monitoring during prolonged use.
- Quotes:
  - "amiodarone increases zymosterol, zymostenol, and 8-dehydrocholesterol (8-DHC)"
  - "We found that in patient serum samples containing detectable amount of amiodarone there are elevated levels"

**PMID 41298375** (strong hit)
- Citation: Tallman KA, Anderson AC, Mirnics K, Porter NA, Korade Z. Post-lanosterol inhibition profile based classification of commonly used prescription medications. *Transl Psychiatry*. 2025;16(1):41. DOI 10.1038/s41398-025-03785-7. PMC12827326.
- Abstract facts:
  - Sterol biosynthesis can be disrupted by genetic variants and by commonly prescribed drugs.
  - An NIH Clinical Compound library screen of over 1,800 compounds suggested that more than 30 drugs disrupt post-lanosterol biosynthesis.
  - Eleven were tested further in human dermal fibroblasts from control, DHCR7+/-, and DHCR7-/- donors, each at 4 concentrations.
  - LC-MS/MS measured 13 post-lanosterol intermediates.
  - Sterol biosynthesis was inhibited in all fibroblasts, regardless of DHCR7 genotype.
  - Drugs fell into 6 groups by profile. Amiodarone is in the group of combined EBP and DHCR24 inhibitors.
  - DHCR7+/- fibroblasts showed larger sterol disruptions, while Smith-Lemli-Opitz fibroblasts (DHCR7-/-) responded in a more plateaued way.
  - The authors suggest this could inform pregnancy safety advice and new drug development.
- Quotes:
  - "5) combined EBP and DHCR24 inhibitors (amiodarone)"
  - "Using LC-MS/MS we measured 13 post-lanosterol intermediates in control,"

**PMID 38672427** (marginal; amiodarone not named in the visible abstract)
- Citation: Peeples ES, Mirnics K, Korade Z. Chemical Inhibition of Sterol Biosynthesis. *Biomolecules*. 2024;14(4):410. DOI 10.3390/biom14040410. PMC11048061.
- Abstract facts (review):
  - Hundreds of everyday chemicals and many FDA-approved drugs can alter sterol biosynthesis, including antipsychotics, antidepressants, antifungals, and cardiovascular drugs.
  - These drugs interfere with several post-lanosterol enzymes, with complex and mostly unknown consequences.
  - The authors built a catalogue of agents that inhibit post-lanosterol synthesis, and found gaps in mechanisms and consequences.
  - They argue for new safety guidelines, especially in pregnancy.
- Quotes:
  - "Hundreds of chemicals that we are exposed to in our daily lives can alter sterol biosynthesis."
  - "there is a need to develop new safety guidelines for the use of (novel and already approved) medications"

**PMID 42454491** (marginal; amiodarone not named in the visible abstract)
- Citation: Peeples ES, Korade Z, Mirnics K. Sterol biosynthesis, brain development, and disease. *J Clin Invest*. 2026;136(14):e208000. DOI 10.1172/jci208000. PMC13367958.
- Abstract facts (review):
  - Sterol synthesis is essential for CNS development, and the developing brain depends almost entirely on it.
  - DHCR7 and DHCR24 variants cause Smith-Lemli-Opitz syndrome and desmosterolosis.
  - Statins and some antipsychotics, antidepressants, and beta blockers can inhibit sterol synthesis off-target. This causes cholesterol depletion and 7-DHC buildup, which forms oxysterols.
  - Prenatal exposure to these drugs may have wide effects, and the authors call for routine sterol-pathway safety testing.
- Quotes:
  - "The developing brain relies almost entirely on intrinsic sterol synthesis"
  - "underscore the urgent need for routine sterol pathway safety assessment in drug development"

**PMID 35839864** (marginal; amiodarone not in the abstract)
- Citation: Balog M, Anderson A, Genaro-Mattos TC, Korade Z, Mirnics K. Individual and simultaneous treatment with antipsychotic aripiprazole and antidepressant trazodone inhibit sterol biosynthesis in the adult brain. *J Lipid Res*. 2022;63(8):100249. DOI 10.1016/j.jlr.2022.100249. PMC9386463.
- Abstract facts:
  - Trazodone and aripiprazole each disrupted neuronal and astroglial sterol synthesis in a dose-dependent way.
  - Combined, they produced an additive rise in 7-DHC, plus decreases in desmosterol and cholesterol in both cell types.
  - In adult mice, the three sterols differed across eight brain regions.
  - After 8 days, either drug alone raised 7-DHC and lowered desmosterol in all regions, with regional differences.
  - The 8-day combination did not add to these changes.
  - Conclusion: individual or combined use may have unknown long-term effects on the adult brain.
- Quotes:
  - "exposure resulted in an additive 7-dehydrocholesterol (7-DHC) increase"
  - "the combined utilization of these two medications for 8 days did not lead to additive changes"

**Summary-only hits (not verified verbatim, so no quotes):**
- **PMID 33820938.** Korade Z, Heffer M, Mirnics K. *Mol Psychiatry*. 2022;27(1):490-501. DOI 10.1038/s41380-021-01074-5. The summary says amiodarone is among several drugs that inhibit developmental sterol synthesis, and that these drugs may affect the developing brain when taken in pregnancy.
- **PMID 33528983.** Tallman KA, Allen LB, Klingelsmith KB, Anderson A, Genaro-Mattos TC, Mirnics K, Porter NA, Korade Z. *ACS Chem Neurosci*. 2021;12(4):735-745. DOI 10.1021/acschemneuro.0c00765. The summary says amiodarone is among drugs that inhibit sterol enzymes in cultured neurons and astrocytes.

**Other Korade-author hits in the summary, not amiodarone-related:** PMID 36407960 (Korade et al., *ACS Pharmacol Transl Sci* 2022, DOI 10.1021/acsptsci.2c00051) and PMID 30087204 (Wages et al., *J Lipid Res* 2018, DOI 10.1194/jlr.m086991). The summary does not mention amiodarone for either.

---

## Query 5: TITLE_ABS:(DHCR24 AND (hydrops OR fetal OR prenatal)). hitCount 13 (from the verbatim JSON)

**PMID 43118402** (strongest hit)
- Citation: Bertó MS, Morales-Romero B, Bauzà JR, Santos-Simarro F, Asensio-Landa V, Cortés MV, Alegre-García A, Bauçà JM, García-Villoria J. Prenatal Diagnosis of Desmosterolosis by Amniotic Fluid Sterol Profiling: Contribution to Genetic Variant Interpretation. *Prenat Diagn*. 2026 Dec (ahead of print). DOI 10.1002/pd.70330. Not open access.
- Abstract facts:
  - Prenatal diagnosis of desmosterolosis is hard, because no prenatal biochemical diagnosis had been shown before.
  - The study tested amniotic fluid (AF) sterol profiling for prenatal diagnosis and for interpreting DHCR24 variants found by prenatal genome testing.
  - Gas chromatography profiled AF from a fetus with structural anomalies and suspected desmosterolosis, after trio exome sequencing.
  - The fetal result was compared with 126 reference AF samples to set an upper limit for the desmosterol-to-cholesterol ratio.
  - Fetal and parental plasma sterols were also analyzed.
  - Reference samples had consistently low ratios. The affected fetus had a marked rise in desmosterol and a higher ratio, with low-normal cholesterol. Fetal plasma confirmed systemic desmosterol buildup.
  - The DHCR24 variant c.1055G > A, p.(Arg352His) was reclassified from uncertain significance to likely pathogenic. The study reports the first prenatal biochemical diagnosis of desmosterolosis.
  - Conclusion: AF sterol profiling is feasible and useful for variant interpretation and prenatal decisions. The abstract gives no other numeric values.
- Quotes:
  - "Reference AF samples showed consistently low desmosterol-to-cholesterol ratios"
  - "established the first reported prenatal biochemical diagnosis of desmosterolosis"

**PMID 42454491** (same record as Query 4; facts and quotes are above)
- Relevant here for its prenatal-exposure and DHCR24 content.

**PMID 36538928**
- Citation: Hill C, Noureldein M, Karkhanis P, Kinning E, Vijay S, Gowda H. First case of desmosterolosis diagnosed by prenatal whole exome sequencing. *Am J Med Genet A*. 2023;191(3):859-863. DOI 10.1002/ajmg.a.63083. Epub 2022 Dec 20.
- Abstract facts:
  - Desmosterolosis is a rare autosomal recessive disorder. DHCR24 encodes the enzyme that converts desmosterol to cholesterol, so mutations raise plasma desmosterol.
  - Ten patients had been reported. This is the eleventh, and the first diagnosed before birth.
  - Diagnosis came from whole exome sequencing after amniocentesis, following antenatal findings of cerebellar hypoplasia, microgyria, aortic stenosis, and renal tract abnormalities.
  - Postnatal sterol measurement supported the diagnosis.
  - Conclusion: cholesterol synthesis disorders should be on the differential diagnosis before birth.
- Quotes:
  - "Here we report an eleventh patient with desmosterolosis, and the first one to be diagnosed antenatally."
  - "disorders of cholesterol synthesis can be considered as a differential diagnosis antenatally"

**PMID 32392183**
- Citation: Chen J, Zhao X, Cui L, He G, Wang X, Wang F, Duan S, He L, Li Q, Yu X, Zhang F, Xu M. Genetic regulatory subnetworks and key regulating genes in rat hippocampus perturbed by prenatal malnutrition: implications for major brain disorders. *Aging (Albany NY)*. 2020;12(9):8434-8458. DOI 10.18632/aging.103150. PMC7244046.
- Abstract facts:
  - The study compared hippocampal and prefrontal cortex transcriptomes of 10 prenatally undernourished rats with 10 controls. Expression was validated by qRT-PCR in 40 additional pairs.
  - Three modules responded to prenatal nutrient deficiency, with 15 key genes listed in Results. The list includes Dhcr24.
  - Hmgn1, Rhobtb2, and Unc13a were linked to autism. Dlgap3, Grm5, Furin, and Ubqln1 were linked to Alzheimer's disease and schizophrenia.
  - Atg9a was the one hub gene not confirmed.
  - Cebpa was identified as a transcription factor that regulates Rhobtb2.
  - No significant signal appeared in prefrontal cortex.
  - The Conclusion says "thirteen key regulating genes," which does not match the 15 in Results.
- Quotes:
  - "We identified three modules in rat hippocampus responding to maternal prenatal nutritional deficiency"
  - "We did not find singificent singals in the prefrontal cortex"

**PMID 31469872**
- Citation: Bekkering I, Leeuwerke M, Tanis JC, Schoots MH, Verkaik-Schakel RN, Plösch T, Bilardo CM, Eijsink JJH, Bos AF, Scherjon SA. Differential placental DNA methylation of VEGFA and LEP in small-for-gestational age fetuses with an abnormal cerebroplacental ratio. *PLoS One*. 2019;14(8):e0221972. DOI 10.1371/journal.pone.0221972. PMC6716778.
- Abstract facts:
  - The study compared methylation of six genes in placentas from 41 small-for-gestational-age fetuses with normal or abnormal cerebroplacental ratio (CPR < 1). The genes were EPO, HIF1A, VEGFA, LEP, PHLDA2, and DHCR24.
  - Methylation was measured by pyrosequencing.
  - With abnormal CPR, VEGFA was hypermethylated at one CpG (VEGFA-309, p = .001).
  - LEP was hypomethylated overall, significant at two CpGs (LEP-123, p = .049; LEP-51, p = .020).
  - The other genes, including DHCR24, showed no methylation difference.
- Quotes:
  - "Growth restricted fetuses with an abnormal CPR showed hypermethylation of the VEGFA gene at one CpG"
  - "No differences in methylation were observed for the other genes."

**Summary-only hits (not verified verbatim, so no quotes). The model summary says these are relevant. Only the first two are clearly relevant to the query.**
- **PMID 24861183.** Tint GS et al. *Dev Neurosci*. 2014;36(2):132-142. DOI 10.1159/000362363. Summary: fetal brain cholesterol synthesis is limited by low DHCR24 activity, so desmosterol is 15-25% of sterols at birth. REST enhances DHCR24 transcription.
- **PMID 25881894.** Le Duc D et al. *Brain Res*. 2015;1614:1-13. DOI 10.1016/j.brainres.2015.04.009. Summary: prenatal and early postnatal ethanol exposure raised Dhcr24 and Bdnf expression in cerebellar granule neurons.
- **PMID 28621618.** Litzky JF et al. *Epigenetics*. 2017;12(8):653-661. DOI 10.1080/15592294.2017.1336589. Summary: 108 imprinted genes in placentas from 79 subfertile-parent infants, 158 controls, and 18 IVF infants. DHCR24 methylation correlated with its expression.
- **PMID 25411648.** Armoskus C et al. *J Steroids Horm Sci*. 2014;5(3):1000139. DOI 10.4172/2157-7536.1000139. Summary: prenatal testosterone raised Dhcr24 expression in the neonatal mouse cortex and hippocampus.
- **PMID 18612048.** Giannini S et al. *J Endocrinol*. 2008;198(3):523-532. DOI 10.1677/joe-07-0613. Summary: in human fetal neuroepithelial cells, intermittent high glucose reduced DHCR24 expression. IGF1 prevented the resulting apoptosis.
- **PMID 16651660.** Tint GS et al. *J Lipid Res*. 2006;47(7):1535-1541. DOI 10.1194/jlr.m600141-jlr200. Summary: in Dhcr7 knockout fetuses, most early fetal sterols were maternal, and by birth the brain made almost all of its own sterols. The summary also mentions Dhcr24 expression.
- **PMID 25048193.** Prabhu AV et al. *Biochim Biophys Acta*. 2014;1842(10):1431-1439. DOI 10.1016/j.bbalip.2014.07.006. Summary: about DHCR7 promoter regulation. Relevance to fetal or prenatal content is not clear from the summary.
- **PMID 21396986.** Peri A et al. *Neuroscience*. 2011;191:107-117. DOI 10.1016/j.neuroscience.2011.03.011. Summary: a review on membrane cholesterol and estrogen neuroprotection. Relevance to DHCR24 or fetal content is not clear from the summary.

# Desmosterolosis (DHCR24 deficiency): Disease Characteristics Research Report

**Scope.** This report covers desmosterolosis, MONDO:0011217 (desmosterolosis), OMIM 602398. It is caused by biallelic variants in **DHCR24**, HGNC:2859 (DHCR24). The name, gene and identifiers agree, so there was no ambiguity to resolve.

**How to read the evidence**
- **Read as full text:** [Dias 2014](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4076431/fullTextXML), [Cocciadiferro 2024](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10795535/fullTextXML) without its supplementary tables, and most of [Kanuri 2021](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7933790/fullTextXML).
- **Read in part:** two 2026 reviews (PMIDs 42589509 and 42454491).
- **Read as abstracts only:** all other primary papers, including Waterham 2001, Schaaf 2011, Zolotushko 2011 and Rohanizadegan 2018.
- **Not accessible:** the OMIM entry and the Orphanet disease page. Orphanet data below come from its Orphadata API.
- **Quotes:** these are short extracts taken through an automated page reader. Check them against the source before storing them as exact-match evidence.
- **Small numbers:** every frequency comes from about 7–13 patients, and the published counts overlap.

---

## 1. Disease Information

**Overview.** Desmosterolosis is an ultra-rare autosomal recessive disorder of the last step of cholesterol synthesis. Loss of 24-dehydrocholesterol reductase (DHCR24) causes desmosterol to accumulate. The result is a congenital, mainly neurodevelopmental syndrome with or without malformations.

- Dias et al. proposed this minimal phenotype: "psychomotor developmental delay, failure to thrive, dysgenesis of the corpus callosum", together with cerebral white matter atrophy and spasticity ([PMID 24961299](https://pubmed.ncbi.nlm.nih.gov/24961299/), 2014; human clinical).
- The disorder was first reported in 1996 ([PMID 8709748](https://pubmed.ncbi.nlm.nih.gov/8709748/)).
- The gene was identified in 2001 ([PMID 11519011](https://pubmed.ncbi.nlm.nih.gov/11519011/)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011217 (desmosterolosis) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0011217) |
| Parent-type class | MONDO:0019240 (sterol biosynthesis disorder) | OLS4 search |
| OMIM phenotype / gene | 602398 / 606418 | MONDO; [HGNC](https://rest.genenames.org/fetch/symbol/DHCR24) |
| Orphanet | 35107 | MONDO cross-reference |
| MeSH | C566555 | MONDO cross-reference |
| UMLS | C1865596 | MONDO cross-reference |
| SNOMED CT | 709490002 | MONDO cross-reference |
| GARD | 0010283 | MONDO cross-reference |
| Disease Ontology | 0070654 | MONDO cross-reference |
| ICD-11 | Foundation entity 2108931494 (no code string retrieved) | MONDO cross-reference |
| ICD-9 | 272.8 (related, not exact) | MONDO cross-reference |
| ICD-10 | Not retrieved | – |

**Synonyms**
- MONDO lists only "desmosterolosis" as an exact synonym.
- MedlinePlus adds "Deficiency of 3beta-hydroxysterol delta24-reductase" ([MedlinePlus](https://medlineplus.gov/genetics/condition/desmosterolosis)).
- "DHCR24-related sterol biosynthesis disorder" is used by [PMID 38239854](https://pubmed.ncbi.nlm.nih.gov/38239854/).

**Source type.** The information comes from individual case reports, one kindred, and aggregated resources built from them (HPO, Orphadata, ClinGen). I found no EHR-derived cohort.

---

## 2. Etiology

**Primary cause.** The cause is genetic: biallelic germline loss-of-function variants in DHCR24.
- "Sequence analysis of DHCR24 in two patients with desmosterolosis revealed four different missense mutations". Expressing patient alleles in yeast showed that they cause the disease ([PMID 11519011](https://pubmed.ncbi.nlm.nih.gov/11519011/); human genetic and in vitro).
- ClinGen's Prenatal expert panel rates the gene–disease relationship **Definitive**, with autosomal recessive inheritance (25 June 2025; [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:2859)).

**Genetic risk factors**
- The main risk is having two carrier parents. Consanguinity raises that risk: "Children of consanguineous mattings may be at higher risk for rare recessive disorders" ([PMID 29175559](https://pubmed.ncbi.nlm.nih.gov/29175559/); quoted as printed).
- No modifier gene has been identified. Dias et al. only suggest that affected cousins in one kindred may share modifying variants (PMID 24961299).

**Environmental risk factors.** None is established as a cause.

**Protective factors.** No protective variant or exposure was found. Maternal and dietary cholesterol is a plausible buffer, since Kanuri et al. note that "the affected individuals are still exposed to some cholesterol" ([PMID 33524375](https://pubmed.ncbi.nlm.nih.gov/33524375/)). A protective effect has not been shown.

**Gene–environment interaction (hypothesis only)**
- Amiodarone, CHEBI:2663 (amiodarone), directly inhibits DHCR24. In 236 cardiac patients (126 on the drug), use was "accompanied by a robust increase in serum desmosterol levels" ([PMID 32415867](https://pubmed.ncbi.nlm.nih.gov/32415867/), 2020; human and in vitro).
- Heterozygous mouse brains have persistently raised desmosterol regardless of maternal genotype ([PMID 30891795](https://pubmed.ncbi.nlm.nih.gov/30891795/)).
- By inference, DHCR24 carriers could be more sensitive to such drugs. I found no study testing this. The supporting data are for *DHCR7* carriers, whose fibroblasts show larger sterol disruption ([PMID 41298375](https://pubmed.ncbi.nlm.nih.gov/41298375/)).

---

## 3. Phenotypes

**Frequency sources**
- **Dias:** Table 1 of PMID 24961299, n=9.
- **HPO:** [HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:602398), drawn mostly from PMID 29175559, n≈10.

These two series overlap and must not be added together. Onset is congenital or in infancy unless stated otherwise.

### Neurological

| Phenotype | HPO term | Dias | HPO |
|---|---|---|---|
| Developmental delay / intellectual disability | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | 8/8 | 9/9 |
| Corpus callosum agenesis (partial or full) | HP:0001274 (Agenesis of corpus callosum); HP:0001338 (Partial agenesis of the corpus callosum) | 9/9 | 10/10 |
| Reduced white matter | HP:0034295 (Reduced cerebral white matter volume) | 8/8 | 8/9 |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | 8/9 | 9/10 |
| Spasticity | HP:0001257 (Spasticity) | 7/7 | 7/7 |
| Seizures (often neonatal) | HP:0001250 (Seizure) | 5/7 | 5/8 |
| Hypotonia (early) | HP:0001252 (Hypotonia) | – | Reported in PMIDs 38239854 and 41500862 |
| Hydrocephalus | HP:0000238 (Hydrocephalus) | 1 patient | No frequency given |

### Growth, head and face

| Phenotype | HPO term | Dias | HPO |
|---|---|---|---|
| Failure to thrive | HP:0001508 (Failure to thrive) | 8/8 | 8/9 |
| Short stature | HP:0004322 (Short stature) | 3/4 | 4/4 |
| Microcephaly | HP:0000252 (Microcephaly) | 5/9 | 5/10 |
| Macrocephaly / relative macrocephaly | HP:0000256 (Macrocephaly); HP:0004482 (Relative macrocephaly) | 2/9 | 1/10; 2/10 |
| Micrognathia / retrognathia | HP:0000347 (Micrognathia) | 8/9 | 9/10 |
| Cleft palate | HP:0000175 (Cleft palate) | 3/9 | 4/10 |
| Downslanted palpebral fissures | HP:0000494 (Downslanted palpebral fissures) | – | 4/10 |
| Low-set ears | HP:0000369 (Low-set ears) | – | 4/10 |

### Musculoskeletal

| Phenotype | HPO term | Dias | HPO |
|---|---|---|---|
| Distal arthrogryposis | HP:0005684 (Distal arthrogryposis) | 8/9 | 5/6 |
| Talipes | HP:0001883 (Talipes) | See note | 4/6 |
| Limb shortening | HP:0008905 (Rhizomelia) | 2/5 | 2/5 |
| Osteosclerosis | HP:0005789 (Generalized osteosclerosis) | 1 patient | 1/2 |

*Note:* Dias groups talipes under large joint contractures (4/5).

### Eye

| Phenotype | HPO term | Dias | HPO |
|---|---|---|---|
| Nystagmus | HP:0000639 (Nystagmus) | 5/8 (combined with strabismus) | 6/9 |
| Strabismus | HP:0000486 (Strabismus) | As above | 6/9 |
| Optic atrophy | HP:0000648 (Optic atrophy) | Both sisters | – |
| Cataract | HP:0000518 (Cataract) | – | One child, PMID 38239854 |

### Visceral and other

These are rare findings, mostly in the most severe case.
- HP:0001643 (Patent ductus arteriosus), 1/2.
- HP:0005160 (Total anomalous pulmonary venous return), 1/6.
- HP:0000033 (Ambiguous genitalia, male), 1/2; HP:0000061 (Ambiguous genitalia, female), 1/2.
- HP:0000169 (Gingival fibromatosis), 1/2.
- HP:0000089 (Renal hypoplasia), one patient (PMID 24961299).
- HP:0001057 (Aplasia cutis congenita), one patient (PMID 24961299).

Dias et al. also reported these in the sisters:
- HP:0000408 (Progressive sensorineural hearing impairment), one sister.
- HP:0007099 (Chiari type I malformation), both sisters.
- HP:0001007 (Hirsutism), both sisters.
- HP:0002697 (Parietal foramina), one sister.

Antenatal findings in the 11th reported patient were cerebellar hypoplasia, microgyria, aortic stenosis and renal tract abnormalities ([PMID 36538928](https://pubmed.ncbi.nlm.nih.gov/36538928/)). Matching terms are HP:0001321 (Cerebellar hypoplasia) and HP:0001650 (Aortic valve stenosis).

### Laboratory

- HP:0034937 (Elevated circulating desmosterol concentration): 10/10.
- Cholesterol is often normal in plasma. In the first living patient, plasma cholesterol was normal at age 2 ([PMID 12457401](https://pubmed.ncbi.nlm.nih.gov/12457401/)).

### Severity, progression and quality of life

- **Severity** ranges from death within an hour of birth to survival into adolescence with moderate intellectual disability.
- **Progression** is mostly static. Dias et al. saw no loss of skills and described "non-progressive neuropathology". One child, however, had progressive cerebral and cerebellar atrophy on MRI at age 8 (PMID 38239854).
- **Function:**
  - The two sisters had IQs of 42 and 46. They walked with support and used short phrases by ages 6 and 8.
  - The first living patient stood but did not walk at 3.5 years and had a 5-word vocabulary (PMID 12457401).
- **Quality of life:** no EQ-5D, SF-36 or disease-specific study was found.

---

## 4. Genetic and Molecular Information

**Gene**
- DHCR24, 24-dehydrocholesterol reductase, also called seladin-1.
- HGNC:2859 (DHCR24); OMIM 606418; NCBI Gene 1718; Ensembl ENSG00000116133; MANE transcript NM_014762.4; locus 1p32.3 ([HGNC](https://rest.genenames.org/fetch/symbol/DHCR24)).
- It spans about 46.4 kb with nine exons (PMID 11519011).

**Protein** ([UniProt Q15392](https://rest.uniprot.org/uniprotkb/Q15392.txt))
- 516 amino acids, 60.1 kDa.
- An FAD-dependent oxidoreductase of the endoplasmic reticulum and Golgi membranes, EC 1.3.1.72.

**Reported disease variants**

| Variant (NM_014762) | Reported context | Overall gnomAD exome frequency* |
|---|---|---|
| c.571G>A, p.Glu191Lys | Homozygous; two Middle Eastern sisters, one European patient, one child of consanguineous parents. The only clearly recurrent variant | 7.5×10⁻⁶ |
| c.307C>T, p.Arg103Cys | Homozygous; Bedouin kindred | Not retrieved |
| c.281G>A, p.Arg94His | With p.Glu480Lys | 1.4×10⁻⁶ |
| c.1438G>A, p.Glu480Lys | With p.Arg94His | 1.4×10⁻⁶ |
| c.1412A>C, p.Tyr471Ser | With [p.Asn294Thr;p.Lys306Asn]; perinatal-lethal case | 1.4×10⁻⁶ |
| c.881A>C, p.Asn294Thr and c.918G>C, p.Lys306Asn (same allele) | As above | 7.5×10⁻⁶ each |
| c.506T>C, p.Met169Thr | Homozygous; Italian girl; likely pathogenic | Described as never reported |
| c.1412A>G, p.Tyr471Cys and c.275C>T, p.Thr92Met | In trans; Turkish girl | Not retrieved |
| c.1055G>A, p.Arg352His | Fetus; reclassified from VUS to likely pathogenic | Not retrieved |
| p.Gln402* with c.1218+1G>A | Compound heterozygous | Not retrieved |
| p.Arg494* with p.Phe415Valfs*11 | Compound heterozygous; no clinical description | Not retrieved |

*Read through [Ensembl](https://rest.ensembl.org/variation/human/rs119475041?content-type=application/json;pops=1).

Variant sources: PMIDs 24961299, 38239854, 29175559, 41500862 and [43118402](https://pubmed.ncbi.nlm.nih.gov/43118402/). Cocciadiferro et al. also list p.Leu167Ser, p.Asp473Asn and p.Leu324Trp.

**Variant spectrum.** The 2024 review counted "15 DHCR24 variants, detected in 2 related and 14 unrelated patients": 11 missense, 2 nonsense, 1 frameshift and 1 splicing. All were classed pathogenic or likely pathogenic (PMID 38239854).

**ClinVar.** A pathogenic-only query on the day of retrieval returned four single-gene records:
- p.Arg103Cys and p.Arg375Cys, both for desmosterolosis.
- p.Arg352Cys, for intellectual disability.
- c.1218+1G>A, listed under nonimmune hydrops fetalis, HP:0001790 (Nonimmune hydrops fetalis).

The likely-pathogenic filter failed, so this list is incomplete.

**Functional consequence.** The mechanism is loss of function.
- UniProt records complete loss of desmosterol-to-cholesterol conversion for p.Tyr471Ser.
- Both p.Arg94His and p.Glu480Lys significantly reduced activity in yeast (PMIDs 21671375 and 24961299).
- No gain-of-function or dominant-negative effect was found.

**Genotype–phenotype correlation.** It is weak and rests on very few patients.
- Macrocephaly occurred with the most structurally severe variants. Microcephaly occurred with p.Glu191Lys and p.Arg103Cys (PMID 38239854; computational plus case review).
- Dias et al. saw limb shortening only with variants affecting the cytoplasmic domain.
- The domain assignments conflict. Structural analysis places Arg94 at the FAD-binding site ([PMID 21671375](https://pubmed.ncbi.nlm.nih.gov/21671375/)), while Dias et al. contrast cytoplasmic-domain with FAD-domain variants.

**Origin, epigenetics and chromosomes**
- Disease variants are germline. No somatic form was found.
- The DHCR24 promoter is a single CpG-rich region regulated by DNA methylation and histone acetylation ([PMID 20568014](https://pubmed.ncbi.nlm.nih.gov/20568014/); in vitro). No epigenetic cause of desmosterolosis has been shown.
- No causal chromosomal abnormality was found. Karyotype and array CGH were normal in PMIDs 24961299 and 38239854.

---

## 5. Environmental Information

- **Toxins, radiation, lifestyle:** no causal role was found.
- **Infectious agents:** not applicable.
- **Drug exposure:** amiodarone and the experimental compound U18666A inhibit DHCR24 and reproduce the biochemical change, not the inherited disease (PMID 32415867; [PMID 10905631](https://pubmed.ncbi.nlm.nih.gov/10905631/)).

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. Biallelic DHCR24 variants **lead to** reduced or absent Δ24-reductase activity. *Demonstrated in yeast (PMIDs 11519011, 21671375).*
2. Many missense variants **disrupt** the FAD-binding pocket. *Computational; p.Met169Thr abolished 50% of wild-type FAD contacts (PMID 38239854).*
3. Reduced activity **results in** failure to convert desmosterol to cholesterol, so desmosterol accumulates in plasma and tissues. *Demonstrated in humans (PMIDs 9450875, 12457401).*
4. In the developing brain, desmosterol **replaces** cholesterol. *Demonstrated in mice: "by P0 desmosterol almost entirely replaced cholesterol in the Dhcr24-KO brain" (PMID 30891795).*
5. From here the mechanism branches:
   - **5a. White matter branch.** Altered brain sterols **lead to** poor white matter and corpus callosum formation. *Inferred.* The link rests on the general need for high cholesterol in myelin ([PMID 42454491](https://pubmed.ncbi.nlm.nih.gov/42454491/)) and on consistent human MRI findings.
   - **5b. Hedgehog branch.** Sterol depletion **impairs** Smoothened activity and the response to Hedgehog, which **may lead to** palate, limb and brain patterning defects. *Demonstrated in SLOS and lathosterolosis cells and in sterol-depleted normal cells, but not in DHCR24-mutant cells; inferred here ([PMID 12652302](https://pubmed.ncbi.nlm.nih.gov/12652302/)).*
   - **5c. Membrane survival-signalling branch.** Cholesterol loss **disrupts** caveolae and insulin–Akt–Bad signalling, which **results in** apoptosis when external cholesterol is withdrawn. *Demonstrated in mouse fibroblasts ([PMID 16513830](https://pubmed.ncbi.nlm.nih.gov/16513830/)).*
   - **5d. Growth plate branch.** DHCR24 loss **leads to** poor scavenging of reactive oxygen species, premature chondrocyte hypertrophy and slow bone growth. *Demonstrated in cultured mouse bone ([PMID 21845517](https://pubmed.ncbi.nlm.nih.gov/21845517/)); relevance to human short limbs is inferred.*
   - **5e. Skin branch.** Cholesterol absence **leads to** abnormal keratinocyte maturation and barrier failure. *Demonstrated in mice ([PMID 16410790](https://pubmed.ncbi.nlm.nih.gov/16410790/)); not a typical human feature.*
6. These branches **result in** developmental delay, spasticity, seizures, growth failure and malformations. *Inferred from the combined evidence.*

**Main uncertainty.** It is not known whether cholesterol lack or desmosterol excess does the damage. Dias et al. state that features "might arise from either deficiency of cholesterol biosynthesis or the toxic effects of sterols accumulating upstream". Normal retinal structure and function in desmosterol-loaded rats suggests desmosterol can partly stand in for cholesterol in some tissues (PMID 10905631).

### Supporting detail

- **Biochemistry**
  - Conversion of desmosterol to cholesterol strictly requires NADPH and is "increased twofold by the addition of FAD to the assay" (PMID 11519011).
  - DHCR24 also converts lanosterol to 24,25-dihydrolanosterol (UniProt).
- **Transcriptome**
  - Knockout mouse brain shows changes in lipid, sterol, nuclear-receptor and synaptic-plasticity transcripts, plus increased neuronal arborization (PMID 30891795).
  - Hepatocyte-line knockouts of CYP51, DHCR24 and SC5D "shared only 9% of differentially expressed genes" ([PMID 39262789](https://pubmed.ncbi.nlm.nih.gov/39262789/), 2024).
- **Liver X receptor (LXR)**
  - Desmosterol "serves as a ligand for liver X receptors" (PMID 42454491).
  - Liver-specific knockout mice showed no consistent change in LXR target genes (PMID 33524375).
- **Developmental timing.** Low REST expression limits DHCR24 in developing brain, which helps explain normally high fetal brain desmosterol ([PMID 24861183](https://pubmed.ncbi.nlm.nih.gov/24861183/)).
- **Common genetic variation.** A variant near DHCR24 is associated with white matter microstructure in adolescents ([PMID 31900429](https://pubmed.ncbi.nlm.nih.gov/31900429/)). This supports the white matter link but is not disease evidence.
- **Not found:** immune mechanisms in patients, patient proteomics, single-cell or spatial data from patients, or a patient-based CRISPR screen.

### Suggested ontology terms

- **GO, process:**
  - GO:0006695 (cholesterol biosynthetic process)
  - GO:0007224 (smoothened signaling pathway)
  - GO:0042552 (myelination)
  - GO:0022038 (corpus callosum development)
  - GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction)
  - GO:0006915 (apoptotic process)
  - GO:0030216 (keratinocyte differentiation)
  - GO:0061436 (establishment of skin barrier)
- **GO, function:** GO:0050614 (Delta24-sterol reductase activity); GO:0071949 (FAD binding).
- **CL:**
  - CL:0000540 (neuron), CL:0000138 (chondrocyte), CL:0000312 (keratinocyte) and CL:0000057 (fibroblast) have direct model evidence.
  - CL:0000128 (oligodendrocyte) is inferred from white matter loss.
- **CHEBI:** CHEBI:17737 (desmosterol); CHEBI:16113 (cholesterol); CHEBI:16238 (FAD).

---

## 7. Anatomical Structures Affected

| Level | Structures | Evidence |
|---|---|---|
| Primary organ | UBERON:0000955 (brain) | All reported patients with imaging |
| Brain regions | UBERON:0002336 (corpus callosum); UBERON:0002316 (white matter) | PMIDs 21559050, 24961299 |
| Craniofacial | UBERON:0001684 (mandible); UBERON:0001716 (secondary palate) | PMID 24961299 |
| Skeletal | UBERON:0002495 (long bone); hand and foot joints | PMIDs 9450875, 24961299 |
| Cardiovascular (minority) | UBERON:0005440 (ductus arteriosus); pulmonary veins; aortic valve | PMIDs 12457401, 9450875, 36538928 |
| Mouse only | UBERON:0001003 (skin epidermis) | PMID 16410790 |

- **Other brain findings:** basal ganglia, thalamus and spinal cord hypoplasia in one child (PMID 38239854). Cerebellar white matter atrophy was present in 4/4 assessed (PMID 24961299).
- **Liver:** a 2005 review lists desmosterolosis among cholesterol disorders with possible fetal hepatopathy or cholestasis ([PMID 15580635](https://pubmed.ncbi.nlm.nih.gov/15580635/)).
- **Subcellular:** GO:0005789 (endoplasmic reticulum membrane); GO:0000139 (Golgi membrane); GO:0005901 (caveola); GO:0045121 (membrane raft).
- **Lateralization:** no consistent asymmetry of the disease as a whole. The sisters had asymmetric ventriculomegaly and bilateral equinovarus.

---

## 8. Temporal Development

- **Onset:** Orphanet lists antenatal, neonatal and infancy ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/35107)). Ventriculomegaly was seen at 20 weeks of gestation in one case (PMID 38239854).
- **Stages:** no formal staging exists.
- **Course:** chronic, lifelong and largely static, with slow skill acquisition. Hypotonia may come first, with spasticity later. Progressive hearing loss and progressive atrophy have each been described once.
- **Remission:** none reported.
- **Critical period:** fetal brain development. Kanuri et al. conclude that DHCR24 "is not necessary for survival after fetal development" (mouse data). This suggests postnatal treatment may have limited effect on malformations; that is an inference.

---

## 9. Inheritance and Population

**Epidemiology**
- Point prevalence is below 1 in 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/35107)).
- Kanuri et al. estimate incidence below 1 in 10,000,000, based on nine published cases.
- Published patient counts are inconsistent:

| Source | Year | Count |
|---|---|---|
| Rohanizadegan & Sacharow | 2018 | 9 previously reported |
| Hill et al. | 2023 | Own case described as the 11th |
| Cocciadiferro et al. | 2024 | 16 (2 related, 14 unrelated) |

- At least two more cases have followed: the Turkish girl and the fetus with p.Arg352His. A total of roughly 18 is my estimate, not a published figure.
- Under-diagnosis is likely, because features are nonspecific and routine tests miss it.

**Genetics**
- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Penetrance:** appears complete for biallelic pathogenic variants, inferred from case reports only.
- **Expressivity:** variable, even with the same variant. The p.Glu191Lys sisters differed from an unrelated p.Glu191Lys patient in facial features, seizures and heart defects (PMID 24961299).
- **Carriers:** clinically unaffected parents have mildly raised desmosterol, 1.4 and 1.8 µg/mL versus a normal of 0.5 ± 0.3 (PMID 12457401).
- **Carrier frequency:** no overall figure was found. For p.Glu191Lys alone, the gnomAD exome frequency implies about 1 in 66,000 (my calculation).
- **Anticipation and germline mosaicism:** not reported.
- **Founder effects:** p.Arg103Cys segregates in one Bedouin kindred, consistent with a local founder allele (inferred). Dias et al. read p.Glu191Lys in different ethnic groups as independent recurrence.

**Demographics.** Patients include European, Italian, Middle Eastern, Bedouin and Turkish individuals. No reliable sex ratio is available. Both sexes are affected, as expected for an autosomal gene.

---

## 10. Diagnostics

### Biochemical testing (key test)

Sterol analysis by gas chromatography–mass spectrometry shows raised desmosterol. Routine cholesterol testing can be normal.

| Patient | Desmosterol | Reference | Source |
|---|---|---|---|
| First living patient, age 2 | 60 µg/mL plasma | 0.5 ± 0.3 | PMID 12457401 |
| Boy, 20 months | 162 µg/mL | 0.82 ± 0.48 | PMID 29175559 |
| Italian girl | 1712 µmol/L plasma | <0.1 | PMID 38239854 |
| Turkish girl, 3.5 years | 134 ng/L plasma | ≤2.5 | PMID 41500862 |
| Two sisters, lymphoblasts | 17–25 times control (ratio to total sterols) | – | PMID 24961299 |

Units are as printed. The ng/L values are far below the other reports, so the unit in that abstract may be wrong and should be checked.

**Standard metabolic tests can be normal.** In the sisters, organic acids, amino acids, very long chain fatty acids, transferrin analysis and lactate were all normal (PMID 24961299).

**Drug confounder.** Amiodarone raises serum desmosterol, so take a drug history (PMID 32415867).

### Imaging and other tests

- **Brain MRI:** thin or absent corpus callosum, reduced white matter and large ventricles.
- **Skeletal films:** may show short limbs, osteosclerosis or dislocated radial heads, HP:0003083 (Dislocated radial head).
- **EEG:** nonspecific. One neonate had asymmetric slow temporal waves.
- **Echocardiogram, renal ultrasound, eye and hearing review:** reasonable given the reported anomalies. This is my inference; no guideline exists.
- **Biopsy:** no diagnostic role found.

### Genetic testing

- **Exome sequencing (trio):** used successfully before and after birth (PMIDs 36538928, 41500862). It suits this nonspecific presentation.
- **Gene panels and genome sequencing:** should detect DHCR24 variants if the gene is covered. No panel-specific yield data were found.
- **Chromosomal microarray:** can point to DHCR24 through regions of homozygosity (PMID 29175559).
- **Single-gene testing:** appropriate after an abnormal sterol profile or for known family variants.
- **Karyotype, FISH, mitochondrial and repeat testing:** no direct role.
- **Variants of uncertain significance:** sterol profiling can resolve them, as shown for p.Arg352His (PMID 43118402).

### Clinical criteria

No formal criteria exist. Dias et al. suggest that developmental delay, CNS malformation, spasticity, or short stature "are sufficient indication to screen for disorders of cholesterol biosynthesis".

### Differential diagnosis

| Condition | Distinguishing point |
|---|---|
| MONDO:0010035 (Smith-Lemli-Opitz syndrome) | Raised 7- and 8-dehydrocholesterol ([PMID 16231320](https://pubmed.ncbi.nlm.nih.gov/16231320/)); limb pattern includes postaxial polydactyly and toe syndactyly ([PMID 25646736](https://pubmed.ncbi.nlm.nih.gov/25646736/)) |
| MONDO:0011816 (lathosterolosis) | Lathosterol accumulation; liver disease reported (PMID 15580635) |
| MONDO:0008974 (Greenberg dysplasia); MONDO:0010621 (CHILD syndrome) | Other post-squalene sterol disorders; distinguished by sterol profile and skeletal pattern (PMID 25646736) |
| Raine syndrome, MONDO:0009821 (lethal osteosclerotic bone dysplasia) | Overlapping osteosclerosis and facial features, but no desmosterol accumulation in a tested case ([PMID 9450875](https://pubmed.ncbi.nlm.nih.gov/9450875/)) |

### Screening

- **Newborn screening:** no programme including desmosterolosis was found.
- **Cascade testing:** possible once family variants are known.

---

## 11. Outcome and Prognosis

- **Survival:** no survival curve, life expectancy or mortality rate exists. The first clinically described patient died about one hour after birth (PMID 24961299, Table 1). The oldest published patient was about 14 years old (PMIDs 24961299, 38239854). The oldest reported age is a follow-up limit, not a life expectancy.
- **Morbidity:** severe developmental disability, spasticity, limited speech, feeding problems and growth failure.
- **Complications:** seizures, contractures, scoliosis, hearing loss, visual impairment and cataract.
- **Recovery:** skills are gained slowly. No recovery of normal function has been reported.
- **Prognostic factors:** none validated. Major visceral malformations accompanied the lethal case. Desmosterol level has not been shown to predict outcome.

---

## 12. Treatment

**There is no approved or proven disease-specific treatment.** I found no trial or case report showing benefit from any therapy. Several case reports were available only as abstracts, so treatment attempts described in their full text may be missing here.

**Cholesterol supplementation:** NCIT:C369 (Cholesterol); NCIT:C1505 (Dietary Supplement).
- It is biologically plausible but unproven in this disease.
- A 2026 review says only that it "might benefit some patients" with inborn sterol errors in general (PMID 42454491).
- Its effect on the brain is probably limited, because the brain makes its own cholesterol (PMID 30891795).

**Statins**
- Not established here. A statin could lower desmosterol but could also reduce total sterol production (my inference).
- The nearest evidence is in Smith-Lemli-Opitz syndrome. A randomized crossover trial of simvastatin, CHEBI:9150 (simvastatin), in 23 patients lowered dehydrocholesterol from 8.9% to 6.1% and improved irritability ([PMID 27513191](https://pubmed.ncbi.nlm.nih.gov/27513191/), 2017).
- This should not be assumed to apply to desmosterolosis.

**Supportive care** (standard practice; not tested in this disease)

| Intervention | NCIT term |
|---|---|
| Overall supportive care | NCIT:C15747 (Supportive Care) |
| Seizure control | NCIT:C264 (Anticonvulsant Agent) |
| Physical therapy for spasticity and contractures | NCIT:C15302 (Physical Therapy) |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) |
| Feeding support, gastrostomy if needed | NCIT:C52006 (Gastrostomy) |

- In one child, NCIT:C739 (Phenobarbital) was ineffective and was replaced by NCIT:C47581 (Levetiracetam) (PMID 38239854).
- Speech therapy and surgery for cleft palate, heart defects or hydrocephalus follow general practice.
- Avoiding DHCR24 inhibitors such as amiodarone where alternatives exist is a reasonable precaution, not a tested recommendation.

**Advanced therapies.** No gene, cell or RNA therapy for desmosterolosis was found.

**Clinical studies.** ClinicalTrials.gov lists one relevant study, [NCT05047354](https://clinicaltrials.gov/api/v2/studies/NCT05047354):
- An observational NIH natural-history study of Smith-Lemli-Opitz syndrome and related disorders, including desmosterolosis.
- It is recruiting, with a target of 250 participants. It tests no treatment.

**Pharmacogenomics and treatment algorithms.** None available.

---

## 13. Prevention

- **Primary prevention:** the disease cannot be prevented by lifestyle change or vaccination.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Carrier parents have a 25% recurrence risk per pregnancy, which follows from recessive inheritance.
- **Prenatal diagnosis:**
  - Exome sequencing after amniocentesis has been successful (PMID 36538928).
  - Amniotic fluid sterol profiling "established the first reported prenatal biochemical diagnosis of desmosterolosis", using 126 reference samples (PMID 43118402, 2026).
- **Preimplantation testing:** technically possible once family variants are known. No published case was found.
- **Carrier screening:** most relevant for relatives and for consanguineous families with a known variant.
- **Secondary prevention:** early sterol testing shortens the diagnostic process, which took about a decade in the sisters.
- **Tertiary prevention:** monitor for contractures, seizures, growth failure, and hearing and vision problems.
- **Public health and prophylactic drugs:** not applicable.

---

## 14. Other Species and Natural Disease

- **Natural disease:** none found. OMIA returned no DHCR24 records ([OMIA](https://omia.org/results?gb_species_id=&search_type=advanced&gene_symbol=DHCR24)), so no breed terms apply.
- **Orthologues** ([NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=1718,74754,298298&retmode=json); Ensembl):

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | Dhcr24 | 74754 |
| NCBITaxon:10116 (Rattus norvegicus) | Dhcr24 | 298298 |
| NCBITaxon:7955 (Danio rerio) | dhcr24 | 494102 |

- Ensembl lists one-to-one orthology between human and both mouse and zebrafish.
- **Conservation:** the human gene was found through similarity to the plant enzyme DWF1/DIM (PMID 11519011), indicating deep conservation.
- **Transmission and zoonosis:** not applicable.

---

## 15. Model Organisms

| Model | Key findings | Match to human disease |
|---|---|---|
| **Global Dhcr24 knockout mouse** (PMID 16410790) | "All DHCR24-/- mice died within a few hours after birth." Taut, wrinkle-free skin; no detectable epidermal cholesterol; barrier failure | Good biochemical match. Skin disease and uniform early death do not match most patients |
| **Knockout mouse brain** (PMID 30891795) | Desmosterol replaces cholesterol; altered transcripts; more neuronal arborization | Good for early brain biochemistry; long-term outcome cannot be studied |
| **Conditional knockout mouse** (PMID 33524375) | Liver knockout: normal growth and fertility, high plasma desmosterol, unchanged brain sterols. Inducible postnatal knockout: viable | Separates fetal from postnatal effects; does not reproduce malformations |
| **Knockout skin graft** (PMID 19542918) | Skin defect persists 40 days after grafting; fewer hair follicles | Mechanistic use only |
| **Cultured knockout bone** (PMID 21845517) | Slow growth, corrected by CHEBI:22198 (N-acetyl-L-cysteine) | Possible model of short limbs |
| **U18666A-treated rats** (PMID 10905631) | High desmosterol, low cholesterol, cataracts, small size, normal retina | Biochemical copy; the drug is not a genetic model |
| **Yeast expressing patient alleles** (PMIDs 11519011, 21671375) | Reduced enzyme activity | Best used for testing variants |
| **Hepatocyte-line DHCR24 knockout** (PMID 39262789) | Distinct gene-expression profile | Pathway studies only |

**Unresolved conflict in mouse survival.** The first knockout report was titled "Generation of viable cholesterol-free mice" ([PMID 14684813](https://pubmed.ncbi.nlm.nih.gov/14684813/), 2003). According to Kanuri et al., later offspring of that line died within 24 hours from skin disease, which the original investigators confirmed.

A separate 2009 paper on desmosterol compensation in these mice (PMID 19115107) has been **retracted** and should not be used.

**Gaps.** A 2026 review states that patient-derived stem cell models for inherited cholesterol synthesis disorders beyond the best-studied ones "remain largely unavailable" ([PMID 42589509](https://pubmed.ncbi.nlm.nih.gov/42589509/)). I found no knock-in mouse with a patient variant and no zebrafish disease model.

---

## Recent Developments (2023–2026)

- **2023:** first antenatal diagnosis, by exome sequencing (PMID 36538928).
- **2024:** new variant p.Met169Thr and a structural comparison of all known variants (PMID 38239854).
- **2025:** ClinGen rated the gene–disease link Definitive.
- **2026:** first Turkish patient (PMID 41500862), first prenatal biochemical diagnosis (PMID 43118402), and new reviews of sterol disorders (PMIDs 42454491, 42589509).

## Key Gaps for Curation

1. No treatment evidence specific to desmosterolosis.
2. No natural-history, survival or quality-of-life data.
3. Patient totals differ between papers, and phenotype frequencies come from overlapping cases.
4. The Hedgehog and myelination mechanisms are inferred from related disorders and general biology.
5. The desmosterol unit in PMID 41500862 needs checking.
6. The OMIM text, an ICD-10 code, and full texts for several key case reports still need review.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 113 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 9 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 104 |
| On topic | 55 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1172/JCI208000` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1126/science.1090776` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/1477-7525-1-48` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/s00774-011-0303-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1097/dad.0b013e318196f10c` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1021/acschemneuro.0c00042` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41398-025-03785-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1159/000362363` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1194/jlr.m600141-jlr200` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36985615` *(abstract only)*: "potently inhibits DHCR24 enzymatic activity"
  - closest text in source: "Thus, to the best of our knowledge, this is the first study to report that blocking the enzymatic activity of DHCR24 via competitive inhibition is a potential strategy for developing new cholesterol-lowering drugs against hyperlipidemia or multiple cancers"
- `PMID:32415867` *(abstract only)*: "amiodarone directly inhibits DHCR24 enzymatic activity"
  - closest text in source: "Mechanistically, we found that amiodarone resulted in desmosterol accumulation in cultured human cells and that the compound directly inhibited the 24-dehydrocholesterol reductase (DHCR24) enzyme activity"
- `PMID:42589509` *(abstract only)*: "remain largely unavailable"
  - Text part not found as substring: 'remain largely unavailable' (note: only abstract available for PMID:42589509, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 102 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 85 |
| Terms named correctly | 84 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CHEBI:22198` (1 mention) - the report calls it "N-acetyl-L-cysteine"; CHEBI calls it **acetylcysteine**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:14577835` (2 mentions)
- `EXT_ID:16410790` (2 mentions)
- `EXT_ID:10905631` (2 mentions)
- `OMIM:602398` (2 mentions)

97 of 102 terms resolved to a current term; the rest could not be looked up either way.