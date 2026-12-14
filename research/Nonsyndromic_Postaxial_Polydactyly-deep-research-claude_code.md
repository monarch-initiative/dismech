---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T14:37:41.798733'
end_time: '2026-12-08T14:41:24.424413'
duration_seconds: 222.63
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Postaxial Polydactyly
  mondo_id: MONDO:0020927
  category: Mendelian
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: isolated postaxial polydactyly; non-syndromic postaxial polydactyly; ulnar
    polydactyly; PAP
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
  web_search_requests: 29
  num_turns: 34
  total_cost_usd: 1.4965403299999998
  session_id: a079e1bf-00bd-44d5-aae3-519f0a4b1b44
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 35
  assistant_text_blocks: 3
citation_count: 49
reference_validation:
  total_references: 31
  verified: 15
  not_found: 3
  unverifiable: 13
  confabulation_rate: 0.167
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:36071556
  - PMID:22465667
  quotes_not_checkable: 2
  relevance_assessed: 15
  on_topic: 10
  unresolved_references:
  - DOI:10.1038/ng1197-269
  - DOI:10.1515/jpm-2025-0352
  - DOI:10.7556/jaoa.2017.138
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 17
  verified: 14
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 12
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0032603
    reported_labels:
    - child term, per hierarchy listing
    ontology_label: polydactyly, postaxial, type A9
  not_configured: 3
  not_configured_terms:
  - ORPHA:93334
  - ORPHA:93335
  - ORPHA:2916
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Postaxial Polydactyly
- **MONDO ID:** MONDO:0020927 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** isolated postaxial polydactyly; non-syndromic postaxial polydactyly; ulnar polydactyly; PAP
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Postaxial Polydactyly** covering all of the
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

Page fetches are blocked by the proxy, so I'm continuing with web searches only.

Searches are nearly done; doing one last batch on mouse models and prenatal detection, then writing the report.

# Research report: Nonsyndromic (isolated) postaxial polydactyly (MONDO:0020927)

**How I read the request.** MONDO:0020927 (postaxial polydactyly) is an umbrella term. MedGen groups it with the OMIM phenotypic series that starts at #174200 ([MedGen 67394](https://ncbi.nlm.nih.gov/medgen/67394); [SAIL concept library node](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0020927/)). The template gives no causal gene, so this report covers the whole group of nonsyndromic postaxial polydactyly (PAP) conditions.

