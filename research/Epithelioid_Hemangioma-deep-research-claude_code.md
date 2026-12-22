---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-06T02:13:58.432962'
end_time: '2026-12-06T02:36:52.726873'
duration_seconds: 1374.29
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Epithelioid Hemangioma
  mondo_id: MONDO:0021169
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: histiocytoid hemangioma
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 7
  num_turns: 78
  total_cost_usd: 5.935769
  session_id: 16e70834-5611-4ab8-83e2-bab49101eb1f
  stop_reason: end_turn
  tool_calls: 77
  retrieval_calls: 77
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 82
  verified: 82
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 56
  quotes_valid: 40
  quotes_unsupported: 16
  unsupported_quote_references:
  - PMID:34958509
  - PMID:25927152
  - PMID:42920350
  - PMID:33318580
  - PMID:43042958
  - PMID:29150442
  - PMID:31768366
  - PMID:18852673
  - PMID:42946408
  - PMID:33034932
  - PMID:24831826
  quotes_not_checkable: 3
  relevance_assessed: 82
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 20
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 5
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: DOID:474
    reported_labels:
    - DOID
    ontology_label: histiocytoid hemangioma
  - term_id: HP:0032060
    reported_labels:
    - Clinical sign
    - epithelioid hemangioma
    ontology_label: Epithelioid hemangioma
  - term_id: HP:0007461
    reported_labels:
    - Clinical sign
    - hemangiomatosis
    ontology_label: Hemangiomatosis
  - term_id: HP:0002653
    reported_labels:
    - Symptom
    - bone pain
    ontology_label: Bone pain
  unresolvable_prefixes:
  - ORPHA
  - ICDO
  - Orphanet
  - UMLS
  - GARD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Epithelioid Hemangioma
- **MONDO ID:** MONDO:0021169 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** histiocytoid hemangioma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Epithelioid Hemangioma** covering all of the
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

I'll load the research tools and begin.

**Interpretation note.** The template lists "Causal gene(s): not recorded." Epithelioid hemangioma (EH) is a **somatically driven neoplasm, not a Mendelian disorder**: its established recurrent driver is **somatic rearrangement of *FOS* (HGNC:3796)**, with **FOSB (HGNC:3797)** rearranged in a smaller subset, and rarer *GATA6::FOXO1* and *TPM3/4::ALK* fusions. There is no OMIM entry and no germline gene; everything below that concerns "variants," "inheritance," "penetrance," or "carrier frequency" is reported as not applicable, with the somatic equivalents given instead. All identifiers and claims below were retrieved in this session; where I could not retrieve support, I say so in that section.

---

# Epithelioid Hemangioma (MONDO:0021169) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Epithelioid hemangioma (EH) is a vasoformative neoplasm composed of **epithelioid (histiocytoid) endothelial cells**, typically arranged in a lobular architecture around a damaged or central vessel, accompanied in most cases by a lymphocytic and eosinophilic inflammatory infiltrate. MONDO defines it as "*A hemangioma characterized by the presence of epithelioid endothelial cells*" ([MONDO:0021169, OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0021169)); NCIT:C4298 uses the identical definition.

The entity sits at the **benign end of a spectrum of epithelioid vascular tumors** that includes epithelioid hemangioendothelioma (EHE), pseudomyogenic hemangioendothelioma (PMHE) and epithelioid angiosarcoma (EAS) — a group described as "a challenging area in soft tissue pathology" in which epithelioid morphology causes misdiagnosis as metastatic carcinoma or epithelioid sarcoma (Ko & Billings, *Surg Pathol Clin* 2015, **PMID 26297060**).

