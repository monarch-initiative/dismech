---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-07T18:46:28.552228'
end_time: '2026-12-07T19:08:25.079531'
duration_seconds: 1316.53
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Pleomorphic Rhabdomyosarcoma
  mondo_id: MONDO:0017386
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: not recorded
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
  web_search_requests: 26
  num_turns: 99
  total_cost_usd: 7.456756499999997
  session_id: 632560a9-ba11-461c-bf4f-a6e5d67a9e98
  stop_reason: end_turn
  tool_calls: 98
  retrieval_calls: 98
  assistant_text_blocks: 1
citation_count: 55
reference_validation:
  total_references: 56
  verified: 56
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 65
  quotes_valid: 30
  quotes_unsupported: 35
  unsupported_quote_references:
  - PMID:42783458
  - PMC:PMC13609418
  - PMID:37593416
  - PMC:PMC10428123
  - PMID:21316601
  - PMID:38722224
  - PMC:PMC11664927
  - PMID:40259433
  - PMC:PMC12012931
  - PMID:31161653
  - PMID:16012847
  - PMC:PMC8001728
  - PMID:35655404
  - PMC:PMC9545443
  - PMID:12124838
  - DOI:10.1093/jjco/hyad188
  - DOI:10.3389/fonc.2025.1511957
  quotes_not_checkable: 1
  relevance_assessed: 56
  on_topic: 32
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 53
  verified: 42
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 37
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0017386
    reported_labels:
    - if available
    - Pleomorphic rhabdomyosarcoma
    ontology_label: pleomorphic rhabdomyosarcoma
  not_configured: 2
  not_configured_terms:
  - ORPHA:293199
  - DOID:3250
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pleomorphic Rhabdomyosarcoma
- **MONDO ID:** MONDO:0017386 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pleomorphic Rhabdomyosarcoma** covering all of the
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

# Pleomorphic Rhabdomyosarcoma (MONDO:0017386) — Comprehensive Disease Characteristics Report

**Prepared:** 7 December 2026 · **Target entity:** `MONDO:0017386 (Pleomorphic rhabdomyosarcoma)` · **Category:** Cancer

---

## Interpretation and scope statement (read first)

The template records **"Causal gene(s): not recorded"** for this entry, and that is substantively correct rather than a gap in the record. Pleomorphic rhabdomyosarcoma (PRMS) is **not a Mendelian disorder and has no single germline causal gene**: it is a sporadic, genomically complex adult soft-tissue sarcoma defined by morphology and skeletal-muscle immunophenotype, not by a defining fusion or a defining mutation. The genes that function as its dominant **recurrent somatic drivers** are **`HGNC:11998` (TP53)** and **`HGNC:9884` (RB1)**, with **`HGNC:1787` (CDKN2A)** deletion as a third frequent event — altered in 79%, 43% and 43% respectively of a 14-case targeted-sequencing cohort ([Saoud et al., *Genes Chromosomes Cancer* 2024; PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)). This distinguishes it unambiguously from the fusion-driven *PAX3/PAX7::FOXO1* alveolar RMS and from *RAS*-pathway–driven embryonal RMS. All identifiers below were retrieved in this session; where a fact could not be retrieved from a primary or authoritative secondary source, the section says so explicitly rather than filling the gap from memory.

One retrieval limitation to flag up front: **PathologyOutlines.com returned HTTP 429 and could not be fetched directly**; the few facts attributed to it below come from the search engine's indexed summary of that page and are flagged as lower-confidence. The WHO *Classification of Tumours* 5th edition text was likewise only reachable through an indexed third-party PDF.

---

## 1. Disease Information

### 1.1 Overview

Pleomorphic rhabdomyosarcoma is a high-grade malignant mesenchymal neoplasm showing skeletal-muscle (rhabdomyoblastic) differentiation, composed of bizarre polygonal, round and spindled cells, occurring almost exclusively in middle-aged and older adults, and typically presenting as a rapidly enlarging, often painful deep soft-tissue mass of the lower limb.

The NCI Thesaurus definition, retrieved verbatim from the EVS REST API for `NCIT:C4258 (Pleomorphic Rhabdomyosarcoma)`:

> "An aggressive malignant mesenchymal neoplasm with skeletal muscle differentiation that occurs in adults and rarely in children and is characterized by the presence of bizarre round, spindle, and polygonal cells. Clinical presentation includes a rapidly enlarging painful mass usually of the lower extremities."
> — [NCI Thesaurus C4258, EVS REST API v26.11e](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C4258?include=full)

The same definition text is carried as the MONDO definition for `MONDO:0017386 (Pleomorphic rhabdomyosarcoma)` ([EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017386)).

The WHO diagnostic requirement — retrieved via an indexed copy of the WHO *Classification of Tumours* soft-tissue text — adds the critical exclusion criterion:

> "Pleomorphic rhabdomyosarcoma is a high grade sarcoma occurring almost exclusively in adults and consisting of bizarre polygonal, round, and spindle cells which display evidence of skeletal muscle differentiation… **No embryonal or alveolar component should be identified.** The prognosis for these tumours is poor and reliable prognostic factors have yet to be developed."
> — [WHO Classification of Tumours (indexed PDF)](https://aaot.org.ar/_docs/pdfs/who-classification.pdf)

A clinically important consequence of the molecular data reviewed in §4 is that PRMS is now understood as biologically belonging with the **adult pleomorphic sarcomas** (undifferentiated pleomorphic sarcoma, pleomorphic liposarcoma) rather than with paediatric RMS. Saoud et al. concluded that the "molecular landscape of PRMS aligns with other adult pleomorphic sarcomas and is distinct from that of ERMS" ([PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)); Beird et al. found PRMS "clustered more closely with other complex karyotype sarcomas than with pediatric alveolar and embryonal rhabdomyosarcoma" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).

A 2025 single-cell study frames the entity's unsettled nosological position plainly: PRMS "is a rare soft-tissue tumor that **occupies an uncertain middle ground between rhabdomyosarcoma and undifferentiated pleomorphic sarcoma**" ([Kopantseva et al., *Int J Mol Sci* 2025; PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)).

### 1.2 Key identifiers

| Resource | Identifier | Source of retrieval |
|---|---|---|
| **MONDO** | `MONDO:0017386 (Pleomorphic rhabdomyosarcoma)` | [EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017386) |
| **NCIT** | `NCIT:C4258 (Pleomorphic Rhabdomyosarcoma)` | [EVS REST](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C4258?include=full) |
| NCIT (child, adult) | `NCIT:C27369 (Adult Pleomorphic Rhabdomyosarcoma)` | EVS REST (child concepts of C4258) |
| NCIT (child, childhood) | `NCIT:C7959 (Childhood Pleomorphic Rhabdomyosarcoma)` | EVS REST |
| NCIT (parent) | `NCIT:C3359 (Rhabdomyosarcoma)` | EVS REST |
| **Orphanet** | ORPHA:293199 | MONDO xref (OLS4). *Note: orpha.net itself returned a bot-verification page and could not be fetched.* |
| **ICD-O-3** | **8901/3** (pleomorphic rhabdomyosarcoma, NOS / adult type) | NCIT C4258 property (EVS REST); corroborated by indexed WHO/SEER lists |
| **ICD-9** | 171.9 | MONDO xref (OLS4) |
| **ICD-11** | Reported as **2B55 & XH5SX9** (primary site + morphology stem) — ⚠ *from indexed PathologyOutlines summary only; the WHO ICD-11 browser could not be queried directly in this session and this should be re-verified* | WebSearch result |
| **MeSH / UMLS** | UMLS CUI **C0334480**; MedGen Concept ID **137770** | NCIT C4258 property; MONDO xrefs. *A distinct MeSH descriptor specific to the pleomorphic subtype was not retrieved* |
| **SNOMED CT** | 404054005 | MONDO xref (OLS4) |
| **Disease Ontology** | DOID:3250 | MONDO xref (OLS4) |
| **GARD** | 0021165 | MONDO xref (OLS4) |
| **OncoTree** | PLRMS | MONDO xref (OLS4) |
| **OMIM** | **No OMIM entry retrieved.** Consistent with PRMS being a somatic, non-Mendelian neoplasm | — |

### 1.3 Synonyms and alternative names

- Pleomorphic rhabdomyosarcoma, NOS (GDC synonym, `NCIT:C4258`)
- Pleomorphic rhabdomyosarcoma, adult type (ICD-O-3 8901/3 label, indexed SEER/WHO lists)
- Adult pleomorphic rhabdomyosarcoma (`NCIT:C27369`)
- pRMS / PRMS / P-RMS (abbreviations used variably across the literature; the PUSH consortium uses "P-RMS", [Baldi et al. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/))
- ⚠ "Anaplastic rhabdomyosarcoma" appears as an equated synonym in one indexed secondary source, but this conflicts with current usage, in which anaplasia is a feature graded *within* embryonal RMS. **Do not import this as a synonym** without further verification.

### 1.4 Information provenance

The content of this report is **aggregated disease-level**, derived from: (a) institutional pathology/genomic case series (n = 14–45), (b) national and international registry/administrative datasets (SEER, NCDB, Japanese Bone and Soft Tissue Tumor Registry, French NETSARC, PUSH consortium), (c) ontology and terminology services, and (d) single-case molecular reports. **No EHR-derived individual patient-level data source was accessed.** No disease-specific patient registry dedicated to PRMS alone was identified.

---

## 2. Etiology

### 2.1 Disease causal factors

PRMS is a **sporadic somatic neoplasm**. There is no established infectious, nutritional or single-exposure cause. The primary causal mechanism is the acquisition, in a myogenic-competent cell, of **biallelic inactivation of the TP53 and RB1 tumour-suppressor pathways on a background of extreme genomic instability**.

Direct evidence (human, whole-genome sequencing, n = 25):

> "The most common deleterious somatic mutations in PRMS were those in TP53 and RB1." … "The alterations in TP53 and RB1 were associated with high frequencies of whole-genome doubling (11/14, 79%), kataegis (11/14, 79%), and chromothripsis (10/14, 71%)."
> — Beird HC et al., *HGG Advances* 2023;4(4):100224. [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/); DOI 10.1016/j.xhgg.2023.100224

Direct evidence (human, targeted NGS, n = 14 PRMS vs 23 ERMS):

> "high frequency of TP53 (79%) and RB1 (43%) alterations" in PRMS versus 4% and 0% in ERMS.
> — Saoud C et al., *Genes Chromosomes Cancer* 2024;63(5):e23238. [PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)

Independent orthogonal evidence (human, genome-wide methylation, n = 154 RMS):

> "The PRMS molecular group was **devoid of recurrent activating mutations** but did have a high frequency of inactivating mutations in tumor suppressors, including TP53, RB1, NF1, and PTEN."
> — Clay MR et al., *Sci Rep* 2021;11:22213. [PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/); DOI 10.1038/s41598-021-01649-w

Note the strong **negative** finding that constrains any causal model: unlike fusion-negative ERMS/ARMS, **RAS-pathway activation is essentially absent**. Beird et al.: "unlike fusion-negative ARMS and ERMS that have mutations in NRAS, **no RAS family mutations were detected**." Saoud et al. report 0% RAS-pathway alterations in PRMS versus 52% in ERMS. PRMS is therefore a tumour-suppressor-loss disease, not an oncogene-activation disease.

### 2.2 Risk factors

**Genetic risk factors**

