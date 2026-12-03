---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T16:33:37.230475'
end_time: '2026-12-01T16:51:36.982590'
duration_seconds: 1079.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FGF10-Related Acinar Dysplasia
  mondo_id: MONDO:0600017
  category: Mendelian
  causal_genes: FGF10
  omim_id: not recorded
  synonyms: FGF10 acinar dysplasia; FGF10 related acinar dysplasia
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 27
  num_turns: 42
  total_cost_usd: 3.8591481
  session_id: dbc9cb3b-9b09-470d-b6ea-eb3234553a01
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 219
  retrieval_calls: 217
  assistant_text_blocks: 15
citation_count: 36
reference_validation:
  total_references: 87
  verified: 86
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 25
  quotes_valid: 19
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:37560881
  - PMID:30639323
  - PMID:36367783
  - PMC:PMC10111992
  - PMID:33967277
  relevance_assessed: 86
  on_topic: 31
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 126
  verified: 104
  not_found: 0
  obsolete: 0
  unverifiable: 22
  confabulation_rate: 0.0
  labels_checked: 18
  labels_matching: 8
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0600017
    reported_labels:
    - conceptlibrary, HTTP 200, JSON
    - acinar dysplasia caused by mutation in *FGF10
    ontology_label: acinar dysplasia caused by mutation in FGF10
  - term_id: MONDO:0600016
    reported_labels:
    - 'Parents: acinar dysplasia'
    - conceptlibrary, HTTP 200, JSON
    ontology_label: acinar dysplasia
  - term_id: HP:0003829
    reported_labels:
    - 'Penetrance: markedly incomplete for the lung phenotype'
    ontology_label: Typified by incomplete penetrance
  - term_id: UBERON:0002048
    reported_labels:
    - 'Primary organ: lung'
    ontology_label: lung
  - term_id: UBERON:0002186
    reported_labels:
    - Airway structures present but reduced:** bronchi, **bronchioles
    ontology_label: bronchiole
  labels_variant: 5
  unresolvable_prefixes:
  - EXT_ID
  - CCID
  - GARD
  - MGI
  service_unreachable: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FGF10-Related Acinar Dysplasia
- **MONDO ID:** MONDO:0600017 (if available)
- **Causal gene(s):** FGF10
- **OMIM:** not recorded
- **Synonyms:** FGF10 acinar dysplasia; FGF10 related acinar dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FGF10-Related Acinar Dysplasia** covering all of the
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

Looking for sources on FGF10-related acinar dysplasia. PMC blocks automated access, so I'm switching to PubMed and Europe PMC.

## Europe PMC results for 8 PMIDs

All eight API calls returned HTTP 200 with a JSON record. Two of the records have no abstract (the 2022 letter and the 2025 AJMG paper), and the abstracts for 36124135, 31189067 and 30930931 contain no case counts, so several of the numbers you asked for are not in the API data. Two full-text pages (Europe PMC `/articles/PMC...`) returned HTTP 403 Forbidden. That is a permanent refusal, so I did not retry; resending those URLs would fail the same way.

Quotes are verbatim from the API abstract text, with HTML tags removed. All quotes are 125 characters or fewer. Everything else is paraphrase.

---

### 1. PMID 36124135 (Bzdega 2022, systematic review)

**Citation:** Bzdega K, Karolak JA. Phenotypic spectrum of *FGF10*-related disorders: a systematic review. PeerJ. 2022;10:e14003. PMID 36124135; PMCID PMC9482362; DOI 10.7717/peerj.14003. (Only two authors; both are listed above. No issue number in the record.)

**Paraphrase (abstract):** FGF10 is an FGFR2b-specific ligand involved in cell proliferation, multi-organ development and tissue injury repair. FGF10 abnormalities have been found in human congenital disorders. Single-nucleotide variants (SNVs) and FGF10-involving copy-number variant (CNV) deletions have been reported in families with lacrimo-auriculo-dento-digital syndrome, aplasia of the lacrimal and salivary glands, or lethal lung developmental disorders. FGF10 abnormalities have also been linked to cleft lip and palate, myopia and congenital heart disease. The authors reviewed human and animal studies covering FGF10 mechanism, expression, multi-organ function and variants.

**Verbatim quotes:**
- "plays a crucial role during cell proliferation, multi-organ development, and tissue injury repair"
- "Single-nucleotide variants in FGF10 or FGF10-involving copy-number variant deletions have been reported"
- "lethal lung developmental disorders"
- "Abnormalities involving FGF10 have also been implicated in cleft lip and palate, myopia, or congenital heart disease."
- "large phenotypic heterogeneity associated with FGF10 disruption remain incompletely understood"

**Requested details not available:** The abstract gives no number of individuals, no number with lung phenotypes, no phenotype frequencies and no variant-type counts. The full text (PMC9482362) returned 403, so these could not be retrieved.

---

### 2. PMID 35648090 (Karolak 2022, letter)

**Citation:** Karolak JA, Deutsch G, Gambin T, Szafranski P, Popek E, Stankiewicz P. Transcriptome and Immunohistochemical Analyses in *TBX4*- and *FGF10*-Deficient Lungs Imply TMEM100 as a Mediator of Human Lung Development. Am J Respir Cell Mol Biol. 2022 Jun;66(6):694-697. PMID 35648090; PMCID PMC9163642; DOI 10.1165/rcmb.2021-0470le. (Article type: Letter.)

**Abstract:** The API record has no abstract for this letter.

**What the title states (paraphrase):** Transcriptome and immunohistochemistry analyses were performed in TBX4- and FGF10-deficient lungs, and TMEM100 is proposed as a mediator of human lung development.

**Context from a later paper (PMID 40145339 abstract):** That abstract states "Recent studies conducted in TBX4-, FGF10-, or FOXF1-deficient LLDD lungs revealed decreased expression of TMEM100 at the transcriptomic and immunohistochemical levels." This is secondary context, not content from the letter.

**Requested details not available:** Number of samples, the list of dysregulated genes and the direction of change are not in the API data. The full text (PMC9163642) returned 403.

---

### 3. PMID 33478486 (Karolak 2021, Respir Res)

**Citation:** Karolak JA, Gambin T, Szafranski P, Stankiewicz P. Potential interactions between the *TBX4-FGF10* and *SHH-FOXF1* signaling during human lung development revealed using ChIP-seq. Respir Res. 2021 Jan;22(1):26. PMID 33478486; PMCID PMC7818749; DOI 10.1186/s12931-021-01617-y. (Four authors; all are listed above.)

**Paraphrase (abstract, structured):**
- *Background:* The SHH-FOXF1, TBX4-FGF10 and TBX2 pathways form a transcriptional network in early lung organogenesis, but the regulatory interactions are incompletely understood.
- *Methods:* ChIP-seq for TBX2 and TBX4 binding sites in human fetal lung fibroblasts (IMR-90).
- *Results:* About 14,322 sites for TBX2 and 1,862 sites for TBX4 were strongly enriched. 43.95% of the TBX2 sites and 18.79% of the TBX4 sites are in gene promoter regions. Gene Ontology, pathway and motif analyses found cues and transcription-factor motifs relevant to lung branching. TBX2 and TBX4 binding was enriched around and within *FOXF1* and its antisense lncRNA *FENDRR*, which suggests the TBX4-FGF10 cascade may directly interact with SHH-FOXF1 signaling.
- *Conclusions:* The TBX2/TBX4 transcriptional network is complex. Disrupting this crosstalk during morphogenesis may play a substantial role in lung developmental disorders.

**Verbatim quotes:**
- "14,322 and 1,862 sites strongly-enriched for binding of TBX2 and TBX4, respectively"
- "43.95% and 18.79% of which are located in the gene promoter regions"
- "TBX2 and TBX4 binding sites were found enriched around and within FOXF1 and its antisense long noncoding RNA FENDRR"
- "may directly interact with the SHH-FOXF1 signaling"
- "disruption of this crosstalk during morphogenesis can play a substantial role in etiology of lung developmental disorders"

---

### 4. PMID 31189067 (Vincent 2019, AJRCCM)

**Citation:** Vincent M, Karolak JA, Deutsch G, Gambin T, Popek E, Isidor B, Szafranski P, Le Caignec C, Stankiewicz P. Clinical, Histopathological, and Molecular Diagnostics in Lethal Lung Developmental Disorders. Am J Respir Crit Care Med. 2019 Nov 1;200(9):1093-1101. PMID 31189067; PMCID PMC6888654; DOI 10.1164/rccm.201903-0495tr. (Nine authors; first three and last are listed above. Indexed as a review.)

**Paraphrase (abstract):** Lethal lung developmental disorders (LLDDs) are rare pediatric diffuse lung diseases that cause neonatal respiratory failure. Histopathological terms include alveolar capillary dysplasia with misalignment of pulmonary veins (ACDMPV), acinar dysplasia, congenital alveolar dysplasia (CAD) and other primary pulmonary hypoplasias. The histopathological overlap makes accurate diagnosis hard, which matters for recurrence risk. Genetic work has shown that the dosage-sensitive *FOXF1* gene and its noncoding variants in a lung enhancer at 16q24.1 cause ACDMPV. The molecular basis of acinar dysplasia and CAD was poorly understood, but disruption of the TBX4-FGF10-FGFR2 pathway has recently been reported in these patients. Exome and genome sequencing show complex compound inheritance, and noncoding elements play a critical role. The authors propose a diagnostic pathway that includes whole-genome sequencing.

**Verbatim quotes:**
- "disruption of the TBX4-FGF10-FGFR2 epithelial-mesenchymal signaling pathway has been reported"
- "has demonstrated their complex compound inheritance"
- "noncoding regulatory elements play a critical role in lung development in humans"
- "a diagnostic pathway including whole-genome sequencing should be implemented"
- "the causative role of the dosage-sensitive FOXF1 gene and its noncoding regulatory variants"

**Requested details not available:** The abstract gives no number of AcDys cases and no per-gene case counts.

---

### 5. PMID 41409311 (Escalante-Reyes 2026, Mol Syndromol)

**Citation:** Escalante-Reyes M, García-Payá E, Re VA, Sirera PS, Navarro de Miguel M, Martínez RS. Esophageal Atresia, an Anomaly of VACTERL Association or Novel Feature of the *FGF10* Gene: A Case Report. Mol Syndromol. 2026 Sep;17(4):423-433. Epub 2025-10-27. PMID 41409311; PMCID PMC12707929; DOI 10.1159/000549201. (Six authors; first three and last are listed above.)

**Paraphrase (abstract, structured):**
- *Introduction:* VACTERL association is defined as at least three of six features (vertebral, anal, cardiac, tracheo-esophageal fistula, renal, limb). Its genetic basis is unknown.
- *Case:* A 22-year-old male was suspected of VACTERL at birth. Features were esophageal atresia (TE), dextrocardia without heterotaxy (C) and hypoplasia of the thumb phalanges (L). He also had lacrimal gland aplasia, xerostomia and pulmonary hypoplasia (PH). Whole-exome sequencing found a novel loss-of-function *FGF10* variant, c.2T>C; p.(Met1Thr). The same variant was found in other family members with wide clinical variability. PH and EA occurred only in the index case.
- *Conclusion:* The report supports *FGF10* involvement in EA and PH and widens the phenotypic spectrum of pathogenic *FGF10* variants. The authors hypothesize that FGF10 contributes to PH or VACTERL, but a second, unidentified hit is probably needed.

**Verbatim quotes:**
- "Whole exome sequencing identified a novel loss-of-function FGF10 variant: c.2T>C; p.(Met1Thr)"
- "PH and EA were observed only in our index case."
- "supports the involvement of the FGF10 gene in EA and PH, and expands the phenotypic spectrum"
- "a yet unidentified second hit is likely necessary"
- "a 22-year-old male patient suspected of VA at birth"

---

### 6. PMID 40145339 (Bzdęga 2025, AJMG Part A)

**Citation:** Bzdęga K, Deutsch GH, Rydzanicz M, Błaż W, Rafińska-Ważny E, Terpin AP, Klepach D, Zakharova V, Płoski R, Szczapa T, Karolak JA. Decreased Level of TMEM100 in Neonates With Lethal Lung Developmental Disorders due to Abnormalities in SHH-FOXF1 and TBX4-FGF10 Signaling Pathways. Am J Med Genet A. 2025 Aug;197(8):e64071. Epub 2025-03-27. PMID 40145339; DOI 10.1002/ajmg.a.64071. No PMCID (the record shows it is not in PMC or Europe PMC full text). (Eleven authors; first three and last are listed above.)

**Paraphrase (abstract):** LLDDs include ACDMPV, CAD, acinar dysplasia (AcDys) and primary pulmonary hypoplasia (PH). They cause high neonatal mortality. ACDMPV mostly results from SNVs or CNVs involving *FOXF1*. AcDys, CAD and PH are often linked to *TBX4* or *FGF10* abnormalities. Earlier studies in TBX4-, FGF10- or FOXF1-deficient LLDD lungs showed reduced TMEM100 at the transcript and protein levels. The authors report four new genetically and histopathologically confirmed patients: ACDMPV (n = 2), AcDys (n = 1) and PH (n = 1). Each had a heterozygous variant in *FOXF1* (n = 2) or *TBX4* (n = 2). Immunohistochemistry (TMEM100) and qPCR (TMEM100, TBX4, FOXF1) in their lung tissue showed significant reductions in all three. The authors conclude that TMEM100 may be involved in FOXF1-TBX4-FGF10 signaling, and that disrupting it may cause LLDD.

**Verbatim quotes:**
- "Here, we present four new patients with genetically and histopathologically confirmed LLDD"
- "ACDMPV (n = 2), AcDys (n = 1), and PH (n = 1)"
- "heterozygous variants involving FOXF1 (n = 2) or TBX4 (n = 2)"
- "revealed a significant reduction in TMEM100, TBX4, and FOXF1 expression"
- "Our results confirm previous findings indicating the possible involvement of TMEM100"

---

### 7. PMID 31641660 (Oneto 2019, Autops Case Rep)

**Citation:** Oneto S, Poppiti RJ. Congenital acinar dysplasia: a lethal entity. Autops Case Rep. 2019;9(4):e2019119. Epub 2019-09-27. PMID 31641660; PMCID PMC6771452; DOI 10.4322/acr.2019.119. (Two authors; both are listed above.)

**Paraphrase (abstract):** Congenital acinar dysplasia is a lethal developmental lung malformation that causes neonatal respiratory insufficiency. It is characterized by pulmonary hypoplasia and arrest at the pseudoglandular stage, so no functional gas exchange occurs. The cause is unknown, but a link to disruption of the TBX4-FGF10 pathway has been described. No definitive antenatal test exists. The diagnosis is one of exclusion from other diffuse lung abnormalities that present identically but differ histopathologically.

**Verbatim quotes:**
- "characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage of development"
- "resulting in the absence of functional gas exchange"
- "a relationship with the disruption of the TBX4-FGF10 pathway has been described"
- "There are no definitive antenatal diagnostic tests."
- "It is a diagnosis of exclusion from other diffuse embryologic lung abnormalities"

---

### 8. PMID 30930931 (Danopoulos 2019, Front Genet)

**Citation:** Danopoulos S, Shiosaki J, Al Alam D. FGF Signaling in Lung Development and Disease: Human Versus Mouse. Front Genet. 2019;10:170. Epub 2019-03-12. PMID 30930931; PMCID PMC6423913; DOI 10.3389/fgene.2019.00170. (Three authors; all are listed above. Article type: review.)

**Paraphrase (abstract):** FGF10 has an important role in mouse lung development, injury and repair. It is considered the main morphogen driving branching morphogenesis in rodents. Many studies linked FGF10 SNPs to COPD and to branch variants in COPD smokers. However, there is no evidence of a causal role for FGF10 or these SNPs in human lung development or pediatric lung disease. The authors have shown that FGF10 plays divergent roles in mouse and early human lung development. This review covers only the literature on FGF signaling in human lung development and pediatric human lung disease, compared with mouse.

**Verbatim quotes:**
- "It is considered the main morphogen driving lung branching morphogenesis in rodents"
- "there is no evidence of a causative role for FGF10 or these SNPs in human lung development"
- "We and others have shown divergent roles for FGF10 in mouse lung development and early human lung development"

**Requested details:** The abstract is a literature-review overview with no numerical data.

---

## Gaps and failures

- **Full-text pages returned 403 (permanent, not retried):**
  - https://europepmc.org/articles/PMC9482362 (for 36124135; the numeric breakdown you asked for is likely here)
  - https://europepmc.org/articles/PMC9163642 (for 35648090; sample counts and gene lists are likely here)
- **No abstract in the API record:** 35648090 (letter).
- **Numbers not in the abstracts:** 36124135 (individuals, lung phenotypes, frequencies, variant types), 35648090 (samples, genes), 31189067 (AcDys case counts, genes).

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36124135%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35648090%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33478486%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31189067%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41409311%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40145339%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31641660%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30930931%20AND%20SRC:MED&resultType=core&format=json

Still gathering sources. Now checking PMIDs for the mouse-model and LADD/ALSG papers and getting the rest of the literature list.

I'll run the 13 title searches and the first page of the acinar dysplasia query in parallel. Page 2 needs the cursor from page 1, so I'll fetch it after.

The Essopen URL returned HTTP 403. The caller listed fallbacks, so I'll try the Authorea and Europe PMC URLs now.

I could not get the patient-level data. The full text was blocked, and only the abstract and metadata were available.

