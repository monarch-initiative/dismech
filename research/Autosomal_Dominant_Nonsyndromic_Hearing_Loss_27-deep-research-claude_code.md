---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T07:24:37.198353'
end_time: '2026-12-30T07:30:48.904641'
duration_seconds: 371.71
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 27
  mondo_id: MONDO:0012902
  category: Mendelian
  causal_genes: REST
  omim_id: OMIM:612431
  synonyms: DFNA27; autosomal dominant deafness 27; deafness, autosomal dominant 27;
    autosomal dominant nonsyndromic deafness 27; autosomal dominant nonsyndromic deafness
    type 27; REST-related autosomal dominant nonsyndromic hearing loss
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
  web_search_requests: 10
  num_turns: 18
  total_cost_usd: 1.22543387
  session_id: d8fb7ad1-1664-43bd-80c0-6d214b30d869
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 81
  retrieval_calls: 79
  assistant_text_blocks: 5
citation_count: 19
reference_validation:
  total_references: 29
  verified: 27
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.069
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 2
  relevance_assessed: 27
  on_topic: 25
  unresolved_references:
  - DOI:10.7554/eLife.76754&resultType=core&format=json
  - DOI:10.1038/s41431-023-01292-1&resultType=core&format=json
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 33
  not_configured: 12
  not_configured_terms:
  - EXT_ID:29961578
  - EXT_ID:18279434
  - EXT_ID:34828371
  - EXT_ID:36509837
  - EXT_ID:33087486
  - DOID:0110556
  - GARD:0018128
  - MEDGEN:854637
  - OMIM:612431
  - UMLS:C3887929
  - EXT_ID:40605398
  - ORPHA:90635
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 27
- **MONDO ID:** MONDO:0012902 (if available)
- **Causal gene(s):** REST
- **OMIM:** OMIM:612431
- **Synonyms:** DFNA27; autosomal dominant deafness 27; deafness, autosomal dominant 27; autosomal dominant nonsyndromic deafness 27; autosomal dominant nonsyndromic deafness type 27; REST-related autosomal dominant nonsyndromic hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 27** covering all of the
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

I'm collecting the main primary papers on DFNA27/REST (linkage, Cell 2018, South African family, Jones syndrome). Next I'll look up the follow-up mechanistic studies and the database identifiers.

The coordinator's Europe PMC request is done for all 8 queries, but I could not return the full abstracts verbatim. The Europe PMC source is marked non-preapproved, which limits me to quotes of 125 characters or fewer. Each abstract below is a paraphrase of its main points. Europe PMC's JSON response includes the full `abstractText` for each URL you listed if you need it verbatim. The abstract fields also contain HTML markup such as `<i>`, `<sub>`, and `<sup>`.

**1. PMID 29961578**
- Title: Defects in the Alternative Splicing-Dependent Regulation of REST Cause Deafness.
- First author: Nakano Y, et al. (8 authors)
- Journal/year: Cell, 2018 (vol 174, issue 3, pp 536-548.e21)
- DOI: 10.1016/j.cell.2018.06.004; PMCID: PMC6370011
- Abstract (paraphrase): REST normally represses neuronal genes, and in hair cells its inactivation depends on alternative splicing of a frameshift-causing exon. Deleting that exon in mice causes hair cell degeneration and deafness, and the HDAC inhibitor SAHA (vorinostat) rescues their hearing. In humans, a novel REST variant that blocks the frameshifting splice event is associated with dominantly inherited deafness.

**2. PMID 18279434**
- Title: A locus for autosomal dominant progressive non-syndromic hearing loss, DFNA27, is on chromosome 4q12-13.1.
- First author: Peters LM, et al. (7 authors)
- Journal/year: Clinical Genetics, 2008 (vol 73, issue 4, pp 367-372)
- DOI: 10.1111/j.1399-0004.2008.00966.x; no PMCID in the record
- Abstract (paraphrase): A large North American family with progressive, non-syndromic sensorineural hearing loss showed linkage to a 5.7 cM interval on chromosome 4q12-13.1 (maximum LOD 4.67). The DFNA27 interval spans 8.85 Mb with at least 61 predicted and 8 known genes. The authors sequenced eight candidate genes and excluded them.

**3. PMID 34828371**
- Title: A Monoallelic Variant in REST Is Associated with Non-Syndromic Autosomal Dominant Hearing Impairment in a South African Family.
- First author: Manyisa N, et al. (14 authors)
- Journal/year: Genes (Basel), 2021 (vol 12, issue 11, article 1765)
- DOI: 10.3390/genes12111765; PMCID: PMC8618167
- Abstract (paraphrase): Exome sequencing of a South African family with autosomal dominant non-syndromic hearing impairment identified a novel monoallelic REST missense variant, p.(C415S), which co-segregates with the phenotype and is absent from databases and controls. In silico analysis predicts altered REST structure. Mutant REST mislocalizes outside the nucleus in HEK-293 cells and represses its target AF1q poorly. The authors call this the second worldwide report implicating REST in hearing impairment.

**4. PMID 36509837**
- Title: Pathogenic REST variant causing Jones syndrome and a review of the literature.
- First author: Rahikkala E, et al. (8 authors)
- Journal/year: European Journal of Human Genetics, 2023 (vol 31, issue 4, pp 469-473; epub 2022-12-13)
- DOI: 10.1038/s41431-022-01258-9; PMCID: PMC10133349
- Abstract (paraphrase): A father and two daughters with Jones syndrome (gingival fibromatosis with progressive hearing loss) carry a heterozygous REST frameshift variant, p.(Glu891Profs*6), found by exome sequencing and segregating in the family. The authors review published Jones syndrome patients and patients with pathogenic REST variants, and conclude that pathogenic REST variants cause Jones syndrome.

**5. PMID 33087486**
- Title: Inhibition of a transcriptional repressor rescues hearing in a splicing factor-deficient mouse.
- First author: Nakano Y, et al. (4 authors)
- Journal/year: Life Science Alliance, 2020 (vol 3, issue 12, e202000841)
- DOI: 10.26508/lsa.202000841; PMCID: PMC7652395
- Abstract (paraphrase): In a mouse model of SRRM4 deficiency (Srrm4 bv/bv), expressing a dominant-negative REST fragment gives long-term rescue of hearing, balance, hair cells, and REST target gene expression. SRRM3 regulates many of the same exons as SRRM4, and outer hair cells express SRRM3 independently of SRRM4. The authors conclude that REST inactivation is SRRM4's essential role in the ear.

**6. eLife article 76754 (via Europe PMC, not the eLife page)**
- The eLife page itself was not readable (see my earlier report). This record came from a DOI search, and its article number and DOI match.
- Title: Repressor element 1-silencing transcription factor deficiency yields profound hearing loss through Kv7.4 channel upsurge in auditory neurons and hair cells.
- Authors: Zhang H, et al. (15 authors; Lv P is the last author)
- Journal/year: eLife, 2022 (vol 11, article e76754; epub 2022-09-20)
- DOI: 10.7554/elife.76754; PMID: 36125121; PMCID: PMC9525063
- Abstract (paraphrase): Conditional deletion of Rest in mouse hair cells and spiral ganglion neurons causes progressive adult hearing loss. REST loss increases Kv7.4 channel expression and Kv7 currents, and reduces neuron excitability. The Kv7.4 activator fasudil reproduces the hearing loss, and the Kv7 inhibitor XE991 rescues it.