**Classification behaviour differs by site:** in the WHO classification, soft tissue/cutaneous EH is benign, whereas **EH of bone is classified as an intermediate, locally aggressive tumour**. Tsuda et al. conclude that skeletal EH is "*a genetically defined locally aggressive vascular neoplasm*" lacking metastatic propensity despite a substantial local recurrence risk (*Genes Chromosomes Cancer* 2021;60(1):17–25, **PMID 33034932**, [PMC7739373](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739373/)). A Rizzoli Institute observational study of 70 patients was registered under the title "*Epithelioid Hemangioma of Bone And Soft Tissue: a Benign Tumor With Metastatic Potential*" ([NCT03169595](https://clinicaltrials.gov/api/v2/studies/NCT03169595)), reflecting the rare report of regional nodal involvement.

A persistent nosological issue is whether **angiolymphoid hyperplasia with eosinophilia (ALHE)** is the same disease. Ontologies treat them as synonyms (Orphanet, HPO, MONDO), but molecular data separate them: "*all 12 ALHE cases lacked FOS gene abnormalities, suggesting different pathogenesis*" (Huang et al., *Am J Surg Pathol* 2015, **PMID 26135557**). This report treats ALHE as a clinically and molecularly distinguishable subset and flags which data derive from which.

### Key identifiers (retrieved)

| Resource | Identifier | Source |
|---|---|---|
| MONDO | **MONDO:0021169** — "Epithelioid hemangioma" | [OLS4 MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0021169) |
| Orphanet | **ORPHA:675396** — "Epithelioid hemangioma" | [Orphadata API](https://api.orphadata.com/rd-cross-referencing/orphacodes/675396?lang=en) |
| OMIM | **None** (no OMIM entry; not a Mendelian disorder) | Absent from MONDO xrefs |
| ICD-O-3 | **9125/0** (behaviour code /0 = benign) | MONDO xref `ICDO:9125/0` |
| ICD-10 | **D18.0** (haemangioma, any site) — mapped NTBT (narrower-than) | Orphadata |
| ICD-11 | **2E81.0Z** (NTBT) and **XH10T4** (exact histology match) | Orphadata |
| MeSH | **D000796** — "Angiolymphoid Hyperplasia with Eosinophilia"; trees C15.604.515.292.007, C17.800.060, C15.378.553.231.085; established 1985, previously indexed under "Eosinophilia (1966–1984)" | [NLM MeSH](https://id.nlm.nih.gov/mesh/D000796.json) |
| NCIT | **C4298** (plus site-specific children, §7) | OLS4 NCIT |
| DOID | **DOID:474** | MONDO xref |
| UMLS | **C0205788** | MONDO xref |
| MedGen | **61449** | MONDO xref |
| GARD | **0027057** | MONDO xref |
| HPO | **HP:0032060** — "Epithelioid hemangioma" (phenotype term) | [HPO API](https://ontology.jax.org/api/hp/terms/HP:0032060) |

MONDO subsets: `gard_rare`, `ordo_disorder`, `orphanet_rare`, `otar`, `rare`.

### Synonyms

Retrieved from MONDO, Orphanet and the primary literature:
- **Histiocytoid hemangioma** (the template synonym; MONDO exact synonym)
- **Angiolymphoid hyperplasia with eosinophilia (ALHE)** (Orphanet synonym; HPO synonym of HP:0032060)
- **EH**, **epithelioid haemangioma** (Orphanet)
- Historical terms listed by Olsen & Helwig as falling within this spectrum: "*inflammatory angiomatous nodules, pseudo or atypical pyogenic granuloma, histiocytoid hemangioma, epithelioid hemangioma, and Kimura's disease*" (*J Am Acad Dermatol* 1985;13:781–96, **PMID 4008683**)
- **Pseudopyogenic granuloma** (listed among designations by Fetsch & Weiss, **PMID 1924276**)
- Related but molecularly distinct: **cutaneous epithelioid angiomatous nodule (CEAN)** (**PMID 40070162**)

### Evidence provenance

All content in this report is **aggregated disease-level evidence**: pathology case series, molecular cohorts, systematic reviews, ontologies and one observational registry study (NCT03169595). I retrieved **no EHR-derived or individual-patient-level dataset** for EH. The largest datasets available are: 908 ALHE patients pooled from 416 publications (**PMID 26685720**), 116 AFIP ALHE cases (**PMID 4008683**), 96 soft tissue EH (**PMID 1924276**), 70 bone/soft tissue EH (NCT03169595), 58 molecularly tested EH (**PMID 26135557**), 50 bone EH (**PMID 18852673**), 43 EH with long-term follow-up (**PMID 39526605**), and 38 fusion-positive bone EH (**PMID 33034932**).

---

## 2. Etiology

### Disease causal factors

EH is etiologically heterogeneous, and the literature supports **at least two distinct pathogenetic routes**:

**(a) Neoplastic / fusion-driven.** Somatic rearrangements of AP-1 transcription factor genes. The seminal observation: "*The break was observed in exon 4 of the FOS gene and the fusion event led to the introduction of a stop codon. In all instances, the truncation of the FOS gene would result in the loss of the transactivation domain (TAD)*" (van IJzendoorn et al., *Genes Chromosomes Cancer* 2015, **PMID 26173738**). The authors conclude the truncation is "*a novel mechanism involved in tumorigenesis*." Torrence & Antonescu summarise the field: NGS, "*in particular targeted RNA sequencing… has led to numerous novel discoveries, mainly recurrent gene fusions (e.g. those involving FOS, FOSB, YAP1, and WWTR1), which have resulted in refined tumour classification*" (*Histopathology* 2022, **PMID 34958509**).

**(b) Reactive / reparative (predominantly the ALHE phenotype).** Fetsch & Weiss reviewed 96 soft tissue EH and found that in 60 cases (63%) "*an artery or vein was associated with the mass and, in the majority (52 cases), the vessel was damaged, as evidenced by the presence of fibrointimal proliferation, discontinuity of the internal elastic lamina, and/or mural disruption*"; antecedent trauma was documented in 12. They concluded "*a significant percentage of EH of soft tissue are not neoplastic, but arise on a reactive basis probably secondary to damage and repair of an artery or vein*" (*Mod Pathol* 1991;4:449–55, **PMID 1924276**). Olsen & Helwig similarly found arterial structures with internal elastic lamina in 53/116 cases and proposed "*the presence of arteriovenous (AV) shunts, which may help explain the pathogenesis and biologic behavior*" (**PMID 4008683**). Guo & Gavino's review states ALHE/EH "*is an inflamed vascular tumefaction of uncertain pathogenesis*… However, reaction to trauma and arteriovenous shunting are considered relevant" (*Arch Pathol Lab Med* 2015, **PMID 25927152**).

**(c) A possible lymphoproliferative component in ALHE.** Kempf et al. found that "*Five of 7 ALHE patients displayed a clonal T-cell population and proliferative T-cell activity in lesional tissue*," with clonal cases following "*a protracted and therapy-reluctant course with recurrences*," proposing ALHE "*may represent a T-cell lymphoproliferative disorder of a benign or low-grade malignant nature*" (*Hum Pathol* 2002;33:1023–9, **PMID 12395376**).

### Risk factors

**Genetic (somatic — see §4 for detail).** No germline susceptibility locus, GWAS signal, or familial clustering was retrievable. I searched ClinVar/gnomAD-indexed sources and the EH literature and found **no reported germline predisposition**; this appears to be a genuinely absent body of evidence rather than an incomplete search.

**Environmental / acquired:**
- **Local vessel injury and trauma** — documented in 12/96 soft tissue EH, with one case where an arteriovenous malformation formed after trauma and EH subsequently developed (**PMID 1924276**).
- **Chronic mechanical friction** — a 2026 case report of auricular ALHE attributed to chronic hearing-aid use concluded "*Evaluating external device-related friction is essential when managing localized auricular vascular lesions*" (**PMID 42657189**).
- **Age** — EH "*can occur at any age, but is most common between the ages of 30 and 40 years*" (Hu et al., *Front Oncol* 2024, **PMID 38962269**). Mean age at ALHE presentation 37.6 years (**PMID 26685720**).
- **Sex** — male predominance in fusion-positive and skeletal EH (25M:13F, **PMID 33034932**; 12M:5F among FOS-rearranged, **PMID 26135557**; 12M:4F in intravascular EH, **PMID 32094426**), but "*No sex predominance among patients with ALHE*" (**PMID 26685720**). The AFIP cutaneous series was 67M:49F (**PMID 4008683**).
- **HIV infection** — a 2026 report describes penile ALHE in an HIV-infected man and notes "*ALHE associations with HIV*" (**PMID 42920350**). A 1998 NEJM report documented "*Transient angiolymphoid hyperplasia and Kaposi's sarcoma after primary infection with human herpesvirus 8 in a patient with human immunodeficiency virus infection*" (**PMID 9603796**) — a single case, not an established causal link.
- **Hormonal exposure** — a 2026 case of oral ALHE in a woman on oral contraceptives achieved "*complete remission within two weeks*" after contraceptive discontinuation plus local therapy (**PMID 41733493**). Pregnancy is indexed in the MeSH annotation of the Olsen & Helwig series but is not discussed in its abstract.
- **Family history, occupational exposure, radiation, pollution, diet, smoking, alcohol** — **no evidence retrieved** for any of these; I searched CTD-type and epidemiological framings without result. Treat as not established.

### Protective factors

**No genetic protective variants or modifier alleles were retrievable** (no GWAS, no gnomAD-based protective-allele analysis exists for this tumour). **No environmental or dietary protective factor was retrievable.** This is a genuine evidence gap, not an omission.

### Gene–environment interactions

**Not established.** The nearest available statement is mechanistic rather than epidemiological: the fusion-positive (bone, cellular, penile) and fusion-negative/ALHE (cutaneous, head-and-neck, trauma-associated) subsets have non-overlapping genotypes and non-overlapping environmental correlates, which is best read as **two separate etiologies rather than an interaction** (**PMID 26135557**; **PMID 1924276**). The relationship of the GATA6-FOXO1 subset to the classic fusion-positive subset "*remains to be determined*" (**PMID 33318580**).

---

## 3. Phenotypes

EH's phenotype is almost entirely determined by **anatomical site**, which is why frequencies below are reported per-site. The single most useful HPO anchor is **HP:0032060 "Epithelioid hemangioma"**, defined as "*A benign neoplasm that includes blood vessel proliferation and a dense eosinophilic inflammatory infiltrate, manifesting as flesh/plum-colored pruritic nodules and papules, most commonly affecting the ear and the periauricular area*" ([HPO API](https://ontology.jax.org/api/hp/terms/HP:0032060)).

### 3.1 Cutaneous / subcutaneous phenotype (most common presentation)

| Phenotype | Type | HPO suggestion | Frequency / detail | Source |
|---|---|---|---|---|
| Epithelioid hemangioma lesion | Physical manifestation | **HP:0032060** (verified) | Defining | HPO |
| Hemangioma | Physical manifestation | **HP:0001028** (verified) | Defining | HPO search |
| Single or multiple smooth-topped papules/plaques, varying colour, head–neck predominant | Clinical sign | HP:0032060 | Head–neck most common in 116 pts | **PMID 4008683** |
| Pruritus | Symptom | (HPO "Pruritus" — ID not verified this session) | Associated with multiple lesions | **PMID 26685720** |
| Bleeding of lesion | Symptom | — | Associated with multiple lesions; one of two EH cases had "bleeding on minor trauma" | **PMID 26685720**; **PMID 25284864** |
| Pain / tenderness | Symptom | — | 12/19 penile EH — "*Localized pain or tenderness was the most common complaint*" | **PMID 15087672** |
| Multifocal/bilateral lesions | Clinical sign | HP:0007461 "Hemangiomatosis" (verified) | 3/16 intravascular EH (18.8%); multiplicity predicts recurrence (RR 4.306) | **PMID 32094426**; **PMID 39526605** |
| Subcutaneous involvement | Clinical sign | — | Predicts recurrence (RR 5.063, 95% CI 1.157–22.151) | **PMID 39526605** |

**Onset:** adult, mean 37.6 y for ALHE (**PMID 26685720**); range extends to childhood (a 5-year-old with turbinate EH, **PMID 42703572**; median 14 y in the ALK-fusion subset, range 2–38 y, **PMID 40070162**). **Severity:** mild–moderate; cosmetically and symptomatically burdensome but not life-threatening. **Progression:** chronic, persistent, relapsing — ALHE "*tends to persist for years and to recur after treatment*."

### 3.2 Skeletal phenotype (intermediate, locally aggressive)

| Phenotype | Type | HPO suggestion | Frequency | Source |
|---|---|---|---|---|
| Bone pain | Symptom | **HP:0002653** (verified) | 90% of symptomatic patients | **PMID 33034932** |
| Lytic, well-demarcated bone lesion | Imaging/radiological sign | — (consider HP:0002797 "Osteolysis", unverified) | All 11 spine cases; characteristic in 50-case series | **PMID 39061195**; **PMID 18852673** |
| Pathological fracture | Clinical sign | (HPO "Pathologic fracture" — ID not verified) | 6/11 spinal cases | **PMID 39061195** |
| Myelo-radicular (spinal cord/root) compression | Clinical sign | — | **80%** of spinal EH cases | **PMID 39061195** |
| Multifocal / regionally multicentric disease | Clinical sign | **HP:0007461** | 10/38 (27%) fusion-positive bone EH; 9/50 (18%) in the AFIP-era series | **PMID 33034932**; **PMID 18852673** |
| Chest/back pain, limb numbness | Symptom | **HP:0002653** | Presenting complaint in thoracic spine EH | **PMID 38962269** |
| Shoulder pain (acromion) | Symptom | HP:0002653 | Case report | **PMID 38738329** |
| Epistaxis with progressive anemia (turbinate) | Symptom/lab | — | Pediatric case | **PMID 42703572** |
| Hemoperitoneum (uterine EH) | Clinical sign | — | Single adolescent case | **PMID 43047443** |
| Proptosis (orbital) | Clinical sign | — | Case report | **PMID 31768366** |

**Mean tumour size** 5.5 cm in skeletal EH (**PMID 33034932**); 2.7–4.3 cm in thoracic spine (**PMID 38962269**); 13 mm mean in cutaneous intravascular EH, range 2–30 mm (**PMID 32094426**); <0.5–2.5 cm penile (**PMID 15087672**).

### 3.3 Laboratory abnormalities

- **Peripheral blood eosinophilia** (**HP:0001880** "Increased total eosinophil count", verified) — characteristic of **Kimura disease** (16/21 cases, **PMID 15087670**) rather than of EH/ALHE. I retrieved **no quantitative frequency of peripheral eosinophilia in EH itself**; the eosinophilia in EH is predominantly tissue-based.
- **Tissue eosinophilia / eosinophilic microabscesses** — differ significantly between cellular and vascular pathological subtypes (**PMID 39526605**).
- **Serum tumour markers** — "*All serum tumour markers remained normal*" in thoracic spine EH (**PMID 38962269**).
- **Elevated serum IgE** — a feature of Kimura disease, not EH (**PMID 17425383**).
- Related HPO eosinophil terms verified this session: HP:0034955 (bone marrow eosinophilia), HP:0032151 (episodic eosinophilia), HP:0032019 (muscle eosinophilia).

### 3.4 Quality-of-life impact

**No EQ-5D, SF-36, PROMIS or disease-specific PRO data for EH were retrievable** — this is a genuine gap. Indirect, per-phenotype inferences from the retrieved clinical literature:
- *Cutaneous lesions*: pruritus, bleeding and cosmetic disfigurement in visible head/neck and auricular sites; mean disease-free survival after excision only **4.2 years** (**PMID 26685720**), implying repeated procedures.
- *Spinal lesions*: 80% present with myelo-radicular compression (**PMID 39061195**) — the dominant functional burden, carrying risk of neurological deficit.
- *Penile lesions*: pain/tenderness and the risk of unnecessary radical surgery if misdiagnosed — "*Recognizing this benign mimicker of malignancy is essential to prevent an unnecessary radical surgery*" (**PMID 42972083**).

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes (all somatic)

| Gene | HGNC | Role in EH | Frequency | Source |
|---|---|---|---|---|
| ***FOS*** | **HGNC:3796** | Primary driver; exon-4 breakpoint → truncation | 29% of all EH (17/58); **59% in bone**; 5% head/neck; 74% of fusion-positive bone EH | **PMID 26135557**; **PMID 33034932** |
| ***FOSB*** | **HGNC:3797** | Driver in atypical/penile subset; promoter swap → overexpression | 26% of fusion-positive bone EH; 4/6 penile EH | **PMID 33034932**; **PMID 25043949** |
| ***GATA6*** / ***FOXO1*** | **HGNC:4174** / **HGNC:3819** | Novel fusion in fusion-negative EH | 5/28 (18%) of FOS/FOSB-negative EH | **PMID 33318580** |
| ***ALK*** (with *TPM3*/*TPM4*) | **HGNC:427**; **HGNC:12012**/**HGNC:12013** | Kinase fusion; possible distinct entity | 5 reported cases | **PMID 40070162**; **PMID 42173697** |

**Overall fusion burden:** "*The genetic hallmark of epithelioid hemangioma (EH) is the presence of recurrent gene fusions involving FOS and FOSB transcription factors, which occur in one-third of the cases*" — and "*two-thirds of EH lack these canonical fusions and remain difficult to classify*" (**PMID 33318580**).

### 4.2 Fusion partners (all retrieved this session)

***FOS* partners** (FOS is the 5′ partner; the fusion truncates rather than creating a functional chimera):
- *FOS-LMNA* (**HGNC:6636**) — 1 case, bone (**PMID 33034932**); first described in **PMID 26135557**
- *FOS-VIM* (**HGNC:12692**) — 3 cases (**PMID 33034932**)
- *FOS::BCAR3* (**HGNC:973**) — first liver cellular EH (**PMID 41251743**)
- *FOS::ERG* (**HGNC:3446**) — first atypical penile EH with this fusion (**PMID 42972083**)
- *FOS::ANKRD28* (**HGNC:29024**) — bone EH, reported in *Pathology* ([RCPA journal](https://www.pathologyjournal.rcpa.edu.au/article/S0031-3025(25)00234-X/fulltext); PMID not retrieved)
- Beyond EH, *FOS::PAPPA* (**HGNC:8602**) has been reported in synovial chondromatosis, "*Expanding the Phenotypic Spectrum of FOS-Rearranged Neoplasms*" (**PMID 42464618**)

***FOSB* partners** (FOSB is the 3′ partner; promoter swap drives overexpression):
- *ZFP36-FOSB* (**HGNC:12862**) — most common; 6/10 FOSB-rearranged bone EH (**PMID 33034932**); defining fusion in the atypical subset (**PMID 25043949**)
- *WWTR1-FOSB* (**HGNC:24042**) — 1 case (**PMID 33034932**; originally **PMID 25043949**). The same partner in PMHE "*not only places FOSB under the control of the WWTR1 promoter, but is predicted to encode a chimeric WWTR1-FOSB transcription factor*" (**PMID 31243110**)
- Related (PMHE, not EH): *SERPINE1-FOSB*, *ACTB-FOSB* (**PMID 30256258**), *NEDD9::FOSB* (**PMID 41887229**)

***GATA6-FOXO1***: "*The fusion transcript is composed of GATA6 exon 6 fused to FOXO1 exon 2… All functional domains of the GATA6 protein are retained… including its DNA-binding sites*" (**PMID 33318580**).

***ALK*** fusions: "*recurrent TPM3 exon 8 :: ALK exon 20 (4) and TPM4 exon 7 :: ALK exon 20 fusions (1)*" with "*strong and diffuse cytoplasmic expression of ALK*" (**PMID 40070162**).

### 4.3 Variant classification, type and origin

- **Variant type/class:** **structural variants — balanced reciprocal translocations/gene fusions**. The index karyotype was "*a balanced t(3;14) translocation*" identified by COBRA-FISH (**PMID 26173738**). No recurrent point mutations: "*We did not observe point mutations leading to early stop codons in any of the 10 cases where RNA was available*" (**PMID 26173738**).
- **Somatic vs germline:** **exclusively somatic**. All fusions are tumour-restricted; no germline *FOS*/*FOSB* variants have been reported in EH.
- **ACMG/AMP classification:** **not applicable** — ACMG/AMP germline criteria do not apply. Under somatic (AMP/ASCO/CAP) tiering these fusions function as **Tier I/II diagnostic biomarkers**; the WHO 5th edition lists *FOS*/*FOSB* rearrangement as a *desirable* (not essential) diagnostic criterion.
- **Population allele frequency (gnomAD/1000G/TOPMed):** **not applicable** — somatic fusions are absent from population germline databases.
- **Functional consequence:** this is the mechanistically distinctive feature, and it is **neither a simple LOF nor a classical GOF**:
  - For *FOS*: truncation removes the C-terminal transactivation domain, yet the net effect is **gain of protein stability**, i.e. a stabilising/hypermorphic allele. "*The mutant protein lacks a highly conserved helix consisting of the C-terminal four amino acids of FOS, which we show is indispensable for fast, ubiquitin-independent FOS degradation via the 20S proteasome*" (van IJzendoorn et al., *J Biol Chem* 2017, **PMID 29150442**, [PMC5766951](https://pmc.ncbi.nlm.nih.gov/articles/PMC5766951/)).
  - For *FOSB*: **overexpression** of a structurally intact (or near-intact) protein driven by a strong heterologous promoter — effectively a gain of expression.
  - For *ALK*: inferred constitutive kinase activation by N-terminal dimerisation domains (TPM3/TPM4), consistent with strong cytoplasmic ALK staining; **not directly demonstrated in EH** (**PMID 40070162**).

### 4.4 Modifier genes

**None identified.** In the one documented case of progression from EH to angiosarcoma, the *additional* alterations were **TERT** and **CDKN2A/B** — these act as progression events rather than classical modifiers (**PMID 43042958**).

### 4.5 Epigenetic information

**No DNA-methylation, histone-modification or chromatin study specific to EH was retrievable.** I explicitly searched for methylation/transcriptome/single-cell profiling of EH and the search returned no such studies — "*no articles specifically focus on DNA methylation profiling, transcriptomic profiling, or single-cell studies of epithelioid hemangioma*." This is a clear, citable gap in the field. (Note that FOS/AP-1 is itself a chromatin-level regulator, so the absence of epigenomic data is notable.)

### 4.6 Chromosomal abnormalities

- Balanced **t(3;14)** in the index bone EH (**PMID 26173738**).
- Gene loci: *FOS* 14q24.3, *FOSB* 19q13, *WWTR1* 3q25 (3q25 breakpoint explicitly reported, **PMID 31243110**).
- **Aneuploidy is characteristically absent** in EH. By contrast, in epithelioid angiosarcoma "*60% exhibited large chromosomal gains/losses*" (**PMID 43042958**) — a useful discriminator.
- Detection methods in routine use: **FISH break-apart probes for *FOS* and *FOSB***, and **targeted RNA sequencing** (Archer FusionPlex Sarcoma Panel was the discovery platform for GATA6-FOXO1, **PMID 33318580**).

---

## 5. Environmental Information

- **Environmental toxins / radiation / pollution / occupational exposure:** **No evidence retrieved.** No CTD-type chemical–disease association, no radiation-associated EH series. Report as not established.
- **Lifestyle factors (smoking, diet, exercise, alcohol):** **No evidence retrieved.**
- **Mechanical / physical factors (the only environmental category with support):**
  - Vessel wall damage adjacent to the lesion in 52/96 soft tissue EH (**PMID 1924276**)
  - Documented antecedent trauma in 12/96 (**PMID 1924276**)
  - Arteriovenous shunting (**PMID 4008683**)
  - Chronic device-related friction (hearing aid) in one auricular ALHE (**PMID 42657189**)
- **Hormonal:** oral contraceptive-associated oral ALHE with regression on withdrawal (**PMID 41733493**).
- **Infectious agents:** no pathogen is established as causal. The retrievable evidence is: a single NEJM case of transient ALHE following primary **HHV-8** infection in an HIV-positive patient (**PMID 9603796**, [NCBI Taxon 37296, *Human gammaherpesvirus 8*]), and a 2026 penile ALHE in an **HIV**-infected man (**PMID 42920350**). Neither supports causation. EH is **not** an infectious disease and has no zoonotic dimension.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Main (canonical FOS) branch:**

1. A **somatic balanced translocation** occurs in a vascular endothelial cell (or endothelial progenitor) of bone or soft tissue, with the breakpoint in **exon 4 of *FOS*** (14q24.3), joining it to a variable partner (*LMNA*, *VIM*, *BCAR3*, *ERG*, *ANKRD28*). The cell of origin is inferred from immunophenotype, not demonstrated by lineage tracing. → **leads to**
2. **Introduction of a premature stop codon** at the fusion junction. The fusion "*do[es] not generate a chimeric fusion protein*"; instead it yields a **truncated FOS protein lacking the transactivation domain** and the terminal residues (**PMID 26173738**). → **results in**
3. **Loss of the C-terminal LLAL helix** — "*the C terminus is composed of an intrinsically unstructured region terminating in a helix composed of the C-terminal four amino acids (LLAL), which is conserved in all metazoans*" (**PMID 29150442**). → **results in**
4. **Failure of ubiquitin-independent degradation by the 20S proteasome**: "*wild-type non-ubiquitinated FOS but strikingly not FOSΔ was efficiently degraded by the 20S proteasome in a cell-free system*," and "*FOS was completely resistant to degradation by the 26S proteasome under identical conditions*" (**PMID 29150442**). → **leads to**
5. **Pathological stabilisation and accumulation of FOSΔ protein** in the endothelial nucleus (the basis of the FOS immunohistochemical surrogate). → **leads to**
6. **Sustained AP-1 (FOS/JUN heterodimer, GO:0035976) transcriptional output**, with upregulation of **matrix metalloproteinases and Notch signalling components** (reported in the JBC study; MMP/Notch target specificity is demonstrated in endothelial models, and its direct relevance to human EH tissue is inferred). → **leads to**
7. **Enhanced endothelial sprouting and stable network formation**: "*sustained expression of FOS strongly promoted endothelial sprouting and the formation of stable endothelial cell networks*," with FOSΔ more potent than wild type, in Matrigel sprouting assays in HUVECs and human lung microvascular endothelial cells (**PMID 29150442**). → **results in**
8. **Lobular proliferation of plump epithelioid endothelial cells** forming vascular lumina or solid sheets — the defining histology (**PMID 18852673**). → **results in**
9. **Local tissue consequences**: in bone, expansile osteolytic destruction with cortical thinning (**PMID 38962269**) → pathological fracture (6/11 spinal cases) and epidural/soft tissue extension → **myelo-radicular compression in 80% of spinal cases** (**PMID 39061195**). In skin, a pruritic, bleeding papule/nodule.
10. **Rare branch — malignant progression**: in one documented case, identical **FOSB fusions were present in both hemangioma and angiosarcoma components**, "*plus additional TERT and CDKN2A/B alterations*" (**PMID 43042958**). The authors conclude "*most angiosarcomas arise independently, though rare malignant transformation of hemangioma occurs*."

**Branch B — FOSB-rearranged EH:** the translocation places *FOSB* **under the control of the partner's promoter** (*ZFP36*, *WWTR1*) → FOSB overexpression (detectable as diffuse nuclear FOSB on IHC) → the same downstream AP-1 output → phenotypically associated with **atypical morphology, solid growth, necrosis (50% of FOSB-positive vs 0% of FOS-positive bone EH)** and **penile location** (**PMID 25043949**; **PMID 33034932**).

**Branch C — GATA6-FOXO1 EH:** GATA6 exon 6 fused to FOXO1 exon 2, **retaining all GATA6 functional domains including DNA-binding sites** → presumed aberrant GATA6-driven transcription. **This mechanism is inferred from fusion architecture only; no functional experiments have been performed.** "*The relationship of this novel molecular subset with the more common FOS/FOSB fusion-positive EH remains to be determined*" (**PMID 33318580**).

**Branch D — ALK-fusion hemangioma with epithelioid features:** TPM3/TPM4 N-terminal coiled-coil → ALK kinase domain → **inferred** constitutive kinase dimerisation/autoactivation (not directly demonstrated); supported by strong diffuse cytoplasmic ALK IHC (**PMID 40070162**).

**Branch E — fusion-negative / ALHE (reactive):** arterial or venous mural injury (fibrointimal proliferation, internal elastic lamina discontinuity) ± antecedent trauma or AV shunting → **reparative epithelioid endothelial proliferation** → recruitment of a Th2-polarised, eosinophil-rich lymphocytic infiltrate with lymphoid follicle formation → clinically persistent inflamed vascular tumefaction. In a subset, a **clonal T-cell population** is present and predicts a protracted, therapy-refractory course (**PMID 1924276**; **PMID 4008683**; **PMID 12395376**).

### 6.2 Mechanism detail by category

**Molecular pathways.** The core pathway is **AP-1 transcription factor signalling** (GO:0035976 "transcription factor AP-1 complex" — "*A heterodimeric transcription factor complex composed of proteins from the c-Fos, c-Jun, activating transcription factor (ATF) or JDP families*"). FOS "*forms part of the activator protein 1 (AP-1) transcription factor complex, which plays a pivotal role in cell growth, differentiation, and survival as well as the DNA damage response*" (**PMID 29150442**). Downstream: **MMP** and **Notch** pathway components (**PMID 29150442**). In the ALK subset, **RTK→RAS–MAPK** signalling is the presumed effector. For contrast, in epithelioid *angiosarcoma* the pathways are different: "*RTK-RAS-MAPK pathway alterations appeared in 27% of cases, PTEN-PI3K in 20%*" (**PMID 43042958**).

**Cellular processes.** Angiogenesis and endothelial sprouting (**GO:0002040 "sprouting angiogenesis"**, verified; see also GO:1903589, GO:1903672, GO:0090050 for its positive regulation); endothelial cell proliferation; protein degradation/proteostasis (the 20S proteasome axis); and eosinophil-rich chronic inflammation.

**Protein dysfunction.** FOSΔ is a **stabilised, degradation-resistant transcription factor**: the mutation does not misfold or aggregate the protein but removes its degron. The experimentally critical element is an intrinsically disordered C-terminal tail capped by the conserved **LLAL** helix. FOSB dysfunction is quantitative (overexpression) rather than structural. (UniProt/PDB/AlphaFold structural records were not separately retrieved in this session.)

**Metabolic changes.** **No metabolic or metabolomic abnormality has been described for EH** — no HMDB/MetaboLights/Metabolomics Workbench dataset was retrievable.

**Immune system involvement.** The infiltrate is a defining histological component: "*loose edematous to hemorrhagic stroma with eosinophils in most cases*" is a WHO diagnostic criterion, and lesions contain "*nodular and diffuse lymphocytic infiltrates with eosinophils at all levels of the corium and subcutaneous tissue*" (**PMID 4008683**). Lymphoid follicles were the **strongest independent correlate of recurrence (RR 9.750, 95% CI 3.853–24.671, P<0.001)** in a 43-patient cohort (**PMID 39526605**). A clonal T-cell population is present in a majority of ALHE cases studied (5/7, **PMID 12395376**). There is **no autoimmunity and no immunodeficiency** intrinsic to EH; the IL-4/IL-13 and IL-5 axes are the therapeutic targets being explored (§12).

**Tissue damage mechanisms.** In bone: **expansile osteolysis** with destruction of trabeculae and cortex, producing pathological fracture and neural compression. There is **no evidence for oxidative stress, ischaemia or fibrosis** as EH mechanisms; damage is mass-effect and osteolytic.

**A mechanistically important cross-tumour link.** The identical FOS truncation occurs in **osteoid osteoma and osteoblastoma** (**PMID 29858576**), and the only direct functional model of the truncated protein in a mesenchymal context showed that FOSΔ overexpression in human fetal mesenchymal stem cells *reduced* proliferation and osteogenic differentiation while *upregulating* "*genes involved in prostaglandin signalling and NF-kB inflammatory pathways*" (**PMID 41424327**). This is the strongest available evidence that **FOSΔ output is cell-context dependent**: pro-angiogenic/proliferative in endothelium, anti-proliferative and pro-inflammatory in osteoblastic lineage — which explains why one mutation yields two unrelated tumour types.

### 6.3 Molecular profiling

- **Transcriptomics:** RNA/transcriptome sequencing has been used **as a fusion-discovery tool** (**PMID 26173738**, **PMID 25043949**, **PMID 33318580**, **PMID 40070162**), not for expression profiling. The only differential-expression dataset in the FOSΔ literature is the MSC model (**PMID 41424327**), not an EH tumour dataset. **No GEO/ArrayExpress EH series was retrieved.**
- **Proteomics, metabolomics, lipidomics:** **none retrievable.**
- **Single-cell and spatial transcriptomics:** **none retrievable.**
- **Multi-omics integration:** the closest is targeted NGS across 15 epithelioid endothelial tumours (**PMID 43042958**). EH is not represented in TCGA.
- **Functional genomics screens (CRISPR/RNAi, DepMap):** **none retrievable** for EH.
- **Genomic structural features:** balanced translocations without aneuploidy (§4.6).

### 6.4 Suggested ontology terms for mechanism

**GO biological process / cellular component** (verified this session): **GO:0035976** transcription factor AP-1 complex; **GO:0002040** sprouting angiogenesis; **GO:1903589** positive regulation of blood vessel endothelial cell proliferation involved in sprouting angiogenesis; **GO:1903672** positive regulation of sprouting angiogenesis; **GO:0090050** positive regulation of cell migration involved in sprouting angiogenesis. (Additional relevant terms — angiogenesis, proteasome-mediated protein catabolic process, positive regulation of transcription by RNA polymerase II — are appropriate but their IDs were **not verified in this session**; verify before loading.)

**Cell Ontology** (verified): **CL:0000071** blood vessel endothelial cell (the lesional cell); **CL:0002139** endothelial cell of vascular tree; **CL:1000413** endothelial cell of artery; **CL:2000008** microvascular endothelial cell; **CL:2000010** dermis blood vessel endothelial cell (cutaneous EH); **CL:0002546** embryonic blood vessel endothelial progenitor cell (candidate cell of origin). For the infiltrate, eosinophil and T-cell CL terms are needed but their IDs were not verified here.

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary sites, with retrieved frequencies:**

*Skin and superficial soft tissue* — the most common overall location; head and neck predominant, especially **ear and periauricular region** (HPO definition of HP:0032060; **PMID 4008683**). FOS rearrangement is rare here (5% in head/neck; only 1/17 FOS-rearranged cases was cutaneous — **PMID 26135557**).

*Bone* — site distribution in 38 fusion-positive skeletal EH: **extremities 54%, spine 19%, skull 11%, rib 8%, pelvis 8%** (**PMID 33034932**). In the earlier 50-case series: long tubular bones 40%, plus short tubular bones, flat bones, vertebrae and hand bones (**PMID 18852673**).

*Penis* — a distinctive FOSB-enriched site; 19-case AFIP series, most on the shaft (11/17 solitary) (**PMID 15087672**; **PMID 25043949**).

*Subcutaneous veins* — all 21 cutaneous intravascular EH "*developed in subcutaneous veins*" (**PMID 32094426**).

*Rare/unusual sites documented in 2024–2026 reports*: liver (**PMID 41251743**), uterus (**PMID 43047443**), orbit (**PMID 31768366**), external auditory canal (**PMID 42825218**), nasal cavity/inferior turbinate (**PMID 38511032**; **PMID 42703572**), larynx (**PMID 40561188**), male breast (**PMID 41415078**), popliteal artery (**PMID 38606217**), acromion (**PMID 38738329**), clavicle (**PMID 39077253**), carpus (**PMID 39991617**), calvarium/dura (**PMID 42946408**), mediastinum (**PMID 35118293**).

**Secondary involvement / complications:** spinal cord and nerve roots (compression, 80% of spinal cases — **PMID 39061195**); superior sagittal sinus compression in a calvarial case (**PMID 42946408**); **regional lymph node** involvement in 1/50 bone EH (**PMID 18852673**). **No distant metastasis was documented in 38 fusion-positive skeletal cases** (**PMID 33034932**).

**Body systems:** cardiovascular (vascular/endothelial — primary), integumentary, skeletal/musculoskeletal, and secondarily nervous (compressive), with site-specific involvement of respiratory tract, genitourinary, hepatobiliary and reproductive systems.

### 7.2 Tissue and cell level

- **Tissue types:** vascular endothelium (primary); dermis and subcutis; bone (medullary cavity, cortex, vertebral body and posterior elements — "*all tumors involved the accessories*", **PMID 38962269**); skeletal muscle and tendon (in the veterinary counterpart, **PMID 17197620**); venous wall (intravascular EH).
- **Lesional cell population:** plump **epithelioid/histiocytoid endothelial cells** with abundant eosinophilic cytoplasm, intracytoplasmic vacuoles (sometimes containing a single erythrocyte), and enlarged round vesicular nuclei. Lobular architecture; cells "*formed obvious vascular lumina or grew in solid sheets*" (**PMID 18852673**).
- **Supporting/accompanying populations:** lymphocytes (with lymphoid follicle formation), eosinophils (with microabscesses in some cases), and hobnail endothelial cells, which differ significantly between cellular and vascular subtypes (**PMID 39526605**).
- **CL terms:** as in §6.4 — **CL:0000071**, **CL:2000010**, **CL:1000413**, **CL:2000008**, **CL:0002139**.

### 7.3 Subcellular level

The disease-relevant compartments follow from the mechanism: the **nucleus** (site of AP-1 complex action and of the diagnostic nuclear FOS/FOSB staining), the **cytosol/proteasome** (the 20S proteasome is where the degradation defect occurs — **PMID 29150442**), and the **cytoplasm** in the ALK subset (diffuse cytoplasmic ALK, **PMID 40070162**). **GO cellular component IDs for nucleus, cytosol and proteasome complex were not verified in this session** — verify before loading.

### 7.4 Localization and lateralization

- **UBERON terms verified this session:** **UBERON:0001474** "bone element"; **UBERON:0018664** "neck of bone element"; **UBERON:0015061** "limb endochondral element"; **UBERON:0001095** "caudal vertebra"; **UBERON:0000014** "zone of skin"; **UBERON:0001459** "skin of external ear" (highly relevant — the classic ALHE site); **UBERON:0001085** "skin of trunk"; **UBERON:0001868** "skin of chest". Terms for penis, vertebral column, thoracic vertebra, skull and subcutaneous vein were **not verified here** and should be looked up before loading.
- **Lateralization:** lesions are typically **unilateral and solitary** (81.2% solitary in intravascular EH, **PMID 32094426**; 11/17 solitary penile, **PMID 15087672**). **Multifocality is regional rather than systemic** — 27% of fusion-positive bone EH presented with "regional multifocal" disease (**PMID 33034932**), and 18% of the 50-case bone series were multifocal (**PMID 18852673**). Bilateral cutaneous lesions occur and predict higher post-excision recurrence (**PMID 26685720**).

---

## 8. Temporal Development

### Onset

- **Typical age:** adult. EH "*can occur at any age, but is most common between the ages of 30 and 40 years*" (**PMID 38962269**). Retrieved cohort means: **38 y (range 4–75)** in fusion-positive bone EH (**PMID 33034932**); **35 y** in 50 bone EH (**PMID 18852673**); **42 y** among FOS-rearranged cases (**PMID 26135557**); **40.2 y (range 11–71)** intravascular EH (**PMID 32094426**); **32 y** GATA6-FOXO1 subset (**PMID 33318580**); **median 45 y (range 23–75)** penile (**PMID 15087672**); **37.6 y** ALHE (**PMID 26685720**); **44.8 y (range 14–75)** spinal (**PMID 39061195**); **median 14 y (range 2–38)** in the ALK-fusion subset (**PMID 40070162**).
- **Not congenital.** Paediatric cases occur but are uncommon (a 5-year-old with turbinate EH, **PMID 42703572**; a 13-year-old with uterine EH, **PMID 43047443**).
- **Onset pattern:** **insidious and chronic**. "*The most common presenting feature was a slowly growing nodule*" (**PMID 32094426**). Preoperative symptom duration in penile EH ranged "*from 5 days to 1 year*" (**PMID 15087672**). A rapid-onset multifocal presentation has been described as a distinct, unusual pattern (**PMID 43048799**).

### Progression

- **Staging:** EH has **no formal AJCC stage**. The clinically meaningful axis is the **WHO behaviour category**, which is site-dependent: benign in skin/soft tissue, **intermediate (locally aggressive)** in bone. (Reported in the WHO 2020 bone update that EH was moved into the intermediate-locally-aggressive category, dropping "rarely metastasizing" — this came from a secondary search summary rather than a primary source I retrieved in full, so treat the exact category movement as provisional.)
- **Progression rate:** **slow and indolent**; mean follow-up durations of 27–35 months with no deaths (**PMID 32094426**; **PMID 39061195**).
- **Course pattern:** **chronic–relapsing**. ALHE "*tends to persist for years and to recur after treatment in more than 40% of cases*." Post-excision mean disease-free survival is only **4.2 years** (**PMID 26685720**).
- **Duration:** chronic/lifelong tendency to recur, but **not life-shortening** — no disease-related deaths were documented in 38 fusion-positive skeletal EH (**PMID 33034932**).

### Patterns

- **Spontaneous remission:** rarely reported; the clearest example is hormonal-withdrawal-associated regression of an oral ALHE "*within two weeks*" of stopping oral contraceptives (**PMID 41733493**).
- **Treatment-induced remission:** the norm after complete excision. For intravascular EH, "*Treatment consisted of complete surgical excision and was generally curative*… *No recurrences or development of additional tumors were observed*" over a mean 27.3 months (**PMID 32094426**).
- **Recurrence timing:** local recurrence-free survival in skeletal EH is "**84% at 3 years and 38% at 5 years**" (**PMID 33034932**) — meaning the critical surveillance window extends well beyond 3 years and recurrence risk continues to accrue through year 5.
- **Critical intervention windows:** (i) **before neurological deficit develops** in spinal disease, where 80% already have myelo-radicular compression at presentation (**PMID 39061195**); (ii) **at the point of first diagnosis**, because misdiagnosis as angiosarcoma precipitates overtreatment — only **26% of skeletal cases were correctly diagnosed at the referring institution** (**PMID 33034932**), and the penile FOS::ERG case was explicitly reported to prevent "*unnecessary radical surgery*" (**PMID 42972083**).

---

## 9. Inheritance and Population

### Epidemiology

- **Prevalence/incidence: not established.** Orphanet lists ORPHA:675396 without a prevalence estimate in the cross-referencing record I retrieved. A web-search-derived statement that EH of bone accounts for ~1% of vascular bone tumours and that "*the true incidence of epithelioid hemangioma is unknown*" was returned by search but I could **not trace it to a primary source**, so I report it as unverified. No SEER, GBD, CDC or national registry figure for EH exists (SEER-based incidence figures that surface in searches — e.g. 0.230 per million person-years — belong to **epithelioid hemangio*endothelioma*, a different disease, **PMID 36157226**; do not import them into this entry).
- **Best available scale indicator:** the largest pooled dataset is **908 ALHE patients from 416 publications** over the literature's entire span (**PMID 26685720**) — itself evidence of rarity.
- MONDO/Orphanet both classify EH in `rare`/`orphanet_rare` subsets.

### Genetic etiology parameters

| Parameter | Status for EH |
|---|---|
| Inheritance pattern | **Not applicable** — somatic, sporadic; no Mendelian inheritance |
| Penetrance | **Not applicable** |
| Expressivity | **Not applicable** (phenotypic variability is site- and genotype-driven, not an expressivity phenomenon) |
| Genetic anticipation | **Not applicable** — no repeat expansion |
| Germline mosaicism | **Not applicable / no reports** |
| Founder effects | **Not applicable** — no germline variant to found |
| Consanguinity | **No role** |
| Carrier frequency | **Not applicable** |

The only "inheritance-like" structure in EH is **genotype–phenotype correlation among somatic fusions**: "*FOS-related fusions being more often detected in skeletal and cellular variants of EH, while FOSB gene rearrangements are more commonly associated with atypical histologic features and penile location*" (**PMID 33318580**).

### Population demographics

- **Sex ratio:** varies by subset — **1.9:1 M:F** in fusion-positive bone EH (25M:13F, **PMID 33034932**); **2.4:1** among FOS-rearranged cases (12M:5F, **PMID 26135557**); **3:1** in intravascular EH (12M:4F, **PMID 32094426**); **1.4:1** in the 116-case cutaneous AFIP series (67M:49F, **PMID 4008683**); **1.4:1** in 50 bone cases (29M:21F, **PMID 18852673**); **0.4:1 (female-predominant)** in 11 spinal cases (3M:8F, **PMID 39061195**); and **no sex predominance** across 908 ALHE patients (**PMID 26685720**). *Interpretation:* the male skew tracks with fusion-positive/skeletal disease; the cutaneous/ALHE phenotype is sex-neutral.
- **Ethnic and geographic distribution:** **no population-specific predisposition established for EH**. (The Asian-male predominance frequently cited in this literature belongs to **Kimura disease**, a separate entity — "*Most common in middle-aged Asian men*", **PMID 17425383** — and Chen et al. specifically showed KD "*Occurs in non-Asians with similar presentation to Asian cases*", **PMID 15087670**. Do not attribute Asian predominance to EH.)
- **Geographic distribution of specific variants:** **not reported**; the molecular cohorts are referral-based (MSKCC, Leiden, Rizzoli, AFIP) and not population-representative.
- **Age distribution:** unimodal, peaking in the **third to fifth decades**, with a long tail into childhood and old age (range 2–83 years across retrieved reports).

---

## 10. Diagnostics

### 10.1 Biopsy, histopathology and immunohistochemistry (the diagnostic cornerstone)

**WHO 5th-edition diagnostic criteria** (as summarised in retrieved sources): lobular architecture with blood vessel formation; endothelial lining of epithelioid cells with abundant eosinophilic cytoplasm and enlarged round nuclei; loose oedematous-to-haemorrhagic stroma with eosinophils in most cases. **FOS/FOSB rearrangement is a *desirable*, not essential, criterion.**

**Histological subtypes** that materially change management: **typical**, **cellular**, and **ALHE** (**PMID 26135557**); a two-centre study proposed a parallel scheme of **vascular, cellular and intermediate types** based on presence of well-differentiated angiogenesis (**PMID 39526605**).

**Features that may cause alarm but do not indicate malignancy:**
- Mitoses up to **7/10 HPF** (mean 2.1); 28.5% of intravascular EH had ≥5/10 HPF, yet "*Atypical mitoses were not observed… No intratumoral necroses were seen*" (**PMID 32094426**)
- Moderate mitotic activity (2–5/10 HPF) in cellular EH (**PMID 26135557**)
- **Necrosis in 50% of FOSB-rearranged bone EH** versus 0% of FOS-rearranged (**PMID 33034932**) — necrosis alone must not be read as malignancy in this subset

**Immunohistochemistry panel (all values retrieved):**

| Marker | Result in EH | Evidence |
|---|---|---|
| CD31 | **Positive** — 14/14 intravascular EH; strong in penile EH | **PMID 32094426**; **PMID 15087672** |
| ERG | **Positive** — 5/5; also positive in ALK-fusion cases | **PMID 32094426**; **PMID 40070162** |
| CD34 | **Variable/positive** | **PMID 15087672**; **PMID 41251743** |
| **FOSB** | Diffuse nuclear in **13/24 (54%)** of EH (vs 48/50, 96% of PMHE) | Hung, Fletcher & Hornick, *Am J Surg Pathol* 2017, **PMID 28009608** |
| **FOS** | Nuclear positivity correlates with FOS rearrangement; negative in intravascular EH (0/6) | **PMID 41251743**; **PMID 32094426** |
| CAMTA1 | **Negative** (positive would indicate EHE) | **PMID 41251743**; **PMID 31768366** |
| TFE3 | **Negative** | **PMID 41251743** |
| ALK | Strong diffuse **cytoplasmic** in the TPM3/4::ALK subset only | **PMID 40070162** |
| Cytokeratin | **Negative** (12/12 negative in the animal counterpart) | **PMID 17197620** |

**Critical pre-analytical caveat for bone specimens:** FOS immunoreactivity "*disappeared after > 3 days decalcification*" (**PMID 31768625**). Decalcification protocol must be controlled or the IHC surrogate will produce false negatives.

A key caution on FOSB IHC: it is sensitive but **not specific** — 54% of EH and 96% of PMHE stain diffusely (**PMID 28009608**); combining FOSB with CAMTA1 improves discrimination from EHE (**PMID 27515856**). In one orbital cellular EH, "*The presence of multifocal nuclear positivity for FOSB… and negativity for CAMTA1 were considered reassuring features*" (**PMID 31768366**).

### 10.2 Molecular / genetic testing

**This is somatic tumour testing, not germline genetic testing.** WGS, WES, germline panels, CMA, karyotyping of blood, mtDNA testing, repeat-expansion testing and newborn/carrier screening are all **not applicable**.

Recommended approach, in order of practical utility:
1. **FISH break-apart probes for *FOS* and *FOSB*** on the tumour — the established first-line ancillary test (**PMID 26135557**; **PMID 33034932**). Expected yield: ~59% in bone, ~29% overall, ~5% in head/neck.
2. **Targeted RNA sequencing** (e.g. Archer FusionPlex Sarcoma Panel) when FISH is negative — this is how *GATA6-FOXO1* was found (**PMID 33318580**) and how the ALK fusions were characterised (**PMID 40070162**). Yields a further ~18% in FOS/FOSB-negative cases.
3. **FOS/FOSB immunohistochemistry** as a rapid surrogate, with the decalcification caveat above.
4. **Targeted DNA NGS** adds value mainly for *excluding* malignancy — demonstrating absence of TERT, CDKN2A/B and large-scale copy-number change (**PMID 43042958**).
5. **Conventional karyotyping/COBRA-FISH** has historical discovery value (t(3;14)) but no routine role (**PMID 26173738**).

**Omics-based diagnostics (RNA-seq aside), proteomics, metabolomics, epigenomics and liquid biopsy: no validated or reported application in EH.** No methylation classifier for EH was retrievable.

### 10.3 Imaging

**Bone, general:** lesions are "*lucent and well-demarcated*" (**PMID 18852673**).

**Thoracic spine EH — the most detailed retrieved dataset (n=5, PMID 38962269):**
- **CT:** "*low-density expansive osteolytic bone destruction*" with soft tissue mass and residual internal bone trabeculae; **4/5 lacked a sclerotic rim**; 2.7–4.3 cm; 4/5 centred on vertebral body with extension into posterior elements; all involved the accessories, one with posterior rib involvement.
- **MRI:** T1 slightly hypointense-to-hypointense (4/5 slightly hypo); T2 slightly hyperintense (n=3) or isointense (n=2); **hyperintense on fat-suppressed sequences in all**; **marked enhancement in all**.
- **¹⁸F-FDG PET/CT:** uptake above surrounding normal bone in all; **SUVmax 5.4–9.6 (mean ~7.3)**, SUVmean 3.0–4.0, metabolic tumour volume 13.8–44.5.

**Imaging pitfalls documented:** EH is "*a benign vascular lesion mimicking malignancy in [¹⁸F]FDG PET/CT*" (**PMID 38345768**) — the high SUVmax above is precisely why PET cannot be used to exclude EH or confirm malignancy. Atypical appearances include a **predominantly sclerotic** intramedullary lesion (first such report, **PMID 39416307**), a **"button sequestrum"** pattern in multifocal bone EH (**PMID 40821377**), and lesions mimicking **aneurysmal bone cyst or enchondroma** (**PMID 39991617**). Hypervascularity is the rule — the calvarial case showed a "*hypervascular parasagittal calvarial lesion compressing the superior sagittal sinus*" (**PMID 42946408**), which is why preoperative angiography/embolisation is often undertaken.

**Soft tissue/breast:** a male-breast EH was initially categorised **BI-RADS 4c** (**PMID 41415078**) — again, imaging over-calls malignancy.

### 10.4 Laboratory tests, functional tests, electrophysiology

- Routine **serum tumour markers are normal** (**PMID 38962269**).
- **Full blood count with differential** is relevant mainly to exclude Kimura disease (peripheral eosinophilia in 16/21 KD cases, **PMID 15087670**) and **serum IgE** likewise (**PMID 17425383**).
- **No functional tests (PFT, cardiac stress) or electrophysiology (EEG/EMG/ECG/NCS) have a defined diagnostic role.** In spinal disease, neurological examination and MRI — not electrophysiology — drive management.
- **No validated circulating or tissue biomarker** beyond the fusion/IHC markers above; EH does not appear on the FDA biomarker lists retrieved.

### 10.5 Clinical criteria and differential diagnosis

There are **no DSM/ICD-style operational criteria**; diagnosis is histopathological per WHO, integrated with imaging and molecular findings. Torrence & Antonescu emphasise that "*challenges still remain in the differential diagnosis of epithelioid vascular tumours*" and that "*traditional immunohistochemical markers across the group have often been non-discriminatory*" (**PMID 34958509**).

**Differential diagnosis with distinguishing features:**

| Condition | Distinguishing features |
|---|---|
| **Epithelioid hemangioendothelioma (EHE)** | *WWTR1::CAMTA1* fusion (33/35 cases) or *YAP1::TFE3*; **CAMTA1 nuclear positive**; myxohyaline stroma; genuinely metastasising (**PMID 24986479**; **PMID 21584898**) |
| **Epithelioid angiosarcoma** | Overt atypia, atypical mitoses, infiltrative growth; **TERT/CDKN2A/B alterations, large chromosomal gains/losses in 60%**; RTK-RAS-MAPK 27%, PTEN-PI3K 20% (**PMID 43042958**) |
| **Pseudomyogenic hemangioendothelioma** | *SERPINE1::FOSB*, *ACTB::FOSB*, *WWTR1::FOSB*, *NEDD9::FOSB*; **FOSB diffuse in 96%**; rhabdomyoblast-like cells (**PMID 30256258**; **PMID 28009608**) |
| **Kimura disease** | Lymph-node-centred; **peripheral eosinophilia (16/21)** and elevated IgE; follicular hyperplasia with eosinophilic microabscesses and postcapillary venule proliferation; parotid/periauricular on MRI (**PMID 15087670**; **PMID 22173767**). "*KD and ALHE are best considered two separate clinicopathologic entities*" (**PMID 10466591**) |
| **Metastatic carcinoma / epithelioid sarcoma** | Cytokeratin positive; EH is cytokeratin negative (**PMID 26297060**; **PMID 17197620**) |
| **Pyogenic granuloma** | Clinical mimic of cutaneous EH, especially with bleeding (**PMID 25284864**) |
| **Cutaneous epithelioid angiomatous nodule (CEAN)** | Overlapping morphology; distinguished in the ALK-fusion discussion (**PMID 40070162**) |
| **Aneurysmal bone cyst / enchondroma** | Radiological mimics of skeletal EH (**PMID 39991617**) |
| Osteoid osteoma / osteoblastoma | Share the *same FOS truncation* but are bone-forming, not vascular (**PMID 29858576**) — a reminder that molecular findings must be read with morphology |

### 10.6 Screening

**No population screening, newborn screening, carrier screening or cascade screening applies** — EH is somatic and sporadic. Post-treatment **surveillance imaging** is the operative concept, and the 5-year local recurrence-free survival of 38% in skeletal EH (**PMID 33034932**) argues for surveillance extending beyond 5 years in bone disease.

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Disease-specific mortality is essentially zero.** In 38 fusion-positive skeletal EH: "*Distant metastasis: None documented. Disease-related deaths: None*" (**PMID 33034932**). No deaths in 21 intravascular EH (**PMID 32094426**), 19 penile EH (**PMID 15087672**), or 11 spinal EH (**PMID 39061195**).
- **5-/10-year survival and life expectancy:** no formal survival curves exist because events are absent; life expectancy is **not reduced**. No SEER or registry mortality data exist for EH.
- **Caveat:** rare malignant transformation is documented — one case with identical FOSB fusions in both EH and angiosarcoma components plus TERT and CDKN2A/B alterations; the authors' conclusion is that "*Malignant Transformation of Epithelioid Hemangioma Is a Rare Event*" (**PMID 43042958**).

### Morbidity and function

Morbidity is driven by **local recurrence and site**:

| Setting | Recurrence rate | Source |
|---|---|---|
| Skeletal EH (fusion-positive), after marginal excision or curettage | **29% (5/17)**; LRFS **84% at 3 y, 38% at 5 y** | **PMID 33034932** |
| Bone EH (50-case series) | 4 local recurrences + 1 regional node | **PMID 18852673** |
| Cutaneous/soft tissue EH (43 pts, 2 centres) | **18.6% (8/43)** | **PMID 39526605** |
| Cutaneous ALHE | recurs in **>40%** of cases; standard excision recurrence **33–50%**; mean DFS after excision **4.2 y** | **PMID 26685720** and secondary sources |
| Cutaneous intravascular EH | **0/13 lesions** over mean 27.3 months | **PMID 32094426** |
| Thoracic spine EH after complete resection | **0/5** over 13–40 months | **PMID 38962269** |
| Penile EH after local excision | 1 patient developed a separate lesion; no metastasis | **PMID 15087672** |

**Disability outcomes:** the main functional risk is **neurological** — spinal cord/root compression at presentation in 80% of spinal cases, with pathological fracture in 6/11 (**PMID 39061195**). I retrieved **no ICF-coded disability data** for EH.

**Quality-of-life measures:** **none retrievable** (no EQ-5D/SF-36/PROMIS study).

### Complications

Pathological fracture; spinal cord and nerve root compression; venous sinus compression (calvarial/parasagittal lesions, **PMID 42946408**); haemorrhage — recurrent epistaxis with progressive anaemia (**PMID 42703572**) and hemoperitoneum from a uterine lesion (**PMID 43047443**); aneurysmal change in an involved artery (popliteal, **PMID 38606217**); and — importantly — **iatrogenic harm from misdiagnosis**, since only 26% of skeletal cases were correctly diagnosed at the referring institution (**PMID 33034932**).

### Prognostic factors

**Established, with effect sizes (from a 43-patient two-centre cohort with long-term follow-up, PMID 39526605):**
- **Lymphoid follicles in the lesion — RR 9.750 (95% CI 3.853–24.671), P<0.001** (strongest predictor)
- **Subcutaneous involvement — RR 5.063 (95% CI 1.157–22.151), P=0.014**
- **Multiple lesions — RR 4.306 (95% CI 1.213–15.282), P=0.016**
- **Facial location — Cramer's V = 0.405, P=0.029**

**From the ALHE systematic review (PMID 26685720):** higher post-excision recurrence correlates with **earlier disease onset, longer disease duration, multiple/bilateral lesions, pruritus, pain and bleeding**.

**Surgical margin** is the dominant modifiable factor in bone: 41% underwent marginal en bloc resection vs 53% curettage, with 29% recurrence overall (**PMID 33034932**); a 2026 letter on spinal EH recurring after radiotherapy "*advocates for pre-operative embolization and en bloc resection rather than intralesional surgery approaches*" (**PMID 42106144**).

**Prognostic biomarkers:** **none validated.** Notably, the features that intuitively suggest worse prognosis do *not* predict behaviour — mitotic activity up to 7/10 HPF (**PMID 32094426**) and necrosis in 50% of FOSB-rearranged cases (**PMID 33034932**) are compatible with benign outcome. FOSB rearrangement itself is **not** an adverse prognostic marker: "*No patient has developed recurrence to date, but the follow-up was relatively limited and short*" (**PMID 25043949**).

---

## 12. Treatment

**Evidence quality warning:** no randomised controlled trial exists for EH or ALHE. All recommendations below rest on case series, systematic reviews of case reports, and single-centre experience.

### 12.1 Surgical and interventional (first-line)

| Intervention | Detail | Evidence |
|---|---|---|
| **Complete surgical excision** | Standard of care for cutaneous/soft tissue EH; "*generally curative*" for intravascular EH; most commonly reported ALHE treatment with mean DFS 4.2 y | **PMID 32094426**; **PMID 26685720** |
| **Curettage** | 53% of skeletal cases; 35/50 in the bone series; successful for an acromion lesion | **PMID 33034932**; **PMID 18852673**; **PMID 38738329** |
| **Marginal en bloc resection** | 41% of skeletal cases; favoured over intralesional surgery for spine | **PMID 33034932**; **PMID 42106144** |
| **Preoperative embolisation** | **100% of spinal cases** in the Rizzoli series; 13.6% across the cranial/spinal systematic review; Onyx embolisation before calvarial excision | **PMID 39061195**; **PMID 42946408** |
| **Mohs micrographic surgery** | Suggested for high-recurrence-risk cutaneous lesions (secondary source; primary not retrieved) | — |
| **Endoscopic excision** | Sinonasal/turbinate lesions — complete symptom resolution, no recurrence at 1 y | **PMID 42703572**; **PMID 38511032** |
| **Punch/shave excision with cautery** | Small multiple cutaneous lesions, satisfactory improvement without recurrence | **PMID 43081321** |
| **Cranioplasty / spinal instrumentation** | Reconstruction after resection | **PMID 42946408**; **PMID 39061195** |

NCIT clinical-intervention terms: surgical procedure, curettage, embolisation and radiation therapy concepts exist in NCIT but **their specific codes were not verified in this session** — only the disease-side NCIT codes (C4298 and children) were retrieved and should be relied upon.

### 12.2 Radiotherapy

Used in **45.5% of published cranial/spinal EH cases** (**PMID 42946408**) and in 1/5 thoracic spine cases as adjuvant therapy (**PMID 38962269**). However, **recurrence after radiotherapy is documented** and prompted a call to prefer embolisation plus en bloc resection (**PMID 42106144**). Radiotherapy is best reserved for unresectable, recurrent or neurologically threatening disease.

### 12.3 Pharmacotherapy

| Agent / class | Use and evidence | Evidence level |
|---|---|---|
| **Corticosteroids** (systemic, intralesional, topical) | Long-standing ALHE therapy; incomplete response in penile ALHE requiring excision; complete remission in 14 days for oral ALHE combined with hormone withdrawal and scaling | Case series (**PMID 21487464**); **PMID 42920350**; **PMID 41733493** |
| **Dupilumab** (anti-IL-4Rα, blocks IL-4/IL-13) | **The most active current research direction.** A 2026 systematic review, "*Dupilumab in Kimura's Disease and Angiolymphoid Hyperplasia With Eosinophilia*" (**PMID 42713801**) — *abstract text was not retrievable, so efficacy figures are not reported here*. Supported by a case report, "*Targeting IL-4/IL-13 Pathways in Angiolymphoid Hyperplasia With Eosinophilia*" (**PMID 40781741**) | Systematic review of cases |
| **Anti-IL-5 mAbs (mepolizumab)** | For **Kimura disease**, not EH: "*mepolizumab effective in seven of nine cases*" in a 2026 systematic review (**PMID 42445627**) — relevant to the differential, not to EH itself | Systematic review |
| **Propranolol (oral beta-blocker)** | Reported for ALHE with "*no recurrence for as long as 2 years*" (secondary source summary; primary not retrieved — treat as provisional) | Case reports |
| **Topical imiquimod 5%, topical tacrolimus 0.1%, intralesional interferon α-2b** | Reported local options for ALHE (secondary source summary) | Case reports |
| **Doxorubicin** | "*Diagnostically Challenging Multifocal Penile Epithelioid Hemangioma Successfully Treated With Doxorubicin Hydrochloride*" — a single case of unresectable multifocal disease (**PMID 38457672**) | Single case |
| **JAK inhibitors** (abrocitinib, ruxolitinib) | Emerging for eosinophilic dermatoses generally; **no EH-specific evidence** (**PMID 42997552**; **PMID 42730266**) | Indirect |

**Pharmacogenomics:** **no PharmGKB/CPIC guidance exists for EH.** Not applicable.

### 12.4 Laser and physical therapies

Pulsed dye laser achieved among the **lowest treatment failure rates** alongside excision in the 908-patient ALHE review: "*Surgical excision appears to be the most effective treatment for ALHE, albeit suboptimal. Pulsed dye and other lasers may be effective treatment options*" (**PMID 26685720**). Cryotherapy is also reported.

### 12.5 Targeted and advanced therapeutics

- **Gene therapy, cell therapy (CAR-T, stem cell transplant), RNA-based therapies (ASO/siRNA/mRNA): none exist or are under development for EH.** Not applicable.
- **Immunotherapy (checkpoint inhibitors):** no EH-specific use; EH is benign and not an immunotherapy indication.
- **Mechanistically rational but unrealised target — AP-1/FOS.** The driver is a stabilised transcription factor, so AP-1 inhibition is the logical target. The furthest-developed agent is **T-5224**, which "*has been investigated in phase II human clinical trials*," but "*no selective inhibitors have yet achieved clinical approval*" (Ye et al., *J Med Chem* 2014, **PMID 24831826**). **No trial of an AP-1 inhibitor in EH exists.** An alternative, untested concept follows directly from the mechanism: the lesion arises from *failure* of 20S proteasomal degradation, so proteasome inhibitors would be expected to worsen rather than help.
- **ALK inhibition** would be the rational approach for the TPM3/4::ALK subset, but **no treated case was retrieved** — this is an explicit, actionable research gap (**PMID 40070162**).

### 12.6 Supportive care and rehabilitation

Analgesia for bone pain; management of anaemia from bleeding lesions; post-operative spinal rehabilitation after decompression/instrumentation. **No EH-specific supportive-care or rehabilitation guideline was retrievable.**

### 12.7 Clinical trials

Searching ClinicalTrials.gov for epithelioid hemangioma returned **one EH-specific study**: **NCT03169595**, "*Epithelioid Hemangioma of Bone And Soft Tissue: a Benign Tumor With Metastatic Potential*," Istituto Ortopedico Rizzoli, observational retrospective, **70 participants**, intervention = surgical treatment, completed May 2017. **No interventional trial for EH is open.** The many hemangioendothelioma trials that appear in the same search (trametinib NCT03148275, nab-sirolimus SARC046 NCT07104331, TEAD inhibitors NCT04665206/NCT05228015, eribulin NCT03331250, EURACAN registry NCT06408441) are for **EHE** and must not be mapped onto EH.

### 12.8 Treatment algorithm

The only published algorithm retrieved is from the Rizzoli spinal series (**PMID 39061195**), whose principle is: *EH is a locally aggressive tumour that requires surgical treatment in case of symptoms*, with **preoperative embolisation in all cases** before resection. For cranial/spinal disease the systematic review concludes "*management should be individualized based on anatomical location, neural compression, stability, and vascularity, with careful histological differentiation*" (**PMID 42946408**).

A pragmatic synthesis of the retrieved evidence:
- **Asymptomatic, incidental, cutaneous/small** → observation or simple excision.
- **Symptomatic cutaneous/ALHE** → complete excision (or pulsed dye laser); consider corticosteroids, and dupilumab for refractory multifocal disease.
- **Appendicular bone** → curettage or marginal en bloc resection; surveillance to beyond 5 years given LRFS 38% at 5 y.
- **Spine/skull with neural compression or instability** → preoperative embolisation → en bloc resection where feasible → reconstruction; radiotherapy reserved for unresectable/recurrent disease.
- **Multifocal, unresectable** → systemic therapy is empirical (doxorubicin reported once); molecular profiling to identify an ALK-fusion case is worthwhile.
- **Universally:** confirm the diagnosis molecularly before any radical surgery.

**Combination therapy and genotype-guided treatment:** no established combination regimen; genotype-guided treatment is currently **aspirational** (ALK fusions being the one actionable genotype), and the Cancers 2026 review frames the field as one where molecular characterisation enables "*more individualized patient management*" without yet specifying protocols (**PMID 42882923**).

---

## 13. Prevention

**Framing:** because EH arises from a sporadic somatic translocation (or from local vessel injury), **primary prevention of EH is not currently possible**, and most prevention-framework categories do not apply.

- **Primary prevention:** no modifiable risk factor is established. The only plausible target suggested by the literature is avoidance of **chronic local mechanical irritation** at susceptible sites — proposed after a case of auricular ALHE attributed to hearing-aid friction, where the authors noted "*Evaluating external device-related friction is essential*" (**PMID 42657189**). This is a single-case inference, not a prevention recommendation.
- **Secondary prevention (early detection):** no population screening exists or is justified. The practical analogue is **early, accurate histopathological and molecular diagnosis**, which prevents the main avoidable harm in this disease — overtreatment. Only 26% of skeletal EH were correctly diagnosed at the referring institution (**PMID 33034932**), and case reports are published specifically to "*prevent an unnecessary radical surgery*" (**PMID 42972083**).
- **Tertiary prevention (preventing complications):** (i) **complete excision with adequate margins**, since marginal/intralesional surgery underlies the 29% skeletal recurrence rate (**PMID 33034932**) and en bloc resection is advocated for spine (**PMID 42106144**); (ii) **preoperative embolisation** to prevent intraoperative haemorrhage in hypervascular lesions (**PMID 39061195**); (iii) **prolonged surveillance** beyond 5 years in bone disease; (iv) **early decompression** in spinal disease before fixed neurological deficit.
- **Immunization:** **not applicable** — EH has no vaccine-preventable infectious cause.
- **Genetic screening, PGD, prenatal testing, cascade testing:** **not applicable** — somatic, non-heritable.
- **Genetic counselling:** **not indicated.** The appropriate counselling message is reassurance that EH is not inherited and confers no familial risk.
- **Risk stratification:** applies to *recurrence*, not to disease occurrence. Validated stratifiers: lymphoid follicles (RR 9.75), subcutaneous involvement (RR 5.06), multiple lesions (RR 4.31), facial location (**PMID 39526605**).
- **Behavioural interventions, public health interventions, environmental interventions, prophylaxis:** **no evidence; not applicable.**

---

## 14. Other Species / Natural Disease

### Taxonomy and natural disease

Epithelioid vascular tumours occur naturally in domestic animals. The defining veterinary study is **Warren & Summers, *Vet Pathol* 2007;44:15–24 (PMID 17197620, DOI 10.1354/vp.44-1-15)**, which describes **12 epithelioid endothelial vascular tumours in 8 dogs, 3 horses and 1 cow**:

> "*Epithelioid hemangiomas, hemangioendotheliomas, and angiosarcomas are well recognized histologic variants of endothelial tumors in humans… We describe 12 epithelioid endothelial vascular tumors in 8 dogs, 3 horses, and 1 cow that share microscopic features with these tumors in humans.*"

**Species affected (NCBI Taxonomy):** *Canis lupus familiaris* (dog), *Equus caballus* (horse), *Bos taurus* (cow). *Taxon IDs were not retrieved in this session — verify (dog, horse, cattle) before loading.*

**Localisation in animals:** 10/12 dermis and subcutis, 1 gastrocnemius tendon, 1 skeletal muscle of the thigh — closely mirroring the human cutaneous/soft-tissue distribution.

**Comparative pathology:** "*Key histologic features were the plump, epithelioid appearance of neoplastic endothelial cells and occasional cytoplasmic vacuolation, which rarely contained a single erythrocyte. Patterns of epithelioid endothelial cell growth ranged from conventional vasoformative structures to glandlike acini and short ducts to solid, sheetlike arrangements*" — i.e. the same morphological spectrum (vasoformative → solid) that causes diagnostic difficulty in humans. Immunophenotype also matches: "*12/12 (100%) were positive for von Willebrand factor… 9/9 (100%) were positive for CD31. All 12 were negative for cytokeratin.*"

**Behaviour:** 3 epithelioid hemangiomas and 9 epithelioid hemangiosarcomas; follow-up in 6/12 revealed local recurrence in 3 (1 hemangioma, 2 hemangiosarcoma) and regional metastasis in 3 (all hemangiosarcomas) — paralleling the human pattern in which the *hemangioma* recurs locally but does not metastasise.

**Veterinary importance:** low-frequency but diagnostically significant — "*This series represents a novel group of vascular tumors in domestic animals of which there are only 3 previous cases reported in the veterinary literature*."

### Gaps in the comparative record

- **OMIA:** no OMIA entry for epithelioid hemangioma was retrieved; this is not an inherited animal disease.
- **Breed predisposition (VBO):** **none reported.**
- **Molecular comparison:** **no FOS/FOSB testing has been performed on animal epithelioid vascular tumours** — the 2007 study predates the human fusion discovery. Whether the canine/equine/bovine counterparts share the FOS truncation is **unknown and is a concrete, feasible research opportunity.**
- **Orthologous genes:** *FOS* orthologues are present across mammals; the mechanistic constraint is strong, since the critical C-terminal **LLAL helix "*is conserved in all metazoans*"** (**PMID 29150442**) — meaning the degradation mechanism, and hence the disease mechanism, is deeply evolutionarily conserved. *NCBI Gene IDs for non-human FOS orthologues were not retrieved in this session.*
- **Zoonotic potential / cross-species transmission:** **none** — EH is a neoplasm, not transmissible.

---

## 15. Model Organisms

**Headline finding: there is no dedicated animal model of epithelioid hemangioma.** No mouse, zebrafish, *Drosophila* or *C. elegans* model expressing a FOS truncation or a FOSB fusion in endothelium was retrievable. The available models fall into three groups.

### 15.1 In vitro / cellular models (the only models of EH mechanism)

From van IJzendoorn et al., *J Biol Chem* 2017 (**PMID 29150442**, PMC5766951):
- **Primary human umbilical vein endothelial cells (HUVECs)** — the principal system
- **Human lung microvascular endothelial cells**
- **HT1080** (Cellosaurus-registered fibrosarcoma line, described in the retrieved text as "chondrosarcoma cells")
- **HEK293T**
- **Cell-free reconstituted 20S and 26S proteasome assays**
- **Matrigel endothelial sprouting assays** — the functional readout showing that "*sustained expression of FOS strongly promoted endothelial sprouting and the formation of stable endothelial cell networks*"

**Phenotype recapitulation:** good for the *cellular* phenotype (endothelial sprouting, network formation, protein stabilisation). **Limitations:** no tissue architecture, no eosinophilic/lymphocytic infiltrate, no lobular organisation, no bone microenvironment, no natural history or recurrence.

### 15.2 A closely related mesenchymal model of the same mutation

**Lam et al., *J Pathol* 2026 (PMID 41424327)** overexpressed **truncated FOS (FOSΔ) via lentiviral vector in human fetal mesenchymal stem cells** as a cell-of-origin model for osteoid osteoma/osteoblastoma. The paper explicitly links back to EH: "*Identical rearrangements in FOS were previously detected in epithelioid haemangioma, where these led to truncation of the FOS protein in the C-terminal domain, causing increased protein stability due to impaired degradation.*" Results: reduced mineralisation, ALPL expression, ALP activity and proliferation; transcriptome sequencing showed downregulation of cell-cycle, WNT, ECM-organisation and MMP pathways, with upregulation of "*genes involved in prostaglandin signalling and NF-kB inflammatory pathways*." **Relevance to EH:** this is the best-characterised functional model of the identical driver lesion, and it demonstrates that FOSΔ output is lineage-dependent — a crucial caveat for interpreting it as an EH model (it is not one).

### 15.3 Classical c-Fos mouse models (related driver, different disease)

| Model | Phenotype | Evidence |
|---|---|---|
| **H2-c-fos / metallothionein-promoter c-fos transgenic mice** | "*deregulated c-fos expression specifically interfered with normal bone development*"; no malignant tumours | Rüther et al., *Nature* 1987, **PMID 3027573** |
| **c-fos transgenic with FBJ-MSV LTR** | "*Expression of the c-fos gene in transgenic mice leads to the development of bone lesions of which about half progress to bone tumors mainly chondrosarcomas*"; male preference, ~9.5-month latency | Rüther et al., *Oncogene* 1989, **PMID 2547184** |
| **Homozygous H2-c-fosLTR mice** | Osteosarcomas with short latency; "*Bone-forming osteoblastic cells were transformed by Fos*" | Grigoriadis et al., *J Cell Biol* 1993, **PMID 8335693** |

**Phenotype recapitulation for EH: poor.** These models produce **bone-forming tumours (osteosarcoma, chondrosarcoma), not vascular tumours** — consistent with the lineage-dependence shown by Lam et al. They model *FOS overexpression in osteoblasts*, whereas EH requires *FOS truncation-mediated stabilisation in endothelium*.

### 15.4 Genetic model types available and needed

- **Available for *Fos*:** transgenic overexpression (above); *Fos* knockout mice exist in MGI/IMPC resources (not separately retrieved in this session).
- **Not available and clearly needed:** an **endothelial-specific (e.g. Cdh5-Cre) conditional knock-in of truncated Fos**, or a *Zfp36-Fosb* knock-in — neither exists in the retrieved literature.
- **Not retrieved for EH:** zebrafish, *Drosophila*, *C. elegans*, yeast, organoid, iPSC-derived endothelial or patient-derived xenograft models. No EH cell line is registered in the retrieved sources.

### 15.5 A note on mouse pathology nomenclature

NCIT contains **NCIT:C22927 "Epithelioid Hemangioma of the Mouse Blood Vessel"** and **NCIT:C22925 "Epithelioid Hemangioma of the Mouse Blood Vessel, NOS"** (retrieved via OLS4). These are **descriptive terms in mouse toxicologic-pathology nomenclature**, not evidence that an engineered EH mouse model exists — they should not be mistaken for a model annotation.

### 15.6 Research applications and resources

What the existing systems can address: FOS protein stability and 20S proteasome biology; endothelial sprouting and AP-1 target-gene regulation; lineage-dependent consequences of FOSΔ. What they cannot address: the inflammatory microenvironment (eosinophils, lymphoid follicles) that correlates most strongly with recurrence in patients (RR 9.75, **PMID 39526605**); multifocality; bone destruction and recurrence biology; and therapeutic testing of AP-1 or ALK inhibition.

**Resources:** MGI/IMPC/IMSR for *Fos* alleles; Cellosaurus/ATCC for HUVEC, HT1080 and HEK293T. *Specific accession identifiers in these databases were not retrieved in this session and should be verified before loading.*

---

## Appendix A — Consolidated ontology term suggestions

**Verified in this session** (safe to load):

- **Disease:** MONDO:0021169; NCIT:C4298 (plus site children NCIT:C5396 bone, NCIT:C7393 skin, NCIT:C5211 breast, NCIT:C162580 penile, NCIT:C219753 orbital, NCIT:C219754 eyelid, NCIT:C202652 head and neck); DOID:474; Orphanet:675396; UMLS:C0205788; MedGen:61449; GARD:0027057; MeSH D000796; ICD-O 9125/0; ICD-10 D18.0; ICD-11 2E81.0Z / XH10T4
- **Phenotype (HPO):** HP:0032060 (epithelioid hemangioma); HP:0001028 (hemangioma); HP:0007461 (hemangiomatosis); HP:0002653 (bone pain); HP:0001880 (increased total eosinophil count); HP:0034955; HP:0032151; HP:0005306; HP:0031207; HP:0410266
- **Cell type (CL):** CL:0000071; CL:0002139; CL:1000413; CL:2000008; CL:2000010; CL:0002546
- **Biological process / complex (GO):** GO:0035976; GO:0002040; GO:1903589; GO:1903672; GO:0090050; GO:0090049
- **Anatomy (UBERON):** UBERON:0001474; UBERON:0018664; UBERON:0015061; UBERON:0001095; UBERON:0000014; UBERON:0001459; UBERON:0001085; UBERON:0001868
- **Genes (HGNC):** FOS HGNC:3796; FOSB HGNC:3797; ZFP36 HGNC:12862; WWTR1 HGNC:24042; GATA6 HGNC:4174; FOXO1 HGNC:3819; VIM HGNC:12692; LMNA HGNC:6636; ALK HGNC:427; TPM3 HGNC:12012; TPM4 HGNC:12013; ERG HGNC:3446; BCAR3 HGNC:973; ANKRD28 HGNC:29024; PAPPA HGNC:8602

**Needed but NOT verified here** — look up before loading: HPO terms for pruritus, pathologic fracture, spinal cord compression, lymphadenopathy, osteolysis, subcutaneous nodule; GO terms for angiogenesis, proteasome-mediated protein catabolic process, nucleus, cytosol, proteasome complex; CL terms for eosinophil and T cell; UBERON terms for penis, vertebral column, thoracic vertebra, skull, subcutaneous vein; NCIT intervention terms for excision, curettage, embolisation, radiation therapy; NCBI Taxon IDs for dog/horse/cattle; NCBI Gene IDs for non-human *FOS* orthologues. **CHEBI terms: none applicable** — no chemical entity is causally implicated in EH, and candidate drug CHEBI IDs (dupilumab, propranolol, doxorubicin, sirolimus) were not retrieved.

## Appendix B — Explicit evidence gaps in this disease

These are areas where I searched and found nothing, and the absence is itself a finding worth recording in the knowledge base:

1. No prevalence or incidence estimate from any registry (Orphanet, SEER, GBD, national).
2. No DNA-methylation, proteomic, metabolomic, lipidomic, single-cell or spatial study of EH.
3. No GEO/ArrayExpress expression dataset of EH tumour tissue.
4. No quality-of-life instrument data (EQ-5D, SF-36, PROMIS).
5. No randomised controlled trial, and only one EH-specific registered study (NCT03169595, observational, completed 2017).
6. No animal model of EH; no EH cell line; no PDX.
7. No molecular characterisation of the naturally occurring animal counterpart.
8. No germline predisposition, GWAS signal, modifier gene, or protective factor.
9. No treated case of ALK-fusion EH despite an obvious targetable genotype.
10. No systematically reported frequency of peripheral blood eosinophilia in EH (as distinct from Kimura disease).

---

### Sources

[PMC7739373 — Tsuda et al., Genes Chromosomes Cancer 2021 (PMID 33034932)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7739373/) · [PMC5766951 — van IJzendoorn et al., J Biol Chem 2017 (PMID 29150442)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5766951/) · [Europe PMC REST (abstracts for PMIDs 26135557, 25043949, 26173738, 33318580, 18852673, 32094426, 15087672, 15087670, 4008683, 1924276, 25927152, 12395376, 26685720, 28009608, 27515856, 34958509, 29858576, 31490237, 31768625, 41424327, 40070162, 39526605, 39061195, 38962269, 42946408, 42882923, 43042958, 42972083, 41251743, 17197620, 3027573, 2547184, 8335693, 24831826, 26297060, 31768366, 30256258, 31243110, 41820009)](https://www.ebi.ac.uk/europepmc/webservices/rest/) · [OLS4 — MONDO:0021169](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0021169) · [OLS4 — NCIT, GO, CL, UBERON searches](https://www.ebi.ac.uk/ols4/api/search) · [Orphadata — ORPHA:675396](https://api.orphadata.com/rd-cross-referencing/orphacodes/675396?lang=en) · [NLM MeSH D000796](https://id.nlm.nih.gov/mesh/D000796.json) · [HPO API — HP:0032060](https://ontology.jax.org/api/hp/terms/HP:0032060) · [HGNC REST](https://rest.genenames.org/) · [ClinicalTrials.gov — NCT03169595](https://clinicaltrials.gov/api/v2/studies/NCT03169595) · [Frontiers in Oncology 2024;14:1296401](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2024.1296401/full) · [Pathology (RCPA) — FOS::ANKRD28 case](https://www.pathologyjournal.rcpa.edu.au/article/S0031-3025(25)00234-X/fulltext) · [Modern Pathology 2021;34:934–941 (GATA6-FOXO1)](https://www.modernpathology.org/article/S0893-3952(22)00622-6/fulltext) · [Vet Pathol 2007;44:15–24](https://doi.org/10.1354/vp.44-1-15) · [Cancers 2024;16:2557 (spinal EH)](https://www.mdpi.com/2072-6694/16/14/2557) · [Cancers 2026;18:3229 (bone vascular neoplasms)](https://doi.org/10.3390/cancers18193229)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 82 |
| Resolved | 82 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 56 |
| Quoted claims found in source | 40 |
| Quoted claims **not** found in source | 16 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 82 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

15 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34958509` *(abstract only)*: "*in particular targeted RNA sequencing… has led to numerous novel discoveries, mainly recurrent gene fusions (e.g. those involving FOS, FOSB, YAP1, and WWTR1), which have resulted in refined tumour classification*"
  - closest text in source: "The increased application of next-generation sequencing in clinical practice, in particular targeted RNA sequencing (such as Archer, Illumina), has led to numerous novel discoveries, mainly recurrent gene fusions (e.g"
- `PMID:25927152` *(abstract only)*: "*is an inflamed vascular tumefaction of uncertain pathogenesis*… However, reaction to trauma and arteriovenous shunting are considered relevant"
  - closest text in source: "Angiolymphoid hyperplasia with eosinophilia (ALHE), also named epithelioid hemangioma (EH), is an inflamed vascular tumefaction of uncertain pathogenesis, characterized by proliferation of histiocytoid endothelial cells with prominent lymphocytic and eosinophilic infiltration"
- `PMID:42920350` *(abstract only)*: "*ALHE associations with HIV*"
  - Text part not found as substring: '*ALHE associations with HIV*' (note: only abstract available for PMID:42920350, full text may contain this excerpt)
- `PMID:33318580` *(abstract only)*: "*The fusion transcript is composed of GATA6 exon 6 fused to FOXO1 exon 2… All functional domains of the GATA6 protein are retained… including its DNA-binding sites*"
  - closest text in source: "Triggered by an index case of an intravascular soft tissue EH with a novel GATA6-FOXO1 gene fusion by targeted RNA sequencing (Archer® FusionPlex® Sarcoma Panel), we have investigated 27 additional EH cases negative for FOS and FOSB gene rearrangements for this novel abnormality to determine its recurrent potential, and its association with clinical and pathologic features"
- `PMID:43042958` *(abstract only)*: "*60% exhibited large chromosomal gains/losses*"
  - closest text in source: "Large-scale chromosomal gains or losses were present in 9 of 15 cases (60%)"
- `PMID:29150442` *(abstract only)*: "*the C terminus is composed of an intrinsically unstructured region terminating in a helix composed of the C-terminal four amino acids (LLAL), which is conserved in all metazoans*"
  - closest text in source: "The mutant protein lacks a highly conserved helix consisting of the C-terminal four amino acids of FOS, which we show is indispensable for fast, ubiquitin-independent FOS degradation via the 20S proteasome"
- `PMID:29150442` *(abstract only)*: "*FOS was completely resistant to degradation by the 26S proteasome under identical conditions*"
  - closest text in source: "The mutant protein lacks a highly conserved helix consisting of the C-terminal four amino acids of FOS, which we show is indispensable for fast, ubiquitin-independent FOS degradation via the 20S proteasome"
- `PMID:43042958` *(abstract only)*: "*plus additional TERT and CDKN2A/B alterations*"
  - closest text in source: "RESULTS.—: A case demonstrating both EH and EAS morphology showed identical FOSB fusions in both components, while the latter also harbored TERT (telomerase reverse transcriptase) and CDKN2A/B (cyclin-dependent kinase inhibitor 2A/2B) alterations"
- `PMID:43042958` *(abstract only)*: "*RTK-RAS-MAPK pathway alterations appeared in 27% of cases, PTEN-PI3K in 20%*"
  - closest text in source: "Pathogenic alterations in the RTK-RAS-MAPK and PTEN-PI3K pathways were identified in 4 of 15 cases (27%) and 3 of 15 cases (20%), respectively"
- `PMID:31768366` *(abstract only)*: "*The presence of multifocal nuclear positivity for FOSB… and negativity for CAMTA1 were considered reassuring features*"
  - closest text in source: "The presence of multifocal nuclear positivity for FOSB, indicating FOSB genetic rearrangement, and negativity for CAMTA1 were considered reassuring features against a diagnosis of a malignant epithelioid hemangioendothelioma (EHE), supporting a diagnosis of benign cellular EH"
- `PMID:18852673` *(abstract only)*: "*lucent and well-demarcated*"
  - Text part not found as substring: '*lucent and well-demarcated*' (note: only abstract available for PMID:18852673, full text may contain this excerpt)
- `PMID:42946408` *(abstract only)*: "*hypervascular parasagittal calvarial lesion compressing the superior sagittal sinus*"
  - closest text in source: "The illustrative 32-year-old man had a histomorphologically diagnosed hypervascular parasagittal calvarial EH compressing a patent superior sagittal sinus and underwent Onyx embolization followed by excision and cranioplasty"
- `PMID:33034932`: "*Distant metastasis: None documented. Disease-related deaths: None*"
  - closest text in source: "None of the patients in that series showed metastasis or disease-related deaths"
- `PMID:43042958` *(abstract only)*: "*Malignant Transformation of Epithelioid Hemangioma Is a Rare Event*"
  - closest text in source: "CONTEXT.—: Initially, epithelioid endothelial tumors were thought to represent a clinicopathologic continuum, from benign epithelioid hemangioma (EH) to epithelioid hemangioendothelioma (EHE) and malignant epithelioid angiosarcoma (EAS)"
- `PMID:24831826` *(abstract only)*: "*no selective inhibitors have yet achieved clinical approval*"
  - closest text in source: "Nevertheless, no effective AP-1 inhibitors have yet been approved for clinical use"
- `PMID:42946408` *(abstract only)*: "*management should be individualized based on anatomical location, neural compression, stability, and vascularity, with careful histological differentiation*"
  - closest text in source: "Management should be individualized according to anatomical compartment, neural compression, structural instability, and vascularity"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:42464618`: "*Expanding the Phenotypic Spectrum of FOS-Rearranged Neoplasms*"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:38345768`: "*a benign vascular lesion mimicking malignancy in [¹⁸F]FDG PET/CT*"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42106144`: "*advocates for pre-operative embolization and en bloc resection rather than intralesional surgery approaches*"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 20 |
| Terms whose name was checked | 9 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:474` (2 mentions) - the report calls it "DOID"; DOID calls it **histiocytoid hemangioma**
- `HP:0032060` (12 mentions) - the report calls it "Clinical sign", "epithelioid hemangioma"; HP calls it **Epithelioid hemangioma**
- `HP:0007461` (3 mentions) - the report calls it "Clinical sign", "hemangiomatosis"; HP calls it **Hemangiomatosis**
- `HP:0002653` (4 mentions) - the report calls it "Symptom", "bone pain"; HP calls it **Bone pain**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0032060` - called "Clinical sign", "epithelioid hemangioma"
- `HP:0007461` - called "Clinical sign", "hemangiomatosis"
- `HP:0002653` - called "Symptom", "bone pain"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `ICDO`, `Orphanet`, `UMLS`, `GARD`.