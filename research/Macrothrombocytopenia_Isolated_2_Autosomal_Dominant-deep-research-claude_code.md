---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T17:45:21.360747'
end_time: '2026-12-02T18:03:18.042221'
duration_seconds: 1076.68
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Macrothrombocytopenia, Isolated, 2, Autosomal Dominant
  mondo_id: MONDO:0030827
  category: Mendelian
  causal_genes: TUBA8
  omim_id: OMIM:619840
  synonyms: MACTHC2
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
  web_search_requests: 7
  num_turns: 36
  total_cost_usd: 2.8772975749999996
  session_id: 4e5a6d28-ebfb-4e89-8998-7b27e8842337
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 223
  retrieval_calls: 221
  assistant_text_blocks: 3
citation_count: 16
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 13
  on_topic: 9
  off_topic: 1
  off_topic_references:
  - PMID:38834242
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 89
  verified: 73
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 5
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0015372
    reported_labels:
    - 720521008, at parent level
    ontology_label: autosomal dominant macrothrombocytopenia
  - term_id: DOID:0060995
    reported_labels:
    - DOID
    ontology_label: autosomal dominant isolated macrothrombocytopenia 2
  - term_id: UBERON:0000995
    reported_labels:
    - uterus
    - 'Secondary, only when bleeding occurs: **uterus'
    ontology_label: uterus
  labels_variant: 3
  unresolvable_prefixes:
  - EXT_ID
  - GARD
  - MGI
  - RGD
  - SGD
  service_unreachable: 10
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Macrothrombocytopenia, Isolated, 2, Autosomal Dominant
- **MONDO ID:** MONDO:0030827 (if available)
- **Causal gene(s):** TUBA8
- **OMIM:** OMIM:619840
- **Synonyms:** MACTHC2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Macrothrombocytopenia, Isolated, 2, Autosomal Dominant** covering all of the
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

Most sources are in. Running a final round now: gnomAD frequencies for the six TUBA8 variants, how the Tuba8 knockout mouse was built, and the source for TUBA8's share of platelet α-tubulin.

# Macrothrombocytopenia, Isolated, 2, Autosomal Dominant (MACTHC2; TUBA8): Disease Characteristics Report

**Scope.** This report covers **MONDO:0030827 / OMIM:619840**, the autosomal dominant isolated macrothrombocytopenia caused by heterozygous variants in **TUBA8** (tubulin alpha‑8; HGNC:12410; chromosome 22q11.21). It is a different disease from MACTHC1 (OMIM:613112 / MONDO:0800047), which is caused by TUBB1. It is also different from the recessive brain phenotype that has been linked to TUBA8 (polymicrogyria with optic nerve hypoplasia, MONDO:0013172). That brain phenotype is covered here only for comparison.

**Limits on what could be retrieved.**
- The founding paper is Kimmerlin et al., *J Thromb Haemost* 2022, PMID 34704371. Only its abstract was available; the full text was paywalled or blocked (HAL, journal site). Per‑patient platelet counts, MPV values and cDNA (c.) nomenclature from that paper therefore **could not be retrieved**. Details of the six index carriers come from the abstract, from Genomics England PanelApp reviewer summaries, from UniProt, and from a 2024 open‑access review (Liu & Welburn, PMID 38835242) that restates the findings.
- OMIM pages were blocked (HTTP 403). The OMIM definition was obtained through NCBI MedGen.
- Evidence types are tagged as follows: **[H]** human clinical, **[IV]** in vitro, **[M]** mouse, **[C]** computational/database, **[Inf]** my own inference, not stated in a retrieved source.

---

## 1. Disease Information