**Additional DOI query: 10.1038/s41431-023-01292-1**
- PMID 36710272 is a comment/brief report by Nakano Y and Bánfi B, European Journal of Human Genetics, 2023 (vol 31, issue 4, pp 377-379). Title: The cause of Jones syndrome put to REST: a mutation in the REST gene causes gingival fibromatosis and hearing loss.
- It comments on PMID 36509837. Europe PMC has no abstractText for this record.

**Search: REST AND (hearing OR deafness OR DFNA27) AND SRC:MED**
- Europe PMC reports 64,531 total hits. The query matches the word "rest" broadly, so most hits are unrelated. The first page (40 hits) is below (PMID, title, year):
1. 43089952, Hearing Loss and Enlarged Vestibular Aqueduct (EVA) in a Patient Negative for Canonical EVA Genes: Potential Role of SCD5., 2026
2. 43244006, [A case of severe hearing loss caused by complex noise exposure in a police dog trainer]., 2026
3. 42745584, Leveraging Artificial Intelligence Chatbot to Generate Cochlear Implant Insurance Appeal Letter., 2026
4. 42867496, ACTB-Related Dystonia-Deafness Syndrome with Functional Imaging Correlates: A Case Report., 2026
5. 42826312, Excellent response to high-dose Riboflavin in Brown-Vialetto-Van Laere syndrome: A case report., 2026
6. 41655021, Identification of alternative splicing in WFS1 associated with low-frequency hearing loss in the common marmoset., 2026
7. 42453194, Integrated hearing and genetic screening for neonatal deafness in a resource-limited region: insights from Qingyuan, China., 2026
8. 42550895, Ca2+ regulation of PMCA2 calcium pump expression in hair cells of Tmc1 deafness mutants., 2026
9. 40605398, Novel Pathogenic Variant Confirms the Association of REST and Jones Syndrome., 2026
10. 42948658, White matter microstructural biomarkers predict cochlear implant outcomes in adults with postlingual deafness., 2026
11. 42746638, Sensorineural Hearing Loss and Phosphodiesterase-5 Inhibitors: A Systematic Review., 2026
12. 41979017, New Zealand deaf adults' perspectives on speech-language therapy for deaf children., 2026
13. 41712462, Dyadic synchrony in deaf mothers and hearing infants., 2026
14. 36710272, The cause of Jones syndrome put to REST: a mutation in the REST gene causes gingival fibromatosis and hearing loss., 2023
15. 42824313, Eiken syndrome presenting as pseudohypoparathyroidism due to PTH1R gene pathogenic variant., 2026
16. 43030448, Co-Targeting the Dysregulated Ocular and Cochlear Blood Flow via Ophthalmic Nerve Stimulation for the Treatment of Type 2 Usher Syndrome: Prospective Case Series., 2026
17. 43183020, Progressive postnatal hearing development limits early parent-offspring vocal communication in the zebra finch., 2026
18. 43156625, Continuous glucose monitoring metrics are associated with cochlear function in children with type 1 diabetes., 2026
19. 41729613, Dialogue matters. Exploring Deaf people's research experiences in Poland., 2026
20. 42448259, Retrospective Analysis of the Relationship Between Poststroke Fatigue and Aphasia Severity., 2026
21. 42727587, Long-Term Clinical Performance of a Wide-Diameter Bone-Anchored Hearing Implant: Over 10 Years of Follow-up., 2027
22. 40121402, Novel genetic determinants contribute to hearing loss in a central European cohort with enlarged vestibular aqueduct., 2025
23. 42581350, Ocular findings in pediatric candidates for cochlear implantation with bilateral sensorineural hearing loss: a brief report from northwestern Iran., 2026
24. 43013655, Inhibition of aberrant astrocyte activity restores auditory sensorimotor function in zebrafish spen mutants., 2026
25. 42903196, Validating electrical stimulation through the somatosensory system: a perspective on mismatch negativity and auditory prostheses., 2026
26. 41686810, "Smashing through barriers"? A multimodal critical discourse analysis of media representations of hearing loss and D/deafness., 2026
27. 41854963, A Systematic Review of Genes Affecting Endocochlear Potential., 2026
28. 43118205, Auditory cortical hemodynamic responses and their relationship to subjective tinnitus distress measured by functional near-infrared spectroscopy., 2026
29. 42981831, Clinical practice guideline: sudden hearing loss ‒ The Brazilian taskforce (ABORL/SBO) 2026., 2026
30. 42496509, Bilateral Low-Frequency Air-Bone Gap Following Spinal Anesthesia: An Unusual Audiometric Presentation: Case Report., 2026
31. 43116762, Selective Intraensemble Data Partitioning With AudioGenev9 for Genetic Diagnosis of Autosomal Dominant Nonsyndromic Hearing Loss: Model Development and Validation., 2026
32. 42277064, Gaze dynamics of cued speech perception., 2026
33. 41440094, Nonverbal Communication Processing in Deaf Adults: An Activation Likelihood Estimation Meta-Analysis., 2025
34. 42782976, Oral Health in Deaf and Hard-of-Hearing Individuals: Addressing Widespread Global Health Barriers Through Emerging Digital Technologies-A Comprehensive Review., 2026
35. 41738977, Current Practices in Pharmacology Education Across Doctor of Audiology Programs., 2026
36. 43058735, A qualitative study assessing content validity of Neuro-QoL fatigue and PROMIS mental fatigue in m.3243A>G primary mitochondrial disease., 2026
37. 41503293, Distal Renal Tubular Acidosis With Sensorineural Deafness in a Saudi Female: A Case Report of an ATP6V1B1 Mutation in a Consanguineous Family., 2025
38. 43081433, Auditory Steady-State Responses in Adults Aged 88-95 Years Measured in a Home Setting: Feasibility and Agreement with Pure-Tone Audiometry., 2026
39. 42063972, Early tinnitus burden and subjective hearing are candidate markers of 2-year quality of life after cochlear implantation in single-sided deafness., 2026
40. 42696912, Predictive processing in sentence reading: Semantic prediction but not phonological facilitation in deaf readers., 2027

**URLs read (Europe PMC REST API, all HTTP 200):**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29961578%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:18279434%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34828371%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36509837%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33087486%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.7554/eLife.76754&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1038/s41431-023-01292-1&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=REST%20AND%20(hearing%20OR%20deafness%20OR%20DFNA27)%20AND%20SRC:MED&pageSize=40&format=json

All 43 OLS4 searches and both direct fetches returned HTTP 200. Each search line gives the top hit's `obo_id` and label exactly as returned. Where the top hit is not an exact match to the query, I say so.

**MONDO**
- "autosomal dominant nonsyndromic hearing loss 27": MONDO:0012902, "autosomal dominant nonsyndromic hearing loss 27" (exact; 1 hit)
- "Jones syndrome": MONDO:0011134, "Curry-Jones syndrome" (not exact; 9 hits; no "Jones syndrome" label in the top 3)
- "autosomal dominant nonsyndromic hearing loss": MONDO:0019587, "autosomal dominant nonsyndromic hearing loss" (exact; 59 hits)