| Factor | Evidence | Strength |
|---|---|---|
| **Somatic TP53 (`HGNC:11998`) loss/mutation** | 79% of PRMS ([PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)); most common deleterious somatic mutation on WGS ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)) | Strong, human |
| **Somatic RB1 (`HGNC:9884`) loss** | 43% ([PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)) | Strong, human |
| **Somatic CDKN2A (`HGNC:1787`) deletion** | 43% in PRMS vs 13% in ERMS ([PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)) | Moderate, human |
| **Germline pathogenic TP53 (Li-Fraumeni spectrum)** | One of 14 PRMS carried "a pathogenic heterozygous germline TP53 mutation (exon 5 p.R175H)" in a 46-year-old man ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)). In a prospective 559-proband adult sarcoma cohort, pathogenic TP53 was found in 20/559 (3.6%), 17 germline, including one rhabdomyosarcoma ([Mitchell G et al., *PLoS One* 2013;8:e69026; PMID 23894400](https://pmc.ncbi.nlm.nih.gov/articles/PMC3718831/)) | **Rare but real**; counter-balanced by Beird et al., who found "**No germline mutations in TP53 or RB1 were seen**" in their 25-case series |
| NF1 (`HGNC:7765`), PTEN loss | Listed among recurrently inactivated tumour suppressors in the PRMS methylation class ([PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)); NF1 somatic alteration was 0/14 in Saoud et al. and only one NF1 mutation in Beird et al. | Weak / inconsistent |
| Classic paediatric RMS predisposition syndromes (Li-Fraumeni, NF1, Beckwith-Wiedemann, Costello, Noonan, DICER1) | These are established for **paediatric** RMS, principally embryonal ([American Cancer Society, Causes, Risk Factors and Prevention of Rhabdomyosarcoma](https://www.cancer.org/cancer/types/rhabdomyosarcoma/causes-risks-prevention.html)) | **Not demonstrated for adult PRMS**; do not transfer without qualification |

**Environmental / demographic risk factors**

- **Older age** is the single most consistent demographic risk factor. Median age at diagnosis across independent series: 71.5 y (n=45, UK/Swiss multicentre, [PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)); 64 y (n=243, NCDB, [PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)); 63 y (n=182, Japan registry, [DOI 10.1093/jjco/hyad188](https://academic.oup.com/jjco/article/54/4/471/7511989)); 58 y (n=25, WGS cohort, [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)); 54 y (n=38, [PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)); 53 y (n=14, [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)); 51 y (n=258, French national, [PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)).
- **Male sex** — a consistent but modest excess: 64% male (Japan registry, n=182); 62% male (NCDB, n=243); 8:6 (Saoud). Furlong et al. described PRMS as "a tumor of predominantly **middle-aged adult males** in the lower extremity" ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)).
- **Prior therapeutic ionizing radiation.** A 2026 review states that pRMS "can arise secondary to radiation therapy" ([Kopantseva et al., *Med Sci (Basel)* 2026;14(5):585; PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)). Mechanistically coherent with radiation-associated sarcoma risk, which is markedly elevated in germline-TP53 carriers (~8.8% at 15 years, per [JAMA Oncol 2024, DOI 10.1001/jamaoncol.2024.3683](https://pmc.ncbi.nlm.nih.gov/articles/PMC11393750/)) — but **no PRMS-specific radiation attributable-fraction estimate was retrieved**.
- **No occupational, dietary, smoking, alcohol, or pollution exposure has been established as a PRMS risk factor** in any source retrieved. For RMS generally, reported associations (congenital defects, prenatal ionizing radiation, parental cocaine/cannabinoid use, pre-term birth) relate to **paediatric** disease and are not transferable ([ACS](https://www.cancer.org/cancer/types/rhabdomyosarcoma/causes-risks-prevention.html)).

### 2.3 Protective factors

**No genetic protective variants, protective modifier alleles, dietary factors or lifestyle exposures have been identified for PRMS.** Searches of the recent literature returned nothing on this topic for this entity. This is expected for an ultra-rare, late-onset, genomically chaotic sarcoma that is too rare for GWAS or case-control exposure studies.

The one factor that behaves protectively in a *prognostic* (not incidence) sense is **high immune infiltrate**: "OS was better in patients with higher ESTIMATE scores (p = 0.007)" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). This is an outcome modifier, not a protective factor against developing disease.

### 2.4 Gene–environment interactions

**No PRMS-specific gene–environment interaction study was retrieved.** The one plausible, partially evidenced interaction is **germline TP53 status × therapeutic radiation exposure**, extrapolated from the Li-Fraumeni radiation-associated sarcoma literature cited above. This should be recorded in the knowledge base as *inferred by extrapolation, not demonstrated in PRMS*.

---

## 3. Phenotypes

PRMS is a localized solid tumour, so its "phenotype" profile is dominated by a single presenting sign plus site-dependent mass effects and metastatic manifestations. HPO coverage for this entity is thin — only four RMS-related HPO terms exist (`HP:0002859`, `HP:0006779`, `HP:0006743`, `HP:0500092`), **none specific to the pleomorphic subtype** ([HPO API](https://ontology.jax.org/api/hp/search?q=rhabdomyosarcoma)).

### 3.1 Core phenotype table

| Phenotype | HPO suggestion | Type | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Deep soft-tissue sarcoma of skeletal muscle | `HP:0030448 (Soft tissue sarcoma)`; `HP:0002859 (Rhabdomyosarcoma)`; parent `HP:0100242 (Sarcoma)` | Clinical sign / neoplasm | Adult (6th–7th decade) | Severe | Rapidly progressive | ~100% (definitional) | [PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/); [NCIT C4258](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C4258?include=full) |
| Rapidly enlarging soft-tissue mass | `HP:0031459 (Soft tissue neoplasm)`; for limb presentation `HP:6000840 (Localized soft-tissue swelling on extremity)` | Physical manifestation | Adult | Severe | Rapid | Dominant presentation | NCIT C4258 definition (verbatim above) |
| Pain in the affected limb | `HP:0009763 (Limb pain)`; `HP:0012514 (Lower limb pain)`; `HP:0012513 (Upper limb pain)` | Symptom | Concurrent with mass | Moderate–severe | Progressive | Common; "painful mass" is part of the NCIT definition | NCIT C4258 |
| Large tumour size at presentation | — (no suitable HPO term retrieved) | Clinical sign | At diagnosis | — | — | Median 8.5 cm (range 3.2–27.0 cm), n=14 ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)); range 3.5–30 cm, n=25 ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)); 1.5–15.0 cm, n=38 ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)) | |
| Distant metastasis (predominantly lung) | `HP:0002048 is not applicable`; use anatomical annotation `UBERON:0002048 (lung)` | Clinical course | Diagnosis or follow-up | Severe | Progressive | 29% metastatic at presentation (n=45, [PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)); 13% metastatic/nodal at diagnosis (n=258, [PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) | |
| Constitutional symptoms (weight loss) in visceral/GI presentations | `HP:0001824 (Weight loss)` | Symptom | At presentation | Variable | — | Not quantified for PRMS | Site-specific case reports, e.g. [PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/) |
| Severe anaemia (visceral/GI primary with bleeding) | — (laboratory abnormality; no PRMS-specific HPO annotation retrieved) | Laboratory abnormality | At presentation | Severe (Hb 3 g/dL in the reported case) | — | Anecdotal | [PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/) |

### 3.2 Morphologic sub-phenotypes (pathology-level)

Furlong et al. systematically subdivided 38 adult PRMS into three morphologic variants — **classic PRMS (8 cases), round-cell PRMS (13 cases), and spindle-cell PRMS (17 cases)** ([*Mod Pathol* 2001;14:595–603; PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)). These are descriptive variants, not separate diseases; no HPO terms exist for them.

Saoud et al. add a useful frequency datum for the diagnostic hallmark: "Scattered to rare **tadpole-shaped cells** with densely eosinophilic cytoplasm were present in **13 cases (93%)**", with cross-striations absent ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)).

### 3.3 Age of onset, severity, progression (summary)

- **Onset:** adult; the WHO description is "almost exclusively in adults". Indexed secondary sources place the peak in the sixth to seventh decade. The extreme documented age range in a single methylation-defined series is **9–79 years** ([PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)), and 13–92 years in the WGS series ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). Paediatric cases falling in the PRMS methylation class are genuine but exceptional.
- **Severity:** uniformly severe. PRMS is high-grade by definition (FNCLCC grade 3 per indexed sources; see §8.2 caveat).
- **Progression:** rapid and relentless without treatment. In advanced disease treated with systemic agents, median PFS on first-line anthracyclines was only **5.2 months** ([Baldi et al. 2026; PMID 41819027](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/)).

### 3.4 Quality-of-life impact

**No PRMS-specific EQ-5D, SF-36 or PROMIS data were retrieved.** No disease-specific QoL instrument exists. The documented functional burden is surgical: in the Japanese registry, **78% underwent surgery and 73% of those had limb-salvage procedures** ([DOI 10.1093/jjco/hyad188](https://academic.oup.com/jjco/article/54/4/471/7511989)), and in the NCDB cohort **93% had resection/limb-sparing surgery and 7% amputation** ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)) — i.e. roughly one in fourteen surgically treated patients loses a limb. Several open trials embed QoL/functional outcome endpoints for soft-tissue sarcoma generally (e.g. NCT07169344), but none is PRMS-specific.

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

There is **no Mendelian causal gene and no defining fusion**. The recurrently altered somatic driver genes, with HGNC IDs retrieved from genenames.org:

| Gene | HGNC ID | Alteration frequency in PRMS | Comparator (ERMS) | Source |
|---|---|---|---|---|
| **TP53** | `HGNC:11998` | **79%** (11/14) | 4% | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| **RB1** | `HGNC:9884` | **43%** (6/14) | 0% | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| **CDKN2A** | `HGNC:1787` | **43%** deletion (6/14) | 13% | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| **ARID1B** | `HGNC:18040` | 14% (2/14); also gained on chr6 in 4/25 WGS cases | — | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/); [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/) |
| **NOTCH3** | — (not looked up) | 14% (2/14) | — | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| **ATRX** | `HGNC:886` | 7% in PRMS — explicitly **lower** than in other adult pleomorphic sarcomas | — | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| **NF1** | `HGNC:7765` | 0/14 in Saoud; "only one NF1 mutation" in Beird; listed among inactivated tumour suppressors in the methylation-defined class | 22% in ERMS | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/); [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/); [PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/) |

Lineage/diagnostic genes (not drivers): **MYOD1 `HGNC:7611`**, **MYOG `HGNC:7612`**, **DES `HGNC:2770`**.

### 4.2 Pathogenic variants

- **Somatic vs germline:** Overwhelmingly **somatic**. The definitive statement is Beird et al.: "**No germline mutations in TP53 or RB1 were seen**" across their 25-patient WGS cohort ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). The counter-example is Saoud et al.'s single case: "a pathogenic heterozygous **germline TP53 mutation (exon 5 p.R175H)**" in a 46-year-old man ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)). TP53 p.R175H is a canonical Li-Fraumeni/hotspot allele.
- **Variant class:** The dominant mechanism is **structural/copy-number loss**, not point mutation. TP53 and RB1 "resided in frequently deleted regions (17p and 13q respectively)" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). CDKN2A alterations are **homozygous deletions**. Point mutations (missense/nonsense/frameshift) co-occur, but the characteristic lesion is biallelic deletion on a chromothriptic background.
- **Functional consequence:** **Loss of function** of TP53, RB1 and CDKN2A. For TP53 hotspot missense alleles such as p.R175H, mouse modelling supports an additional **gain-of-function/dominant** contribution: Doyle et al. showed "mutant p53 can co-operate with activated, mutant KRas to influence tumourigenesis and metastatic potential", with mutant-p53 mice developing disease faster and metastasizing, unlike p53-null mice ([*J Pathol* 2010; PMID 20662002](https://pubmed.ncbi.nlm.nih.gov/20662002/)).
- **ACMG/AMP classification and population allele frequency:** **Not applicable to the somatic lesions.** For the germline TP53 p.R175H allele, no ClinVar record or gnomAD frequency was independently retrieved in this session; it should be looked up directly in ClinVar before being asserted in the knowledge base.
- **COSMIC/TCGA/cBioPortal-level somatic catalogues specific to PRMS were not queried in this session** — the two sequencing studies above are the primary PRMS-specific somatic resources available.

### 4.3 Modifier genes

The clearest modifier evidence is from mouse genetics rather than human association studies. **Rb1 acts as a phenotype modifier rather than an initiator**:

> "Rb1 loss was not a necessary and sufficient mutational event for rhabdomyosarcomagenesis, nor a strong cooperative initiating mutation. Instead, **Rb1 loss was a modifier of progression and increased anaplasia and pleomorphism**." … "Rb1 loss from an already low pRb baseline is a significant disease modifier, raising the possibility that **some cases of pleomorphic rhabdomyosarcoma may in fact be Pax3:Foxo1a-expressing aRMS with Rb1 or pRb loss of function**."
> — Kikuchi K et al., *Skelet Muscle* 2013;3:27. [PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/); DOI 10.1186/2044-5040-3-27

In that model, adding conditional *Rb1* deletion to *Pax3:Foxo1a;p53* accelerated latency from **107 to 67 days**. Note the provocative implication for human diagnosis: pRb loss can make an alveolar RMS *look* pleomorphic.

### 4.4 Epigenetic information

PRMS has a **distinct, classifier-grade DNA methylation signature**. Two independent findings:

1. In a 154-tumour RMS methylation study, PRMS emerged as one of four methylation classes (alongside ARMS, ERMS, and *MYOD1*-mutant spindle-cell/sclerosing RMS). The PRMS class comprised adults aged 61–79 (mean 69.8, median 68.5) plus three paediatric patients aged 9, 14 and 16, "expanding the age range of these rare tumors" ([Clay MR et al., *Sci Rep* 2021;11:22213; PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)).
2. Strikingly, PRMS methylomes resemble normal muscle more than they resemble paediatric RMS: "**PRMS methylomes were more highly related to those of normal skeletal muscle than to those of ARMS and ERMS**" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). This is consistent with PRMS arising from a more mature/adult myogenic compartment and lacking the developmental-programme hijacking that characterizes fusion-driven RMS.

**No PRMS-specific histone-modification or chromatin-accessibility dataset was retrieved**; ENCODE/Roadmap do not contain PRMS samples. Note that *ARID1B* (SWI/SNF chromatin remodeller) alteration at 14% and gain in 4/25 WGS cases is the one chromatin-regulator signal in the somatic landscape.

### 4.5 Chromosomal abnormalities

PRMS has a **complex karyotype with no recurrent balanced translocation** — the defining cytogenetic contrast with ARMS.

| Feature | Value | Source |
|---|---|---|
| Whole-genome doubling | 11/14 (79%) | [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/) |
| Kataegis | 11/14 (79%) | ibid. |
| Chromothripsis | 10/14 (71%) | ibid. |
| Median structural rearrangements per patient | **474** | ibid. |
| Median non-synonymous point-mutation burden | reported as "median = 39 per MB"; significantly higher than ARMS (p = 8.36 × 10⁻⁶) and ERMS (p = 2.58 × 10⁻⁵) | ibid. ⚠ *the per-Mb normalization is high for a sarcoma; verify against the primary table before ingesting the absolute value* |
| Recurrent deletions | **17p** (TP53), **13q** (RB1), **10p** (GATA3, KIF5B, MLLT10); homophilic-adhesion genes CDH10, CELSR1, IGSF9B | ibid. |
| Recurrent gains | chromosome **6** (ARID1B locus, n=4) | ibid. |
| Arm-level changes (independent cohort) | chr22q gain (21%); chr6q loss (21%); **chromosome 8 gain absent (0%)** vs 61% in ERMS | [PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) |
| Copy number in the methylation-defined PRMS class | "frequent gain of 1p"; "frequent gain of 6q24.3, a region containing FBXO30"; "loss of 13, including focal changes at the RB1 locus" | [PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/) |

**Diagnostically decisive negative:** PRMS displays "complex karyotypes with multiple numeric and structural aberrations, but **without near-haploidy or pseudohyperdiploidy**" — the feature that separates it from inflammatory rhabdomyoblastic tumour (see §10.4) ([Sukhanova M et al., *Genes Chromosomes Cancer* 2022; PMID 35655404](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/)).

---

## 5. Environmental Information

- **Environmental factors.** The only environmental exposure with any PRMS-specific support is **prior therapeutic ionizing radiation**, noted as a secondary-sarcoma route in a 2026 review ([PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)). **No CTD, TOXNET or EPA query returned PRMS-specific toxicant associations.** No chemical, heavy-metal, pesticide or occupational exposure has been linked to PRMS in any source retrieved.
- **Lifestyle factors.** **None established.** No smoking, alcohol, diet, obesity, or physical-activity association with PRMS was retrieved. This is a genuine evidence absence, not merely an unsearched area — the disease is too rare for analytic epidemiology.
- **Infectious agents.** **Not applicable.** No viral, bacterial, fungal or parasitic agent has been implicated in PRMS pathogenesis in any retrieved source.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The chain below runs from initiating lesion to clinical manifestation. Steps 1–2 and 9–11 are the **least directly demonstrated in human PRMS** and are flagged accordingly.

1. **A myogenic-lineage cell of the adult skeletal muscle compartment — most plausibly a satellite cell (`CL:0000594 (skeletal muscle satellite cell)`) or satellite stem cell (`CL:0008011 (skeletal muscle satellite stem cell)`) — sustains a tumour-suppressor-inactivating hit.** *Inferred, not demonstrated in human PRMS.* The inference rests on (a) cross-species modelling showing satellite cells preferentially give rise to pleomorphic/undifferentiated sarcoma while maturing myoblasts give rise to embryonal RMS ([Rubin BP et al., *Cancer Cell* 2011;19:177–191; PMID 21316601](https://pubmed.ncbi.nlm.nih.gov/21316601/)), and (b) the human methylation finding that PRMS resembles **normal adult skeletal muscle** more than paediatric RMS ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).
2. **Biallelic loss of TP53 function → abolition of the p53-mediated DNA-damage checkpoint.** This **leads to** failure of `GO:0072331 (signal transduction by p53 class mediator)`; functionally equivalent to constitutive `GO:1901797 (negative regulation of signal transduction by p53 class mediator)`. Demonstrated in human tumours (79% TP53 altered) and causally demonstrated in mice (step 2a below).
   - *Branch 2a (model-organism causal demonstration):* in mice, **oncogenic K-ras plus p53 deficiency is sufficient**: "cooperation of oncogenic K-ras and p53 deficiency **resulted in the development of pleomorphic RMS in adult mice**" ([Tsumura H et al., *Oncogene* 2006;25:7673–9; PMID 16785989](https://www.nature.com/articles/1209749)). Note the species disjunction: the mouse route requires RAS activation, whereas human PRMS has **0% RAS-pathway alteration** — so the mouse models the phenotype, not the human genotype.
3. **Checkpoint loss permits tolerance of catastrophic genomic insults, which results in whole-genome doubling (79%), chromothripsis (71%) and kataegis (79%), and a median of 474 structural rearrangements per genome** ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). Demonstrated.
4. **The same instability deletes 13q and the CDKN2A locus, producing loss of RB1 (43%) and of p16^INK4a (43% CDKN2A deletion), which leads to unrestrained G1→S transit.** Demonstrated at the genomic level; the cell-cycle consequence is mechanistically inferred from canonical RB biology rather than measured in PRMS tissue.
5. **Loss of RB1/pRb function additionally blocks terminal myogenic differentiation and drives the pleomorphic, anaplastic morphology.** This step is **causally demonstrated in mice**: adding *Rb1* deletion "increased anaplasia and pleomorphism" and shifted tumours away from classic alveolar morphology ([PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/)); independently, "Rb1 loss alters tumor characteristics to resemble undifferentiated pleomorphic sarcoma phenotype" ([PMID 21316601](https://pubmed.ncbi.nlm.nih.gov/21316601/)). Relevant GO terms: `GO:0035914 (skeletal muscle cell differentiation)`, `GO:2001015 (negative regulation of skeletal muscle cell differentiation)`, `GO:0014816 (skeletal muscle satellite cell differentiation)`.
6. **Differentiation blockade yields a tumour that retains only partial, patchy myogenic commitment** — explaining the clinical-pathological signature of **strong desmin with focal/limited myogenin and MyoD1**: Saoud et al. observed "diffuse desmin expression, limited myogenin/MyoD1 positivity" ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)). Demonstrated.
7. **The tumour cell population branches into myogenic and non-myogenic compartments.** Single-cell transcriptomics resolved eight tumour subclusters; "the tumor populations in pRMS have a clear division into **myogenic and non-myogenic clusters**", with myogenic clusters expressing *MYOD1*, *MYOG*, *MEF2C* and non-myogenic clusters (RSPO3⁺, fibroblast-like, proliferating, S-phase) lacking them ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)). Demonstrated (single patient, n=1 — treat as hypothesis-generating).
8. **The non-myogenic compartment establishes the dominant immunosuppressive signalling to the microenvironment.** "All pRMS tumor clusters use the **MIF–CD74** pathway to suppress the immune response, while **APP, PTN, and CXCL12** signaling are employed predominantly by the non-myogenic tumor clusters" (ligand–receptor pairs: MIF–CD74, APP–CD74, PTN–SDC3, CXCL12–CXCR4) ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)). Demonstrated at transcriptomic level only; the authors explicitly caution that "protein verification, and in vitro and in vivo validation are still needed."
9. **This results in effector T-cell exhaustion and a checkpoint-laden myeloid compartment.** "The cytotoxic T cells in pRMS bear markers of exhaustion (*LAG3*, *HAVCR2*, *EOMES*)" — plus *PDCD1* — "and the macrophages express myeloid checkpoint-related genes (*SIGLEC1*, *SIRPA*, *CSF1R*, *HAVCR2*)" ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)). Cell types: `CL:0000625 (CD8-positive, alpha-beta T cell)`, `CL:0000235 (macrophage)`.
10. **Branch point — immune-high vs immune-low tumours.** Complete biallelic loss of *both* TP53 and RB1 **leads to** a cold tumour: "Samples with low immune infiltrate levels were more likely to have homozygous alterations in **both** TP53 and RB1 than those with high immune infiltrate levels (Fisher's exact test, p = 0.048)" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). The proposed intermediate mechanism — reduced MHC class I from p53 loss, and reduced immune surface receptors/cytokine output from RB1 deficiency — is **inferred from the literature by those authors, not measured in their samples**. The opposite branch (retained immune infiltrate) is associated with tertiary lymphoid structures (CD20⁺ B-cell aggregates in 9/14, 64%), TCR clonality comparable to NSCLC, and **better overall survival (p = 0.007)**.
11. **Unchecked proliferation of a large, deep, high-grade mass → local destructive growth, then haematogenous dissemination (predominantly pulmonary) → death.** Median overall survival 2.8 years in the WGS cohort ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)); 70% of Furlong's patients died of disease at a mean of 20 months ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)).

