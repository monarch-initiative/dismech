---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-11T18:25:25.217024'
end_time: '2026-12-11T18:45:42.315932'
duration_seconds: 1217.1
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Papillary Intralymphatic Angioendothelioma
  mondo_id: MONDO:0018714
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Dabska tumor; Dabska tumour; PILA; malignant endothelial papillary angioendothelioma;
    papillary Endovascular angioendothelioma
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
  web_search_requests: 18
  num_turns: 102
  total_cost_usd: 6.041444499999998
  session_id: 90ee89ac-d248-4a32-8be3-8c1fb21418bb
  stop_reason: end_turn
  tool_calls: 101
  retrieval_calls: 101
  assistant_text_blocks: 2
citation_count: 22
reference_validation:
  total_references: 48
  verified: 47
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.021
  quotes_checked: 1
  quotes_valid: 1
  quotes_not_checkable: 1
  relevance_assessed: 47
  on_topic: 18
  unresolved_references:
  - DOI:10.1002/1097-0142(196909)24:3
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 40
  labels_matching: 36
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0018714
    reported_labels:
    - primary intralymphatic angioendothelioma
    - 'Monarch: "No phenotype associations listed in this record'
    ontology_label: primary intralymphatic angioendothelioma
  - term_id: NCBITaxon:9606
    reported_labels:
    - I did not look this identifier up in this session and so state the species in
      words rather than asserting a CURIE
    ontology_label: Homo sapiens
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - ORPHA:458768
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Papillary Intralymphatic Angioendothelioma
- **MONDO ID:** MONDO:0018714 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Dabska tumor; Dabska tumour; PILA; malignant endothelial papillary angioendothelioma; papillary Endovascular angioendothelioma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Papillary Intralymphatic Angioendothelioma** covering all of the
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

I'll research this disease comprehensively. Let me start by loading the web tools and searching authoritative sources.

**Scope note / interpretation:** This report covers MONDO:0018714 (primary intralymphatic angioendothelioma), i.e. papillary intralymphatic angioendothelioma (PILA) / Dabska tumour. **No causal gene is recorded for this disease in MONDO, Monarch, OMIM or Orphanet** — the Monarch Initiative record for MONDO:0018714 returns "Associated Genes: None identified" and no phenotype annotations (https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0018714). PILA is a sporadic **somatic** neoplasm, not a Mendelian disorder; the only molecular drivers reported to date are somatic/mosaic **PIK3CA** (HGNC:8975) variants and a somatic **YAP1::MAML2** fusion (HGNC:16262 / HGNC:16259), each in single published cases (PMID 36775953; PMID 40702684; PMID 40738788). Template sections that presuppose germline Mendelian inheritance (inheritance pattern, penetrance, carrier frequency, consanguinity, prenatal/newborn screening, genetic counselling for recurrence risk) are therefore **not applicable**, and I say so explicitly rather than inventing content. Where the evidence base is only case reports, I say so.

---

# Papillary Intralymphatic Angioendothelioma (Dabska Tumour) — Comprehensive Disease Report

---

## 1. Disease Information

### 1.1 Overview

Papillary intralymphatic angioendothelioma (PILA), historically "Dabska tumour", is an exceptionally rare vascular neoplasm of **intermediate biological behaviour** — locally aggressive and only rarely metastasising — defined morphologically by lymphatic-type vascular channels containing **intraluminal papillary projections lined by "hobnail" / "matchstick" endothelial cells**.

The MONDO/NCIt definition reads: *"An intermediate, rarely metastasizing blood vessel neoplasm. It is characterized by the presence of lymphatic-like vascular channels and papillary endothelial proliferation."* ([OLS4 MONDO:0018714](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018714); [NCIT:C7526](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C7526))

NCIt adds the clinical picture: *"A rare, intermediate and rarely metastasizing blood vessel neoplasm that most often affects the skin and soft tissue of the extremities and manifests as a slow-growing induration, nodule, or plaque."* ([NCIT:C7526](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C7526))

**Historical arc.** Maria Dąbska described six childhood cutaneous cases in 1969 as "malignant endovascular papillary angioendothelioma of the skin in childhood" (Dabska M, *Cancer* 1969;24(3):503–510; **PMID 5343389**; DOI 10.1002/1097-0142(196909)24:3<503::aid-cncr2820240311>3.0.co;2-l). Manivel et al. (1986) proposed that the lesion reflected *"'high' endothelial cell differentiation"* — a cell type known to interact functionally with lymphocytes, which were seen in the lesional stroma (*Hum Pathol* 1986; **PMID 3539759**). Fanburg-Smith and colleagues (1999) reported 12 cases, demonstrated a lymphatic immunophenotype, and **renamed the entity "papillary intralymphatic angioendothelioma"** (*Am J Surg Pathol* 1999;23(9); **PMID 10478659**; DOI 10.1097/00000478-199909000-00002). Their abstract states the tumours showed *"distinctive intravascular growth of well-differentiated endothelial cells presenting as a matchstick columnar configuration"* and that *"VEGFR-3 positivity supported lymphatic phenotype."*

**Current classification.** The NCI PDQ *Childhood Vascular Tumors Treatment* summary (last updated 04/17/2025) places PILA in the **2020 WHO Classification under "Intermediate (rarely metastasizing)"** vascular tumours, and in the **2018 ISSVA Classification under "Locally aggressive or borderline"** vascular tumours ([cancer.gov PDQ](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-vascular-tumors-treatment-pdq)). An earlier (4th-edition) WHO revision had already redesignated it a *"rarely metastasizing lymphatic vascular neoplasm"*, which supports lymphatic origin/differentiation ([Diagn Pathol 2013, PMC3852300](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3852300/fullTextXML); [Clin Sarcoma Res 2018, PMC5789605](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5789605/fullTextXML)).

### 1.2 Key identifiers