**Causal genes.** The main and first-identified gene is **GLI3**, which causes PAP type A1 (OMIM #174200) and PAP type B. Other genes are reported for further PAP type A (PAPA) loci:

- **ZNF141** (PAPA6)
- **IQCE** (PAPA7)
- **GLI1** (PAPA8)
- **FAM92A/CIBAR1** (PAPA9)
- **KIAA0825** (PAPA10)
- **DACH1**
- **EFCAB7**

**Limits of this report.** In this session I could not open PubMed, OLS, KEGG, Orphanet, MedGen or PMC pages directly; the fetch proxy blocked them. Every statement below comes from web-search result abstracts and snippets. Where a PMID came only from a database link and not a confirmed record, I flag it as "(PMID inferred from index link)". Ontology identifiers I could not retrieve (HGNC, GO, CL, NCIT, CHEBI, NCBITaxon) are left out and only the concept is named.

---

## 1. Disease information

**Overview.** Postaxial polydactyly means one or more extra digits on the ulnar side of the hand or the fibular side of the foot. Polydactyly in general is "the most frequent of congenital hand and foot deformities" ([MedGen 67394](https://ncbi.nlm.nih.gov/medgen/67394)). The standard split into two types is:

- **Type A:** "a well-formed extra digit articulates with the fifth or a sixth metacarpal."
- **Type B:** "a rudimentary, poorly developed extra digit is present."

Both definitions are from the same MeSH and MedGen descriptors ([MeSH C562429](https://meshb.nlm.nih.gov/record/ui?ui=C562429); [MedGen](https://ncbi.nlm.nih.gov/medgen/67394)). MeSH also notes that both types "occur at significantly higher frequency in African and African-American populations" ([MeSH C562429](https://meshb.nlm.nih.gov/record/ui?ui=C562429)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO (umbrella) | MONDO:0020927 (postaxial polydactyly) | [MedGen 67394](https://ncbi.nlm.nih.gov/medgen/67394) |
| MONDO (type A) | MONDO:0019673 (postaxial polydactyly type A) | [MedGen C3887487](https://ncbi.nlm.nih.gov/medgen/C3887487) |
| MONDO (type A9) | MONDO:0032603 (child term, per hierarchy listing) | [MedGen search](https://ncbi.nlm.nih.gov/medgen/67394) |
| OMIM | #174200 (PAPA1, GLI3); 602085 (PAPA2, 13q21); 607324 (PAPA3, 19p13); 608562 (PAPA4, 7q21–q22); 263450 (PAPA5, 13q13); 615226 (PAPA6, ZNF141); 617642 (PAPA7, IQCE); 618123 (PAPA8, GLI1); 618219 (PAPA9, CIBAR1/FAM92A); 618498 (PAPA10, KIAA0825) | [MedGen C4748277](https://ncbi.nlm.nih.gov/medgen/C4748277?cmd=HTOn); [OMIM 174200 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/174200) |
| Orphanet | ORPHA:93334 (PAP type A); ORPHA:93335 (PAP type B) | [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/16817.json); [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7292) |
| ICD-10 | Q69.0 (accessory fingers), within Q69 "Polydactyly" | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/7292); [gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/q69) |
| MeSH | C562429 (supplementary concept) | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=C562429) |
| KEGG | H01852 | [KEGG](https://www.kegg.jp/entry/H01852) |

Caveats on these identifiers:
- Sources disagree on the PAPA9 label for OMIM 618219: one MedGen record calls it PAPA6.
- The type-B MONDO ID could not be confirmed.
- I could not retrieve an ICD-11 code.

**Synonyms:** isolated or non-syndromic postaxial polydactyly; ulnar polydactyly (hand); fibular polydactyly (foot); postaxial hexadactyly; PAP, PAPA, PAPB ([PhenoDis HPO mirror](https://iegext02.helmholtz-munich.de/phenodis/symptom/show/9623)).

**Data provenance:** The information comes from aggregated disease-level resources (OMIM, Orphanet, MedGen, HPO), from case and family reports, and from birth-defect registries such as RYVEMCE in Mexico. It does not come from EHR data.

---

## 2. Etiology

**Causal factors.** The condition is mainly genetic, with marked genetic heterogeneity. A 2022 review lists seven genes for non-syndromic PAP: "ZNF141, GLI3, IQCE, GLI1, FAM92A1, KIAA0825, DACH1" (PMID 36071556; [PubMed](https://pubmed.ncbi.nlm.nih.gov/36071556/)). EFCAB7 was added in 2023 ([PMC10620185](https://pmc.ncbi.nlm.nih.gov/articles/PMC10620185)). A 2023 paper states that "twelve nonsyndromic polydactyly genes have been identified" ([PMC10137575](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10137575/)). Most of these genes act through Hedgehog (Hh) signalling at the primary cilium (see Section 6).

**Genetic risk factors**
- **GLI3:** heterozygous truncating variants at the C-terminal end; autosomal dominant (AD) inheritance.
- **GLI1:** heterozygous variants with reduced penetrance, or biallelic variants.
- **Biallelic loss-of-function variants:** in ZNF141, IQCE, FAM92A, KIAA0825, DACH1 and EFCAB7. These cause autosomal recessive (AR) disease, mostly reported in consanguineous Pakistani families.
- **Family history:** In a US newborn screen, "Eighteen infants (86 per cent) had a family history of the anomaly" (Watson & Hennrikus 1997, PMID 9010187; [Orthobullets](https://orthobullets.com/evidence/9010187)).
- **Ancestry:** Type B occurred in "one in 143 live births of black infants and one in 1339 live births of white infants" (PMID 9010187).

**Non-genetic associations.** In the Mexican RYVEMCE case-control study, "Prematurity and forceps use were significantly more frequent in cases than controls." Males were affected more often than females (6.35 vs 5.45 per 10,000). An "evident decreasing time-trend prevalence" was also seen (Ortiz-Cruz et al. 2019, PMID 31091006; [QxMD](https://read.qxmd.com/read/31091006/isolated-postaxial-polydactyly-epidemiologic-characteristics-from-a-multicenter-birth-defects-study)). Prematurity and forceps use are associations, not established causes.

**Protective factors:** none reported in the sources retrieved.

**Gene–environment interactions:** none documented in the sources retrieved. The authors attribute the differences in prevalence between populations to "genetic-ethnic background" (PMID 31091006).

---

## 3. Phenotypes

| Phenotype | HPO | Type | Onset | Severity / course | Frequency |
|---|---|---|---|---|---|
| Postaxial polydactyly | HP:0100259 (Postaxial polydactyly) | physical malformation | congenital | mild; stable | 100% (defining) |
| Postaxial hand polydactyly | HP:0001162 (Postaxial hand polydactyly) | physical | congenital | stable | Hands affected more than feet (PMID 31091006) |
| Postaxial foot polydactyly | HP:0001830 (Postaxial foot polydactyly) | physical | congenital | stable | Less common than hand; IQCE-PAPA7 family limited to the lower limb (PMID 28488682) |
| Type B (rudimentary, pedunculated digit) | sits under HP:0001162; no separate term retrieved | physical | congenital | mild | 74.5% of Mexican isolated PAP cases were type B (PMID 31091006) |
| Type A (fully formed digit articulating with metacarpal) | sits under HP:0100259 | physical | congenital | moderate (needs formal surgery) | 25.5% in Mexico; the ratio is reversed in Mayan people (about 75% type A) (PMID 31091006) |
| Bilateral involvement | — | — | — | — | 76% of type B newborns (PMID 9010187) |

The parent terms are HP:0010442 (Polydactyly), HP:0001161 (Hand polydactyly) and HP:0001829 (Foot polydactyly) ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/symptom/show/929)). Ortiz-Cruz et al. also found the left side affected more often than the right.

**Quality of life.** Effects are mainly cosmetic, with possible residual lumps or scar sensitivity after treatment. In a 2024 survey of 158 respondents, raised or sensitive scars were reported by 51.5% after ligation versus 35.4% after surgery ([DOAJ / PRS Global Open 2024](https://doaj.org/article/3222a0f3841a473abdfff8b90ec778f6); PMID 38751604, inferred from index link). No EQ-5D or SF-36 data were found.

---

## 4. Genetic and molecular information

| Gene | Locus / OMIM | Inheritance | Key variants and evidence |
|---|---|---|---|
| **GLI3** | 7p14; PAPA1 #174200, also PAPB | AD | First reported in 1997: Radhakrishna et al., "Mutation in GLI3 in postaxial polydactyly type A", *Nat Genet* 17:269–271, doi:10.1038/ng1197-269 ([Nature](https://www.nature.com/articles/ng1197-269.pdf)). Genotype–phenotype: "in isolated postaxial polydactyly cases truncating variants at the C-terminal side of the gene are observed." Truncations in the activator domain predict posterior anomalies (hand OR 12.7; foot OR 33.9) ([PMC8142428](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8142428/)). Also reported: a loss-of-function variant in the transcriptional activator 2 domain ([PMC6625144](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6625144/)). |
| **ZNF141** | 4p16.3; PAPA6 615226 | AR | c.1420C>T, p.Thr474Ile, found by exome sequencing in a consanguineous Pakistani family (Kalsoom et al. 2013, PMID 23160277; [NCBI](https://ncbi.nlm.nih.gov/pubmed/23160277/)) |
| **IQCE** | PAPA7 617642 | AR | Homozygous splice-acceptor variant c.395-1G>A that "segregated completely" with PAPA limited to the lower limb (Umair et al. 2017, PMID 28488682; [PMC5567151](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567151)). Confirmed in three more families, with a zebrafish ciliary phenotype (Estrada-Cuzcano et al. 2020, PMID 31549751; [ZFIN](https://zfin.org/ZDB-PUB-190925-14)) |
| **GLI1** | 12q13; PAPA8 618123 | AR and AD (reduced penetrance) | Biallelic truncating variants cause a spectrum "from isolated postaxial polydactyly to an EvC-like condition" (Palencia-Campos et al. 2017, *Hum Mol Genet* 26:4556; PMID 28973407, inferred from index link). In 95 probands with nonsyndromic PAP, 11.57% carried heterozygous pathogenic variants, "consistent with dominant inheritance with incomplete penetrance" (PMID 31549748; [PubMed](https://pubmed.ncbi.nlm.nih.gov/31549748/)) |
| **FAM92A (CIBAR1)** | 8q21.13–q24.12; PAPA9 618219 | AR | c.478C>T, p.Arg160*. Causes loss of the FAM92A/Chibby1 complex "crucial for ciliogenesis." Fam92a−/− mice "exhibit distinct bone and digit abnormalities" (Schrauwen et al. 2019, *J Bone Miner Res* 34:375; PMID 30395363; [PubMed](https://www.pubmed.gov/30395363/)) |
| **KIAA0825 (C5orf36)** | 5q15; PAPA10 618498 | AR | c.591dupA, p.(Q198Tfs*21) and c.2173A>T, p.(K725*) in two Pakistani families (Ullah et al. 2019, PMID 30982135; [PMC6724712](https://pmc.ncbi.nlm.nih.gov/articles/PMC6724712)). Later missense and PAP type B variants reported ([PMC12469399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12469399/)) |
| **DACH1** | 13q21–q22 | AR | c.563G>A, p.Cys188Tyr (NM_080760.5). siRNA knockdown showed "a key role of DACH1 in ciliogenesis" (*Genomics* 2021; PMID 34022343, inferred from index link) |
| **EFCAB7** | — | AR | Frameshifts c.830delG (three families) and c.1350_1351delGA, both homozygous. Knockdown reduced induction of the Hh target Gli1 (*Eur J Hum Genet* 2023; [PMC10620185](https://pmc.ncbi.nlm.nih.gov/articles/PMC10620185)) |
| Unmapped-gene loci | PAPA2 (13q21), PAPA3 (19p13), PAPA4 (7q21–q22), PAPA5 (13q13) | AD / AR | Linkage only ([MedGen](https://ncbi.nlm.nih.gov/medgen/C4748277?cmd=HTOn)) |

**Variant properties**
- **Origin:** all reported variants are germline. ACMG classifications and gnomAD allele frequencies could not be retrieved.
- **Variant types:** truncating variants (nonsense, frameshift, splice) dominate. The ZNF141 and DACH1 variants are missense.
- **Functional effect:** loss of function in all genes. For GLI3, C-terminal truncation removes the activator domain while sparing the repressor.

**Modifier genes:** Hoxd genes. In mice, deleting the three most 5′ Hoxd genes on a Gli3-null background gave the most severe polydactyly reported (PMID 17714700; [PubMed](https://pubmed.ncbi.nlm.nih.gov/17714700/)). No human modifiers were found.

**Epigenetics and chromosomal abnormalities:** none reported for the nonsyndromic form.

---

## 5. Environmental information

No toxin, lifestyle or infectious cause has been established. The only environmental-type signals are the perinatal associations (prematurity, forceps use) and the declining time trend reported in the Mexican registry (PMID 31091006). No infectious agents are involved.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A germline loss-of-function variant arises in a gene for Hh/GLI signalling or for primary-cilium components. Examples: a GLI3 C-terminal truncation; biallelic IQCE, EFCAB7, FAM92A, KIAA0825 or DACH1 null alleles.
2. **Branch A (GLI3 and GLI1 transcription factors):** loss of the GLI3 activator domain or GLI1 function leads to an imbalance between GLI activator and repressor output in posterior limb-bud mesenchyme (the activator-domain truncations are linked to posterior phenotypes, [PMC8142428](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8142428/)). The exact posterior mechanism is inferred, not demonstrated.
3. **Branch B (ciliary base complex):** IQCE and EFCAB7 normally "anchor the EVC-EVC2 complex at the base of primary cilia." Without them, EVC and EVC2 spread through the ciliary membrane, and Smoothened (SMO) reaches the cilium but "fails to activate GLI2" (Pusapati et al. 2014; [CDC stacks](https://stacks.cdc.gov/view/cdc/29962)). Patient fibroblasts with IQCE variants show altered Hh signalling (PMID 31549751). Loss of FAM92A, DACH1 or KIAA0825 leads to defective ciliogenesis or cilia function, which disturbs Hh transduction. For KIAA0825 this step is inferred.
4. The limb bud's Hh response is altered. Normally Shh from the zone of polarizing activity limits GLI3 repressor formation and so constrains digit number. Shh−/−;Gli3−/− limbs are polydactylous (Litingtung et al. 2002, [Nature](https://www.nature.com/articles/nature01033)). GLI3 also "constrains digit number by controlling both progenitor proliferation and BMP-dependent exit to chondrogenesis" (PMID 22465667; [PubMed](https://pubmed.ncbi.nlm.nih.gov/22465667/)).
5. This leads to an enlarged or prolonged population of digit progenitors at the posterior autopod. The posterior-specific step is inferred for most genes.
6. The result is an extra condensation and chondrogenic ray, giving a supernumerary 5th or 6th digit (type A) or a rudimentary soft-tissue digit (type B).

**Molecular pathway:** Hedgehog signalling through Smoothened and the GLI transcription factors, which depends on the primary cilium: "in vertebrates, Hedgehog signaling completely depends on … the primary cilium" ([PMC search summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC2653622)).

**Relevant concepts** (GO and CL IDs not retrieved):
- Biological processes: smoothened signalling pathway; cilium assembly; embryonic digit morphogenesis.
- Cellular component: ciliary basal body.
- Cell type: limb-bud mesenchymal and chondroprogenitor cells.

**Not applicable or no data:** metabolic, immune and tissue-damage mechanisms; omics, single-cell or CRISPR-screen data specific to this disease.

---

## 7. Anatomical structures affected

- **Body system:** musculoskeletal, limited to the limbs. No other organ involvement by definition; the nonsyndromic form excludes it.
- **Sites:**
  - UBERON:0003625 (manual digit 5), the ulnar-side hand duplication
  - UBERON:0003635 (pedal digit 5), the fibular-side foot duplication
  - UBERON:0006052 (digit 5)
  - UBERON:0003639 (manual digit 5 phalanx)

  Labels are from ZFIN's Uberon mirror ([ZFIN](https://watson.zfin.org/action/ontology/term/UBERON:0003625); [ZFIN](https://zfin.org/action/ontology/term/UBERON:5003635)).
- **Tissue:** type A involves bone, cartilage and joint (articulates with the 5th or a 6th metacarpal). Type B is skin and soft tissue on a narrow pedicle.
- **Subcellular:** primary cilium and ciliary base, nucleus (GLI transcription factors).
- **Laterality:** often bilateral (76% in Watson & Hennrikus). In Mexico the left side and the hands were affected more often (PMID 31091006).

---

## 8. Temporal development

- Present at birth; forms during embryonic limb patterning.
- The extra digit grows with the child but the malformation does not progress.
- There are no stages and no remission.
- The critical window is the embryonic period of limb-bud patterning.
- Prenatal ultrasound can detect it. The second trimester is the best time ([J Ultrasound Med 2025 summary](https://www.degruyterbrill.com/document/doi/10.1515/jpm-2025-0352/html)). Some cases are detected at 14–16 weeks ([Haifa CRIS](https://cris.haifa.ac.il/en/publications/fetal-polydactyly-diagnosis-during-early-pregnancy-clinical-appli/)).

---

## 9. Inheritance and population

**Prevalence**
- Mexico (RYVEMCE): 697 cases among 1,178,993 live births, about 5.9 per 10,000 (PMID 31091006).
- The worldwide range reported in the same study runs "from as high as 225/10,000 in Nigerians to so low as 6.08/10,000 in Argentinians."
- US type B: 21 of 11,161 newborns (about 1 in 531). Among black infants 1 in 143; among white infants 1 in 1,339 (PMID 9010187).

**Inheritance**
- GLI3: AD.
- GLI1: AD with incomplete penetrance, or AR.
- ZNF141, IQCE, FAM92A, KIAA0825, DACH1, EFCAB7: AR, with consanguinity a major factor (mostly Pakistani families).

**Penetrance and expressivity:** incomplete penetrance is documented for GLI1 (PMID 31549748). Expressivity varies, both type A versus type B and hand versus foot, within GLI3 families ([PMC4256830](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4256830/)).

**Other inheritance features:** no anticipation and no germline mosaicism documented. A recurrent IQCE variant was found in families "without a shared haplotype," which argues against a founder effect for that variant (PMID 31549751).

**Sex ratio:** slightly more males (383 males vs 314 females in Mexico).

**Population differences:** reversed type A/B ratio in Mayan people (PMID 31091006).

---

## 10. Diagnostics

- **Clinical exam:** diagnosis is clinical, on inspection at birth. Type A or B is assigned by examination plus a plain radiograph, which shows whether a metacarpal or metatarsal articulates with the extra digit ([Radiopaedia](https://radiopaedia.org/articles/15588)).
- **Laboratory tests and biomarkers:** none applicable.
- **Prenatal ultrasound:** in a series of 13 isolated cases (12 postaxial), "no surviving neonate had any other identifiable malformation." Isolated polydactyly "is associated with good perinatal outcome" (Bromley et al. 2000; [QxMD](https://www.qxmd.com/r/10992205)). Polydactyly with other anomalies should prompt a syndrome work-up (Xiong et al. 2025).
- **Genetic testing:** useful when there is a family history or when the pattern looks recessive or consanguineous.
  - Exome sequencing is the discovery method in nearly all the gene reports above.
  - A targeted panel should include GLI3, GLI1, IQCE, EFCAB7, ZNF141, CIBAR1/FAM92A, KIAA0825 and DACH1. Genomics England PanelApp lists FAM92A ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/384/gene/FAM92A/)).
  - Chromosomal microarray, karyotype and FISH are only needed if syndromic features are present.
- **Differential diagnosis:**
  - Ellis-van Creveld syndrome (short limbs, short ribs, nail and tooth dysplasia) and the related GLI1 EvC-like condition.
  - Greig cephalopolysyndactyly and Pallister-Hall syndrome (GLI3; Pallister-Hall from mid-gene truncations).
  - Bardet-Biedl and other ciliopathies; trisomy 13; short-rib polydactyly syndromes.
  - Postaxial polydactyly with dental and vertebral anomalies (ORPHA:2916).
- **Screening:** no population screening. Cascade testing within families is possible.

---

## 11. Outcome and prognosis

- **Survival:** normal life expectancy; no disease-specific mortality.
- **Function:** function is generally normal.
- **Long-term outcomes:** mainly residual nubbins, neuromas or scar issues after treatment.
  - Painful residual nubbins after ligation: 7% in one series ([PMC7225879](https://pmc.ncbi.nlm.nih.gov/articles/PMC7225879)).
  - A 2022 meta-analysis found complications 6 times as likely with ligation (22%) as with surgical removal (1%), but noted methodological flaws ([PMC9478869](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9478869/)).
- **Prognostic factors:** type A versus type B, and whether syndromic features are excluded.

---

## 12. Treatment

**Drugs and advanced therapies:** none. No pharmacotherapy, gene therapy or clinical trials were found.

**Type B options**
- **Suture ligation** at the base in the newborn nursery. This causes necrosis and autoamputation. In Watson & Hennrikus, only one infant needed a second procedure (PMID 9010187).
- **Surgical excision,** including in the neonatal unit ([JAOA 2017](https://www.degruyterbrill.com/document/doi/10.7556/jaoa.2017.138/html)).
- **Comparison:** ligation does not increase long-term pain or sensitivity, but it raises the odds of a residual bump or raised scar (PRS Global Open 2024).
- Systematic reviews describe a "paucity of literature," and the best approach is not settled ([PMC7225879](https://pmc.ncbi.nlm.nih.gov/articles/PMC7225879)).

**Type A:** formal surgical excision with reconstruction of the ligament and joint, usually in infancy. Specific outcome data were not retrieved.

**Ontology terms:** NCIT terms (for example, surgical excision, ligation) were not retrieved.

---

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counselling:** recurrence risk is 50% for AD forms (GLI3, with reduced penetrance for GLI1) and 25% for AR forms. Consanguinity counselling is relevant for the AR genes.
- **Prenatal options:** ultrasound, or prenatal or preimplantation testing when the family variant is known. These are rarely indicated given how benign the condition is.
- **Tertiary prevention:** completely remove the digit base to avoid a residual nubbin or neuroma.

---

## 14. Other species

- **Pigs:** in Large White pigs with postaxial polydactyly, a QTL on chromosome 18 covers intron 5 of LMBR1, which contains the SHH enhancer ZRS. This is a candidate finding only (2024; PMID 38282540, inferred from index link).
- **Dogs and pigs in OMIA:** the polydactyly entries are mostly preaxial or hind-limb (dewclaw) traits ([OMIA dog](https://omia.org/OMIA000810/9615/); [OMIA pig](https://omia.org/OMIA000810/9823/)).
- **Cattle:** de novo XIRP1 variants are reported in Holstein polydactyly and polysyndactyly ([bioRxiv](https://www.biorxiv.org/content/10.1101/574061.full.pdf)).
- **Zoonotic potential:** none (not applicable).
- **Ortholog IDs:** NCBI Gene and NCBITaxon IDs were not retrieved.

---

## 15. Model organisms

- **Mouse Gli3 (extra-toes, Xt):** Gli3-null mice are polydactylous, mainly preaxial in heterozygotes and severe in homozygotes ([PMC3313802](https://pmc.ncbi.nlm.nih.gov/articles/PMC3313802)). They are a model of digit-number control rather than of isolated PAP specifically.
- **Mouse Fam92a/ciBAR1 knockout:** digit and bone abnormalities, including polysyndactyly. Also embryonic lethality and pancreatic ciliopathy features (PMID 30395363; [PMC11612972](https://pmc.ncbi.nlm.nih.gov/articles/PMC11612972)).
- **Mouse Kiaa0825 ortholog (2210408I21Rik) knockout (IMPC/EUCOMM):** skeletal growth and bone-mineral-density changes, with no digit phenotype reported ([PMC12469399](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12469399/)).
- **Zebrafish iqce morphants and mutants:** ciliary phenotypes (body curvature, kidney cysts, left-right defects). Zebrafish fins cannot model digits (PMID 31549751).
- **Cell models:** patient fibroblasts (IQCE) and siRNA knockdowns (DACH1, EFCAB7) for cilia and Hh assays.
- **Limitations:** few models reproduce isolated postaxial digits, and mouse Gli3 models are mostly preaxial.
- **Resources:** MGI, IMPC, ZFIN.

---

### Key references (PMIDs as retrieved)

- 9010187: Watson & Hennrikus 1997
- 23160277: ZNF141
- 28488682: IQCE
- 31549751: IQCE / zebrafish
- 28973407 (inferred): GLI1 2017
- 31549748: GLI1 heterozygous
- 30395363: FAM92A
- 30982135: KIAA0825
- 34022343 (inferred): DACH1
- 36071556: 2022 gene review
- 31091006: Mexican epidemiology
- 22465667: GLI3 digit number
- 17714700: Hoxd/Gli3
- 38751604 (inferred): ligation vs excision 2024
- 38282540 (inferred): pig LMBR1
- 25717468: Verma & El-Harouni 2015 review
- EFCAB7: *Eur J Hum Genet* 2023, PMC10620185 (PMID not retrieved)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 13 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/ng1197-269` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1515/jpm-2025-0352` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.7556/jaoa.2017.138` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36071556` *(abstract only)*: "ZNF141, GLI3, IQCE, GLI1, FAM92A1, KIAA0825, DACH1"
  - closest text in source: "So far, 11 loci (PAPA1-PAPA11) and seven human genes have been reported to cause non-syndromic postaxial polydactyly in humans, including the ZNF141, GLI3, IQCE, GLI1, FAM92A1, KIAA0825, and DACH1"
- `PMID:22465667` *(abstract only)*: "constrains digit number by controlling both progenitor proliferation and BMP-dependent exit to chondrogenesis"
  - closest text in source: "Furthermore, GLI3 promotes the exit of proliferating progenitors toward BMP-dependent chondrogenic differentiation by spatiotemporally restricting and terminating the expression of the BMP antagonist Gremlin1"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC10137575`: "twelve nonsyndromic polydactyly genes have been identified"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC2653622`: "in vertebrates, Hedgehog signaling completely depends on … the primary cilium"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 17 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 13 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032603` (1 mention) - the report calls it "child term, per hierarchy listing"; MONDO calls it **polydactyly, postaxial, type A9**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:93334` (1 mention)
- `ORPHA:93335` (1 mention)
- `ORPHA:2916` (1 mention), reported as "Postaxial polydactyly with dental and vertebral anomalies"