### 6.2 Category detail

**Molecular pathways.** The two demonstrated axes are the **p53 DNA-damage-response pathway** and the **RB/CDKN2A–E2F cell-cycle pathway**. Pathway enrichment in immune-high tumours implicated "cytokine-cytokine signaling, antigen presentation, JAK-STAT, and TCR pathways" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). A 2026 review additionally reports upregulated Hedgehog (PTCH1/2, SMO), RTK/MAPK, AKT/PI3K/mTOR (~80% of cases), and Wnt/β-catenin (CTNNB1, APC) signalling in pRMS ([PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)) — ⚠ these are review-level claims aggregating heterogeneous primary sources and should be re-derived from primary data before being asserted as PRMS-specific.

**Cellular processes.** Cell-cycle dysregulation (RB1/CDKN2A loss); apoptosis/senescence evasion (TP53 loss); blocked terminal myogenic differentiation (step 5); genome-instability processes (chromothripsis, whole-genome doubling); tumour-immune evasion.

**Protein dysfunction.** Loss of function of p53, pRb and p16^INK4a. An important subtlety from mouse work: pRb function can be lost *without* RB1 mutation — Kikuchi et al. documented "low baseline Rb1, pRb and phospho-pRb expression in aRMS tumors for which the *Rb1* locus was intact," and consequent insensitivity to CDK4/6 inhibition regardless of *Rb1* genotype ([PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/)). **This is directly actionable: it predicts that CDK4/6 inhibitors will fail in this lineage.**

**Metabolic changes.** **No PRMS metabolomic or lipidomic study was retrieved.** The only metabolic signal found is review-level and derived from a murine model ("strong expression of lipid transporter Lamp1 and adipogenic genes", [PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)) — ⚠ note that LAMP1 is a lysosomal membrane protein, not a canonical lipid transporter; treat this claim as unverified.

**Immune system involvement.** Covered in steps 8–10. The headline, counter-intuitive finding is that PRMS is *not* immunologically silent as a class: "Immune infiltrate levels in PRMS were among the highest observed in multiple sarcoma types" and "contrasted with low levels in other rhabdomyosarcoma subtypes" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). The immune-cold phenotype is a *subset* defined by dual TP53/RB1 homozygous loss.

**Tissue damage mechanisms.** Destructive local invasion of skeletal muscle and adjacent compartments, with tumour necrosis; MRI shows "vascularized, extensively necrotic masses" ([AJR imaging review, DOI 10.2214/AJR.11.8213](https://ajronline.org/doi/10.2214/AJR.11.8213)). **No oxidative-stress, ischaemia or fibrosis mechanism specific to PRMS was retrieved.**

**Biochemical abnormalities.** No enzyme deficiency, receptor defect or ion-channel defect is implicated. **Not applicable** to this entity.

**Molecular profiling summary.**
- *Transcriptomics:* bulk RNA-seq showed PAX3 expression positively correlated with age at diagnosis (r² = 0.412, p = 0.00983) and DMD expression negatively correlated (r² = 0.52, p = 0.002422) ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).
- *Single-cell:* one patient, 3,099 cells, eight populations — tumour cells (1,475), proliferating tumour cells (380), mesenchymal stem-like cells (178), fibroblasts (249), endothelial cells (69), vascular smooth muscle cells (78), T cells (344), macrophages (326) ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)).
- *Proteomics, metabolomics, lipidomics, spatial transcriptomics:* **no PRMS-specific datasets were retrieved from PRIDE, MetaboLights, LIPID MAPS or GEO in this session. Record as evidence gaps.**
- *Functional genomics (CRISPR/RNAi):* **no PRMS-specific screen was retrieved.** DepMap contains few if any PRMS lines; the available models (§15) are recent and largely uncharacterized by loss-of-function screening. The closest functional-pharmacology datum is from the BH1522 line: chemosensitivity with low IC50 for cisplatin and topotecan and for the SOS1 inhibitor **BAY-293**, which "suppressed MYC activity" ([Stickler S et al., *Sci Rep* 2025;15:2893; PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)).

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary site distribution** — three independent cohorts, consistent:

| Site | Japan registry, n=182 ([DOI 10.1093/jjco/hyad188](https://academic.oup.com/jjco/article/54/4/471/7511989)) | NCDB, n=243 ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)) | French national, n=258 ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) |
|---|---|---|---|
| Lower extremity | 48% | 49% | — |
| Limbs (combined) | 60% | 65% | **75%** |
| Trunk / thorax | 36% | 9% (thorax) | — |
| Abdomen / pelvis | — | 19% | — |
| Upper limb | 12% | 16% | — |
| Head and neck | 4% | 5% | — |

Beird et al. independently report "the majority of primary sites in the extremity (12/23, 52%)" ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).

**UBERON annotations:** `UBERON:0001134 (skeletal muscle tissue)` — the defining tissue of origin; `UBERON:0008784 (lower limb segment)` — predominant anatomical region; `UBERON:0000376 (hindlimb stylopod)` — the thigh, the single most frequently reported individual site in molecular series; `UBERON:0002048 (lung)` — principal metastatic organ.

**Documented rare primary sites** (each from individual case reports retrieved this session): larynx, retropharyngeal space, flank and mesentery ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)); stomach/duodenum ([PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)); oesophagus ([Pittacolo M et al., *Front Oncol* 2025;15:1511957](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1511957/full)); uterus ([*Sci Prog / J Int Med Res* 2021, DOI 10.1177/03000605211014360](https://journals.sagepub.com/doi/10.1177/03000605211014360)); omentum ([PMC8873375](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8873375/)); inferior vena cava ([PMC12921373](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12921373/)); mandibular gingiva ([PMC13512300](https://pmc.ncbi.nlm.nih.gov/articles/PMC13512300/)); thoracic spine ([PMC5525316](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5525316/)); foot ([PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)); gluteal muscle (HS-RMS-1/2 cell-line origin, [Cellosaurus](https://www.cellosaurus.org/CVCL_B3TM)).

**Secondary organ involvement:** lung is the dominant metastatic site (the BH1522 line derives from a pleural effusion of a lung-metastatic PRMS, [PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)); mediastinal lymphadenopathy documented in a GI primary ([PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)). **A systematic metastatic-site frequency table for PRMS was not retrieved.**

**Body systems:** musculoskeletal (primary); respiratory (metastatic); lymphatic (nodal, uncommon — 13% nodal/metastatic at diagnosis in the French series vs 54% for alveolar RMS, [PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)).

### 7.2 Tissue and cell level

- **Tissue:** striated (skeletal) muscle and deep soft tissue — `UBERON:0001134 (skeletal muscle tissue)`.
- **Putative cell of origin:** `CL:0000594 (skeletal muscle satellite cell)` / `CL:0008011 (skeletal muscle satellite stem cell)`. Evidence is cross-species and inferential: "satellite cells predisposed to giving rise to UPS" while "p53 loss in maturing myoblasts produces embryonal rhabdomyosarcoma" ([PMID 21316601](https://pubmed.ncbi.nlm.nih.gov/21316601/)). The contrast cell type is `CL:0000056 (myoblast)`, favoured for ERMS.
- **Tumour microenvironment cell populations** (single-cell, n=1): `CL:0000235 (macrophage)`, `CL:0000625 (CD8-positive, alpha-beta T cell)`, plus fibroblasts, endothelial cells, vascular smooth muscle cells and mesenchymal stem-like cells ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)).

### 7.3 Subcellular level

The relevant compartments follow from the driver biology rather than from PRMS-specific localization studies: the **nucleus** (p53 and pRb are nuclear transcriptional regulators; chromothripsis and whole-genome doubling are nuclear/chromosomal events) and the **cytoplasm/sarcomeric apparatus** (desmin intermediate filaments and myoglobin, the proteins that establish rhabdomyoblastic differentiation diagnostically). **No PRMS-specific subcellular-localization study was retrieved**, and specific GO Cellular Component CURIEs are therefore not asserted here rather than guessed.

### 7.4 Localization and lateralization

PRMS is a **unifocal, unilateral** deep soft-tissue mass. No bilateral, symmetric or multifocal pattern is described in any retrieved source. Laterality in reported cases is incidental (e.g. right thigh, [PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/); right foot, [PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/); right thigh, [PMID 29100276](https://pmc.ncbi.nlm.nih.gov/articles/PMC5652670/)).

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** adult, with medians clustering in the **sixth to seventh decade** (see §2.2 for the full list of cohort medians: 51–71.5 years). The oldest cohort median is 71.5 y ([PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)); the youngest 51 y ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)).
- **Full documented range:** 13–92 years ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)); 20–95 years ([Japan registry](https://academic.oup.com/jjco/article/54/4/471/7511989)); 22–90 years ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)). Methylation-class assignment has identified genuine paediatric PRMS at ages 9, 14 and 16 ([PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)).
- **Onset pattern:** **subacute to rapid.** The NCIT definition specifies "a rapidly enlarging painful mass" ([NCIT C4258](https://api-evsrest.nci.nih.gov/api/v1/concept/ncit/C4258?include=full)). Not congenital, not insidious-chronic.

### 8.2 Progression and staging

- **Staging framework:** PRMS is staged and managed as an adult soft-tissue sarcoma, **not** by the paediatric IRS grouping system. "Current national guidelines recommend management similar to that of other high-grade soft tissue sarcomas (STS), which include surgery with perioperative radiation (RT) with or without chemotherapy" ([Reddy VK et al., *Sarcoma* 2021;2021:9712070; PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)). That study used AJCC stage II/III as its inclusion criterion (21% stage II, 79% stage III). ⚠ The indexed claim that PRMS carries "FNCLCC histological grade score of 3" comes from a search summary of secondary sources and was not verified against a primary guideline document; note also that FNCLCC grading is conventionally regarded as not applicable to RMS histotypes, so this should be checked before ingestion.
- **Progression rate:** rapid. Median time to progression in a molecularly characterized cohort was **7 months**, with 72% progressing and 65% dying of disease at a median follow-up of only 15 months ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)).
- **Course pattern:** **progressive**, with high local relapse. Relapse rate 53.8% ([PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)).
- **Duration:** typically short. Median OS 2.8 years (WGS cohort), 33 months (French national cohort, n=258), 60.1 months (NCDB resected stage II/III cohort). See §11 for reconciliation of these divergent figures.

### 8.3 Patterns

- **Remission:** treatment-induced only. **No spontaneous regression has been reported.** Objective responses occur: in the largest advanced-disease series, ORR was 50% with anthracycline-based and 42% with gemcitabine-based therapy, but median PFS was 5.2 and 3.7 months respectively ([PMID 41819027](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/)). Durable remission is exceptional — one PD-1-inhibitor-treated patient had a response lasting **53 months**.
- **Critical intervention window:** the **pre-metastatic, localized phase**, where complete surgical resection with negative margins plus radiotherapy determines outcome. R0 resection, radiotherapy and younger age were the three independent prognostic factors in the French national cohort ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)); radiotherapy carried HR 0.40 (95% CI 0.26–0.62, p < 0.001) in the NCDB cohort ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)). Once distant metastasis occurs, the window effectively closes: median survival 9.4 months, HR 6.65 (p < 0.0001) ([Japan registry](https://academic.oup.com/jjco/article/54/4/471/7511989)).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

- **Incidence.** An explicit PRMS-specific population incidence rate was difficult to source. One 2025 case report states: "Its incidence is **4.3 per million in older adults**, where soft tissue sarcomas make up less than 1% of all cancers" ([Aminparast Z et al., *J Med Case Rep* 2025;19:184; PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)) — ⚠ note this figure may refer to rhabdomyosarcoma overall in older adults rather than the pleomorphic subtype specifically, and should be verified against the cited primary source before ingestion. A second indexed source gives "≤1 per 1,000,000 per year" for PRMS, i.e. ultra-rare by EU definition.
- **Relative frequency.** The most reliable framing is proportional: RMS accounts for <3% of adult sarcomas, and **pleomorphic histology accounts for ~19% of adult RMS versus <2% of paediatric RMS** (SEER-based synthesis, [Amer KM et al., *J Orthop Res* 2019; PMID 31161653](https://pubmed.ncbi.nlm.nih.gov/31161653/)). In the French national adult RMS cohort, **PRMS was the single largest subtype at 258/449 (57%)** ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) — the proportion rises steeply with the age of the referral population.
- **Prevalence.** **No prevalence estimate was retrieved.** Given a median survival measured in months to a few years, prevalence approximates annual incidence and is not a meaningful metric for this disease.

### 9.2 Genetic etiology parameters

Every item in this subsection is **not applicable** to PRMS as a somatic neoplasm, and should be recorded as such rather than left blank:

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — sporadic somatic. No Mendelian inheritance. The only germline contribution is rare TP53 (autosomal dominant Li-Fraumeni) as a predisposition, not as the disease gene |
| Penetrance | Not applicable |
| Expressivity | Not applicable |
| Genetic anticipation | Not applicable — not a repeat-expansion disorder |
| Germline mosaicism | Not reported |
| Founder effects | None reported |
| Consanguinity | No role reported |
| Carrier frequency | Not applicable |

The strongest direct evidence for the "sporadic" designation remains Beird et al.: "**No germline mutations in TP53 or RB1 were seen**" in 25 patients ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).

### 9.3 Population demographics

- **Sex ratio.** Male predominance, approximately **1.6–1.8 : 1**. Japan registry: 64% M / 36% F (n=182). NCDB: 62% M / 38% F (n=243). Saoud: 8 M / 6 F (n=14). Furlong characterized the typical patient as a middle-aged adult male ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)).
- **Race/ethnicity.** NCDB distribution: non-Hispanic White 79%, non-Hispanic Black 8%, Hispanic 7%, other 6% ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)) — this broadly reflects the US population denominator and is not evidence of differential susceptibility. The SEER/ICES analysis found "**no significant survival differences between gender or race across subtypes**" ([PMID 31161653](https://pubmed.ncbi.nlm.nih.gov/31161653/)). **No population with elevated PRMS risk has been identified.**
- **Geographic distribution.** No endemic or regional clustering. Large series from the USA (NCDB, MD Anderson, Cleveland Clinic, MSKCC), UK/Switzerland (Royal Marsden, RNOH, Bern), France, Japan and a 21-centre global consortium all describe the same clinicopathological entity. **No geographic variant distribution exists** (no recurrent variant to distribute).
- **Age distribution.** Strongly right-shifted; see §8.1.

---

## 10. Diagnostics

### 10.1 Biopsy, histopathology and immunohistochemistry — the diagnostic core

Diagnosis is **histological plus immunohistochemical**; there is no blood test, no biomarker and no imaging signature that establishes it.

**Microscopic features:** sheets/loose arrangements of highly pleomorphic polygonal, round, rhabdoid and spindled cells with hyperchromatic irregular nuclei, abundant brightly eosinophilic cytoplasm, bizarre multinucleate giant cells and atypical mitoses. Saoud et al.: "loose arrangements of pleomorphic spindle/epithelioid cells with hyperchromatic nuclei," with "scattered to rare tadpole-shaped cells with densely eosinophilic cytoplasm… present in 13 cases (93%)" and **cross-striations absent** ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)). **WHO requires that no embryonal or alveolar component be identifiable** ([WHO Classification](https://aaot.org.ar/_docs/pdfs/who-classification.pdf)).

**Immunohistochemistry — the decisive test:**

| Marker | Expected result | Quantitative evidence |
|---|---|---|
| **Desmin** (`HGNC:2770`) | Positive, usually strong/diffuse | **36/38 cases** positive ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)); "diffuse desmin expression" ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) |
| **Myoglobin** | Positive | **37/38 cases** ([PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)) |
| **MyoD1** (`HGNC:7611`) | Positive, often focal | "limited myogenin/MyoD1 positivity" ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) |
| **Myogenin** (`HGNC:7612`) | Positive, often focal | focal in the single-cell case ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)) |
| SMA | Positive in a subset | 67% of tested cases ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) |
| S100, cytokeratin, CD34, c-KIT, DOG1, melan-A | Negative | S100 negative ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)); full negative panel in a GI case ([PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)) |

The operational diagnostic rule from the largest clinicopathological series:

> "PRMS, a tumor of predominantly middle-aged adult males in the lower extremity, **can be diagnosed by the morphologic presence of scattered PRMB [pleomorphic rhabdomyoblasts] with immunohistochemical evidence of at least one skeletal muscle-specific marker**."
> — Furlong MA, Mentzel T, Fanburg-Smith JC. *Mod Pathol* 2001;14:595–603. [PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/)

**SNOMED CT:** 404054005 (per MONDO xref). **NCIT:** `NCIT:C4258`.

### 10.2 Imaging