**HP**
- "Sensorineural hearing impairment": HP:0000407, "Sensorineural hearing impairment" (exact)
- "Progressive sensorineural hearing impairment": HP:0000408, "Progressive sensorineural hearing impairment" (exact)
- "Bilateral sensorineural hearing impairment": HP:0008619, "Bilateral sensorineural hearing impairment" (exact)
- "Postlingual sensorineural hearing impairment": HP:0008596, "Postlingual sensorineural hearing impairment" (exact)
- "Autosomal dominant inheritance": HP:0000006, "Autosomal dominant inheritance" (exact)
- "Gingival fibromatosis": HP:0000169, "Gingival fibromatosis" (exact)
- "Juvenile onset": HP:0003621, "Juvenile onset" (exact)
- "Hearing impairment": HP:0000365, "Hearing impairment" (exact)
- "Severe sensorineural hearing impairment": HP:0008625, "Severe sensorineural hearing impairment" (exact)
- "Profound sensorineural hearing impairment": HP:0011476, "Profound sensorineural hearing impairment" (exact)
- "Moderate hearing impairment": HP:0012713, "Moderate hearing impairment" (exact)
- "High-frequency hearing impairment": HP:0005101, "High-frequency hearing impairment" (exact)
- "Tinnitus": HP:0000360, "Tinnitus" (exact)

**CL**
- "inner hair cell": CL:0000589, "cochlear inner hair cell" (not exact; matched on the broad synonym "inner hair cell")
- "outer hair cell": CL:0000601, "cochlear outer hair cell" (not exact)
- "cochlear hair cell": CL:4023120, "cochlea auditory hair cell" (not exact; matched on the exact synonym "cochlear hair cell")
- "spiral ganglion neuron": CL:0011113, "spiral ganglion neuron" (exact)
- "type I spiral ganglion neuron": CL:4023115, "type 1 spiral ganglion neuron" (not exact; "type I spiral ganglion cell" is a synonym)

**UBERON**
- "cochlea": UBERON:0001844, "cochlea" (exact)
- "inner ear": UBERON:0005973, "blood-inner ear barrier" (not exact; no exact "inner ear" label in the top 3)
- "organ of Corti": UBERON:0002227, "spiral organ of cochlea" (not exact; "organ of Corti" is a related synonym)
- "spiral ganglion": UBERON:0000395, "cochlear ganglion" (not exact; "spiral ganglion" is an exact synonym)

**GO**
- "negative regulation of transcription by RNA polymerase II": GO:0000122, "negative regulation of transcription by RNA polymerase II" (exact)
- "mRNA splicing, via spliceosome": GO:0000398, "mRNA splicing, via spliceosome" (exact)
- "alternative mRNA splicing, via spliceosome": GO:0000380, "alternative mRNA splicing, via spliceosome" (exact)
- "sensory perception of sound": GO:0007605, "sensory perception of sound" (exact)
- "inner ear auditory receptor cell differentiation": GO:0042491, "inner ear auditory receptor cell differentiation" (exact)
- "nucleus": GO:0005634, "nucleus" (exact)
- "histone deacetylase complex": GO:0000118, "histone deacetylase complex" (exact)

**CHEBI**
- "vorinostat": CHEBI:45716, "vorinostat" (exact)
- "XE991": CHEBI:35046, "XE991" (exact)
- "fasudil": CHEBI:43871, "fasudil" (exact)

**NCIT**
- "Cochlear Implantation": NCIT:C157820, "Cochlear Implant" (not exact; no "Cochlear Implantation" label in the top 3)
- "Hearing Aid": NCIT:C183182, "Hearing Aid" (exact)
- "Genetic Counseling": NCIT:C15240, "Genetic Counseling" (exact)
- "Vorinostat": NCIT:C1796, "Vorinostat" (exact)

**NCBITaxon**
- "Mus musculus": NCBITaxon:10090, "Mus musculus" (exact)
- "Homo sapiens": NCBITaxon:9606, "Homo sapiens" (exact)

