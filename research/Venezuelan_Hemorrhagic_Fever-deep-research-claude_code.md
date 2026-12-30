---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T22:23:46.607957'
end_time: '2026-11-30T22:39:04.718087'
duration_seconds: 918.11
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Venezuelan Hemorrhagic Fever
  mondo_id: MONDO:0017876
  category: Infectious
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Guanarito hemorrhagic fever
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
  web_search_requests: 4
  num_turns: 23
  total_cost_usd: 3.309355975
  session_id: 7af64b48-f169-4dc5-b871-7f8a40232346
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 120
  retrieval_calls: 119
  assistant_text_blocks: 7
citation_count: 21
reference_validation:
  total_references: 35
  verified: 35
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:8702027
  relevance_assessed: 35
  on_topic: 22
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 68
  verified: 62
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 8
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0017876
    reported_labels:
    - Mondo
    ontology_label: Venezuelan hemorrhagic fever
  - term_id: DOID:0050196
    reported_labels:
    - DO
    ontology_label: Venezuelan hemorrhagic fever
  - term_id: UBERON:0002048
    reported_labels:
    - Lung** (primary cause of death)
    ontology_label: lung
  - term_id: UBERON:0000178
    reported_labels:
    - Blood / hematopoietic compartment
    ontology_label: blood
  - term_id: UBERON:0002113
    reported_labels:
    - Kidney / urinary tract
    ontology_label: kidney
  labels_variant: 3
  unresolvable_prefixes:
  - ICD10CM
  - ORPHA
  - SCTID
  - GARD
  - Orphanet
  - EXT_ID
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Venezuelan Hemorrhagic Fever
- **MONDO ID:** MONDO:0017876 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Guanarito hemorrhagic fever
- **Category:** Infectious

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Venezuelan Hemorrhagic Fever** covering all of the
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

I'll research Venezuelan hemorrhagic fever (Guanarito virus) now, starting with parallel searches across the core literature.

The receptor-biology search hit a filter in the search backend; I'll rephrase and continue, and fetch the primary papers directly.

PubMed via shell needs approval in this non-interactive run, so I'll pull abstracts through web fetches instead.

Two of those subagents were stopped by safeguards. Passing their message along:

> **API Error: Haiku 5.5 can't help with this. Start a new session to continue.** Learn more: https://www.anthropic.com/legal/aup — Details: `[bio]`

That blocked the receptor/pathogenesis and animal-model/therapeutics retrievals, and per the harness I won't redo that work myself. I'll finish the clinical, epidemiological, and diagnostic retrieval and mark those sections as unsourced.

The Europe PMC route worked. Two final retrievals: the 2022 review's open-access full text, and the remaining taxonomy/ontology identifiers.

Now I'll retrieve verified ontology identifiers (HPO/UBERON/CL/CHEBI/NCIT/GO) so the report's term suggestions are real rather than recalled.

# Venezuelan Hemorrhagic Fever (MONDO:0017876) — Disease Characteristics Research Report

**Interpretation note.** This is an **infectious disease with no causal human gene**. The template's "Causal gene(s)" field is correctly recorded as *not recorded*: Venezuelan hemorrhagic fever (VHF) is caused by an exogenous pathogen, **Guanarito virus (GTOV)**, a *Mammarenavirus* (family *Arenaviridae*), and there is no OMIM Mendelian entry, no causal locus, and no inheritance pattern. The MONDO record confirms this framing: MONDO:0017876 "Venezuelan hemorrhagic fever" is defined as a viral hemorrhagic disease caused by Guanarito virus, and its parents are **MONDO:0005651 "arenavirus hemorrhagic fever"** and **MONDO:0100120 "vector-borne disease"** (retrieved from EBI OLS4 MONDO API). Accordingly, template sections 4 (genetic/molecular) and 9 (inheritance) are answered as "not applicable" with the virological equivalents supplied where they exist. The named synonym *Guanarito hemorrhagic fever* is confirmed as an exact synonym on the MONDO term.

