---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:43:21.123093'
end_time: '2026-12-18T20:47:51.636786'
duration_seconds: 270.51
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Syndactyly Type 8
  mondo_id: MONDO:0010669
  category: Mendelian
  causal_genes: FGF16
  omim_id: OMIM:309630
  synonyms: metacarpal 4-5 fusion, X-linked recessive; FGF16 non-syndromic syndactyly;
    fusion of metacarpals 4 and 5; non-syndromic syndactyly caused by mutation in
    FGF16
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
  web_search_requests: 3
  num_turns: 13
  total_cost_usd: 0.85268349
  session_id: 9dc9e28e-cf67-49f4-8e41-f1198d37a927
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 85
  assistant_text_blocks: 2
citation_count: 5
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 10
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:25333065
  relevance_assessed: 17
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 34
  labels_matching: 33
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: HP:0001419
    reported_labels:
    - X-linked recessive inheritance
    - PMID 4538283, 23709756, 24706454, 25333065
    ontology_label: X-linked recessive inheritance
  not_configured: 6
  not_configured_terms:
  - OMIM:309630
  - ORPHA:2498
  - MGI:1931627
  - MP:0011098
  - MP:0000295
  - MP:0006337
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Syndactyly Type 8
- **MONDO ID:** MONDO:0010669 (if available)
- **Causal gene(s):** FGF16
- **OMIM:** OMIM:309630
- **Synonyms:** metacarpal 4-5 fusion, X-linked recessive; FGF16 non-syndromic syndactyly; fusion of metacarpals 4 and 5; non-syndromic syndactyly caused by mutation in FGF16
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Syndactyly Type 8** covering all of the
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

Searching found the key papers; now fetching abstracts and identifier records to get exact quotes.

**Interpretation:** This report covers MONDO:0010669 (syndactyly type 8), which is the same condition as OMIM:309630 (metacarpal 4-5 fusion, MF4). It is caused by **hemizygous loss-of-function variants in *FGF16*** (HGNC:3672, Xq21.1). The label "syndactyly type 8" says nothing about the gene, so I checked the identifiers against MONDO, HGNC and KEGG.

**Retrieval limits:**
- PubMed article pages, Orphanet, ClinVar and one paper's full text (Jones 2015, PMC4306012) returned bot-check, CAPTCHA or 403 pages. I took abstracts and quotes from Europe PMC instead.
- Europe PMC limited verbatim quotes to about 125 characters, so the quotes below are short exact excerpts, not full abstracts.
- The full text of Laurell et al. 2014 was only partly readable. The fetch agent flagged as unreliable the details it could not check against the verbatim text, and I left those out.
- I did not query gnomAD. Where data could not be retrieved, the section says so.

---

# Syndactyly Type 8 (Metacarpal 4-5 Fusion, MF4): FGF16-related

## 1. Disease Information