| Resource | Identifier | Source |
|---|---|---|
| **MONDO** | **MONDO:0018714** (primary intralymphatic angioendothelioma) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018714) |
| **NCI Thesaurus** | **NCIT:C7526** (Papillary Intralymphatic Angioendothelioma) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C7526) |
| **Orphanet** | **ORPHA:458768** | [Orphadata cross-referencing API](https://api.orphadata.com/rd-cross-referencing/orphacodes/458768?lang=en) |
| **UMLS** | C0346087 (exact) | Orphadata; MONDO xref |
| **ICD-O-3** | **9135/1** (behaviour code /1 = borderline/uncertain) | MONDO xref; NCIT:C7526 |
| **ICD-10** | **D48.1** — mapped NTBT ("narrower than targeted code") | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/458768?lang=en) |
| **ICD-11** | Foundation entity **432094068** (xref recorded in MONDO; I could not retrieve the MMS stem code — the WHO ICD-11 API returned HTTP 401) | MONDO xref |
| **MedGen** | 138037 | MONDO xref |
| **GARD** | 0021909 | MONDO xref (the GARD page itself returned HTTP 404) |
| **OMIM** | **None.** No OMIM entry; OMIM search returned HTTP 403, but Monarch/MONDO record no OMIM xref and no causal gene | [Monarch](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0018714) |
| **MeSH** | **None.** NLM MeSH explicitly returns *"The following term was not found in MeSH: Dabska"* | [NCBI MeSH](https://www.ncbi.nlm.nih.gov/mesh/?term=Dabska+tumor) |

### 1.3 Synonyms

Dabska tumor / Dąbska tumour; PILA; malignant endothelial papillary angioendothelioma; papillary endovascular angioendothelioma; endovascular papillary angioendothelioma (EPA); Dabska-type hemangioendothelioma; "hobnail hemangioendothelioma"; primary intralymphatic angioendothelioma (MONDO preferred label). (Sources: [MONDO:0018714](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018714); [NCIT:C7526](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?obo_id=NCIT:C7526); [Orphadata ORPHA:458768](https://api.orphadata.com/rd-cross-referencing/orphacodes/458768?lang=en))

### 1.4 Nature of the evidence base (individual-patient vs aggregated)

**Entirely individual-patient-derived.** There are no registry, EHR, or population-cohort datasets for PILA. All clinical knowledge derives from **single case reports and one small institutional case series** (n=12, PMID 10478659), aggregated post hoc in narrative literature reviews. A Europe PMC query across PILA/Dabska terms returned 373 records but the resource summary noted *"limited pooled outcome data. Most available information derives from individual case reports rather than large case series with standardized outcome metrics."* Disease-level aggregated resources (MONDO, NCIt, Orphanet, GARD, MedGen) carry only definitional and prevalence-class content, no phenotype or gene annotations.

---

## 2. Etiology

### 2.1 Disease causal factors

**The etiology of PILA is unknown.** Contemporary reviews state this explicitly. Debelenko et al. (2023) open their report with: *"Papillary intralymphatic angioendothelioma (PILA) is an extremely rare vascular tumor and its pathogenesis is unknown"* (*Pediatr Dev Pathol* 2023; **PMID 36775953**; DOI 10.1177/10935266231152370). McCollum & Al-Rohil (2021) state flatly: *"Currently, there are no known genetic or molecular abnormalities associated with EPAs"* (*Biology* 2021;10(11):1160; [MDPI](https://www.mdpi.com/2079-7737/10/11/1160)) — a statement that the 2023–2025 literature has begun to supersede (§4).

Three non-exclusive causal proposals exist, all based on small numbers of cases:

1. **Somatic activation of the PI3K pathway.** Debelenko et al. identified a pathogenic **PIK3CA c.1357G>A** variant at **10.6% allele fraction** in a child with PIK3CA-related overgrowth spectrum (PROS) who developed splenic PILA; their conclusion *"implicate[s] the PIK3CA pathway in PILA pathogenesis and expand[s] the phenotypic spectrum of PIK3CA-related overgrowth disorders"* (**PMID 36775953**). Segal et al. (2025) independently reported PILA *"Associated With Somatic PIK3CA Mosaicism"* and treated it with the PI3Kα-selective inhibitor alpelisib (*Pediatr Blood Cancer* 2025;72(10); **PMID 40702684**; DOI 10.1002/pbc.31927).
2. **Hippo-pathway dysregulation via YAP1 fusion.** Shen et al. (2025) reported a PILA harbouring a novel **YAP1::MAML2** fusion joining *YAP1* exon 1 (NM_032427.1) to *MAML2* exon 7 (NM_001130145.2) (*Pathology* 2025;57:799–802; **PMID 40738788**; DOI 10.1016/j.pathol.2025.04.013; [article page](https://www.pathologyjournal.rcpa.edu.au/article/S0031-3025(25)00210-7/fulltext)). This places PILA alongside retiform and composite hemangioendothelioma, where Antonescu et al. found **YAP1 rearrangements in 5/13 (38%) retiform HE and 3/11 (27%) composite HE**, with YAP1–MAML2 fusion in 5 cases (*Am J Surg Pathol* 2020; **PMID 32991341**; DOI 10.1097/PAS.0000000000001575).
3. **Origin within a pre-existing vascular/lymphatic lesion.** McCarthy et al. (1999) wrote of their bone case: *"We feel that the lesion arose in a pre-existing hemangioma, a hypothesis suggested in a few other case reports"* (*Skeletal Radiol* 1999; **PMID 10197456**). Al-Refai et al. (2023) documented PILA arising within a long-standing lymphatic/venous malformation in a 10-year-old girl with a 6-year history of right facial venous malformation (*Am J Case Rep* 2023; **PMID 37803820**; PMC10569077; DOI 10.12659/AJCR.940602).

### 2.2 Risk factors

**Genetic risk factors**
- **No germline susceptibility locus, no GWAS, no ClinVar/ClinGen disease-gene relationship exists for PILA.** Monarch returns no associated genes for MONDO:0018714.
- The **only recognised predisposing genetic context** is **mosaic PIK3CA activation (PROS)** — i.e. the tumour occurred in a patient whose somatic mosaic *PIK3CA* variant was already causing an overgrowth phenotype (**PMID 36775953**; **PMID 40702684**). This is best framed as a somatic-mosaic predisposition, not a heritable risk allele. n = 2 reported patients.
- No modifier genes identified.

**Environmental / demographic risk factors**
- **Age**: strong skew to children and young adults — *"EPA tumors are particularly rare and often present in children (75%), with only a minority occurring in adults"* ([McCollum & Al-Rohil, *Biology* 2021;10:1160](https://www.mdpi.com/2079-7737/10/11/1160)). But the age range in reported cases spans **birth to 83 years** ([Diagn Pathol 2013, PMC3852300](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3852300/fullTextXML); [PMC1555613](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1555613/fullTextXML)).
- **Sex**: no predilection — *"Without sex predilection"* (PMC3852300); *"studies have reported no clear gender preponderance"* (Biology 2021); *"There is no predilection for gender or anatomic site"* (Hinen et al., *Front Pediatr* 2020;8:573023; **PMID 33194900**; [PMC7642460](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7642460/fullTextXML)).
- **Pre-existing vascular/lymphatic anomaly**: see §2.1(3). *"Two cases had an adjacent lymphangioma, and two additional cases had clusters of lymphatic vessels adjacent to the tumor"* (literature summary surfaced in search of the PILA/lymphangioma-circumscriptum literature).
- **Not established**: chronic lymphoedema, prior radiotherapy, and trauma are recognised predisposing factors for **angiosarcoma generally**, but **I found no evidence linking them to PILA specifically.** No occupational, toxic, dietary, or infectious exposure has been associated with PILA.
- **No family history effect** has been reported; all documented cases are sporadic.

### 2.3 Protective factors

**No data.** No genetic protective variant, no dietary, lifestyle or pharmacological protective exposure has been studied in PILA. Given a worldwide literature of roughly 30–40 cases, no such study is statistically feasible. (Orphanet records **30 documented cases worldwide**, validated from PMID 21238627 — [Orphadata epidemiology API](https://api.orphadata.com/rd-epidemiology/orphacodes/458768?lang=en).)

### 2.4 Gene–environment interactions

**No data.** CTD, PheGenI and GxE resources contain no PILA entries. The nearest mechanistic analogue — timing-dependent effects of PI3K activation — is a *developmental-stage* interaction rather than a gene–environment one: in a mouse model, *"the developmental timing of p110α activation determin[es] the LM subtype"* (Martinez-Corral et al., *Nat Commun* 2020; **PMID 32513927**; DOI 10.1038/s41467-020-16496-y). Whether an analogous developmental window governs PILA formation is **untested**.

---

## 3. Phenotypes

PILA is a **localised neoplasm**, not a syndromic multi-system disease. Consequently HPO has **no disease-level annotation set** for MONDO:0018714 (Monarch: "No phenotype associations listed in this record"). The HPO terms below are my suggested mappings for the clinical features described in the primary literature; they are *not* existing curated annotations.

### 3.1 Primary presenting phenotype — cutaneous/subcutaneous mass

| Attribute | Content | Source |
|---|---|---|
| **Description** | *"an intradermal nodule or discrete superficial nodule, with slow growth, purplish, pink or bluish coloration"*; may show *"superficial ulceration and/or satellite nodules"* | *An Bras Dermatol* 2020, [PMC7175045](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7175045/fullTextXML) |
| | *"a slow-growing violaceous to erythematous nodule or plaque, that over time may become more poorly-defined with palpable projections or satellite lesions"* | Hinen et al. 2020, **PMID 33194900** |
| | *"an asymptomatic solitary plaque-like area affecting the skin and superficial soft tissue with overlying violaceous skin discoloration"* | *Biology* 2021;10:1160 |
| **Phenotype type** | Clinical sign / physical manifestation | — |
| **Size range** | **1 cm to >40 cm** (Fanburg-Smith series) | **PMID 10478659** |
| **Onset** | Congenital to late adult; predominantly childhood | §2.2 |
| **Severity** | Usually mild-to-moderate (cosmetic/mass effect); severe when large, ulcerated or deep | — |
| **Progression** | **Slow, indolent, progressive**; frequently present for months–years before diagnosis (e.g. 9-month plantar lesion in a 35-year-old woman, PMC7175045; 1-month history in a 12-year-old, [jointdrs case](https://www.jointdrs.org/full-text/1228)) | — |
| **Frequency** | Dominant presentation; dermis/subcutis of extremities is the commonest site | PMC3852300 |
| **Suggested HPO** | HP:0008069 (Neoplasm of the skin); HP:0001482 (Subcutaneous nodule); HP:0100742 (Vascular neoplasm); HP:0031459 (Soft tissue neoplasm) | [OLS4 HPO](https://www.ebi.ac.uk/ols4/api/search?q=vascular%20neoplasm&ontology=hp&rows=8) |

### 3.2 Pain

Mostly **absent**: lesions are described as "asymptomatic", "painless", "without pain or ulceration". Pain occurs chiefly with **intraosseous** disease — a 50-year-old woman presented with **knee pain** from a 1-cm subchondral distal-femoral epiphyseal lesion (*Skeletal Radiol* 2025; **PMID 38619614**). Frequency: a minority; essentially site-determined. (No validated HPO mapping offered, as the pain is non-specific.)

### 3.3 Visceral / deep phenotypes (minority)

| Site | Presentation | Source | Suggested HPO |
|---|---|---|---|
| **Spleen** | Often **asymptomatic, incidental on imaging**. A 21-year-old man had *"a mild sensation of heaviness localized to the left upper abdominal quadrant"* for 2 months with splenomegaly (lower pole 3 cm below costal margin); mass 5.8 × 6.6 cm on CT, 7.5 × 6.2 × 5.2 cm at resection | *Front Oncol* 2026, **PMID 42052447**, [full text](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2026.1801536/full) | HP:0001744 (Splenomegaly) |
| | *"Splenic papillary angioendothelioma (PILA) is a rare borderline vascular tumor that is often asymptomatic and typically identified incidentally during imaging studies"* — 5-year-old boy | *Front Oncol* 2025, **PMID 40727476** | — |
| **Bone** | Lytic/osteolytic lesion ± cortical destruction, periosteal reaction, soft-tissue invasion; may be **multifocal** (facial bones in a 1-year-old male; clavicle in a 51-year-old male) | PMC3852300; PMC5789605 | HP:0002797 (Osteolysis) |
| **Testis** | Testicular mass; first reported testicular case | PMC1555613 | — |
| **Tongue, soft tissue** | Reported deep locations | PMC3852300 | — |

### 3.4 Regional / metastatic phenotypes

- **Regional lymph node involvement.** In Dąbska's original six children, *"Three of the six patients had lymph node involvement, and one patient had distant metastasis of the tumor resulting in death"* (Hinen et al. 2020, **PMID 33194900**). A separate review of the same series records *"two regional lymph node metastases and one pulmonary metastasis"* ([jointdrs](https://www.jointdrs.org/full-text/1228)) — I report both renderings as they differ. Suggested HPO: **HP:0002716 (Lymphadenopathy)**.
- **Distant metastasis** (pulmonary; one report also lung + liver with death at 3 years post-diagnosis — [jointdrs](https://www.jointdrs.org/full-text/1228)). Rare.
- **Local invasiveness** without metastasis: *"Locally Invasive Papillary Intralymphatic Angioendothelioma…"* (**PMID 37803820**).

### 3.5 Laboratory abnormalities

**Essentially none.** In the best-characterised visceral case, *"Laboratory findings showed slight fibrinogen decrease; tumor markers were normal"* (**PMID 42052447**). There is **no diagnostic blood, urine or enzyme test** for PILA, and **no LOINC-codable disease-specific analyte**. Notably, unlike kaposiform hemangioendothelioma, **PILA is not associated with Kasabach–Merritt phenomenon** in any report I retrieved.

### 3.6 Behavioural phenotypes

**Not applicable** — no neurological or behavioural manifestations are described.

### 3.7 Quality-of-life impact

**No QoL data exist for PILA.** I found no EQ-5D, SF-36, PROMIS or disease-specific PRO study. Qualitatively, from case descriptions: the dominant burdens are (i) cosmetic/functional impact of a slow-growing violaceous cutaneous mass and of the **wide excision ± skin grafting** needed to clear it (e.g. a 12-year-old required re-excision with 2-cm margins plus skin grafting, [jointdrs](https://www.jointdrs.org/full-text/1228)); (ii) the burden of **indefinite surveillance** — *"Long-term clinical follow-up of these patients is mandatory"* (PMC7175045); and (iii) for splenic disease, the infectious risk of asplenia, which motivated **splenic autotransplantation** in one case (**PMID 42052447**) and **partial splenectomy** in another (**PMID 40727476**). These are inferences from clinical descriptions, not measured outcomes.

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

**None established.** MONDO:0018714 has **no gene association** in Monarch. There is no OMIM entry, no ClinGen gene–disease validity curation, and no gene panel for PILA. As recently as 2021 a dedicated review stated: *"Currently, there are no known genetic or molecular abnormalities associated with EPAs"* ([*Biology* 2021;10:1160](https://www.mdpi.com/2079-7737/10/11/1160)).

### 4.2 Reported somatic alterations (candidate drivers; n = 1 case each)

| Gene / event | HGNC | Variant | Origin | Allele fraction | Context | Reference |
|---|---|---|---|---|---|---|
| **PIK3CA** | HGNC:8975 | **c.1357G>A**, classified pathogenic | **Somatic / post-zygotic mosaic** | **10.6% of alleles** | Child with PIK3CA-related overgrowth spectrum (PROS); splenic PILA, 4 cm | Debelenko, Mansukhani, Remotti, *Pediatr Dev Pathol* 2023; **PMID 36775953** |
| **PIK3CA** | HGNC:8975 | "somatic PIK3CA mosaicism" (specific variant not retrievable — Letter; abstract not indexed in Europe PMC) | Somatic mosaic | n/r | Treated with alpelisib | Segal et al., *Pediatr Blood Cancer* 2025;72(10); **PMID 40702684** |
| **YAP1::MAML2 fusion** | HGNC:16262 / HGNC:16259 | *YAP1* exon 1 (NM_032427.1) :: *MAML2* exon 7 (NM_001130145.2) | Somatic structural rearrangement | n/a | Novel for PILA | Shen, Xue, Jiang, Pei, *Pathology* 2025;57:799–802; **PMID 40738788** |

**Variant classification (ACMG/AMP framing).** *PIK3CA* c.1357G>A is reported as pathogenic in the source. For somatic oncology the appropriate framework is ACMG/AMP-AMP/ASCO/CAP somatic tiering rather than germline ACMG criteria; the source paper does not assign a somatic tier. I did not retrieve a ClinVar record specific to this PILA submission.

**Allele frequency in population databases.** Activating *PIK3CA* hotspot variants are **absent or vanishingly rare as germline constitutional variants in gnomAD** by virtue of being mosaic/somatic and (at constitutional level) embryonic-lethal or syndromic; I did not retrieve a gnomAD query in this session and therefore do not state a numeric frequency.

**Functional consequence.**
- *PIK3CA* activating variants are **gain-of-function**, producing *"constitutive activation of the p110α PI3K"* (Martinez-Corral et al., **PMID 32513927**).
- The **YAP1::MAML2** fusion is a **gain-of-function transcriptional chimera**. Mechanistic work in the fusion-positive ES-2 model shows *"The YM fusion contains the N-terminal domain of YAP1…and the C-terminal domain of MAML2"*, that *"the YAP1 N-terminal domain interacts with transcriptional enhanced associate domain (TEAD) transcription factors"*, and that the fusion *"localizes to nuclear speckles, interacts with the TEAD transcription factors, and activates YAP1/TEAD-mediated transcription"* (Ni W, Yu M, Yang R, et al., *Mol Ther Oncol* 2024; **PMID 39624057**, [PMC11609529](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11609529/fullTextXML)). In retiform HE the fusion protein retains *"150 amino acids of YAP1 … while losing its C-terminal TAD domain"*, and **immunohistochemical loss of the YAP1 C-terminus** serves as a surrogate marker.

### 4.3 Germline vs somatic

All reported events are **somatic** (including post-zygotic mosaic). No germline predisposition gene is known. **Germline mosaicism, anticipation, founder effects, consanguinity and carrier frequency are all not applicable.**

### 4.4 Modifier genes

**No data.**

### 4.5 Epigenetic information

**No data.** I found no DNA-methylation, histone-modification, chromatin or methylation-classifier study of PILA in ENCODE, Roadmap, DiseaseMeth or the primary literature. (Methylation profiling is being applied to related fusion-driven soft-tissue tumours — e.g. a 2026 *Genes Chromosomes Cancer* comparative "Molecular, and Epigenetic Study" of YAP1::MAML2-positive nodular necrotizing fibroblastic sarcoma, **PMID 42543785** — but **no PILA cases have been profiled**.)

### 4.6 Chromosomal abnormalities

No recurrent aneuploidy, karyotypic abnormality or copy-number signature has been reported in PILA. The single structural event is the **t(11;11)-type cryptic YAP1–MAML2 rearrangement** (*YAP1* at 11q22, *MAML2* at 11q21) inferred from the fusion; no karyotype or FISH series exists for PILA. By contrast, in the morphologically related retiform/composite HE group, **FISH** detected YAP1 rearrangement in 38% and 27% of cases respectively (**PMID 32991341**), and composite HE additionally harbours *PTBP1::MAML2*, *EPC1::PHC2*, *HSPG2::FGFR1*, *YAP1::FOXR1*, *ACTB::MAML2* and *ARID1B::MAML2* (Linos K et al., *Genes Chromosomes Cancer* 2024; **PMID 37658696**; DOI 10.1002/gcc.23198).

---

## 5. Environmental Information

- **Environmental factors**: **none identified.** No toxicant, radiation, pollution or occupational exposure has been associated with PILA in CTD or the primary literature.
- **Lifestyle factors**: **none identified.** No smoking, diet, alcohol or exercise association. The paediatric age peak makes adult lifestyle exposures implausible as drivers for most cases.
- **Infectious agents**: **none.** Importantly, PILA is **HHV-8–negative**, which is used diagnostically to exclude Kaposi sarcoma: *"Kaposi sarcoma: HHV-8 positivity absent in PILA"* (**PMID 42052447**). No bacterial, viral, fungal or parasitic agent has been implicated.
- **The one reproducible "environmental" antecedent is a local tissue context, not an exposure**: a pre-existing haemangioma, lymphangioma or lymphatic/venous malformation at the site (**PMID 10197456**; **PMID 37803820**).

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The chain below is **largely inferential**. Steps 1–3 rest on *n* = 1–2 human cases plus model-system data from related lymphatic disorders; steps 4–8 are directly observed in human PILA tissue. I flag each.

**Branch A — PI3K/AKT/mTOR–driven (evidence: 2 human cases + strong model-organism support from PIK3CA-driven lymphatic malformation)**

1. A **post-zygotic somatic activating variant in *PIK3CA*** (e.g. c.1357G>A; HGNC:8975) arises in a lymphatic-endothelial progenitor, producing a mosaic clone. *[Demonstrated in human PILA: variant at 10.6% allele fraction, **PMID 36775953**.]*
2. This **leads to** constitutive, ligand-independent activation of **p110α and the PI3K/AKT/mTOR cascade** (GO:0043491, phosphatidylinositol 3-kinase/protein kinase B signal transduction) in those cells. *[Demonstrated for the same class of variant in lymphatic endothelium: "the somatic PIK3CA^H1047R mutation, resulting in constitutive activation of the p110α PI3K", **PMID 32513927**; inferred for PILA.]*
3. Constitutive PI3K signalling **results in** (a) **arrest of the progenitor at a late step of lymphatic-endothelial (lymphothelial) differentiation**, and (b) **cell-autonomous lymphatic endothelial cell migration and hypersprouting**. *[(a) is the authors' interpretation of their PILA case — the tumour was PROX1-positive but **D2-40/podoplanin-negative**, i.e. an endothelial precursor "arrested in the final steps of lymphothelial differentiation, in keeping with the known role of the PIK3CA-governed molecular pathway in the progression of vascular progenitors to mature endothelial cells", **PMID 36775953** — therefore **inferred, not demonstrated**. (b) is demonstrated in mouse: "PIK3CA^H1047R promotes LEC migration and lymphatic hypersprouting", **PMID 32513927**.]*
4. Proliferation of the arrested clone **leads to** formation of **ectatic, thin-walled, anastomosing lymphatic-type vascular channels**. *[Observed in human PILA tissue: "ectatic lymphatics with intraluminal papillary projections", **PMID 36775953**; "multiple delicate interconnecting vascular channels", PMC3852300.]*
5. Growth of the channels is sustained in a **VEGF-C/VEGFR-3 (FLT4)-dependent** manner (GO:0048010, VEGF receptor signaling pathway), establishing a feed-forward loop with the PI3K axis. *[Demonstrated in the PIK3CA mouse LM model: microcystic lesions "grow progressively in a vascular endothelial growth factor C (VEGF-C)-dependent manner", **PMID 32513927**. **Inferred** for PILA, but supported by the observation that **4/4 Dabska tumours are VEGFR-3–positive** by IHC (Folpe AL, Veikkola T, Valtola R, Weiss SW, *Mod Pathol* 2000;13(2); **PMID 10697276**; DOI 10.1038/modpathol.3880033).]*

**Branch B — Hippo/YAP1-driven (evidence: 1 human PILA case + mechanistic data from fusion-positive models and related hemangioendotheliomas)**

1b. A somatic **YAP1::MAML2 rearrangement** (YAP1 ex1 :: MAML2 ex7) occurs in an endothelial cell. *[Demonstrated, **PMID 40738788**.]*
2b. The chimera retains YAP1's **TEAD-binding domain** but loses YAP1's own C-terminal transactivation domain, substituting MAML2's TAD; it therefore **escapes Hippo-kinase–mediated restraint** (GO:0035329, hippo signaling) and **results in** constitutive **YAP1/TEAD-driven transcription**. *[Demonstrated in fusion-positive models: the fusion "localizes to nuclear speckles, interacts with the TEAD transcription factors, and activates YAP1/TEAD-mediated transcription", **PMID 39624057**.]*
3b. Constitutive YAP/TEAD output **leads to** upregulation of a proliferative/anti-apoptotic programme — YM depletion downregulated *LINC00707, CCN1, ITGB2, CCN2, MYC, IGFBP3, AXL* and *"reduced cell proliferation…enhanced apoptosis"* and *"altered cell cycle distribution, with reduced cells in S phase"* (**PMID 39624057**) — and is **transforming**: *"Only the cells expressing the YM fusion…developed foci"*. *[Demonstrated in vitro/xenograft; **inferred** for PILA endothelium.]*

**Convergence (both branches)**

6. The expanded endothelial population **grows intraluminally** rather than destroying the vessel, producing the defining **intravascular papillary projections with hyalinised fibrovascular cores**, lined by **"hobnail"/"matchstick" cells** whose apically placed nuclei bulge into the lumen. *[Directly observed. "Endothelial cells lining the vascular channels have a classic hobnail or matchstick appearance due to an apically placed nucleus that produces a surface bulge"; "Intravascular papillary projections with hyaline cores" (Biology 2021). Fanburg-Smith: "distinctive intravascular growth of well-differentiated endothelial cells presenting as a matchstick columnar configuration", **PMID 10478659**.]*
7. Papillae may aggregate into **rosette-like / "match-head" / glomeruloid structures**, and the lesional stroma accumulates **lymphocytes** — the observation that led Manivel et al. to propose "high endothelial cell" differentiation, since high endothelial venule cells functionally interact with lymphocytes (**PMID 3539759**). *[Observed; the "high endothelial" interpretation is a historical hypothesis, now largely displaced by the lymphatic-differentiation model.]*
8. The mass **results in** the clinical phenotype: a slow-growing violaceous dermal/subcutaneous nodule or plaque, or, in deep sites, an expanding splenic or lytic bony mass. Because proliferation is **well-differentiated, mitotically inactive and non-necrotising**, growth is indolent — *"Rare mitotic figures"*, *"no necrosis"*, Ki-67 ≈ **2%** (PMC3852300) — which **explains** the "intermediate, rarely metastasizing" behaviour. Because growth is **intralymphatic**, the principal metastatic route is **regional lymph-node spread**, with haematogenous pulmonary spread as a rare terminal event. *[Observed clinically; the route inference is mechanistically consistent with the lymphatic phenotype.]*

### 6.2 Supporting detail by category

**Molecular pathways.** PI3K–AKT–mTOR (GO:0043491); Hippo/YAP–TEAD (GO:0035329); VEGF-C/VEGFR-3 receptor signalling (GO:0048010); lymphangiogenesis (GO:0001946) and positive regulation thereof (GO:1901492). Reactome/KEGG do not contain a PILA-specific pathway entry.

**Cellular processes.** Lymphatic endothelial cell differentiation (GO:0060836) and lymphatic endothelial cell fate commitment (GO:0060838) — the proposed point of arrest; endothelial proliferation and migration; evasion of apoptosis (demonstrated for the YAP1::MAML2 fusion, **PMID 39624057**); cell-cycle progression (S-phase entry). **Mitotic activity in PILA is characteristically low** (PMC3852300), although Dąbska's original description and the testicular case noted *"many mitotic figures"* (PMC1555613) — an inconsistency in the literature worth flagging.

**Protein dysfunction.** (i) p110α — gain of function through loss of autoinhibition (helical/kinase-domain hotspots). (ii) YAP1 — a **fusion-driven gain of function/escape from regulation**: retention of the TEAD-binding domain with loss of the C-terminal TAD, replaced by MAML2's TAD. No misfolding or aggregation mechanism is described. (iii) **PROX1** (HGNC:9459) is **expressed** in PILA tumour cells (**PMID 36775953**) — i.e. retained master lymphatic transcription factor; (iv) **PDPN/podoplanin** (HGNC:29602) expression is **variable** and in one case **absent**, the basis for the differentiation-arrest hypothesis.

**Metabolic changes.** No metabolomic, lipidomic or energy-metabolism study of PILA exists. PI3K/mTOR activation would be predicted to shift cells toward anabolic/glycolytic metabolism, but this is **not demonstrated in PILA**.

**Immune system involvement.** No autoimmunity or immunodeficiency. The only immune feature is the **intralesional lymphocytic infiltrate** ("lymphocytic sprinkling", PMC1555613; stromal lymphocytes, **PMID 3539759**). Focal **CD8, CD163, CD68/KP-1** positivity was noted in the splenic case (**PMID 42052447**) — most plausibly reflecting splenic sinusoidal/macrophage background rather than tumour-intrinsic biology.

**Tissue damage mechanisms.** Local **expansile and infiltrative growth** rather than ischaemia/oxidative stress/fibrosis. In bone, the lesion produces **osteolysis with cortical destruction and soft-tissue invasion** (PMC5789605). Extensive **haemorrhage and infarction** were described in the testicular case (PMC1555613). Central **fibrous scarring** occurred in the splenic case (*"gray white to yellow fibrous scar-like area"*, **PMID 42052447**).

**Biochemical abnormalities.** No enzyme deficiency, receptor loss or ion-channel defect. The lesion is defined by **receptor/kinase gain of signal**, not loss.

**Epigenetic changes.** None studied (§4.5).

**Molecular profiling.**
- *Transcriptomics*: **no RNA-seq expression dataset for PILA in GEO/ArrayExpress** that I could retrieve. Targeted RNA sequencing has been applied diagnostically to detect the fusion (the approach used in composite HE, **PMID 37658696**).
- *Proteomics*: no PRIDE/ProteomeXchange dataset. All protein-level data are immunohistochemical.
- *Metabolomics / lipidomics*: none.
- *Genomic structural features*: single reported fusion (§4.6).
- *Single-cell / spatial transcriptomics / multi-omics / CRISPR or RNAi screens*: **no PILA data.** The closest relevant single-cell work is on PIK3CA-driven lymphatic malformation, which identified an *"immune-interacting lymphatic endothelial subtype at capillary terminals"* that drives lymphatic malformation ([PMC9884640](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9884640/)) — relevant by analogy only.

### 6.3 Suggested ontology terms for mechanism

- **Biological processes**: GO:0001946 (lymphangiogenesis); GO:1901492 (positive regulation of lymphangiogenesis); GO:0060836 (lymphatic endothelial cell differentiation); GO:0060838 (lymphatic endothelial cell fate commitment); GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction); GO:0051897 (positive regulation of PI3K/PKB signal transduction); GO:0035329 (hippo signaling); GO:0035331 (negative regulation of hippo signaling); GO:0048010 (vascular endothelial growth factor receptor signaling pathway).
- **Cell types**: CL:0002138 (endothelial cell of lymphatic vessel); CL:2000011 (dermis lymphatic vessel endothelial cell); CL:2000041 (dermis microvascular lymphatic vessel endothelial cell); CL:0009115 (lymph node lymphatic vessel endothelial cell); CL:0002139 (endothelial cell of vascular tree).

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary (most common).** Skin and superficial soft tissue. *"[T]he tumor does not show a preference for a specific anatomic site, but most of tumors involve the dermis and subcutaneous tissues of extremities (especially thigh and buttocks)"* (PMC3852300). Fanburg-Smith's 12 cases arose in dermis or subcutis of **buttocks, thigh, hand, abdomen or heel** (**PMID 10478659**). *"The distal extremities are the most common site of occurrence but may arise in other locations like the head and neck, and trunk"* (*Biology* 2021).

**Documented deep / visceral sites.** Spleen; tongue; testis; bone; deep soft tissue (PMC3852300; PMC1555613). Bone sites reported: **distal femoral epiphysis and metaphysis, clavicle (medial end), facial bones (zygoma, orbital bone, maxilla)** — the last multifocal in a 1-year-old (PMC5789605; PMC3852300). Also reported: sacrococcygeal region in a 3-year-old (*J Cancer Res Ther* 2023; **PMID 38384102**); right brachial-plexus/face region within a lymphatic–venous malformation (**PMID 37803820**).

**Secondary involvement.** **Regional lymph nodes** (commonest secondary site); **lung** (rare); **liver** (single report). (Hinen 2020, **PMID 33194900**; [jointdrs](https://www.jointdrs.org/full-text/1228))

**Body systems.** Primarily the **lymphatic/lymphoid system** and the **integumentary system**; secondarily musculoskeletal (bone), haemo-lymphoid (spleen), and reproductive (testis) when those organs are involved.

**UBERON suggestions**: UBERON:0002067 (dermis); UBERON:0002072 (hypodermis — the subcutaneous layer); UBERON:0002190 (subcutaneous adipose tissue); UBERON:0001473 (lymphatic vessel); UBERON:0002106 (spleen).

### 7.2 Tissue and cell level

- **Tissue types**: vascular/lymphatic **endothelium** within loose connective tissue; the papillary cores are **hyalinised fibrovascular (collagenous) stroma** (*"papillae with hyalinized cores"*, [jointdrs](https://www.jointdrs.org/full-text/1228)). Pericytes/smooth muscle form a supporting framework (SMA highlighted the stromal framework in the splenic case, **PMID 42052447**).
- **Cell populations targeted**: lymphatic endothelial cells with **hobnail/matchstick morphology** — *"Plump cuboidal endothelial cells with focal hobnailed or 'match-head' appearance"* (PMC3852300). **CL:0002138** (endothelial cell of lymphatic vessel) is the core cell-ontology mapping; **CL:2000011 / CL:2000041** for dermal cases. Accessory: intralesional **lymphocytes** (CL terms not assigned, as subset is uncharacterised).

### 7.3 Subcellular level

PILA has no characteristic organellar lesion. Relevant GO cellular-component localisations are inferred from the driver proteins rather than observed in the tumour: **nucleus** (YAP1::MAML2 *"localizes to nuclear speckles"*, **PMID 39624057**); **plasma membrane / cytosol** (p110α-dependent PIP3 generation); cytoplasmic **vacuolation** is described morphologically — *"frequent intracytoplasmic vacuolations"* (PMC1555613), a classic endothelial feature representing nascent lumen formation. I have not looked up and therefore do not assign specific GO:CC identifiers here.

### 7.4 Localization and lateralization

Lesions are **solitary and unilateral** in the overwhelming majority of reports (e.g. "solitary plaque-like area", *Biology* 2021). **Multifocality is rare but documented** and, where it occurs, is **regional rather than bilateral** — multifocal facial bones (left zygoma, orbital bone, right maxillary) in a 1-year-old (PMC3852300), and multifocal left clavicle (PMC5789605). **Satellite nodules** around a primary cutaneous lesion are described (PMC7175045; **PMID 33194900**). No consistent left/right asymmetry is reported.

---

## 8. Temporal Development

### 8.1 Onset

- **Age**: spans **birth to 83 years** (PMC3852300; PMC1555613), with a **marked paediatric predominance (~75% children)** ([*Biology* 2021](https://www.mdpi.com/2079-7737/10/11/1160)). One review tallied roughly **19 children and 14 adults** among ~33 reported cases (PMC3852300); another notes *"approximately 40% of tumors occur in adults."* Some lesions are **congenital** or arise within a congenital vascular anomaly.
- **Onset pattern**: **insidious and chronic.** Presentations consistently describe slow growth over months to years; visceral lesions are frequently **incidental** (**PMID 40727476**).

### 8.2 Progression

- **Staging**: **no PILA-specific staging system exists.** AJCC soft-tissue sarcoma staging is not applied in the reported cases. The only "stage-like" descriptors used are **local**, **regional nodal**, and **distant metastatic** disease. ICD-O behaviour code **/1** encodes the borderline status.
- **Progression rate**: **slow.** Supported by low proliferative index (Ki-67 ≈ 2%, PMC3852300; *"Ki-67 proliferative index was low"*, **PMID 42052447**), rare mitoses and absent necrosis.
- **Course pattern**: **progressive but indolent** if untreated; **stable/cured** after adequate excision in most. Local recurrence defines the relapsing subset — *"Local recurrence is quite common"* (*Biology* 2021); *"the local recurrence rate was approximately 10–15%, largely depending on the adequacy of surgical margins"* (**PMID 42052447**, a case-report literature review; treat this figure as an estimate, not a registry statistic).
- **Duration**: effectively **self-limited once resected**; lifelong surveillance is nonetheless advised.

### 8.3 Patterns

- **Remission**: **treatment-induced only** — by complete excision. **No spontaneous regression of PILA has been reported** (in contrast to infantile haemangioma). Two non-surgical partial responses are on record in the broader vascular-tumour literature: *"one patient received sirolimus, and another patient received interferon; the lesions of both patients shrank within the first year of follow-up"* (surfaced in the childhood-vascular-tumour literature search; attribution is indirect and should be re-verified against the primary case report).
- **Recurrence timing**: documented within months — an intraosseous lesion recurred/persisted such that *"6 months later, after local recurrence or tumor persistence, a wide tumor resection"* was performed (**PMID 38619614**); a composite-HE comparator recurred at 40 months (**PMID 37658696**).
- **Critical periods / windows for intervention**: the clinically decisive window is **at first excision** — margin adequacy is the dominant determinant of recurrence (**PMID 42052447**; *Biology* 2021). For the PI3K branch, the mouse model shows a **developmental window**: *"the developmental timing of p110α activation determin[es] the LM subtype"* (**PMID 32513927**) — relevant to pathogenesis, not to clinical intervention in PILA.
- **Follow-up duration demonstrating cure**: 7 years disease-free after intraosseous resection (**PMID 38619614**); 1–17 years with *"no recurrences, metastases, or residual disease"* in 8 of Fanburg-Smith's 12 cases (**PMID 10478659**); 50 months and 24 months in two intraosseous cases (PMC3852300).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

| Measure | Value | Source |
|---|---|---|
| **Point prevalence** | **<1 / 1,000,000** (Orphanet prevalence class, worldwide) | [Orphadata epidemiology, ORPHA:458768](https://api.orphadata.com/rd-epidemiology/orphacodes/458768?lang=en) |
| **Documented cases worldwide** | **30** (Orphanet, validated from PMID 21238627) | same |
| **Literature counts** | *"Only approximately 33, predominantly pediatric cases have been described in the literature"* (2013); *"Less than 40 cases of PILA have been described"* (2018); *"Less than 40 PILA cases have been reported"* | PMC3852300; PMC5789605; [jointdrs](https://www.jointdrs.org/full-text/1228) |
| **Incidence** | **Not estimable.** No incidence rate has ever been published; PILA does not appear as a distinct histology in SEER or any national cancer registry I could identify | — |
| **Intraosseous subset** | Extraordinarily rare — only **3–4 cases** in bone worldwide as of 2018–2025 | PMC5789605; **PMID 38619614** |

### 9.2 Genetic etiology parameters

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — sporadic somatic neoplasm. Orphanet records **no type of inheritance** for ORPHA:458768 |
| Penetrance | Not applicable |
| Expressivity | Not applicable |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not reported. (**Somatic/post-zygotic mosaicism** is reported — §4.2 — which is a different phenomenon) |
| Founder effects | None |
| Consanguinity | No role reported |
| Carrier frequency | Not applicable |

### 9.3 Population demographics

- **Ethnic/ancestral predisposition**: **none identified.** Cases are reported from Europe, North America, South America, the Middle East, South Asia and East Asia; the literature is too small to support any ancestry analysis.
- **Geographic distribution**: no endemic area; no regional clustering; no variant-specific geography.
- **Sex ratio**: approximately **1:1.** Multiple independent sources state no sex predilection (PMC3852300; PMC1555613; *Biology* 2021; **PMID 33194900**). The largest series (n=12) comprised **5 men and 7 women** (**PMID 10478659**).
- **Age distribution**: bimodal-leaning-paediatric. ~75% children ([*Biology* 2021](https://www.mdpi.com/2079-7737/10/11/1160)); roughly 19 children : 14 adults in one tally (PMC3852300); full range birth–83 y; Fanburg-Smith's adult-enriched series had ages **8–59 y, mean 30 y** (**PMID 10478659**).

---

## 10. Diagnostics

### 10.1 Clinical tests

**Laboratory tests.** No diagnostic laboratory test exists. Routine bloods and tumour markers are typically normal (**PMID 42052447**). No LOINC-codable PILA-specific assay.

**Biomarkers.** No circulating or soluble biomarker. The only biomarkers are **tissue-based immunohistochemical** (below) and, newly, **molecular** (fusion / *PIK3CA* variant). None appears on the FDA Biomarker Qualification list for this indication.

**Imaging.**
- *Ultrasound/CT (soft tissue, spleen)*: *"solitary, well-circumscribed, slightly lobulated hypodense mass"* — 5.8 × 6.6 cm splenic lesion; radiologic impression initially favoured **benign haemangioma or hamartoma** (**PMID 42052447**). *"[I]maging features often resemble those of benign splenic lesions such as hemangioma or hamartoma, leading to frequent misdiagnosis"* (same).
- *MRI (soft tissue/spleen)*: *"mixed but predominantly slightly hypointense T1 and slightly hyperintense T2 signal"* with *"markedly heterogeneous, progressive enhancement"* (**PMID 42052447**); *"heterogeneous signal intensity with internal hypointense stellate scars"* (**PMID 39626281**).
- *Radiograph/CT (bone)*: *"Lytic lesion … with cortical destruction and soft tissue invasion"*; *"Well-circumscribed radiolucent lesion, generally with sclerotic margins on CT-scan"*; periosteal reaction; may be multifocal osteolytic (PMC5789605).
- *MRI (bone)*: *"Isointense on T1-weighted"*, *"heterogeneously hyperintense on fat-saturated T2-weighted MRI and after contrast medium injection"* (PMC5789605); *"low intensity on T1-weighted images and high intensity on T2-weighted images"* ([jointdrs](https://www.jointdrs.org/full-text/1228)).
- *FDG PET/CT*: PILA can be **FDG-avid** — *"the splenic tumor showed hypodensity and increased FDG uptake with SUV max of 4"*; the authors conclude PILA *"should be included in the differential diagnosis of FDG-avid splenic lesions"* (*Clin Nucl Med* 2025; **PMID 39626281**).
- **Imaging is not diagnostic.** In the bone literature a femoral lesion was *"clinically and radiologically … felt to have an osteoid osteoma"* (**PMID 10197456**).

**Functional tests / electrophysiology.** **Not applicable** — no role in diagnosis.

**Biopsy and histopathology — the diagnostic gold standard.**

Microscopic criteria:
- *"Multiple delicate interconnecting vascular channels with papillae formation which projected into the lumen lined by atypical plumped endothelial cells"*; *"Plump cuboidal endothelial cells with focal hobnailed or 'match-head' appearance"* (PMC3852300).
- *"[T]hin-walled intercomposite vessels lined by endothelial hobnail cells, forming the characteristic intraluminal papillary projections"*; projections *"assume a focal pattern in rosettes or 'match-head'"*; *"Glomeruli-like structures may be present"*; *"Mitoses are rare and necrosis is absent"* (PMC7175045).
- *"[P]apillary projections into the lumen … covered by plump endothelial cells, some with a hobnail appearance"*, *"rare mitoses"*, *"absent necrosis"* (PMC5789605).
- Papillae have **hyalinised cores**; intralesional lymphocytes are typical.

**Immunohistochemistry panel** (the diagnostic workhorse):

| Marker | Result | Source |
|---|---|---|
| **CD31** | Positive (often strongest) | PMC3852300; **PMID 10478659**; **PMID 42052447** |
| **CD34** | Positive, often less intense than CD31 | PMC3852300; PMC1555613 |
| **ERG** | Positive | PMC5789605; **PMID 40727476**; **PMID 36775953** |
| **FLI-1** | Positive | *Biology* 2021; **PMID 36775953** |
| **von Willebrand factor / factor VIII–RAg** | Positive | **PMID 10478659**; PMC1555613; **PMID 3539759** |
| **Vimentin** | Positive | **PMID 10478659**; PMC3852300 |
| **VEGFR-3 (FLT4)** | Positive — **4/4 Dabska tumours** in the defining study | Folpe et al., **PMID 10697276** |
| **D2-40 / podoplanin** | **Variable.** Positive in many cases, *"indicative of lymphatic differentiation"* (PMC7175045; PMC5789605); in one series positive on luminal endothelium but **negative in intraluminal tumour cells** (PMC3852300); **entirely negative** in the PROS-associated case (**PMID 36775953**) |
| **PROX1** | Positive | **PMID 36775953** |
| **Caldesmon** | Positive (reported in one case) | **PMID 36775953** |
| **Ki-67** | Low, ~2% | PMC3852300; **PMID 42052447** |
| **Negative**: cytokeratin AE1/AE3, EMA, S-100, CD1a, Langerin, CD68 (in cutaneous/bone cases), SMA (tumour cells; highlights pericytes), HMB45, CD21, **HHV-8** | PMC3852300; **PMID 42052447** |

Folpe et al.'s key quote: *"Expression of VEGFR-3 is a very sensitive marker of KS, kaposiform, and Dabska-type hemangioendotheliomas, suggesting that all show at least partial lymphatic endothelial differentiation"* (**PMID 10697276**). Their full counts: VEGFR-3 positive in **23/24 Kaposi sarcoma, 8/16 angiosarcoma, 6/6 kaposiform hemangioendothelioma, 4/4 Dabska tumour, 2/13 haemangioma**.

### 10.2 Genetic testing

- **Recommended approach**: there is **no established genetic test and no diagnostic panel for PILA**; the diagnosis remains histological. Molecular testing is **adjunctive and research-grade**, pursued when (a) the morphology is ambiguous within the hemangioendothelioma spectrum, or (b) a targetable driver is sought.
- **Targeted RNA sequencing / fusion panel** is the method that detected **YAP1::MAML2** (**PMID 40738788**; methodology analogous to **PMID 37658696**). **FISH for YAP1/MAML2 break-apart** is the established alternative in retiform/composite HE (**PMID 32991341**). **Immunohistochemical loss of the YAP1 C-terminus** can serve as an ancillary surrogate for YAP1 fusion.
- **Targeted somatic hotspot sequencing of tumour tissue for *PIK3CA*** — the route that identified c.1357G>A at 10.6% VAF (**PMID 36775953**) and the mosaicism in Segal et al. (**PMID 40702684**). **Deep sequencing of affected tissue (not blood) is essential**, because mosaic variants sit far below standard germline detection thresholds.
- **WGS / WES**: no established utility in PILA; WES has been used in the related oral composite hemangioendothelioma with YAP1-MAML2 fusion ([PMC9424484](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484)).
- **Chromosomal microarray, karyotyping, mitochondrial DNA testing, repeat-expansion testing**: **no role.**
- **Single-gene germline testing**: **no role** — there is no germline PILA gene.

### 10.3 Omics-based diagnostics

RNA sequencing is used for **fusion detection** only (above). **Proteomics, metabolomics, epigenomics and liquid biopsy have no reported role** in PILA diagnosis; no circulating tumour DNA study exists.

### 10.4 Clinical criteria and differential diagnosis

**No formal diagnostic criteria (no society guideline, DSM/ICD algorithm) exist.** Diagnosis = characteristic histology (intravascular hobnail papillae with hyaline cores) + endothelial IHC (CD31/ERG) + lymphatic markers (D2-40 and/or VEGFR-3), with exclusion of mimics.

**Differential diagnosis:**

| Mimic | Distinguishing features |
|---|---|
| **Retiform hemangioendothelioma** | *"[D]istinctive arborizing blood vessels"* / *"distinctive branching of arborizing blood vessels"*; adults rather than children; frequently YAP1-rearranged (PMC3852300; PMC5789605; *Biology* 2021) |
| **Papillary endothelial hyperplasia (Masson's lesion)** | *"Reactive endothelial proliferation secondary to vascular thrombosis"* — thrombotic material present; confined to a vessel/haematoma (PMC3852300) |
| **Angiosarcoma** | *"[S]olid sheets of anaplastic endothelial cells"* vs PILA's *"well-formed papillary structures, low mitotic activity"* (**PMID 42052447**); MYC amplification is *"a hallmark of secondary cutaneous AS"* (**PMID 42789362**) |
| **Kaposi sarcoma** | **HHV-8 positive**; spindled fascicles; lacks hobnail papillae (**PMID 42052447**) |
| **Hobnail haemangioma / targetoid haemosiderotic haemangioma** | Benign; *"central red-blue and/or brown papule surrounded by a peripheral ecchymotic ring"*; *"dilated vascular channels lined by hobnail endothelial cells, red blood cell extravasation, hemosiderin deposition"*, D2-40 positive — and it *"display[s] worrisome features on microscopic examination"* that can mimic malignancy (**PMID 39562259**; **PMID 41664184**) |
| **Epithelioid hemangioendothelioma** | Epithelioid cells in myxohyaline stroma; lacks papillae; *WWTR1::CAMTA1* / *YAP1::TFE3* |
| **Langerhans cell histiocytosis / eosinophilic granuloma** (bone mimic) | CD1a, S-100, Langerin positive — all **negative in PILA** (PMC3852300) |
| **Osteoid osteoma** (bone, radiological mimic) | PMC5789605; **PMID 10197456** |
| **Splenic mimics** | Hamartoma (CD8+), littoral cell angioma (CD31+/CD68+), SANT (triple immunophenotype CD34+/CD8−/CD31+; CD34−/CD8+/CD31+; CD34−/CD8−/CD31+), cavernous haemangioma (uniform T2 hyperintensity) — all contrasted against PILA's CD31+/CD34+/D2-40+ lymphatic phenotype (**PMID 42052447**) |

### 10.5 Screening

**No screening programme exists or is justified.** PILA's prevalence (<1/1,000,000) makes population screening impossible. There is no newborn screening, carrier screening or cascade-screening indication, because there is no heritable predisposition. The **only arguably justified targeted surveillance** is clinical/imaging attention to new or changing masses in patients with **PROS / mosaic PIK3CA disease** or with **long-standing lymphatic–venous malformations** — supported by two case reports (**PMID 36775953**; **PMID 37803820**) and therefore a **reasonable but unvalidated** practice.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

- **No survival statistics exist** — PILA has no SEER histology code usage, no registry series, and no cohort large enough for a 5- or 10-year survival estimate. Any specific percentage would be fabricated.
- **Overall prognosis is good.** *"EPA has an overall favorable prognosis, but it does have the potential for local recurrence and low-grade metastasis"*; *"In general, endovascular papillary angioendothelioma are low-grade tumors with favorable outcomes managed with surgery alone"* (StatPearls, *Endovascular Papillary Angioendothelioma*, **PMID 32965816**). *"The gold standard treatment is wide surgical excision with free margins, which presents an excellent prognosis"* (PMC7175045).
- **Disease-specific mortality is low but non-zero.** *"[O]nly one patient has died due to this lesion"* as of 1999 (**PMID 10197456**); *"[O]ne of Dabska's original 6 patients ultimately died of widespread pulmonary metastases"* (PMC1555613). A further death at 3 years with lung and liver metastases is reported ([jointdrs](https://www.jointdrs.org/full-text/1228)). **Best estimate: ≤2 disease-specific deaths in the entire world literature of ~30–40 cases.**
- **Documented disease-free follow-up**: 1–17 years in 8/12 (**PMID 10478659**); 7 years (**PMID 38619614**); 50 months, 24 months, 12 months in intraosseous cases (PMC3852300; PMC5789605); 6 months post-splenectomy (**PMID 42052447**).

### 11.2 Morbidity and function

- **No GBD, ICF or disability data** exist for PILA.
- Principal morbidity is **surgical and local**: wide excision with 2-cm margins, skin grafting, sentinel node biopsy ([jointdrs](https://www.jointdrs.org/full-text/1228)); curettage or en-bloc resection in bone (PMC3852300); **splenectomy** with its attendant lifelong infection risk — mitigated in reported cases by **splenic autotransplantation** (*"the residual uninvolved splenic parenchyma was cut into fragments of approximately 2 × 2 cm"* and autotransplanted into the omentum, **PMID 42052447**) or **partial splenectomy** (**PMID 40727476**); **orchidectomy** for testicular disease (PMC1555613).
- **No QoL instrument has been applied** (see §3.7).

### 11.3 Disease course and complications

- **Local recurrence** is the dominant complication — *"Local recurrence is quite common"* (*Biology* 2021); *"a locally aggressive … vascular lesion"* with *"propensity for local recurrence"* (**PMID 40727476**). The quoted figure of **~10–15% local recurrence, margin-dependent** comes from a 2026 case-report literature review (**PMID 42052447**) and should be regarded as an estimate.
- **Regional lymph-node metastasis** — a minority; *"Lymph-node metastases have been reported in a minority of cases, whereas distant metastasis is rare but possible"* (**PMID 42052447**).
- **Distant metastasis** — rare (lung; lung+liver).
- **Recovery potential**: excellent with complete excision; essentially no recovery pathway other than resection, as no spontaneous regression is documented.

### 11.4 Prognostic factors

| Factor | Direction | Evidence |
|---|---|---|
| **Adequacy of surgical margins** | The single strongest determinant of recurrence | **PMID 42052447**; *Biology* 2021 |
| **Lymph node involvement at presentation** | Adverse (precedes the only documented deaths) | **PMID 33194900** |
| **Deep/visceral vs superficial site** | Deep sites complicate complete excision; not independently shown to be adverse | PMC3852300 |
| **Low Ki-67 / rare mitoses / absent necrosis** | Favourable histological correlates of indolence | PMC3852300; **PMID 42052447** |
| **Molecular prognostic biomarkers** | **None validated.** Neither *PIK3CA* status nor YAP1::MAML2 has been correlated with outcome in PILA (each n=1). Note by analogy: in composite HE the **neuroendocrine variant with PTBP1::MAML2** showed *"aggressive behavior"* (**PMID 32991341**) — not transferable to PILA without data |

---

## 12. Treatment

**Overarching principle: complete surgical excision with clear margins, followed by long-term surveillance.** No randomised trial, no guideline-level recommendation, and no PILA-specific drug approval exists. Everything below is case-report-level evidence.

### 12.1 Surgical and interventional (first-line)

| Intervention | Detail | NCIT | Evidence |
|---|---|---|---|
| **Wide local excision with free margins** | *"The gold standard treatment is wide surgical excision with free margins, which presents an excellent prognosis"* (PMC7175045). *"The recommended treatment is complete wide local surgical excision to prevent metastasis"* (*Biology* 2021). *"Treatment for these lesions is surgical excision with clear margins and close follow-up, given the potential for lymph node involvement and distant metastasis"* (**PMID 33194900**). 2-cm margins + skin grafting used in a paediatric leg lesion ([jointdrs](https://www.jointdrs.org/full-text/1228)) | **NCIT:C94441** (Wide Local Excision) | Multiple case series/reports |
| **Curettage ± wider margin (bone)** | *"[C]omplete curettage seems sufficient to avoid recurrences"*, though *"no consensus has been reached as to the proper treatment of intraosseous PILA"* (PMC5789605). Outcomes: NED 12 mo, NED 50 mo, NED 24 mo (PMC3852300) | **NCIT:C15216** (Curettage Procedure) | PMC3852300; PMC5789605 |
| **En-bloc / wide tumour resection (bone)** | Used after recurrence/persistence post-cryoablation; NED at 7 years | — | **PMID 38619614** |
| **Cryoablation** | Attempted as initial therapy for a distal femoral epiphyseal lesion; **failed** — recurrence/persistence at 6 months requiring wide resection. **Cautionary evidence against ablation as definitive therapy** | — | **PMID 38619614** |
| **Splenectomy (total)** with **splenic autotransplantation** | Laparoscopic total splenectomy; residual uninvolved parenchyma fragmented ~2 × 2 cm and autotransplanted into omentum for functional preservation. No adjuvant therapy. DFS at 6 months | **NCIT:C15328** (Splenectomy) | **PMID 42052447** |
| **Partial splenectomy, transumbilical single-port laparoscopic** | *"[S]ingle-port laparoscopic partial splenectomy represents a feasible, minimally invasive approach"* balancing safety with splenic preservation (5-year-old boy) | NCIT:C15328 | **PMID 40727476** |
| **Orchidectomy** | *"Orchidectomy is the treatment of choice"* for testicular PILA | — | PMC1555613 |
| **Sentinel lymph node biopsy** | Recommended at re-excision given nodal metastatic potential | **NCIT:C15667** (Sentinel Lymph Node Biopsy) | [jointdrs](https://www.jointdrs.org/full-text/1228) |

### 12.2 Pharmacotherapy and targeted therapy

- **Alpelisib** (PI3Kα-selective inhibitor; **NCIT:C94214**, **CHEBI:231324**) — the first molecularly rationalised therapy for PILA: *"Targeted Treatment With Alpelisib for Papillary Intralymphatic Angioendothelioma Associated With Somatic PIK3CA Mosaicism"* (Segal JE, Salgado CM, Reyes-Múgica M, et al., *Pediatr Blood Cancer* 2025;72(10); **PMID 40702684**). *n* = 1; published as a Letter, and the abstract is not indexed in Europe PMC, so I cannot quote response magnitude or duration. Strong supporting rationale from PIK3CA-driven lymphatic malformation: alpelisib achieved *"a decrease of 48% in the median volume of lymphatic malformations over 6 months"* in six patients, alongside mouse data showing *"efficacy … in preventing lymphatic malformation occurrence, improving lymphatic anomalies, and extending survival"* (Delestre F, Venot Q, Bayard C, et al., *Sci Transl Med* 2021; **PMID 34613809**; DOI 10.1126/scitranslmed.abg0809).
- **Sirolimus (rapamycin)** (mTOR inhibitor; **NCIT:C1212**, **CHEBI:9168**) — not PILA-specific; used across complex vascular tumours. In the PIK3CA LM mouse model, *"Combined inhibition of VEGF-C and the PI3K downstream target mTOR using Rapamycin, but neither treatment alone, promotes regression of lesions"* (**PMID 32513927**).
- **Other agents reported in the broader borderline-vascular-tumour setting** (not PILA-validated): interferon-α, propranolol, thalidomide, sorafenib, pazopanib; *"Successful therapies have included multi-agent cytotoxic chemotherapy, immunotherapy, tyrosine kinase inhibitors and propranolol, combined with surgical resection and radiation"* (NCI PDQ Childhood Vascular Tumors context). **NCIT:C15632** (Chemotherapy). Treat these as options for unresectable/recurrent disease by extrapolation, not as PILA evidence.
- **Pharmacogenomics**: no CPIC/PharmGKB guideline applies to PILA. Alpelisib's principal clinical toxicity consideration is **hyperglycaemia** (on-target PI3Kα inhibition); I did not retrieve a FAERS or label-level adverse-event dataset in this session and therefore do not enumerate rates.

### 12.3 Radiotherapy

Mentioned as part of multimodal therapy for aggressive vascular tumours (**NCIT:C15313**, Radiation Therapy) but **no PILA case series demonstrates benefit**, and no reported PILA case received adjuvant radiotherapy as standard. In the two visceral cases with the fullest treatment detail, *"No adjuvant chemotherapy or radiotherapy was administered"* (**PMID 42052447**).

### 12.4 Advanced therapeutics

**Gene therapy, cell therapy, CAR-T, RNA-based therapy, checkpoint inhibitors: none reported, none in trial for PILA.** The only forward-looking targeted concept beyond PI3K is **YAP1/TEAD inhibition**, supported by preclinical data in fusion-positive cells: *"YM-positive ES-2 cells were highly sensitive to both CA3 and VPF"* (YAP1/TEAD inhibitors), *"whereas negative control cell lines showed minimal effects"* (**PMID 39624057**). **This has never been tested in PILA.**

### 12.5 Experimental treatments / clinical trials

**No trial recruits PILA specifically.** The most relevant open study is:

- **NCT05948943 (EPIK-L1)** — *"A Two-stage Double-blind, Randomized, Placebo-controlled Study to Assess the Efficacy, Safety and Pharmacokinetics of Alpelisib in Pediatric and Adult Patients With Lymphatic Malformations Associated With a PIK3CA Mutation."* Phase II/III; **Recruiting** (verified December 2026); sponsor **Novartis**; estimated enrolment **232**; start 24 Nov 2023; primary completion est. 31 May 2028; primary outcome = radiological response at Week 24 (**≥20% reduction in target lesion volume** on MRI, blinded independent review). ([ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies/NCT05948943?format=json)) — PILA is **not** a listed condition, but a PILA patient with a documented PIK3CA mutation and lymphatic malformation phenotype might conceivably be eligible; this requires confirmation with the investigators.

### 12.6 Treatment outcomes and strategy

- **Response rates**: not estimable. Surgical cure appears to be the norm; the recurrence estimate of ~10–15% (margin-dependent) is the closest available figure (**PMID 42052447**).
- **Pragmatic algorithm** (synthesised from the case literature; **not a guideline**):
  1. Biopsy → histology + IHC panel (CD31/ERG ± CD34, D2-40, VEGFR-3, PROX1, Ki-67; HHV-8 to exclude KS).
  2. Staging imaging of the primary + regional nodes; MRI for soft tissue/bone, CT/MRI ± FDG-PET for visceral.
  3. **Complete excision with clear margins** — wide local excision (skin/soft tissue), curettage with wider margin or en-bloc resection (bone), partial/total splenectomy ± autotransplantation (spleen), orchidectomy (testis). Consider **sentinel lymph node biopsy**.
  4. Re-excise if margins involved.
  5. **Reserve systemic therapy** for unresectable, multifocal, recurrent or metastatic disease → send tissue for **targeted RNA fusion panel + deep *PIK3CA* hotspot sequencing**; if PIK3CA-mutant, consider **alpelisib**; if YAP1-fused, no validated therapy (sirolimus empirically).
  6. **Indefinite clinical and imaging surveillance** — e.g. ultrasound/CT every 3 months in the splenic case (**PMID 42052447**).
- **Combination therapy**: no PILA data. The mouse LM model supports **VEGF-C blockade + mTOR inhibition** combined rather than either alone (**PMID 32513927**) — hypothesis-generating only.
- **Personalised medicine**: PILA is at the very beginning of this transition. As of 2021 the field held that *"there are no known genetic or molecular abnormalities associated with EPAs"*; by 2023–2025 two actionable axes (PI3K, Hippo/YAP) had each been reported once, and one patient had been treated on the basis of genotype.

---

## 13. Prevention

**Primary prevention: none exists and none is biologically plausible** at present. PILA arises from an unpredictable somatic event; there is no modifiable exposure, no vaccine, no chemoprophylaxis, and no behavioural intervention with any evidence base. No USPSTF, CDC or WHO recommendation addresses PILA.

**Secondary prevention (early detection):** no population screening (prevalence <1/1,000,000). The defensible, narrowly targeted practices — each supported by case reports only, not by prospective validation — are:
- **Clinical vigilance for change in a long-standing vascular/lymphatic malformation.** PILA has been documented arising within a lymphatic/venous malformation of 6 years' standing (**PMID 37803820**) and within a pre-existing haemangioma (**PMID 10197456**). A malformation that changes in growth rate, consistency or appearance warrants biopsy.
- **Attention to new masses in patients with PROS / mosaic PIK3CA disease** (**PMID 36775953**; **PMID 40702684**).
- **Low threshold for biopsy of any slowly enlarging violaceous cutaneous nodule in a child**, given that PILA has been characterised as an *"underrecognized malignant tumor in childhood"* (Neves RI, Stevenson J, Hancey MJ, et al., *J Pediatr Surg* 2011; **PMID 21238627**; DOI 10.1016/j.jpedsurg.2010.09.046).

**Tertiary prevention (preventing complications in those affected)** — this is where the real preventive leverage lies:
- **Achieving clear margins at the index operation** is the single most effective recurrence-prevention measure (**PMID 42052447**; *Biology* 2021).
- **Avoiding ablative shortcuts** as definitive therapy — cryoablation failed in the one case where it was tried (**PMID 38619614**).
- **Long-term surveillance** for local recurrence and lymphadenopathy: *"Long-term follow-up should be performed to supervise the locoregional recurrence"* (PMC3852300); *"Long-term clinical follow-up of these patients is mandatory"* (PMC7175045).
- **Splenic preservation** (partial splenectomy or autotransplantation) to prevent post-splenectomy sepsis (**PMID 42052447**; **PMID 40727476**). Standard post-splenectomy pneumococcal/meningococcal/Hib immunisation applies to patients who do undergo total splenectomy — a general asplenia measure, not a PILA-specific one.

**Immunization:** not applicable (except post-splenectomy prophylaxis as above).

**Genetic screening / counselling:** **not applicable for recurrence risk** — there is no heritable predisposition, so carrier screening, PGD and prenatal testing have no role. Counselling may still be useful in the PROS subset to explain the **somatic-mosaic** nature of the variant and to clarify that it is **not inherited and not transmissible**.

**Public health and environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

**I could find no documented naturally occurring papillary intralymphatic angioendothelioma in any non-human species.** A targeted search for Dabska tumour in veterinary species and OMIA returned no relevant records; the search result explicitly noted that *"the search results do not contain specific information about Dabska tumor as an animal model in dogs or cats, or references to OMIA … entries for this condition in veterinary species."*

- **Taxonomy**: Disease described **only in *Homo sapiens*** (NCBITaxon:9606 — I did not look this identifier up in this session and so state the species in words rather than asserting a CURIE).
- **Breed (VBO)**: not applicable — no breed predisposition in any species.
- **Orthologous genes**: the human candidate drivers (*PIK3CA* HGNC:8975, *YAP1* HGNC:16262, *MAML2* HGNC:16259, *PROX1* HGNC:9459, *FLT4* HGNC:3767, *PDPN* HGNC:29602) are deeply conserved across vertebrates, and mouse orthologues are used in the models below. I did not retrieve NCBI Gene IDs for the non-human orthologues in this session and therefore do not list them.
- **Natural disease / veterinary relevance**: **none reported.** Canine and feline haemangiosarcoma and lymphangiosarcoma exist but are distinct entities; no PILA-analogous lesion has been described.
- **Comparative pathology**: not possible — no animal counterpart.
- **Evolutionary conservation of mechanism**: the *underlying pathways* are strongly conserved — PI3K/AKT control of lymphatic endothelial fate and the Hippo/YAP–TEAD axis are functional in mouse and in rodent/primate cell models (**PMID 32513927**; **PMID 39624057**) — even though the disease entity itself is human-only in the record.
- **Zoonotic potential / cross-species susceptibility**: **not applicable.** PILA is a non-transmissible neoplasm with no infectious agent (HHV-8 negative).

---

## 15. Model Organisms

**There is no model of PILA itself** — no mouse, zebrafish, organoid, iPSC, xenograft or immortalised cell line derived from a papillary intralymphatic angioendothelioma. No Cellosaurus PILA line, no MGI/IMPC PILA phenotype, no PDX. This is the single largest gap in the field, and it follows directly from the tumour's rarity (~30–40 cases worldwide) and from the fact that resected specimens are small and formalin-fixed.

The usable models are **pathway-surrogate models** of PILA's two candidate driver axes.

### 15.1 PI3K axis — *PIK3CA^H1047R* lymphatic endothelial mouse model

| Attribute | Detail |
|---|---|
| **Model type** | Mammalian, genetically engineered mouse; **conditional, inducible, lymphatic-endothelial-cell (LEC)-specific** activation of *Pik3ca^H1047R* |
| **Key finding** | *"Using a mouse model of PIK3CA^H1047R-driven LM, we demonstrate that both types of malformations arise due to lymphatic endothelial cell (LEC)-autonomous defects, with the developmental timing of p110α activation determining the LM subtype. In the postnatal vasculature, PIK3CA^H1047R promotes LEC migration and lymphatic hypersprouting"* |
| **Therapeutic result** | *"Combined inhibition of VEGF-C and the PI3K downstream target mTOR using Rapamycin, but neither treatment alone, promotes regression of lesions. The best therapeutic outcome for LM is thus achieved by co-inhibition of the upstream VEGF-C/VEGFR3 and the downstream PI3K/mTOR pathways."* |
| **Companion model** | A second *PIK3CA* mouse model established that **alpelisib prevents LM occurrence, improves lymphatic anomalies and extends survival**, and that alpelisib outperforms rapamycin |
| **Phenotype recapitulation vs PILA** | **Partial and indirect.** Recapitulates: LEC-autonomous lymphatic overgrowth, VEGF-C dependence, drug responsiveness. **Does NOT recapitulate**: the defining PILA histology — intravascular papillary projections with hyaline cores lined by hobnail endothelium; nodal metastatic potential; the hobnail/matchstick phenotype |
| **Limitations** | Models a **malformation**, not a neoplasm; endpoint is lesion volume, not tumour biology |
| **Research applications** | Testing PI3K/mTOR/VEGF-C-directed therapy; dissecting developmental-timing effects on lymphatic phenotype |
| **References** | Martinez-Corral I, Zhang Y, Petkova M, et al., *Nat Commun* 2020; **PMID 32513927**; DOI 10.1038/s41467-020-16496-y. Delestre F, Venot Q, Bayard C, et al., *Sci Transl Med* 2021; **PMID 34613809**; DOI 10.1126/scitranslmed.abg0809 |

### 15.2 Hippo/YAP axis — YAP1::MAML2 fusion models

| Attribute | Detail |
|---|---|
| **Model types** | *In vitro* cell lines: **ES-2** (YAP1-MAML2-positive ovarian), **Heya-8** (fusion-negative control), **H292** (CRTC1-MAML2), **RK3E** rat kidney epithelial cells (focus-formation/transformation assay), **COS7 / HEK293FT** (transfection). *In vivo*: **NOD.SCID mice** with intraperitoneal ES-2 xenografts |
| **Key findings** | Transformation: *"Only the cells expressing the YM fusion…developed foci"*. Mechanism: the fusion *"localizes to nuclear speckles, interacts with the TEAD transcription factors, and activates YAP1/TEAD-mediated transcription"*. Dependency: YM knockdown *"reduced cell proliferation…enhanced apoptosis"* and *"altered cell cycle distribution, with reduced cells in S phase"*; in vivo, *"reduction in tumor burden…decreased bioluminescence signals"* with *"decrease in cell-proliferative Ki-67-positive cells and increase in apoptotic TUNEL-positive cells"*. Targets downregulated on YM depletion: *LINC00707, CCN1, ITGB2, CCN2, MYC, IGFBP3, AXL*. Druggability: *"YM-positive ES-2 cells were highly sensitive to both CA3 and VPF"* |
| **Phenotype recapitulation vs PILA** | **Pathway-level only.** These are **not endothelial** models and produce **no vascular/papillary phenotype**. They establish that YAP1::MAML2 is oncogenic and TEAD-dependent, not that it produces PILA |
| **Limitations** | Wrong lineage (epithelial/ovarian, not lymphatic endothelial); no lymphatic morphogenesis endpoint; xenograft in immunodeficient host |
| **Reference** | Ni W, Yu M, Yang R, et al., *"The YAP1-MAML2 fusion drives tumorigenesis and sustains tumor growth"*, *Mol Ther Oncol* 2024; **PMID 39624057**; [PMC11609529](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11609529/fullTextXML) |

### 15.3 Model gaps and the model that is needed

No existing model combines (i) **lymphatic endothelial lineage**, (ii) a **PILA driver** (mosaic *PIK3CA* or YAP1::MAML2), and (iii) a readout of **intraluminal papillary/hobnail architecture**. A plausible next step — explicitly a proposal, not a published result — would be LEC-restricted, mosaic expression of YAP1::MAML2 in the existing conditional lymphatic-endothelial mouse system, or in LEC-derived organoid/microphysiological systems of the kind already applied to vascular malformation ([biorxiv microphysiological vascular malformation model](https://www.biorxiv.org/content/10.1101/2022.09.03.506415v1.full.pdf)).

### 15.4 Model databases

MGI, RGD, ZFIN, FlyBase, WormBase, SGD, IMSR, EMMA, MMRRC, IMPC, KOMP, Cellosaurus and ATCC contain **no PILA-specific model or line**. Searches for PILA models return only the pathway surrogates above.

---

## Appendix A — Consolidated ontology term suggestions

| Domain | CURIE (label) | Role in PILA |
|---|---|---|
| Disease | MONDO:0018714 (primary intralymphatic angioendothelioma) | The disease |
| Disease (NCIt) | NCIT:C7526 (Papillary Intralymphatic Angioendothelioma) | Cancer-domain equivalent |
| Phenotype | HP:0008069 (Neoplasm of the skin) | Cutaneous presentation |
| Phenotype | HP:0001482 (Subcutaneous nodule) | Subcutaneous presentation |
| Phenotype | HP:0100742 (Vascular neoplasm) | Lesion class |
| Phenotype | HP:0031459 (Soft tissue neoplasm) | Deep soft-tissue presentation |
| Phenotype | HP:0001744 (Splenomegaly) | Splenic involvement |
| Phenotype | HP:0002797 (Osteolysis) | Intraosseous involvement |
| Phenotype | HP:0002716 (Lymphadenopathy) | Regional nodal spread |
| Phenotype | HP:0001004 (Lymphedema) | Lymphatic-system context (associated anomalies) |
| Anatomy | UBERON:0002067 (dermis) | Primary site |
| Anatomy | UBERON:0002072 (hypodermis) | Primary site (subcutis) |
| Anatomy | UBERON:0002190 (subcutaneous adipose tissue) | Primary site |
| Anatomy | UBERON:0001473 (lymphatic vessel) | Site of intraluminal growth |
| Anatomy | UBERON:0002106 (spleen) | Commonest visceral site |
| Cell type | CL:0002138 (endothelial cell of lymphatic vessel) | Tumour cell of origin |
| Cell type | CL:2000011 (dermis lymphatic vessel endothelial cell) | Cutaneous cases |
| Cell type | CL:2000041 (dermis microvascular lymphatic vessel endothelial cell) | Cutaneous cases |
| Cell type | CL:0002139 (endothelial cell of vascular tree) | Broader endothelial class |
| Process | GO:0001946 (lymphangiogenesis) | Core process |
| Process | GO:1901492 (positive regulation of lymphangiogenesis) | Driver output |
| Process | GO:0060836 (lymphatic endothelial cell differentiation) | Proposed point of arrest |
| Process | GO:0060838 (lymphatic endothelial cell fate commitment) | Proposed point of arrest |
| Process | GO:0043491 (phosphatidylinositol 3-kinase/protein kinase B signal transduction) | PIK3CA branch |
| Process | GO:0051897 (positive regulation of PI3K/PKB signal transduction) | PIK3CA branch |
| Process | GO:0035329 (hippo signaling) | YAP1 branch (escaped) |
| Process | GO:0035331 (negative regulation of hippo signaling) | YAP1 branch effect |
| Process | GO:0048010 (vascular endothelial growth factor receptor signaling pathway) | VEGFR-3 axis |
| Gene | HGNC:8975 (PIK3CA) | Somatic mosaic driver |
| Gene | HGNC:16262 (YAP1) | Fusion 5′ partner |
| Gene | HGNC:16259 (MAML2) | Fusion 3′ partner |
| Gene | HGNC:9459 (PROX1) | Lymphatic TF, expressed in tumour |
| Gene | HGNC:3767 (FLT4) | VEGFR-3, diagnostic marker |
| Gene | HGNC:29602 (PDPN) | Podoplanin/D2-40, variable marker |
| Chemical | CHEBI:231324 (alpelisib) | Targeted therapy |
| Chemical | CHEBI:9168 (sirolimus) | Empirical systemic therapy |
| Intervention | NCIT:C94441 (Wide Local Excision) | Standard of care |
| Intervention | NCIT:C15216 (Curettage Procedure) | Intraosseous disease |
| Intervention | NCIT:C15328 (Splenectomy) | Splenic disease |
| Intervention | NCIT:C15667 (Sentinel Lymph Node Biopsy) | Nodal staging |
| Intervention | NCIT:C94214 (Alpelisib) | PIK3CA-directed therapy |
| Intervention | NCIT:C1212 (Sirolimus) | mTOR-directed therapy |
| Intervention | NCIT:C15313 (Radiation Therapy) | Multimodal (unvalidated in PILA) |
| Intervention | NCIT:C15632 (Chemotherapy) | Multimodal (unvalidated in PILA) |

---

## Appendix B — Key references with PMIDs

| PMID | Citation | Evidence type |
|---|---|---|
| 5343389 | Dabska M. Malignant endovascular papillary angioendothelioma of the skin in childhood. Clinicopathologic study of 6 cases. *Cancer* 1969;24(3):503–510 | Human clinical (original description) |
| 3539759 | Manivel JC, Wick MR, Swanson PE, Patterson K, Dehner LP. Endovascular papillary angioendothelioma of childhood: a vascular lesion possibly characterized by "high" endothelial cell differentiation. *Hum Pathol* 1986 | Human clinical / IHC |
| 10197456 | McCarthy EF, Lietman S, Argani P, Frassica FJ. Endovascular papillary angioendothelioma (Dabska tumor) of bone. *Skeletal Radiol* 1999 | Human clinical (first bone case) |
| 10478659 | Fanburg-Smith JC, Michal M, Partanen TA, Alitalo K, Miettinen M. Papillary intralymphatic angioendothelioma (PILA): a report of twelve cases… *Am J Surg Pathol* 1999;23(9) | Human clinical series (largest, n=12) |
| 10697276 | Folpe AL, Veikkola T, Valtola R, Weiss SW. VEGFR-3: a marker of vascular tumors with presumed lymphatic differentiation… *Mod Pathol* 2000;13(2) | Human IHC (70 tumours; 4/4 Dabska VEGFR-3+) |
| 21238627 | Neves RI, Stevenson J, Hancey MJ, et al. Endovascular papillary angioendothelioma (Dabska tumor): underrecognized malignant tumor in childhood. *J Pediatr Surg* 2011 | Human clinical; Orphanet's prevalence source |
| 32513927 | Martinez-Corral I, Zhang Y, Petkova M, et al. Blockade of VEGF-C signaling inhibits lymphatic malformations driven by oncogenic PIK3CA mutation. *Nat Commun* 2020 | Mouse model + human |
| 32965816 | Endovascular Papillary Angioendothelioma. *StatPearls* (2023 update) | Tertiary review |
| 32991341 | Antonescu CR, Dickson BC, Sung YS, et al. Recurrent YAP1 and MAML2 gene rearrangements in retiform and composite hemangioendothelioma. *Am J Surg Pathol* 2020 | Human molecular (24 cases, FISH) |
| 33194900 | Hinen HB, Boccuto L, Trenor CC III, Wine Lee L. Childhood Vascular Tumors. *Front Pediatr* 2020;8:573023 | Review |
| 34613809 | Delestre F, Venot Q, Bayard C, et al. Alpelisib administration reduced lymphatic malformations in a mouse model and in patients. *Sci Transl Med* 2021 | Mouse model + human (n=6) |
| 36775953 | Debelenko L, Mansukhani MM, Remotti F. Papillary intralymphatic angioendothelioma in a child with PIK3CA-related overgrowth spectrum… *Pediatr Dev Pathol* 2023 | Human molecular (first PIK3CA link in PILA) |
| 37658696 | Linos K, Dermawan JK, Pulitzer M, et al. Untying the Gordian knot of composite hemangioendothelioma: discovery of novel fusions. *Genes Chromosomes Cancer* 2024 | Human molecular (related entity) |
| 37803820 | Al-Refai R, Morrar D, Bendari A, et al. Locally invasive PILA arising within a lymphatic/venous malformation. *Am J Case Rep* 2023 | Human clinical |
| 38384102 | Sacrococcygeal mass in a 3-year-old unfolding as Dabska tumor. *J Cancer Res Ther* 2023 | Human clinical |
| 38619614 | Primary intraosseous PILA of the distal femoral epiphysis. *Skeletal Radiol* 2025 | Human clinical (7-y follow-up; cryoablation failure) |
| 39562259 | Targetoid hemosiderotic hemangioma: a review article. *Semin Diagn Pathol* 2025 | Review (differential diagnosis) |
| 39624057 | Ni W, Yu M, Yang R, et al. The YAP1-MAML2 fusion drives tumorigenesis and sustains tumor growth. *Mol Ther Oncol* 2024 | In vitro + mouse xenograft |
| 39626281 | FDG PET/CT in papillary intralymphatic angioendothelioma of the spleen. *Clin Nucl Med* 2025 | Human imaging |
| 40702684 | Segal JE, Salgado CM, Reyes-Múgica M, et al. Targeted treatment with alpelisib for PILA associated with somatic PIK3CA mosaicism. *Pediatr Blood Cancer* 2025;72(10) | Human clinical (first targeted therapy) |
| 40727476 | Transumbilical single-site laparoscopic resection of splenic papillary angioendothelioma in a pediatric patient. *Front Oncol* 2025 | Human clinical |
| 40738788 | Shen L, Xue X, Jiang T, Pei X. Papillary intralymphatic angioendothelioma with a novel YAP1::MAML2 fusion. *Pathology* 2025;57:799–802 | Human molecular (first fusion in PILA) |
| 42052447 | PILA of the spleen in a young adult: case report and literature review. *Front Oncol* 2026 | Human clinical + review |
| — (PMC3852300) | Unusual multifocal intraosseous PILA of facial bones: case report and review. *Diagn Pathol* 2013;8:160 | Human clinical + review |
| — (PMC5789605) | Intraosseous PILA: one new case and review of the literature. *Clin Sarcoma Res* 2018 | Human clinical + review |
| — (PMC7175045) | Papillary intralymphatic angioendothelioma: Dabska tumor. *An Bras Dermatol* 2020 | Human clinical + review |
| — (PMC1555613) | Dabska tumor of testis: case report with brief review. 2006 | Human clinical + review |
| — | McCollum KJ, Al-Rohil RN. Cutaneous vascular neoplasms of uncertain biological behavior. *Biology* 2021;10(11):1160 | Review |

---

## Appendix C — Explicit gaps (nothing retrievable)

The following template items have **no retrievable data for this disease**, and I have not filled them from memory: incidence rate; 5-/10-year survival; life expectancy; GBD/DALY burden; quality-of-life instrument data; allele frequencies in gnomAD for the reported somatic variants; epigenomic/methylation profiling; transcriptomic, proteomic, metabolomic or lipidomic datasets; single-cell or spatial transcriptomics; CRISPR/RNAi functional screens; modifier genes; protective factors; gene–environment interactions; infectious etiology; naturally occurring disease in non-human species; any PILA-derived cell line, organoid, PDX or genetically engineered animal model; formal diagnostic criteria; any PILA-specific clinical trial; pharmacogenomic guidance; and the ICD-11 MMS stem code (the WHO ICD-11 API required authentication).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 48 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 47 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/1097-0142(196909)24:3` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1002/1097-0142(196909)24:3`: "malignant endovascular papillary angioendothelioma of the skin in childhood"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 40 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0018714` (16 mentions) - the report calls it "primary intralymphatic angioendothelioma", "Monarch: "No phenotype associations listed in this record"; MONDO calls it **primary intralymphatic angioendothelioma**
- `NCBITaxon:9606` (1 mention) - the report calls it "I did not look this identifier up in this session and so state the species in words rather than asserting a CURIE"; NCBITaxon calls it **Homo sapiens**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0051897` (2 mentions) - the report calls it "positive regulation of PI3K/PKB signal transduction"; GO calls it **positive regulation of phosphatidylinositol 3-kinase/protein kinase B signal transduction**, and lists "positive regulation of PI3K/PKB signal transduction" among its other names
- `UBERON:0002072` (2 mentions) - the report calls it "hypodermis — the subcutaneous layer", "hypodermis"; UBERON calls it **hypodermis**, and lists "subcutaneous tissue" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0018714` - called "primary intralymphatic angioendothelioma", "Monarch: "No phenotype associations listed in this record"
- `HGNC:29602` - called "PDPN/podoplanin", "PDPN"
- `UBERON:0002072` - called "hypodermis — the subcutaneous layer", "hypodermis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:458768` (4 mentions), reported as "Orphanet"