**Overview.** MACTHC2 is an autosomal dominant inherited platelet disorder. It has low platelet counts and large, irregularly shaped platelets, and no features outside the blood. The OMIM definition (via MedGen) is: *"Autosomal dominant isolated macrothrombocytopenia-2 (MACTHC2) is characterized by the finding of low platelet numbers and abnormally large platelets with irregular shapes."* MedGen adds, paraphrasing OMIM, that affected individuals do not have increased bleeding and that the macrothrombocytopenia is usually an incidental laboratory finding, citing Kimmerlin et al. 2022 ([MedGen C5676968](https://www.ncbi.nlm.nih.gov/medgen/C5676968)) **[C]**. UniProt also summarises it as a congenital disorder with larger, fewer circulating platelets in which carriers are "usually asymptomatic" and lack increased bleeding ([UniProt Q9NY65](https://rest.uniprot.org/uniprotkb/Q9NY65.txt)).

**The discovery paper.** Kimmerlin et al. (PMID 34704371; DOI 10.1111/jth.15573) defined the disease:
- *"We used high throughput sequencing to screen a cohort of 448 French blood donors with mild thrombocytopenia"*
- *"We identified six distinct novel mutations in TUBA8, which encodes the most-divergent α-tubulin,"* *"as the causative determinant of macrothrombocytopenia and platelet marginal band defects."*

(Abstract via [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:34704371%20AND%20SRC:MED&resultType=core&format=json).)

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0030827, "macrothrombocytopenia, isolated, 2, autosomal dominant"; parents MONDO:0015372 (autosomal dominant macrothrombocytopenia) and MONDO:0031447 (macrothrombocytopenia, isolated) | [Monarch](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0030827); [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0030827) |
| OMIM | 619840 (phenotype); 605742 (TUBA8 gene) | MedGen; UniProt |
| MedGen / UMLS | MedGen UID 1802965; CUI C5676968 | MedGen |
| DOID | DOID:0060995 | Monarch/OLS xrefs |
| GARD | GARD:0025645 | Monarch/OLS xrefs |
| Orphanet | No entry specific to MACTHC2. It falls under **ORPHA:140957, "Autosomal dominant macrothrombocytopenia"** (the UniProt disease cross-reference; GenCC Orphanet "Supportive" submission; MONDO:0015372 xref) | UniProt; [GenCC](https://thegencc.org/genes/HGNC:12410) |
| SNOMED CT | 720521008, at parent level (MONDO:0015372) | Monarch |
| ICD‑10 / ICD‑11 | Not retrieved. MONDO lists no ICD xref | — |
| MeSH | No disease‑specific descriptor. The index paper is indexed under "Thrombocytopenia/genetics" and "Tubulin/genetics" | Europe PMC |

**Synonyms.** MACTHC2; "Macrothrombocytopenia, isolated, 2, autosomal dominant"; TUBA8‑related macrothrombocytopenia (descriptive). Gene aliases: TUBAL2, "tubulin alpha chain‑like 2" ([UniProt](https://rest.uniprot.org/uniprotkb/Q9NY65.txt); [Alliance](https://www.alliancegenome.org/api/gene/HGNC:12410)).

**Where the information comes from.** All information is at the level of aggregated disease resources (OMIM, MONDO, HPO, PanelApp, GenCC) and individual published carriers. The published carriers are:
- six blood donors (PMID 34704371);
- one pediatric case report (PMID 42974054).

No EHR‑based or registry cohorts were found.

**Curation status of the gene–disease link**
- **Genomics England PanelApp:** Amber (moderate evidence) on both the "Bleeding and platelet disorders" and "Cytopenia – NOT Fanconi anaemia" panels. A 2026 regional haemostasis MDT review said: *"insufficient evidence of Mendelian inheritance"* ([PanelApp 545](https://panelapp.genomicsengland.co.uk/panels/545/gene/TUBA8/); [PanelApp 519](https://panelapp.genomicsengland.co.uk/panels/519/gene/TUBA8)).
- **GenCC:** "Moderate" (autosomal dominant), submitted by PanelApp Australia; Orphanet "Supportive" for ORPHA:140957 ([GenCC](https://thegencc.org/genes/HGNC:12410)).
- **ClinGen:** no gene–disease validity curation for MACTHC2 was found ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12410)).

---

## 2. Etiology

**Primary cause.** Heterozygous germline missense variants in *TUBA8* **[H]**, functionally supported in vitro **[IV]** (PMID 34704371). Per the abstract: *"Functionally, all TUBA8 mutations were found to fully or partially inhibit the incorporation of the mutated α8-tubulin"* into the microtubule network.

**Genetic risk factors**
- **Causal variants.** Six missense variants: p.Cys20Tyr, p.Ile68Leu, p.Arg214Cys, p.Arg243Cys, p.Glu290Lys and p.Arg320Trp (UniProt; Liu & Welburn 2024, PMID 38835242). See Section 4.
- **A possible truncating allele.** A heterozygous frameshift, NM_018943.3:c.749_750dupTG p.(Asp251TrpfsTer42), was found in a 12‑year‑old with macrothrombocytopenia. It is classified as a VUS (PMID 42974054) **[H]**.
- **Population‑level evidence.** In the UK Biobank exome study (Backman et al., *Nature* 2021, PMID 34662886), one TUBA8 variant was associated with platelet indices. PanelApp reviewers describe this as increased platelet distribution width, and in one review also increased MPV, with no association with platelet count. One reviewer notes the variant was carried by 22 individuals ([PanelApp 545](https://panelapp.genomicsengland.co.uk/panels/545/gene/TUBA8/)) **[H/C]**. The reviewers' summaries differ slightly.
- **Modifier genes.** None reported.
- **Family history.** No segregation studies have been published. PanelApp notes the six index donors were unrelated, with no family testing ([PanelApp 545](https://panelapp.genomicsengland.co.uk/panels/545/gene/TUBA8/)).

**Environmental risk factors.** None known for this genetic condition. Acquired causes of macrothrombocytopenia (e.g., sepsis, immune thrombocytopenia) are differential diagnoses, not risk factors (Collins et al., *Br J Haematol* 2021;195:25‑45, DOI 10.1111/bjh.17409) **[H review]**.

**Protective factors and gene–environment interactions.** None reported. No CTD or GxE data were found.

---

## 3. Phenotypes

The phenotype data are sparse:
- six blood donors ascertained for mild thrombocytopenia;
- one pediatric case report.

Frequencies below are from these seven people and are **biased by ascertainment**. The OMIM/HPO annotation lists only one phenotype, HP:0040185, with no frequency or onset ([JAX HPO API](https://ontology.jax.org/api/network/annotation/OMIM:619840)).

| Phenotype | Type | Suggested HPO term | Frequency / characteristics | Evidence |
|---|---|---|---|---|
| Macrothrombocytopenia | Lab / hematologic sign | **HP:0040185** Macrothrombocytopenia | Defining feature. 6/6 index donors plus 1 case. Lifelong, presumed stable | OMIM via HPO; PMID 34704371 [H] |
| Mild thrombocytopenia | Lab | **HP:0001873** Thrombocytopenia (+ **HP:0012825** Mild) | Inclusion criterion of the donor cohort; exact counts not retrieved. Case report: 50–101 ×10⁹/L | PMID 34704371; PMID 42974054 [H] |
| Increased MPV | Lab | **HP:0011877** Increased mean platelet volume | Case: MPV 12.9 fL (reference 7.0–11 fL). UK Biobank variant associated with increased MPV/PDW | PMID 42974054; PanelApp summary of PMID 34662886 [H] |
| Giant platelets on smear | Lab | **HP:0001902** Giant platelets | Case report: repeated smears showed giant platelets | PMID 42974054 [H] |
| Round/abnormal platelet shape; marginal band disorganisation | Lab (morphology) | **HP:0012524** Abnormal platelet shape; **HP:0011875** Abnormal platelet morphology | Platelets of 3 of 6 donors studied. Liu & Welburn summary: *"The marginal band microtubules of these patients' platelets were scattered at the cell periphery, which caused platelets to adopt a round shape."* | PMID 38835242 (summarising PMID 34704371); PanelApp [H] |
| Menorrhagia | Symptom | **HP:0000132** Menorrhagia | 1/6 donors | PanelApp summary of PMID 34704371 [H] |
| Epistaxis | Symptom | **HP:0000421** Epistaxis | 1 case (recurrent for about 3 years); no petechiae/purpura | PMID 42974054 [H] |
| Increased bone‑marrow megakaryocytes | Lab / pathology | **HP:0005513** Increased megakaryocyte count | 1 case (marrow aspirate and biopsy) | PMID 42974054 [H] |
| Markedly raised IgE; eczema | Lab / sign | **HP:0003212** Increased circulating IgE concentration; **HP:0000964** Eczematoid dermatitis | 1 case (IgE 9,300 IU/mL). The authors state *"the available data do not establish a causal relationship between the variant and the elevated IgE level"* | PMID 42974054 [H]; **not established as part of MACTHC2** |
| No increased bleeding (most carriers) | Clinical course | — | Most carriers asymptomatic | OMIM (via MedGen); UniProt; PanelApp |

**Onset, severity and progression.** No age of onset has been documented.
- **Onset:** a constitutional germline disorder is presumably present from birth (suggest **HP:0003577** Congenital onset **[Inf]**). Detection is incidental: the donors were adults and the case was a 12‑year‑old.
- **Severity:** mild (thrombocytopenia mild to moderate).
- **Progression:** no evidence of progression, marrow failure or leukaemia predisposition in the published reports. No longitudinal data exist.

**Quality of life.** No QoL studies (EQ‑5D, SF‑36, PROMIS) were found. Because most carriers are asymptomatic, the impact is presumably minimal **[Inf]**. Possible harms include unnecessary investigation, or misdiagnosis as immune thrombocytopenia with empiric treatment, as happened in PMID 42974054.

---

## 4. Genetic / Molecular Information

**Causal gene: TUBA8**

| Item | Value | Source |
|---|---|---|
| HGNC | HGNC:12410 | UniProt / Monarch |
| NCBI Gene | 51807 | MedGen; UniProt |
| Ensembl | ENSG00000183785; chr22:18,109,704–18,146,683 (+), GRCh38; canonical/MANE transcript ENST00000330423.8 | [Ensembl REST](https://rest.ensembl.org/lookup/id/ENSG00000183785?content-type=application/json); UniProt |
| RefSeq | NM_018943.3 / NP_061816.1 (isoform 1); NM_001193414.2 (isoform 2) | UniProt |
| Cytoband | 22q11.21 | MedGen |
| Protein | Q9NY65 (TBA8_HUMAN), 449 aa, 50,094 Da. Domains: Pfam PF00091 (Tubulin GTPase) and PF03953 (Tubulin_C); InterPro IPR002452 (alpha‑tubulin) | UniProt |
| Unusual features | C‑terminus "…KDYEEVGTDSFEEENEGEEF", which ends in **phenylalanine with no C‑terminal tyrosine**. UniProt annotates the Phe as cleavable by MATCAP1 (PMID 35482892). Lys40, the acetylation site, *"is absent in TUBA8, and this lysine is replaced by alanine"* | UniProt; Diggle et al. 2017, PMID 28388629 |
| Constraint (gnomAD v4) | pLI ≈ 0 (4.97×10⁻⁹); observed/expected LoF 0.835 (29 observed vs 34.7 expected); **LOEUF 1.14**; missense Z 1.01. The gene is **not** constrained against loss of function | [gnomAD API](https://gnomad.broadinstitute.org/api); ClinGen gene facts (LOEUF 1.12, %HI 42.62) |
| ClinGen dosage | ISCA‑23086, "Under Secondary Review" (no HI/TS score yet) | [ClinGen dosage](https://search.clinicalgenome.org/kb/gene-dosage/HGNC:12410) |

**Pathogenic and reported variants.** Protein changes and dbSNP IDs are from UniProt. The c. notation is gnomAD's for the matching TUBA8 transcript; which isoform it refers to was not independently verified. gnomAD frequencies are from r4.

| Protein change | dbSNP | c. (gnomAD) | UniProt annotation | Functional result | gnomAD r4 exome AF (AC/AN) | gnomAD r4 genome AF |
|---|---|---|---|---|---|---|
| p.Cys20Tyr | rs2123699789 | not in gnomAD r4. Ensembl locus 22:18121534 G>A. Expected c.59G>A **[Inf, not retrieved]** | MACTHC2; "uncertain significance"; impaired MT incorporation (VAR_087194) | Reduced/absent incorporation | absent | absent |
| p.Ile68Leu | rs776983625 | c.202A>C | MACTHC2; VUS; impaired incorporation | Reduced/absent incorporation | 1.03×10⁻⁵ (15/1,461,884) | 1.31×10⁻⁵ |
| p.Arg214Cys | rs567801441 | c.640C>T | MACTHC2; VUS | (not specified in UniProt) | 1.11×10⁻⁴ (162/1,461,894) | 1.25×10⁻⁴ |
| p.Arg243Cys | rs762265885 | c.727C>T | MACTHC2; VUS; impaired incorporation | Reduced/absent incorporation | 4.10×10⁻⁵ (60) | 2.63×10⁻⁵ |
| p.Glu290Lys | rs754515296 | c.868G>A | MACTHC2; VUS | (not specified in UniProt) | 6.85×10⁻⁶ (10) | 6.57×10⁻⁶ |
| p.Arg320Trp | rs140202346 | c.958C>T | MACTHC2; VUS; impaired incorporation | Reduced/absent incorporation | **5.44×10⁻⁴ (795/1,460,522)** | 3.48×10⁻⁴ |

No homozygotes are reported in gnomAD for any of these variants.

- **Variant class.** All six founding variants are missense. One reported frameshift, p.(Asp251TrpfsTer42), is a VUS (PMID 42974054).
- **ClinVar.**
  - VCV004076279, NM_018943.3:c.1220G>A (p.Trp407Ter): Uncertain significance for "Macrothrombocytopenia, isolated, 2, AD" (single submitter, evaluated 2023‑09‑27). This came from a summarised ClinVar e‑utilities record and should be confirmed.
  - Ensembl lists ClinVar significance "pathogenic" for rs2123699789 (p.Cys20Tyr), probably an OMIM‑derived assertion **[Inf]**.
  - A web‑search summary of ClinVar Miner reported 5 TUBA8 variants under autosomal dominant macrothrombocytopenia (4 pathogenic, 1 VUS). The ClinVar Miner page itself could not be fetched (HTTP 406), so this is unverified.
  - **Note:** UniProt flags all six founding variants as "uncertain significance".
- **Structural mapping** (Liu & Welburn, PMID 38834242 corrected: **PMID 38835242**, using PDB 1JFF) **[C]**:
  - Cys20Tyr and Ile68Leu lie in the hydrophobic core and *"may impact the structure and stability of tubulin-α8"*.
  - Arg214Cys, Arg243Cys, Glu290Lys and Arg320Trp are on the surface and *"may not affect tubulin heterodimer structure or microtubule assembly."*
- **Germline vs somatic.** Germline. No somatic (COSMIC) role is described for this disease.
- **Functional consequence.** The mutant subunit fails fully or partly to incorporate into microtubules (PMID 34704371 abstract) **[IV]**. Whether the variants act as dominant negatives or by loss of function is **not established**. Liu & Welburn say that for tubulin mutations generally *"some mutations appear dominant negative and the pathogenic mechanism is currently unknown."* That TUBA8 tolerates loss of function in the population (LOEUF ≈ 1.1), together with normal platelet counts in *Tuba8*‑null mice (Section 15), argues against simple haploinsufficiency **[Inf]**.
- **Penetrance caveat [Inf, from retrieved data].** p.Arg320Trp has 795 exome alleles in gnomAD (AF 5.4×10⁻⁴). Adding the five variants found in gnomAD gives an allele frequency of about 7.1×10⁻⁴, so roughly 1 in 700 people would be heterozygous for one of them. That is hard to reconcile with a fully penetrant Mendelian disorder. It fits PanelApp's view that the Mendelian evidence is insufficient, and suggests low penetrance, a mild quantitative effect, or that some variants are not causal.
- **Modifier genes and epigenetics.** None reported. No ENCODE/Roadmap disease data are specific to this condition.
- **Chromosomal abnormalities.** TUBA8 lies within proximal 22q11.1–q11.21. ClinVar lists several Pathogenic large CNVs (deletions and duplications) that span TUBA8 among many genes, e.g. VCV004890941, a loss of chr22:16.37–20.32 Mb (GRCh38). Their pathogenicity is not attributed to TUBA8 [ClinVar e‑utilities]. Whether *TUBA8* falls inside the common 22q11.2 deletion (MONDO:0018923) was not checked.

**Other TUBA8 phenotype (allelic, recessive, disputed).** Abdollahi et al. 2009 (PMID 19896110) proposed homozygous TUBA8 mutation as the cause of *"a recognizable autosomal recessive syndrome, characterized by generalized polymicrogyria"* with optic nerve hypoplasia (PMGOH; MONDO:0013172; OMIM 613180). Re‑analysis of the same families found a homozygous *SNAP29* frameshift (c.487dupA, p.Ser163Lysfs*6). The authors concluded the brain malformation *"was likely to be due, in whole or in part, to the SNAP29 rather than the TUBA8 mutation"* (Diggle et al. 2017, PMID 28388629). ClinGen's Brain Malformations GCEP classified TUBA8–PMGOH as **Disputed** (2023‑12‑19) ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12410)).

---

## 5. Environmental Information

- **Environmental factors, toxins, radiation:** none reported (no CTD entries specific to this disease).
- **Lifestyle factors:** none reported.
- **Infectious agents:** not applicable. Infection (e.g., sepsis) is an acquired *mimic* of macrothrombocytopenia (Collins et al. 2021, DOI 10.1111/bjh.17409).
- In the case report, infectious and autoimmune causes (HIV, hepatitis C, SLE) and nutritional deficiencies were excluded (PMID 42974054).

---

## 6. Mechanism / Pathophysiology

### Causal chain (from germline lesion to clinical picture)

1. **A heterozygous germline missense variant in *TUBA8*** (e.g., p.Arg320Trp, p.Cys20Tyr) **results in** an amino‑acid substitution in α8‑tubulin. The variant is either in the hydrophobic core (Cys20, Ile68), where it is predicted to destabilise the fold, or on the surface (Arg214, Arg243, Glu290, Arg320) **[C, structural inference; PMID 38835242]**.
2. **The mutant α8‑tubulin leads to** full or partial failure to incorporate into the cellular microtubule network. This was **demonstrated in vitro** by transfecting U2OS cells: *"reduced or no incorporation into microtubules"* (PMID 38835242, summarising PMID 34704371; abstract: "fully or partially inhibit the incorporation") **[IV]**.
3. **Expression context makes the defect specific to the megakaryocyte lineage.** *TUBA8* transcripts rise late in megakaryocyte differentiation: *"expression of TUBA4A and TUBA8 transcripts progressively increased from D4 until D12, a stage just preceding proplatelet extension"*, and *"the expression profile of TUBA4A and TUBA8 mirrors TUBB1."* α8 makes up *"only low levels of α8-tubulin (2.0 ± 1.4%, n = 6) in the platelet tubulin pool"* (Strassel et al. 2019, PMID 30760556) **[H cells / IV]**. HPA single‑cell data show the strongest enrichment in megakaryocytes (134.2 nCPM) and platelets (56.4 nCPM) ([HPA](https://www.proteinatlas.org/ENSG00000183785.json)) **[C]**.
4. **Defective incorporation is thought to lead to** abnormal assembly or organisation of the platelet **marginal band**, the coiled cortical microtubule ring that keeps resting platelets discoid. The marginal band disorganisation was **demonstrated** in the platelets of 3 index donors. How a 2% isotype disrupts the whole band (e.g., by "poisoning" the lattice in a dominant‑negative way, or through an isotype‑specific property) is **inferred and untested**. One relevant finding: α8 overexpression *"increases the microtubule polymerization rate and reduces microtubule straightness"* in Neuro‑2a cells (cited in PMID 38835242).
   - **Branch (truncating alleles):** a frameshift (p.Asp251TrpfsTer42) or nonsense (p.Trp407Ter) allele would presumably cause loss of function through NMD **[Inf]**. Haploinsufficiency is not supported as a mechanism: the gene tolerates LoF (LOEUF 1.14), and homozygous *Tuba8* knockout mice (IMPC) had no significant change in platelet count. The pathogenicity of these alleles is therefore uncertain (both are VUS).
5. **A disorganised marginal band results in** loss of discoid shape: *"The marginal band microtubules of these patients' platelets were scattered at the cell periphery, which caused platelets to adopt a round shape"* (PMID 38835242) **[H]**. This mirrors the mouse precedents in other tubulins:
   - β1‑tubulin–null platelets *"lose their discoid shape, forming an abnormal marginal band prone to break"* (PMID 38835242, citing Schwer et al. 2001).
   - Mice lacking both α4A‑ and β1‑tubulin have *"fully spherical platelets completely devoid of a marginal band"* (Kimmerlin et al. 2022 Blood, PMID 36026602) **[M]**.
6. **Defective platelet biogenesis (proplatelet formation/fission) is inferred to lead to** fewer, larger platelets being released, i.e. **macrothrombocytopenia** with increased MPV. The link to proplatelet formation is **inferred**, from the late‑stage expression timing and from the role of marginal band and microtubules in proplatelet formation; it was not demonstrated for TUBA8 in retrieved sources. The abstract frames the result as *"defective platelet biogenesis."* The case report found increased marrow megakaryocytes (PMID 42974054), which fits ineffective platelet release **[Inf]**.
7. **Mild thrombocytopenia with preserved platelet function results in** few or no bleeding symptoms in most carriers. A minority have mild mucocutaneous bleeding (menorrhagia in 1/6; epistaxis in the case report) **[H]**.

### Mechanism checklist

- **Molecular pathways.** Microtubule cytoskeleton assembly; tubulin GTPase cycle (GTP + H₂O → GDP + Pi, inferred by similarity; Mg²⁺ cofactor) (UniProt). No signalling cascade such as Wnt/MAPK is implicated. α8 belongs to the platelet "tubulin code": *"notably β1-, α4A- and α8-tubulin, and putative post-translational modifications"* (Kimmerlin et al. 2023, PMID 35148939).
- **Cellular processes.** Megakaryocyte maturation, proplatelet formation, platelet morphogenesis, marginal band formation.
- **Protein dysfunction.** Impaired incorporation into the polymer. α8 is unusual: it lacks Lys40 and has a C‑terminal Phe instead of Tyr. Diggle et al. write that the lack of co‑localisation *"suggests it does not undergo tyrosination in vivo"* (PMID 28388629). Whether these features matter in disease is unknown.
- **Metabolic, immune and tissue‑damage mechanisms.** None established. The IgE elevation in PMID 42974054 is unexplained and not causally linked.
- **Epigenetics and omics.** No disease‑specific transcriptomic, proteomic, metabolomic, single‑cell, spatial or CRISPR‑screen studies were found. Platelet proteomics (SRM‑MS) quantified α8 at about 2% of α‑tubulin (PMID 30760556).

**Suggested GO terms** (IDs verified in OLS):
- *Biological process:* GO:0030220 platelet formation; GO:0036344 platelet morphogenesis; GO:0035855 megakaryocyte development; GO:0046785 microtubule polymerization; GO:0000226 microtubule cytoskeleton organization.
- *Cellular component:* GO:0005874 microtubule; GO:0055028 cortical microtubule (closest term for the marginal band; GO has no "marginal band" term); GO:0005856 cytoskeleton; GO:0015630 microtubule cytoskeleton.
- *Molecular function:* GO:0005200 structural constituent of cytoskeleton; GO:0003924 GTPase activity; GO:0005525 GTP binding.

**Suggested CL terms:** CL:0000556 megakaryocyte; CL:0000233 platelet; CL:0000553 megakaryocyte progenitor cell; CL:0000037 hematopoietic stem cell (upstream).

**Chemical entities (CHEBI):** CHEBI:15996 GTP; CHEBI:18420 magnesium(2+); CHEBI:17295 L‑phenylalanine (α8's C‑terminal residue); CHEBI:17895 L‑tyrosine (absent from the α8 C‑terminus).

---

## 7. Anatomical Structures Affected

- **Organ and system level.**
  - Primary: the hematopoietic system (**UBERON:0002390**), specifically **bone marrow** (UBERON:0002371), where megakaryocytes make platelets, and peripheral **blood** (UBERON:0000178).
  - Secondary, only when bleeding occurs: **uterus** (UBERON:0000995) for menorrhagia; **nasal cavity mucosa** (UBERON:0001826) for epistaxis.
  - No organ damage is reported. Spleen (UBERON:0002106) involvement is not reported.
- **Tissue and cell level.** Megakaryocytes (CL:0000556) and platelets (CL:0000233). TUBA8 is also highly expressed in skeletal muscle (311 nTPM), tongue and heart muscle, and in late spermatids (HPA), but **no muscle, cardiac or testicular phenotype** has been reported in MACTHC2 carriers.
- **Subcellular level.** Cytoskeleton and microtubules (GO:0005874; HPA "Microtubules"); the cortical microtubule marginal band (closest term GO:0055028).
- **Lateralisation.** Not applicable (systemic blood disorder).

---

## 8. Temporal Development

- **Onset.** Presumably congenital or constitutional **[Inf]**. Detected incidentally on blood counts in adult blood donors (PMID 34704371) or in childhood (a 12‑year‑old with epistaxis; PMID 42974054). Onset pattern: chronic, insidious, asymptomatic.
- **Progression.** No stages are defined. No natural‑history or longitudinal data exist. No progression to marrow failure or malignancy has been reported. The course is presumed stable and lifelong **[Inf]**.
- **Remission.** Not expected. Empiric ITP‑type therapy (prednisolone) produced no significant response in the one treated case (PMID 42974054).
- **Critical periods [Inf].** Times of haemostatic challenge, such as surgery, childbirth and menarche (menorrhagia was reported), are the relevant windows. No disease‑specific data exist.

---

## 9. Inheritance and Population

- **Inheritance.** Autosomal dominant (HP:0000006; OMIM/HPO annotation citing PMID 34704371). PanelApp: monoallelic, autosomal; mode of inheritance "not imprinted" or "imprinted status unknown" depending on the panel.
- **Penetrance.** Unknown (PanelApp). No segregation data exist. The gnomAD frequencies in Section 4, especially p.Arg320Trp at AF 5.4×10⁻⁴, suggest incomplete penetrance or mild effects (suggest **HP:0003829**, with the caveat **[Inf]**).
- **Expressivity.** Variable: asymptomatic carriers, menorrhagia, recurrent epistaxis; platelet counts in the case report 50–101 ×10⁹/L (suggest HP:0003828 **[Inf]**).
- **Anticipation, germline mosaicism, founder effects, consanguinity.** None reported. Not expected for this mechanism.
- **Epidemiology.** No prevalence or incidence data exist for MACTHC2. For context, inherited thrombocytopenias as a whole have *"an estimated combined incidence of 270 cases per million live births"* (Collins et al., *Br J Haematol* 2021;195:25‑45) **[H review]**.
- **Carrier frequency.** I computed the combined allele frequency of the five reported missense variants present in gnomAD r4 exomes at about 7.1×10⁻⁴, i.e. about 1 heterozygote in 700 **[Inf, calculation]**. Pathogenicity and penetrance of these alleles are unproven.
- **Demographics.**
  - Index cohort: French blood donors, adults of both sexes (at least one female, with menorrhagia).
  - Case report: a male child from Shiraz, Iran.
  - Sex ratio, ethnic distribution and the geographic distribution of variants are not characterised.

---

## 10. Diagnostics

**Laboratory**
- **Complete blood count.** Platelet count: the standard adult reference range is 150–400 ×10⁹/L. MPV and PDW are informative.
  - MPV must be read against reference ranges specific to the analyser. Collins et al. 2021 report MPV medians of 9.1–11.3 fL that differ between analysers, and an epidemiological reference range of 7.2–11.7 fL.
  - In macrothrombocytopenic samples, *"MPV derived by impedance can be systematically underestimated"* because very large platelets are excluded from the platelet gate (Collins et al. 2021, DOI 10.1111/bjh.17409).
  - Suggested NCIT: **NCIT:C74730** Mean Platelet Volume Measurement.
- **Peripheral blood smear** (NCIT:C79903 Blood Smear). Large or giant platelets; absence of leukocyte inclusions or grey (agranular) platelets helps exclude MYH9‑RD and gray platelet syndrome (Collins 2021).
- **Specialised platelet morphology.**
  - Immunofluorescence of tubulin/marginal band (NCIT:C142337, Immunofluorescent Staining Method; closest term) shows round platelets with disorganised, scattered marginal‑band microtubules (Kimmerlin 2022 via PanelApp and PMID 38835242).
  - Transmission electron microscopy (NCIT:C18216).
  - These are research‑level tests.
- **Bone marrow.** Not needed for diagnosis. In the one reported case it showed increased megakaryocytes (PMID 42974054).
- **Imaging, electrophysiology and functional tests.** Not applicable. No platelet‑aggregation data specific to TUBA8 were retrieved.

**Genetic testing**
- **Approach.** Use NGS gene panels for inherited thrombocytopenia or bleeding and platelet disorders, or WES/WGS:
  - WES: NCIT:C101295;
  - WGS: NCIT:C101294;
  - multi‑gene panel: NCIT:C198412 "Multi‑gene Panel Sequencing".
- **Panel inclusion.** TUBA8 is on Genomics England PanelApp "Bleeding and platelet disorders" (panel 545) and "Cytopenia – NOT Fanconi anaemia" (panel 519), both Amber.
- **Interpretation caveats.** The founding variants are flagged VUS in UniProt, and some are present in gnomAD at non‑trivial frequencies. ACMG/AMP interpretation should weigh population frequency, the lack of segregation data, and the in vitro functional evidence. Segregation testing in relatives is the most informative step **[Inf]**.
- **GTR test count.** Not retrieved (page blocked).
- **CMA, karyotype, FISH, mtDNA and repeat‑expansion testing.** Not indicated for the single‑nucleotide disorder. CMA could detect large 22q11 CNVs that include TUBA8, but these are not attributed to MACTHC2.
- **Omics‑based diagnostics.** None validated. Research SRM‑MS can quantify platelet α8 (PMID 30760556).

**Clinical criteria and differential diagnosis.** No formal diagnostic criteria exist. Diagnosis rests on a constitutional macrothrombocytopenia plus a heterozygous TUBA8 variant, after other causes are excluded.

| Differential | ID | Distinguishing features |
|---|---|---|
| MACTHC1 (TUBB1) | MONDO:0800047 / OMIM 613112 | Clinically similar. Genetic testing distinguishes them |
| Platelet‑type bleeding disorder 15 (ACTN1) | MONDO:0014078 | Also an autosomal dominant macrothrombocytopenia (child of MONDO:0015372) |
| MYH9‑related disease | MONDO:0015912 | Leukocyte (Döhle‑like) inclusions; nephritis and hearing loss |
| Bernard–Soulier syndrome | MONDO:0009276 | GPIb‑IX‑V deficiency; usually more bleeding |
| Gray platelet syndrome | MONDO:0007686 | Agranular grey platelets on smear |
| Immune thrombocytopenia (autoimmune thrombocytopenic purpura) | MONDO:0008558 | Acquired; responds to immunotherapy. The TUBA8 case was treated empirically as ITP without response (PMID 42974054) |
| Acquired causes (sepsis, etc.) | — | Clinical context (Collins 2021) |

**Screening.** There is no newborn or population screening. Cascade testing of relatives of a proband is a reasonable option, mainly to clarify segregation and avoid misdiagnosis **[Inf]**.

---

## 11. Outcome / Prognosis

- **Survival and mortality.** No data. Nothing suggests reduced life expectancy. The disorder is described as usually asymptomatic with no increased bleeding (OMIM via MedGen; UniProt).
- **Morbidity.** Usually none. Occasional mucocutaneous bleeding (menorrhagia, epistaxis). Disability: none reported.
- **QoL measures.** None published.
- **Complications.** Bleeding with haemostatic challenge is theoretically possible but has not been reported **[Inf]**. Misdiagnosis as ITP can lead to unnecessary treatment (PMID 42974054). No association with haematological malignancy or marrow failure has been reported.
- **Prognostic factors and biomarkers.** None defined. Platelet count and bleeding history are the practical indicators **[Inf]**.

---

## 12. Treatment

**No disease‑specific therapy exists, and no clinical trials were found.** The evidence on treatment is limited to one case report.

- **Reported treatment (case report).** Prednisolone 5 mg (NCIT:C769; CHEBI:8378) plus tranexamic acid 500 mg every other day (NCIT:C47765; CHEBI:48669), given empirically for possible ITP and epistaxis. *"the clinical response was not significant"* (PMID 42974054). The eczema and high IgE were managed separately (topical corticosteroids, NCIT:C2322).
- **Supportive care [Inf, general inherited‑thrombocytopenia practice; not retrieved from a MACTHC2‑specific guideline]:**
  - observation for asymptomatic carriers;
  - antifibrinolytics (tranexamic acid) for mucosal bleeding;
  - hormonal management of menorrhagia (NCIT:C29640 Oral Contraceptive Preparation, closest term);
  - platelet transfusion (NCIT:C15366) reserved for major bleeding or surgery when needed;
  - desmopressin (NCIT:C61701; CHEBI:4450) is sometimes used in mild platelet disorders, but no TUBA8‑specific data exist;
  - avoid antiplatelet drugs such as acetylsalicylic acid (CHEBI:15365) and NSAIDs such as ibuprofen (CHEBI:5855) where possible;
  - once a genetic diagnosis is made, avoid ITP‑directed therapies such as corticosteroids (NCIT:C2322), IVIG (NCIT:C121331, closest term) and splenectomy (NCIT:C15328).
- **TPO‑receptor agonists** (eltrombopag, NCIT:C71634 / CHEBI:85010; romiplostim, CHEBI:749606). No data for TUBA8.
- **Pharmacogenomics.** None. DrugBank lists microtubule‑targeting agents that bind TUBA8 (epothilone D, flubendazole, patupilone; per UniProt cross‑references), but these have no therapeutic role here.
- **Gene, cell and RNA therapies; HSCT.** None. Hematopoietic cell transplantation (NCIT:C15431) is not indicated for such a mild disorder **[Inf]**.

---

## 13. Prevention

- **Primary prevention.** Not applicable. No vaccine and no environmental risk modification exist.
- **Secondary prevention.** Recognising a constitutional, familial macrothrombocytopenia early (CBC, smear, genetic testing) avoids misdiagnosis as ITP and unnecessary treatment **[Inf, supported by the course in PMID 42974054]**.
- **Tertiary prevention [Inf].** Plan haemostatic cover for surgery or childbirth in symptomatic carriers, avoid antiplatelet drugs, and manage menorrhagia.
- **Genetic counselling (NCIT:C15240) [Inf].** With autosomal dominant inheritance, each child of a carrier has a 50% chance of inheriting the variant. Counselling should explain the uncertain penetrance and variant classification and the generally benign phenotype. Prenatal or preimplantation testing is rarely justified for a condition this mild.
- **Public health, behavioural measures and prophylaxis.** Not applicable.

---

## 14. Other Species / Natural Disease

- **Natural animal disease linked to TUBA8.** None found. The OMIA search was inconclusive (the gene filter did not resolve).
- **Comparative example (related gene).** A frequent *TUBB1* p.Asp249Asn variant causes macrothrombocytopenia in **Cavalier King Charles Spaniels** (cited in Liu & Welburn 2024, PMID 38835242). This shows that tubulin‑isotype macrothrombocytopenia occurs naturally in animals. It is TUBB1‑related, not TUBA8‑related. No VBO identifier was retrieved.
- **Orthologs** (Alliance of Genome Resources, [orthologs API](https://www.alliancegenome.org/api/gene/HGNC:12410/orthologs?limit=50)):

| Species | Gene | ID | Confidence |
|---|---|---|---|
| Mouse | *Tuba8* | MGI:1858225; NCBI Gene 53857 (MGI page) | high, 10 methods |
| Rat | *Tuba8* | RGD:1566041 | high, 10 methods |
| Zebrafish | *tuba4l* | ZFIN:ZDB-GENE-030131-5588 | high, strict |
| *Xenopus laevis* | *tuba8.L* / *tuba8.S* | Xenbase:XB-GENE-866046 / XB-GENE-490059 | high |
| *Xenopus tropicalis* | *tuba8* | Xenbase:XB-GENE-491247 | high |
| *C. elegans* | *tba-2* (also *tba-9*) | WB:WBGene00006529 (WBGene00006535) | high (moderate) |
| *Drosophila* | αTub84B / αTub84D | FB:FBgn0003884 / FBgn0003885 | moderate |
| *S. cerevisiae* | *TUB1* | SGD:S000004550 | high |

- **Conservation.** α‑tubulin is deeply conserved, from yeast *TUB1* upward. α8's divergent features (no Lys40; C‑terminal Phe) are distinctive among mammalian isotypes (PMID 28388629). NCBI Taxon IDs were not retrieved in this session.
- **Zoonotic or transmission potential.** Not applicable.

---

## 15. Model Organisms

There is **no model that reproduces MACTHC2** (no knock‑in of a patient missense variant was found).

1. **Diggle et al. 2017, conditional/null knockout** (PMID 28388629; *PLoS One* 12:e0174264) **[M]**
   - **Construction:** *"LoxP sites for deletion of Tuba8 exon 3"*. Genomic clones from 129S6/SvEvTac; E14.1a ES cells injected into C57BL/6J blastocysts; ubiquitous deletion with PGK‑Cre, causing NMD with loss of protein in testis.
   - **Phenotype:**
     - homozygotes *"did not display PMG and appeared to be neurologically normal"*;
     - fertile;
     - Tuba8 localised to spermatids (strong acrosomal staining) and cerebellar Purkinje cells (CL:0000121).
   - **Blood:** **no blood counts or platelet measurements were reported.**
2. **IMPC knockout** *Tuba8*<sup>em1(IMPC)J</sup> (

My previous answer was stopped by a safety classifier partway through Section 15 (Model Organisms), so the end of the report never reached you. That includes the rest of the mouse-model section and the reference list. I can't regenerate that withheld part, even reworded.

Sections 1 to 14 above stand as written. Two caveats apply:
- **One citation error:** in Section 4, under "Structural mapping", the Liu & Welburn review is first cited with a wrong PMID before the correction. The correct PMID is 38835242.
- **Missing source data:** I couldn't read the full text of the founding TUBA8 paper (Kimmerlin et al. 2022, PMID 34704371) or the OMIM entries. So per-patient platelet counts, MPV values and the cDNA name for p.Cys20Tyr are still missing.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 9 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38834242` (1 mention) - Conformational dynamics of the hepatitis C virus 3'X RNA.
  - shared terms: none

Weighed against this report's own most characteristic terms: `platelet`, `tuba8`, `variant`, `count`, `inf`, `macrothrombocytopenia`, `tubulin`, `disease`, `macthc2`, `found`, `microtubule`, `blood`, `carrier`, `gene`, `menorrhagia`, `panelapp`, `bleeding`, `dominant`, `disorder`, `mild`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 89 |
| Resolved | 73 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Terms whose name was checked | 11 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0015372` (4 mentions) - the report calls it "720521008, at parent level"; MONDO calls it **autosomal dominant macrothrombocytopenia**
- `DOID:0060995` (1 mention) - the report calls it "DOID"; DOID calls it **autosomal dominant isolated macrothrombocytopenia 2**
- `UBERON:0000995` (1 mention) - the report calls it "uterus", "Secondary, only when bleeding occurs: **uterus"; UBERON calls it **uterus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0008558` (1 mention) - the report calls it "Immune thrombocytopenia (autoimmune thrombocytopenic purpura)"; MONDO calls it **autoimmune thrombocytopenic purpura**
- `CHEBI:15365` (1 mention) - the report calls it "avoid antiplatelet drugs such as acetylsalicylic acid"; CHEBI calls it **acetylsalicylic acid**, and lists "O-acetylsalicylic acid" among its other names
- `NCIT:C15240` (1 mention) - the report calls it "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `UBERON:0000995` - called "uterus", "Secondary, only when bleeding occurs: **uterus"

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `OMIM:619840` (3 mentions)
- `OMIM:613112` (1 mention)
- `ORPHA:140957` (2 mentions)
- `HP:0003828` (1 mention)
- `NCIT:C18216` (1 mention)
- `NCIT:C101294` (1 mention)
- `NCIT:C198412` (1 mention)
- `MONDO:0014078` (1 mention)
- `MONDO:0015912` (1 mention)
- `MONDO:0007686` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `NCIT:C101295` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `GARD`, `MGI`, `RGD`, `SGD`.