**Overview.** MONDO defines it as "a rare, genetic, non-syndromic, congenital limb malformation". The definition goes on to describe unilateral or bilateral fusion of the 4th and 5th metacarpals, shortened 4th and 5th metacarpals, and marked ulnar deviation of the little finger (MONDO:0010669 via OLS4, https://www.ebi.ac.uk/ols4/).

The disorder is caused by hemizygous truncating, and possibly missense, variants in *FGF16*. Jamsheer et al. concluded: "This study shows that truncating mutations of FGF16 are associated with X-linked recessive metacarpal 4-5 fusion" (PMID 23709756).

The first formal description of X-linked recessive inheritance was Holmes, Wolf & Miettinen 1972, "Metacarpal 4-5 fusion with X-linked recessive inheritance" (Am J Hum Genet 24:562–568, PMID 4538283). This record has no abstract.

**Identifiers** (all from the MONDO cross-references unless noted):

| Resource | ID |
|---|---|
| MONDO | MONDO:0010669 (syndactyly type 8) |
| OMIM (phenotype) | 309630 |
| OMIM (gene) | 300827 (*FGF16*, from HGNC) |
| Orphanet | ORPHA:2498 (Orphanet gene entry: 364799) |
| ICD-11 | Foundation entity 577712860. KEGG maps it to LB79 Syndactyly / LB79.Y (https://www.kegg.jp/entry/H01854) |
| ICD-10 | Not given in MONDO. I did not retrieve it from Orphanet. |
| MeSH | C564100 (supplementary concept) |
| DOID | 0111813 |
| UMLS / MedGen | C1839728 / 333392 |
| SNOMED CT | 715442006 |
| GARD | 0003559 |
| KEGG DISEASE | H01854 |

**Synonyms (MONDO):** metacarpal 4-5 fusion; metacarpal 4-5 fusion, X-linked recessive; MF4; FGF16 non-syndromic syndactyly; fusion of metacarpals 4 and 5; metacarpals 4 and 5 fusion; non-syndromic syndactyly caused by mutation in FGF16.

**Classification note.** KEGG says MF4 can be isolated or can occur as part of a syndrome (for example Kallmann syndrome, MONDO:0018800 (Kallmann syndrome)). It lists syndactyly type V, MONDO:0008516 (syndactyly type 5), as a clinically overlapping condition. Most reported families are X-linked recessive, but autosomal dominant pedigrees have also been described (KEGG H01854). MedGen also shows an Orphanet-sourced "autosomal dominant" mode under the broader syndactyly type 8 concept. The FGF16 entity itself is X-linked recessive.

**Source of the information.** Everything here comes from aggregated disease-level resources (OMIM, Orphanet, MONDO, KEGG) and published family case series. No EHR or cohort data exist.

## 2. Etiology

- **Cause:** Germline loss-of-function variants in *FGF16* on Xq21.1. Males are hemizygous and affected; heterozygous females are usually unaffected carriers (PMID 23709756, 24706454, 25333065).
- **Genetic risk factors:**
  - Being male and having a carrier mother.
  - *De novo* variants also occur. Laurell et al. summarise that Jamsheer et al. described "two unrelated patients, one with inherited and one with a de novo nonsense mutation" (PMID 25333065).
- **Environmental risk factors:** None reported.
- **Protective factors:** None reported, genetic or environmental. Reduced penetrance has been documented (PMID 25333065), but no modifier locus has been identified.
- **Gene–environment interactions:** None described. CTD and GxE searches were not productive for this entity.

## 3. Phenotypes

All features are congenital, with stable structural severity. Frequencies are qualitative because only about 6–7 families have been reported.

| Phenotype | HPO | Notes and evidence |
|---|---|---|
| Fusion of the 4th and 5th metacarpals (partial or complete, usually proximal) | HP:0005867 (4-5 metacarpal synostosis); parent HP:0009701 (Metacarpal synostosis) | Defining feature, so present in all affected individuals. "Metacarpal 4-5 fusion (MF4; MIM#309630) is a rare congenital malformation of the hand characterized by the partial or complete fusion of the fourth and fifth metacarpals" (PMID 24706454). |
| Ulnar deviation of the little finger | HP:0009180 (Ulnar deviation of the 5th finger) | Frequent. In Laurell family 1: "The fifth digits were fixed in 45° of ulnar deviation at the level of the metacarpophalangeal joint without active or passive adduction" (PMID 25333065). |
| Hypoplastic or short 5th and 4th metacarpals | HP:0010047 (Short 5th metacarpal); HP:0010044 (Short 4th metacarpal) | Listed by MONDO and KEGG. Laurell reports "hypoplasia of the fifth digits" in all three families (PMID 25333065). |
| Fifth-finger clinodactyly | HP:0004209 (Clinodactyly of the 5th finger) | Reported by KEGG (H01854). |
| Reduced hand mobility | HP:0006064 (Limited interphalangeal movement) is the closest retrieved term. Note that in Laurell the limitation was at the MCP joint (adduction), and flexion and extension were normal. | KEGG mentions "reduced mobility". |
| Bilateral or unilateral involvement | n/a | Both occur. Bilateral cases are in families 1 and 2; family 3 had unilateral involvement (left in one brother, right in the other) (PMID 25333065). |
| Possible cardiac disease (myocardial infarction, atrial fibrillation, arrhythmic sudden death) | HPO not looked up | Seen in one family only and not established: "Cardiac disorders, including myocardial infarction and atrial fibrillation followed the X-linked FGF16 mutated trait in one large family" (PMID 25333065). |

- **Inheritance-related terms:**
  - HP:0001419 (X-linked recessive inheritance)
  - HP:0003577 (Congenital onset)
  - HP:0003829 (Typified by incomplete penetrance)
  - HP:0003828 (Variable expressivity)
- **Quality of life:** No EQ-5D, SF-36 or PROMIS data exist. The functional effect comes from the fixed ulnar deviation and loss of 5th-digit adduction. In family 1, several older affected males had the 5th digit surgically removed (PMID 25333065).

## 4. Genetic / Molecular Information

**Gene:** *FGF16*
- HGNC:3672; Xq21.1
- Entrez Gene 8823; Ensembl ENSG00000196468
- UniProt O43320; MANE Select NM_003868.3 / ENST00000439435.3
- OMIM 300827. The previous HGNC symbol was "MF4".
- Source: HGNC REST.

FGF16 belongs to the FGF9/16/20 subfamily, the secreted FGFs with no classical signal peptide. The 2024 review by Rigueur notes that "loss of one allele causes congenital metacarpal 4-5 fusion and hand deformities in humans" (PMID 39632143).

**Reported pathogenic variants** (germline, all from literature):

| Variant | Type | Exon | Family/origin | Source |
|---|---|---|---|---|
| c.535C>T; p.Arg179* (published as "c.C535T; p.R179X") | Nonsense | 3 | Trio, by exome sequencing | PMID 23709756 |
| c.470C>A; p.Ser157* (published as "c.C470A; p.S157X") | Nonsense | 3 | Second proband "of different ethnicity" | PMID 23709756 |
| c.474_477del; p.Glu158Aspfs*25 (published as "p.E158DfsX25") | Frameshift | 3 | Mother heterozygous and unaffected | PMID 24706454 |
| c.361G>T; p.Gly121* | Nonsense | 2 | Swedish family 1 (large; cardiac association) | PMID 25333065 |
| c.378G>C; p.Ser126= | Synonymous change at the last base of exon 2; possible splice effect, but predicted *not* to alter splicing in silico, and no cDNA was available | 2 | South American family 2 | PMID 25333065 |
| c.203G>T; p.Arg68Leu | Missense; PANTHER "possibly damaging"; absent in 88 controls | 1 | Swedish family 3 | PMID 25333065 |
| Additional familial variant | Not retrieved | n/a | n/a | Jones et al., Clin Dysmorphol 2014, PMID 24878828 (no abstract available) |

- **ACMG/ClinVar classification:** I could not retrieve ClinVar (CAPTCHA). By ACMG reasoning, the truncating variants would plausibly be classed pathogenic or likely pathogenic (null variants that segregate). The p.Ser126= and p.Arg68Leu variants carry weaker evidence; Laurell calls the former "likely" pathogenic.
- **Population frequency (gnomAD):** Not retrieved.
- **Functional consequence:** Loss of function.
  - Jamsheer et al. noted that the known exon 3 truncations are C-terminal and most probably do not trigger nonsense-mediated decay (PMID 24706454, from a search-result summary).
  - Laurell et al. note "The 42% of the FGF16 protein that does not get made contains the heparine-binding site of FGF16" for p.G121*. They suggest that residual activity of truncated proteins "might prevent severe heart developmental defects" (PMID 25333065).
  - Their abstract concludes: "Our findings establish that a mutation in exon 1, 2 or 3 of FGF16 results in X-linked recessive MF4" (PMID 25333065).
- **Modifier genes:** None identified.
- **Epigenetics:** No disease-specific data. An unrelated finding: *Fgf16* hypermethylation has been reported in cleft palate (PMID 31596367).
- **Chromosomal abnormalities:** No cytogenetic MF4 cases with *FGF16* deletions were found. X-chromosome CNV literature mentions the region (PMID 39985054), but not in connection with MF4.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. The disorder is purely genetic and congenital. Note that the smoking history of the heterozygous mother with myocardial infarction in family 1 (PMID 25333065) bears on the uncertain cardiac association, not on the limb phenotype.

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 3–6 are partly inferred):

1. A germline *FGF16* nonsense, frameshift or missense variant on Xq21.1 **leads to** loss of functional FGF16 ligand in hemizygous males (PMID 23709756, 25333065). Whether the transcripts escape nonsense-mediated decay is predicted, not demonstrated (PMID 24706454).
2. Loss of FGF16 **results in** reduced FGF/FGFR signalling in the developing hand plate. In mouse, Fgf16 is expressed diffusely "in superficial mesenchymal cell layers in interdigital areas in the fore- and hindlimb" (Jamsheer et al., as cited in PMID 25333065).
3. Reduced FGF16 signalling in the hand-plate mesenchyme **leads to** failure to separate the condensations or primordia of metacarpals 4 and 5. This step is inferred from expression and phenotype; it has not been shown directly in a mammalian model.
4. The failed separation **results in** congenital bony synostosis of metacarpals 4 and 5, usually proximal, with hypoplasia of the 5th ray.
5. Altered metacarpal geometry **leads to** fixed ulnar deviation and reduced adduction of the 5th finger at the MCP joint, causing functional limitation.
6. A possible secondary branch: FGF16 is also a cardiac growth factor, so its loss could **contribute to** adult cardiac disease. This branch is speculative and seen in one human family only (PMID 25333065). It is supported by mouse data showing embryonic cardiomyocyte proliferation defects (PMID 18816849, 18565327) and increased angiotensin II-induced remodeling (PMID 23600527).

**Pathway and process details:**
- **Pathway:** FGF ligand, then FGFR (with heparan sulfate), then the downstream RAS-MAPK/PI3K cascades. Relevant GO terms:
  - GO:0008543 (fibroblast growth factor receptor signaling pathway)
  - GO:0005104 (fibroblast growth factor receptor binding)
  - GO:0008083 (growth factor activity)
- **Developmental processes:**
  - GO:0042733 (embryonic digit morphogenesis)
  - GO:0060272 (embryonic skeletal joint morphogenesis)
  - GO:0072498 (embryonic skeletal joint development)
  - GO:0002062 (chondrocyte differentiation)
  - GO:0001958 (endochondral ossification)
- **Cardiac branch:** GO:0060038 (cardiac muscle cell proliferation). Hotta et al. found that "the proliferation of embryonic cardiomyocytes was significantly decreased" in Fgf16 knockouts, "similar to that of the Fgf9 knockout heart" (PMID 18816849). Matsumoto et al. found that "Fgf16 antagonized Fgf2-induced Tgf-β1 expression in cultured cardiomyocytes and noncardiomyocytes" (PMID 23600527).
- **Cell types:**
  - CL:0008019 (mesenchymal cell): limb interdigital and superficial mesenchyme
  - CL:0000138 (chondrocyte)
  - CL:0000062 (osteoblast)
  - CL:0000746 (cardiac muscle cell)
- **No relevant data:** metabolic, immune, tissue-damage, transcriptomic, proteomic, single-cell or spatial data specific to MF4 were found.

## 7. Anatomical Structures Affected

- **Primary:**
  - UBERON:0003648 (metacarpal bone of digit 4)
  - UBERON:0003649 (metacarpal bone of digit 5)
  - The hand. The OLS lookup returned no clean "hand" term, so I left it without an ID.
- **Developmental tissue:**
  - UBERON:0009749 (limb mesenchyme)
  - UBERON:0006012 (interdigital region)
- **Possible secondary organ:** UBERON:0000948 (heart). The human association is uncertain.
- **Body system:** Musculoskeletal (upper limb).
- **Subcellular:** FGF16 is a secreted ligand acting in the extracellular space. The OLS lookup did not return a clean GO cellular component term, so none is given.
- **Laterality:** Unilateral or bilateral, and asymmetric between affected relatives (PMID 25333065).

## 8. Temporal Development

- **Onset:** Congenital, present at birth, HP:0003577 (Congenital onset). It arises during embryonic hand-plate patterning, roughly weeks 5–8 in humans. That window is inferred from limb development; it has not been measured in MF4.
- **Course:** Structurally stable and non-progressive. Lifelong, with no remission.
- **Critical window:** For intervention, childhood surgery. For example, the proband in Laurell family 1 had the left hand corrected at age 7 (PMID 25333065).

## 9. Inheritance and Population

- **Inheritance:** X-linked recessive, HP:0001419 (PMID 4538283, 23709756, 24706454, 25333065).
- **Penetrance and expressivity:** "clinical investigations revealed reduced penetrance and variable expressivity of the MF4 phenotype" (PMID 25333065), HP:0003829 and HP:0003828. In family 1, one carrier male had only a "broad proximal fifth metacarpal" with minor shortening.
- **Carrier females:** Usually unaffected. Jamsheer 2014 found a heterozygous mother who was clinically and radiologically unaffected (PMID 24706454). The South American pedigree includes one affected female; whether X-inactivation was skewed was not verified.
- ***De novo* occurrence:** Reported (cited in PMID 25333065).
- **Anticipation, founder effects, consanguinity:** None reported.
- **Prevalence:** Not retrieved, because the Orphanet page was blocked. It is rare, with about 6–7 molecularly confirmed families (PMID 23709756, 24706454, 24878828, 25333065).
- **Geography:** Poland/Europe (Jamsheer; affiliation Poznań), Sweden (two families), South America (one family) (PMID 25333065).
- **Sex ratio:** Predominantly male.

## 10. Diagnostics

- **Imaging:** Plain hand radiograph, NCIT:C17262 (X-Ray), is diagnostic for 4–5 metacarpal synostosis.
- **Genetic testing:**
  - Single-gene *FGF16* sequencing is efficient because the gene has only three exons.
  - Exome sequencing, NCIT:C101295 (Whole Exome Sequencing), identified the gene in the first place (PMID 23709756, 25333065).
  - *FGF16* belongs on syndactyly and limb-malformation panels.
  - CMA or karyotype only if a syndromic presentation is suspected.
- **Biochemical, omics and biomarker tests:** None applicable.
- **Differential diagnosis:**
  - Syndactyly type V, MONDO:0008516 (syndactyly type 5), which is *HOXD13*-related, autosomal dominant, and also involves soft-tissue syndactyly (KEGG H01854)
  - Kallmann syndrome-associated MF4, MONDO:0018800 (Kallmann syndrome)
  - Other syndromic synostoses
  - Sporadic congenital metacarpal synostosis (reviewed in PMID 27698627)
- **Screening:** No population screening. Cascade carrier testing of female relatives is possible.
- **Possible cardiac follow-up:** Based on the family 1 association, Laurell et al. raise the possibility of cardiac evaluation in carriers (PMID 25333065). No guideline exists.

## 11. Outcome / Prognosis

- **Mortality:** The hand malformation does not affect survival. In family 1, deaths from myocardial infarction (ages 73 and 51) and a sudden death at 55 that the autopsy attributed to possible arrhythmia occurred in mutation carriers (PMID 25333065). The causal link to *FGF16* is unproven.
- **Morbidity:** Hand deformity and limited 5th-digit function. No QoL instrument data exist.
- **Prognostic factors:** None defined.

## 12. Treatment

- **Drugs, gene, cell or RNA therapies:** None. No trials are registered.
- **Surgery,** NCIT:C15329 (Surgical Procedure):
  - Separation or correction of the synostosis, often with osteotomy, NCIT:C51903 (Osteotomy). Liao et al. 2022 describe de-rotational osteotomy for 4th/5th metacarpal synostosis (PMID 34993272).
  - Historical amputation of the deviated 5th digit (PMID 25333065).
- **Rehabilitation:** NCIT:C121351 (Occupational Therapy), hand therapy after surgery. No outcome data are specific to MF4.

## 13. Prevention

- Primary prevention is not possible.
- Genetic counselling, NCIT:C15240 (Genetic Counseling), for X-linked recessive risk: a carrier mother has a 50% chance of having an affected son and a 50% chance of having a carrier daughter, with reduced penetrance to consider.
- Carrier testing, prenatal testing or PGT is technically feasible but rarely sought for a non-lethal hand anomaly.

## 14. Other Species

- **Naturally occurring disease:** None reported. OMIA was not queried successfully.
- **Orthologs:** *Fgf16* in Mus musculus (NCBITaxon:10090; MGI:1931627) and *fgf16* in Danio rerio (NCBITaxon:7955). Chicken (NCBITaxon:9031) has an ortholog, but no data were retrieved.
- **Zoonotic potential:** Not applicable.

## 15. Model Organisms

**Mouse** (MGI:1931627, three alleles):
- ***Fgf16^tm1Paca*** (Lu et al. 2008):
  - "Elimination of Fgf16 expression resulted in embryonic death as early as day 11.5 (E11.5)."
  - "Morphological analysis of FGF-16 null hearts revealed cardiac defects including chamber dilation", with thin walls and poor trabeculation (PMID 18565327).
  - MGI phenotypes: MP:0011098 (embryonic lethality during organogenesis, complete penetrance), MP:0000295 (trabecula carnea hypoplasia), MP:0006337 (abnormal first pharyngeal arch morphology).
  - Severity depends on genetic background. One report found that after three generations 25% of Fgf16−/Y mice survived to adulthood, and this could be reversed by reducing the C57BL/6 contribution (from a search-result summary; the primary paper was not retrieved).
- ***Fgf16^tm1Nit*** (Hotta et al. 2008):
  - "the mice were apparently normal and fertile"
  - "heart weight and cardiomyocyte cell numbers were slightly decreased at 6 months of age"
  - Embryonic cardiomyocyte proliferation was reduced (PMID 18816849).
  - The same line shows increased angiotensin II-induced hypertrophy and fibrosis: "Fgf16 probably prevents cardiac remodeling, although Fgf2 promotes it" (PMID 23600527).
- ***Fgf16^tm1(cre)Sms***: a Cre knock-in with a normal phenotype (MGI; Hatch 2009, PMID 18773497).
- **How well the mouse reproduces MF4:** Poorly. MGI lists no limb or metacarpal phenotype for any allele, likely because FGF9/16/20 are redundant in the limb. Mouse models therefore capture only the cardiac branch.

**Zebrafish:** An *fgf16* splice-blocking morpholino caused fin reduction in 46% of 101 embryos and heart oedema in 76%. Co-injecting a p53 morpholino did not change the phenotype (PMID 25333065). This partly reproduces both the limb and cardiac branches, with the usual morpholino caveats.

**Cell models:** An unrelated study found that FGF16 induces proliferation of iPSC-derived cardiac progenitors (PMID 31801200). No MF4 limb cell or organoid model exists.

---

### Key references
- **PMID 4538283:** Holmes LB et al. 1972, Am J Hum Genet. First report of X-linked recessive MF4.
- **PMID 23709756:** Jamsheer A et al. 2013, J Med Genet. Gene discovery: *FGF16* nonsense mutations.
- **PMID 24706454:** Jamsheer A et al. 2014, Birth Defects Res A. Frameshift variant; unaffected carrier mother.
- **PMID 24878828:** Jones B et al. 2014, Clin Dysmorphol. Novel familial variant; no abstract available.
- **PMID 25333065** (PMC4190875): Laurell T et al. 2014, Mol Genet Genomic Med. Three variants; reduced penetrance; possible cardiac link; zebrafish data.
- **PMID 18565327:** Lu SY et al. 2008, BBRC. Fgf16-null embryonic lethality.
- **PMID 18816849:** Hotta Y et al. 2008, Dev Dyn. Cardiomyocyte proliferation defect.
- **PMID 23600527:** Matsumoto E et al. 2013, Genes Cells. Cardiac remodeling in Fgf16 knockouts.
- **PMID 39632143:** Rigueur D 2024, Differentiation. FGF16 review.
- **PMID 27698627:** Gottschalk MB 2016. Review of carpal coalitions and metacarpal synostoses.
- **PMID 34993272:** Liao CD 2022. De-rotational osteotomy.
- **Databases:** KEGG H01854 (https://www.kegg.jp/entry/H01854); MGI (https://www.informatics.jax.org/marker/phenotypes/MGI:1931627); HGNC (https://rest.genenames.org/fetch/symbol/FGF16); MONDO and HPO via OLS4 (https://www.ebi.ac.uk/ols4/); MedGen 333392 (https://www.ncbi.nlm.nih.gov/medgen/333392).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 17 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:25333065` *(abstract only)*: "two unrelated patients, one with inherited and one with a de novo nonsense mutation"
  - closest text in source: "Our findings establish that a mutation in exon 1, 2 or 3 of FGF16 results in X-linked recessive MF4 and expand the phenotypic spectrum of FGF16 mutations to include a possible correlation with heart disease."
- `PMID:25333065` *(abstract only)*: "The fifth digits were fixed in 45° of ulnar deviation at the level of the metacarpophalangeal joint without active or passive adduction"
  - closest text in source: "Nonsense mutations in FGF16 have recently been linked to X-linked recessive hand malformations with fusion between the fourth and the fifth metacarpals and hypoplasia of the fifth digit (MF4; MIM#309630)"
- `PMID:25333065` *(abstract only)*: "might prevent severe heart developmental defects"
  - closest text in source: "Our findings establish that a mutation in exon 1, 2 or 3 of FGF16 results in X-linked recessive MF4 and expand the phenotypic spectrum of FGF16 mutations to include a possible correlation with heart disease."
- `PMID:25333065` *(abstract only)*: "in superficial mesenchymal cell layers in interdigital areas in the fore- and hindlimb"
  - Text part not found as substring: 'in superficial mesenchymal cell layers in interdigital areas in the fore- and hindlimb' (note: only abstract available for PMID:25333065, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 34 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001419` (2 mentions) - the report calls it "X-linked recessive inheritance", "PMID 4538283, 23709756, 24706454, 25333065"; HP calls it **X-linked recessive inheritance**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001419` - called "X-linked recessive inheritance", "PMID 4538283, 23709756, 24706454, 25333065"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:309630` (1 mention), reported as "metacarpal 4-5 fusion, MF4"
- `ORPHA:2498` (1 mention), reported as "Orphanet gene entry: 364799"
- `MGI:1931627` (4 mentions)
- `MP:0011098` (1 mention), reported as "embryonic lethality during organogenesis, complete penetrance"
- `MP:0000295` (1 mention), reported as "trabecula carnea hypoplasia"
- `MP:0006337` (1 mention), reported as "abnormal first pharyngeal arch morphology"