**HGNC gene record for REST** (from https://rest.genenames.org/fetch/symbol/REST, HTTP 200, XML despite the JSON request; I could not set headers)
- HGNC ID: HGNC:9966
- Approved name: RE1 silencing transcription factor
- Location: 4q12
- Entrez Gene ID: 5978
- OMIM ID: 600571
- Previous symbol: DFNA27

**MONDO:0012902 term** (from https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012902, HTTP 200)
- Label: autosomal dominant nonsyndromic hearing loss 27
- Definition: "An autosomal dominant nonsyndromic deafness that has material basis in variation in the chromosome region 4q12-q13.1."
- Xrefs: DOID:0110556, GARD:0018128, MEDGEN:854637, OMIM:612431, UMLS:C3887929
- Citation xref: PMID 18279434

**URLs read**
- https://www.ebi.ac.uk/ols4/api/search?q=<QUERY>&ontology=<ONT>&exact=false&rows=3 (43 queries, one per term listed above)
- https://rest.genenames.org/fetch/symbol/REST
- https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012902

I completed all five tasks, with one exception noted below. For the two Nakano and Zhang full texts, I used the PMC article pages after the Europe PMC full-text XML URLs returned HTTP 500. Both PMC pages were long, so each was read only partly; the rest comes from a model-written summary. I mark those points as summary-only.

**Source notes**
- Europe PMC `fullTextXML` for PMC6370011 and PMC9525063 both returned HTTP 500. Per the rules I did not retry them.
- For Task 1 I used the PMC page you listed: https://pmc.ncbi.nlm.nih.gov/articles/PMC6370011/ (read to about 40k of 149k characters; the rest was summarized, and its final 9k were not read).
- For Task 4 I used the same-site PMC page https://pmc.ncbi.nlm.nih.gov/articles/PMC9525063/ (read to about 40k of 195k characters; the rest was summarized, and its final 55k were not read). You had not listed this URL, so this was my choice.

**1. Nakano et al. 2018 Cell (PMID 29961578), from PMC6370011**

(a) Variant and splicing
- The variant is an intronic C>G change in the third intron of REST, 21 bases upstream of exon 4a/b. The paper gives it as chr4:56,927,594 (GRCh38).
- The C>G change converts an AC to an AG downstream of a polypyrimidine tract, creating a new splice acceptor. The variant was present in the family, absent from gnomAD, and not found in 400 control DNA samples.
- The HGVS cDNA name and the transcript used in the paper are not in the portion I read; the rest of the text was summarized, and the summary says they are absent too. The HGNC record lists the MANE transcript as NM_005612.5, but that is not the paper's stated transcript.
- Blood RNA from two affected subjects, without SRRM4, shows a longer product with an in-frame stop codon in the new exon 4aM. The authors conclude that this truncates REST in non-neural tissue.
- In HEK293 minigene assays, the wild-type construct with SRRM4 gave exon 4a and exon 4b at about 6:1. The variant construct gave exon 4aM and a new 4bM form. The paper says 4bM is 24 nt, encodes 8 amino acids, and stays in frame.
- In Neuro2a luciferase assays, 2 of 5 REST isoforms were active as repressors: REST4- and REST4bM. The authors conclude that SRRM4-directed splicing cannot inactivate REST when the variant is present.

(b) Family phenotype
- Family LMG2 shows dominant, postlingual, progressive hearing loss. The variant co-segregates with hearing loss. Hearing data are not available for generation IV.
- Ages of affected members appear only in the summary (14 to 72 years at blood collection); this is unverified.

(c) Mouse model and phenotype
- The germline allele is Rest ΔEx4 (exon 4 deleted, using a β-actin-Cre line). Heterozygous Rest+/ΔEx4 mice had balance defects and were deaf.
- Hair cells were present until E16 to 17 and had degenerated throughout the inner ear by P12.
- Click ABR thresholds were elevated at P28 (Figure 1E). No numbers appear in the text I read.
- Tamoxifen-induced deletion of exon 4 from P40 to P47 caused ABR hearing loss one month later, with partial hair cell loss. Gfi1-Cre deletion in hair cells alone also caused hair cell degeneration and deafness.
- Brain and spinal cord showed no histological defects.
- Hearing onset and OHC versus IHC involvement are not stated in the text I read. The summary's claims of "deaf by P12 to P16" and OHC stereocilia loss are unverified.

(d) SRRM4 and bronx waltzer
- SRRM4 is a splicing regulator expressed in neurons and hair cells, and it is required for exon 4 incorporation.
- Bronx waltzer (Srrm4bv/bv) appears only in the summary, not in the text I read.

(e) REST targets
- The paper uses 744 high-confidence REST target genes, identified by ENCODE ChIP-seq.
- Among 357 genes differentially expressed in the mutant utricle at E15.5, 64 are high-confidence REST targets.
- The mutant has abnormally high REST activity, so these targets are reduced, not derepressed.
- Reduced genes include 31 linked to hearing or balance disorders and 20 needed for hair cell development or function.
- Named examples (Rfx7 reduced, Srrm4 unchanged) come only from the summary.

(f) SAHA (vorinostat) rescue
- The paper states that hair cells and hearing were rescued by SAHA (vorinostat), an FDA-approved HDAC inhibitor.
- Doses and timing are summary-only and unverified: 100 mg/kg subcutaneously at P2, P4 and P5 for germline mice; 100 mg/kg with tamoxifen at P7 to P9, then 150 mg/kg/day from P10 to P15.
- The summary also reports FK228 (2 nM) and Merck60 (1.2 µM) rescued outer hair cells in organ culture. These are unverified.

(g) Frameshift exon
- The text I read does state that mouse exon 4 is "a 16-nt frameshift-causing exon". In humans, exon 4a is 50 nt with a stop codon, and exon 4b is a 4-nt frameshifting microexon.
- It also says all exon 4-containing REST transcripts encode inactive proteins lacking the repressor domain and three zinc fingers.

**2. Lodato et al. 2026 (EXT_ID:40605398)**
- Title: Novel Pathogenic Variant Confirms the Association of REST and Jones Syndrome.
- Journal and year: Clinical Genetics, 2026 (vol 109, issue 1, pp 199-203; epub 2025-07-02).
- DOI: 10.1111/cge.70017; PMID 40605398; PMCID PMC12674978.
- Abstract, paraphrased: Jones syndrome is an ultra-rare dominant condition with gingival fibromatosis and progressive sensorineural hearing loss. A previous Finnish family had a frameshift in REST's last exon. This Italian family has a 38-year-old proband and her mother with the condition. Exome sequencing found the heterozygous REST variant c.2645T>G (p.Leu882*) in exon 5, present in both affected members and absent in two unaffected siblings. The authors conclude that exon 5 REST variants cause Jones syndrome.

**3. Europe PMC title search (TITLE:REST with hearing, deafness, hair cell, gingival, cochlea*)**

The search returned 20 hits. Titles are shortened and the words "rest" in other senses are included. Format is PMID, title, year, journal.
1. No PMID (preprint PPR1338716), "Do Ocular and Facial Features Reflect Listening-Related Fatigue and Predict Rest Decisions in Adults With and Without Hearing Loss?", 2026, PsyArXiv preprint
2. 36710272, "The cause of Jones syndrome put to REST: a mutation in the REST gene causes gingival fibromatosis and hearing loss.", 2023, Eur J Hum Genet
3. 37427114, "Case Report: Two clinical cases of Wilms tumor comorbid to gingival fibromatosis in young children with constitutionally mutated REST.", 2023, Front Oncol
4. 35418568, "Downregulation of REST in the cochlea contributes to age-related hearing loss via the p53 apoptosis pathway.", 2022, Cell Death Dis
5. 33719663, "Novel REST Truncation Mutations Causing Hereditary Gingival Fibromatosis.", 2021, J Dent Res
6. 34828371, "A Monoallelic Variant in REST Is Associated with Non-Syndromic Autosomal Dominant Hearing Impairment in a South African Family.", 2021, Genes (Basel)
7. 29961578, "Defects in the Alternative Splicing-Dependent Regulation of REST Cause Deafness.", 2018, Cell
8. 28686854, "REST Final-Exon-Truncating Mutations Cause Hereditary Gingival Fibromatosis.", 2017, Am J Hum Genet
9. 20111761, "The effect of gender on tooth and gingival display in the anterior region at rest and during smiling.", 2009, Eur J Esthet Dent
10. 16731883, "Cortical activity at rest predicts cochlear implantation outcome.", 2007, Cereb Cortex
11. 19805418, "Does brain activity at rest reflect adaptive strategies? Evidence from speech processing after cochlear implantation.", 2010, Cereb Cortex
12. 3680782, "Effect of periodic rest on hearing loss and cochlear damage following exposure to noise.", 1987, J Acoust Soc Am
13. 12577736, "[Hearing loss due to leisure time noise is on the rise. The ear also needs a rest period].", 2002, MMW Fortschr Med
14. 7858664, "Hearing myself with others: sound levels in choral performance measured with separation of one's own voice from the rest of the choir.", 1994, J Voice
15. 1451578, "[Combined use of glucose and rest period between noise exposure to reduce noise-induced hearing loss].", 1992, Zhonghua Yu Fang Yi Xue Za Zhi
16. 5863242, "[The adaptation factor and auditory rest in the appearance of occupational deafness].", 1965, Otorinolaringologie
17. 5512934, "[Experimental hearing fatigue and its regression in relation to rest and noise].", 1970, Monatsschr Ohrenheilkd Laryngorhinol
18. 5095494, "Histocytochemical pattern of enzyme distribution in cochlea of the kangaroo rat (D. spectabilis) at rest and following auditory stimulation.", 1971, Acta Otolaryngol
19. 13535909, "[Distribution of nucleic acids in the hair cells of the organ of Corti in animals during relative rest and during sonic stimulation].", 1958, Biull Eksp Biol Med
20. 14383281, "[Hearing disorders and their compensation after 16-hour rest in workers of a railroad repair shop].", 1954, Med Pr

Only about 8 hits (items 2 to 8 and 4) concern REST in hearing or gingival disease. Most others match the English word "rest."

**4. Zhang et al. 2022 eLife (PMC9525063, PMID 36125121)**
- Journal: eLife, 2022 (vol 11, e76754). DOI 10.7554/eLife.76754.
- Mouse lines: Rest flox/flox mice (loxP sites flanking exon 2; citation Soldati et al. 2012) crossed with Atoh1-Cre (Matei et al. 2005; Yang et al. 2010). The text I read says Cre is expressed in hair cells, spiral ganglion neurons (SGNs), and some supporting cells. Het Rest+/cKO mice were tested as well. The Jackson stock number 011104 appears only in the summary.
- Hearing onset and progression: At 1 to 2 months, both het and homozygous cKO had raised ABR thresholds. At 1 and 3 months, thresholds were raised across frequencies. At 3 months, there were no ABRs at 24, 28, or 32 kHz. Wave I amplitude fell and latency rose, more so at 3 months. Hair cells and SGNs were normal at P1 to P14 and at 1 month, but degenerated by 3 months. DPOAE data appear only in the summary.
- Kv7.4 (KCNQ4) mechanism: Kcnq4 mRNA and protein were increased in the cochlea. Other tested channels (Nav, Kv1, Kv4.3, HCN1 to 2) were not significantly changed. Kv7.4 immunostaining was increased in hair cells and SGNs. The fraction of silent basal SGNs rose to 11.7% at P14, 35.3% at 1 month, and 32.8% at 3 months. XE991 at 3 µM blocked the Kv7 current in patch recordings. The summary adds that Kv7 current density and OHC currents were higher in cKO and that REST overexpression in CHO cells reduced Kv7.4; these are unverified.
- XE991 rescue: summary only. A single 0.25 mg/kg intraperitoneal dose in 1-month cKO mice improved ABR thresholds and wave I and II measures. A 0.5 mg/kg dose gave a weaker effect limited to 4 to 8 kHz. Fasudil (10 or 20 mg/kg intraperitoneal every 2 days for 28 days) raised ABR thresholds in wild-type mice. These doses are unverified.

**5. MedGen 854637 (https://www.ncbi.nlm.nih.gov/medgen/854637)**
- Title: Autosomal dominant nonsyndromic hearing loss 27 (DFNA27), MedGen UID 854637, Concept ID C3887929.
- Definition, from the verbatim page text (OMIM citation): "DFNA27 is characterized by postlingual progressive moderate to profound sensorineural hearing loss (Peters et al., 2008)."
- Clinical features listed: sensorineural hearing loss (HPO, C0018784, MedGen UID 9164), placed under the parent term "Congenital malformation of ear."
- Other links: gene REST (4q12), MONDO:0012902, OMIM 612431.
- The summary of the rest of the page says no description or clinical features exist. That conflicts with the verbatim text, which I rely on.

URLs read: https://pmc.ncbi.nlm.nih.gov/articles/PMC6370011/; https://pmc.ncbi.nlm.nih.gov/articles/PMC9525063/; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40605398%20AND%20SRC:MED&resultType=core&format=json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:REST%20AND%20(TITLE:hearing%20OR%20TITLE:deafness%20OR%20TITLE:%22hair%20cell%22%20OR%20TITLE:%22hair%20cells%22%20OR%20TITLE:gingival%20OR%20TITLE:cochlea*)&pageSize=40&format=json; https://www.ncbi.nlm.nih.gov/medgen/854637

I have enough sourced material and am writing the report now.

# Autosomal Dominant Nonsyndromic Hearing Loss 27 (DFNA27): Research Report

**How this was researched.** I read abstracts and metadata through the Europe PMC API, partial PMC full texts, MedGen, HGNC, and OLS4 for ontology terms, plus web search snippets. Direct PubMed pages were blocked by a cookie wall. Quotes are kept short (≤125 characters) because of source-access limits. Where only a paraphrase was available, I paraphrase. Sections with no retrievable data say so. Wherever a statement is labelled "inferred", it is my reasoning, not a published finding.

---

## 1. Disease Information

**Overview.** DFNA27 is a rare autosomal dominant, nonsyndromic, postlingual, progressive sensorineural hearing loss. It is caused by heterozygous variants in **REST** (RE1 silencing transcription factor; HGNC:9966 (REST), 4q12; NCBI Gene 5978; OMIM gene 600571; previous symbol "DFNA27", per HGNC REST record https://rest.genenames.org/fetch/symbol/REST).

- **Locus mapping:** the locus was mapped in the North American family LMG2 to 4q12-13.1 (maximum LOD 4.67; 5.7 cM / 8.85 Mb interval). Peters et al., *Clin Genet* 2008, PMID 18279434.
- **Causal variant:** a REST intronic variant that disrupts alternative splicing of exon 4 was identified a decade later. Nakano et al., *Cell* 2018, PMID 29961578.
- **MedGen/OMIM summary:** "DFNA27 is characterized by postlingual progressive moderate to profound sensorineural hearing loss (Peters et al., 2008)" (MedGen 854637, https://www.ncbi.nlm.nih.gov/medgen/854637).

**Identifiers**
- MONDO:0012902 (autosomal dominant nonsyndromic hearing loss 27). Its MONDO definition reads: "An autosomal dominant nonsyndromic deafness that has material basis in variation in the chromosome region 4q12-q13.1." The definition still describes the locus rather than the gene.
- MONDO cross-references: OMIM:612431, DOID:0110556, GARD:0018128, MedGen 854637, UMLS C3887929 (OLS4 MONDO record).
- Parent class: MONDO:0019587 (autosomal dominant nonsyndromic hearing loss).
- Orphanet: I found no DFNA27-specific ORPHA code. MedGen links the umbrella group "Rare autosomal dominant non-syndromic sensorineural deafness type DFNA", ORPHA:90635 (per MedGen, via search).
- ICD-10/ICD-11/MeSH: no DFNA27-specific codes were retrieved. Generic hereditary sensorineural hearing loss codes would apply. These were not verified in this session.
- LOVD lists the disease as "?Deafness, autosomal dominant 27", associated with one gene, REST (https://databases.lovd.nl/shared/diseases/06612). The "?" reflects OMIM's provisional status.

**Synonyms.** DFNA27; deafness, autosomal dominant 27; autosomal dominant nonsyndromic deafness 27; REST-related autosomal dominant nonsyndromic hearing loss.

**Source type.** All knowledge comes from family-level case reports: two families with nonsyndromic hearing loss, plus related REST families with syndromic features. Aggregated resources (OMIM, MedGen, MONDO) summarize these reports. No EHR or registry data exist.

---

## 2. Etiology

**Causal factors.** The cause is genetic: monoallelic germline REST variants.

1. **LMG2 family (USA).** An intronic C>G change sits in intron 3 of REST, 21 nt upstream of exon 4a/b (chr4:56,927,594, GRCh38; NC_000004.12:g.56927594C>G). It creates a new splice acceptor (an AC changed to AG downstream of a polypyrimidine tract). The variant co-segregated with hearing loss, was absent from gnomAD and from 400 control DNA samples (PMID 29961578, PMC6370011).
   - Abstract paraphrase: a REST variant that blocks the frameshifting splice event is associated with dominantly inherited deafness.
   - Nomenclature caveat: one secondary source gives "NM_005612.5 c.983-2247C>T". This conflicts with the C>G change in the primary paper, so the HGVS c. name should be checked before database entry.
2. **South African family.** A missense variant, NM_005612.5:c.1244G>C, p.(Cys415Ser), was found by exome sequencing in a non-consanguineous family with progressive ADNSHL. It co-segregated and was absent from databases, from 103 healthy South African controls, and from 52 South African probands with isolated hearing impairment. Manyisa et al., *Genes (Basel)* 2021, PMID 34828371.
   - ClinVar lists it as Pathogenic for DFNA27 with one submitter (RCV002248339.1, https://www.ncbi.nlm.nih.gov/clinvar/RCV002248339.1/).

**Risk factors.**
- **Genetic:** a heterozygous REST variant with a first-degree affected relative (50% transmission risk; standard AD inference).
- **Environmental:** none described.
- **Allelic disorders to consider:**
  - Truncating variants in REST's final exon (exon 5) cause hereditary gingival fibromatosis (PMID 28686854, *Am J Hum Genet* 2017; PMID 33719663, *J Dent Res* 2021).
  - They also cause Jones syndrome (gingival fibromatosis plus progressive SNHL): p.(Glu891Profs*6) in a Finnish family (PMID 36509837) and p.(Leu882*) in an Italian family (Lodato et al., *Clin Genet* 2026, PMID 40605398).
  - Constitutional REST variants have also been reported with Wilms tumor (PMID 37427114, *Front Oncol* 2023).
  - Commentary: heterozygous REST mutations are "now associated with four disorders: Wilms tumor, Jones syndrome, non-syndromic gingival fibromatosis, and non-syndromic hearing loss" (Nakano & Bánfi, *Eur J Hum Genet* 2023, PMID 36710272; paraphrased from article excerpt).

**Protective factors.** None identified.

**Gene–environment interactions.** None reported. Inferred: noise and ototoxic exposures could add to cochlear damage, but this is untested.

---

## 3. Phenotypes

| Phenotype | HPO term | Onset / severity / course | Frequency | Source |
|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Postlingual | 11/11 affected (LMG2) | PMID 18279434 |
| Bilateral | HP:0008619 (Bilateral sensorineural hearing impairment) | — | All affected (LMG2) | PMID 18279434 |
| Progressive | HP:0000408 (Progressive sensorineural hearing impairment) | Onset 7–28 years | All affected (both families) | PMID 18279434; 34828371 |
| Postlingual | HP:0008596 (Postlingual sensorineural hearing impairment) | Childhood to young adult | All | MedGen 854637 |
| Moderate to profound under age 40 | HP:0012713 (Moderate hearing impairment), HP:0011476 (Profound sensorineural hearing impairment) | — | Affected members <40 years (LMG2) | PMID 18279434 |
| Severe to profound in older members | HP:0008625 (Severe sensorineural hearing impairment), HP:0011476 (Profound sensorineural hearing impairment) | Later adulthood | Affected members >40 years | PMID 18279434 |
| Age of onset | HP:0003621 (Juvenile onset) (approximation; range 7–28 years) | — | — | PMID 18279434 |
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | — | — | PMID 18279434 |

**Audiogram shape.** Nakano & Bánfi (PMID 36710272) contrast Jones syndrome, where loss is high-frequency predominant, with DFNA27, where it is roughly uniform across frequencies (paraphrased from article excerpt: "in contrast to that of DFNA27 patients, the extent of this hearing loss is not uniform across audible frequencies").
- For exon-5 truncation carriers (Jones syndrome), use HP:0005101 (High-frequency hearing impairment) together with HP:0000169 (Gingival fibromatosis). These are not DFNA27 features.

**Vestibular features.** No vestibular symptoms are reported in humans. Heterozygous Rest ΔEx4 mice do have balance defects (see §15).

**Quality of life.** No disease-specific QoL data exist. Expect the general impact of progressive postlingual hearing loss: communication, education, employment, and social isolation. This is not quantified for DFNA27.

---

## 4. Genetic / Molecular Information

**Causal gene.** REST, HGNC:9966 (REST); 4q12; NCBI Gene 5978; OMIM 600571; MANE transcript NM_005612.5.
- REST is a zinc-finger repressor. It binds RE1/NRSE elements and recruits corepressors including HDAC complexes (GO:0000118 (histone deacetylase complex)) to silence neuronal genes, and it localizes to GO:0005634 (nucleus).

**Variant table**

| Variant | Type | Classification | Population frequency | Origin | Functional effect | PMID |
|---|---|---|---|---|---|---|
| g.56927594C>G (GRCh38), intron 3, −21 nt from exon 4 | Intronic, creates a splice acceptor | Reported as causal; no ClinVar entry retrieved | Absent from gnomAD and 400 controls | Germline | Blocks SRRM4-dependent inactivation of REST; hypermorphic in hair cells | 29961578 |
| c.1244G>C p.(Cys415Ser) | Missense (zinc-finger region, conserved Cys) | ClinVar: Pathogenic (one submitter) | Absent from databases and 155 SA controls/probands | Germline | Cytoplasmic mislocalization; impaired repression of AF1q target in HEK-293 cells | 34828371 |

Related allelic exon-5 truncations (Jones syndrome, gingival fibromatosis; not DFNA27):
- p.(Glu891Profs*6) (PMID 36509837)
- p.(Leu882*) (PMID 40605398)

**Functional consequence of the splice variant** (PMID 29961578):
- Normally, the hair-cell/neuronal splicing factor SRRM4 drives inclusion of REST exon 4. In humans this is a 50-nt exon 4a with a stop codon, or a 4-nt frameshifting microexon 4b; in mouse it is "a 16-nt frameshift-causing exon". Inclusion yields truncated proteins lacking the repressor domain and three zinc fingers, which inactivates REST.
- With the variant, minigene assays in HEK293 produce exon 4aM and a new 24-nt in-frame exon 4bM (8 amino acids). REST4bM stays an active repressor in Neuro2a luciferase assays, so REST cannot be switched off in hair cells.
- In blood RNA from two carriers, which lack SRRM4, a longer product carrying an in-frame stop is seen. The authors infer truncation of REST in non-neural tissue.
- Net effect: the commentary describes the DFNA27 variant as "a gain-of-function mutation in HCs, and perhaps also in maturing neurons, but a loss-of-function mutation in most other cell types" (PMID 36710272).
- The p.Cys415Ser mechanism looks more like loss of function or mislocalization (PMID 34828371). It is unresolved how this fits the hair-cell gain-of-function model.

**Modifier genes.** None identified in humans.
- SRRM3 regulates many of the same exons as SRRM4 and is expressed in outer hair cells independently of SRRM4 (PMID 33087486). It is a candidate modifier, but this is inferred.

**Epigenetics.** No disease-specific methylation data. Mechanistically, REST acts through chromatin repression (HDAC recruitment), which is why HDAC inhibition rescues the mouse model (PMID 29961578).

**Chromosomal abnormalities.** None reported for DFNA27.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious causes are known. This is a monogenic disorder.

As general hearing-conservation advice (not DFNA27-specific evidence), noise protection and avoiding ototoxic drugs are reasonable.

One related point: REST downregulation in the cochlea is reported to contribute to age-related hearing loss through the p53 apoptosis pathway (*Cell Death Dis* 2022, PMID 35418568). This suggests REST dosage is relevant to cochlear aging, but it is not DFNA27-specific.

---

## 6. Mechanism / Pathophysiology

**Causal chain (splice-site allele, LMG2):**
1. A heterozygous intron-3 C>G variant creates a new 3′ splice acceptor 21 nt upstream of REST exon 4 (demonstrated, PMID 29961578).
2. This changes SRRM4-dependent alternative splicing in hair cells. Instead of the inactivating exon 4a/4b inclusion, an in-frame 24-nt exon 4bM is produced (minigene evidence, in vitro).
3. The result is persistent full-length, repression-competent REST (REST4bM) in hair cells that should normally have switched REST off (in vitro luciferase assays; the in vivo human hair-cell data are inferred).
4. Excess REST activity represses its RE1 target genes. In mouse ΔEx4 utricle at E15.5, 64 of 357 differentially expressed genes were high-confidence REST targets. The targets were reduced, including 31 hearing/balance genes and 20 genes needed for hair-cell development or function (mouse, demonstrated).
5. Loss of these hair-cell programs causes hair-cell degeneration. In Rest ΔEx4 mice, hair cells are present at E16–17 and degenerated by P12. Adult-induced deletion also causes partial hair-cell loss (mouse).
6. Hair-cell loss causes elevated ABR thresholds, i.e. sensorineural deafness. In humans it presents as progressive postlingual SNHL (the human course is inferred to be slower than in the mouse).
   - Branch A, non-neural tissues: the variant may truncate REST (loss of function) without a clinical phenotype in DFNA27 (blood RNA evidence; clinical significance unknown).
   - Branch B, spiral ganglion neurons: REST deficiency (Rest cKO with Atoh1-Cre) leads to KCNQ4/Kv7.4 upregulation, reduced SGN excitability (more silent neurons), and then hair-cell/SGN degeneration and progressive hearing loss (mouse, Zhang et al. *eLife* 2022, PMID 36125121). This shows that both too much and too little REST damage hearing (a dosage-sensitivity inference).
   - Branch C, p.Cys415Ser: the protein mislocalizes to the cytoplasm and represses AF1q less well (in vitro, PMID 34828371). How this leads to cochlear dysfunction is unknown.

**Pathways and processes (GO):**
- GO:0000122 (negative regulation of transcription by RNA polymerase II)
- GO:0000380 (alternative mRNA splicing, via spliceosome)
- GO:0000398 (mRNA splicing, via spliceosome)
- GO:0042491 (inner ear auditory receptor cell differentiation)
- GO:0007605 (sensory perception of sound)

**Cell types (CL):**
- CL:4023120 (cochlea auditory hair cell)
- CL:0000601 (cochlear outer hair cell)
- CL:0000589 (cochlear inner hair cell)
- CL:0011113 (spiral ganglion neuron)
- CL:4023115 (type 1 spiral ganglion neuron)

**Not studied for DFNA27:** immune, metabolic, proteomic, metabolomic, single-cell, and spatial data. Mouse utricle transcriptomics exist (PMID 29961578).

---

## 7. Anatomical Structures Affected

- **Organ:** cochlea, UBERON:0001844 (cochlea). The vestibular end-organs are affected in mice but not reported in humans.
- **Tissue:** UBERON:0002227 (spiral organ of cochlea) and UBERON:0000395 (cochlear ganglion).
- **Body system:** auditory (sensory nervous system). REST is expressed broadly, but in DFNA27 no other organ is involved.
- **Cells:** hair cells and spiral ganglion neurons (CL terms in §6).
- **Subcellular:** nucleus, GO:0005634 (nucleus). REST p.C415S is mislocalized to the cytoplasm (PMID 34828371).
- **Laterality:** bilateral (PMID 18279434).

---

## 8. Temporal Development

- **Onset:** 7–28 years in LMG2; insidious and postlingual (PMID 18279434).
- **Progression:** chronic and lifelong. Loss is moderate to profound before age 40 and severe to profound after (PMID 18279434). The South African family is also described as progressive (PMID 34828371).
- No formal staging, remission, or natural-history cohort exists.
- **Critical window (inferred):** mouse rescue with SAHA worked when given perinatally, and partial hair-cell loss followed adult exon-4 deletion (PMID 29961578). In humans, the window before hair-cell loss would be the intervention period. This is hypothetical.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance)).
- **Penetrance:** appears complete in adults in LMG2 (all 11 affected members had hearing loss, onset by 28 years). Generation IV lacked hearing data (PMID 29961578), so it may be age-dependent in young carriers.
- **Expressivity:** severity varies with age.
- **Not reported:** anticipation, mosaicism, founder effects.
- **Prevalence:** unknown, ultra-rare. Two families have been reported worldwide: one North American (LMG2) and one South African (PMIDs 29961578, 34828371).
- **Sex ratio:** no sex bias described.
- **Allelic note:** DFNB55 (4q12-q13.2, Pakistani consanguineous family) overlaps the DFNA27 interval, and Peters et al. suggested the two might be allelic (PMID 16098016; PMID 18279434). This is unconfirmed.

---

## 10. Diagnostics

**Clinical and functional tests.** Pure-tone audiometry, speech audiometry, ABR, and OAE to document bilateral, progressive SNHL. Vestibular testing is reasonable given the mouse balance phenotype, though no human data exist. Imaging is usually used to exclude structural causes; no DFNA27 imaging findings have been reported.

**No biomarkers, biopsy findings, or lab abnormalities.** One research-only option: RNA from blood can show the aberrant REST splice product in carriers of the LMG2 variant (PMID 29961578).

**Genetic testing**
- **Multigene hearing-loss panel or exome.** Manyisa et al. recommend adding REST to diagnostic hearing-loss panels (PMID 34828371).
- **Deep-intronic coverage needed.** The LMG2 variant is deep in intron 3 (−21 nt from exon 4a/b, which is a microexon region often missed). Exome or panel designs need intronic coverage around exon 4. **Genome sequencing plus RNA analysis** is better suited.
- **No role** for CMA, karyotype, FISH, mtDNA testing, or repeat-expansion testing.

**Differential diagnosis**
- Other ADNSHL loci (e.g., KCNQ4/DFNA2, WFS1, TECTA, MYO7A, GJB2 dominant alleles). Distinguishing them requires genotyping.
- Jones syndrome and REST-related gingival fibromatosis: check the gums. Truncations in REST exon 5 point to these (PMIDs 36509837, 40605398). Rahikkala et al. recommend oral and hearing examination for REST-truncation carriers (per PMID 36710272).
- Noise-induced and age-related hearing loss.

**Screening.** Cascade testing of relatives once a familial variant is known. Newborn hearing screening is unlikely to detect DFNA27 because onset is postlingual (inferred).

---

## 11. Outcome / Prognosis

- **Survival:** no effect on survival or mortality reported.
- **Morbidity:** progressive hearing disability reaching severe to profound loss in adulthood (PMID 18279434).
- **Recovery:** no spontaneous recovery.
- **Prognostic factors:** age.
- No QoL instruments or prognostic biomarkers have been studied.
- **Allelic cancer caveat:** REST germline variants are linked to Wilms tumor (PMIDs 37427114, 36710272). No tumors have been reported with the DFNA27 alleles.

---

## 12. Treatment

**Standard care (supportive).** No disease-specific human trials exist.
- Hearing aids: NCIT:C183182 (Hearing Aid).
- Cochlear implantation for severe to profound loss: NCIT:C157820 (Cochlear Implant).
- Audiologic rehabilitation and genetic counseling: NCIT:C15240 (Genetic Counseling).
- No cochlear-implant outcome data are specific to DFNA27. Inferred: with a hair-cell-centered lesion, implant outcomes may be favorable, but the SGN involvement seen in Rest cKO mice adds uncertainty.

**Experimental (preclinical only)**
- **HDAC inhibition, vorinostat/SAHA** (CHEBI:45716 (vorinostat); NCIT:C1796 (Vorinostat)). In Rest ΔEx4 mice, "hair cells and hearing were rescued" by SAHA, an FDA-approved HDAC inhibitor (PMID 29961578; NIDCD press release: https://www.nidcd.nih.gov/news/2018/novel-drug-therapy-partially-restores-hearing-in-mice).
  - The NIDCD reported only partial restoration, mostly at lower frequencies.
  - The doses I found (≈100 mg/kg s.c. perinatally) come from a summary and are unverified.
- **Dominant-negative REST fragment.** Transgenic expression gave long-term rescue of hearing, balance, and hair cells in Srrm4 bv/bv mice, which cannot inactivate REST. The authors concluded that REST inactivation is SRRM4's essential role in the ear (Nakano et al., *Life Sci Alliance* 2020, PMID 33087486).
  - This supports REST-inhibition approaches (gene therapy or ASOs that restore exon-4 inclusion). Those approaches are inferred and untested.
- **Kv7 inhibition, XE991** (CHEBI:35046 (XE991)). It rescued auditory function in Rest-deficient (cKO) mice. The Kv7.4 activator fasudil (CHEBI:43871 (fasudil)) caused hearing loss in wild-type mice (PMID 36125121).
  - **Caution:** this model is REST *loss*, the opposite of the hair-cell gain-of-function in DFNA27. It is not directly applicable.

**Clinical trials, pharmacogenomics.** No ClinicalTrials.gov entries for DFNA27 were found in this session. No pharmacogenomic data exist.

---

## 13. Prevention

- **Primary prevention:** none apart from reproductive options.
- **Genetic counseling:** 50% recurrence risk per pregnancy for children of carriers. Prenatal or preimplantation testing is possible once the familial variant is known.
- **Secondary prevention:** regular audiologic monitoring of at-risk relatives starting in childhood (onset can be as early as 7 years). Early amplification supports language and education.
- **Tertiary prevention:** avoid noise and ototoxic drugs (general advice); timely referral for cochlear implantation.
- **Allelic counseling:** carriers of REST truncations may warrant oral and hearing examinations (PMID 36710272). Whether Wilms tumor surveillance is needed is unclear for DFNA27 alleles.
- No vaccines or prophylaxis apply.

---

## 14. Other Species / Natural Disease

- No naturally occurring REST-related deafness in animals was found. I did not complete an OMIA search.
- **Orthologs:** mouse Rest (NCBITaxon:10090 (Mus musculus)). The mouse NCBI Gene ID was not retrieved.
- **Conservation:** the exon-4 frameshift switch is conserved. Mouse has a 16-nt frameshift exon, while human has exon 4a (50 nt, stop codon) and the 4-nt microexon 4b (PMID 29961578).
- No zoonotic relevance.

---

## 15. Model Organisms

| Model | Genetics | Phenotype | Recapitulation | PMID |
|---|---|---|---|---|
| Rest ΔEx4 (germline, β-actin-Cre) | Heterozygous exon-4 deletion, cannot inactivate REST | Deaf, balance defects; hair cells degenerate between E16–17 and P12; elevated click-ABR at P28; brain and spinal cord normal | Models the hair-cell gain of function; much earlier and more severe than human postlingual loss | 29961578 |
| Rest ΔEx4, tamoxifen-inducible (P40–47) and Gfi1-Cre (hair-cell specific) | Conditional | ABR loss 1 month after deletion, partial hair-cell loss; hair-cell autonomous | Supports continued need for REST inactivation in mature hair cells | 29961578 |
| Srrm4 bv/bv (bronx waltzer) | Loss of splicing factor | Deafness and imbalance; rescued by dominant-negative REST | Shows that the SRRM4 → REST switch is the key node | 33087486 |
| Rest flox (exon 2) × Atoh1-Cre (cKO) | REST loss in hair cells and SGNs | Raised ABR thresholds at 1–2 months; no ABR at 24–32 kHz by 3 months; hair-cell and SGN loss by 3 months; Kv7.4 upregulation; XE991 rescue | Models REST *deficiency* (relevant to loss-of-function alleles such as p.C415S?); progressive like human disease | 36125121 |

- **Limitations of the models:** mouse ΔEx4 removes the exon rather than reproducing the human splice-acceptor allele. No knock-in of the human variant, iPSC model, or organoid model has been reported.
- **Resources:** MGI and IMSR are relevant model databases. Specific MGI allele IDs were not retrieved.

---

## Key Evidence Summary (PMIDs)

- **18279434**: Peters 2008, *Clin Genet*. Locus mapping in LMG2 (LOD 4.67, 4q12-13.1, onset 7–28 years). Human.
- **29961578**: Nakano 2018, *Cell*. REST exon-4 splicing, the human splice variant, mouse ΔEx4, SAHA rescue. Human, mouse, and in vitro.
- **33087486**: Nakano 2020, *Life Sci Alliance*. Dominant-negative REST rescues Srrm4 mutants. Mouse.
- **34828371**: Manyisa 2021, *Genes*. p.Cys415Ser in a South African family. Human and in vitro.
- **36125121**: Zhang 2022, *eLife*. Rest cKO, Kv7.4, XE991. Mouse.
- **36509837** (Rahikkala 2023, *EJHG*) and **40605398** (Lodato 2026, *Clin Genet*): Jones syndrome, exon-5 REST truncations. Human, allelic.
- **36710272**: Nakano & Bánfi 2023, *EJHG*. Commentary on cell-type-specific gain versus loss of function.
- **28686854**, **33719663**, **37427114**: REST gingival fibromatosis and Wilms tumor. Allelic.

**Gaps:**
- There is no DFNA27-specific Orphanet, ICD, or MeSH code.
- ClinVar status for the LMG2 splice variant is unconfirmed, and its HGVS name differs between sources (C>G in the primary paper versus "c.983-2247C>T" in a secondary source).
- The full abstracts could not be quoted verbatim.
- There are no human prevalence, natural-history, or treatment data.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 27 |
| On topic | 25 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.7554/eLife.76754&resultType=core&format=json` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41431-023-01292-1&resultType=core&format=json` (2 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:36710272`: "now associated with four disorders: Wilms tumor, Jones syndrome, non-syndromic gingival fibromatosis, and non-syndromic hearing loss"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:36710272`: "a gain-of-function mutation in HCs, and perhaps also in maturing neurons, but a loss-of-function mutation in most other cell types"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 12 |
| Terms whose name was checked | 33 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:29961578` (2 mentions)
- `EXT_ID:18279434` (2 mentions)
- `EXT_ID:34828371` (2 mentions)
- `EXT_ID:36509837` (2 mentions)
- `EXT_ID:33087486` (2 mentions)
- `DOID:0110556` (2 mentions)
- `GARD:0018128` (2 mentions)
- `MEDGEN:854637` (1 mention)
- `OMIM:612431` (2 mentions)
- `UMLS:C3887929` (1 mention)
- `EXT_ID:40605398` (3 mentions)
- `ORPHA:90635` (1 mention)

41 of 54 terms resolved to a current term; the rest could not be looked up either way.