- **MRI:** lobulated mass, intermediate-to-high T2/STIR signal with marked heterogeneity and surrounding oedema; isointense-to-hyperintense on T1 relative to skeletal muscle; marked heterogeneous enhancement; frequently extensively necrotic and vascularized.
- **CT (contrast-enhanced):** isodense-to-hyperdense relative to skeletal muscle.
- **Key limitation:** imaging is a staging and surgical-planning tool, **not** a diagnostic one. These tumours present as "an aggressive soft-tissue mass with nonspecific CT and MRI characteristics," and imaging alone cannot establish a preoperative PRMS diagnosis ([Imaging Features of Primary and Secondary Adult Rhabdomyosarcoma, *AJR* 2012; DOI 10.2214/AJR.11.8213](https://ajronline.org/doi/10.2214/AJR.11.8213); [Multimodality imaging of adult rhabdomyosarcoma, PMC7446015](https://pmc.ncbi.nlm.nih.gov/articles/PMC7446015/)).
- Chest CT for pulmonary metastasis surveillance is the standard STS practice (a trial comparing chest CT vs chest radiography in high-risk truncal/extremity STS, NCT06526897, was **withdrawn**).

### 10.3 Genetic/molecular testing

| Modality | Utility in PRMS |
|---|---|
| **Targeted NGS panel (e.g. MSK-IMPACT)** | **Highest-yield modality.** Saoud et al. explicitly conclude that their findings support "NGS utility in challenging diagnostic cases" ([PMID 38722224](https://pubmed.ncbi.nlm.nih.gov/38722224/)). A TP53/RB1/CDKN2A-altered, RAS-wild-type, BCOR/FGFR4-wild-type profile supports PRMS over ERMS |
| **FISH / fusion testing** | **Essential negative test:** absence of *PAX3::FOXO1* / *PAX7::FOXO1* excludes alveolar RMS. (Note the Kikuchi caveat that pRb loss can make a fusion-positive tumour look pleomorphic — [PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/)) |
| **MDM2/CDK4 FISH or amplification testing** | **Mandatory differential test** — see §10.4 |
| **Chromosomal microarray (CMA)** | Useful to demonstrate the complex, non-near-haploid copy-number profile and to exclude inflammatory rhabdomyoblastic tumour ([PMID 35655404](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/)) |
| **DNA methylation classification** | Emerging and discriminating — a dedicated PRMS methylation class exists and separates PRMS from ARMS, ERMS and *MYOD1*-mutant spindle-cell/sclerosing RMS ([PMID 34782706](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)) |
| **Karyotyping** | Shows a complex karyotype; low specificity on its own |
| **WES / WGS** | Research-grade; demonstrated the chromothripsis/WGD/kataegis phenotype ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). Not a routine clinical test |
| **Germline testing** | Consider in young-onset PRMS or suggestive family history — germline TP53 p.R175H has been documented in a 46-year-old ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)), and germline TP53 occurs in 3.6% of unselected adult sarcoma probands ([PMID 23894400](https://pmc.ncbi.nlm.nih.gov/articles/PMC3718831/)) |
| **Mitochondrial DNA testing, repeat-expansion testing, single-gene testing** | **Not applicable** |

**Omics-based diagnostics:** RNA-seq is useful chiefly for fusion exclusion. Proteomics, metabolomics and liquid biopsy have **no established role in PRMS** and no PRMS-specific datasets were retrieved.

**Laboratory tests and biomarkers:** **There is no serum, urine or circulating biomarker for PRMS.** No entry on the FDA biomarker lists was retrieved for this entity. Laboratory abnormalities are non-specific and site-dependent (e.g. severe anaemia with a bleeding gastric primary, [PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)).

**Functional tests and electrophysiology:** **Not applicable.**

### 10.4 Differential diagnosis (the practical crux)

| Alternative diagnosis | Distinguishing feature |
|---|---|
| **Undifferentiated pleomorphic sarcoma (UPS)** | Desmin-negative, myogenin-negative; no myogenic lineage marker. The distinction rests entirely on IHC, and the boundary is genuinely blurred — PRMS "occupies an uncertain middle ground between rhabdomyosarcoma and undifferentiated pleomorphic sarcoma" ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)) |
| **Dedifferentiated liposarcoma with rhabdomyoblastic differentiation** | **MDM2 and CDK4 amplification** present in both well-differentiated and dedifferentiated components. "If one is confronted with an undifferentiated pleomorphic or spindle cell sarcoma, even with virtually no fat, the finding of MDM2 expression/amplification will indicate dedifferentiated liposarcoma" ([*Virchows Arch* 2005; PMID 16012847](https://pubmed.ncbi.nlm.nih.gov/16012847/); [MDM2 Amplified Sarcomas: A Literature Review, PMC8001728](https://pmc.ncbi.nlm.nih.gov/articles/PMC8001728/)) |
| **Inflammatory rhabdomyoblastic tumour (formerly inflammatory leiomyosarcoma / histiocyte-rich rhabdomyoblastic tumour)** | **Near-haploid genome** with loss of one copy of most autosomes but retained disomy of chromosomes 5, 20, 21, 22 — versus PRMS's complex karyotype "without near-haploidy or pseudohyperdiploidy" ([PMID 35655404](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/)) |
| **Embryonal RMS with anaplasia** | ERMS carries RAS-pathway mutations (52%), BCOR loss (22%), FGFR4 (13%) and chromosome 8 gain (61%) — **all absent in PRMS** ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) |
| **Alveolar RMS** | *PAX3/PAX7::FOXO1* fusion; simple karyotype |
| **GIST (for GI primaries)** | CD34, c-KIT and DOG1 positive; PRMS is negative for all three ([PMID 40259433](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)) |
| **Malignant melanoma / MPNST** | S100 and melan-A positive; PRMS negative |

### 10.5 Screening

**There is no screening test for PRMS, and population screening is not indicated.** No newborn screening, carrier screening or cascade screening applies. The only screening-adjacent scenario is **surveillance of germline-TP53 (Li-Fraumeni) carriers**, which targets the whole LFS tumour spectrum rather than PRMS specifically.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality — with an important caveat about divergent estimates

Reported 5-year OS for PRMS ranges from **26.6% to 68.3%**. This is not contradiction but **selection**: registry analyses of *all* patients give the low figures, whereas cohorts restricted to *resected, localized* disease give the high ones.

| Source | Population | n | Survival |
|---|---|---|---|
| [SEER 1973–2014, PMID 31161653](https://pubmed.ncbi.nlm.nih.gov/31161653/) | All PRMS | — | **5-y OS 26.6%** (vs alveolar 28.9%, embryonal 73.9%) |
| [Beird 2023, PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/) | Molecularly profiled | 25 | **Median OS 2.8 years** |
| [Bompas 2018, PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/) | French national | 258 | **Median OS 33 months**; 5-y OS 42% localized, 13% advanced |
| [Japan registry, DOI 10.1093/jjco/hyad188](https://academic.oup.com/jjco/article/54/4/471/7511989) | All registered | 182 | 2-y OS 66.3%, **5-y OS 54.1%**; localized (n=134) 2-y 91.5%, **5-y 68.3%**; metastatic median **9.4 months** |
| [Reddy 2021 NCDB, PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/) | Stage II/III, **resected** | 243 | **Median OS 60.1 months, 5-y OS 50%** |
| [Noujaim 2015, PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213) | 3 sarcoma centres, median age 71.5 | 45 | Localized **median OS 12.8 months**; metastatic **7.1 months** |
| [Furlong 2001, PMID 11406662](https://pubmed.ncbi.nlm.nih.gov/11406662/) | Consultation series | 38 | "**70% of patients died of disease (mean 20 months, range 1 month–108 months)**" |
| [Saoud 2024, PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/) | MSKCC | 14 | 65% died of disease; median time to death 16 months; OS and PFS significantly worse than ERMS (**p < 0.0005**) |

For the knowledge base, the defensible summary statements are: **population-level 5-year OS ≈ 27%**; **resected localized disease 5-year OS ≈ 50–68%**; **metastatic disease median survival ≈ 7–9 months**.

**Disease-specific mortality** dominates: in Saoud's cohort, 9/14 (65%) deaths were deaths *of disease*.

### 11.2 Morbidity and function

- Limb-salvage surgery in ~73–93% of operated patients, amputation in ~7% ([Japan registry](https://academic.oup.com/jjco/article/54/4/471/7511989); [PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)).
- Treatment-related toxicity is a real contributor: in a documented case, ifosfamide was "discontinued due to toxicity" and doxorubicin discontinued for progression ([Pittacolo 2025](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1511957/full)).
- **No ICF-coded disability data, GBD burden estimate, or validated QoL measurement specific to PRMS was retrieved.**

### 11.3 Complications

Local recurrence (**53.8%**, [PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)); distant metastasis, predominantly pulmonary; tumour-related pain and functional loss; chemotherapy toxicity. A 2026 review reports a metastasis rate exceeding 80% over five years ([PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)) — ⚠ review-level, re-verify.

### 11.4 Prognostic factors

**Clinical (well established):**

| Factor | Effect |
|---|---|
| **Distant metastasis** | Strongest adverse factor: **HR 6.65, p < 0.0001**; median survival 9.4 months ([Japan registry](https://academic.oup.com/jjco/article/54/4/471/7511989)) |
| **Tumour size** | Larger = worse. "Tumor size was negatively correlated with survival months" ([PMID 31161653](https://pubmed.ncbi.nlm.nih.gov/31161653/)). In Beird's cohort, median OS 6.9 y for <5 cm vs 1.67 y for >5 cm (p = 0.067) ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). In Little et al.'s 82 adult locoregional RMS, "the only significant prognostic determinant of OS and DFS was tumor size" ([*Cancer* 2002;95:377–88; PMID 12124838](https://pubmed.ncbi.nlm.nih.gov/12124838/)) |
| **Older age** | Adverse; age ≥70 associated with worse outcome ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)); younger age an independent favourable factor ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) |
| **R0 resection** | Independent favourable factor ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) |
| **Receipt of radiotherapy** | Independent favourable factor; **HR 0.40 (95% CI 0.26–0.62, p < 0.001)**; 5-y OS 59% vs 38% ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)) |

**Molecular / immunological (emerging):**
- **Immune infiltrate (ESTIMATE score):** higher infiltrate → better OS, **p = 0.007** ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). This is currently the most promising prognostic biomarker for PRMS.
- **Dual homozygous TP53 + RB1 loss:** associated with low immune infiltrate (p = 0.048), and therefore indirectly with the worse-prognosis group ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).
- **Tertiary lymphoid structures (CD20⁺)** present in 9/14 (64%) — a biologically meaningful marker in other sarcomas, not yet validated prognostically in PRMS.

⚠ The WHO's own assessment remains the appropriate caution: "reliable prognostic factors have yet to be developed" ([WHO Classification](https://aaot.org.ar/_docs/pdfs/who-classification.pdf)).

---

## 12. Treatment

### 12.1 Treatment strategy and algorithm

The governing principle, stated explicitly in the NCDB analysis:

> "Current national guidelines recommend management similar to that of other high-grade soft tissue sarcomas (STS), which include surgery with perioperative radiation (RT) with or without chemotherapy."
> — Reddy VK et al., *Sarcoma* 2021;2021:9712070. [PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)

PRMS is therefore **treated like high-grade UPS, not like paediatric RMS**. Confirming this in practice, only **12% of P-RMS patients received paediatric-protocol chemotherapy** versus 53% of alveolar and 69% of embryonal RMS patients in the French national cohort ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)).

**Localized disease:** wide surgical excision aiming at R0 margins + perioperative radiotherapy. Surgery was performed in 78% (Japan) to 93% (NCDB resected cohort); radiotherapy in 62% of non-amputees (NCDB) — which the authors characterize as **underutilization**: "Our findings note potential benefits and underutilization of RT, for which further investigation is warranted."

**Advanced/metastatic disease:** anthracycline-based systemic therapy first-line.

### 12.2 Pharmacotherapy

**The central, repeatedly reproduced finding is that perioperative chemotherapy does not demonstrably improve survival in PRMS**, while it does have activity in the advanced setting:

| Evidence | Finding |
|---|---|
| Japan registry, n=182 | "Perioperative chemotherapy showed **no survival benefit (p = 0.72)**" ([DOI 10.1093/jjco/hyad188](https://academic.oup.com/jjco/article/54/4/471/7511989)) |
| French national, n=258 P-RMS | "For nonmetastatic P-RMS, **chemotherapy was not associated with an improved OS** in our study. The data presented do not support the use of pediatric regimen in P-RMS but clearly cannot allow to draw a definitive conclusion." Pediatric-protocol chemo independently improved survival in A-RMS and E-RMS (p = 0.003) but **not** in P-RMS ([PMID 29956493](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)) |
| NCDB, n=243 | Chemotherapy benefit "did not reach statistical significance on multivariate analysis" ([PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)) |
| Noujaim, n=45 | Of 14 given first-line chemo: "one partial remission with vincristine-actinomycin D-cyclophosphamide and six cases with stable disease"; **median PFS 2.3 months** ([PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213)) |

**Advanced-disease activity — the PUSH consortium series (largest to date):**

> "This series of advanced P-RMS treated with systemic agents, the largest available to date, showed meaningful activity of anthracycline- and gemcitabine-based regimens, and anecdotal responses to pazopanib and PD-1 inhibitors."
> — Baldi GG et al., *Eur J Cancer* 2026;238:116666. [PMID 41819027](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/)

| Regimen | n | ORR | Median PFS | Median OS |
|---|---|---|---|---|
| Anthracycline-based | 42 | **50%** | 5.2 mo | 19.1 mo |
| Gemcitabine-based | 15 | **42%** | 3.7 mo | 7.8 mo |
| Pazopanib | 8 | 33% | 2.4 mo | 4.8 mo |
| PD-1 inhibitor | 2 | — (one response lasting **53 months**) | — | — |

(77 patients aged >40 with advanced P-RMS, 21 sarcoma reference centres, 2013–2023.)

**Agents and ontology annotations:**
- Doxorubicin — `CHEBI:28748 (doxorubicin)`, `NCIT:C1326 (Doxorubicin Hydrochloride)`. First-line backbone: "Doxorubicin is commonly used as first-line treatment in adult rhabdomyosarcomas, either as monotherapy or in combination with ifosfamide or vincristine" ([Pittacolo 2025, *Front Oncol*](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1511957/full))
- Ifosfamide — `CHEBI:5864 (ifosfamide)`, `NCIT:C564 (Ifosfamide)`
- Vincristine — `NCIT:C933 (Vincristine)`
- Pembrolizumab — `NCIT:C106432 (Pembrolizumab)`
- Radiation therapy — `NCIT:C15313 (Radiation Therapy)`
- (CHEBI/NCIT identifiers for gemcitabine, pazopanib, dactinomycin, cyclophosphamide, temozolomide and irinotecan were not looked up in this session and are deliberately omitted rather than guessed.)

**Pharmacogenomics.** **No PRMS-specific pharmacogenomic guideline exists.** No PharmGKB or CPIC entry for this disease was retrieved. Standard anthracycline/ifosfamide pharmacogenetic considerations apply as for any adult sarcoma patient.

### 12.3 Advanced therapeutics

- **Targeted therapy.** No approved targeted agent. The driver profile — biallelic *loss* of tumour suppressors with no activating oncogene — is intrinsically hard to drug. Two negative/cautionary signals: (i) **CDK4/6 inhibition is predicted to fail** given pRb loss of function, demonstrated as "insensitivity to a Cdk4/6 inhibitor regardless of whether Rb1 was intact or null" in the RMS mouse model ([PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/)); (ii) pazopanib gave ORR 33% but median PFS of only 2.4 months ([PMID 41819027](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/)). Preclinically, the **SOS1 inhibitor BAY-293** showed low IC50 in the BH1522 PRMS line and "suppressed MYC activity" ([PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)) — hypothesis only.
- **Immunotherapy.** Not standard. "Immunotherapy is not currently considered a standard treatment option for sarcoma" ([Pittacolo 2025](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1511957/full)), and a 2026 review notes no significant documented PRMS response to immunotherapy in contrast to better UPS outcomes ([PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)). **However**, two independent lines of evidence argue the question is open rather than closed: the 53-month PD-1 responder in the PUSH series, and Beird's finding that PRMS immune infiltrate is "among the highest observed in multiple sarcoma types" with TCR clonality comparable to NSCLC and TLS in 64% of samples. The single-cell data nominate specific alternative targets: "targeting **MIF and APP signaling** in pRMS may have therapeutic potential" ([PMID 41373578](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)).
- **Gene therapy, cell therapy (CAR-T), RNA-based therapy.** **None reported for PRMS.** No clinical trial or preclinical programme specific to this entity was retrieved.

### 12.4 Surgical and supportive care

Wide local excision with limb salvage where feasible is the backbone; amputation in ~7%. **No PRMS-specific supportive-care or rehabilitation guideline was retrieved**; standard sarcoma-service supportive care, pain control and post-resection physiotherapy apply.

### 12.5 Experimental treatments and trials

PRMS is systematically under-served by trials — a recurring note in the literature is that pleomorphic RMS is usually excluded from both RMS and STS randomized trials. Trials retrieved from ClinicalTrials.gov that either explicitly list pleomorphic rhabdomyosarcoma or would enrol it as a high-grade STS:

| NCT | Title / regimen | Status | Phase |
|---|---|---|---|
| **NCT02050919** | Sorafenib + epirubicin/ifosfamide, RT and surgery in high-risk stage IIB–IV STS — **explicitly lists pleomorphic rhabdomyosarcoma** | Completed | 2 |
| **NCT01222715** | Vinorelbine + cyclophosphamide ± bevacizumab or temsirolimus in recurrent/refractory RMS (adult and childhood) | Completed | 2 |
| **NCT06074692** (PRIMA) | Camrelizumab + fluzoparib (PARP inhibitor) with concurrent SBRT in metastatic/advanced sarcoma | Recruiting | 2 |
| **NCT06113809** | Palbociclib + pembrolizumab in sarcoma | Recruiting | 1 |
| **NCT06239272** (NRSTS2021) | Risk-adapted maintenance pazopanib, dose-escalated RT, selinexor | Recruiting | 1/2 |
| **NCT07173972** | Dose-escalated hypofractionated definitive proton RT for inoperable STS | Recruiting | 2 |
| **NCT07169344** | Hypofractionated 3-week preoperative proton or X-ray RT for localized STS | Recruiting | 2 |
| **NCT06277154** | MASCT-I + doxorubicin/ifosfamide, first-line advanced STS | Active, not recruiting | 2 |
| **NCT05131386** (SYNERGIAS) | Trabectedin + low-dose RT; one cohort includes small round-cell sarcomas/RMS | — | 2 |

(Retrieved via the [ClinicalTrials.gov v2 API](https://clinicaltrials.gov/api/v2/studies?query.term=%22pleomorphic%20rhabdomyosarcoma%22).)

### 12.6 Treatment outcomes and adverse events

Response rates are given in §12.2. **No FAERS or PRMS-specific adverse-event dataset was retrieved**; toxicity profiles are those of the constituent agents (anthracycline cardiotoxicity, ifosfamide nephro-/neurotoxicity and haemorrhagic cystitis, myelosuppression).

### 12.7 Personalized medicine

Currently aspirational. The actionable molecular findings are: (a) germline TP53 testing in young-onset cases, with downstream implications for radiotherapy use in carriers; (b) immune-infiltrate stratification as a candidate biomarker for immunotherapy selection; (c) NGS to exclude mimics (MDM2-amplified DDLPS, fusion-positive ARMS) and so avoid the wrong treatment paradigm. A 2026 review nominates **KLF4, ULK1, LUM and GPNMB** expression as candidate doxorubicin-resistance markers ([PMID 42783458](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)) — ⚠ unvalidated.

---

## 13. Prevention

This section is short because the evidence is genuinely sparse — a fact worth recording explicitly rather than padding.

- **Primary prevention.** **None exists.** There is no modifiable risk factor, no vaccine, no chemoprevention and no lifestyle intervention established for PRMS. The only theoretically avoidable exposure is **therapeutic ionizing radiation**, relevant principally to germline-TP53 carriers, in whom radiotherapy is generally avoided where clinically possible given a ~8.8% 15-year RT-associated sarcoma risk ([JAMA Oncol 2024, DOI 10.1001/jamaoncol.2024.3683](https://pmc.ncbi.nlm.nih.gov/articles/PMC11393750/)).
- **Secondary prevention / screening.** **No population screening programme exists or is justified** for an ultra-rare tumour with no detectable preclinical phase. The practical secondary-prevention message is clinical rather than programmatic: any **deep, enlarging soft-tissue mass >5 cm in an adult** warrants prompt imaging and biopsy at a sarcoma centre before excision — supported by the consistent finding that tumour size at diagnosis is the dominant modifiable prognostic variable ([PMID 12124838](https://pubmed.ncbi.nlm.nih.gov/12124838/); [PMID 31161653](https://pubmed.ncbi.nlm.nih.gov/31161653/); [PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)).
- **Tertiary prevention.** R0 resection and perioperative radiotherapy to prevent local recurrence (53.8% relapse rate without optimal local control, [PMID 26504053](https://ar.iiarjournals.org/content/35/11/6213); RT HR 0.40, [PMID 33814964](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)); chest imaging surveillance for pulmonary metastasis.
- **Immunization.** **Not applicable** — no infectious aetiology.
- **Genetic screening and counselling.** Not indicated for the general PRMS population. **Indicated selectively** where germline TP53 is suspected (young onset, multiple primaries, suggestive family history), given documented germline TP53 p.R175H in PRMS ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) and a 3.6% germline-TP53 rate among unselected adult sarcoma probands — whose authors conclude: "Germline TP53 mutations are not rare in adult patients with sarcoma, with implications for screening, surveillance, treatment and genetic counselling of carriers and family members" ([PMID 23894400](https://pmc.ncbi.nlm.nih.gov/articles/PMC3718831/)). Prenatal testing and PGD are **not applicable** to the sporadic disease.
- **Public health and environmental interventions.** **Not applicable.**

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and natural occurrence

Rhabdomyosarcoma occurs naturally across many vertebrate species. Per the comparative review by Caserto ([*Vet Pathol* 2013;50(5):806–26; PMID 23439712](https://pubmed.ncbi.nlm.nih.gov/23439712/)), RMS is "a rare malignant neoplasm of humans and animals, typically occurring in young patients," most commonly reported in **dogs** — `NCBITaxon:9615 (Canis lupus familiaris)` — with reports also in cats, horses, cattle, pigs, sheep, budgerigars and sea lions. In cats, RMS has been associated with injection sites. Cardiac embryonal RMS is documented in the domestic shorthair cat.

Human reference: `NCBITaxon:9606 (Homo sapiens)`; principal experimental species `NCBITaxon:10090 (Mus musculus)`.

**Breed.** **No breed predisposition with a VBO identifier was retrieved.** Record as not established.

**Orthologous genes (mouse, NCBI Gene IDs retrieved via E-utilities):** *Trp53* — NCBI Gene **22059**; *Rb1* — NCBI Gene **19645**.

### 14.2 Comparative pathology and veterinary relevance

Caserto's central comparative conclusions ([PMID 23439712](https://pubmed.ncbi.nlm.nih.gov/23439712/)):
- Veterinary RMS classification "relies on outdated histologic-only criteria," derived from a superseded human scheme, "whereas human classification integrates histologic, immunohistochemical, and molecular approaches with established prognostic significance."
- Canine RMS is immunophenotypically concordant with human disease: alveolar and embryonal canine RMS stain with myogenin and MyoD1, and vimentin, desmin, muscle actin and sarcomeric actin are consistently positive.
- The subclass distribution in dogs resembles that in people, which has prompted the argument that dogs with RMS "may represent a yet largely untapped patient population which shares characteristics with the human rhabdomyosarcoma patient population."

**Important caveat for the knowledge base:** I found **no veterinary report that specifically identifies a pleomorphic subtype equivalent in any animal species**. The comparative literature addresses rhabdomyosarcoma as a group. Do not annotate a naturally occurring animal counterpart of PRMS specifically.

**Evolutionary conservation of mechanism** is strongly supported indirectly: Trp53/Rb1 inactivation in mouse myogenic lineages reproduces the pleomorphic phenotype (§15), indicating that the p53–RB axis governing myogenic-lineage sarcomagenesis is conserved between mouse and human.

**Zoonotic potential / cross-species transmission:** **Not applicable** — a non-transmissible somatic neoplasm.

---

## 15. Model Organisms

### 15.1 Genetically engineered mouse models (`NCBITaxon:10090`)

| Model | Genotype / method | Key result | Citation |
|---|---|---|---|
| **K-ras + p53-deficient electroporation model** | Oncogenic K-ras on p53-deficient background, introduced by **in vivo electroporation into skeletal muscle** of adult mice | "Cooperation of oncogenic K-ras and p53 deficiency **resulted in the development of pleomorphic RMS in adult mice**" — tumours developed rapidly in skeletal muscle | Tsumura H et al., *Oncogene* 2006;25:7673–9. [PMID 16785989](https://www.nature.com/articles/1209749); DOI 10.1038/sj.onc.1209749 |
| **AhCre KRasG12V; p53R172H/+** | Cre-LoxP conditional, mutant (not null) p53 | "Mutant p53 can co-operate with activated, mutant KRas to influence tumourigenesis and **metastatic potential**" — mutant-p53 mice developed disease faster and metastasized, unlike p53-null. Reported penetrance 88% at a median of 62 days ⚠ *(penetrance/latency figures from an indexed summary — verify against the primary table)* | Doyle B et al., *J Pathol* 2010;222:129–37. [PMID 20662002](https://pubmed.ncbi.nlm.nih.gov/20662002/); DOI 10.1002/path.2748 |
| **Cell-of-origin series** | Conditional *Ptch1*, *p53* and/or *Rb1* with prenatal vs postnatal myogenic Cre drivers | Satellite cells preferentially give rise to **UPS**; p53 loss in maturing myoblasts gives **ERMS**; **Rb1 loss shifts the phenotype toward UPS**. "Cellular origin and genetic alterations substantially determine sarcoma phenotype" | Rubin BP et al., *Cancer Cell* 2011;19:177–91. [PMID 21316601](https://pubmed.ncbi.nlm.nih.gov/21316601/); DOI 10.1016/j.ccr.2010.12.023 |
| **Myf6Cre; Pax3:Foxo1a; p53; Rb1** | Conditional triple mutant | Latency accelerated **107 → 67 days**; increased anaplasia and pleomorphism; mixed epithelioid/spindle morphology with variable myogenin/desmin. Conclusion: some human PRMS "may in fact be Pax3:Foxo1a-expressing aRMS with Rb1 or pRb loss of function." Also demonstrated **CDK4/6-inhibitor insensitivity regardless of Rb1 genotype** | Kikuchi K et al., *Skelet Muscle* 2013;3:27. [PMID 24274149](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/); DOI 10.1186/2044-5040-3-27 |

**Phenotype recapitulation.** The Tsumura and Doyle models recapitulate the defining human features: adult onset, skeletal-muscle location, pleomorphic rhabdomyoblastic histology, p53 pathway loss, aggressive behaviour and (with mutant p53) metastasis.

**Model limitations — important.** The principal mouse models require **oncogenic K-ras activation**, whereas human PRMS shows **0% RAS-pathway alteration** ([PMID 38722224](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)) and "no RAS family mutations were detected" on WGS ([PMID 37593416](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)). The models therefore reproduce the *phenotype* while diverging on the *genotype*. Secondly, **no mouse model reproduces the human genomic chaos** — chromothripsis in 71%, whole-genome doubling in 79%, ~474 rearrangements per genome. Thirdly, the immune-microenvironment biology (MIF–CD74 suppression, exhausted CD8 T cells, TLS) has not been modelled in any system retrieved.

### 15.2 Patient-derived xenograft / orthotopic models

**PDOX (patient-derived orthotopic xenograft), adult PRMS:** tumour from a 68-year-old man with right-thigh PRMS was surgically orthotopically implanted into the biceps femoris/quadriceps of nude mice. Response testing:

| Arm | Mean tumour volume at day 21 | p |
|---|---|---|
| Control | 640.6 ± 225.5 mm³ | — |
| Cyclophosphamide 140 mg/kg weekly ×3 | 301.1 ± 43.6 mm³ | 0.002 |
| Temozolomide 25 mg/kg daily ×21 | 215.2 ± 40.6 mm³ | 0.0004 |
| **Temozolomide + irinotecan** | **93.6 ± 8.7 mm³** | **<0.0001** |

> "After 3 weeks, treatment of PDOX with TEM combined with IRN was so powerful that it resulted in **tumor regression** and the smallest tumor volume compared to other groups."
> — Igarashi K et al., *Oncotarget* 2017;8(44):75874–80. [PMID 29100276](https://pmc.ncbi.nlm.nih.gov/articles/PMC5652670/); DOI 10.18632/oncotarget.16548

The authors emphasize that the **orthotopic** site matters: the PDOX model of adult RMS behaves malignantly whereas the subcutaneous model does not. A commercial PRMS PDX (SA0639; myoglobin⁺, focal desmin⁺, Ki-67 80%) is also catalogued ([CrownBio](https://www.crownbio.com/model/pdx/sarcoma)).

### 15.3 Cell lines (in vitro models)

| Line | Cellosaurus | Origin | Notes |
|---|---|---|---|
| **HS-RMS-1** | CVCL_A791 | Gluteal muscle, human PRMS | [Cellosaurus](https://api.cellosaurus.org/search/cell-line?q=pleomorphic+rhabdomyosarcoma) |
| **HS-RMS-2** | CVCL_Y582 | Gluteal muscle, human PRMS | ibid. |
| **NCC-pRMS1-C1** | CVCL_B3TM | Right thigh skeletal muscle, Japanese male | Doubling time 61 h; part of the NCC sarcoma panel used for phenotyping and drug screening; possibly finite lifespan ([Cellosaurus CVCL_B3TM](https://www.cellosaurus.org/CVCL_B3TM)) |
| **NCC-pRMS1-X4-C1** | CVCL_B3TN | Same patient, derived from a 4th-generation xenograft in NOD/Shi-scid IL2Rγ^null mice | [Cellosaurus CVCL_B3TN](https://www.cellosaurus.org/CVCL_B3TN) |
| **BH1522** | (accession not retrieved) | Pleural effusion of an adult with lung-metastatic PRMS; primary tumour in the right foot | Desmin⁺, CD68⁺, MyoD1⁺, CK5/6⁻, calretinin⁻, low FOXO1 (fusion-negative type). "The BH1522 cell line proved to be **chemosensitive to conventional chemotherapeutics and the Son of Sevenless 1 homolog (SOS1) inhibitor BAY-293**" ([Stickler S et al., *Sci Rep* 2025;15:2893; PMID 39843506](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)) |

**Note a genuine limitation:** the Stickler study did not perform fresh sequencing of BH1522; its molecular claims corroborate published PRMS tumour data rather than characterizing the line genomically.

### 15.4 Other model systems

**No zebrafish, Drosophila, C. elegans, yeast, organoid or iPSC model of pleomorphic rhabdomyosarcoma was retrieved.** Model-organism database coverage (MGI, RGD, ZFIN, FlyBase, WormBase) was not directly queried in this session; the mouse models above are described in the primary literature rather than as curated MGI allele records.

### 15.5 Research applications and resources

Available models support: (a) cell-of-origin and lineage-determination studies (Rubin/Kikuchi conditional systems); (b) p53 mutant-vs-null biology and metastasis (Doyle); (c) drug screening in orthotopically faithful settings (Igarashi PDOX; NCC and BH1522 lines). They do **not** currently support study of genomic-instability mechanisms, the immune microenvironment, or the human TP53/RB1-loss-without-RAS genotype.

**Resources:** [Cellosaurus](https://www.cellosaurus.org/) (cell lines above), [ClinicalTrials.gov](https://clinicaltrials.gov/) (trials in §12.5), [CrownBio PDX catalogue](https://www.crownbio.com/model/pdx/sarcoma).

---

## Consolidated ontology annotations for knowledge-base ingestion

**Disease:** `MONDO:0017386 (Pleomorphic rhabdomyosarcoma)` · `NCIT:C4258 (Pleomorphic Rhabdomyosarcoma)` · `NCIT:C27369 (Adult Pleomorphic Rhabdomyosarcoma)` · `NCIT:C7959 (Childhood Pleomorphic Rhabdomyosarcoma)` · parent `NCIT:C3359 (Rhabdomyosarcoma)`

**Phenotypes (HP):** `HP:0002859 (Rhabdomyosarcoma)` · `HP:0030448 (Soft tissue sarcoma)` · `HP:0031459 (Soft tissue neoplasm)` · `HP:0100242 (Sarcoma)` · `HP:0009763 (Limb pain)` · `HP:0012514 (Lower limb pain)` · `HP:0012513 (Upper limb pain)` · `HP:6000840 (Localized soft-tissue swelling on extremity)` · `HP:0001824 (Weight loss)`

**Genes (HGNC):** `HGNC:11998 (TP53)` · `HGNC:9884 (RB1)` · `HGNC:1787 (CDKN2A)` · `HGNC:18040 (ARID1B)` · `HGNC:886 (ATRX)` · `HGNC:7765 (NF1)` · `HGNC:7611 (MYOD1)` · `HGNC:7612 (MYOG)` · `HGNC:2770 (DES)`

**Biological processes (GO):** `GO:0035914 (skeletal muscle cell differentiation)` · `GO:2001015 (negative regulation of skeletal muscle cell differentiation)` · `GO:0014816 (skeletal muscle satellite cell differentiation)` · `GO:0072331 (signal transduction by p53 class mediator)` · `GO:1901797 (negative regulation of signal transduction by p53 class mediator)`

**Cell types (CL):** `CL:0000594 (skeletal muscle satellite cell)` · `CL:0008011 (skeletal muscle satellite stem cell)` · `CL:0000056 (myoblast)` · `CL:0000235 (macrophage)` · `CL:0000625 (CD8-positive, alpha-beta T cell)`

**Anatomy (UBERON):** `UBERON:0001134 (skeletal muscle tissue)` · `UBERON:0008784 (lower limb segment)` · `UBERON:0000376 (hindlimb stylopod)` · `UBERON:0002048 (lung)`

**Chemicals (CHEBI):** `CHEBI:28748 (doxorubicin)` · `CHEBI:5864 (ifosfamide)`

**Interventions (NCIT):** `NCIT:C1326 (Doxorubicin Hydrochloride)` · `NCIT:C564 (Ifosfamide)` · `NCIT:C933 (Vincristine)` · `NCIT:C106432 (Pembrolizumab)` · `NCIT:C15313 (Radiation Therapy)`

**Taxa (NCBITaxon):** `NCBITaxon:9606 (Homo sapiens)` · `NCBITaxon:10090 (Mus musculus)` · `NCBITaxon:9615 (Canis lupus familiaris)`

---

## Explicit evidence gaps

The following were searched for and **not found**; they should be recorded as absent rather than left ambiguous: protective genetic or environmental factors; gene–environment interaction studies; PRMS proteomic, metabolomic, lipidomic or spatial-transcriptomic datasets; functional genomics (CRISPR/RNAi) screens; PRMS-specific QoL instruments or EQ-5D/SF-36/PROMIS data; PRMS-specific adverse-event or FAERS data; PRMS-specific pharmacogenomic guidance; validated serum or circulating biomarkers; a confirmed PRMS-specific population incidence rate; an OMIM entry; histone/chromatin-accessibility data; a naturally occurring pleomorphic-subtype counterpart in any animal species; and non-mammalian or organoid/iPSC models.

Two items warrant re-verification before ingestion: the **ICD-11 code** (2B55 & XH5SX9, from an indexed summary only) and the **4.3 per million incidence figure** (which may refer to RMS overall in older adults rather than the pleomorphic subtype).

---

## Sources

- [Beird HC et al. Complete loss of TP53 and RB1 is associated with complex genome and low immune infiltrate in pleomorphic rhabdomyosarcoma. HGG Adv 2023 (PMID 37593416)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428123/)
- [Saoud C et al. Genomic profiling of pleomorphic rhabdomyosarcoma... Genes Chromosomes Cancer 2024 (PMID 38722224)](https://pubmed.ncbi.nlm.nih.gov/38722224/) · [full text PMC11664927](https://pmc.ncbi.nlm.nih.gov/articles/PMC11664927/)
- [Furlong MA et al. Pleomorphic rhabdomyosarcoma in adults: 38 cases. Mod Pathol 2001 (PMID 11406662)](https://pubmed.ncbi.nlm.nih.gov/11406662/)
- [Clay MR et al. Methylation profiling reveals novel molecular classes of rhabdomyosarcoma. Sci Rep 2021 (PMID 34782706)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592993/)
- [Kopantseva EE et al. Single-Cell Sequencing Reveals Novel Tumor Populations... Int J Mol Sci 2025 (PMID 41373578)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12692514/)
- [Kopantseva EE et al. Pleomorphism in Soft Tissue Sarcomas. Med Sci (Basel) 2026 (PMID 42783458)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13609418)
- [Stickler S et al. Characterization of a pleomorphic rhabdomyosarcoma cell line. Sci Rep 2025 (PMID 39843506)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754616/)
- [Prognostic factors and treatment outcomes in pleomorphic rhabdomyosarcoma: population-based cohort. Jpn J Clin Oncol 2024](https://academic.oup.com/jjco/article/54/4/471/7511989)
- [Amer KM et al. Epidemiology, Incidence, and Survival of Rhabdomyosarcoma Subtypes: SEER and ICES. J Orthop Res 2019 (PMID 31161653)](https://pubmed.ncbi.nlm.nih.gov/31161653/)
- [Reddy VK et al. Adult Pleomorphic Rhabdomyosarcomas: NCDB. Sarcoma 2021 (PMID 33814964)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7987456/)
- [Bompas E et al. Outcome of 449 adult patients with rhabdomyosarcoma. Cancer Med 2018 (PMID 29956493)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6089183/)
- [Noujaim J et al. Adult Pleomorphic Rhabdomyosarcoma: A Multicentre Retrospective Study. Anticancer Res 2015 (PMID 26504053)](https://ar.iiarjournals.org/content/35/11/6213)
- [Baldi GG et al. Pleomorphic rhabdomyosarcoma, advanced disease (PUSH consortium). Eur J Cancer 2026 (PMID 41819027)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13555610/)
- [Little DJ et al. Adult rhabdomyosarcoma: outcome following multimodality treatment. Cancer 2002 (PMID 12124838)](https://pubmed.ncbi.nlm.nih.gov/12124838/)
- [Mitchell G et al. High Frequency of Germline TP53 Mutations in a Prospective Adult-Onset Sarcoma Cohort. PLoS One 2013 (PMID 23894400)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3718831/)
- [Tsumura H et al. Cooperation of oncogenic K-ras and p53 deficiency in pleomorphic rhabdomyosarcoma. Oncogene 2006 (PMID 16785989)](https://www.nature.com/articles/1209749)
- [Doyle B et al. p53 mutation and loss in a novel mouse model of pleomorphic rhabdomyosarcoma. J Pathol 2010 (PMID 20662002)](https://pubmed.ncbi.nlm.nih.gov/20662002/)
- [Rubin BP et al. Unanticipated relationship between UPS and embryonal rhabdomyosarcoma. Cancer Cell 2011 (PMID 21316601)](https://pubmed.ncbi.nlm.nih.gov/21316601/)
- [Kikuchi K et al. Rb1 loss modifies but does not initiate alveolar rhabdomyosarcoma. Skelet Muscle 2013 (PMID 24274149)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177545/)
- [Igarashi K et al. Temozolomide + irinotecan in an adult PRMS PDOX model. Oncotarget 2017 (PMID 29100276)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5652670/)
- [Caserto BG. A comparative review of canine and human rhabdomyosarcoma. Vet Pathol 2013 (PMID 23439712)](https://pubmed.ncbi.nlm.nih.gov/23439712/)
- [Sukhanova M et al. Inflammatory leiomyosarcoma/rhabdomyoblastic tumor. Genes Chromosomes Cancer 2022 (PMID 35655404)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9545443/)
- [Dedifferentiated liposarcoma with rhabdomyoblastic differentiation. Virchows Arch 2005 (PMID 16012847)](https://pubmed.ncbi.nlm.nih.gov/16012847/) · [MDM2 Amplified Sarcomas: A Literature Review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8001728/)
- [Aminparast Z et al. Pleomorphic rhabdomyosarcoma in adults: a case report. J Med Case Rep 2025 (PMID 40259433)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12012931/)
- [Pittacolo M et al. Esophageal pleomorphic rhabdomyosarcoma. Front Oncol 2025](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2025.1511957/full)
- [Imaging Features of Primary and Secondary Adult Rhabdomyosarcoma. AJR 2012](https://ajronline.org/doi/10.2214/AJR.11.8213) · [Multimodality imaging of adult rhabdomyosarcoma](https://pmc.ncbi.nlm.nih.gov/articles/PMC7446015/)
- [Radiation-Associated Secondary Cancer in Breast Cancer Patients With Germline TP53. JAMA Oncol 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11393750/)
- [American Cancer Society — Causes, Risk Factors, and Prevention of Rhabdomyosarcoma](https://www.cancer.org/cancer/types/rhabdomyosarcoma/causes-risks-prevention.html)
- [WHO Classification of Tumours (indexed PDF)](https://aaot.org.ar/_docs/pdfs/who-classification.pdf) · [Pathology Outlines — Pleomorphic rhabdomyosarcoma (HTTP 429; indexed summary only)](https://www.pathologyoutlines.com/topic/softtissuepleomorphicrhabdo.html)
- Ontology/terminology services: [EBI OLS4 (MONDO, UBERON, CL, GO, CHEBI, NCBITaxon)](https://www.ebi.ac.uk/ols4/) · [NCI EVS REST (NCIT)](https://api-evsrest.nci.nih.gov/) · [HPO API](https://ontology.jax.org/) · [HGNC REST](https://rest.genenames.org/) · [Cellosaurus API](https://api.cellosaurus.org/) · [ClinicalTrials.gov API v2](https://clinicaltrials.gov/api/v2/studies) · [NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 56 |
| Resolved | 56 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 65 |
| Quoted claims found in source | 30 |
| Quoted claims **not** found in source | 35 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 56 |
| On topic | 32 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42783458` *(abstract only)*: "can arise secondary to radiation therapy"
  - Text part not found as substring: 'can arise secondary to radiation therapy' (note: only abstract available for PMID:42783458, full text may contain this excerpt)
- `PMC:PMC13609418` *(abstract only)*: "can arise secondary to radiation therapy"
  - Text part not found as substring: 'can arise secondary to radiation therapy' (note: only abstract available for PMID:42783458, full text may contain this excerpt)
- `PMID:37593416` *(abstract only)*: "OS was better in patients with higher ESTIMATE scores (p = 0.007)"
  - closest text in source: "Survival outcomes remain poor for patients with PRMS, and little is known about the molecular drivers of this disease"
- `PMC:PMC10428123` *(abstract only)*: "OS was better in patients with higher ESTIMATE scores (p = 0.007)"
  - closest text in source: "Survival outcomes remain poor for patients with PRMS, and little is known about the molecular drivers of this disease"
- `PMID:37593416` *(abstract only)*: "resided in frequently deleted regions (17p and 13q respectively)"
  - Text part not found as substring: 'resided in frequently deleted regions (17p and 13q respectively)' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMC:PMC10428123` *(abstract only)*: "resided in frequently deleted regions (17p and 13q respectively)"
  - Text part not found as substring: 'resided in frequently deleted regions (17p and 13q respectively)' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMID:37593416` *(abstract only)*: "**PRMS methylomes were more highly related to those of normal skeletal muscle than to those of ARMS and ERMS**"
  - closest text in source: "In terms of gene expression and methylation, PRMS clustered more closely with other complex karyotype sarcomas than with pediatric alveolar and embryonal rhabdomyosarcoma"
- `PMC:PMC10428123` *(abstract only)*: "**PRMS methylomes were more highly related to those of normal skeletal muscle than to those of ARMS and ERMS**"
  - closest text in source: "In terms of gene expression and methylation, PRMS clustered more closely with other complex karyotype sarcomas than with pediatric alveolar and embryonal rhabdomyosarcoma"
- `PMID:21316601` *(abstract only)*: "Rb1 loss alters tumor characteristics to resemble undifferentiated pleomorphic sarcoma phenotype"
  - closest text in source: "Using Ptch1, p53 and/or Rb1 conditional mouse models and controlling prenatal or postnatal myogenic cell of origin, we demonstrate that eRMS and undifferentiated pleomorphic sarcoma (UPS) lie in a continuum, with satellite cells predisposed to giving rise to UPS"
- `PMID:38722224` *(abstract only)*: "diffuse desmin expression, limited myogenin/MyoD1 positivity"
  - Text part not found as substring: 'diffuse desmin expression, limited myogenin/MyoD1 positivity' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMC:PMC11664927` *(abstract only)*: "diffuse desmin expression, limited myogenin/MyoD1 positivity"
  - Text part not found as substring: 'diffuse desmin expression, limited myogenin/MyoD1 positivity' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMID:37593416` *(abstract only)*: "Samples with low immune infiltrate levels were more likely to have homozygous alterations in **both** TP53 and RB1 than those with high immune infiltrate levels (Fisher's exact test, p = 0.048)"
  - closest text in source: "Immune infiltrate levels in PRMS were among the highest observed in multiple sarcoma types and contrasted with low levels in other rhabdomyosarcoma subtypes"
- `PMC:PMC10428123` *(abstract only)*: "Samples with low immune infiltrate levels were more likely to have homozygous alterations in **both** TP53 and RB1 than those with high immune infiltrate levels (Fisher's exact test, p = 0.048)"
  - closest text in source: "Immune infiltrate levels in PRMS were among the highest observed in multiple sarcoma types and contrasted with low levels in other rhabdomyosarcoma subtypes"
- `PMID:37593416` *(abstract only)*: "cytokine-cytokine signaling, antigen presentation, JAK-STAT, and TCR pathways"
  - Text part not found as substring: 'cytokine-cytokine signaling, antigen presentation, JAK-STAT, and TCR pathways' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMC:PMC10428123` *(abstract only)*: "cytokine-cytokine signaling, antigen presentation, JAK-STAT, and TCR pathways"
  - Text part not found as substring: 'cytokine-cytokine signaling, antigen presentation, JAK-STAT, and TCR pathways' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMID:42783458` *(abstract only)*: "strong expression of lipid transporter Lamp1 and adipogenic genes"
  - Text part not found as substring: 'strong expression of lipid transporter Lamp1 and adipogenic genes' (note: only abstract available for PMID:42783458, full text may contain this excerpt)
- `PMID:37593416` *(abstract only)*: "the majority of primary sites in the extremity (12/23, 52%)"
  - Text part not found as substring: 'the majority of primary sites in the extremity (12/23, 52%)' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMC:PMC10428123` *(abstract only)*: "the majority of primary sites in the extremity (12/23, 52%)"
  - Text part not found as substring: 'the majority of primary sites in the extremity (12/23, 52%)' (note: only abstract available for PMID:37593416, full text may contain this excerpt)
- `PMID:21316601` *(abstract only)*: "p53 loss in maturing myoblasts produces embryonal rhabdomyosarcoma"
  - closest text in source: "Conversely, p53 loss in maturing myoblasts gives rise to eRMS, which have the highest myodifferentiation potential"
- `PMID:40259433` *(abstract only)*: "Its incidence is **4.3 per million in older adults**, where soft tissue sarcomas make up less than 1% of all cancers"
  - closest text in source: "BACKGROUND: Rhabdomyosarcoma is a rare type of soft-tissue sarcoma that is more frequently observed in children and is less common in adults"
- `PMC:PMC12012931` *(abstract only)*: "Its incidence is **4.3 per million in older adults**, where soft tissue sarcomas make up less than 1% of all cancers"
  - closest text in source: "BACKGROUND: Rhabdomyosarcoma is a rare type of soft-tissue sarcoma that is more frequently observed in children and is less common in adults"
- `PMID:31161653` *(abstract only)*: "**no significant survival differences between gender or race across subtypes**"
  - closest text in source: "No significant differences in the survival were found between gender or race between all of the subtypes (p > 0.05)"
- `PMID:38722224` *(abstract only)*: "diffuse desmin expression"
  - Text part not found as substring: 'diffuse desmin expression' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMC:PMC11664927` *(abstract only)*: "diffuse desmin expression"
  - Text part not found as substring: 'diffuse desmin expression' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMID:38722224` *(abstract only)*: "limited myogenin/MyoD1 positivity"
  - Text part not found as substring: 'limited myogenin/MyoD1 positivity' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMC:PMC11664927` *(abstract only)*: "limited myogenin/MyoD1 positivity"
  - Text part not found as substring: 'limited myogenin/MyoD1 positivity' (note: only abstract available for PMID:38722224, full text may contain this excerpt)
- `PMID:38722224` *(abstract only)*: "NGS utility in challenging diagnostic cases"
  - closest text in source: "Thus, NGS assays may be applied in select challenging cases toward a refined classification"
- `PMID:16012847` *(abstract only)*: "If one is confronted with an undifferentiated pleomorphic or spindle cell sarcoma, even with virtually no fat, the finding of MDM2 expression/amplification will indicate dedifferentiated liposarcoma"
  - closest text in source: "By real-time PCR, amplification of mdm2 and cdk4 was confirmed in both well-differentiated and dedifferentiated areas with rhabdomyoblasts of all cases"
- `PMC:PMC8001728` *(abstract only)*: "If one is confronted with an undifferentiated pleomorphic or spindle cell sarcoma, even with virtually no fat, the finding of MDM2 expression/amplification will indicate dedifferentiated liposarcoma"
  - closest text in source: "The sarcomas in which MDM2 amplification is a hallmark are well-differentiated liposarcoma/atypical lipomatous tumor, dedifferentiated liposarcoma, intimal sarcoma, and low-grade osteosarcoma"
- `PMID:35655404` *(abstract only)*: "without near-haploidy or pseudohyperdiploidy"
  - Text part not found as substring: 'without near-haploidy or pseudohyperdiploidy' (note: only abstract available for PMID:35655404, full text may contain this excerpt)
- `PMC:PMC9545443` *(abstract only)*: "without near-haploidy or pseudohyperdiploidy"
  - Text part not found as substring: 'without near-haploidy or pseudohyperdiploidy' (note: only abstract available for PMID:35655404, full text may contain this excerpt)
- `PMID:12124838` *(abstract only)*: "the only significant prognostic determinant of OS and DFS was tumor size"
  - closest text in source: "The major determinant of metastatic control and survival was primary tumor size (< or = 5 vs"
- `DOI:10.1093/jjco/hyad188` *(abstract only)*: "Perioperative chemotherapy showed **no survival benefit (p = 0.72)**"
  - closest text in source: "Through data from localized and locally curative cases extracted and adjusted by propensity score matching, we found that perioperative chemotherapy did not improve disease-specific overall survival, distant metastasis-free survival or local recurrence-free survival"
- `DOI:10.3389/fonc.2025.1511957` *(abstract only)*: "Doxorubicin is commonly used as first-line treatment in adult rhabdomyosarcomas, either as monotherapy or in combination with ifosfamide or vincristine"
  - closest text in source: "Subsequently, a subcutaneous metastatic lesion on his right shoulder was treated with a combination of radiotherapy and surgical excision"
- `DOI:10.3389/fonc.2025.1511957` *(abstract only)*: "Immunotherapy is not currently considered a standard treatment option for sarcoma"
  - closest text in source: "Due to its rarity, there is limited information on the epidemiology and diagnosis of this disease, and no standardized treatment protocols have been established"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.2214/AJR.11.8213`: "vascularized, extensively necrotic masses"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 53 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 38 |
| Terms named correctly | 37 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0017386` (6 mentions) - the report calls it "if available", "Pleomorphic rhabdomyosarcoma"; MONDO calls it **pleomorphic rhabdomyosarcoma**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0017386` - called "if available", "Pleomorphic rhabdomyosarcoma"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:293199` (1 mention), reported as "Orphanet"
- `DOID:3250` (1 mention), reported as "Disease Ontology"