**Access results**
- Essopen (https://essopenarchive.org/doi/full/10.22541/au.168480547.77927589/v1): HTTP 403. Permanent, so resending the same URL will fail the same way.
- Authorea (https://www.authorea.com/doi/full/10.22541/au.168480547.77927589): HTTP 403. Same result.
- Europe PMC (https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PPR664370&resultType=core&format=json): HTTP 200. This returned the preprint metadata and abstract, not the case details.

The Europe PMC record lists a Unpaywall/DOI full-text link, but it points to the same Authorea host that returned 403, so I did not fetch it.

**Not extracted (full text unavailable):** the per-patient fields (sex, gestational age, presentation, FGF10 variant with HGVS and transcript, variant type, inheritance, ACMG class, histology per patient, CT, pulmonary hypertension, treatments, extra-pulmonary features, and outcomes for each patient). I have not filled these from memory. The published Pediatr Pulmonol version (PMID 37560881, as given in your request) was not checked, and the Europe PMC record does not list that PMID.

**Metadata (Europe PMC, PPR664370)**
- Title: "Variants in FGF10 cause isolated neonatal lung developmental disorder"
- DOI: 10.22541/au.168480547.77927589/v1
- Publisher: Authorea Preprints, 2023; first published 2023-05-23; version 1; type: preprint
- Open access: "N" in the record; the record shows no PMCID.

**Abstract (verbatim quotes from the Europe PMC record, each under 125 characters)**
- "Rare heterozygous, deleterious variants in the FGF10 gene are known causes of the lacrimo-auriculo-dento-digital"
- "We describe four children with postnatal onset of severe diffuse lung disease and heterozygous variants in FGF10"
- "All children presented with postnatal respiratory failure."
- "Two children died within the first 2 days of life, one patient died at age of 12 years"
- "one patient is alive at age of six years, but still symptomatic."
- "One patient presented signs of severe dental caries suggestive for ALSG or LADD-syndrome."
- "revealed diffuse developmental disorder representing acinar dysplasia"
- "revealed alveolar simplification and progressive interstitial fibrosis"
- "Our report extends the phenotype of FGF10 -related disorders to diffuse developmental disorders of the lung"
- "should be considered even without previously described syndromic stigmata in children with postnatal respiratory distress"

Paraphrase from the abstract: the two early deaths were children whose lung biopsies showed acinar dysplasia. The child who survived to 12 had serial biopsies showing alveolar simplification and progressive interstitial fibrosis.

**Mechanism, genotype-phenotype, testing**
- Haploinsufficiency: not stated in the abstract. The abstract says previous studies link pathogenic FGF10 variants to lethal lung developmental disorders. Nothing more is available to me.
- Genotype-phenotype: the abstract describes the phenotype as extending to diffuse developmental lung disorders and early-onset fibrosis. The abstract does not give variant-level genotype-phenotype data.
- Testing (paraphrase of the abstract's conclusion): FGF10-related disorder should be considered in children with postnatal respiratory distress, even without known syndromic features. This applies both to early neonatal deaths and to persistent respiratory symptoms later in childhood. The four variants were found by whole exome or whole genome sequencing.

To get the patient-level details, the full text is needed, either from the Pediatr Pulmonol 2023 version or an accessible copy of the preprint. If you can provide the text or a PDF, I can extract the fields from it.

Fourteen of the 13 title searches returned records, and the acinar dysplasia page 1 gave a nextCursorMark. Now I'll fetch page 2 using that cursor.

## A. Karolak et al. 2019 (PMC6369446): not retrieved

- **URL:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6369446/fullTextXML
- **Result:** HTTP 500 Internal Server Error, with no response body. This is not one of the retryable statuses, so I did not retry. Sending the same URL again will most likely fail the same way.
- **Consequence:** None of the A-specific items (individual-level variant table, AcDys counts, FGFR2 statements, luciferase assays, authors' model) could be extracted from the primary paper.
- **Secondhand information:** Bzdega (C) and Wade (B) cite Karolak 2019. The statements below are their paraphrases of Karolak, not Karolak's own text.
  - Bzdega [V]: "A heterozygous FGF10 variant c.526del (p.Met176Cysfs*5) has been identified in a patient with AcDys."
  - Bzdega [V]: "the variant c.577C>T (p.Arg193*) ... was also found in a patient with CAD."
  - Bzdega [V]: "patients with severe lethal PH were found to have a heterozygous deletion in 5p12 (∼2.18 Mb and ∼2.32 Mb in size)"; these were inherited from parents with LADD who had no lung disease.
  - Bzdega [V]: "all infants with lung disease and coding variants in the FGF10 gene also had at least one non-coding SNV" (Karolak, ~70 kb upstream of TBX4).
  - Wade [V]: "Karolak et al. reported five cases of PAH from four families who were heterozygous for copy-number deletions, or SNVs, in FGF10."
- **Not in the secondhand text:** case-level tables, AcDys totals, FGFR2 statements, and the luciferase data.
- **Possible route:** the PMC article page (https://pmc.ncbi.nlm.nih.gov/articles/PMC6369446/) is a different host and was not fetched. It may be worth trying if you want the primary data.

## B. Wade et al. 2022 (PMC8106901): fully read, verbatim

- **URL read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8106901/fullTextXML
- **Title:** "Deletion of the last two exons of FGF10 in a family with LADD syndrome and pulmonary acinar hypoplasia" (Eur J Hum Genet 2021/2022; PMID 33967277).

**Deletion** [V unless marked]
- Size: 12,158 bp.
- Coordinates: NC_000005.9:g.44300489_44312646del (GRCh38 build implied by NC_000005.9; the paper does not state the build name).
- HGVS: NM_004465.1:c.326–2014_*4608del.
- Location: 5p12. "removes two of the three exons of FGF10". The deletion covers the last two (of three) exons; the 3′ breakpoint lies in the intron between exons 1 and 2.
- Detection: genome sequencing of III.6 (HiSeq2500), with Manta used for large deletions.
- Classification: "The variant was classified pathogenic (1a) according to the ACMG/AMP guidelines." ClinVar SCV001548555.
- Confirmation: allele-specific PCR.
- Mechanism [P]: transcript from the deletion allele would likely undergo NMD, leaving the FGF10 transcription start site intact.

**Pedigree and carriers**
- Four-generation family (Fig. 2B, not visible to me).
- Abstract [V]: "a multi-generational family with seven members manifesting varying features of LADD syndrome, with one individual dying in early infancy of PAH." The abstract count of seven is ambiguous; the Results list more.
- Results [V]: "The maternal grandmother (I.2), mother (II.3), two maternal aunts (II.2 and 5), and a first cousin (III.1) of the index case were also affected with LADD syndrome, as well as her son (IV.4)."
- The daughter IV.1 died of PAH.
- Carriers with allele-specific PCR or sequencing [P, my inference]: index III.6, II.2, II.3, II.5, III.1, IV.4, and IV.1. That is 7 carriers. I.2 is affected but no DNA was available.
- Unaffected, non-carrier: IV.2 and IV.3.
- Discussion [V]: "a further six affected individuals in the family had inherited the same deletion, including the infant affected with PAH."

**LADD features per carrier**
- Index III.6 [V/P]: "born with hypoplasia of the left thumb" and an extra left thumb removed in infancy. Severe caries with loss of primary teeth at age 5. Absent parotid and submandibular glands with poor salivary flow. Bifid uvula. "She has epiphora because of absent lacrimal ducts." LADD diagnosed at age 32.
- IV.4 [V]: "lacrimal duct hypoplasia and absent salivary glands."
- Other carriers: the text states only "affected with LADD syndrome." No per-person features are given.

**Infant with lung disease (IV.1)**
- Sex: female ("she").
- Gestation: "a normal full-term pregnancy."
- Onset: respiratory distress and central cyanosis within minutes of birth.
- Course: ventilation with 100% oxygen. Echo on day 2 showed persistent pulmonary hypertension of the newborn. "ventilator support was withdrawn on day 12." Death followed; the exact time of death is not stated.
- Autopsy [V]: "a reduction in the number of large and small bronchi, bronchioles and an absence of alveoli, indicating a severe degree of PAH." Figure 1C legend: "reduced density of bronchioles and absence of alveoli." The paper uses "PAH" and "acinar hypoplasia"; the term "acinar dysplasia" is not used for this infant.
- Other organs [V]: "No abnormalities were identified in any other organ."
- Prior report: clinical details were published earlier (Odd et al. 2003, ref 13).

**Other variants sought in the infant**
- Infant IV.1 was not sequenced. DNA came from a Guthrie card and was "highly fragmented", so the authors could not test the enhancer burden. [V] "we were unable to test the burden of variation at 17q23.1q23.2".
- Index III.6 was sequenced for the 17q23.1q23.2 lung enhancer region [P]. Eight non-coding variants from Karolak were found, all in the BCAS3 region. One insertion (rs71148400) was on both alleles, with a length difference on one allele. MAFs ranged from 0.18 to 0.01 [P]. Two variants from the Karolak TBX4 case (rs35827636, rs192153557) were absent.
- Genotype-phenotype reasoning [V]: "do not predispose to PAH when inherited with a FGF10 null allele." This is hedged as "From our data, it seems as though".

**Authors' explanation of variable expressivity**
- Abstract [V]: "The common mechanism underlying the variable clinical features of LADD syndrome is defective terminal branching of salivary and lacrimal glands and pulmonary acini, regulated by the TBX4-FGF10-FGFR2 pathway."
- Abstract [V]: "The variable phenotypic expressivity of FGF10 haploinsufficiency from relatively benign to lethal is likely due to variation at other genetic loci."
- Discussion [V]: "other inherited factors could be required for these FGF10 variants to result in PAH."
- Discussion [P]: the contribution of trans-acting factors remains to be determined.
- Bifid uvula [V]: "We suggest that bifid uvula may be a feature of LADD."

**Other**
- Earlier Entesarian et al. 2005 reported a 53 kb deletion removing exons 2 and 3 of FGF10 in an extended pedigree with no reported PAH [P].
- FGFR2 is not discussed as a variant in this paper.

## C. Bzdega and Karolak 2022 (PMC9482362): fully read, verbatim

- **URL read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9482362/fullTextXML
- **Title:** "Phenotypic spectrum of FGF10-related disorders: a systematic review" (PeerJ 2022; PMID 36124135).
- **Coverage:** the body text was read verbatim, from the introduction through the summary. The only unread part is the reference list, which I did not read in full.
- **Method [V]:** "All manuscripts cited in this review were found and analyzed from the PubMed database." Articles were chosen by keyword and excluded if unrelated to FGF10-linked disorders in humans and mice.
- **Data availability [V]:** "This is a literature review article."

**Counts**
- Publications reviewed: not reported.
- Individuals reviewed: not reported.
- Individuals with each lung phenotype (AcDys, CAD, PH, COPD, other): not reported as counts.
- Phenotype frequencies (lacrimal, salivary, ear, dental, digital, lung, kidney): not reported. Qualitative LADD features only [P]: facial dysmorphism, ear underdevelopment and hearing loss, finger and toe anomalies, kidney, GI, and respiratory problems.
- Variant type distribution: not reported. The distribution below is my tally of Table 1 [P].

**Table 1 (coding variants in lethal lung, LADD, ALSG; verbatim HGVS as listed)**

| Variant | Phenotype | Source |
|---|---|---|
| c.577C>T (p.Arg193*) | ALSG, CAD, risk of COPD | Entesarian 2005; Karolak 2019; Klar 2011 |
| c.467T>G (p.Ile156Arg) | LADD | Milunsky 2006 |
| c.409A>T (p.Lys137*) | ALSG, LADD | Milunsky 2006 |
| c.240A>C (p.Arg80Ser) | ALSG | Entesarian 2007 |
| c.413G>A (p.Gly138Glu) | ALSG, LADD | Entesarian 2007 |
| c.317G>T | LADD | Rohmann 2006 |
| c.237G>A | ALSG | Seymen 2017 |
| c.526del (p.Met176Cysfs*5) | LADD, AcDys | Karolak 2019 |
| c.218T>G (p.Leu73Arg) | ALSG | Rodrigo 2018 |
| c.68_70del (p.Cys23del) | Risk of conotruncal defects | Zhou 2020 |

- Only two of these are labeled with a lung phenotype: c.577C>T (CAD) and c.526del (AcDys).
- Protein changes appear in the text, not in Table 1, for c.577C>T, c.467T>G, c.409A>T, c.240A>C, c.413G>A, and c.218T>G. The text gives no protein change for c.317G>T or c.237G>A, so I have not assigned one.
- The c.68_70del variant is linked to conotruncal defects, not to lung disease.

**Variant types and inheritance**
- Coding variants in Table 1 [P]: about 5 missense, 2 nonsense, 1 frameshift, 1 in-frame deletion, and 2 without a protein change given.
- Deletions and CNVs [P]: a 53 kb deletion (exons 2 and 3; ALSG, two families); 2.18 Mb and 2.32 Mb 5p12 deletions in lethal PH; the 12,158 bp deletion (Wade 2021).
- Inheritance [V]: "A missense de novo variant c.413G>A (p.Gly138Glu) was also detected in patient with ALSG."
- Inheritance [V]: "In one proband, the pathogenic variant was inherited from her mother with ALSG."
- Inheritance [V]: "the c.240A>C (p.Arg80Ser) variant was identified in a son and father, both affected by ALSG."
- Inheritance [V]: "2.18 Mb and 2.32 Mb ... inherited from their parents with LADD syndrome who had no evidence of lung disease." This is secondhand from Karolak.

**Lethal lung disorders (LLDD) section [V]**
- "Recent studies have shown that 45% and 20% of AcDys, CAD, or PH is associated with heterozygous SNVs or CNVs involving TBX4 and FGF10, respectively." This cites Vincent 2019, not Karolak.
- FGFR2 [V]: "a homozygous variant c.764G>A (p.Arg255Gln) in FGFR2 was reported in a neonate with AcDys accompanied by ectrodactyly."
- Dutch family [P]: the review says a proband with PH inherited an FGF10 deletion from a mother with LADD, citing Wade 2021. The Wade paper I read describes a New Zealand family and does not mention a Dutch family. This discrepancy should be checked before the statement is relied on.

**Penetrance, expressivity, genotype-phenotype**
- Expressivity [V]: "both LADD syndrome and ALSG have a large variability of associated symptoms, even when patients are from the same family."
- Genotype-phenotype [V]: "making phenotype-genotype correlation challenging."
- Expressivity [V]: "It is also possible that variable expressivity of FGF10 variants results from other cis or trans genetic variants."
- Severity [V]: "LADD patients present a more severe phenotype than individuals with ALSG."
- Model [V]: "observation of various phenotypes in a single family with the same FGF10 variant suggests a complex model of inheritance."
- Model [V]: "haploinsufficiency of FGF10 alone is not sufficient to induce AcDys or CAD."
- Model [V]: "ALSG is a milder form of LADD and not a separate disease entity" (postulated, citing Seymen 2017).
- Penetrance values: none given.

**Other statements**
- COPD [V]: "showed that haploinsufficiency of FGF10 is associated with compromised lung function and likely a risk factor for COPD" (Klar 2011, secondhand description of the Entesarian families).
- Summary [V]: "there are still many unknowns regarding the exact role of FGF10 abnormalities in the disease etiology."

**1. ClinGen dosage (FGF10)**
- Redirected (302) from `dosage.clinicalgenome.org/clingen_gene.cgi?sym=FGF10` to `https://search.clinicalgenome.org/kb/gene-dosage/FGF10`, which I read.
- Haploinsufficiency score: **3**, "Sufficient Evidence for Haploinsufficiency (3)". HI disease: LADD syndrome (MONDO:0007872).
- Triplosensitivity score: **0**, "No Evidence for Triplosensitivity (0)".
- Last evaluated: **02/23/2022**. Dosage ID ISCA-24999, CCID:007135.
- HI evidence PMIDs: 15654336 (Entesarian 2005), 16630169 (Milunsky 2006), 19102732 (Scheckenbach 2008).
- Other PMIDs cited in the comments: 17213838, 26955834, 27742760, 21742743, 30639323, 22912587, 29215649.
- GRCh38: chr5:44300247-44389420 (GRCh37: chr5:44300349-44389522). MANE transcript NM_004465.2.
- Lung content in the curator comments:
  - PMID 21742743 (Klar 2011): FGF10-insufficient patients had non-reversible airway obstruction, "supporting that FGF10 haploinsufficiency is associated with reduced pulmonary function".
  - PMID 30639323 (Korolak 2019): in 26 deceased patients with lethal developmental lung disease, compound heterozygous FGF10 variants were found. Carriers of single coding variants had LADD without a lung phenotype.
  - PMID 22912587 (Silversides 2012): a patient with a whole-gene deletion did not meet LADD or ALSG criteria.
- The page has no acinar dysplasia entry.

**2. MONDO:0600017 (conceptlibrary, HTTP 200, JSON)**
- Label: "acinar dysplasia caused by mutation in FGF10".
- Definition: "Any acinar dysplasia in which the cause of the disease is a mutation in the FGF10 gene."
- Synonyms: "FGF10 acinar dysplasia", "FGF10 related acinar dysplasia".
- Xrefs: GARD:0026298 only.
- Parents: acinar dysplasia (MONDO:0600016) and hereditary disease (MONDO:0003847).
- Category: respiratory system disorder (MONDO:0005087). It is a leaf node with no children.

**3. MONDO:0600016 (conceptlibrary, HTTP 200, JSON)**
- Label: "acinar dysplasia".
- Definition: "A lethal, developmental lung malformation resulting in neonatal respiratory insufficiency." The full definition continues: it is characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage, and can be caused by mutations in FGF10, FGFR2 or TBX4.
- Synonyms: "AcDys".
- Xrefs: GARD:0026297, MEDGEN:835348, UMLS:C3872820, icd11.foundation:1890124170. There is no Orphanet or MeSH xref on this node.
- Parent: respiratory system disorder (MONDO:0005087).
- Children (3):
  - MONDO:0600017, acinar dysplasia caused by mutation in FGF10 (GARD:0026298)
  - MONDO:0600018, acinar dysplasia caused by mutation in FGFR2 (GARD:0026299)
  - MONDO:0600019, acinar dysplasia caused by mutation in TBX4 (GARD:0026300)

**4. GenCC (FGF10, HGNC:3666)**
- Redirected (301) from `search.thegencc.org` to `https://thegencc.org/genes/HGNC:3666`, which I read.
- Mode of inheritance is autosomal dominant (AD) for every entry. Dates are shown as "X Evaluated Y Submitted", and the order of the two dates is ambiguous on the page.

| Classification | Disease (MONDO) | Submitter | Dates shown |
|---|---|---|---|
| Definitive | lacrimoauriculodentodigital syndrome 3 (MONDO:0859578) | G2P | 08/20/2024, 07/02/2025 |
| Definitive | same as above | Ambry Genetics | 05/20/2024, 01/17/2025 |
| Strong | same as above | Labcorp Genetics (formerly Invitae) | 03/28/2023, 11/30/2023 |
| Strong | congenital alveolar dysplasia due to FGF10 (MONDO:0100090) | PanelApp Australia | 01/17/2025, 03/31/2026 |
| Supportive | LADD syndrome (MONDO:0007872) | Orphanet | 09/14/2021 |
| Supportive | aplasia of lacrimal and salivary glands (MONDO:0008397) | Orphanet | 09/14/2021 |
| Limited | congenital heart defects, multiple types (MONDO:0000119) | Ambry Genetics | 05/20/2024, 01/17/2025 |
| Limited | craniosynostosis (MONDO:0015469) | Ambry Genetics | 05/20/2024, 01/17/2025 |

- There is no entry for acinar dysplasia (MONDO:0600016 or MONDO:0600017) or for a lethal lung developmental disorder.
- The closest lung-related entry is "congenital alveolar dysplasia due to FGF10" (MONDO:0100090), a Strong classification from PanelApp Australia. It is a different MONDO ID from the acinar dysplasia terms.

**5. NORD acinar dysplasia page (rarediseases.org, HTTP 200)**
- Disease overview: "A lethal, developmental lung malformation resulting in neonatal respiratory insufficiency." It names FGF10, FGFR2 or TBX4 as causes.
- Synonym: AcDys.
- The page says the content was "gathered in partnership with the MONDO Disease Ontology".
- The fetched text has no prevalence statement, no inheritance statement, and no separate gene list beyond the three genes in the overview. The page's full-report PDF is gated behind a form, which I did not fill in.

**6. PanelApp Australia (both URLs failed)**
- `https://panelapp-aus.org/panels/63/gene/FGF10/` returned HTTP 403 Forbidden.
- `https://panelapp-aus.org/api/v1/genes/FGF10/` returned HTTP 403 Forbidden.
- These are permanent failures, so I did not retry. Sending the same URLs again will fail the same way.
- I could not verify panel names, ratings, phenotypes, inheritance or publications from PanelApp.
- The only PanelApp Australia data I have comes indirectly from GenCC (item 4). GenCC lists PanelApp Australia as the submitter of the Strong AD classification for "congenital alveolar dysplasia due to FGF10" (MONDO:0100090).

Still collecting: I have the MONDO, ClinGen and GenCC records plus the main FGF10 case papers. Now checking animal models (zebrafish and Fgfr2b mice) while the last lookups finish.

Source 1 returned HTTP 403 and source 2 returned HTTP 500. I won't retry those, since a 403 is permanent and a 500 is outside the retry rule. Next I'll try sources 3 and 4 from your list.

All 13 papers were found and all 64 acinar dysplasia hits were listed. Quotes come from the abstracts returned by the API, each under 125 characters. Paraphrases are my own wording. The source is a non-preapproved site, so I kept quotes short.

## 1. Min H et al. 1998 (Genes Dev)
- **PMID:** 9784490
- **PMCID:** PMC317210
- **DOI:** 10.1101/gad.12.20.3156
- **Citation:** Min H, Danilenko DM, Scully SA, et al. Fgf-10 is required for both limb and lung development and exhibits striking functional similarity to Drosophila branchless. Genes Dev. 1998;12(20):3156-3161.
- **Verbatim:**
  - "Limb bud initiation was abolished in Fgf-10(-/-) mice."
  - "Fgf-10(-/-) mice exhibited perinatal lethality associated with complete absence of lungs."
  - "main-stem bronchial formation, as well as all subsequent pulmonary branching morphogenesis, was completely disrupted."
- **Paraphrase:** Knockout mice lacking Fgf-10 never formed limb buds and died at birth without lungs. Their airway branching was broadly disrupted, and the authors compared this to the Drosophila branchless mutant.

## 2. Sekine K et al. 1999 (Nat Genet)
- **PMID:** 9916808 (confirmed)
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1038/5096
- **Citation:** Sekine K, Ohuchi H, Fujiwara M, et al. Fgf10 is essential for limb and lung formation. Nat Genet. 1999;21(1):138-141.
- **Note:** A 2019 publisher correction exists (PMID 30948796; Nat Genet 51(5):921). It concerns a duplicated figure panel.
- **Verbatim:**
  - "Fgf10-/- mice died at birth due to the lack of lung development."
  - "mutant mice had complete truncation of the fore- and hindlimbs"
  - "Thus, we show here that Fgf10 serves as an essential regulator of lung and limb formation."
- **Paraphrase:** Fgf10-deficient mice died at birth from failed lung branching. Their fore- and hindlimbs were also truncated, and the authors concluded Fgf10 is required for both organs.

## 3. Entesarian M et al. 2005 (Nat Genet)
- **PMID:** 15654336
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1038/ng1507
- **Citation:** Entesarian M, Matsson H, Klar J, et al. Mutations in the gene encoding fibroblast growth factor 10 are associated with aplasia of lacrimal and salivary glands. Nat Genet. 2005;37(2):125-127.
- **Verbatim:**
  - "We mapped ALSG to 5p13.2-5q13.1, which coincides with the gene fibroblast growth factor 10 (FGF10)."
  - "In two extended pedigrees, we identified heterozygous mutations in FGF10 in all individuals with ALSG."
  - "We suggest that haploinsufficiency for FGF10 during a crucial stage of development results in ALSG."
- **Paraphrase:** The disease locus mapped to the FGF10 region. Heterozygous FGF10 mutations segregated with the disease in two families. The authors proposed that losing one copy of FGF10 causes the condition.

## 4. Milunsky JM et al. 2006 (Clin Genet)
- **PMID:** 16630169
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1111/j.1399-0004.2006.00597.x
- **Citation:** Milunsky JM, Zhao G, Maher TA, Colby R, Everman DB. LADD syndrome is caused by FGF10 mutations. Clin Genet. 2006;69(4):349-354.
- **Verbatim:**
  - "A de novo missense mutation was found in exon 3 of FGF10 in a 3-year-old female (Family 1)"
  - "ALSG and LADD syndrome may represent variable presentations of the same clinical spectrum"
- **Paraphrase:** A de novo FGF10 missense variant was found in a child with LADD syndrome. A nonsense variant was found in a family with ALSG and LADD. The authors argued the two conditions are one spectrum.

## 5. Rohmann E et al. 2006 (Nat Genet)
- **PMID:** 16501574
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1038/ng1757
- **Citation:** Rohmann E, Brunner HG, Kayserili H, et al. Mutations in different components of FGF signaling in LADD syndrome. Nat Genet. 2006;38(4):414-417.
- **Verbatim:**
  - "We identified heterozygous mutations in the tyrosine kinase domains of the genes encoding fibroblast growth factor receptors"
  - "we detected a mutation in the gene encoding fibroblast growth factor 10 (FGF10)"
- **Paraphrase:** Most LADD families carried mutations in FGFR2 or FGFR3 kinase domains. One further family carried an FGF10 mutation. The authors concluded LADD involves abnormal FGF signaling.

## 6. Klar J et al. 2011 (J Med Genet)
- **PMID:** 21742743
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1136/jmedgenet-2011-100166
- **Citation:** Klar J, Blomstrand P, Brunmark C, et al. Fibroblast growth factor 10 haploinsufficiency causes chronic obstructive pulmonary disease. J Med Genet. 2011;48(10):705-709.
- **Verbatim:**
  - "Patients with FGF10 haploinsufficiency have lung function parameters indicating COPD."
  - "The patients show a significant decrease in lung function parameters when compared to control values."
  - "providing a model for a dosage sensitive effect of FGF10 in the development of COPD"
- **Paraphrase:** Carriers of FGF10 loss-of-function mutations had spirometry consistent with COPD, with only a modest response to a bronchodilator. The authors proposed that FGF10 dosage affects lung function.

## 7. Ramasamy SK et al. 2007 (Dev Biol)
- **PMID:** 17560563 (confirmed)
- **PMCID:** PMC3714306
- **DOI:** 10.1016/j.ydbio.2007.04.033
- **Citation:** Ramasamy SK, Mailleux AA, Gupte VV, et al. Fgf10 dosage is critical for the amplification of epithelial cell progenitors and for the formation of multiple mesenchymal lineages during lung development. Dev Biol. 2007;307(2):237-247.
- **Verbatim:**
  - "80% of the newborn Fgf10 hypomorphic mice die within 24 h of birth due to respiratory failure."
  - "These mutant mouse lungs display severe hypoplasia, dilation of the distal airways and large hemorrhagic areas."
  - "FGF10 plays a pivotal role in maintaining epithelial progenitor cell proliferation"
- **Paraphrase:** Hypomorphic Fgf10 mice with reduced dosage had hypoplastic lungs and most died soon after birth. The authors linked this to reduced epithelial proliferation and altered vascular and smooth-muscle development.

## 8. Chao CM et al. 2016/2017 (J Pathol)
- **PMID:** 27770432
- **PMCID:** PMC5164852
- **DOI:** 10.1002/path.4834
- **Citation:** Chao CM, Yahya F, Moiseenko A, et al. Fgf10 deficiency is causative for lethality in a mouse model of bronchopulmonary dysplasia. J Pathol. 2017;241(1):91-103. (Epub 2016 Nov 26.)
- **Verbatim:**
  - "Inflammation-induced FGF10 protein deficiency is associated with bronchopulmonary dysplasia (BPD)"
  - "pups died within 8 days of hyperoxic injury, with lethality starting at day 5"
  - "Deficient AECII cells could be an additional complication for patients with BPD."
- **Paraphrase:** Fgf10 heterozygous pups survived normal oxygen but all died after hyperoxic injury. Their alveolar type II cells were reduced, and the authors suggested this could contribute to BPD in patients.

## 9. Rutledge JC, Jensen P 1986 (Hum Pathol)
- **PMID:** 3793091
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1016/s0046-8177(86)80576-7
- **Citation:** Rutledge JC, Jensen P. Acinar dysplasia: a new form of pulmonary maldevelopment. Hum Pathol. 1986;17(12):1290-1293.
- **Note:** The abstract describes one term neonate and does not use the phrase "acinar dysplasia."
- **Verbatim:**
  - "A term neonate died of unrelenting respiratory distress several hours after birth."
  - "the term neonate had deranged air spaces lined by ciliated bronchial epithelium, without development of alveoli"
  - "an alteration in the epithelial-mesenchymal interactions during development"
- **Paraphrase:** A newborn died shortly after birth with lungs that had airspaces without alveoli. The authors proposed a developmental epithelial-mesenchymal interaction defect, which they also linked to kidney abnormalities.

## 10. Prince LS 2018 (Front Genet)
- **PMID:** 30429870
- **PMCID:** PMC6220039
- **DOI:** 10.3389/fgene.2018.00517
- **Citation:** Prince LS. FGF10 and Human Lung Disease Across the Life Spectrum. Front Genet. 2018;9:517.
- **Verbatim:**
  - "FGF10 regulates multiple stages of structural lung morphogenesis"
  - "congenital airway abnormalities attributed to FGF10 mutations increase the risk of chronic airway disease in adulthood."
  - "FGF10 signaling defects during development lead to neonatal lung disease"
- **Paraphrase:** A review of FGF10 across the lifespan. It covers developmental defects linked to neonatal lung disease and congenital airway abnormalities linked to adult chronic airway disease. It also covers FGF10's role in epithelial repair.

## 11. Smith BM et al. 2018 (PNAS)
- **PMID:** 29339516
- **PMCID:** PMC5798356
- **DOI:** 10.1073/pnas.1715564115
- **Citation:** Smith BM, Traboulsi H, Austin JHM, et al. Human airway branch variation and chronic obstructive pulmonary disease. Proc Natl Acad Sci U S A. 2018;115(5):E974-E981.
- **Note:** The top API hit (PMC5798395) is a PNAS "In Brief" summary and is not the research article.
- **Verbatim:**
  - "The most common airway branch variant is associated with COPD in two cohorts"
  - "narrower airway lumens in all lobes, and with genetic polymorphisms within the"
  - "central airway branch variation, readily detected by computed tomography, is a biomarker"
- **Paraphrase:** Central airway branching variants were common and stable over time. The most common variant tracked with COPD in two cohorts. A second variant tracked with COPD in smokers and with FGF10 polymorphisms.

## 12. Bellusci S et al. 1997 (Development)
- **PMID:** 9428423
- **PMCID:** none (not in PMC per API)
- **DOI:** 10.1242/dev.124.23.4867
- **Citation:** Bellusci S, Grindley J, Emoto H, Itoh N, Hogan BL. Fibroblast growth factor 10 (FGF10) and branching morphogenesis in the embryonic mouse lung. Development. 1997;124(23):4867-4878.
- **Verbatim:**
  - "fibroblast growth factor 10 (Fgf10) is expressed dynamically in the mesenchyme adjacent to the distal buds"
  - "elicits a cyst-like expansion of the endoderm after 24 hours"
  - "localized sources of FGF10 in the mesoderm regulate endoderm proliferation and bud outgrowth."
- **Paraphrase:** Fgf10 is expressed in the mesenchyme next to the growing lung buds from early on. Added FGF10 to lung explants caused endoderm expansion and budding. The authors concluded mesodermal FGF10 drives endoderm growth and bud outgrowth.

## 13a. Danopoulos S et al. 2018 (Am J Physiol Lung Cell Mol Physiol)
- **PMID:** 28971977
- **PMCID:** PMC8312513
- **DOI:** 10.1152/ajplung.00379.2017
- **Citation:** Danopoulos S, Alonso I, Thornton ME, et al. Human lung branching morphogenesis is orchestrated by the spatiotemporal distribution of ACTA2, SOX2, and SOX9. Am J Physiol Lung Cell Mol Physiol. 2018;314(1):L144-L149.
- **Verbatim:**
  - "during the pseudoglandular stage distal epithelial progenitors at the tips coexpress SOX2 and SOX9."
  - "This double-positive population was no longer present by the canalicular stages of development."
  - "Upon Ras-related C3 botulinum toxin substrate 1 inhibition, we noted decreased branching"
- **Paraphrase:** In human fetal lung, distal tip progenitors co-express SOX2 and SOX9 during the pseudoglandular stage, and this population disappears later. Blocking RAC1 reduced branching and the double-positive population.

## 13b. Danopoulos S et al. 2019 (J Pathol)
- **PMID:** 30357827
- **PMCID:** PMC6342657
- **DOI:** 10.1002/path.5188
- **Citation:** Danopoulos S, Thornton ME, Grubbs BH, et al. Discordant roles for FGF ligands in lung branching morphogenesis between human and mouse. J Pathol. 2019;247(2):254-265.
- **Verbatim:**
  - "FGF10 caused the human explants to expand and form cysts"
  - "as opposed to inducing epithelial branching as seen in the mouse"
  - "their functional roles may differ substantially"
- **Paraphrase:** Human fetal lung explants treated with FGF10 expanded into cysts rather than branching, unlike mouse lung. FGF7 and FGF9 acted similarly in both species. The authors concluded FGF ligand roles differ between human and mouse.

## Europe PMC search results, acinar dysplasia AND FGF10 (results 51-64)
Hit count is 64. Page 2 returned 14 records. The API still gave a nextCursorMark on this page, but no records follow.

Many of these records do not mention FGF10 in the title, and the AND query is loose.

1. 35852389 | Prapa M | Am J Respir Crit Care Med | 2022 | First Genotype-Phenotype Study in TBX4 Syndrome: Gain-of-Function Mutations Causative for Lung Disease.
2. 32553838 | Freed AS | J Pediatr | 2020 | The Impact of Rapid Exome Sequencing on Medical Management of Critically Ill Children.
3. 32879300 | Xie Y | Signal Transduct Target Ther | 2020 | FGF/FGFR signaling in health and disease.
4. 40481144 | Zhang J | Commun Biol | 2025 | Unraveling the SOX11-IGF2 signaling axis in early lung development: implications for lung disease.
5. 31249823 | Annunziata F | Front Pediatr | 2019 | Congenital Lung Malformations: Unresolved Issues and Unanswered Questions.
6. 32348326 | Hernandez-Gonzalez I | PLoS One | 2020 | Clinical heterogeneity of Pulmonary Arterial Hypertension associated with variants in TBX4.
7. 31761294 | Kariminejad A | Am J Hum Genet | 2019 | Homozygous Null TBX4 Mutations Lead to Posterior Amelia with Pelvic and Pulmonary Hypoplasia.
8. 31779656 | Barazzone-Argiroffo C | Orphanet J Rare Dis | 2019 | New insights on congenital pulmonary airways malformations revealed by proteomic analyses.
9. 27770446 | Ma L | J Pathol | 2017 | The role of genetics in pulmonary arterial hypertension.
10. no PMID (PMC7123513) | Gould S | Fetal and Neonatal Pathology | 2007 | The Respiratory System.
11. no PMID (PMC6876491) | no author listed | Eur J Hum Genet | 2019 | Abstracts from the 52nd European Society of Human Genetics (ESHG) Conference: Oral Presentations.
12. no PMID (PMC10198253) | no author listed | Eur J Hum Genet | 2023 | Abstracts from the 55th European Society of Human Genetics (ESHG) Conference: e-Posters.
13. 41188416 | no author listed | Eur J Hum Genet | 2025 | Abstracts from the 58th European Society of Human Genetics (ESHG) Conference: ePosters.
14. no PMID (PMC11627200) | no author listed | Eur J Hum Genet | 2024 | Abstracts from the 57th European Society of Human Genetics (ESHG) Conference: Hybrid Posters.

## URLs read
- Title-phrase searches for papers 1-13 (resultType=core, format=json), at `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...`
- Page 1 of acinar dysplasia AND FGF10 (resultType=lite, pageSize=50, cursorMark=*): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22acinar%20dysplasia%22%20AND%20FGF10&resultType=lite&format=json&pageSize=50&cursorMark=*`
- Page 2, using the cursor from page 1: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22acinar+dysplasia%22+AND+FGF10&cursorMark=AoIIP4ymNig0MDE3NDQ1MA%3D%3D&resultType=lite&pageSize=50&format=json`

I could not retrieve the Karolak et al. 2019 full text from any of the four sources, so I have no FGF10 case data to report. Nothing below comes from the paper itself, and I have not filled the gaps from memory.

**Source results (all permanent failures, so re-sending these URLs would fail the same way):**

1. `https://www.cell.com/ajhg/fulltext/S0002-9297(18)30461-0`: HTTP 403 Forbidden.
2. `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6369446/fullTextXML`: HTTP 500 Internal Server Error. You allowed one retry, but I did not make it because a 500 is not among the statuses I am permitted to retry. If you want it retried, ask and I will.
3. `https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC6369446&blobtype=pdf`: HTTP 403 Forbidden.
4. `https://europepmc.org/backend/ptpmcrender.fcgi?acc=PMC6369446&blobtype=image&blobname=mmc5.pdf`: HTTP 403 Forbidden. This is the supplementary file, so it would not have covered the main-text items anyway.

**Not attempted:** I did not fetch the PubMed record (PMID 30639323) or the DOI landing page (10.1016/j.ajhg.2018.12.010). Their abstracts would not contain the per-individual FGF10 details you need, and I did not want to pull pages you had not listed.

**Ways forward:**
- Paste the relevant Results text, Table 1 or Table 2, and the supplementary tables from a browser where you have access. I can then extract items (a) through (e) from that text and mark quotes and paraphrase as you asked.
- Or give me another URL to try, such as a publisher mirror or an institutional repository copy.

Nearly done collecting. Last step before writing: looking up the ontology IDs (HPO, GO, CL, UBERON, NCIT, CHEBI) so every ID in the report comes from a source I checked.

**Scope note / interpretation:** This report covers **MONDO:0600017 — acinar dysplasia caused by mutation in *FGF10*** (synonyms "FGF10 acinar dysplasia", "FGF10 related acinar dysplasia"), the *FGF10*-attributed subtype of congenital pulmonary **acinar dysplasia (AcDys)**. The causal gene is **FGF10** (fibroblast growth factor 10, HGNC:3666, 5p12). Two caveats on evidence retrieved in this session: (1) the full text of the single most important primary paper (Karolak et al. 2019, AJHG) could not be retrieved — PMC, Cell Press and the Europe PMC XML endpoint all refused automated access — so *FGF10* case-level detail from that paper is given here as abstract-level statements plus verbatim secondary citations from two papers I *did* read in full (Wade et al. 2022; Bzdega & Karolak 2022), and is labelled as such; (2) several template sections (environmental/infectious etiology, protective factors, metabolomics, zoonosis) have no disease-specific literature and are marked **Not applicable / not available**.

---

# 1. Disease Information

## Overview

Acinar dysplasia (AcDys) is a lethal congenital diffuse developmental lung disorder in which the lung arrests at the pseudoglandular stage, so that gas-exchanging acini never form. Mondo defines the parent term as "A lethal, developmental lung malformation resulting in neonatal respiratory insufficiency," characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage, and attributes it to mutations in *FGF10*, *FGFR2* or *TBX4* (Mondo record for MONDO:0600016, retrieved via the SAIL Databank concept-library ontology API; mirrored on the [NORD/Mondo page](https://rarediseases.org/mondo-disease/acinar-dysplasia/)). MONDO:0600017 is the gene-specific child term, defined as "Any acinar dysplasia in which the cause of the disease is a mutation in the FGF10 gene."

The entity was first described by Rutledge and Jensen in 1986 (PMID 3793091, Hum Pathol 17(12):1290–1293): "A term neonate died of unrelenting respiratory distress several hours after birth," with lungs showing "deranged air spaces lined by ciliated bronchial epithelium, without development of alveoli," which the authors attributed to "an alteration in the epithelial-mesenchymal interactions during development" (verbatim, Europe PMC abstract record).

A contemporary clinical summary (Oneto & Poppiti 2019, PMID 31641660, PMCID PMC6771452, Autops Case Rep 9(4):e2019119) describes AcDys as "characterized by pulmonary hypoplasia and arrest in the pseudoglandular stage of development," "resulting in the absence of functional gas exchange," notes "a relationship with the disruption of the TBX4-FGF10 pathway has been described," that "There are no definitive antenatal diagnostic tests," and that "It is a diagnosis of exclusion from other diffuse embryologic lung abnormalities" (all verbatim).

In the molecular era, AcDys is classified with congenital alveolar dysplasia (CAD) and primary pulmonary hypoplasia (PH) under **lethal lung developmental disorders (LLDD)**, a group whose shared molecular basis is disruption of **TBX4–FGF10–FGFR2** epithelial–mesenchymal signaling (Vincent et al. 2019, PMID 31189067, PMCID PMC6888654, Am J Respir Crit Care Med 200(9):1093–1101: "disruption of the TBX4-FGF10-FGFR2 epithelial-mesenchymal signaling pathway has been reported"; verbatim).

## Key identifiers

| Resource | Identifier | Source retrieved |
|---|---|---|
| Mondo (this disease) | **MONDO:0600017** — "acinar dysplasia caused by mutation in FGF10" | SAIL concept-library ontology API node MONDO:0600017 |
| Mondo (parent) | **MONDO:0600016** — "acinar dysplasia" (synonym "AcDys") | SAIL concept-library node MONDO:0600016 |
| Mondo (siblings) | MONDO:0600018 (*FGFR2*), MONDO:0600019 (*TBX4*) | same |
| Mondo (ancestors) | MONDO:0003847 (hereditary disease); category MONDO:0005087 (respiratory system disorder) | same |
| GARD | **GARD:0026298** (FGF10 subtype); GARD:0026297 (parent) | Mondo xrefs |
| MedGen / UMLS | MEDGEN:835348; **UMLS:C3872820** (on the parent term) | Mondo xrefs for MONDO:0600016 |
| ICD-11 Foundation | icd11.foundation:1890124170 (parent term) | Mondo xrefs |
| Gene OMIM | ***FGF10* = MIM 602115** | NCBI Gene 2255 record; MedlinePlus genetics page for FGF10 |
| HGNC | **HGNC:3666** | NCBI Gene 2255 ("Primary source HGNC:HGNC:3666") |
| NCBI Gene | **2255** | [NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/2255) |
| Ensembl | ENSG00000070193 | NCBI Gene 2255 cross-reference |
| UniProt | **O15520** (FGF10_HUMAN, 208 aa) | GeneCards/SWISS-MODEL repository entry for O15520 |

**Identifiers that could NOT be retrieved / do not appear to exist:** no disease-level OMIM number for *FGF10* acinar dysplasia was retrieved (the ALSG/LADD phenotype entries exist separately; an OMIM entry titled "PULMONARY HYPOPLASIA, PRIMARY — 265430" surfaced in search results but I did not retrieve its content). **No Orphanet (ORPHA) term for acinar dysplasia exists**: an ORDO search via the EBI OLS4 API returned zero hits for "acinar dysplasia" (nearest term ORDO:210122 "Congenital alveolar capillary dysplasia"), and the Mondo record carries no Orphanet xref. **No MeSH descriptor** was retrieved. A specific ICD-10 code was not retrieved.

## Synonyms

- FGF10 acinar dysplasia; FGF10 related acinar dysplasia (Mondo exact synonyms, MONDO:0600017)
- Parent-level: AcDys; congenital acinar dysplasia; "pulmonary acinar hypoplasia (PAH)" — the term used by Wade et al. 2022 (PMID 33967277) for the *FGF10*-deletion infant; "diffuse developmental disorder of the lung" (the histologic category used by Schütz et al. 2023, PMID 37560881)
- Historically: "acinar dysplasia: a new form of pulmonary maldevelopment" (Rutledge & Jensen 1986); a secondary clinical summary equates it with "type 0 of the adenomatoid disease of the lung" ([UCLouvain anesthesia summary](https://sites.uclouvain.be/anesthweekly/MRP_ENG/AcinarDysplasiaCongenital.html))

## Nature of the evidence base

Entirely **individual-patient / case-level**, not aggregated registry data. Every published *FGF10* case derives from autopsy or biopsy histopathology plus exome/genome sequencing in deceased or critically ill neonates, reported in case reports and small research cohorts (Karolak 2019 PMID 30639323; Wade 2022 PMID 33967277; Schütz 2023 PMID 37560881; Bzdęga 2025 PMID 40145339). There is no EHR-derived cohort, no disease registry and no population-level dataset for this entity. Oneto & Poppiti (PMID 31641660) state the incidence is unknown and underreported because autopsy is the only definitive diagnostic method.

---

# 2. Etiology

## Disease causal factors

**Primary cause: germline heterozygous loss-of-function alteration of *FGF10*** (SNVs or copy-number deletions), in most reported cases **in combination with additional non-coding regulatory variation** — i.e., the disorder as currently understood is not simple monogenic haploinsufficiency.

The pivotal cohort is Karolak et al. 2019 (PMID 30639323, PMCID PMC6369446, Am J Hum Genet 104(2):213–228). Abstract-level, verbatim: "We identified rare heterozygous copy-number variant deletions or single-nucleotide variants (SNVs) involving TBX4 (n = 8 and n = 2, respectively) or FGF10 (n = 2 and n = 2, respectively) in 16/26 (61%) individuals." The cohort comprised 26 deceased infants — 14 with acinar dysplasia, 2 with congenital alveolar dysplasia, 10 with other lethal lung hypoplasias. The authors' central claim, verbatim from the abstract: "complex compound inheritance of these pulmonary hypoplasias," supporting "the importance of TBX4-FGF10-FGFR2 epithelial-mesenchymal signaling in human lung organogenesis."

The compound-inheritance model is quoted verbatim by the systematic review I read in full (Bzdega & Karolak 2022, PMID 36124135, PMCID PMC9482362, PeerJ 10:e14003), citing Karolak 2019: **"all infants with lung disease and coding variants in the FGF10 gene also had at least one non-coding SNV"** — located in a lung-specific enhancer approximately 70 kb upstream of *TBX4* — and the review's conclusion: **"haploinsufficiency of FGF10 alone is not sufficient to induce AcDys or CAD."** The same review states: **"Recent studies have shown that 45% and 20% of AcDys, CAD, or PH is associated with heterozygous SNVs or CNVs involving TBX4 and FGF10, respectively"** (verbatim, citing Vincent 2019).

Karolak 2019's controls were individuals carrying overlapping 17q23.1q23.2 deletions **without** lung disease, in whom the enhancer SNVs were absent — the comparison that generates the two-hit inference.

## Genetic risk factors

- **Causal variants:** heterozygous *FGF10* nonsense, frameshift, start-loss and whole-/partial-gene deletions (see §4).
- **Modifier/second-hit variants:** non-coding SNVs in the lung-specific enhancer ~70 kb upstream of *TBX4* at 17q23.1q23.2 (Karolak 2019, via Bzdega & Karolak 2022 verbatim quotes). Note the important negative result from Wade et al. 2022 (PMID 33967277, read in full): in the LADD-affected index case they genotyped the 17q23.1q23.2 enhancer region and found eight of the Karolak non-coding variants, all in the *BCAS3* region, with minor allele frequencies 0.18–0.01, and concluded these "do not predispose to PAH when inherited with a FGF10 null allele" (verbatim; hedged in the original as "From our data, it seems as though"). Two variants from the Karolak *TBX4* case (rs35827636, rs192153557) were absent.
- **Allelic/pathway genes:** *TBX4* (upstream activator) and *FGFR2* (receptor) cause the sibling Mondo subtypes. A homozygous *FGFR2* variant causes AcDys with ectrodactyly: "a homozygous variant c.764G>A (p.Arg255Gln) in FGFR2 was reported in a neonate with AcDys accompanied by ectrodactyly" (verbatim, Bzdega & Karolak 2022; primary report Barnett et al. 2016, PMID 27323706, Hum Mutat 37(9):955–963, which describes the variant as "at least a partial loss-of-function mutation" contributing "to ectrodactyly and acinar dysplasia only in homozygosity").
- **Family history:** the strongest ascertainable risk factor — a parent or relative with LADD syndrome or ALSG. In Karolak 2019, the 5p12 deletions were "inherited from their parents with LADD syndrome who had no evidence of lung disease" (verbatim, Bzdega & Karolak 2022 restating Karolak).
- **Consanguinity:** relevant to the *FGFR2* subtype (consanguineous union, Barnett 2016), **not** to the *FGF10* subtype, which is dominant-acting.
- **Sex:** a possible female excess is reported for AcDys as a whole but is not established for the *FGF10* subtype (see §9).

## Environmental risk factors

**No environmental, toxic, occupational, infectious or lifestyle risk factor has been identified for this disease.** No CTD/TOXNET/EPA-sourced exposure association was retrievable. Reported cases arise after normal pregnancies in term infants (e.g., Wade 2022: "a normal full-term pregnancy," verbatim). Parental age, maternal exposures and prematurity are not implicated in any retrieved source.

## Protective factors

**None identified, genetic or environmental.** No protective allele, modifier allele or dietary/lifestyle factor has been reported. gnomAD-level data on *FGF10* loss-of-function tolerance were **not retrievable in this session** (see §4 gaps). The only relevant observation is the inverse: unaffected carriers exist in families (parents with LADD/ALSG and normal lungs — Karolak 2019 via Bzdega & Karolak 2022; Wade 2022's six surviving carriers), implying that the *absence* of the second hit is effectively protective. Karolak 2019's own control group — carriers of overlapping deletions without the enhancer SNVs and without lung disease — is the formal expression of this.

## Gene–environment interactions

No human G×E data exist. The only experimental evidence of a genotype–exposure interaction comes from a mouse model and concerns **hyperoxia**: Chao et al. 2017 (PMID 27770432, PMCID PMC5164852, J Pathol 241(1):91–103) report that *Fgf10*-deficient pups "died within 8 days of hyperoxic injury, with lethality starting at day 5" and that "Inflammation-induced FGF10 protein deficiency is associated with bronchopulmonary dysplasia (BPD)" (verbatim). This is a model-organism finding about postnatal oxygen injury on a reduced-*Fgf10* background, and is mechanistically adjacent to — not evidence for — a G×E effect in human AcDys, whose lesion is prenatal.

---

# 3. Phenotypes

Phenotype data derive from a small number of individuals: 4 *FGF10* cases in Karolak 2019 (2 CNV + 2 SNV), 1 infant in Wade 2022, 4 children in Schütz 2023, 1 individual in Escalante-Reyes 2026. **Frequencies below are therefore qualitative or expressed as n/N of reported cases, not population estimates.** Direct per-phenotype quality-of-life instrument data (EQ-5D, SF-36, PROMIS) do not exist for this disease; QoL statements are inferential from the clinical course.

## Core respiratory phenotype

| Phenotype | HPO term (retrieved via EBI OLS4) | Type | Onset | Severity | Course | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Pulmonary hypoplasia / acinar dysplasia | **HP:0002089** Pulmonary hypoplasia | Physical manifestation (histopathological) | Congenital (HP:0003577) | Severe | Fixed structural lesion | Defining; all reported cases | Karolak 2019 PMID 30639323; Wade 2022 PMID 33967277; Schütz 2023 PMID 37560881 |
| Neonatal respiratory distress | **HP:0002643** Neonatal respiratory distress | Clinical sign | Minutes–hours after birth | Severe | Rapidly progressive | ~All | Wade 2022: distress and central cyanosis within minutes of birth; Schütz 2023: "All children presented with postnatal respiratory failure" (verbatim) |
| Respiratory failure / insufficiency | **HP:0002878** Respiratory failure; **HP:0002093** Respiratory insufficiency | Clinical sign | Neonatal (HP:0003623) | Severe, refractory | Progressive | ~All | Schütz 2023 PMID 37560881 |
| Cyanosis | **HP:0000961** Cyanosis | Clinical sign | Neonatal | Severe | — | Reported | Wade 2022 PMID 33967277 |
| Hypoxemia (refractory) | **HP:0012418** Hypoxemia | Laboratory abnormality (blood gas) | Neonatal | Severe | Refractory to 100% O₂ | ~All | Wade 2022 (ventilation with 100% oxygen); UCLouvain clinical summary |
| Pulmonary hypertension (incl. PPHN) | **HP:0002092** Pulmonary arterial hypertension (OLS returned no distinct HPO term for "persistent pulmonary hypertension of the newborn") | Clinical sign / imaging | Day 1–2 of life, or later in childhood | Severe | Progressive | High | Wade 2022: echocardiogram on day 2 showed persistent pulmonary hypertension of the newborn; Schütz 2023: death at 12 y from "right heart failure related to severe pulmonary hypertension (PH)" (verbatim) |
| Interstitial pulmonary fibrosis | **HP:0002206** Pulmonary fibrosis; **HP:0006530** Abnormal pulmonary interstitial morphology | Physical manifestation (histopathology) | Neonatal to childhood | Moderate–severe | **Progressive** | 2/2 early deaths and the long-surviving child in Schütz 2023 | Schütz 2023: biopsies revealed "acinar dysplasia and interstitial fibrosis"; sequential biopsies "revealed alveolar simplification and progressive interstitial fibrosis" (verbatim) |
| Right ventricular failure | **HP:0001708** Right ventricular failure | Clinical sign | Childhood (late complication) | Fatal | Progressive | 1 reported (Schütz pt. died at 12 y) | Schütz 2023 PMID 37560881 |
| Neonatal death / death in infancy | **HP:0003811** Neonatal death; **HP:0001522** Death in infancy | Outcome | Hours–days | Lethal | — | Majority | Schütz 2023: "Two children died within the first 2 days of life" (verbatim); Wade 2022 (support withdrawn day 12) |

**Quality-of-life impact (respiratory):** for the lethal neonatal presentation, the entire lifespan is spent on invasive ventilatory support with no prospect of unassisted gas exchange; the practical impact is on family bereavement and decision-making around withdrawal of support rather than on measurable patient function. Langenstroer et al. 2013 (Am J Perinatol Rep 3(1):9–12, DOI 10.1055/s-0032-1329126) state, for AcDys generally, that there is no cure and treatment is supportive until the infant's death (search-level retrieval; I was unable to retrieve the PMID). For the attenuated phenotype described by Schütz 2023, the surviving child was "alive at age of six years, but still symptomatic" (verbatim) — implying chronic oxygen/medication dependence and activity limitation, though no instrument-based QoL score is published.

## Extra-pulmonary phenotype (the *FGF10* allelic spectrum: LADD/ALSG features)

*FGF10* loss-of-function classically causes LADD syndrome / ALSG; in families segregating an *FGF10* null allele, the lung-affected infant's relatives typically show these features, and some lung-affected probands show them too.

| Phenotype | HPO term | Frequency / note | Evidence |
|---|---|---|---|
| Lacrimal gland/duct aplasia, epiphora | **HP:0007656** Lacrimal gland aplasia; **HP:0000614** Abnormal nasolacrimal system morphology; **HP:0009926** Epiphora | Common in carrier relatives | Wade 2022: index case "has epiphora because of absent lacrimal ducts"; relative IV.4 had "lacrimal duct hypoplasia and absent salivary glands" (verbatim) |
| Salivary gland aplasia / xerostomia | **HP:0000217** Xerostomia (OLS returned no distinct HPO term for salivary gland aplasia/hypoplasia) | Common in carriers | Wade 2022 (absent parotid and submandibular glands, poor salivary flow) |
| Severe dental caries | **HP:0000670** Carious teeth | Index case lost primary teeth at age 5 (Wade 2022); 1/4 Schütz patients | Wade 2022; Schütz 2023: "One patient presented signs of severe dental caries suggestive for ALSG or LADD-syndrome" (verbatim) |
| Thumb hypoplasia / duplication | **HP:0009778** Short thumb (exact synonym "Hypoplastic thumb") | Reported | Wade 2022 (hypoplasia of the left thumb, supernumerary left thumb removed in infancy); Escalante-Reyes 2026 (hypoplasia of thumb phalanges) |
| Ear anomalies / hearing loss | **HP:0000378** Cupped ear | Part of the LADD spectrum (qualitative) | Bzdega & Karolak 2022 PMID 36124135 |
| Bifid uvula | **HP:0000193** Bifid uvula | 1 case; proposed as a new LADD feature | Wade 2022: "We suggest that bifid uvula may be a feature of LADD" (verbatim) |
| Esophageal atresia | **HP:0002032** Esophageal atresia | 1 case, with pulmonary hypoplasia | Escalante-Reyes 2026, PMID 41409311: "PH and EA were observed only in our index case" (verbatim) |
| Dextrocardia | **HP:0001651** Dextrocardia | 1 case (same individual) | Escalante-Reyes 2026 PMID 41409311 |
| Obstructive lung disease in adult carriers | **HP:0006510** Chronic pulmonary obstruction (exact synonym "Chronic obstructive pulmonary disease") | 12/12 ALSG carriers studied had reduced lung function | Klar 2011, PMID 21742743: "Patients with FGF10 haploinsufficiency have lung function parameters indicating COPD" (verbatim); mean FEV1/IVC 0.65 (80% predicted), 3.7% bronchodilator response |

**Inheritance/penetrance phenotype terms:** HP:0000006 Autosomal dominant inheritance; HP:0003829 Typified by incomplete penetrance; HP:0003828 Variable expressivity.

**Severity and progression summary:** the lung phenotype is bimodal — (a) a **lethal neonatal** form (hours to ~2 weeks of life; most cases), and (b) an **attenuated childhood interstitial lung disease** form with alveolar simplification and progressive fibrosis surviving years (Schütz 2023). The structural acinar lesion itself is fixed and non-progressive; the *fibrosis* and the *pulmonary hypertension* are progressive.

---

# 4. Genetic / Molecular Information

## Causal gene

**FGF10** — fibroblast growth factor 10. HGNC:3666; NCBI Gene **2255**; OMIM **602115**; Ensembl ENSG00000070193; UniProt **O15520** (208 aa). Cytogenetic location **5p12**; GRCh38 coordinates **chr5:44,300,247–44,389,420** (minus strand), GRCh37 chr5:44,300,349–44,389,522; MANE Select transcript **NM_004465.2** (all from the [ClinGen gene-dosage record for FGF10](https://search.clinicalgenome.org/kb/gene-dosage/FGF10), Dosage ID ISCA-24999, last evaluated 23 Feb 2022). The gene has **three exons** (Wade 2022, PMID 33967277). GeneCards gives the span as chr5:44,303,646–44,389,808 (86,163 bp), minus strand.

## Pathogenic variants reported in *FGF10*-related lethal/severe lung disease

| Variant | Type | Phenotype reported | Evidence |
|---|---|---|---|
| **c.526del (p.Met176Cysfs\*5)** | Frameshift | **LADD + acinar dysplasia** | Bzdega & Karolak 2022 Table 1, verbatim: "A heterozygous FGF10 variant c.526del (p.Met176Cysfs*5) has been identified in a patient with AcDys." (primary: Karolak 2019 PMID 30639323) |
| **c.577C>T (p.Arg193\*)** | Nonsense | **ALSG; congenital alveolar dysplasia; risk of COPD** | Bzdega & Karolak 2022 Table 1 (sources Entesarian 2005, Karolak 2019, Klar 2011): "the variant c.577C>T (p.Arg193*) ... was also found in a patient with CAD" (verbatim) |
| **5p12 deletions ~2.18 Mb and ~2.32 Mb** including *FGF10* | Contiguous CNV deletion | Severe lethal pulmonary hypoplasia in offspring; **inherited from parents with LADD who had no lung disease** | Bzdega & Karolak 2022 restating Karolak 2019 (verbatim): "patients with severe lethal PH were found to have a heterozygous deletion in 5p12 (∼2.18 Mb and ∼2.32 Mb in size)" |
| **NC_000005.9:g.44300489_44312646del (12,158 bp)**; NM_004465.1:**c.326–2014_\*4608del** | Intragenic deletion removing **two of the three *FGF10* exons** (the last two) | **LADD syndrome in 6 carriers + fatal pulmonary acinar hypoplasia in one infant** | Wade 2022, PMID 33967277, PMCID PMC8106901, Eur J Hum Genet 30(4):480–484; "removes two of the three exons of FGF10" (verbatim). **ACMG classification, verbatim: "The variant was classified pathogenic (1a) according to the ACMG/AMP guidelines."** ClinVar accession **SCV001548555**. Detected by genome sequencing (HiSeq2500, Manta caller), confirmed by allele-specific PCR |
| **c.2T>C p.(Met1Thr)** | Start-loss (LoF) | Esophageal atresia + pulmonary hypoplasia + thumb/lacrimal/salivary features; VACTERL-like | Escalante-Reyes 2026, PMID 41409311, PMCID PMC12707929, Mol Syndromol 17(4):423–433: "Whole exome sequencing identified a novel loss-of-function FGF10 variant: c.2T>C; p.(Met1Thr)" (verbatim) |
| **53 kb deletion removing exons 2 and 3** | Intragenic CNV | ALSG (extended pedigree); no lung disease reported | Entesarian 2005 (PMID 15654336), as summarized in Wade 2022 |

Allelic variants causing LADD/ALSG without reported lung disease (Bzdega & Karolak 2022 Table 1, verbatim HGVS as listed): c.467T>G (p.Ile156Arg), LADD (Milunsky 2006); c.409A>T (p.Lys137*), ALSG/LADD (Milunsky 2006); c.240A>C (p.Arg80Ser), ALSG (Entesarian 2007); c.413G>A (p.Gly138Glu), ALSG — de novo (Entesarian 2007); c.317G>T, LADD (Rohmann 2006); c.237G>A, ALSG (Seymen 2017); c.218T>G (p.Leu73Arg), ALSG (Rodrigo 2018); c.68_70del (p.Cys23del), risk of conotruncal defects (Zhou 2020).

**Variant class distribution** in the reported *FGF10* spectrum (my tally of Bzdega & Karolak 2022 Table 1 plus CNVs): roughly 5 missense, 2 nonsense, 1 frameshift, 1 in-frame deletion, 2 without a stated protein change, plus at least four distinct deletions (53 kb; 12.158 kb; 2.18 Mb; 2.32 Mb). **The two variants explicitly linked to lung phenotypes in that table are both truncating** (c.526del frameshift → AcDys; c.577C>T nonsense → CAD), as are the CNVs — consistent with a loss-of-function mechanism.

## Origin, classification, functional consequence

- **Germline, not somatic.** All reported variants are germline, either inherited from an affected (LADD/ALSG) parent or de novo. No somatic/COSMIC involvement; no mosaicism reported in any retrieved case.
- **ACMG/AMP classification:** only the Wade deletion has a published explicit classification (**pathogenic, criterion 1a**, ClinVar SCV001548555). **A systematic ClinVar extraction for *FGF10* was not performed in this session** — ClinVar's web interface was not retrievable; variant-level classification counts are therefore **not available here**.
- **Functional consequence: loss of function / haploinsufficiency.** ClinGen's dosage curation assigns *FGF10* a **haploinsufficiency score of 3 — "Sufficient Evidence for Haploinsufficiency (3)"** — with the HI disease recorded as **LADD syndrome (MONDO:0007872)**, and a **triplosensitivity score of 0 ("No Evidence for Triplosensitivity")**. Evidence PMIDs: 15654336 (Entesarian 2005), 16630169 (Milunsky 2006), 19102732 (Scheckenbach 2008). Entesarian et al. 2005 (PMID 15654336, Nat Genet 37(2):125–127) stated it first: "We suggest that haploinsufficiency for FGF10 during a crucial stage of development results in ALSG" (verbatim). Wade 2022 infer that the deletion transcript "would likely undergo NMD" while leaving the transcription start site intact.
- **Critically:** haploinsufficiency alone appears insufficient for the lung phenotype — Bzdega & Karolak 2022, verbatim: "haploinsufficiency of FGF10 alone is not sufficient to induce AcDys or CAD." Note that LADD can also be caused by *gain*-of-function-type kinase-domain changes in the receptors *FGFR2*/*FGFR3* (Rohmann 2006, PMID 16501574: "We identified heterozygous mutations in the tyrosine kinase domains of the genes encoding fibroblast growth factor receptors," verbatim), so the LADD phenotype is not mechanistically uniform.

## Modifier genes and regulatory modifiers

- **The *TBX4* lung-specific enhancer at 17q23.1q23.2** (~70 kb upstream of *TBX4*) is the principal proposed modifier: non-coding SNVs there co-occurred with every *FGF10* coding variant in lung-affected infants and were absent in deletion-carrying controls without lung disease (Karolak 2019 PMID 30639323, as quoted verbatim by Bzdega & Karolak 2022). Caveat: Wade 2022 found eight such *BCAS3*-region variants in a LADD-only carrier and concluded they "do not predispose to PAH when inherited with a FGF10 null allele" (verbatim) — so the specific modifier alleles remain unresolved.
- **Trans-acting unknowns:** Wade 2022, verbatim: **"The variable phenotypic expressivity of FGF10 haploinsufficiency from relatively benign to lethal is likely due to variation at other genetic loci"** and "other inherited factors could be required for these FGF10 variants to result in PAH." Escalante-Reyes 2026, verbatim: "a yet unidentified second hit is likely necessary." Bzdega & Karolak 2022: "It is also possible that variable expressivity of FGF10 variants results from other cis or trans genetic variants" (verbatim).
- **Candidate downstream mediator:** *TMEM100*. Karolak et al. 2022 (PMID 35648090, PMCID PMC9163642, Am J Respir Cell Mol Biol 66(6):694–697) is titled "Transcriptome and Immunohistochemical Analyses in TBX4- and FGF10-Deficient Lungs Imply TMEM100 as a Mediator of Human Lung Development." Bzdęga et al. 2025 (PMID 40145339, Am J Med Genet A 197(8):e64071) state verbatim that earlier work in "TBX4-, FGF10-, or FOXF1-deficient LLDD lungs revealed decreased expression of TMEM100 at the transcriptomic and immunohistochemical levels," and report in four new LLDD patients (ACDMPV n=2, AcDys n=1, PH n=1; *FOXF1* n=2 or *TBX4* n=2) "a significant reduction in TMEM100, TBX4, and FOXF1 expression" (verbatim). **Note the important limitation: the four new patients in that 2025 paper carried *FOXF1* or *TBX4* variants, not *FGF10* variants.**

## Epigenetic information

**Not available.** No DNA-methylation, histone-modification or chromatin study of *FGF10*-related acinar dysplasia was retrieved (no ENCODE/Roadmap/DiseaseMeth-based disease-specific finding). The relevant regulatory biology that *has* been studied is **cis-regulatory sequence variation** (the *TBX4* lung enhancer), not epigenetic marks. One adjacent chromatin dataset exists: Karolak et al. 2021 (PMID 33478486, PMCID PMC7818749, Respir Res 22(1):26) performed TBX2/TBX4 ChIP-seq in human fetal lung fibroblasts (IMR-90), identifying "14,322 and 1,862 sites strongly-enriched for binding of TBX2 and TBX4, respectively," "43.95% and 18.79% of which are located in the gene promoter regions," with binding "enriched around and within FOXF1 and its antisense long noncoding RNA FENDRR" (all verbatim).

## Chromosomal abnormalities

- **5p12 contiguous-gene deletions** encompassing *FGF10*: ~2.18 Mb and ~2.32 Mb (Karolak 2019, via Bzdega & Karolak 2022); intragenic 53 kb and 12.158 kb deletions (Entesarian 2005; Wade 2022).
- **17q23.1q23.2 deletions** (recurrent and non-recurrent, ~2 Mb) removing *TBX4* **and the lung-specific enhancer** — relevant to the *TBX4* sibling subtype and to the modifier locus; Karolak 2019 abstract notes these deletions "also remove a lung-specific enhancer."
- No aneuploidy, translocation or inversion is associated with this disease. A chromosome 17q23.1-q23.2 deletion syndrome case with severe neonatal pulmonary hypertension has since been reported (Wu et al. 2026, BMC Pediatr, PMID 41987093 — title-level retrieval only).

## Population allele frequencies — gap

**Not retrieved.** gnomAD, 1000 Genomes, TOPMed and dbSNP allele frequencies for the specific *FGF10* variants could not be obtained in this session. The only frequency data retrieved are for the *modifier* candidates: the eight 17q23 non-coding variants genotyped by Wade 2022 had MAFs between 0.18 and 0.01. All disease-causing *FGF10* variants are described as "rare" in the source literature (Karolak 2019, verbatim: "rare heterozygous copy-number variant deletions or single-nucleotide variants").

---

# 5. Environmental Information

- **Environmental factors:** None identified. No toxin, radiation, pollution or occupational exposure has been linked to *FGF10*-related acinar dysplasia in any retrieved source. The only exposure with experimental relevance in a reduced-*Fgf10* background is **postnatal hyperoxia** in mice (Chao 2017, PMID 27770432) — not a human risk factor for this disease, and acting postnatally rather than on acinar formation.
- **Lifestyle factors:** Not applicable. No smoking, diet, alcohol or exercise association exists for the congenital disease. Tangentially, *FGF10* genotype interacts with smoking at the level of adult airway disease: Smith et al. 2018 (PMID 29339516, PMCID PMC5798356, PNAS 115(5):E974–E981) report that a central airway branch variant was associated with COPD in smokers and with "genetic polymorphisms within the" *FGF10* region (verbatim fragment), and Klar 2011 (PMID 21742743) documents obstructive physiology in *FGF10*-haploinsufficient adults. These speak to the adult end of the *FGF10* phenotypic spectrum, not to acinar dysplasia.
- **Infectious agents:** **Not applicable.** No pathogen is implicated in causation or triggering.

---

# 6. Mechanism / Pathophysiology

## Ordered causal chain

1. **A germline heterozygous loss-of-function *FGF10* lesion** (truncating SNV, start-loss, or intragenic/contiguous 5p12 deletion) **reduces the functional *FGF10* gene dosage to ~50%** — *demonstrated* (Entesarian 2005 PMID 15654336; Wade 2022 PMID 33967277; ClinGen haploinsufficiency score 3). For the 12-kb two-exon deletion, loss of the mature transcript via nonsense-mediated decay is *inferred* (Wade 2022).
2. **In most lung-affected infants, a second, non-coding hit is additionally present** — one or more SNVs in the lung-specific enhancer ~70 kb upstream of *TBX4* at 17q23.1q23.2 — which **further reduces *TBX4*-driven transcriptional input into the pathway**. This step is *inferred from co-occurrence statistics plus a control comparison*, not from a direct functional assay I could verify: "all infants with lung disease and coding variants in the FGF10 gene also had at least one non-coding SNV" (verbatim, Bzdega & Karolak 2022 citing Karolak 2019). Wade 2022's negative genotyping result means **the identity of the required second hit should be regarded as unresolved**.
   - *Branch point:* with the *FGF10* coding lesion **alone**, the outcome is the mild branch — LADD syndrome or ALSG, with normal or mildly obstructive lungs (Karolak 2019's deletion-transmitting parents "had no evidence of lung disease"; Klar 2011's carriers had COPD-range spirometry). With coding lesion **plus** sufficient additional pathway impairment, the outcome is the lethal branch.
3. **Reduced TBX4 input lowers mesenchymal *FGF10* transcription further**, compounding step 1. In chick, "Tbx4 expression induced Fgf10 transcription and lung bud formation," and in mouse "decreased Tbx4 and Tbx5 levels suppress Fgf10 expression in developing murine lung" (both from the Karolak 2023 TBX4 review, PMID 36367783, PMCID PMC10111992) — *demonstrated in model organisms*, extrapolated to human.
4. **Insufficient FGF10 protein is secreted by the distal lung mesenchyme.** FGF10 is normally "expressed dynamically in the mesenchyme adjacent to the distal buds" (verbatim, Bellusci et al. 1997, PMID 9428423, Development 124(23):4867–4878) — *demonstrated* in mouse.
5. **FGF10 fails to engage epithelial FGFR2b** (the IIIb splice isoform) in a heparan-sulfate–dependent ternary complex, so **FGF receptor signaling in the distal airway epithelium is not activated** (GO:0008543 fibroblast growth factor receptor signaling pathway; GO:0005111 type 2 fibroblast growth factor receptor binding; GO:0060638 mesenchymal–epithelial cell signaling; GO:0008201 heparin binding; CHEBI:28815 heparan sulfate). The ligand–receptor requirement is *demonstrated* by the receptor knockout: De Moerlooze et al. 2000 (Development 127:483–492; PMID not retrieved in this session) concluded there is "a key role for fibroblast growth factor receptor 2(IIIb) in mesenchymal-epithelial signalling during early organogenesis" (verbatim from the abstract as retrieved via search), and *Fgfr2b*-null mice show lung agenesis. Human genetic confirmation: homozygous partial-LoF *FGFR2* p.Arg255Gln causes AcDys (Barnett 2016, PMID 27323706).
6. **Distal epithelial tip progenitors fail to proliferate and amplify**, so **bud outgrowth and iterative branching stop** (GO:0060441 epithelial tube branching involved in lung morphogenesis, synonym "lung branching morphogenesis"; GO:0060449 bud elongation involved in lung branching; GO:0050679 positive regulation of epithelial cell proliferation). *Demonstrated* in mouse: "localized sources of FGF10 in the mesoderm regulate endoderm proliferation and bud outgrowth" (verbatim, Bellusci 1997); and dosage-dependently: "FGF10 plays a pivotal role in maintaining epithelial progenitor cell proliferation" (verbatim, Ramasamy et al. 2007, PMID 17560563, PMCID PMC3714306, Dev Biol 307(2):237–247).
7. **Branching arrests at the pseudoglandular stage (~8–16 weeks' gestation)**, leaving irregular bronchiolar-type tubules lined by columnar/ciliated epithelium embedded in abundant mesenchyme (UBERON:0008874 pulmonary acinus; UBERON:0002187 terminal bronchiole; UBERON:0004883 lung mesenchyme). *Demonstrated* in human histopathology: "deranged air spaces lined by ciliated bronchial epithelium, without development of alveoli" (verbatim, Rutledge & Jensen 1986, PMID 3793091); "a reduction in the number of large and small bronchi, bronchioles and an absence of alveoli, indicating a severe degree of PAH" (verbatim, Wade 2022).
8. **Consequent failure of the downstream differentiation and lineage programmes**: alveolar type II cell specification and alveolar/vascular/smooth-muscle co-development do not proceed (GO:0060510 type II pneumocyte differentiation; GO:0060487 lung epithelial cell differentiation; GO:0048286 lung alveolus development; CL:0002063 pulmonary alveolar type 2 cell; CL:0002062 pulmonary alveolar type 1 cell; CL:0002591 smooth muscle cell of the pulmonary artery). *Demonstrated* in the mouse hypomorph: reduced TTF1⁺ and SP-B⁺ cells, reduced epithelial proliferation, reduced canonical Wnt activation, and the conclusion that FGF10 coordinates "alveolar smooth muscle cell formation and vascular development" (Ramasamy 2007, PMID 17560563); Chao 2017 adds "Deficient AECII cells could be an additional complication" (verbatim, PMID 27770432).
9. **Branch to vascular pathology:** the same arrest leaves the pulmonary vascular bed hypoplastic and abnormally muscularized, which **produces fixed, high pulmonary vascular resistance** → **persistent pulmonary hypertension of the newborn** (HP:0002092; UBERON:0002012 pulmonary artery). *Demonstrated clinically*: echocardiographic PPHN on day 2 (Wade 2022). *Candidate molecular link, partly demonstrated*: loss of **TMEM100**, a lung-endothelium-enriched gene, is reduced at transcript and protein level in TBX4-/FGF10-deficient LLDD lungs (Karolak 2022, PMID 35648090; Bzdęga 2025, PMID 40145339).
10. **No gas-exchange surface exists** → refractory hypoxemia unresponsive to 100% oxygen, inhaled nitric oxide and ECMO → **respiratory failure and death within hours to days** (HP:0002878, HP:0003811). Oneto & Poppiti 2019, verbatim: "resulting in the absence of functional gas exchange."
11. **Alternative (attenuated) terminal branch:** where some acinar development occurs, the infant survives the neonatal period and the lesion evolves into **childhood interstitial lung disease with alveolar simplification and progressive interstitial fibrosis**, then **pulmonary hypertension and right ventricular failure** years later (HP:0002206, HP:0001708). *Demonstrated*: Schütz 2023 (PMID 37560881) — "Sequential biopsies of the child with survival until the age of 12 years revealed alveolar simplification and progressive interstitial fibrosis" (verbatim), with death from "right heart failure related to severe pulmonary hypertension" (verbatim).

## Mechanism detail by category

**Molecular pathways.** The core axis is **TBX4 → FGF10 → FGFR2b**, an epithelial–mesenchymal signaling loop in early lung organogenesis (Vincent 2019, PMID 31189067; Wade 2022, verbatim: "defective terminal branching of salivary and lacrimal glands and pulmonary acini, regulated by the TBX4-FGF10-FGFR2 pathway"). Downstream of FGFR2b: canonical **FGF/RAS–MAPK** and **PI3K-AKT** signaling (KEGG/Reactome FGFR cascade — pathway database entries were not individually retrieved in this session). FGF10 dosage also feeds **canonical Wnt** signaling in the epithelium (Ramasamy 2007: reduced "activation of the canonical Wnt signaling"). Cross-talk with the **SHH–FOXF1** axis and with *FOXF1/FENDRR* is supported by ChIP-seq (Karolak 2021, PMID 33478486, verbatim: TBX2/TBX4 binding "may directly interact with the SHH-FOXF1 signaling," and "disruption of this crosstalk during morphogenesis can play a substantial role in etiology of lung developmental disorders"). A separate review describes TBX4 orchestrating morphogenesis via a SOX9–FGF10–BMP pathway (retrieved at search level only).

**Cellular processes.** Failure of distal epithelial progenitor **proliferation** and **amplification**; failure of **chemotactic bud outgrowth**; failure of **epithelial differentiation** into alveolar lineages; failure of parabronchial **smooth-muscle** and **vascular** lineage formation; in the attenuated form, secondary **fibroproliferation** (interstitial fibrosis). Apoptosis, autophagy and inflammation are **not** reported as primary mechanisms in this disease.

**Protein dysfunction.** FGF10 (O15520) is a secreted, heparan-sulfate–dependent FGFR2b-specific ligand (GO:0005576 extracellular region; GO:0005104 fibroblast growth factor receptor binding). The disease mechanism is **quantitative loss of a secreted ligand** — not misfolding, aggregation or dominant-negative action. Truncating variants and whole-/partial-gene deletions remove the protein; the start-loss c.2T>C p.(Met1Thr) abolishes translation initiation (Escalante-Reyes 2026, PMID 41409311). A crystal structure of the FGF10–FGFR2b complex exists (PDB **1NUN**, retrieved via annotation databases).

**Metabolic and biochemical abnormalities.** **Not applicable** — this is a developmental signaling disorder, not a metabolic one. No enzyme deficiency, ion-channel defect or metabolite abnormality is reported. No HMDB/BRENDA-level finding exists. The only relevant biochemical cofactor requirement is heparan sulfate for ternary-complex assembly (CHEBI:28815).

**Immune system involvement.** **No primary role.** No autoimmunity or immunodeficiency. The only immune-adjacent datum is from the mouse BPD model, where "Inflammation-induced FGF10 protein deficiency is associated with bronchopulmonary dysplasia" (verbatim, Chao 2017, PMID 27770432) — i.e. inflammation *suppressing* FGF10, in a different disease context.

**Tissue damage mechanisms.** The neonatal lesion is **failed morphogenesis**, not tissue destruction — there is no necrosis, ischemia or oxidative injury as a primary event. In the attenuated form, **interstitial fibrosis** is the tissue-damage mechanism and it is progressive (Schütz 2023, PMID 37560881; see also Griese et al. 2024, Thorax, "Pulmonary fibrosis may begin in infancy", PMID 39153860 — title-level retrieval). Hyperoxia and ventilator exposure are plausible secondary injuries in survivors but were not quantified in any retrieved source.

**Molecular profiling.**
- *Transcriptomics:* human LLDD lung transcriptome analysis in **TBX4- and FGF10-deficient lungs** identified TMEM100 as a candidate mediator (Karolak 2022, PMID 35648090). I could not retrieve the gene lists or sample counts — the journal full text returned HTTP 403. qPCR in four further LLDD lungs showed "a significant reduction in TMEM100, TBX4, and FOXF1 expression" (verbatim, Bzdęga 2025, PMID 40145339), though those patients were *FOXF1*/*TBX4*-mutant.
- *Chromatin/ChIP-seq:* Karolak 2021 (PMID 33478486) as above.
- *Proteomics, metabolomics, lipidomics, single-cell, spatial transcriptomics, multi-omics integration, CRISPR/RNAi screens:* **No disease-specific data retrieved.** Adjacent work exists for other congenital lung malformations (e.g., Barazzone-Argiroffo 2019, PMID 31779656, proteomics of congenital pulmonary airway malformations; Li 2024, PMID 39026356, bulk + single-cell RNA-seq in type II CPAM) but none for *FGF10* acinar dysplasia.
- *Immunohistochemistry:* reduced TMEM100 protein in TBX4-/FGF10-deficient lungs (Karolak 2022; Bzdęga 2025).

**A critical species caveat on the whole mechanism.** The FGF10-as-branching-morphogen model is a mouse model. Danopoulos et al. 2019 (PMID 30357827, PMCID PMC6342657, J Pathol 247(2):254–265) found that in human fetal lung explants "FGF10 caused the human explants to expand and form cysts" "as opposed to inducing epithelial branching as seen in the mouse," concluding "their functional roles may differ substantially" (all verbatim). Danopoulos et al. 2019 (PMID 30930931, PMCID PMC6423913, Front Genet 10:170) state FGF10 "is considered the main morphogen driving lung branching morphogenesis in rodents" but that "there is no evidence of a causative role for FGF10 or these SNPs in human lung development" (verbatim) and that "We and others have shown divergent roles for FGF10 in mouse lung development and early human lung development" (verbatim). **Steps 5–8 above should therefore be read as strongly supported in mouse and supported in humans by genetics and histopathology, but not mechanistically demonstrated in human lung.**

**Suggested GO / CL terms.** Processes: GO:0030324 lung development; GO:0060425 lung morphogenesis; GO:0060441 epithelial tube branching involved in lung morphogenesis; GO:0060449 bud elongation involved in lung branching; GO:0048286 lung alveolus development; GO:0060487 lung epithelial cell differentiation; GO:0060510 type II pneumocyte differentiation; GO:0050679 positive regulation of epithelial cell proliferation; GO:0008543 fibroblast growth factor receptor signaling pathway; GO:0060638 mesenchymal-epithelial cell signaling; GO:0032808 lacrimal gland development; GO:0007435 salivary gland morphogenesis; GO:0060173 limb development. Molecular function: GO:0005104 fibroblast growth factor receptor binding; GO:0005111 type 2 fibroblast growth factor receptor binding; GO:0008201 heparin binding. Component: GO:0005576 extracellular region. Cell types: CL:0000082 epithelial cell of lung; CL:0002063 pulmonary alveolar type 2 cell; CL:0002062 pulmonary alveolar type 1 cell; CL:0002553 fibroblast of lung; CL:0008019 mesenchymal cell; CL:0002591 smooth muscle cell of the pulmonary artery; CL:1001567 lung endothelial cell; CL:0002633 respiratory basal cell.

---

# 7. Anatomical Structures Affected

## Organ level

- **Primary organ: lung (UBERON:0002048)** — bilateral, diffuse. The lesion is defined by failure of the **pulmonary acinus (UBERON:0008874)**.
- **Secondary / complication organs:** **pulmonary artery and pulmonary vascular bed (UBERON:0002012)** — pulmonary hypertension; **heart right ventricle (UBERON:0002080)** — cor pulmonale/right ventricular failure in longer survivors (Schütz 2023, PMID 37560881).
- **Other organs in the *FGF10* allelic spectrum:** **lacrimal gland (UBERON:0001817)**, **saliva-secreting gland (UBERON:0001044)**, teeth, external ear, **manual digit 1 / thumb (UBERON:0001463)**, and in one case **esophagus (UBERON:0001043)** (Escalante-Reyes 2026, PMID 41409311). Rutledge & Jensen's original report also noted kidney abnormalities; a secondary clinical summary lists cardiac and renal anomalies as often associated with AcDys ([UCLouvain summary](https://sites.uclouvain.be/anesthweekly/MRP_ENG/AcinarDysplasiaCongenital.html)).
- **Body systems:** respiratory (primary); cardiovascular (secondary, pulmonary vascular + right heart); integumentary/exocrine glandular and skeletal/limb (allelic LADD features); digestive (rare).
- **Notably spared:** in the Wade 2022 autopsy, verbatim, "No abnormalities were identified in any other organ."

## Tissue and cell level

- **Tissues:** distal **respiratory epithelium** (the directly signal-deprived compartment, expressing FGFR2b); **lung mesenchyme (UBERON:0004883)** (the FGF10 source compartment, which is itself abundant and relatively preserved in AcDys histology); **pulmonary vascular tissue**; interstitial connective tissue (fibrosis in survivors).
- **Cell populations:** distal epithelial tip progenitors (CL:0000082 epithelial cell of lung); alveolar type II cells (CL:0002063) and type I cells (CL:0002062), which fail to be specified; lung fibroblasts (CL:0002553) and the lipofibroblast lineage (nearest CL term returned by OLS: CL:4028004 alveolar type 1 fibroblast cell, with "lipofibroblast" as a broad synonym); parabronchial/pulmonary-artery smooth muscle cells (CL:0002591); lung endothelial cells (CL:1001567). Mouse evidence for the epithelial progenitor and smooth-muscle/vascular lineage failures: Ramasamy 2007 (PMID 17560563); for AT2 deficiency: Chao 2017 (PMID 27770432).
- **Airway structures present but reduced:** bronchi, **bronchioles (UBERON:0002186)**, **terminal bronchioles (UBERON:0002187)** — "a reduction in the number of large and small bronchi, bronchioles and an absence of alveoli" (verbatim, Wade 2022); **alveoli of lung (UBERON:0002299)** absent. **Lung bud (UBERON:0000118)** is the developmental structure at which the pathway acts; **trachea (UBERON:0003126)** forms normally even in *Fgf10*-null mice.

## Subcellular level

- **Extracellular region (GO:0005576)** — the site of the primary defect: a secreted ligand fails to reach its receptor; heparan-sulfate proteoglycans of the extracellular matrix are required cofactors.
- **Plasma membrane** — FGFR2b receptor complex (receptor-level signal initiation).
- No mitochondrial, lysosomal, nuclear-envelope or ER-stress compartment pathology is reported. The relevant nuclear event is downstream transcriptional failure, not a structural organelle defect.

## Localization and lateralization

**Bilateral and diffuse**, affecting both lungs and all lobes symmetrically — this is a global developmental arrest, not a focal or lateralized malformation. Oneto & Poppiti 2019 describe the arrest as halting bilaterally during the pseudoglandular stage. This bilateral diffuseness is a key discriminator from focal congenital lung malformations (CPAM, sequestration).

---

# 8. Temporal Development

## Onset

- **Pathogenic onset: embryonic/fetal**, during the **pseudoglandular stage, ~8–16 weeks' gestation** (Oneto & Poppiti 2019, PMID 31641660; secondary summaries describe the term lung as resembling the 16-week pseudoglandular phase). HPO: **HP:0003577 Congenital onset**.
- **Clinical onset: immediately at birth.** "respiratory distress and central cyanosis within minutes of birth" (Wade 2022, paraphrase of the case description); "All children presented with postnatal respiratory failure" (verbatim, Schütz 2023). HPO: **HP:0003623 Neonatal onset**.
- **Onset pattern: acute** at birth, superimposed on a fixed congenital structural lesion. Infants are typically **term** (Wade 2022: "a normal full-term pregnancy"; a secondary summary states 80% of AcDys cases are full-term babies) — an important diagnostic clue, since respiratory failure of this severity in a term infant is not explained by prematurity.

## Progression

- **Stages:** for the lethal form the course is effectively single-stage — presentation, escalation of support, death. For the attenuated form (Schütz 2023), a staged course is documented: (i) neonatal respiratory failure; (ii) chronic childhood interstitial lung disease with alveolar simplification; (iii) progressive interstitial fibrosis; (iv) severe pulmonary hypertension and right heart failure (end-stage).
- **Progression rate: bimodal and variable.** Rapid/fulminant in most: "Two children died within the first 2 days of life" (verbatim, Schütz 2023); in Wade 2022 ventilator support was withdrawn on day 12. Slow in a minority: one patient survived to 12 years, another was alive and symptomatic at 6 years (Schütz 2023). For AcDys as a whole, a case-report review notes the longest reported survivor lived 2 months (Langenstroer 2013, AJP Rep 3(1):9–12, DOI 10.1055/s-0032-1329126; search-level retrieval).
- **Course pattern:** the structural lesion is **stable/fixed**; the clinical course is **progressive** (hypoxemia, fibrosis, pulmonary hypertension). Not episodic, not relapsing-remitting.
- **Duration:** lethal within hours to weeks in the classic form; **chronic lifelong** in the attenuated form, with the available cases suggesting death in later childhood.

## Patterns

- **Remission:** **none reported, spontaneous or treatment-induced.** No acinar development occurs after birth in this condition.
- **Critical periods:** the only biologically meaningful window for intervention is the **pseudoglandular stage of lung branching (~8–16 weeks' gestation)** — i.e., *in utero* and long before clinical presentation. This is why the practical "critical period" is reproductive: preconception/prenatal genetic counselling and testing in known-variant families. Postnatally, the relevant windows are (a) the first hours, for escalation-of-care and withdrawal decisions informed by a rapid molecular diagnosis, and (b) for the attenuated phenotype, the period before fibrosis becomes established — though no intervention is proven to alter it.

---

# 9. Inheritance and Population

## Epidemiology

- **Prevalence and incidence: unknown; no estimate exists for the *FGF10* subtype or for AcDys overall.** Oneto & Poppiti 2019 (PMID 31641660) state that the incidence of congenital acinar dysplasia is unknown and underreported, since autopsy is the only definitive diagnostic method. No Orphanet prevalence class, no GBD, SEER, CDC or WHO figure, and no registry estimate was retrievable. The disease is **ultra-rare**: the global published *FGF10* lung literature amounts to roughly a dozen individuals — 4 in Karolak 2019, 1 in Wade 2022, 4 in Schütz 2023, 1 in Escalante-Reyes 2026, plus scattered case reports.
- **Proportional contribution within AcDys:** the most useful quantitative anchor is Bzdega & Karolak 2022, verbatim: **"Recent studies have shown that 45% and 20% of AcDys, CAD, or PH is associated with heterozygous SNVs or CNVs involving TBX4 and FGF10, respectively"** (citing Vincent 2019). Karolak 2019 found *TBX4* or *FGF10* variants in **16/26 (61%)** of lethal lung hypoplasia cases, with *FGF10* accounting for 4 of those 16 (2 CNVs, 2 SNVs). A secondary clinical summary states a mutation in *TBX4*, *FGF10* or *FGFR2* is found in 65% of AcDys cases ([UCLouvain](https://sites.uclouvain.be/anesthweekly/MRP_ENG/AcinarDysplasiaCongenital.html)) — consistent in magnitude but not a primary source.

## Genetic parameters

- **Inheritance pattern: autosomal dominant** (*FGF10* is on 5p12; all GenCC submissions for *FGF10* record AD; ClinGen dosage HI score 3). **But the disease behaves as digenic/compound in practice** — the operative model is **complex compound inheritance** (Karolak 2019 title and abstract; Vincent 2019, verbatim: whole-exome and genome sequencing "has demonstrated their complex compound inheritance"). Transmission in reported families is from a **mildly affected (LADD/ALSG) parent**; de novo *FGF10* variants also occur (Milunsky 2006, verbatim: "A de novo missense mutation was found in exon 3 of FGF10 in a 3-year-old female (Family 1)"; the de novo c.413G>A ALSG case in Bzdega & Karolak 2022).
- **Penetrance: markedly incomplete for the lung phenotype** (HP:0003829). This is the single most striking genetic feature. In Wade 2022's four-generation family, seven individuals carried the same 12-kb *FGF10* deletion: **six had LADD with no lung disease, and only one — the infant IV.1 — had fatal pulmonary acinar hypoplasia** ("a further six affected individuals in the family had inherited the same deletion, including the infant affected with PAH," verbatim). Likewise the 5p12 deletions in Karolak 2019 were "inherited from their parents with LADD syndrome who had no evidence of lung disease." No numerical penetrance estimate for the lung phenotype has been published, but on the available pedigrees it is clearly **low** (on the order of 1 in 7 in the Wade family). Penetrance for the *glandular* (LADD/ALSG) phenotype appears high — Entesarian 2005: "we identified heterozygous mutations in FGF10 in all individuals with ALSG" (verbatim).
- **Expressivity: highly variable** (HP:0003828). Verbatim, Wade 2022: "The variable phenotypic expressivity of FGF10 haploinsufficiency from relatively benign to lethal is likely due to variation at other genetic loci." Verbatim, Bzdega & Karolak 2022: "both LADD syndrome and ALSG have a large variability of associated symptoms, even when patients are from the same family"; "observation of various phenotypes in a single family with the same FGF10 variant suggests a complex model of inheritance"; and on prediction: "making phenotype-genotype correlation challenging." Escalante-Reyes 2026 report the same within-family variability for c.2T>C: "The same variant was found in other family members with wide clinical variability" (paraphrase of abstract), with "PH and EA were observed only in our index case" (verbatim).
- **Genotype–phenotype correlation:** essentially **absent/unestablished**. The same variant class (and in Wade's family, the identical allele) yields outcomes from benign through LADD to lethal. One tentative severity gradient exists within the glandular phenotypes: "LADD patients present a more severe phenotype than individuals with ALSG" (verbatim, Bzdega & Karolak 2022), and ALSG has been postulated to be "a milder form of LADD and not a separate disease entity" (verbatim). A correlation *was* noted in MedlinePlus-level secondary material that ALSG-causing variants may be less disruptive than LADD-causing ones — but with the caveat that the same variant can cause either.
- **Genetic anticipation: not applicable** — this is not a repeat-expansion disorder, and no anticipation is reported.
- **Germline mosaicism: not reported** in any retrieved case.
- **Founder effects: none reported.** No population-specific *FGF10* founder allele was retrieved.
- **Consanguinity: not a factor for the *FGF10* subtype** (dominant-acting). Consanguinity *is* relevant to the *FGFR2* subtype (MONDO:0600018), where a homozygous variant arose in a consanguineous union (Barnett 2016, PMID 27323706).
- **Carrier frequency: not applicable in the recessive sense**; the relevant figure would be the population frequency of *FGF10* LoF alleles, which **I was unable to retrieve** (gnomAD inaccessible in this session). Reported variants are described as rare/novel.

## Population demographics

- **Ethnic/geographic distribution:** no population enrichment identified. Reported families come from New Zealand (Wade 2022, PMID 33967277), Germany (Schütz 2023, PMID 37560881), Spain (Escalante-Reyes 2026, PMID 41409311) and a multi-centre international cohort (Karolak 2019). No geographic clustering of specific variants was retrieved. Note that one secondary source described the Wade family as Dutch — the primary paper I read describes a New Zealand family; treat the secondary claim as an error.
- **Sex ratio:** for the *FGF10* subtype specifically, **not established** (the identified lung cases include at least one female — Wade's IV.1). For **AcDys overall**, a female excess has been repeatedly reported but on tiny numbers and with inconsistent magnitude: Oneto & Poppiti 2019 cite a 9:1 female predominance; Langenstroer et al. 2013 note that of seven definitively diagnosed cases 1986–2004, six were female. These two estimates are not reconcilable, and some authors have speculated about X-linked dominant inheritance on the basis of the female excess plus familial cases — a hypothesis **superseded** by the autosomal *TBX4*/*FGF10*/*FGFR2* findings and not supported by any retrieved molecular data.
- **Age distribution:** overwhelmingly **neonates (day 0–14)**; a minority survive into childhood (ages 6 and 12 years in Schütz 2023). Adult *FGF10* variant carriers exist in large numbers relative to affected infants, but with LADD/ALSG and/or COPD-range lung function rather than acinar dysplasia (Klar 2011, PMID 21742743).

## Gene–disease validity (curation status — a notable gap)

**No ClinGen Gene-Disease Validity classification and no GenCC entry exists for *FGF10* + acinar dysplasia.** The [GenCC page for HGNC:3666](https://thegencc.org/genes/HGNC:3666) lists, all autosomal dominant: **Definitive** for lacrimoauriculodentodigital syndrome 3 (MONDO:0859578) from G2P and from Ambry Genetics; **Strong** for the same from Labcorp Genetics; **Strong for "congenital alveolar dysplasia due to FGF10" (MONDO:0100090)** from PanelApp Australia; **Supportive** for LADD syndrome (MONDO:0007872) and for aplasia of lacrimal and salivary glands (MONDO:0008397) from Orphanet; **Limited** for congenital heart defects, multiple types (MONDO:0000119) and craniosynostosis (MONDO:0015469) from Ambry. **There is no entry for MONDO:0600016 or MONDO:0600017.** The nearest curated lung assertion is therefore under a *different* Mondo term (congenital alveolar dysplasia). ClinGen's dosage curation likewise records the HI disease as LADD syndrome, not acinar dysplasia — although its curator comments cite Karolak 2019 (PMID 30639323) and note that carriers of single coding variants had LADD without a lung phenotype, and cite Klar 2011 (PMID 21742743) as "supporting that FGF10 haploinsufficiency is associated with reduced pulmonary function." **For knowledge-base purposes this means MONDO:0600017 is an ontology-level entity with primary-literature support but without formal gene–disease validity curation.** (PanelApp Australia's own record could not be retrieved — HTTP 403 — so panel-level ratings and phenotype strings are reported here only as relayed by GenCC.)

---

# 10. Diagnostics

## Clinical and laboratory tests

- **Arterial blood gas:** severe refractory hypoxemia and hypercapnia (HP:0012418 Hypoxemia); failure to respond to FiO₂ 1.0 (Wade 2022: ventilation with 100% oxygen). There is **no specific biochemical or circulating biomarker** for this disease — no diagnostic enzyme assay, metabolite or protein marker exists (no FDA/BEST biomarker entry retrieved).
- **Imaging:** chest radiography and CT show small lungs and diffuse opacification without a focal malformation; imaging is **supportive and exclusionary, not diagnostic**. Pediatric diffuse lung disease imaging–pathology correlation is reviewed in Ramirez-Suarez et al. 2024 (PMID 39418186, Radiographics) and Tsujioka et al. 2024 (PMID 39012450, Jpn J Radiol) — title-level retrieval only. Fetal MRI has been proposed for genetic disorders detectable prenatally (Wong et al. 2026, PMID 41975823, Diagnostics — title-level only); NCIT:C16809 Magnetic Resonance Imaging (OLS returned no exact "Fetal MRI" term).
- **Echocardiography:** documents pulmonary hypertension and excludes structural congenital heart disease — Wade 2022's infant had PPHN on day-2 echo.
- **Functional tests / electrophysiology:** not applicable in neonates. In adult *FGF10*-haploinsufficient carriers, **spirometry** is informative: mean FEV1/IVC 0.65 (80% of predicted) with only a 3.7% FEV1 bronchodilator increase, read as irreversible obstruction (Klar 2011, PMID 21742743). No EEG/EMG/ECG role beyond standard care.
- **Biopsy / autopsy histopathology — the definitive test (NCIT:C51748 Lung Biopsy; NCIT:C25153 Autopsy).** Findings: pulmonary hypoplasia with arrest at the pseudoglandular stage; irregular bronchiolar-type tubules lined by columnar/ciliated epithelium in abundant mesenchyme; **absent alveoli**; reduced numbers of bronchi and bronchioles. Verbatim: "deranged air spaces lined by ciliated bronchial epithelium, without development of alveoli" (Rutledge & Jensen 1986, PMID 3793091); "a reduction in the number of large and small bronchi, bronchioles and an absence of alveoli, indicating a severe degree of PAH" (Wade 2022, PMID 33967277). Associated findings in reported cases include hyaline membranes and septal fibrosis (Oneto & Poppiti 2019). **Immunohistochemistry:** reduced **TMEM100** staining has been demonstrated in TBX4-/FGF10-deficient LLDD lungs and is an emerging adjunct (Karolak 2022, PMID 35648090; Bzdęga 2025, PMID 40145339; see also Szafranski 2024, PMID 38044468, "Diminished TMEM100 Expression in a Newborn With Acinar Dysplasia and a Novel TBX4 Variant"). Oneto & Poppiti emphasise, verbatim, that "It is a diagnosis of exclusion from other diffuse embryologic lung abnormalities."

## Genetic testing

- **Recommended approach: genome sequencing.** Vincent et al. 2019 (PMID 31189067) conclude verbatim that "a diagnostic pathway including whole-genome sequencing should be implemented," precisely because "noncoding regulatory elements play a critical role in lung development in humans" — panels and exomes miss the *TBX4*-enhancer second hit that the compound-inheritance model requires. NCIT:C101294 Whole Genome Sequencing.
- **WGS utility: high** — detects coding SNVs, intragenic and contiguous CNVs (Wade 2022 detected the 12,158-bp deletion by genome sequencing with the Manta structural-variant caller) **and** non-coding enhancer variants. This is the only modality that can establish the full compound genotype.
- **WES utility: good for coding variants, blind to the enhancer.** All four Schütz 2023 patients were ascertained by exome or genome sequencing ("Each was detected by whole exome or whole genome sequencing"); Escalante-Reyes 2026 used WES. NCIT:C101295 Whole Exome Sequencing. Rapid exome sequencing changes management in critically ill children generally (Freed et al. 2020, PMID 32553838) — title/abstract-level.
- **Gene panels:** should include at minimum ***FGF10*, *TBX4*, *FGFR2*, *FOXF1*, *NKX2-1*** and surfactant-dysfunction genes. *FGF10* is on respiratory/neonatal-lung panels (GenCC records PanelApp Australia as curating *FGF10* for congenital alveolar dysplasia); neonatal respiratory disease gene testing is reviewed by Nogee 2021 (PMID 33799761) and Wambach et al. 2026 (PMID 42276726) — title-level. **Note:** an *FGF10*-only panel result is insufficient to explain the phenotype under the current model.
- **Single-gene *FGF10* testing:** appropriate only for **targeted familial variant testing** / cascade testing once a family variant is known (Wade 2022 used **allele-specific PCR** for family segregation).
- **Chromosomal microarray (CMA): useful and should be performed** — it detects the 5p12 deletions (~2.18 Mb, ~2.32 Mb) and the 17q23.1q23.2 deletions. CMA will miss small intragenic deletions such as the 12-kb two-exon event, which required genome sequencing.
- **Karyotyping: low yield**; **FISH:** only for targeted confirmation of a known deletion; **mitochondrial DNA testing and repeat-expansion testing: not indicated** — no mitochondrial or repeat mechanism exists in this disease.
- **Practical caveat on deceased infants:** DNA from archived Guthrie cards may be too degraded for full analysis — Wade 2022 could not sequence the affected infant because the DNA was "highly fragmented," and consequently "we were unable to test the burden of variation at 17q23.1q23.2" (verbatim). **This argues for obtaining and banking high-quality DNA and fresh/frozen lung tissue at the time of death or biopsy.**

## Omics-based diagnostics

- **RNA sequencing / transcriptomics:** research-stage; used to implicate TMEM100 (Karolak 2022, PMID 35648090). Not a clinical diagnostic for this disease.
- **Proteomics, metabolomics, epigenomics, liquid biopsy:** **no established or investigational role retrieved.** TMEM100 immunohistochemistry on lung tissue is the closest thing to a protein-level adjunct.

## Clinical criteria and differential diagnosis

There are **no formal published diagnostic criteria** (no DSM/ICD/society criteria set). The practical diagnosis requires the triad of (1) term neonate with severe refractory hypoxemic respiratory failure and pulmonary hypertension, (2) lung histopathology showing pseudoglandular-stage arrest with absent alveoli, and (3) a molecular finding in the TBX4–FGF10–FGFR2 pathway.

**Differential diagnosis:**

| Condition | Distinguishing features | Source |
|---|---|---|
| **Congenital alveolar dysplasia (CAD)**, MONDO:0100077 | Later arrest — canalicular stage, ~18–24 weeks — so some alveolar structures present; clinically indistinguishable | Oneto & Poppiti 2019, PMID 31641660 |
| **ACDMPV** (alveolar capillary dysplasia with misalignment of pulmonary veins), MONDO:0009934; nearest ORDO term ORDO:210122 | Misaligned pulmonary veins, reduced capillary density; caused by *FOXF1* SNVs/CNVs and its 16q24.1 enhancer | Vincent 2019, PMID 31189067 ("the causative role of the dosage-sensitive FOXF1 gene and its noncoding regulatory variants", verbatim) |
| **Primary/secondary pulmonary hypoplasia** (MONDO:0800133) | Secondary forms have an identifiable cause — oligohydramnios, diaphragmatic hernia, thoracic constraint | Vincent 2019 |
| **Surfactant dysfunction disorders** (*SFTPB*, *SFTPC*, *ABCA3*) | Distinct histology; later onset in some | Nogee 2021, PMID 33799761 (title-level) |
| ***NKX2-1*-related disease** | An AcDys-like presentation has been reported with an *NKX2.1* variant, often with thyroid/neurologic features | "Acinar Dysplasia in a Full-Term Newborn with a NKX2.1 Variant" (HAL/Inserm record inserm-04412777); Soreze et al. 2025, PMID 41417852 |
| **CPAM / congenital pulmonary airway malformations** | **Focal**, not diffuse/bilateral; *KRAS*/RAS-MAPK somatic mutations | Windrich 2024, PMID 38377348; Nelson 2022, PMID 35794233 (title-level) |
| **TBX4-related lung disease** (MONDO:0600019) | Same histology; *TBX4* variants, often with small patella/pelvic skeletal features; also causes PAH | Suhrie 2019, PMID 30413314; Prapa 2022, PMID 35852389; Karolak 2023, PMID 36367783 |
| ***FGFR2* acinar dysplasia** (MONDO:0600018) | **Ectrodactyly**, homozygous *FGFR2* p.Arg255Gln, consanguinity | Barnett 2016, PMID 27323706 |
| PPHN of other cause, sepsis, congenital heart disease | Respond, at least partially, to conventional therapy; echo/culture findings | general clinical |

## Screening

- **No newborn screening** exists or is proposed for this condition — it presents clinically before any screening result could return, and no biochemical marker exists.
- **No population carrier screening.** *FGF10* is not on standard expanded carrier screening panels (it is a dominant gene with low lung-phenotype penetrance).
- **Cascade testing is appropriate and feasible** in families with an identified *FGF10* variant — Wade 2022 did exactly this by allele-specific PCR across four generations, identifying carriers and excluding two unaffected children (IV.2, IV.3). Counselling must convey that a positive cascade result predicts LADD/ALSG risk reliably but predicts lethal lung disease only weakly.
- **Antenatal screening:** Oneto & Poppiti 2019, verbatim: "There are no definitive antenatal diagnostic tests." Prenatal *molecular* testing for a known familial variant is a different matter and is available in principle.

---

# 11. Outcome / Prognosis

## Survival and mortality

- **Classic form: uniformly fatal in the neonatal period.** Mondo's definition opens with "A lethal, developmental lung malformation." Verbatim, Schütz 2023 (PMID 37560881): "Two children died within the first 2 days of life." Wade 2022's infant had support withdrawn on day 12. For AcDys generally, Langenstroer 2013 report that most of the seven definitively diagnosed 1986–2004 cases died within hours or days, the longest survivor living 2 months, and conclude there is no cure and treatment is supportive until the infant's death (search-level retrieval).
- **Attenuated form: survival into childhood is possible but outcomes remain poor.** Of Schütz 2023's four *FGF10* children: 2 died ≤2 days; 1 died at 12 years "due to right heart failure related to severe pulmonary hypertension (PH)" (verbatim); 1 "is alive at age of 6 years, but still symptomatic" (verbatim). On this series, **2/4 died in the neonatal period and 3/4 had died or remained symptomatic**; no patient was reported as recovered.
- **No 5-year or 10-year survival statistics, life-expectancy tables, or disease-specific mortality rates exist** for this entity — the numbers are too small and there is no registry. No SEER/CDC/GBD data apply.
- **Cause of death:** refractory hypoxemic respiratory failure in neonates; right heart failure secondary to pulmonary hypertension in longer survivors.

## Morbidity and function

- **In the neonatal form:** total dependence on invasive ventilation, with no attainable functional status. Formal disability measures and ICF coding are not meaningful at this time scale.
- **In survivors:** chronic childhood interstitial lung disease — persistent symptoms at age 6, progressive fibrosis, pulmonary hypertension. **No disease-specific or generic QoL instrument data (EQ-5D, SF-36, PROMIS) have been published** for this disease; none was retrievable. The published descriptor is the clinical one: "still symptomatic" (Schütz 2023).
- **Adult carriers** in affected families carry long-term respiratory morbidity: irreversible airflow obstruction in the COPD range (Klar 2011, PMID 21742743), plus the lifelong burden of LADD/ALSG — xerostomia, severe dental caries with early tooth loss, epiphora (Wade 2022).

## Complications

Persistent/refractory pulmonary hypertension; right ventricular failure; progressive interstitial fibrosis; complications of prolonged mechanical ventilation and ECMO; pneumothorax/air leak (inferable but not quantified in retrieved sources); in the attenuated form, superimposed respiratory infections (not quantified). For pulmonary hypertension in developmental lung disease generally, an interdisciplinary consensus approach has been published (Varghese et al. 2024, PMID 39147412, Eur Respir J — title-level retrieval).

## Recovery potential

**None for the structural lesion.** The acini that failed to form before 16 weeks' gestation cannot form postnatally. Recovery potential is zero in the classic form; in the attenuated form the achievable goal is stabilisation, not recovery, and the documented trajectory is progression.

## Prognostic factors

Not formally studied. Observationally, the factors that distinguish the lethal from the attenuated course are: (1) **the amount of residual acinar/alveolar development on histology** — complete absence of alveoli predicts neonatal death, while alveolar simplification with some gas exchange permits survival; (2) **severity and fixity of pulmonary hypertension**; (3) **the presence and nature of additional (second-hit) pathway variation**, which is the mechanistic hypothesis for the variable course but is not yet a usable prognostic test. **No validated prognostic biomarker exists.** TMEM100 reduction is a candidate disease marker, not a validated prognostic one. Steffes & colleagues frame the open question directly — "Why some and not others? Understanding vascular phenotypes in genetic developmental lung diseases" (PMID 40172258, Curr Opin Pediatr 2025; title-level retrieval).

---

# 12. Treatment

**There is no disease-modifying, curative or targeted therapy for *FGF10*-related acinar dysplasia.** All care is supportive and, in the classic form, ultimately palliative. Langenstroer 2013, on AcDys: there is no cure and clinical treatment is supportive until the infant's death (search-level). This is a key knowledge-base fact and should not be softened.

## Pharmacotherapy

- **Pulmonary vasodilators** — used empirically against the pulmonary hypertension component, with no demonstrated survival benefit in this disease: **inhaled nitric oxide** (NCIT:C695 Nitric Oxide; CHEBI:16480 nitric oxide); **sildenafil**, a PDE5 inhibitor (NCIT:C61940 Sildenafil; CHEBI:9139 sildenafil). Retrieved sources document pulmonary hypertension as a central problem (Wade 2022; Schütz 2023) but **I could not retrieve agent-by-agent response data for *FGF10* cases**; the general framework for PH in developmental lung disease is Varghese et al. 2024 (PMID 39147412, title-level).
- **Oxygen therapy** (NCIT:C94624 Oxygen Therapy; CHEBI:15379 dioxygen) and **surfactant** — standard neonatal measures; ineffective at correcting hypoxemia caused by absent acini (Wade 2022: 100% oxygen insufficient).
- **Pharmacogenomics: not applicable** — no PharmGKB/CPIC guidance exists for this disease, and no *FGF10* genotype–drug interaction is described.

## Advanced therapeutics

- **Gene therapy, gene editing, cell therapy, RNA-based therapy, targeted small molecules, immunotherapy: none exist, and none is in clinical trials.** No NCT identifier for *FGF10*-related lung disease was retrieved. The fundamental obstacle is temporal, not technical: the therapeutic window closed in the first trimester, so postnatal *FGF10* restoration cannot build acini that were never formed. Exogenous FGF10 has shown benefit against *postnatal* hyperoxic lung injury in mice ("Evidence that Fgf10 offers therapeutic opportunities after hyperoxic lung injury in mice", PMC4715117 — search-level retrieval), which is a different indication. Experimental interspecies organogenesis work exists at the proof-of-concept level (Wen et al. 2024, PMID 38507610, "CRISPR-Cas9 Genome Editing Allows Generation of the Mouse Lung in a Rat" — title-level retrieval) and is not a therapy.

## Surgical and interventional

- **ECMO** (NCIT:C171507 Extracorporeal Membrane Oxygenation) — used in reported AcDys cases (one infant cannulated at 12 hours of life, Langenstroer 2013, search-level; a full-term neonate with AcDys and an *NKX2.1* variant required veno-arterial ECMO, Inserm record inserm-04412777). ECMO can sustain oxygenation but **cannot bridge to recovery**, because there is no lung to recover; its role is to buy time for diagnosis and family decision-making.
- **Mechanical ventilation** (NCIT:C70909 Mechanical Ventilation) — universal; high-frequency modes used in practice.
- **Lung transplantation** (NCIT:C15274 Lung Transplantation) — **no case of transplantation for *FGF10*-related acinar dysplasia was retrieved**, and I found no AcDys transplant report at all. The nearest evidence concerns a *different* diffuse developmental disorder: a six-infant series in atypical ACDMPV reported that "one- and five-year survival rates for infants with atypical ACDM are similar to infants transplanted for other indications," with bilateral transplant at 4–20 months. **That figure must not be transferred to acinar dysplasia.** Transplantation is at best a theoretical option for an unusually long survivor, and the neonatal lethality of the classic form makes it practically unavailable.
- **Lung biopsy** (NCIT:C51748) is diagnostic, not therapeutic.

## Supportive, palliative and rehabilitative

- **Palliative care** (NCIT:C15292 Palliative Therapy, exact synonym "Palliative Care") is, realistically, the central intervention in the classic form — symptom control, decisions about limitation or withdrawal of life-sustaining treatment, and family support. Wade 2022's case ended with withdrawal of ventilator support on day 12 after the diagnosis became clear. **A rapid molecular diagnosis has direct therapeutic value here**: it converts an undifferentiated neonatal catastrophe into a known lethal condition, which informs goals of care and gives the family recurrence-risk information.
- **For the attenuated phenotype:** chronic chILD management — supplemental oxygen, nutritional support, PH therapy, infection prevention, developmental and physical therapy. Current chILD management reviews: Marczak 2025 (PMID 40365093, Breathe); Laenger 2022 (PMID 35264412, Eur Respir Rev) — title/abstract-level.
- **For LADD/ALSG features in carriers** (relevant to the family, not the proband): intensive dental caries prevention, artificial tears and saliva substitutes, audiology, hand surgery as indicated (implied by the phenotypes in Wade 2022; no formal guideline retrieved).

## Treatment outcomes, algorithms, personalised medicine

- **Response rates: effectively zero for survival** in the classic form; no intervention has been shown to alter the natural history. **Adverse events** are those of ventilation and ECMO (barotrauma, bleeding, thrombosis) — no FAERS-type disease-specific data exist.
- **No treatment algorithm, clinical pathway, NCCN-style guideline or combination-therapy protocol exists** for this disease. The *diagnostic* algorithm is the one published recommendation: Vincent 2019's pathway including whole-genome sequencing (PMID 31189067).
- **Personalised medicine:** currently limited to using the genotype **diagnostically and reproductively** rather than therapeutically. There is no genotype-guided treatment.

---

# 13. Prevention

Because the causal lesion is a first-trimester developmental arrest determined by germline genotype, **prevention is reproductive and genetic, not behavioural or environmental.**

## Prevention levels

- **Primary prevention:** not possible for an individual conceptus with the causal genotype. At the family level, primary prevention means **avoiding recurrence** through genetic counselling, prenatal diagnosis and reproductive options (see below). **No modifiable risk factor exists**, so no risk-factor modification strategy applies. **Immunization: not applicable** — this is not an infectious or vaccine-preventable disease (routine immunization of survivors is ordinary good care, not disease prevention).
- **Secondary prevention (early detection):** **rapid genome/exome sequencing in a term neonate with unexplained refractory hypoxemic respiratory failure**, together with lung histopathology, is the realistic "early detection" step — not because it enables cure, but because it prevents futile escalation and enables informed family decision-making and accurate recurrence counselling (Vincent 2019, PMID 31189067; Schütz 2023's recommendation that "FGF10-related disorder should be considered even without previously described syndromic stigmata," verbatim). **No newborn screening program exists or is proposed.**
- **Tertiary prevention (preventing complications in affected individuals):** in the attenuated/surviving phenotype — surveillance for and treatment of pulmonary hypertension, monitoring fibrosis progression with imaging and (historically) sequential biopsy, nutritional support, infection prevention, avoidance of unnecessary hyperoxia. The mouse data showing that reduced *Fgf10* dosage confers vulnerability to hyperoxic injury (Chao 2017, PMID 27770432) provide a *biological rationale* — not clinical evidence — for minimizing oxygen exposure in carriers and survivors; I found no human study testing this.

## Screening and early detection

- **Genetic screening:** **cascade testing** of at-risk relatives once a family variant is identified (demonstrated by allele-specific PCR in Wade 2022). **Prenatal diagnosis** by chorionic villus sampling or amniocentesis for a known familial variant, and **preimplantation genetic testing (PGT-M)**, are available in principle for families with an identified *FGF10* variant; no published case of either for this indication was retrieved. (OLS returned no exact NCIT term for "Prenatal Diagnosis.")
- **Prenatal imaging screening:** not useful — "There are no definitive antenatal diagnostic tests" (verbatim, Oneto & Poppiti 2019).
- **Risk stratification:** currently **not possible** at the level that matters. The unresolved problem is that carrying the *FGF10* variant predicts LADD/ALSG well but predicts lethal lung disease poorly (one affected infant among seven carriers in Wade 2022). Until the second hit is identified and validated, no risk model can tell a carrier couple their offspring's probability of lethal lung disease. This is the single most important translational gap for prevention in this disease.
- **Behavioural interventions / public health / environmental interventions:** **not applicable** — no behavioural, environmental or public-health lever exists for a Mendelian developmental disorder with no known environmental contribution. For *adult carriers*, smoking avoidance is a rational recommendation given the documented *FGF10*-haploinsufficiency COPD phenotype (Klar 2011, PMID 21742743) and the *FGF10*-associated airway-branch/COPD interaction in smokers (Smith 2018, PMID 29339516), though this concerns the adult end of the spectrum, not acinar dysplasia.
- **Prophylaxis:** no preventive medication or procedure exists.

## Counselling

**Genetic counselling (NCIT:C15240 Genetic Counseling) is the principal preventive intervention.** Content should include: autosomal dominant transmission of the *FGF10* variant with 50% transmission risk; **markedly incomplete penetrance and highly variable expressivity for the lung phenotype**, so that a transmitted variant much more often produces LADD/ALSG or no lung disease than lethal acinar dysplasia (Wade 2022, verbatim: "The variable phenotypic expressivity of FGF10 haploinsufficiency from relatively benign to lethal is likely due to variation at other genetic loci"); the implication that an apparently healthy or merely LADD-affected parent can transmit a lethal outcome; the compound-inheritance model and the fact that the second hit is not yet identifiable, so risk cannot be quantified; the availability of prenatal testing and PGT-M; and the value of banking high-quality DNA and fresh lung tissue if a further pregnancy is affected (prompted by Wade 2022's inability to analyse degraded Guthrie-card DNA). Examination of parents and relatives for subtle LADD/ALSG signs — epiphora, xerostomia, severe caries, thumb anomalies, bifid uvula — is a practical, low-cost step that can reveal the segregating allele.

---

# 14. Other Species / Natural Disease

## Taxonomy and orthologous genes

| Species | NCBI Taxon (OLS-verified) | Ortholog | Notes |
|---|---|---|---|
| Human | **NCBITaxon:9606** *Homo sapiens* | *FGF10*, NCBI Gene **2255** | reference |
| Mouse | **NCBITaxon:10090** *Mus musculus* | *Fgf10*, **MGI:1099809** | principal model |
| Rat | **NCBITaxon:10116** *Rattus norvegicus* | *Fgf10* | RGD |
| Zebrafish | **NCBITaxon:7955** *Danio rerio* | *fgf10a* (ZFIN ZDB-GENE-030715-1); *fgf10b* | *fgf10a* = the *daedalus* locus |
| Chicken | **NCBITaxon:9031** *Gallus gallus* | *FGF10* | Tbx4→Fgf10 induction experiments |

**Gap:** NCBI Gene IDs for the mouse, rat, chicken and zebrafish orthologs **could not be retrieved** in this session (the NCBI Gene interface returned a bot-check page and the mygene.info query failed), so only the human Gene ID (2255), the MGI marker ID (MGI:1099809) and the ZFIN gene ID (ZDB-GENE-030715-1) are reported. Cross-species ortholog relationships are curated at the [Alliance of Genome Resources entry for HGNC:3666](https://alliancegenome.org/gene/HGNC:3666).

## Natural disease in other species

**None known.** No naturally occurring *FGF10*-related acinar dysplasia or analogous lethal pulmonary acinar maldevelopment has been reported in companion animals, livestock or wildlife. **No OMIA (Online Mendelian Inheritance in Animals) entry for an *FGF10* disorder was retrieved**, and no breed is implicated — **no VBO identifier applies.** All animal evidence for this disease is from **engineered laboratory models**, not natural disease. Consequently there is **no veterinary relevance** and no animal-health importance for this condition.

## Comparative biology

- **Evolutionary conservation of the mechanism is strong and deep.** The *Fgf10* lung phenotype was explicitly framed from the outset as conserved to invertebrates: Min et al. 1998 (PMID 9784490, PMCID PMC317210, Genes Dev 12(20):3156–3161) titled their paper around *Fgf-10*'s "striking functional similarity to Drosophila *branchless*," the FGF that drives tracheal branching in the fly. The mammalian ligand–receptor pair (*Fgf10*/*Fgfr2b*) is required for lung formation in mouse (Min 1998; Sekine 1999; De Moerlooze 2000), and *Tbx4*-driven *Fgf10* induction operates in chick (Karolak 2023 review, PMID 36367783).
- **Comparative pathology — a crucial species difference.** The mouse null phenotype is **complete lung agenesis**, not acinar dysplasia: "Fgf-10(-/-) mice exhibited perinatal lethality associated with complete absence of lungs" and "main-stem bronchial formation, as well as all subsequent pulmonary branching morphogenesis, was completely disrupted" (verbatim, Min 1998); "Fgf10-/- mice died at birth due to the lack of lung development" (verbatim, Sekine 1999, PMID 9916808, Nat Genet 21(1):138–141). Human heterozygous loss produces, at most, acinar dysplasia — a *partial* arrest — and more often only glandular/limb features. The mouse genotype that best parallels the human disease is therefore the **hypomorph**, not the null (see §15).
- **And a mechanistic species difference that qualifies the whole model:** in human fetal lung explants "FGF10 caused the human explants to expand and form cysts" "as opposed to inducing epithelial branching as seen in the mouse," so "their functional roles may differ substantially" (verbatim, Danopoulos 2019, PMID 30357827); and "there is no evidence of a causative role for FGF10 or these SNPs in human lung development" from the signaling-biology standpoint (verbatim, Danopoulos 2019, PMID 30930931). Human distal tip progenitors also behave differently, co-expressing SOX2 and SOX9 during the pseudoglandular stage in a way not seen in mouse (Danopoulos 2018, PMID 28971977, Am J Physiol Lung Cell Mol Physiol 314(1):L144–L149). **Mouse-to-human extrapolation of FGF10 lung biology requires explicit caution.**

## Transmission

**Not applicable.** No zoonotic potential and no cross-species susceptibility — this is a germline Mendelian developmental disorder, not a transmissible disease.

---

# 15. Model Organisms

## Mouse (*Mus musculus*, NCBITaxon:10090) — the principal system

**MGI marker: *Fgf10*, MGI:1099809.** The MGI phenotype page reports **164 phenotypes from 9 alleles across 13 genetic backgrounds** (MGI 6.24, page last updated 25 Mar 2025), with roughly 31–32 strains/lines carrying an *Fgf10* mutation.

| Model | Allele / ID | Phenotype | Recapitulation of human disease |
|---|---|---|---|
| **Null knockout** | *Fgf10^tm1Ska^* (**MGI:1859647**) — neo cassette replacing 1.1 kb including the ATG-containing exon | Homozygotes: **lung agenesis**, failed limb outgrowth, death shortly after birth. "Fgf10-/- mice died at birth due to the lack of lung development"; "mutant mice had complete truncation of the fore- and hindlimbs" (verbatim, Sekine 1999, PMID 9916808) | **Too severe.** Models pathway necessity, not the human acinar phenotype. Heterozygotes do not develop acinar dysplasia — the clearest evidence that simple haploinsufficiency is insufficient |
| **Null knockout (independent)** | *Fgf10^tm1Wss^* (**MGI:1927833**) — PGK-neo replacing part of exon 1 including the transcription start site | Homozygotes: "perinatal lethality associated with complete absence of lungs"; "Limb bud initiation was abolished"; also palatal, submandibular and sublingual gland defects (verbatim, Min 1998, PMID 9784490) | As above; the **gland defects phenocopy the human LADD/ALSG component** |
| **Hypomorph (allelic series)** | *Fgf10* hypomorphic series generated by crossing *Fgf10^+/−^* with the Mlc1v-LacZ line | ~80% reduction in *Fgf10* expression; "These mutant mouse lungs display severe hypoplasia, dilation of the distal airways and large hemorrhagic areas"; "80% of the newborn Fgf10 hypomorphic mice die within 24 h of birth due to respiratory failure"; reduced TTF1⁺/SP-B⁺ cells, reduced epithelial proliferation, reduced canonical Wnt signaling; "FGF10 plays a pivotal role in maintaining epithelial progenitor cell proliferation" (all verbatim, Ramasamy 2007, PMID 17560563, PMCID PMC3714306) | **The best available phenocopy.** Severe lung hypoplasia + neonatal respiratory death + dosage-dependence directly parallel the human disease and its dosage-sensitive genetics |
| **Heterozygote + hyperoxia** | *Fgf10^+/−^*, 85% O₂ from P0 to P8 | All pups died within 8 days of hyperoxia; "pups died within 8 days of hyperoxic injury, with lethality starting at day 5"; reduced AT2 cells; "Deficient AECII cells could be an additional complication for patients with BPD" (verbatim, Chao 2017, PMID 27770432, PMCID PMC5164852) | **Induced/second-hit model.** Conceptually valuable: demonstrates that a sub-threshold *Fgf10* genotype becomes lethal when a second insult is added — an experimental analogue of the human compound-inheritance model |
| **ENU allele** | *Fgf10^Mhdaaey17^* | Homozygotes: fully penetrant prenatal lethality, reduced limb number; heterozygotes: microphthalmia, abnormal lens morphology | Limb/eye; not lung-focused |
| **IMPC conditional-ready** | *Fgf10^tm1b(EUCOMM)Wtsi^* (**MGI:5548400**) | IMPC heterozygote phenotypes include narrow eye opening, decreased thigmotaxis, increased circulating cholesterol | Available for conditional/tissue-specific work; the reported het phenotypes do not include lung |
| **Receptor knockout** | *Fgfr2b*-null (De Moerlooze 2000, Development 127:483–492; PMID not retrieved) | Lung agenesis; "a key role for fibroblast growth factor receptor 2(IIIb) in mesenchymal-epithelial signalling during early organogenesis" (verbatim) | Models the receptor arm; parallels the human *FGFR2* subtype (MONDO:0600018) |
| **Pathway-upstream models** | *Tbx4* models — e.g. Maldonado-Velez 2025, PMID 40106779, "Loss of Tbx4 Affects Postnatal Lung Development and Predisposes to Pulmonary Hypertension"; conditional *Tbx4/5* deletion (PMC11366351) | Postnatal lung developmental defects and PH | Model the *TBX4* arm of the pathway and the PH component |

**Model types available:** knockout (null), hypomorphic allelic series, conditional-ready (EUCOMM tm1b), ENU point alleles, transgenic reporters (Mlc1v-LacZ crosses). **Humanized models: none retrieved.** **No mouse model carrying a patient-specific human *FGF10* variant, and no model combining an *Fgf10* coding lesion with a *Tbx4*-enhancer variant, was retrieved — this is the obvious missing model for testing the compound-inheritance hypothesis directly.**

## Other systems

- **Zebrafish (*Danio rerio*, NCBITaxon:7955):** the ***daedalus*** mutant was positionally cloned to ***fgf10a***; "dae mutants lack pectoral fins, but appear otherwise normal," and the work established that heparan-sulfate proteoglycans (Ext2, Extl3) "are crucial for Fgf10 signalling during limb development" (Norton et al. 2005, Development 132:4963–4973; search-level retrieval, PMID not obtained; ZFIN gene record ZDB-GENE-030715-1, publication ZDB-PUB-051019-3). A reduced **swim bladder** — the lung-homologous organ — was reported in *dae^−/−^* larvae by Korzh et al. 2011 (Dev Biol; search-level). **Value:** HSPG-cofactor biology and limb phenotype; **limitation:** fish lack lungs, so acinar dysplasia cannot be modelled.
- **Chicken (*Gallus gallus*, NCBITaxon:9031):** classical embryology showing that "Tbx4 expression induced Fgf10 transcription and lung bud formation" (Karolak 2023 review, PMID 36367783) — establishes the TBX4→FGF10 directionality.
- **Rat (*Rattus norvegicus*, NCBITaxon:10116):** *Fgf10* curated at RGD; used as host in interspecies lung-generation experiments (Wen 2024, PMID 38507610, title-level). No rat disease model of acinar dysplasia retrieved.
- ***Drosophila*:** not a disease model, but *branchless* is the conserved functional counterpart invoked by Min 1998 (PMID 9784490) and remains the reference point for the conserved FGF-driven branching mechanism.
- **In vitro / explant / human systems — the most directly relevant for human-specific mechanism:** **human fetal lung explant culture** (Danopoulos 2019, PMID 30357827; Danopoulos 2018, PMID 28971977) — the system that revealed the human–mouse divergence; **IMR-90 human fetal lung fibroblasts**, used for TBX2/TBX4 ChIP-seq (Karolak 2021, PMID 33478486); and **patient lung tissue** for transcriptomics and TMEM100 immunohistochemistry (Karolak 2022, PMID 35648090; Bzdęga 2025, PMID 40145339). **No iPSC-derived lung organoid model of *FGF10*-related acinar dysplasia was retrieved** — a second clear gap.

## Model limitations (summary)

1. The mouse **null** overshoots (agenesis, not acinar dysplasia) and the mouse **heterozygote** undershoots (essentially normal lungs) — only the hypomorph lands near the human phenotype, and it does so by a mechanism (global 80% reduction) that does not match the human genotype (50% reduction plus an enhancer second hit).
2. **No model reproduces the compound/digenic genotype**, so the central etiological hypothesis for this disease has not been tested in any organism.
3. **FGF10's role in branching differs between human and mouse** (Danopoulos 2019, PMID 30357827 and PMID 30930931), which limits mechanistic extrapolation from every rodent result above.
4. Mouse models do not reproduce the human **LADD/ALSG + lung** phenotypic combination with its characteristic intrafamilial variability, because the modifier background that produces that variability in humans is unknown.
5. No model exists for the **attenuated, slowly progressive fibrotic** phenotype described by Schütz 2023.

## Resources

MGI ([Fgf10 phenotypes, MGI:1099809](https://informatics.jax.org/marker/phenotypes/MGI:1099809)); IMPC ([mousephenotype.org gene page for MGI:1099809](https://mousephenotype.org/data/genes/MGI:1099809)); Alliance of Genome Resources ([HGNC:3666](https://alliancegenome.org/gene/HGNC:3666)); ZFIN (*fgf10a*, ZDB-GENE-030715-1); RGD; IMSR/EMMA/MMRRC/KOMP for strain distribution (specific strain availability was not individually verified in this session).

---

# Summary of key evidence items (for knowledge-base ingestion)

| PMID | PMCID | Citation | Role |
|---|---|---|---|
| 30639323 | PMC6369446 | Karolak JA, et al. Complex Compound Inheritance of Lethal Lung Developmental Disorders Due to Disruption of the TBX-FGF Pathway. Am J Hum Genet. 2019;104(2):213–228. DOI 10.1016/j.ajhg.2018.12.010 | **Pivotal etiological cohort** (26 infants; 14 AcDys; *FGF10* 2 CNV + 2 SNV; compound inheritance). *Full text not retrievable this session* |
| 33967277 | PMC8106901 | Wade EM, Parthasarathy P, Mi J, Morgan T, Wollnik B, Robertson SP, Cundy T. Deletion of the last two exons of FGF10 in a family with LADD syndrome and pulmonary acinar hypoplasia. Eur J Hum Genet. 2022;30(4):480–484. DOI 10.1038/s41431-021-00902-0 | **Penetrance/expressivity evidence**; 12,158-bp deletion; ACMG pathogenic; ClinVar SCV001548555 |
| 37560881 | — | Schütz K, et al. Variants in FGF10 cause early onset of severe childhood interstitial lung disease: A detailed description of four affected children. Pediatr Pulmonol. 2023;58(11):3095–3105. DOI 10.1002/ppul.26627 | **Phenotype expansion**: AcDys + progressive fibrosis; attenuated survivors |
| 36124135 | PMC9482362 | Bzdega K, Karolak JA. Phenotypic spectrum of FGF10-related disorders: a systematic review. PeerJ. 2022;10:e14003 | **Variant/phenotype compendium**; "haploinsufficiency of FGF10 alone is not sufficient" |
| 31189067 | PMC6888654 | Vincent M, et al. Clinical, Histopathological, and Molecular Diagnostics in Lethal Lung Developmental Disorders. Am J Respir Crit Care Med. 2019;200(9):1093–1101 | **Diagnostic pathway**; LLDD framework; 45%/20% TBX4//FGF10 attribution source |
| 31641660 | PMC6771452 | Oneto S, Poppiti RJ. Congenital acinar dysplasia: a lethal entity. Autops Case Rep. 2019;9(4):e2019119 | **Disease definition, histopathology, diagnosis of exclusion** |
| 3793091 | — | Rutledge JC, Jensen P. Acinar dysplasia: a new form of pulmonary maldevelopment. Hum Pathol. 1986;17(12):1290–1293 | **Original description** |
| 35648090 | PMC9163642 | Karolak JA, et al. Transcriptome and Immunohistochemical Analyses in TBX4- and FGF10-Deficient Lungs Imply TMEM100 as a Mediator of Human Lung Development. Am J Respir Cell Mol Biol. 2022;66(6):694–697 | **Molecular profiling in FGF10-deficient human lung** |
| 40145339 | — | Bzdęga K, et al. Decreased Level of TMEM100 in Neonates With Lethal Lung Developmental Disorders... Am J Med Genet A. 2025;197(8):e64071 | TMEM100 replication (*FOXF1*/*TBX4* patients) |
| 33478486 | PMC7818749 | Karolak JA, et al. Potential interactions between the TBX4-FGF10 and SHH-FOXF1 signaling during human lung development revealed using ChIP-seq. Respir Res. 2021;22(1):26 | **Regulatory network** |
| 36367783 | PMC10111992 | Karolak JA, et al. Molecular Function and Contribution of TBX4 in Development and Disease. Am J Respir Crit Care Med. 2023;207(7):855–864 | Pathway review (TBX4→FGF10) |
| 15654336 | — | Entesarian M, et al. Mutations in the gene encoding fibroblast growth factor 10 are associated with aplasia of lacrimal and salivary glands. Nat Genet. 2005;37(2):125–127 | **Haploinsufficiency mechanism; ALSG** |
| 16630169 | — | Milunsky JM, et al. LADD syndrome is caused by FGF10 mutations. Clin Genet. 2006;69(4):349–354 | LADD; de novo variant; LADD–ALSG spectrum |
| 16501574 | — | Rohmann E, et al. Mutations in different components of FGF signaling in LADD syndrome. Nat Genet. 2006;38(4):414–417 | Pathway heterogeneity (*FGFR2*/*FGFR3*/*FGF10*) |
| 21742743 | — | Klar J, et al. Fibroblast growth factor 10 haploinsufficiency causes chronic obstructive pulmonary disease. J Med Genet. 2011;48(10):705–709 | **Adult carrier lung phenotype** |
| 27323706 | — | Barnett CP, et al. Ectrodactyly and Lethal Pulmonary Acinar Dysplasia Associated with Homozygous FGFR2 Mutations Identified by Exome Sequencing. Hum Mutat. 2016;37(9):955–963 | **Sibling subtype MONDO:0600018** |
| 41409311 | PMC12707929 | Escalante-Reyes M, et al. Esophageal Atresia, an Anomaly of VACTERL Association or Novel Feature of the FGF10 Gene: A Case Report. Mol Syndromol. 2026;17(4):423–433 | Phenotype expansion; "second hit" statement |
| 9784490 | PMC317210 | Min H, et al. Fgf-10 is required for both limb and lung development... Genes Dev. 1998;12(20):3156–3161 | **Mouse null; conservation to *branchless*** |
| 9916808 | — | Sekine K, et al. Fgf10 is essential for limb and lung formation. Nat Genet. 1999;21(1):138–141 | **Mouse null** |
| 17560563 | PMC3714306 | Ramasamy SK, et al. Fgf10 dosage is critical for the amplification of epithelial cell progenitors... Dev Biol. 2007;307(2):237–247 | **Best phenocopy (hypomorph); dosage sensitivity** |
| 27770432 | PMC5164852 | Chao CM, et al. Fgf10 deficiency is causative for lethality in a mouse model of bronchopulmonary dysplasia. J Pathol. 2017;241(1):91–103 | **Genotype × hyperoxia interaction** |
| 9428423 | — | Bellusci S, et al. Fibroblast growth factor 10 (FGF10) and branching morphogenesis in the embryonic mouse lung. Development. 1997;124(23):4867–4878 | **Mesenchymal FGF10 drives bud outgrowth** |
| 30357827 | PMC6342657 | Danopoulos S, et al. Discordant roles for FGF ligands in lung branching morphogenesis between human and mouse. J Pathol. 2019;247(2):254–265 | **Human–mouse divergence caveat** |
| 30930931 | PMC6423913 | Danopoulos S, Shiosaki J, Al Alam D. FGF Signaling in Lung Development and Disease: Human Versus Mouse. Front Genet. 2019;10:170 | Same caveat, review |
| 28971977 | PMC8312513 | Danopoulos S, et al. Human lung branching morphogenesis is orchestrated by the spatiotemporal distribution of ACTA2, SOX2, and SOX9. Am J Physiol Lung Cell Mol Physiol. 2018;314(1):L144–L149 | Human pseudoglandular progenitor biology |
| 30429870 | PMC6220039 | Prince LS. FGF10 and Human Lung Disease Across the Life Spectrum. Front Genet. 2018;9:517 | Lifespan review |
| 29339516 | PMC5798356 | Smith BM, et al. Human airway branch variation and chronic obstructive pulmonary disease. PNAS. 2018;115(5):E974–E981 | *FGF10* polymorphism–COPD–smoking |

**Non-PubMed resources used:** Mondo via the SAIL Databank concept-library ontology API (MONDO:0600016, MONDO:0600017); [ClinGen gene-dosage record for FGF10](https://search.clinicalgenome.org/kb/gene-dosage/FGF10); [GenCC FGF10 page](https://thegencc.org/genes/HGNC:3666); [NCBI Gene 2255](https://www.ncbi.nlm.nih.gov/gene/2255); [MGI Fgf10 phenotypes](https://informatics.jax.org/marker/phenotypes/MGI:1099809) and [IMPC gene page](https://mousephenotype.org/data/genes/MGI:1099809); EBI OLS4 API for all HP/GO/CL/UBERON/NCIT/CHEBI/MONDO/NCBITaxon/ORDO identifiers; Europe PMC REST API for citations and abstracts.

# Explicit gaps in this report

1. **Karolak 2019 full text** (the per-individual *FGF10* variant table, enhancer coordinates, reporter assays, exact AcDys-vs-*FGF10* counts) — PMC, Cell Press and the Europe PMC XML endpoint all refused automated access. *FGF10* case detail from that paper is reported here only via its abstract and via verbatim secondary quotation in Bzdega & Karolak 2022 and Wade 2022, and is labelled as such throughout.
2. **Schütz 2023 per-patient data** (individual HGVS variants, inheritance, ACMG classes, treatments) — journal and preprint full texts returned HTTP 403; only abstract-level content is reported.
3. **gnomAD / 1000 Genomes / dbSNP allele frequencies** for *FGF10* variants, and a systematic **ClinVar** variant-classification extraction — not retrievable this session.
4. **Karolak 2022 (TMEM100) gene lists and sample counts** — full text HTTP 403.
5. **Mouse/rat/chicken/zebrafish NCBI Gene IDs** — NCBI Gene returned a bot-check page; mygene.info returned HTTP 400.
6. **PanelApp Australia** panel ratings and phenotype strings — HTTP 403; relayed only via GenCC.
7. **No OMIM, Orphanet or MeSH disease-level identifier** appears to exist for *FGF10* acinar dysplasia; the ORDO search returned zero hits for "acinar dysplasia."
8. **Entirely absent from the literature** (not merely unretrieved): prevalence/incidence estimates, QoL instrument data, treatment response data, clinical trials, proteomic/metabolomic/single-cell/spatial profiling of this disease, natural animal disease (no OMIA entry), and any humanized or compound-genotype animal model.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 87 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 86 |
| On topic | 31 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

5 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37560881` *(abstract only)*: "diffuse developmental disorder of the lung"
  - closest text in source: "Histopathological analysis of lung biopsies from the two children with early postpartum demise revealed diffuse developmental disorder representing acinar dysplasia and interstitial fibrosis"
- `PMID:30639323`: "A heterozygous FGF10 variant c.526del (p.Met176Cysfs*5) has been identified in a patient with AcDys."
  - closest text in source: "A de novo missense variant at the same nucleotide position (c.256G>C) but resulting in a different amino acid substitution (p.Glu86Gln) was previously reported in subject P025 (Figure 2).6 In FGF10 (GenBank: NM_004465.1) on 5p12, two variants were identified: a heterozygous nonsense variant c.577C>T (p.Arg193∗) of unknown parental origin (P042) and a heterozygous frameshift deletion c.526delA (p.Met176Cysfs∗5) (P033, IV-6 in Figure 3C) inherited from the father with LADD syndrome (Figure 3, Tables 1, S3, and S4)"
- `PMID:36367783` *(abstract only)*: "decreased Tbx4 and Tbx5 levels suppress Fgf10 expression in developing murine lung"
  - closest text in source: "We also outline future research directions to fill the gaps in our understanding of TBX4 function and of how TBX4 disruption affects development."
- `PMC:PMC10111992` *(abstract only)*: "decreased Tbx4 and Tbx5 levels suppress Fgf10 expression in developing murine lung"
  - closest text in source: "We also outline future research directions to fill the gaps in our understanding of TBX4 function and of how TBX4 disruption affects development."
- `PMID:33967277` *(abstract only)*: "a reduction in the number of large and small bronchi, bronchioles and an absence of alveoli, indicating a severe degree of PAH"
  - closest text in source: "Here we report a multi-generational family with seven members manifesting varying features of LADD syndrome, with one individual dying in early infancy of PAH"
- `PMID:36367783` *(abstract only)*: "Tbx4 expression induced Fgf10 transcription and lung bud formation"
  - closest text in source: "Over the past decade, recognition of the profound impact of the TBX4 (T-box 4) gene, which encodes a member of the evolutionarily conserved family of T-box-containing transcription factors, on respiratory diseases has emerged"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 126 |
| Resolved | 104 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 22 |
| Terms whose name was checked | 18 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0600017` (11 mentions) - the report calls it "conceptlibrary, HTTP 200, JSON", "acinar dysplasia caused by mutation in *FGF10"; MONDO calls it **acinar dysplasia caused by mutation in FGF10**
- `MONDO:0600016` (9 mentions) - the report calls it "Parents: acinar dysplasia", "conceptlibrary, HTTP 200, JSON"; MONDO calls it **acinar dysplasia**
- `HP:0003829` (2 mentions) - the report calls it "Penetrance: markedly incomplete for the lung phenotype"; HP calls it **Typified by incomplete penetrance**
- `UBERON:0002048` (1 mention) - the report calls it "Primary organ: lung"; UBERON calls it **lung**
- `UBERON:0002186` (1 mention) - the report calls it "Airway structures present but reduced:** bronchi, **bronchioles"; UBERON calls it **bronchiole**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0005087` (3 mentions) - the report calls it "Category: respiratory system disorder", "Parent: respiratory system disorder"; MONDO calls it **respiratory system disorder**
- `HP:0003577` (2 mentions) - the report calls it "Congenital"; HP calls it **Congenital onset**
- `HP:0003623` (2 mentions) - the report calls it "Neonatal"; HP calls it **Neonatal onset**
- `HP:0003828` (2 mentions) - the report calls it "Expressivity: highly variable"; HP calls it **Variable expressivity**
- `MONDO:0800133` (1 mention) - the report calls it "Primary/secondary pulmonary hypoplasia"; MONDO calls it **pulmonary hypoplasia**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0600017` - called "conceptlibrary, HTTP 200, JSON", "acinar dysplasia caused by mutation in *FGF10"
- `MONDO:0600016` - called "Parents: acinar dysplasia", "conceptlibrary, HTTP 200, JSON"
- `MONDO:0005087` - called "Category: respiratory system disorder", "Parent: respiratory system disorder"

### Terms the ontology service could not be reached for

4 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `UMLS:C3872820` (2 mentions)
- `MONDO:0600018` (6 mentions)
- `MONDO:0600019` (3 mentions)
- `ORDO:210122` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `CCID`, `GARD`, `MGI`.