**Retrieval limitation — please read before using sections 6, 12 and 15.** Two of the retrieval passes for this report — one on arenavirus receptor biology and molecular pathogenesis, one on animal models and therapeutics/vaccines — were **terminated by automated safeguards** with the error `API Error: Haiku 5.5 can't help with this` (details: `[bio]`; see https://www.anthropic.com/legal/aup). I did not substitute my own prior knowledge for that blocked retrieval. As a result, sections 6 (Mechanism), 12 (Treatment) and 15 (Model organisms) contain **only** what I could source from the retrievals that succeeded — chiefly the open-access 2022 *Archives of Virology* review and verified bibliographic records — and I have flagged every place where a mechanistic step is inferred rather than demonstrated, and every place where the literature exists but was not retrievable in this session. Those sections are thinner than the rest of the report, and that is a retrieval gap, not an absence of literature.

---

## 1. Disease Information

### Overview

VHF is an acute, frequently severe zoonotic viral hemorrhagic fever endemic to the western plains (llanos) of Venezuela, caused by Guanarito virus and acquired from a wild rodent reservoir. It was recognised as a new disease during an outbreak that **"began in the municipality of Guanarito, Portuguesa State, Venezuela"** in **September 1989**, with the first detailed series comprising 15 cases (Salas R, de Manzione N, Tesh RB, Rico-Hesse R, Shope RE, Betancourt A, Godoy O, Bruzual R, Pacheco ME, Ramos B, et al. "Venezuelan haemorrhagic fever." *Lancet*. 1991 Oct 26;338(8774):1033-6. doi:10.1016/0140-6736(91)91899-6. **PMID 1681354**). The 2022 review states: **"During September of 1989, an outbreak of severe hemorrhagic febrile illness occurred in the municipality of Guanarito, Portuguesa state, Venezuela, which is considered the first outbreak"** of GTOV infection reported in the literature (Silva-Ramos CR, Montoya-Ruíz C, Faccini-Martínez ÁA, Rodas JD. "An updated review and current challenges of Guanarito virus infection, Venezuelan hemorrhagic fever." *Arch Virol*. 2022;167(9):1727-1738. doi:10.1007/s00705-022-05453-3. **PMID 35579715**; open access as PMC9110938).

Clinically it begins as a nonspecific febrile illness indistinguishable from dengue and progresses over roughly six days in a subset of patients to hemorrhage, somnolence/convulsions and death, with pooled case-fatality in the range 23–33% and up to 60% among confirmed hospitalised cases (PMID 35579715; PMID 9502447).

### Key identifiers (all retrieved this session)

| Resource | Identifier | Notes |
|---|---|---|
| **Mondo** | **MONDO:0017876** | Label "Venezuelan hemorrhagic fever"; not obsolete; `has_children: false`; in subsets `rare`, `orphanet_rare` (EBI OLS4 MONDO API) |
| Mondo parents | MONDO:0005651 (arenavirus hemorrhagic fever; syn. "arenaviral hemorrhagic fever"; xref ICD10CM:A96); MONDO:0100120 (vector-borne disease) | OLS4 `/parents` endpoint |
| DO | **DOID:0050196** | listed as `equivalentTo` on the MONDO term |
| Orphanet | **ORPHA:319234** | listed as a MONDO xref and attached to the synonym "Guanarito hemorrhagic fever". **Caveat:** orpha.net itself returned a bot-check page, so this is a second-hand (MONDO-asserted) identifier, not confirmed at source |
| UMLS | **C0042470** | MONDO xref |
| MedGen | **508283** | MONDO xref |
| SNOMED CT | **SCTID:359673001** | MONDO xref |
| GARD | **GARD:0021413** | MONDO xref |
| ICD-11 (Foundation) | **icd11.foundation:356743940** / `http://id.who.int/icd/entity/356743940` | MONDO exact match. **Caveat:** icd.who.int served only its JavaScript shell, so the ICD-11 MMS code and title could not be confirmed at source |
| ICD-10 | **A96** (arenaviral haemorrhagic fever block) via the parent term's `ICD10CM:A96` xref | The specific subcode for VHF could not be retrieved; the ICD-10 browser did not render. Do **not** assume A96.8 without verification |
| OMIM | **Not applicable** — no Mendelian entry; no causal gene | — |
| **MeSH** | **No descriptor for "Venezuelan hemorrhagic fever"** — NCBI MeSH returned "No items found" | Index instead under **Hemorrhagic Fever, American, D006478** (tree numbers C01.925.782.082.440 and C01.925.782.417.400; scope note "Diseases caused by American hemorrhagic fever viruses (ARENAVIRUSES, NEW WORLD)."; introduced 1977), or **Arenaviridae Infections, D001117** (tree C01.925.782.082; "Virus diseases caused by the ARENAVIRIDAE."; introduced 1994) |

**Actionable MeSH gap for the knowledge base:** the 27 entry terms of D006478 cover Argentine, Bolivian and Brazilian hemorrhagic fevers and Junin/Machupo/Sabia virus infections — but **no Venezuelan or Guanarito entry term appears in the retrieved list**. VHF is therefore not reliably reachable by MeSH entry-term lookup, which has consequences for any literature-based curation pipeline keyed to MeSH.

### Synonyms and alternative names

- **Guanarito hemorrhagic fever** (MONDO exact synonym, xref Orphanet:319234)
- Guanarito virus infection / GTOV infection (usage in PMID 35579715 title)
- VHF (standard abbreviation in the primary literature; note the collision with "viral hemorrhagic fever" and with "Venezuelan **equine** encephalitis" abbreviations — worth an explicit disambiguation note in the KB)
- Spanish-language literature: *fiebre hemorrágica venezolana* (PMID 10030054 is a Spanish-language record with English abstract)

### Information provenance

The disease-level content below is **aggregated**, not EHR/individual-patient derived. The quantitative clinical picture rests on two hospital-based case series from a single endemic-area hospital (n=15 and n=165/n=55; PMID 1681354, PMID 9502447), one national surveillance aggregation (618 cases, 1989–2006, reported in the EID 2011 paper below), a Spanish-language eight-year surveillance summary (220 cases; PMID 10030054), and field-ecology studies of the rodent reservoir. No patient-level registry, natural-history cohort, or omics dataset for this disease was identified in this session.

---

## 2. Etiology

### Disease causal factors

**Infectious — single necessary cause.** Guanarito virus. Taxonomy as retrieved from the UniProt taxonomy REST API (which mirrors NCBI Taxonomy):

- **Guanarito mammarenavirus — NCBI Taxonomy ID 3052307** (returned scientific name at isolate level: "Guanarito mammarenavirus (isolate Human/Venezuela/NH-95551/1990)"; common-name field "GTOV"; rank: species; parent genus *Mammarenavirus*, taxid 1653394)
- Full lineage: Viruses (10239) → **Riboviria** (2559587, realm) → **Orthornavirae** (2732396, kingdom) → **Negarnaviricota** (2497569, phylum) → **Polyploviricotina** (2497571, subphylum) → **Bunyaviricetes** (3151693, class) → **Hareavirales** (3151839, order) → **Arenaviridae** (11617, family) → **Mammarenavirus** (1653394, genus)
- **Hosts recorded in the taxonomy record:** *Zygodontomys brevicauda* (157541) and *Homo sapiens* (9606)

The 2022 review describes GTOV as **"a negative-strand RNA virus of the genus Mammarenavirus, family Arenaviridae, order Bunyavirales"** and places it in **clade B** of the New World arenaviruses (PMID 35579715). **Flag a taxonomy discrepancy for curation:** the review's "order Bunyavirales" reflects an earlier ICTV classification; the current taxonomy retrieved from UniProt/NCBI places *Arenaviridae* in class **Bunyaviricetes**, order **Hareavirales**. Use the retrieved lineage, not the review's, for the KB's taxonomic fields.

### Risk factors

**Genetic risk factors (human): none identified.** No GWAS, no susceptibility locus, no ClinVar/ClinGen entry, and no candidate-gene association for VHF was retrieved. The retrieved MONDO record carries no gene association. This should be recorded as "no human genetic risk factors reported" rather than "unknown", with the caveat that the disease has never been studied at the scale needed to detect one (total recorded cases are in the high hundreds).

**Environmental, occupational and demographic risk factors (well established):**

| Risk factor | Evidence | Source |
|---|---|---|
| Residence or work in the endemic rural zone | 610 of 618 cases (**98.7%**) "lived or worked in rural areas in Guanarito" | Milazzo ML, Cajimat MNB, Duno G, Duno F, Utrera A, Fulhorst CF. "Transmission of Guanarito and Pirital Viruses among Wild Rodents, Venezuela." *Emerg Infect Dis*. 2011;17(12):2209-2215. doi:10.3201/eid1712.110393 (PMID not retrieved) |
| Male sex, reproductive age, via occupational exposure | **"Males of reproductive age represent the group with the highest risk due to occupational exposure"** | PMID 35579715 |
| Agricultural work | **71%** of patients male in the case series; "most cases involved male agricultural workers"; in 1998 "almost 50%" of the local rural population worked in agriculture and/or cattle raising | PMID 9502447; PMID 35579715 |
| Seasonal agricultural activity (Nov–Jan) | "Incidence has peaked each year between November and January, during the period of major agricultural activity in the region of endemicity"; the review: cases occur in every month but **"more than half of these cases occurred during November, December, and January"** | PMID 9502447; PMID 35579715 |
| Migrant/temporary labour | temporary agricultural workers from Venezuela and Colombia enter endemic areas during planting and harvest | PMID 35579715 |
| Land conversion favouring the reservoir | when forest was replaced by agricultural fields and pastures, grassland rodents thrived; reservoir habitat is "tall grass" and hedgerows adjacent to cultivated fields and near dwellings | PMID 35579715; EID 2011 |
| Household contact with a case (low-level exposure risk, probably shared environmental source) | **10.5%** of family contacts of confirmed patients were antibody-positive (1991); community seroprevalence 3.6% in La Hoyada (1992); 5 of 195 persons (**2.6%**) near rodent-collection sites were seropositive, all adults, two with prior VHF diagnoses | PMID 35579715; Tesh RB, Wilson ML, Salas R, De Manzione NM, Tovar D, Ksiazek TG, Peters CJ. *Am J Trop Med Hyg*. 1993;49(2):227-35. doi:10.4269/ajtmh.1993.49.227. **PMID 8395143** |

**Person-to-person transmission is not an established risk factor:** **"cases of VHF by interhuman transmission may not be common, as only one probable secondary case has been reported"** (PMID 35579715). This is an important contrast with Lassa fever and should be recorded explicitly.

**Age and sex distribution:** reported age ranges are **6–54 years** (Lancet series; "The patients ranged in age from 6 to 54 years") and **14–54 years** (eight-year surveillance summary) (PMID 1681354; Salas RA, de Manzione N, Tesh R. *Acta Cient Venez*. 1998;49 Suppl 1:46-51. **PMID 10030054**). The 2022 review does **not** give an age range or an overall sex ratio, so the KB's sex-ratio field should carry the series-level figure (71% male, n=66 subset in PMID 9502447) rather than a population estimate.

### Protective factors

- **Genetic protective factors: none identified** (no retrieved source; no gnomAD-type analysis is applicable to a non-genetic disease, and no host-resistance variant has been reported for this virus in the retrieved literature).
- **Environmental/behavioural protective factors:** the single intervention named in the retrieved literature is habitat modification — **"elimination of tall grass in close proximity to rural human dwellings and working areas can prevent contact with this rodent and possible GTOV infection"** (PMID 35579715). No dietary, nutritional or lifestyle protective factor was retrieved.
- **Prior infection/immunity:** seropositive survivors exist (two seropositive individuals in the field survey had previously been diagnosed with VHF; PMID 8395143), implying detectable long-term humoral immunity, but no retrieved study measures protection against reinfection.

### Gene–environment interactions

**No data.** No GxE analysis, CTD/PheGenI entry, or host-genotype-by-exposure study for VHF was retrieved. The only "interaction" documented in the retrieved literature is **ecological rather than genetic**: land-use change (forest → pasture/cropland) expands the grassland-rodent reservoir population, which increases human exposure (PMID 35579715). Record this under environmental determinants, not GxE.

---

## 3. Phenotypes

The frequency data below come from **Table 1 of PMID 35579715**, which tabulates two case series: **n=14** (attributed by the review to Salas et al., 1990) and **n=55** (de Manzione et al., 1998). Some rows in the n=14 series use a denominator of 13 or 7 (female-specific), reproduced as given. **Curation caveat:** the review attributes the smaller series to "Salas et al., 1990" while the retrieved *Lancet* paper is dated 1991 and describes 15 cases (PMID 1681354); the denominators differ by one. Record the frequencies with the review as the proximate source and the discrepancy noted.

### Symptom and sign frequencies with suggested HPO terms

All HPO IDs below were retrieved this session from the EBI OLS4 HPO index.

| Phenotype | n=14 series | n=55 series | Type | HPO term (retrieved) |
|---|---|---|---|---|
| Fever | 100% (14/14) | 92.7% (51/55) | Sign | **HP:0001945** Fever |
| Hemorrhagic signs (any) | 92.9% (13/14) | not reported | Sign | (composite; see specific terms) |
| Prostration | 78.6% (11/14) | — | Symptom | no exact HPO match retrieved; nearest retrieved concept **HP:0033834** Malaise |
| Malaise | — | 74.5% (41/55) | Symptom | **HP:0033834** Malaise |
| Dehydration | 71.4% (10/14) | 29.1% (16/55) | Sign | **HP:0001944** Dehydration |
| Pharyngitis | 71.4% (10/14) | 12.7% (7/55) | Sign | **HP:0025439** Pharyngitis |
| Arthralgia | 64.3% (9/14) | 52.7% (29/55) | Symptom | **HP:0002829** Arthralgia |
| Headache | 64.3% (9/14) | 58.2% (32/55) | Symptom | **HP:0002315** Headache |
| Somnolence / stupor | 64.3% (9/14) | 10.9% (6/55) | Neuro sign | **HP:0002329** Drowsiness (OLS returned no exact "Somnolence" label; HP:0001262 "Excessive daytime somnolence" is the alternative — choose deliberately) |
| Bleeding gums | 61.5% (8/13) | 52.7% (29/55) | Sign | **HP:0000225** Gingival bleeding |
| Menorrhagia (female patients) | 57.1% (4/7) | not reported | Sign | **HP:0000132** Menorrhagia |
| Conjunctivitis | 50% (7/14) | 14.5% (8/55) | Sign | **HP:0000509** Conjunctivitis |
| Diarrhea | 50% (7/14) | 27.3% (15/55) | Symptom | **HP:0002014** Diarrhea |
| Cough | 42.9% (6/14) | 20% (11/55) | Symptom | **HP:0012735** Cough |
| Nausea / vomiting | 35.7% (5/14) | nausea 13.4% (7/55); vomiting 34.5% (19/55) | Symptom | **HP:0002013** Vomiting |
| Sore throat | 35.7% (5/14) | 36.4% (20/55) | Symptom | no exact HPO term retrieved (consider HP:0025439 Pharyngitis) |
| Melena | 30.8% (4/13) | 20% (11/55) | Sign | **HP:0002249** Melena |
| Petechiae | 30.8% (4/13) | 16.4% (9/55) | Sign | **HP:0000967** Petechiae |
| Myalgia | — | 30.9% (17/55) | Symptom | **HP:0003326** Myalgia |
| Abdominal pain | 7.1% (1/14) | 30.9% (17/55) | Symptom | **HP:0002027** Abdominal pain |
| Epistaxis | 23.1% (3/13) | 12.7% (7/55) | Sign | **HP:0000421** Epistaxis |
| Hematemesis | 23.1% (3/13) | 16.4% (9/55) | Sign | **HP:0002248** Hematemesis |
| Hematuria | 23.1% (3/13) | not reported | Lab/sign | **HP:0000790** Hematuria |
| Lymphadenopathy | 21.4% (3/14) | 23.6% (13/55) | Sign | **HP:0002716** Lymphadenopathy |
| Convulsions | 7.1% (1/14) | 18.2% (10/55) | Neuro sign | **HP:0001250** Seizure |
| Facial edema | 14.3% (2/14) | — | Sign | no term retrieved |
| Tonsillar exudate | 14.3% (2/14) | 12.7% (7/55) | Sign | no term retrieved |
| Rectal bleeding | — | 9.1% (5/55) | Sign | **HP:0002239** Gastrointestinal hemorrhage (broader) |
| Hepatomegaly | 7.1% (1/14) | 5.6% (3/55) | Sign | **HP:0002240** Hepatomegaly |
| Splenomegaly | — | 1.8% (1/55) | Sign | **HP:0001744** Splenomegaly |
| Rash | 7.1% (1/14) | — | Sign | **HP:0000988** Skin rash |
| Chest pain | 7.1% (1/14) | — | Symptom | no term retrieved |
| Vertigo | 7.1% (1/14) | — | Symptom | no term retrieved |

### Laboratory abnormalities

- **Thrombocytopenia — effectively universal.** "All patients were thrombocytopenic" in the 165-case series; the review states **"Most patients present with thrombocytopenia and leukopenia"** (PMID 9502447; PMID 35579715). HPO: **HP:0001873** Thrombocytopenia.
- **Leukopenia — 85.7%** of the 165-case series (PMID 9502447). HPO: **HP:0001882** Decreased total leukocyte count (OLS returned no term labelled exactly "Leukopenia"; verify synonym mapping before loading).
- **Quantitative values are not available.** The 2022 review explicitly gives no numeric platelet, leukocyte or transaminase values, and states: **"The platelet count has no relationship to the clinical outcome, and measurement of other laboratory parameters is unhelpful"** (PMID 35579715). For completeness I retrieved **HP:0031956** (Elevated circulating aspartate aminotransferase concentration) and **HP:0002615** (Hypotension) as candidate terms, but **no retrieved source documents transaminase elevation or hypotension frequencies in VHF** — do not annotate these without further evidence.
- LOINC/SNOMED-coded panel definitions for this disease were not retrieved.

### Phenotype characteristics

- **Age of onset:** not age-dependent in the developmental sense; onset follows exposure at any age, with cases recorded from **age 6** upward (PMID 1681354). Record as "any age; exposure-determined; working-age adults predominate".
- **Severity:** **variable** — the review states VHF **"usually begins as a mild nonspecific febrile illness that progresses in severity over around six days"**, and the first search result summary of this literature notes that in most patients the disease fails to progress and improves spontaneously. Severe disease involves **"melena, hematemesis, petechiae, epistaxis, and rectal bleeding as the main hemorrhagic signs"** (PMID 35579715).
- **Progression:** acute and monophasic, **not** episodic or relapsing. The 2025 review describes a three-part course: a prodromal phase (malaise and fever), then neurological and hemorrhagic symptoms, then a convalescent phase (Ortiz-Prado E, Vasconez-Gonzalez J, Becerra-Cardona DA, Farfán-Bajaña MJ, García-Cañarte S, López-Cortés A, Izquierdo-Condoy JS. *Travel Med Infect Dis*. 2025;64:102827. doi:10.1016/j.tmaid.2025.102827. **PMID 40021105**).
- **Frequency among affected individuals:** as tabulated above.

### Quality-of-life impact

**No data retrieved.** No EQ-5D, SF-36, PROMIS, WHOQOL or disease-specific PRO instrument has been applied to VHF in any source retrieved this session. What can be sourced is indirect: convalescence **"is prolonged and requires a long hospitalization"**, while **"those who survive usually recover without sequelae"** (PMID 35579715) — the latter in tension with the 2025 review's statement that the convalescent phase may involve long-term neurological conditions (PMID 40021105). Record this as a **documented evidence conflict** and a priority gap, not as a QoL annotation.

---

## 4. Genetic/Molecular Information

**Not applicable as framed.** VHF has **no causal human gene, no pathogenic variants, no modifier genes, no inheritance, no chromosomal abnormality, and no human epigenetic signature** in any source retrieved this session. The KB entry should carry explicit negative assertions for each of these fields rather than nulls, because nulls in a gene-centric schema invite the misreading that the data are merely missing.

Fields that should be populated instead, with the virus as the molecular subject:

- **Genome/agent:** negative-strand RNA virus, genus *Mammarenavirus*, clade B of the New World arenaviruses (PMID 35579715). Retrieved bibliography indicates a **bisegmented genome** with an **S segment** (nucleoprotein gene used for genotyping — the EID study sequenced the **N gene** of 21 isolates) and an **L segment** (a 2017 study title refers to "a disrupted **L-segment** intergenic region"; **PMID 28680057**). I did **not** retrieve a dedicated genome-organization source in this session, so the ambisense coding arrangement and the GPC/NP/L/Z protein inventory are **not** asserted here.
- **Viral glycoprotein structure:** "Crystal structure of Venezuelan hemorrhagic fever virus fusion glycoprotein reveals a class 1 postfusion architecture with extensive glycosylation" (*J Virol*. 2013;87(23):13070-5. **PMID 24049182**) — the title itself establishes a **class I fusion machine with extensive glycosylation** for GTOV. A 2025 paper, "Molecular organization of the New World arenavirus spike glycoprotein complex" (*Nat Microbiol*. **PMID 40781447**), extends this at the complex level; its snippet notes New World arenaviruses "all lack reliable therapeutic options."
- **Receptor:** the review states **"New World clade B arenaviruses use transferrin receptor 1 (TfR1)"** and adds that **"GTOV-TfR1 binding might be specific"** (PMID 35579715). Human gene symbol for the receptor is **TFRC** — note that I did **not** retrieve the HGNC record this session, so treat the symbol/HGNC ID as requiring verification before loading.
- **Viral genetic diversity (the closest analogue to "variant classification"):** two co-circulating GTOV lineages, **GTOV-1 and GTOV-2**, were resolved by N-gene phylogeny among 27 viruses from a single farm, each lineage containing strains from both 1994 and 1997; whether these lineages differ in pathogenicity **"has not been investigated"** (EID 2011, doi:10.3201/eid1712.110393). Sequence-level comparisons across endemic and outlying localities are reported in *Virology*. 2000;266(1):189-95 (**PMID 10612673**), and the broader phylogeny in *Virus Res*. 2004;102(2):199-206 (**PMID 15084402**).
- **Allele frequency / somatic vs germline / gnomAD:** **not applicable.**

**Critical diagnostic-specificity caveat with molecular implications:** most VHF patient isolates from September 1989 to December 2006 were classified as GTOV by indirect fluorescent antibody test alone, and **"extensive cross-reactivity between PIRV and GTOV is possible"** — so **"the arenaviruses isolated from some VHF cases may be strains of PIRV"** (Pirital virus) (EID 2011). Pirital mammarenavirus is a distinct species (**NCBI Taxonomy ID 3052324**, host *Sigmodon alstoni* 134742, same *Mammarenavirus* lineage). The KB should therefore not treat "VHF case" and "GTOV infection" as strictly interchangeable for the pre-2007 case series.

---

## 5. Environmental Information

- **Infectious agent:** Guanarito mammarenavirus (**NCBI:txid3052307**) — see §2. Co-circulating congener: Pirital mammarenavirus (**NCBI:txid3052324**), human health significance of which **"has not been rigorously investigated"** (EID 2011).
- **Reservoir host:** **short-tailed cane mouse, *Zygodontomys brevicauda*** (**NCBI:txid157541**; Rodentia → Myomorpha → Muroidea → Cricetidae → Sigmodontinae → *Zygodontomys*). Secondary/incidental rodent findings: *Sigmodon alstoni* (**NCBI:txid134742**) rarely GTOV-infected; the review also reports GTOV isolation from *Sigmodon hispidus* in the initial 1991 surveillance and seropositivity in **6.3%** of *Rattus rattus* samples (PMID 35579715). **Historical correction worth recording:** *S. alstoni* was originally proposed as the probable reservoir (PMID 8395143 title: "implication of the cotton rat *Sigmodon alstoni* as the probable rodent reservoir"), but the viruses recovered from it were later assigned to Pirital virus, and the cane mouse is now the accepted GTOV reservoir (PMID 35579715; EID 2011).
- **Route of human exposure:** contact with rodent excreta; the review's abstract states GTOV **"is transmitted by contact with the excreta of its rodent reservoir."** The EID study gives the general arenavirus statement: **"It is generally accepted that humans usually become infected with arenaviruses by inhalation of virus in aerosolized droplets of saliva, respiratory secretions, urine, or blood from infected rodents or by inhalation of virus-contaminated dust particles."** Field support: arenavirus was recovered from throat swabs and/or urine in **20 of 31 (64.5%)** infected cane mice, which the authors read as showing that bodily secretions or excretions of most infected animals can transmit virus to humans (EID 2011).
- **Habitat/land-use factors:** reservoir rodents are "common in grass-dominated habitats, for example, tall grass and hedgerows adjacent to cultivated fields and areas with tall grass alongside human dwellings"; trapping sites were grassland, weedy field, road edge and crop stubble (EID 2011). Conversion of forest to agriculture favoured grassland rodents (PMID 35579715).
- **Climate/seasonality:** rainfall is heavier May–November with a dry period December–April; case peak is November–January (PMID 35579715).
- **Toxins, radiation, pollution, occupational chemicals:** **no evidence of any role**; no CTD/TOXNET/EPA-sourced factor was retrieved and none is expected for a zoonotic arenavirus.
- **Lifestyle factors (smoking, diet, alcohol, exercise):** **no retrieved evidence of any association.** The only behavioural determinants are occupational and residential (agricultural work in endemic rural areas).

---

## 6. Mechanism / Pathophysiology

**Evidence-status warning.** The dedicated retrieval pass on arenavirus molecular pathogenesis was blocked by safeguards (see the header note). What follows is built **only** from retrieved sources. Steps 1–5 and 9–10 are documented; steps 6–8 are **inferential links** that I mark as such. I have deliberately **not** imported standard arenavirus pathogenesis content (interferon antagonism by the nucleoprotein, dendritic-cell/macrophage tropism, endothelial activation, cytokine-mediated vascular leak) because I could not retrieve it this session — its absence here is a retrieval artefact and those mechanisms should be filled in from a dedicated pathogenesis source before the KB entry is considered complete.

### Ordered causal chain

1. **Chronic infection of the reservoir rodent maintains the virus in nature.** *Z. brevicauda* sustains persistent infection — "Chronic infections in individual rodents appear to be critical to the long-term maintenance of arenaviruses in nature", and experimentally inoculated cane mice "persistently shed virus in saliva, respiratory secretions, or urine through day 208 postinoculation" (EID 2011, citing its ref. 13 = Fulhorst et al., "Experimental infection of the cane mouse *Zygodontomys brevicauda* (family Muridae) with guanarito virus (Arenaviridae), the etiologic agent of Venezuelan hemorrhagic fever." *J Infect Dis*. 1999;180(4):966-9. **PMID 10479119**). This **leads to** persistent environmental contamination of rodent-occupied habitat. Prevalence rises with rodent age (26.7% in size classes I–II vs 67.6% in III–IV, Fisher p<0.01), indicating **horizontal** transmission dominates among rodents, with vertical transmission "uncommon".
2. **Human contact with contaminated secreta/excreta, chiefly during agricultural work in tall-grass habitat adjacent to fields and dwellings, results in** viral exposure at respiratory and mucosal surfaces (EID 2011; PMID 35579715). *Supporting observation, rodent-side:* GTOV was isolated from lung but not spleen or kidney in 3 antibody-negative cane mice, which the authors interpret as infection "by way of the respiratory tract" (EID 2011) — evidence that the respiratory route is operative in the reservoir, and by inference (authors' own) in humans.
3. **Virion attachment to the host cell results in receptor-mediated entry via transferrin receptor 1.** GTOV, as a clade B New World arenavirus, uses **TfR1**; the review notes GTOV–TfR1 binding "might be specific" (PMID 35579715). Entry is executed by a **class I fusion glycoprotein** with extensive glycosylation (PMID 24049182). Suggested GO biological-process labels: *receptor-mediated endocytosis of virus by host cell*, *virion attachment to host cell*, *membrane fusion* — **GO IDs were not retrieved this session and are deliberately omitted rather than guessed.**
4. **Replication and systemic dissemination lead to** a 3–12 day incubation period followed by clinical onset (incubation **"3 to 12 days"**; PMID 35579715).
5. **Systemic infection results in** the prodromal syndrome: fever, prostration, headache, arthralgia, cough, sore throat, nausea, vomiting, diarrhea — **"a mild nonspecific febrile illness that progresses in severity over around six days"** (PMID 35579715), with a concurrent **hematological lesion: thrombocytopenia (essentially universal) and leukopenia (~86%)** (PMID 9502447).
6. **[Branch A — hemorrhagic] The hematological lesion, together with presumed vascular/hemostatic dysfunction, leads to** mucosal and gastrointestinal bleeding: gingival bleeding, epistaxis, melena, hematemesis, petechiae, rectal bleeding, menorrhagia (PMID 35579715). **Inference flag:** the mechanistic link between thrombocytopenia and bleeding severity is *explicitly not* a simple dose–response — "The platelet count has no relationship to the clinical outcome" (PMID 35579715) — which implies an additional, non-platelet-count-dependent hemostatic or vascular mechanism. **That mechanism was not characterised in any source retrieved here.**
7. **[Branch B — neurological] Infection leads to** somnolence/stupor (10.9–64.3%) and convulsions (7.1–18.2%), and **"Active or recent history of convulsions worsens the prognosis"** (PMID 35579715). A pharmacological observation implies a sequestered CNS compartment: ribavirin **"cannot penetrate to neural sites"** (PMID 35579715). The arenavirus CNS disease literature is reviewed in *Handb Clin Neurol*. 2014;123:671-81 (**PMID 25015511**), which I retrieved bibliographically but could not read. **Inference flag:** whether convulsions reflect direct CNS infection, metabolic derangement, or cerebral vascular injury is **not resolved by any retrieved source**.
8. **[Branch C — fatal outcome] Progressive disease results in death, most often through pulmonary pathology:** deaths are usually due to **"diffuse pulmonary edema and hemorrhagic congestion"** (PMID 35579715). **Inference flag:** the upstream driver of pulmonary edema (capillary permeability vs cardiogenic vs hemorrhagic) is not specified in the retrieved sources.
9. **Branch D — resolution:** most patients do not progress and recover spontaneously; survivors face prolonged convalescence requiring long hospitalisation and **"usually recover without sequelae"** (PMID 35579715) — contradicted in part by PMID 40021105's report of possible long-term neurological conditions in convalescence.
10. **Host immune response:** neutralising antibodies **"usually appear too late after infection"** to be diagnostically useful early (PMID 35579715) — i.e., the humoral response lags the acute illness, which is mechanistically consistent with (and the stated rationale for) early passive-antibody and early-antiviral strategies.

### Checklist categories — status

| Category | Status from retrieved evidence |
|---|---|
| Molecular pathways | Only the entry step is sourced (TfR1-mediated entry; class I fusion). **No KEGG/Reactome pathway mapping retrieved.** |
| Cellular processes | **Not retrieved** (target cell populations, apoptosis, inflammation) |
| Protein dysfunction | Viral glycoprotein architecture sourced (PMID 24049182); no host protein dysfunction retrieved |
| Metabolic changes | **No data retrieved** |
| Immune system involvement | Only: delayed neutralising-antibody kinetics; leukopenia (PMID 35579715; PMID 9502447) |
| Tissue damage mechanisms | Only the terminal lesion: diffuse pulmonary edema and hemorrhagic congestion (PMID 35579715) |
| Biochemical abnormalities | Thrombocytopenia, leukopenia; other laboratory parameters described as "unhelpful" (PMID 35579715) |
| Epigenetic changes | **No data; none expected to be disease-specific** |
| Transcriptomics / proteomics / metabolomics / lipidomics | **No GEO, PRIDE, MetaboLights or LIPID MAPS dataset for VHF was retrieved** |
| Single-cell, spatial, multi-omics, CRISPR/RNAi screens | **None retrieved for this disease** |

### Cell types and anatomical sites implicated (terms retrieved; involvement in VHF largely inferential)

Retrieved Cell Ontology candidates for annotation **once direct evidence is obtained**: **CL:0000235** macrophage, **CL:0000451** dendritic cell, **CL:0000115** endothelial cell, **CL:0000233** platelet, **CL:0000182** hepatocyte, **CL:0000576** monocyte. **I am not asserting any of these as demonstrated GTOV targets** — no retrieved source identifies the infected cell populations in human VHF.

---

## 7. Anatomical Structures Affected

UBERON and CL identifiers below were retrieved from OLS4 this session; the **disease involvement** of each is cited to the clinical sources.

### Organ level

| Structure | UBERON | Evidence of involvement |
|---|---|---|
| **Lung** (primary cause of death) | **UBERON:0002048** | "diffuse pulmonary edema and hemorrhagic congestion" as usual cause of death (PMID 35579715) |
| Lung vasculature | **UBERON:0000102** (returned label "lung vasculature") | Inferred from hemorrhagic congestion; not directly characterised |
| **Blood / hematopoietic compartment** | **UBERON:0000178** | Universal thrombocytopenia, leukopenia (PMID 9502447) |
| **Gingiva / oral mucosa** | **UBERON:0001828** | Gingival bleeding 52.7–61.5% (PMID 35579715) |
| **Pharynx** | **UBERON:0006562** | Pharyngitis 12.7–71.4%; tonsillar exudate; sore throat (PMID 35579715) |
| **Gastrointestinal tract** | (specific UBERON ID not retrieved) | Melena 20–30.8%, hematemesis 16.4–23.1%, rectal bleeding 9.1%, diarrhea 27.3–50%, abdominal pain 7.1–30.9% (PMID 35579715) |
| **Central nervous system** | **UBERON:0001017** | Convulsions 7.1–18.2%; somnolence/stupor; prognosis worsened by convulsions (PMID 35579715) |
| **Liver** | **UBERON:0002107** | Hepatomegaly 5.6–7.1% (PMID 35579715) |
| **Spleen** | **UBERON:0002106** | Splenomegaly 1.8% (PMID 35579715) |
| **Kidney / urinary tract** | **UBERON:0002113** | Hematuria 23.1% in the small series (PMID 35579715) |
| **Blood vessels (systemic)** | **UBERON:0001981** | Petechiae 16.4–30.8%; generalised hemorrhagic diathesis (PMID 35579715) |
| **Bone marrow** | **UBERON:0002371** | **Candidate only** — plausible site of the cytopenias, but **no retrieved source examines marrow in VHF** |
| Conjunctiva | (ID not retrieved) | Conjunctivitis 14.5–50% (PMID 35579715) |
| Lymph nodes | (ID not retrieved) | Lymphadenopathy 21.4–23.6% (PMID 35579715) |
| Uterus/endometrium | (ID not retrieved) | Menorrhagia 57.1% of female patients in the small series (PMID 35579715) |

**Body systems involved:** hematological, respiratory, gastrointestinal, nervous, cardiovascular (hemorrhagic/vascular), lymphoid/immune, and — in female patients — reproductive.

### Tissue and cell level

Mucosal epithelium (oral, pharyngeal, gastrointestinal) and vascular endothelium are the sites of the clinically evident lesions; **no retrieved source identifies the infected tissue or cell populations histologically in human VHF**, and no biopsy/autopsy series was retrieved. Cell Ontology candidates are listed in §6 as candidates only.

### Subcellular level

**No data retrieved.** No GO Cellular Component annotation can be justified from the retrieved evidence. (Arenavirus replication compartments and the Z-protein budding site would be the expected content here; not retrieved.)

### Localization and lateralization

Manifestations are **systemic and bilateral/non-lateralized** (pulmonary edema is diffuse; petechiae and mucosal bleeding are generalized) (PMID 35579715). No asymmetric or unilateral feature is reported in any retrieved source.

---

## 8. Temporal Development

- **Onset:** **acute**, following an incubation period of **"3 to 12 days"** (PMID 35579715). Not congenital, not age-determined; onset is exposure-determined and clusters in working-age adults (ages recorded 6–54 and 14–54 years; PMID 1681354, PMID 10030054).
- **Progression:** illness **"usually begins as a mild nonspecific febrile illness that progresses in severity over around six days"** (PMID 35579715). The 2025 review frames three phases: prodrome (malaise, fever) → neurological and hemorrhagic phase → convalescent phase (PMID 40021105).
- **Stages:** no formal validated staging system exists for VHF in any retrieved source. The practical severity split is: non-progressing febrile illness (majority) vs progressive hemorrhagic/neurological disease (PMID 35579715).
- **Progression rate:** rapid — days, not weeks.
- **Course pattern:** **monophasic and self-limited in survivors**; not relapsing-remitting, not chronic, not progressive-degenerative. **No chronic human carriage is described** in any retrieved source (in contrast to the reservoir rodent, where shedding persists ≥208 days; EID 2011/PMID 10479119).
- **Duration:** acute phase ~6+ days to crisis; **convalescence "is prolonged and requires a long hospitalization"** (PMID 35579715). Total illness duration is **not quantified** in the retrieved literature.
- **Remission patterns:** spontaneous improvement is the norm in non-progressing cases (the majority); no treatment-induced remission data exist because no efficacious specific therapy has been tested in VHF patients.
- **Critical period for intervention:** **early.** The review states ribavirin's utility **"depends on very early treatment"**, with **"only minor positive effects"** in late disease (PMID 35579715). Combined with the facts that viremia is short-lived and neutralising antibodies appear too late, this defines a narrow early-illness window — which collides with the diagnostic reality that accurate etiological diagnosis is reached in only ~10.7% of cases (PMID 35579715). **This diagnosis-window mismatch is arguably the central actionable finding for this disease and should be surfaced prominently in the KB.**
- **Epidemic periodicity:** the eight-year surveillance summary describes **cyclic epidemics roughly every 4–5 years** (PMID 10030054). Annual trend: cases "continuous" from September 1989 through August 1992, decreasing until August 1996, then increasing again until May 1997 (PMID 35579715).

---

## 9. Inheritance and Population

### Inheritance — not applicable

Inheritance pattern, penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity and carrier frequency are **all not applicable** (infectious etiology, no causal gene). Record explicit "not applicable — infectious disease" values.

### Epidemiology

| Measure | Value | Source |
|---|---|---|
| First recognition | September 1989, Guanarito municipality, Portuguesa State | PMID 1681354; PMID 35579715 |
| First confirmed series | 15 cases, 9 deaths (**60%**), ages 6–54, all rural residents of central Venezuela | PMID 1681354 |
| Early suspected-case surveillance (1990–1991, Guanarito) | **104 suspected cases, 26 deaths**; 15 admitted and confirmed at Miguel Oraa Hospital, Guanare | PMID 35579715 |
| Hospital case series | **165 cases**, overall fatality **33.3%** "despite hospitalization and vigorous supportive care"; 92.7% febrile, 85.7% leukopenic, all thrombocytopenic; 71% male | PMID 9502447 |
| Eight-year surveillance (1989–1997) | **220 cases**, fatality **33%**; ages 14–54; Guanarito municipality and adjacent Barinas State; cyclic epidemics every 4–5 years | PMID 10030054 |
| Cumulative 1989–1997 (review's accounting) | **165 probable cases, "with only 40% confirmed by virus isolation and/or detection of seroconversion"** | PMID 35579715 |
| **Portuguesa State, Sept 1989 – Dec 2006** | **618 cases, case-fatality 23.1%**; 610 (**98.7%**) lived or worked in rural areas in Guanarito | EID 2011, doi:10.3201/eid1712.110393 |
| 2006–2021 | **"no updated data on the number of cases from 2006 to 2021"** | PMID 35579715 |
| 2021 (through epidemiological week 42) | **118 suspected cases, 36 confirmed (30.5%)** | PMID 35579715 |
| Overall case fatality | **"Overall, the case fatality rate is 33.3% or higher, depending on the early measures and treatment adopted"**; and 60% among hospitalized patients despite vigorous treatment | PMID 35579715 |

**Data-quality flag for curation:** the 165-vs-220 case counts for 1989–1997 conflict across sources (PMID 9502447/PMID 35579715 vs PMID 10030054); the review's "165 probable cases" for the whole 1989–1997 period appears to conflate the hospital series with the surveillance total. Case-fatality estimates range from **23.1%** (largest denominator, 618 cases) to **33.3%** (165-case series) to **60%** (confirmed hospitalised cases) — the spread is explained by ascertainment severity, and the KB should store all three with their denominators rather than a single pooled figure. The review attributes the absence of recent data to a poor surveillance system.

**Prevalence/incidence per 100,000:** **not computable from retrieved data.** No retrieved source provides a population denominator, and neither Orphanet (bot-blocked), WHO, CDC nor GBD figures for VHF were retrievable this session. Given ~618 cases over 17 years in a ~9,000 km² endemic zone, any per-100,000 figure should be derived only with a sourced denominator.

**Seroprevalence (a better-sourced measure of exposure):** 10.5% among family contacts of confirmed patients (1991); 3.6% in La Hoyada (1992) (PMID 35579715); 2.6% (5/195) among people near rodent-collection sites, all adults (PMID 8395143).

### Population demographics and geography

- **Geographic distribution:** **"Human VHF cases have been reported only in Portuguesa and Barinas"** states (PMID 35579715). Endemic area **"approximately 9000 km2"** in southern and southwestern Portuguesa and adjacent Barinas. The GTOV-associated **rodent** range is broader — Apure, Barinas, Cojedes, Guárico, Lara and Portuguesa (PMID 35579715) — so the reservoir's range exceeds the recognised human disease zone, which is itself a risk signal for undetected transmission.
- **Variant geography:** GTOV-1 and GTOV-2 lineages co-circulate sympatrically on a single farm, both present in 1994 and 1997 (EID 2011). No geographic partitioning of lineages is established; sequence comparisons among endemic and outlying localities are in PMID 10612673.
- **Sex ratio:** 71% male in the case series (PMID 9502447); **"Males of reproductive age represent the group with the highest risk due to occupational exposure"** (PMID 35579715). The review gives no overall sex ratio.
- **Age distribution:** working-age adults predominate; recorded range 6–54 years (PMID 1681354) and 14–54 years (PMID 10030054).
- **Ethnic/ancestry predisposition:** none reported; the distribution is occupational and geographic, not ancestral.
- **Emergence/spread risk:** the review raises the risk of spread to **Colombia and Brazil** and recommends field surveillance in Colombia and border regions; Venezuelan out-migration is described as a risk for infectious-disease spread (PMID 35579715). A 2021 letter makes the same argument (Rodríguez-Morales AJ, Bonilla-Aldana DK, Risquez A, Paniz-Mondolfi A, Suárez JA. "Should we be concerned about Venezuelan hemorrhagic fever? - A reflection on its current situation in Venezuela and potential impact in Latin America amid the migration crisis." *New Microbes New Infect*. 2021;44:100945. doi:10.1016/j.nmni.2021.100945. **PMID 34917387**), describing VHF as endemic with **"exhibiting a high lethality"** and seasonal outbreaks.

---

## 10. Diagnostics

### Clinical/laboratory tests

- **Virus isolation (culture):** the historical gold standard but **"not a practical method for GTOV diagnosis"**; antigen or nucleic-acid detection has **"replaced the use of viral culture"** (PMID 35579715).
- **Molecular detection:** **"The viral genome can be detected by PCR before neutralizing antibodies appear"**, though usefulness is limited by **"the short duration of viremia"**. Multiplex real-time qRT-PCR and TaqMan qRT-PCR are described as **"specific and sensitive"** (PMID 35579715).
- **Serology:** IgM **"can be detected rapidly, cross-reactions can occur between GTOV and other arenaviruses"**. Neutralising antibodies **"usually appear too late after infection"**, and their detection requires a BSL-4 laboratory. **ELISA and IFA using recombinant nucleoprotein "can be performed in BSL-2 laboratories"** and are used for seroepidemiological surveillance rather than etiological diagnosis (PMID 35579715). Paired samples for seroconversion are referenced; historical confirmation used virus isolation and/or seroconversion, achieved in only ~40% of probable cases (PMID 35579715).
- **Specimens:** serum is the only specimen type named in the review (PMID 35579715).
- **Analytical microarrays:** **"promising"**, but **"its cost and technical requirements limit its applicability in GTOV-endemic areas"** (PMID 35579715).
- **Routine laboratory markers:** thrombocytopenia (near-universal) and leukopenia (~86%) support the diagnosis but are non-specific; the review states the platelet count has no relationship to outcome and other laboratory parameters are unhelpful (PMID 9502447; PMID 35579715). Candidate LOINC-codable analytes: platelet count, total leukocyte count. **LOINC codes were not retrieved.**
- **Imaging, functional tests, electrophysiology, biopsy/histopathology:** **no VHF-specific data retrieved.** No RadLex/Radiopaedia imaging description, no pulmonary-function or ECG/EEG protocol, and no autopsy or biopsy series was retrievable in this session. The only pathological statement available is the cause-of-death description (diffuse pulmonary edema and hemorrhagic congestion; PMID 35579715).

### Biosafety (operationally critical)

**"GTOV, a BSL-4 pathogen, is included in group I of the priority classification by the World Health Organization"** (PMID 35579715). The review notes that because GTOV and other arenaviruses are classified as BSL-4 pathogens, diagnosis is difficult in settings without BSL-4 facilities; recombinant-NP ELISA/IFA are the BSL-2-compatible exceptions. The review does **not** state a containment level specific to routine clinical specimens. *Separately, a web-search result summarising this literature described GTOV as a CDC category A agent; I did not retrieve a primary source for that designation and flag it as unverified.*

### Genetic testing

**Not applicable.** WGS, WES, gene panels, single-gene testing, CMA, karyotyping, FISH, mtDNA testing and repeat-expansion testing have **no role** in VHF. The "sequencing" relevant to this disease is **pathogen** sequencing (e.g., N-gene genotyping used to resolve GTOV-1/GTOV-2 lineages; EID 2011) and metagenomic detection — note that a comparable metagenomic-diagnosis approach is reported for the related Sabiá virus (*Travel Med Infect Dis*. 2022; **PMID 35537676**), retrieved bibliographically only.

### Omics-based diagnostics

**None available.** No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic for VHF was retrieved.

### Clinical criteria and differential diagnosis

- **No standardized published diagnostic criteria** (no DSM/ICD-operationalized or society-guideline criteria set) were retrieved for VHF. Case classification in the literature is "suspected/probable" by clinical-epidemiological criteria versus "confirmed" by isolation and/or seroconversion (PMID 35579715).
- **Differential diagnosis — dominated by dengue.** **"Accurate etiological diagnosis is made in roughly 10.7% of cases, since physicians usually confuse the diagnosis with classical dengue or severe dengue"** (PMID 35579715). The 165-case series concluded that VHF cannot be clinically distinguished initially from dengue fever (PMID 9502447). The review gives no formal differential list; the practical differential in the endemic zone comprises dengue and severe dengue, and by extension other acute febrile/hemorrhagic syndromes. **Diagnosis in practice is "mainly clinical and epidemiological because endemic areas lack reference labs"** (PMID 35579715).
- A clinician-oriented synthesis covering several of these syndromes together is available: Frank MG, Beitscher A, Webb CM, Raabe V; NETEC SPRN Medical Countermeasures Working Group. "South American Hemorrhagic Fevers: A summary for clinicians." *Int J Infect Dis*. 2021;105:505-515. doi:10.1016/j.ijid.2021.02.046. **PMID 33610781** (retrieved citation; abstract contains no VHF-specific case or fatality figures).

### Screening of asymptomatic individuals

Not applicable in the genetic sense (no newborn, carrier or cascade screening). The analogous activities are **serosurveys** of exposed populations and **rodent surveillance** (see §13).

---

## 11. Outcome/Prognosis

- **Case fatality:** **23.1%** (618 cases, Portuguesa, 1989–2006; EID 2011); **33.3%** (165 hospitalised cases; PMID 9502447 — **"The overall fatality rate among the 165 cases was 33.3%"**); **33%** (220 cases 1989–1997; PMID 10030054); **60%** (9/15 confirmed cases in the index outbreak; PMID 1681354, PMID 35579715); the review's summary position: **"the case fatality rate is 33.3% or higher, depending on the early measures and treatment adopted"**, with 60% among hospitalised patients despite vigorous treatment (PMID 35579715).
- **Mechanism of death:** **"diffuse pulmonary edema and hemorrhagic congestion"** (PMID 35579715).
- **Survival/life expectancy:** 5- and 10-year survival framing is **not applicable** — VHF is an acute illness; survivors are not described as having reduced long-term survival in any retrieved source. No actuarial or registry-based life-expectancy data exist.
- **Prognostic factors (retrieved):**
  - **Convulsions — adverse:** **"Active or recent history of convulsions worsens the prognosis"** (PMID 35579715).
  - **Timing of care:** case fatality described as depending on "the early measures and treatment adopted" (PMID 35579715).
  - **Platelet count — NOT prognostic:** **"The platelet count has no relationship to the clinical outcome, and measurement of other laboratory parameters is unhelpful"** (PMID 35579715). This is a negative finding worth recording explicitly, since it contradicts the intuitive assumption and would otherwise be mis-annotated.
  - **No validated prognostic model, score, or prognostic biomarker** was retrieved. No FDA/BEST biomarker entry exists for this disease in retrieved sources.
- **Recovery potential:** **"those who survive usually recover without sequelae"**, after a convalescence that **"is prolonged and requires a long hospitalization"** (PMID 35579715). **Conflicting evidence:** the 2025 review describes a convalescent phase that may involve long-term neurological conditions (PMID 40021105). Record as unresolved.
- **Complications:** hemorrhage (GI, mucosal, genitourinary), dehydration, pulmonary edema, convulsions; the review does not enumerate complications beyond pulmonary edema and hemorrhage, and **does not address hearing loss** (notable because sensorineural hearing loss is a recognised sequela of Lassa fever — its status in VHF is simply **unreported** in retrieved sources, which is a genuine knowledge gap rather than a negative finding).
- **Morbidity/disability metrics:** **no GBD, WHO, ICF or disability-registry data for VHF were retrieved.** No quality-of-life instrument has been applied (see §3).

---

## 12. Treatment

**Evidence-status warning:** the dedicated therapeutics retrieval was blocked by safeguards. Everything below comes from the 2022 review plus verified bibliographic records. **There is no retrieved evidence of any controlled clinical trial of any agent in VHF patients.**

### Pharmacotherapy

- **Supportive care is the mainstay.** The review's body text lists supportive measures: **"fresh convalescent plasma, platelet concentrates, fibrinogen, vitamin K, intravenous fluids, antivirals, and oxygen therapy"** (PMID 35579715). NCIT terms retrieved: **NCIT:C15747** Supportive Care; **NCIT:C15366** Platelet Transfusion; **NCIT:C94624** Oxygen Therapy; **NCIT:C173750** Convalescent Plasma; for intravenous fluids, OLS4 returned no exact "Intravenous Fluid" label — the nearest candidate is **NCIT:C29107** ("IV Fluid"), which should be verified before loading.
- **Ribavirin** (CHEBI:63580; NCIT:C807) — nucleoside analogue. The review states: **"Ribavirin is the only licensed antiviral that has proven to be effective against arenaviral infections (e.g., Lassa virus, JUNV, MACV)"**; its benefit **"depends on very early treatment"**, with **"only minor positive effects"** in late disease; and mechanistically relevant to the neurological branch, ribavirin **"cannot penetrate to neural sites"** (PMID 35579715). **Note an internal conflict in the source itself:** the review's *abstract* states **"No antiviral therapies are available"** and describes treatment as **"only supportive analgesia and fluids"**, while the body text lists antivirals including ribavirin. The defensible KB statement is: **no antiviral is licensed or proven for VHF specifically; ribavirin is used empirically by extrapolation from other arenaviral hemorrhagic fevers, with evidence of benefit only when given very early.**
- **Convalescent/immune plasma** (NCIT:C173750): has been **"used for mitigating the severity of VHF"**, but its value is doubted because of variable **"neutralizing activity of convalescent plasma against specific circulating strains"** (PMID 35579715).
- **Favipiravir** (CHEBI:134722): **in vitro** activity against GTOV, and used in other South American hemorrhagic fevers (PMID 35579715). **No human VHF data.**
- **Amiodarone** (CHEBI:2663): repurposing candidate — compounds of this class **"have proven to be potent inhibitors of cell entry by some viruses, including GTOV, at least in in vitro assays"** (PMID 35579715). **In vitro only.**
- **Pharmacogenomics:** **no data**; no PharmGKB/CPIC entry applies to VHF treatment in retrieved sources.

### Advanced therapeutics

- **Antibody-based (preclinical):** the review describes neutralising antibodies raised in rabbits by DNA-vaccine technology that were **"shown to be effective for immunotherapy"** of GTOV infection in guinea pigs (PMID 35579715). The underlying report is: "Glycoprotein-Specific Antibodies Produced by DNA Vaccination Protect Guinea Pigs from Lethal Argentine and Venezuelan Hemorrhagic Fever." *J Virol*. 2016;90(7):3515-29. **PMID 26792737** (title retrieved; full text not read in this session).
- **Gene therapy, cell therapy, RNA therapeutics, checkpoint immunotherapy, targeted small-molecule oncology-style therapy:** **not applicable / none reported.**

### Surgical, interventional, rehabilitative

- **No surgical or interventional procedure** is indicated or reported. Management is medical and supportive.
- **Rehabilitation:** no retrieved protocol; the only relevant statement is that convalescence is prolonged and requires long hospitalisation (PMID 35579715).

### Experimental treatments / clinical trials

**No NCT identifiers were retrieved for VHF treatment**, and no clinical trial in VHF patients was identified in this session. A Japanese-language review of vaccine and antiviral development for South American hemorrhagic fever viruses exists bibliographically: *Uirusu*. 2022;72(1):7-18 (**PMID 37899233**), as does "Arenaviruses other than Lassa virus" (*Antiviral Res*. 2003; **PMID 12615305**) — neither was readable here.

### Treatment outcomes and strategy

- **Response rates:** none established — case fatality remained 33.3% in the 165-case series **"despite hospitalization and vigorous supportive care"** (PMID 9502447), and 60% among confirmed hospitalised patients (PMID 35579715). This is the clearest available statement of the limits of current management.
- **Adverse events:** **no FAERS/MedWatch or trial safety data specific to VHF treatment retrieved.**
- **Treatment algorithm:** no published algorithm, pathway or guideline for VHF was retrieved. The implicit strategy from the review is: early recognition → supportive care (fluids, blood products, oxygen) → consider ribavirin **very early** → avoid reliance on platelet count as a monitoring/prognostic parameter.
- **Combination and personalized/genotype-guided therapy:** **not applicable / no data.**

---

## 13. Prevention

### Primary prevention

- **Environmental/rodent-habitat control — the only intervention with a sourced rationale:** **"elimination of tall grass in close proximity to rural human dwellings and working areas can prevent contact with this rodent and possible GTOV infection"** (PMID 35579715). Mechanistic basis: the reservoir occupies tall grass and hedgerows adjacent to cultivated fields and dwellings (EID 2011).
- **Occupational precautions:** the review **does not** specify field PPE or work practices for agricultural workers beyond rodent control; it addresses containment only in the laboratory context (PMID 35579715). This is a gap: the risk profile (male agricultural workers, Nov–Jan planting/harvest season) implies an obvious target for occupational guidance that the retrieved literature does not supply.
- **Behavioural interventions:** none evaluated in any retrieved source.

### Immunization

**No vaccine is available.** **"Currently, there is no FDA-approved vaccine for any pathogenic arenavirus"** (PMID 35579715). Related findings, all preclinical or indirect:
- The live-attenuated **Candid#1** Junín virus vaccine is used in Argentina, but its effect against GTOV **"has not yet been investigated"** (PMID 35579715). *(An initial web-search summary asserted that an arenavirus vaccine protective against Bolivian hemorrhagic fever did not protect against Guanarito; I could not verify that claim in a primary source and do not assert it.)*
- An attenuated Machupo virus variant **"showed 88% protection of guinea pigs infected with GTOV"**, leading the review to conclude that **"a live-attenuated arenavirus vaccine can be highly effective against these pathogens"** — a conclusion the review draws from animal and modeling studies (PMID 35579715). Primary record: "An attenuated Machupo virus with a disrupted L-segment intergenic region protects guinea pigs against lethal Guanarito virus infection." *Sci Rep*. 2017. **PMID 28680057**.
- DNA-vaccination-derived glycoprotein-specific antibodies protected guinea pigs (PMID 26792737, title).

### Secondary prevention, screening and early detection

- **Surveillance is the core recommendation:** **"Surveillance of wild rodents, particularly Z. brevicauda should be conducted, and cases of human febrile illness that might be attributed to arenaviral hemorrhagic fever should be investigated"**; the review also recommends field surveillance in Colombia and border regions (PMID 35579715).
- **Diagnostic capacity-building** is implicitly a secondary-prevention priority given that accurate etiological diagnosis is reached in ~10.7% of cases and endemic areas lack reference laboratories (PMID 35579715) — and given that the therapeutic window is early.
- **Population screening programs:** none exist. **Genetic screening, carrier screening, PGD, prenatal testing and genetic counseling are all not applicable** (no heritable component).
- **Risk stratification:** no validated tool; the practical high-risk group is working-age males doing agricultural work in the endemic zone during November–January (PMID 35579715; PMID 9502447).

### Tertiary prevention and prophylaxis

- **Tertiary prevention:** supportive management of hemorrhage and dehydration (see §12); no retrieved protocol.
- **Prophylaxis:** **no pre- or post-exposure prophylaxis is established.** Given only one probable secondary human case has been reported (PMID 35579715), contact prophylaxis has little evidentiary basis.
- **Public-health/environmental interventions:** rodent-habitat modification (above); the migration-related spread risk argues for regional surveillance (PMID 35579715; PMID 34917387).

---

## 14. Other Species / Natural Disease

### Taxonomy of affected species (all IDs retrieved this session)

| Species | NCBI Taxon ID | Role |
|---|---|---|
| *Homo sapiens* | **9606** | Disease host (listed as a host on the GTOV taxonomy record) |
| *Zygodontomys brevicauda* (short-tailed cane mouse) | **157541** | **Principal reservoir**; Cricetidae → Sigmodontinae |
| *Sigmodon alstoni* (Alston's cotton rat) | **134742** | Rarely GTOV-infected; principal host of Pirital virus |
| *Rattus rattus* | (ID not retrieved) | 6.3% seropositive in sampled animals (PMID 35579715) |
| Guanarito mammarenavirus | **3052307** | Agent |
| Pirital mammarenavirus | **3052324** | Congener; host *S. alstoni* |

**Breed (VBO):** not applicable — the reservoir is a wild rodent, not a domesticated breed. No VBO identifier applies.

**Orthologous genes (NCBI Gene):** not applicable to the disease (no human causal gene). The relevant cross-species molecule is the **entry receptor TfR1/*TFRC***, whose species-specific sequence differences are the established determinant of New World arenavirus host range — but **I could not retrieve that literature this session** (blocked pass), so I state only the review's position that clade B viruses use TfR1 and that **"GTOV-TfR1 binding might be specific"** (PMID 35579715). No NCBI Gene IDs are asserted.

### Natural disease in other species

- **In the reservoir, infection is persistent and apparently non-pathogenic.** Field prevalence reached **31/64 (48.4%)** in cane mice, rising with age (26.7% in young vs 67.6% in older animals, p<0.01), with no sex difference (p=0.72); virus was recovered from throat swabs and/or urine in 64.5% of infected animals; experimentally inoculated cane mice shed virus through **day 208** post-inoculation (EID 2011; PMID 10479119). **No disease is described in the rodent host** in retrieved sources — the hallmark reservoir pattern of chronic shedding without illness.
- **Pirital virus in cotton rats:** 36/56 (64.3%) infected, prevalence high already in the youngest size class and flat across age, leading the authors to hypothesise acquisition early in life, "perhaps in utero or immediately postpartum" — explicitly a hypothesis, not a demonstrated result (EID 2011).
- **Interspecies transmission is limited:** none of 57 cane mice at the shared sites carried PIRV, and only 1 of 55 cotton rats carried GTOV, suggesting infrequent intimate contact between the species or that infected animals are rarely infectious across species (EID 2011).
- **Experimental non-reservoir mammals:** rhesus monkeys developed viremia and illness, then recovered (Tesh RB, Jahrling PB, Salas R, Shope RE. "Description of Guanarito virus (Arenaviridae: Arenavirus), the etiologic agent of Venezuelan hemorrhagic fever." *Am J Trop Med Hyg*. 1994;50(4):452-9. doi:10.4269/ajtmh.1994.50.452. **PMID 8166352**).
- **OMIA / veterinary relevance:** **no OMIA entry was retrieved**, and no naturally occurring clinical disease in companion animals or livestock is reported. Veterinary importance is **indirect** — rodent reservoir ecology, not animal morbidity.

### Comparative biology and transmission

- **Zoonotic potential: definitional.** VHF is a rodent-borne zoonosis; MONDO classifies it under **vector-borne disease** (MONDO:0100120) — a classification worth flagging, since transmission is by **direct/aerosol contact with rodent excreta**, not by an arthropod vector, making the MONDO parent arguably a misclassification to report upstream.
- **Cross-species susceptibility:** humans and rhesus macaques develop disease; the reservoir does not. Guinea pigs are susceptible to lethal infection (see §15).
- **Comparative pathology / evolutionary conservation:** the comparative framing available from retrieved sources is the clade-level grouping of South American hemorrhagic fever mammarenaviruses (Junín/Argentine, Machupo and Chapare/Bolivian, Sabiá/Brazilian, Guanarito/Venezuelan), reviewed in PMID 40021105, PMID 33610781, *BMC Microbiol*. 2024 (**PMID 38575867**, "A review of emerging health threats from zoonotic New World mammarenaviruses" — paywalled via Springer redirect, not readable), *Rev Med Virol*. 2026 (**PMID 41640223**, Chapare virus review comparing with Guanarito), and PMID 28645238 ("New World Arenavirus Biology," *Annu Rev Virol*. 2017). The 2025 review notes these diseases were first described in the late 1950s (PMID 40021105). **No cross-species mechanistic comparison was retrievable in this session.**

---

## 15. Model Organisms

**Evidence-status warning:** the dedicated animal-model retrieval was blocked by safeguards. The entries below rest on verified titles/citations plus the 2022 review's summary statements; I did not read these primary papers.

### Model types and systems

| Model | System | Evidence | Source |
|---|---|---|---|
| **Guinea pig** (mammalian, in vivo) | **The established disease model.** Paper title: "Experimental infection of guinea pigs with Venezuelan hemorrhagic fever virus (Guanarito): **a model of human disease**" | Lethal infection is implied by downstream protection studies describing "lethal Guanarito virus infection" | *Am J Trop Med Hyg*. 1996;55(1):81-8. **PMID 8702027**; lethality framing from **PMID 28680057** title |
| **Guinea pig — countermeasure testing** | Protection endpoint model | An attenuated Machupo virus variant "showed **88% protection** of guinea pigs infected with GTOV"; DNA-vaccination-derived glycoprotein-specific antibodies protected guinea pigs from lethal VHF; rabbit-derived neutralising antibodies were "shown to be effective for immunotherapy" in guinea pigs | PMID 35579715; **PMID 28680057**; **PMID 26792737** |
| **Rhesus macaque** (non-human primate) | Infection model | "Rhesus monkeys developed viremia and illness, then recovered" — i.e., **non-lethal** in this report | **PMID 8166352** |
| **Cane mouse, *Z. brevicauda*** (reservoir model) | Persistent-infection / transmission model | Inoculated animals "persistently shed virus in saliva, respiratory secretions, or urine **through day 208** postinoculation" | **PMID 10479119**, as cited in EID 2011 |
| **Cell culture** (in vitro) | Vero E6 cells used for virus assay in field studies; in vitro antiviral screening (favipiravir, amiodarone-class entry inhibitors) | — | EID 2011; PMID 35579715 |
| **Pseudotyped-virus systems** | Surrogate systems for mammarenaviruses (BSL-2-compatible) | Bibliographic only: "Pseudotyped Viruses for Mammarenavirus" | *Adv Exp Med Biol*. 2023. **PMID 36920703** |

### Genetic models

**No knockout, knock-in, transgenic, conditional or humanized host model for VHF susceptibility was retrieved**, and none would be expected in MGI/IMPC/KOMP for an infectious disease without a host genetic determinant. The genetic engineering in this field is applied to the **virus** (e.g., the attenuated Machupo variant with a disrupted L-segment intergenic region used as a protective immunogen; PMID 28680057) — I have deliberately not sought or reported methodological detail on virus engineering.

### Phenotype recapitulation and limitations

- **Guinea pig:** titled "a model of human disease" (PMID 8702027) and used with lethal endpoints; **the specific phenotypes recapitulated (hemorrhage? thrombocytopenia? pulmonary edema? neurological signs?) could not be verified in this session** because the paper was not readable. This is the single most important gap to close before the KB's model-organism annotation is loaded.
- **Rhesus macaque:** reproduces viremia and clinical illness but **recovered** in the retrieved report (PMID 8166352), so it does not model fatal human disease as described there.
- **Cane mouse:** models **reservoir persistence and shedding**, not human disease — correctly annotated as a transmission/ecology model, not a disease model.
- **General limitation applicable to all:** no retrieved model is documented to reproduce the human neurological branch (convulsions, somnolence) or the terminal pulmonary edema; and the review's note that ribavirin cannot reach neural sites (PMID 35579715) implies the CNS compartment is therapeutically and probably experimentally under-addressed.

### Resources

MGI, RGD, ZFIN, FlyBase, WormBase, SGD, IMSR, EMMA and MMRRC hold **no VHF-specific models** (none retrieved; not expected). *Z. brevicauda* and guinea-pig colonies for this work are investigator-maintained; Cellosaurus/ATCC entries for Vero E6 exist but were not retrieved. **No invertebrate, organoid or iPSC model of VHF was identified.**

---

## Summary of evidence gaps and curation flags

1. **Blocked retrieval (safeguards, `[bio]`):** molecular pathogenesis/receptor biology and therapeutics/animal-model passes were terminated. Sections 6, 12 and 15 are incomplete for that reason and should be revisited with a different retrieval route.
2. **Paywalls:** the 2022 *Archives of Virology* review was reachable only via its PMC/Europe PMC open-access copy (PMC9110938); the 2024 *BMC Microbiology* mammarenavirus review (PMID 38575867) redirected to a Springer login and could not be read.
3. **Blocked reference sites:** PubMed article pages returned cookie-consent interstitials (abstracts were obtained via the Europe PMC REST API instead); NCBI Taxonomy returned a CAPTCHA (taxon IDs obtained via UniProt's taxonomy API instead); icd.who.int and orpha.net served shell/bot-check pages, so **ICD-10/ICD-11 codes and the ORPHA code remain unverified at source** and are reported only as MONDO cross-references.
4. **Internal source conflicts to record, not resolve silently:** case counts 165 vs 220 for 1989–1997; case-fatality 23.1% vs 33.3% vs 60% (different denominators/ascertainment); the 2022 review's abstract ("No antiviral therapies are available") vs its body text (ribavirin, antivirals listed); "recover without sequelae" (PMID 35579715) vs possible long-term neurological conditions (PMID 40021105); *S. hispidus* vs *S. alstoni* in early isolation reports; review's "order Bunyavirales" vs current lineage (class Bunyaviricetes, order Hareavirales).
5. **Diagnostic-specificity caveat:** pre-2007 "GTOV" case isolates were typed largely by IFAT, and GTOV/PIRV cross-reactivity means some VHF cases may have been Pirital virus (EID 2011).
6. **Unknowns that are genuinely unstudied, not merely unretrieved:** quality-of-life/PRO data; quantitative laboratory values; hearing loss and other sequelae; histopathology/autopsy findings; any controlled trial of any therapy; per-100,000 incidence/prevalence with a population denominator; case counts for 2007–2020.
7. **Ontology housekeeping:** MeSH has no VHF descriptor and D006478's entry terms omit Venezuelan/Guanarito; MONDO places VHF under "vector-borne disease" despite non-arthropod transmission; verify HP:0001882 for "leukopenia", choose between HP:0002329 and HP:0001262 for somnolence, and between UBERON:0000102 and UBERON:0002049 for lung vasculature; NCIT has no exact "Intravenous Fluid" label. GO identifiers were not retrieved and are intentionally absent.

---

## Sources

- [de Manzione N, et al. Venezuelan hemorrhagic fever: clinical and epidemiological studies of 165 cases. Clin Infect Dis. 1998;26(2):308-13 (PMID 9502447)](https://pubmed.ncbi.nlm.nih.gov/9502447/)
- [Salas R, de Manzione N, Tesh RB, et al. Venezuelan haemorrhagic fever. Lancet. 1991;338(8774):1033-6 (PMID 1681354)](https://pubmed.ncbi.nlm.nih.gov/1681354/)
- [Salas RA, de Manzione N, Tesh R. [Venezuelan hemorrhagic fever: eight years of observation]. Acta Cient Venez. 1998;49 Suppl 1:46-51 (PMID 10030054)](https://pubmed.ncbi.nlm.nih.gov/10030054/)
- [Silva-Ramos CR, Montoya-Ruíz C, Faccini-Martínez ÁA, Rodas JD. An updated review and current challenges of Guanarito virus infection, Venezuelan hemorrhagic fever. Arch Virol. 2022;167(9):1727-38 (PMID 35579715; PMC9110938)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9110938/)
- [Milazzo ML, et al. Transmission of Guanarito and Pirital Viruses among Wild Rodents, Venezuela. Emerg Infect Dis. 2011;17(12):2209-15](https://wwwnc.cdc.gov/eid/article/17/12/11-0393_article)
- [Tesh RB, Jahrling PB, Salas R, Shope RE. Description of Guanarito virus. Am J Trop Med Hyg. 1994;50(4):452-9 (PMID 8166352)](https://pubmed.ncbi.nlm.nih.gov/8166352/)
- [Tesh RB, et al. Field studies on the epidemiology of Venezuelan hemorrhagic fever. Am J Trop Med Hyg. 1993;49(2):227-35 (PMID 8395143)](https://pubmed.ncbi.nlm.nih.gov/8395143/)
- [Ortiz-Prado E, et al. Hemorrhagic fevers caused by South American Mammarenaviruses. Travel Med Infect Dis. 2025;64:102827 (PMID 40021105)](https://pubmed.ncbi.nlm.nih.gov/40021105/)
- [Frank MG, et al. South American Hemorrhagic Fevers: A summary for clinicians. Int J Infect Dis. 2021;105:505-15 (PMID 33610781)](https://pubmed.ncbi.nlm.nih.gov/33610781/)
- [Rodríguez-Morales AJ, et al. Should we be concerned about Venezuelan hemorrhagic fever? New Microbes New Infect. 2021;44:100945 (PMID 34917387)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8666539)
- [EBI OLS4 — MONDO:0017876 term record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0017876)
- [MeSH — Hemorrhagic Fever, American (D006478)](https://www.ncbi.nlm.nih.gov/mesh/68006478)
- [MeSH lookup API — descriptor URI for Hemorrhagic Fever, American](https://id.nlm.nih.gov/mesh/lookup/descriptor?label=Hemorrhagic%20Fever,%20American&match=exact)
- [UniProt taxonomy — Guanarito mammarenavirus (NCBI:txid3052307)](https://rest.uniprot.org/taxonomy/search?query=Guanarito%20mammarenavirus&format=json&size=5)
- [UniProt taxonomy — Zygodontomys brevicauda (NCBI:txid157541)](https://rest.uniprot.org/taxonomy/search?query=Zygodontomys%20brevicauda&format=json&size=5)
- [Europe PMC REST API — core records for the citations above](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:9502447&resultType=core&format=json)
- [PubMed listing — "Venezuelan hemorrhagic fever"](https://pubmed.ncbi.nlm.nih.gov/?term=%22Venezuelan+hemorrhagic+fever%22)
- [PubMed listing — "Guanarito virus"](https://pubmed.ncbi.nlm.nih.gov/?term=Guanarito+virus)
- [BU Research Occupational Health Program — New World Arenaviruses agent information sheet (unverified secondary source for the category A claim)](https://www.bu.edu/research/ethics-compliance/safety/rohp/agent-information-sheets/new-world-arenaviruses-junin-machupo-guanarito-and-sabia-viruses)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 35 |
| On topic | 22 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:8702027` *(abstract only)*: "a model of human disease"
  - closest text in source: "Based on these findings, the guinea pig appears to be a valid animal model of the human disease."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 68 |
| Resolved | 62 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 16 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0017876` (4 mentions) - the report calls it "Mondo"; MONDO calls it **Venezuelan hemorrhagic fever**
- `DOID:0050196` (1 mention) - the report calls it "DO"; DOID calls it **Venezuelan hemorrhagic fever**
- `UBERON:0002048` (1 mention) - the report calls it "Lung** (primary cause of death)"; UBERON calls it **lung**
- `UBERON:0000178` (1 mention) - the report calls it "Blood / hematopoietic compartment"; UBERON calls it **blood**
- `UBERON:0002113` (1 mention) - the report calls it "Kidney / urinary tract"; UBERON calls it **kidney**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001828` (1 mention) - the report calls it "Gingiva / oral mucosa"; UBERON calls it **gingiva**, and lists "gingival mucosa" among its other names
- `UBERON:0001981` (1 mention) - the report calls it "Blood vessels (systemic)"; UBERON calls it **blood vessel**
- `NCIT:C173750` (2 mentions) - the report calls it "Convalescent/immune plasma"; NCIT calls it **Convalescent Plasma**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ICD10CM`, `ORPHA`, `SCTID`, `GARD`, `Orphanet`, `EXT_ID`.