---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-04T16:46:42.190429'
end_time: '2026-12-04T17:14:18.404070'
duration_seconds: 1656.21
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Myxofibrosarcoma
  mondo_id: MONDO:0019202
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: fibromyxosarcoma; myxoid MFH; myxoid fibrous histiocytoma; myxoid malignant
    fibrous histiocytoma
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
  web_search_requests: 28
  num_turns: 108
  total_cost_usd: 8.729716500000006
  session_id: e867d9f6-4d47-441b-82af-40e1348165c1
  stop_reason: end_turn
  tool_calls: 107
  retrieval_calls: 107
  assistant_text_blocks: 5
citation_count: 63
reference_validation:
  total_references: 72
  verified: 45
  not_found: 0
  unverifiable: 27
  confabulation_rate: 0.0
  quotes_checked: 23
  quotes_valid: 17
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMID:34728552
  - PMID:35782752
  - PMID:37835765
  - DOI:10.3390/medsci14010077
  - PMID:37345181
  - DOI:10.1200/JCO.2024.42.16_suppl.11537
  quotes_not_checkable: 16
  relevance_assessed: 45
  on_topic: 33
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 24
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: MONDO:0019202
    reported_labels:
    - Mondo
    - myxofibrosarcoma
    ontology_label: myxofibrosarcoma
  - term_id: NCIT:C6496
    reported_labels:
    - NCI Thesaurus
    ontology_label: Myxofibrosarcoma
  - term_id: DOID:0080534
    reported_labels:
    - DOID
    ontology_label: myxofibrosarcoma
  - term_id: GO:0030198
    reported_labels:
    - "Process \u2014 ECM remodelling"
    - extracellular matrix organization
    ontology_label: extracellular matrix organization
  - term_id: GO:0072331
    reported_labels:
    - "Process \u2014 p53 signalling"
    - signal transduction by p53 class mediator
    ontology_label: signal transduction by p53 class mediator
  - term_id: GO:0000082
    reported_labels:
    - "Process \u2014 cell-cycle deregulation"
    - G1/S transition of mitotic cell cycle
    ontology_label: G1/S transition of mitotic cell cycle
  - term_id: CL:0000057
    reported_labels:
    - Cell populations:** neoplastic **fibroblasts
    - fibroblast
    ontology_label: fibroblast
  - term_id: NCIT:C564
    reported_labels:
    - "High-dose ifosfamide 14 g/m\xB2/cycle, 14-day continuous infusion"
    - Ifosfamide
    ontology_label: Ifosfamide
  labels_variant: 6
  unresolvable_prefixes:
  - ORPHA
  - GARD
  - UMLS
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Myxofibrosarcoma
- **MONDO ID:** MONDO:0019202 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** fibromyxosarcoma; myxoid MFH; myxoid fibrous histiocytoma; myxoid malignant fibrous histiocytoma
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Myxofibrosarcoma** covering all of the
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

I'll research this comprehensively. Let me start by loading my search tools and querying the primary identifier databases.

Now let me begin with identifier verification and core literature searches in parallel.

Europe PMC's REST API works reliably. Let me use it for the key papers and run parallel searches.

Let me verify the remaining ontology identifiers before writing.

# Myxofibrosarcoma (MONDO:0019202) — Comprehensive Disease Research Report

**Prepared:** 4 December 2026 · **Target:** Myxofibrosarcoma (MFS) · **MONDO:0019202**

---

## Interpretive note on scope (stated up front, per instructions)

The template asks me to name the disease's causal gene in the first paragraph. **Myxofibrosarcoma has no Mendelian causal gene and no germline etiology.** It is a sporadic, somatically acquired, genomically complex soft-tissue sarcoma. The identifier set given (MONDO:0019202, no OMIM, no causal gene, no inheritance) is consistent with this. Accordingly, I have interpreted "causal gene(s)" as **the recurrent somatic driver genes**, of which the dominant one is **TP53** (altered in 46–86% of cases depending on assay and series), followed by **CDKN2A/CDKN2B**, **RB1**, **ATRX**, and **NF1** ([Ogura et al. 2018, Nat Commun, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/); [Takeuchi et al. 2022, Int J Cancer, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/); [Nooney et al. 2026, Anticancer Res, PMID 41617429](https://pubmed.ncbi.nlm.nih.gov/41617429/); [Laranga et al. 2024, Lab Invest, PMID 38825319](https://doi.org/10.1016/j.labinv.2024.102088)). Sections of the template that presuppose Mendelian genetics (inheritance pattern, penetrance, carrier frequency, anticipation, consanguinity, founder effects, prenatal/carrier screening) are **not applicable** and are marked as such rather than filled speculatively.

All identifiers, frequencies, and quotations below were retrieved in this session; where a claim rests on a secondary source rather than the primary record I retrieved, I say so.

---

## 1. Disease Information

### 1.1 Overview

Myxofibrosarcoma is a malignant fibroblastic neoplasm of soft tissue, characterized by a myxoid stroma, nuclear pleomorphism, and a distinctive curvilinear vascular pattern. It is one of the most common soft-tissue sarcomas of the elderly, arises preferentially in the subcutaneous tissue of the limbs, grows in a markedly infiltrative fashion along fascial planes, and is defined clinically by a **high local recurrence rate that is largely independent of histological grade**, with metastatic risk that is strongly grade-dependent.

The authoritative ontology definition retrieved from the Monarch Initiative API for **MONDO:0019202** is:

> "A malignant fibroblastic neoplasm arising from the soft tissue. It is characterized by the presence of spindle-shaped cells, cellular pleomorphism, thin-walled blood vessels, fibrous septa, and myxoid stroma."
> — [Monarch Initiative API, MONDO:0019202](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0019202)

NCBI MedGen (UID 811359) defines it as a malignant soft-tissue sarcoma characterized by:

> "a malignant, fibroblastic lesion with variably myxoid stroma, pleomorphism, and a distinctively curvilinear vascular pattern."
> — [MedGen 811359](https://www.ncbi.nlm.nih.gov/medgen/811359)

The WHO Classification of Soft Tissue and Bone Tumours, 5th edition (2020) **reclassified MFS out of "tumours of uncertain differentiation" and into the fibroblastic/myofibroblastic tumour family**, where it sits in the malignant category; metastasis and tumour-related mortality are tied closely to grade (retrieved via secondary summaries of the WHO Blue Book — [WHO Blue Books, Soft Tissue and Bone Tumours](https://whobluebooks.iarc.who.int/structures/soft-tissue-and-bone-tumours/); [Pathology Outlines — WHO classification, soft tissue](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html)). I was unable to retrieve the WHO Blue Book text itself (paywalled), so the reclassification statement is secondary-sourced.

The entity was separated from "myxoid malignant fibrous histiocytoma" and recognized as a distinct histotype in the 2002 WHO classification:

> "Originally classified as a myxoid variant of malignant fibrous histiocytoma, this musculoskeletal tumor has been recognized since 2002 as a distinct histotype showing a spectrum of malignant fibroblastic lesions with myxoid stroma, pleomorphism and curvilinear vessels."
> — [Vanni et al. 2022, Ther Adv Med Oncol, PMID 35782752](https://doi.org/10.1177/17588359221093973)

### 1.2 Key identifiers

| Resource | Identifier | Source of retrieval |
|---|---|---|
| **Mondo** | **MONDO:0019202** | [Monarch API](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0019202) |
| Mondo parent class | MONDO:0018078 (soft tissue sarcoma) | Monarch API |
| Orphanet | **ORPHA:79105** | Monarch API; MedGen |
| OMIM | **None** (no Mendelian entry) | Absent from Monarch xrefs and MedGen |
| NCI Thesaurus | **NCIT:C6496** | Monarch API |
| ICD-O-3 morphology | **8811/3** | Monarch API |
| ICD-10 | **C49.9** (connective/soft tissue, unspecified) — site-coded, not entity-specific | Web search result (secondary); ICD-10 does not have an MFS-specific code |
| ICD-11 | Foundation ID **405689402**; stem code reported as **2B53.0** | Monarch API (foundation ID); 2B53.0 from secondary web search — **lower confidence** |
| UMLS CUI | **C3714524** | Monarch API; MedGen |
| MedGen | **811359** | MedGen |
| DOID | **DOID:0080534** | Monarch API |
| GARD | **GARD:0018941** | Monarch API |
| MedDRA | **10066948** | Monarch API |
| SNOMED CT | **253042009** (Monarch SCTID) and **703609007** (MedGen) — **two different codes returned; discrepancy noted** | Monarch API / MedGen |
| OncoTree | **MFS** | Monarch API |
| MeSH | No MFS-specific descriptor retrieved; indexed under Fibrosarcoma/Histiocytoma, Malignant Fibrous | Not retrievable as a distinct MeSH term in this session |

Monarch classifies MONDO:0019202 as a **rare disease** (member of `doid_rare`, `gard_rare`, `nord_rare`, `orphanet_rare` subsets).

### 1.3 Synonyms

From Monarch (MONDO:0019202) and MedGen:
- **MFS** (abbreviation)
- **Fibromyxosarcoma**
- **Myxoid MFH**
- **Myxoid fibrous histiocytoma**
- **Myxoid malignant fibrous histiocytoma**

MedGen additionally records subtype/qualifier terms in the hierarchy: cardiac, epithelioid, localized, metastatic, recurrent, resectable, unresectable myxofibrosarcoma, and myxofibrosarcoma of skin.

### 1.4 Nature of the evidence base

Information for MFS derives almost entirely from **aggregated disease-level resources**: histopathology consultation series, single-institution surgical cohorts, population cancer registries (SEER), and genomic consortia (TCGA-SARC, AACR Project GENIE). There is **no patient-level EHR-derived phenotype resource and no HPO disease-phenotype annotation set** for MONDO:0019202 — the Monarch API explicitly returned **"No direct phenotype associations listed"** for this disease. Three "correlated genes" are listed in Monarch, but the API response did not enumerate them, so I cannot name them.

---

## 2. Etiology

### 2.1 Disease causal factors

MFS is a **sporadic somatic malignancy** with no established single initiating cause. Its genomic signature is that of chromosomal instability rather than a defining fusion or recurrent point mutation:

> "Myxofibrosarcomas are morphologically heterogeneous soft tissue sarcomas **lacking a specific immunohistochemical expression profile and recurrent genetic changes**."
> — [Heitzer et al. 2017, Mod Pathol, PMID 28776571](https://pubmed.ncbi.nlm.nih.gov/28776571/)

> "Complex cytogenetic anomalies were found in all grades. However, **no tumour-specific chromosomal abnormalities could be withdrawn**… Since the chromosomal aberrations found were not tumour type specific, they seem to be rather the result of secondary events in tumour progression and tumour genetic instability. Based on these findings, we suggest that **tumorigenesis of myxofibrosarcoma is mainly a multistep genetic process, probably ruled by genetic instability caused by targeted checkpoint genes**."
> — [Willems et al. 2006, Mod Pathol, PMID 16415793](https://www.nature.com/articles/3800550)

Whole-genome sequencing established that catastrophic genomic events are essentially universal:

> "WGS identified a high number of structural variations (SVs) per tumor most frequently affecting the **TP53 and RB1 loci**, **40% of tumors showed a BRCAness-associated mutation signature**, and **evidence of chromothripsis was found in all cases**."
> — [Takeuchi et al. 2022, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/)

**Causal-factor category:** mechanistic/genomic (somatic), with a minority attributable to prior therapeutic ionizing radiation. Not infectious; not Mendelian.

### 2.2 Risk factors

**Genetic risk factors (germline).** No susceptibility locus, GWAS signal, or modifier gene has been identified for MFS specifically; I found no GWAS Catalog or ClinGen entry for this disease. The only germline associations reported are the generic cancer-predisposition syndromes that raise sarcoma risk overall:

- **Li-Fraumeni syndrome (germline *TP53*)** is listed as a risk factor for MFS by [Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/22563-myxofibrosarcoma) — a clinical patient-education source, **not** a primary study; I found no primary series quantifying MFS incidence in LFS carriers.
- Hereditary conditions that amplify **radiation-induced sarcoma** risk include retinoblastoma (germline *RB1*), **neurofibromatosis type 1**, Li-Fraumeni syndrome, and nevoid basal cell carcinoma syndrome. In retinoblastoma survivors treated with radiotherapy, "the cumulative risk for any soft tissue sarcoma 50 years after radiotherapy for retinoblastoma [was] **13.1% (95% CI 9.7%–17.0%)**" (secondary summary of retinoblastoma second-cancer literature; I did not retrieve the primary cohort paper). These data are for soft-tissue sarcoma as a class, **not MFS-specific**.

Note the mechanistic coherence: the two genes most recurrently lost somatically in MFS (*TP53*, *RB1*) are the same two whose germline loss defines Li-Fraumeni and retinoblastoma — consistent with convergence on the same checkpoint pathways regardless of whether the first hit is inherited or acquired.

**Environmental risk factors.**
- **Age** is the single strongest risk and prognostic determinant. Peak incidence is the **sixth to eighth decades** ([Nishio & Nakayama 2023, Diagnostics, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); SEER median age at diagnosis is **64 years** ([Obeidat 2026, Medicine (Baltimore), PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)); MFS patients are older than STS patients overall (**62 vs 56 years**, [Dahl et al. 2023, Rep Pract Oncol Radiother, PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824)).
- **Male sex** — slight excess: **53.7% male** in SEER (n=1,879) ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)); 55% male in the MGH surgical series ([Look Hong et al. 2013, Ann Surg Oncol, PMID 22890594](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)); 54.5% male in a 134-patient German series ([The Oncologist 2024;29(4):e544](https://academic.oup.com/oncolo/article/29/4/e544/7492632)). By contrast, [Willems et al. 2006](https://www.nature.com/articles/3800550) found "**equal sex distribution**" in 32 cytogenetically studied cases — so the male excess is modest and not universal.
- **Prior therapeutic ionizing radiation.** Radiation-associated MFS is documented but uncommon; a retrieved case report describes a patient who received 60 Gy adjuvant radiotherapy for back MFS and developed a high-grade local recurrence at year 10, then re-irradiation ([Etukudoh et al. 2026, Cureus, PMID 42877722](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)). A secondary summary reports a median latency of **14.5 years (range 6.5–24)** for radiation-induced secondary sarcomas; I did not retrieve that primary series. A primary cerebral pleomorphic-myxoid sarcoma with "a close pathological kinship to myxofibrosarcoma" arose ~40 years after pituitary-region radiotherapy ([Shintaku et al. 2026, Neuropathology, PMID 42702563](https://pmc.ncbi.nlm.nih.gov/articles/PMC13547119/)).
- **Chronic lymphoedema, chemical exposure (arsenic, herbicides), and prior trauma/scar** are cited as risk factors by clinical patient-education sources ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/22563-myxofibrosarcoma)); **I found no primary epidemiological study establishing any of these for MFS specifically**, and they should be recorded in a knowledge base as low-confidence, non-quantified.
- **UV exposure** is *not* an MFS risk factor, but is diagnostically relevant: three tumours originally diagnosed as epithelioid MFS at atypical sites (neck, axilla) carried **NRAS Q61R mutations and a high TMB and/or UV-light mutational signature**, indicating they were UV-driven mimics (melanoma/sarcomatoid SCC) rather than true MFS ([Isaacson et al. 2025, Histopathology, PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/)).

**Summary judgement:** Apart from age, male sex, and prior radiotherapy, **no validated risk factor for MFS exists**. Most cases are sporadic with unknown cause.

### 2.3 Protective factors

**Not available.** I found no genetic protective variants, no gnomAD-based protective allele analysis, no dietary/lifestyle protective factor, and no chemoprevention evidence for myxofibrosarcoma. This is expected for a rare sporadic sarcoma and should be recorded as an explicit negative rather than left blank.

### 2.4 Gene–environment interactions

**Not available for MFS specifically.** The one plausible and biologically coherent interaction documented in the broader literature is **germline tumour-suppressor loss × therapeutic radiation** (retinoblastoma/NF1/LFS carriers irradiated in childhood have markedly elevated subsequent soft-tissue sarcoma risk, per the secondary sources above). No CTD, PheGenI, or GxE database entry specific to MFS was retrievable.

---

## 3. Phenotypes

**Important caveat:** The Monarch API returned **no direct HPO phenotype associations** for MONDO:0019202. All HPO terms below are my suggestions, each verified to exist via the HPO/JAX API or OLS in this session; none is an existing curated annotation.

### 3.1 Core clinical presentation

| Phenotype | Type | Onset | Severity | Progression | Frequency | Suggested HPO |
|---|---|---|---|---|---|---|
| Soft-tissue sarcoma of limb/trunk | Clinical sign / neoplasm | Adult, 6th–8th decade | Variable by grade | Progressive | 100% (definitional) | **HP:0030448** (Soft tissue sarcoma) |
| Slow-growing, often painless subcutaneous mass | Symptom | Adult | Mild early → severe late | Progressive | Majority (presenting complaint) | **HP:0031459** (Soft tissue neoplasm); **HP:6000840** (Localized soft-tissue swelling on extremity) |
| Localized swelling of the affected extremity | Clinical sign | Adult | Mild–moderate | Progressive | Common | **HP:6000840**; **HP:0000969** (Edema) |
| Pain at tumour site | Symptom | Adult | Usually mild/absent early | Variable | Minority — 2/17 in the epithelioid series | **HP:0002664** (Neoplasm) as parent; no verified MFS-specific pain term retrieved |
| Periarticular / deep soft-tissue mass | Clinical sign | Adult | Variable | Progressive | Subfascial in ~1/3 of cases | **HP:0020127** (Periarticular soft-tissue mass) |
| Pulmonary metastasis | Complication | Months–years post-diagnosis | Severe | Progressive | 16–38% (grade-dependent) | **HP:0100526** — *not verified in this session; use with caution* |
| Generic neoplasm/sarcoma ancestry terms | — | — | — | — | — | **HP:0002664** (Neoplasm); **HP:0100242** (Sarcoma) |

Supporting primary data on presentation, from the epithelioid-variant series (the most granular presentation data I retrieved):

> "**Fifteen patients presented with a mass, and in 2 of these there was also pain.** Duration of symptoms varied from **1 to 24 months (median 3)**. Tumor size ranged from **2 to 15 cm (median 6.75)**. In **10 cases, the tumor was located in subcutaneous tissue and in 6 cases it was subfascial**."
> — [Nascimento et al. 2007, Am J Surg Pathol, PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)

> "MFS presents as a slow-growing, often painless mass."
> — [Nishio & Nakayama 2023, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)

> "Patients may initially have no symptoms, eventually developing **a slow-growing (often painless) lump beneath your skin** with accompanying swelling."
> — [Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/22563-myxofibrosarcoma)

### 3.2 Atypical and severe presentations (documented, rare)

- **Pathological fracture.** A 60-year-old presented with a pathological pilon fracture, cachexia, and 6 kg weight loss; MRI showed a 35 × 6.5 × 6.1 cm lesion misreported as cavernous lymphangioma; low-grade MFS on core biopsy progressed to high-grade (350 mm) with multifocal bone invasion by amputation ([Bhardwaj & Sajeev 2026, J Orthop Case Rep, PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).
- **Giant tumours with neurovascular encasement and superinfection.** A 32-cm recurrent high-grade thigh MFS encased the sciatic nerve and was complicated by *Proteus mirabilis* bacteraemia ([Ongkasuwan 2026, J Cancer Res Clin Oncol, PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)).
- **Cutaneous fungation** following tumour progression ([Bhardwaj & Sajeev 2026, PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).
- **Cardiac MFS** misdiagnosed as recurrent atrial myxoma ([Aguiar & Mioto 2026, JACC Case Rep, PMID 42559995](https://doi.org/10.1016/j.jaccas.2026.109000)); MedGen recognizes "cardiac myxofibrosarcoma" as a hierarchy term.
- **Primary breast sarcoma** — 1 of 9 primary breast sarcomas in a 14-year series was MFS ([Patanawanitkul et al. 2026, Int J Surg Case Rep, PMID 42578207](https://pmc.ncbi.nlm.nih.gov/articles/PMC13456736/)).
- **Laboratory abnormality with prognostic signal:** low serum **creatine kinase** was associated with recurrence — 84.21% recurrence with low CK vs 27.27% with high CK (p<0.05) in a 52-patient Chinese cohort ([Sci Rep 2024, PMID 38365844](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)). This is a single-cohort, biologically unexplained finding and should be treated as hypothesis-generating. LOINC: serum creatine kinase, **LOINC 2157-6** — *not verified in this session.*

**There is no diagnostic blood biomarker, no characteristic metabolic abnormality, and no laboratory test that establishes or excludes MFS.**

### 3.3 Quality-of-life impact

No MFS-specific QoL instrument study was retrievable. The closest evidence is from extremity soft-tissue sarcoma (ESTS) survivors treated with surgery plus radiotherapy — a population in which MFS is heavily represented:

> "TESS lower-limb scores showed strong correlations with QLQ-C30 physical (**r = 0.74**), role (**r = 0.63**), and social functioning (**r = 0.62**). Notably, ROC analysis identified a clinically meaningful **TESS threshold of ≥80**, demonstrating high sensitivity (88%) and specificity (100%) for detecting significant functional impairments… ESTS survivors generally maintain good function and HR-QOL, but **functional impairments significantly affect some patients**."
> — [Hikmet et al. 2025, Clin Oncol (R Coll Radiol), PMID 40812216](https://doi.org/10.1016/j.clon.2025.103910) (n=61 respondents of 123 eligible; 52% response rate)

**Per-phenotype QoL attribution for MFS:** the dominant, disease-specific QoL burden is the **repeat-surgery cycle driven by local recurrence** — a phenotype largely unique to MFS among sarcomas:

> "MFS is characterized by a high frequency of local recurrence. Notably, in **40–60% of the patients where the tumor recurs, it does so multiple times**. Consequently, patients may undergo **multiple local surgeries, removing the risk of potential amputation**."
> — [Lucarelli et al. 2023, Cancers, PMID 37958307](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)

A documented individual trajectory illustrates the functional stakes: after sciatic-nerve-sparing limb salvage plus 66 Gy IMRT, a patient "progressed from a bedridden state to independent ambulation" and remained locally controlled at 24 months, yet died of pulmonary metastasis at 27 months — "durable local and functional control coexisted with fatal systemic progression, underscoring that local control is not cure" ([Ongkasuwan 2026, PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)).

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes — all somatic

**There is no germline causal gene.** The recurrent somatic drivers, with frequencies from the four largest retrieved genomic studies:

| Gene | HGNC symbol | Takeuchi 2022 (n=185, WGS/WES/TS) | Ogura 2018 (n=116, WES+TS) | GENIE 2026 (n=202, panel) | Alteration class |
|---|---|---|---|---|---|
| **TP53** | TP53 | **56.2%** (mut + CNA) | **46%** | 27.98% SNV; **28.7% homozygous deletion** | Mutation + deletion + SV |
| **CDKN2A/CDKN2B** | CDKN2A, CDKN2B | **29.7%** | 16% each | 20.5% / 19.48% homozygous deletion | Homozygous deletion |
| **RB1** | RB1 | **27.0%** | **18%** | 7.80% SNV; 15.38% homozygous deletion | Deletion + SV |
| **ATRX** | ATRX | **19.5%** | 9% (novel at the time) | **14.68%** | LOF mutation |
| **HDLBP** (vigilin) | HDLBP | **18.9%** | — | — | Mutation — **function in MFS not demonstrated** |
| **NF1** | NF1 | — | **11%** | **9.17%** | LOF mutation |
| **NTRK1** | NTRK1 | — | 9% | — | Alteration |
| **GNAS** | GNAS | — | 9% | — | Mutation |
| **MUC17, FLG, ZNF780A** | — | **>20% each** | — | — | "previously unappreciated" — **likely includes long-gene/mutational-noise artefacts; treat with caution** |
| **NCOR1 / FLCN** | NCOR1, FLCN | — | — | 6.29% / 5.13% amplification | Amplification |
| **AXL** | AXL | — | — | W451C in **8/315** MFS | Activating missense + amplification |

Sources: [Takeuchi et al. 2022, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/); [Ogura et al. 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/); [Nooney et al. 2026, PMID 41617429](https://pubmed.ncbi.nlm.nih.gov/41617429/); [AXL paper, Am J Surg Pathol 2024, PMID 38369783](https://pmc.ncbi.nlm.nih.gov/articles/PMC11093512/).

Note the systematic discrepancy: **targeted panels (GENIE) report lower SNV frequencies than WGS/WES**, because panels under-detect structural variants and deep deletions. A single-institute IHC+sequencing series pushes *TP53* involvement higher still:

> "The present series confirms that **TP53 is frequently altered in MFS (86.4% of cases)**, appearing to play an important role in MFS tumorigenesis and being a potentially drugable target."
> — [Laranga et al. 2024, Lab Invest, PMID 38825319](https://doi.org/10.1016/j.labinv.2024.102088) (n=133 primary MFS; 66 molecularly screened)

**Pathway-level aggregation** from the integrated Japanese cohort: p53 signalling **51%**, cell-cycle G1/S checkpoint **43%**, RTK–RAS–PI3K **31%**, epigenetic regulators **16%**; **14 driver genes** identified, with "potentially actionable therapeutic targets seen in **37% of cases**" ([Ogura et al. 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/)).

### 4.2 Pathogenic variant characteristics

- **Somatic vs germline origin:** **essentially all somatic.** Appropriate databases are COSMIC, TCGA/ICGC, cBioPortal, and AACR Project GENIE — **not** ClinVar/gnomAD.
- **Variant classification:** ACMG/AMP germline criteria do **not** apply. The correct framework is **AMP/ASCO/CAP somatic tiers** (Tier I–IV by clinical actionability). No MFS variant currently reaches Tier I.
- **Variant types:** dominated by **structural variation and copy-number change**, not point mutation. TCGA framed this for sarcoma as a class:

> "Unlike most epithelial malignancies, these sarcomas (excepting synovial sarcoma) are characterized **predominantly by copy-number changes, with low mutational loads and only a few genes (TP53, ATRX, RB1) highly recurrently mutated across sarcoma types**."
> — [Cancer Genome Atlas Research Network 2017, Cell, PMID 29100075](https://pmc.ncbi.nlm.nih.gov/articles/PMC5693358/) (n=206 adult STS, 6 types)

- **Allele frequency in population databases:** **not applicable** — somatic variants are absent from gnomAD/1000 Genomes/TOPMed by definition.
- **Functional consequences:**
  - **Loss of function:** *TP53*, *RB1*, *CDKN2A/B*, *NF1*, *ATRX*, *PTEN* — checkpoint and growth-suppression failure.
  - **Gain of function:** *CDK6* amplification; *ITGA10*/*TRIO*/*RICTOR* amplification; **AXL W451C**, whose mechanism is directly demonstrated:

> The W451C substitution causes "**abnormal unregulated dimerization of the AXL receptor tyrosine kinase through disulfide bond formation**" — ligand-independent activation driving autophosphorylation and downstream ERK signalling. It appeared in 8/315 MFS and "**was not identified in any of the 443,667 non-sarcoma tumors**," with AXL amplification in 2.5% of MFS vs 0.5% of other sarcomas.
> — [Am J Surg Pathol 2024, PMID 38369783](https://pmc.ncbi.nlm.nih.gov/articles/PMC11093512/)

  - **Fusion genes:** rare but reported — a "**novel oncogenic BRAF fusion gene**" ([Ogura et al. 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/)). There is **no recurrent diagnostic fusion** in MFS; this is the key molecular contrast with myxoid liposarcoma (*FUS::DDIT3*) and low-grade fibromyxoid sarcoma (*FUS::CREB3L2*).

- **Intratumoral heterogeneity and temporal evolution** are documented:

> "Longitudinal analysis of paired diagnosis and relapse time points revealed a **1.2-fold mutation number increase accompanied with substantial changes in clonal composition over time**."
> — [Takeuchi et al. 2022, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/)

Grade-matched intratumoral analysis showed "a variety of copy number alterations typical for myxofibrosarcomas, with **higher numbers in G3 compared with G1**… The total number of focal events in G1 versus G3 tumors differed significantly (**P=0.0014**)," with *TRIO* amplification significantly higher in G3 (P=0.0218), "indicating a **late genetic event**" ([Heitzer et al. 2017, PMID 28776571](https://pubmed.ncbi.nlm.nih.gov/28776571/)).

### 4.3 Modifier genes

**Not available.** No germline modifier has been identified. The functional analogues are **grade-associated somatic events** (*TRIO* amplification as a late event; *TP53* SNV+CNV co-occurrence conferring aggressiveness).

Notably, [Nooney et al. 2026](https://pubmed.ncbi.nlm.nih.gov/41617429/) report that "*NF1* and *RB1* demonstrated **total mutual exclusivity**," and describe demographic-restricted mutations: "*NCOA2* mutations were exclusive to White patients and *NKX2-1* to non-White patients. Mutations in *MAP2K4* and *ALOX12B* were unique to males, while *SDHA* mutations were unique to females." **These are small-n observations in a 202-patient panel cohort and require independent validation — the authors themselves state "Next steps should validate candidate markers in independent cohorts."**

### 4.4 Epigenetic information

MFS has a **reproducible DNA-methylation subtype structure**:

> "**Methylation patterns cluster into three subtypes associated with unique combinations of driver mutations, clinical outcomes, and immune cell compositions.**"
> — [Ogura et al. 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/) (methylation analysis N=41)

Differentially methylated regions were enriched in **homeobox genes, cadherins, and fibronectins** — i.e., developmental-identity and cell-adhesion/ECM programmes, mechanistically aligned with the infiltrative phenotype. The three clusters (A–C) correlated with prognosis and with **CD8+ T-cell abundance**. **Epigenetic regulators were themselves mutated in 16% of cases** (including *ATRX*, a chromatin remodeller).

Suggested GO terms: **GO:0030198** (extracellular matrix organization); chromatin-remodelling and DNA-methylation GO terms not individually verified in this session.

### 4.5 Chromosomal abnormalities

- **Complex, highly rearranged karyotypes** across all grades, with polyploidy, ring chromosomes, extra copies, amplified regions, gene fusions, and telomeric associations ([Willems et al. 2006, PMID 16415793](https://www.nature.com/articles/3800550); [Lucarelli et al. 2023, PMID 37958307](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)). Some MFS cell lines carry **>84 chromosomes (NMFH-1)** or **~120 chromosomes (Shef-MFS)**.
- **Chromothripsis in 100% of WGS-analysed cases** ([Takeuchi et al. 2022, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/)) — the single most striking genomic feature of this disease.
- **Recurrent amplicons:** **7q21.2** (targeting *CDK6*, co-amplified with *MET*) ([Tsai et al. 2012, Ann Surg Oncol, PMID 22476749](https://link.springer.com/article/10.1245/s10434-012-2317-3)); **5p** (*TRIO*/*RICTOR*, with *ITGA10*) ([Okada et al. 2016, Cancer Discov, PMID 27577794](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/); [Heitzer et al. 2017, PMID 28776571](https://pubmed.ncbi.nlm.nih.gov/28776571/)); *CCND1*, *CCNE1*, *JAK1*, *EGFR*, *KIT*, *RET*, *BRAF*, *NTRK2* ([Ogura 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/); [Heitzer 2017](https://pubmed.ncbi.nlm.nih.gov/28776571/)).
- **Recurrent deletions:** *CDKN2A/B* (often co-deleted with **MTAP**, a synthetic-lethality handle — [Pauli et al. 2022, Mol Cancer Res, PMID 34728552](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)), *TP53*, *RB1*.
- **Diagnostic implication:** karyotype/CMA/FISH are useful to **exclude** fusion-driven mimics, not to confirm MFS.

---

## 5. Environmental Information

- **Environmental factors.** The only environmental exposure with reasonable support is **prior therapeutic ionizing radiation** (see §2.2). Industrial chemical exposure (arsenic, herbicides) is asserted by clinical patient-education sources ([Cleveland Clinic](https://my.clevelandclinic.org/health/diseases/22563-myxofibrosarcoma)) without primary MFS-specific epidemiological support that I could retrieve. No CTD or EPA entry specific to MFS was retrievable.
- **Lifestyle factors.** **No evidence.** No smoking, diet, alcohol, exercise, or obesity association with MFS was retrievable. Record as an explicit negative.
- **Infectious agents.** **Not applicable — no infectious etiology.** A single case report of "Myxofibrosarcoma with associated *Mycobacterium* infection" exists ([PMC4052792](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4052792/)); the *Proteus mirabilis* bacteraemia in the giant-tumour case was a **complication of a fungating necrotic mass, not a cause** ([Ongkasuwan 2026, PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)). Unlike Kaposi sarcoma (HHV-8), MFS has **no viral association**.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

**Step 1 — Genomic catastrophe in a mesenchymal/fibroblastic precursor cell.** An uncharacterized fibroblastic precursor in subcutaneous/fascial connective tissue undergoes chromothripsis — shattering and misrepair of one or more chromosomes — *leading to* massive structural variation. This is demonstrated, not inferred: "evidence of chromothripsis was found in **all cases**" by WGS ([Takeuchi et al. 2022, PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/)). **The initiating cell of origin is inferred, not demonstrated** — no lineage-tracing study in MFS exists.

**Step 2 — Loss of the p53 checkpoint.** Structural variants and deletions preferentially strike the *TP53* locus (56.2% altered; 28.7% homozygously deleted), *resulting in* failure of the DNA-damage checkpoint and of apoptotic clearance of genomically damaged cells. This *permits* persistence and propagation of the chromothriptic genome, closing a feed-forward loop: p53 loss tolerates instability, and instability generates further driver lesions. GO: **GO:0072331** (signal transduction by p53 class mediator).

**Step 3 — Loss of the G1/S restriction point.** Co-deletion of *CDKN2A/CDKN2B* (~20–30%) and loss of *RB1* (27%) *remove* the two brakes on CDK4/6–cyclin D–RB signalling; amplification of *CDK6* at 7q21.2 (23.6% amplified, 27.2% protein-overexpressed) and of *CCND1*/*CCNE1* *push* the same axis from the other direction. The net result is **unrestrained G1/S transition**. GO: **GO:0000082** (G1/S transition of mitotic cell cycle). Functional proof that this is the dominant dependency comes from drug screening: "High-throughput drug screening demonstrated **tumor-specific sensitivity to compounds targeting the cell cycle**… targeting the cell cycle in these tumors is a powerful approach" ([Pauli et al. 2022, PMID 34728552](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)).

**Step 4 — Branch A: RTK–RAS–PI3K pathway activation (31% of cases).** *NF1* loss (9–11%) *releases* RAS; *MET* co-amplification with *CDK6* on 7q *drives* RTK signalling; **AXL W451C** *causes* ligand-independent receptor dimerization via an aberrant disulfide bond, *leading to* autophosphorylation and ERK activation; *NTRK1*, *JAK1*, and a *BRAF* fusion contribute in smaller subsets. GO: MAPK and PI3K-AKT cascades.

**Step 4 — Branch B: the integrin-α10 → TRIO/RICTOR axis (~42% of high-grade cases).** Co-amplification of *ITGA10*, *TRIO*, and *RICTOR* on 5p *leads to* integrin-α10 forming physical complexes with TRIO and RICTOR upon **collagen II binding**, which then *bifurcates*:
  - **α10 → TRIO → RAC/PAK** — cytoskeletal remodelling and motility;
  - **α10 → RICTOR (mTORC2) → AKT/mTOR** — survival and growth.
Critically, "**normal mesenchymal cells did not depend on this signaling axis**," establishing tumour selectivity, and dual inhibition (EHop-016 + INK128) outperformed either agent alone in subcutaneous xenograft and lung-metastasis models ([Okada et al. 2016, Cancer Discov, PMID 27577794](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/)). GO: **GO:0038203** (TORC2 signaling). This branch is the best-characterized *mechanistic link from genotype to the invasive phenotype* in MFS, and is **demonstrated in vitro and in vivo**, not merely correlative. ITGA10 was "the strongest predictor of disease-specific death and distant metastasis" among 64 profiled high-grade tumours.

**Step 5 — Branch C: telomere maintenance via ALT.** *ATRX* loss-of-function (9–19.5%) *disrupts* chromatin deposition at telomeres, a canonical route to alternative lengthening of telomeres and *enabling* replicative immortality. **The ALT phenotype itself has not been formally demonstrated in MFS in the sources I retrieved — this step is mechanistically inferred from ATRX biology.**

**Step 6 — Epigenetic reprogramming of adhesion and identity genes.** Aberrant DNA methylation *silences* homeobox genes, cadherins, and fibronectins, and partitions tumours into three methylation subtypes with distinct driver combinations, immune infiltrates, and outcomes ([Ogura et al. 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/)). Loss of cadherin-mediated adhesion *plausibly contributes to* the single-cell dissociative growth pattern; the causal link is **inferred**.

**Step 7 — Production of a glycosaminoglycan-rich myxoid matrix.** Neoplastic fibroblasts *secrete* abundant stromal mucin (acid mucopolysaccharide), *producing* the hypocellular myxoid nodules, the **pseudolipoblast** morphology (vacuoles containing mucin, not lipid), and the water-like T2-hyperintense MRI signal. GO: **GO:0030198** (extracellular matrix organization).

**Step 8 — Infiltrative spread along fascial planes (the defining MFS behaviour).** Tumour cells, equipped with RAC/PAK-driven motility (Step 4B) and a permissive myxoid matrix (Step 7), *migrate* as slender, discontinuous, multidirectional extensions along fascia and septa, *producing* the radiological **"tail sign."** This step is the proximate cause of the clinical signature of MFS: it *results in* microscopically positive or near margins even after macroscopically wide excision, which *causes* the high local recurrence rate.

> "The high infiltration of the tail sign often leads to **microscopically positive yet wide margins, representing a major risk factor for local recurrence**." — [Vanni et al. 2022, PMID 35782752](https://doi.org/10.1177/17588359221093973) (secondary summary of the review's text)

Mechanism→phenotype confirmation: "**Local recurrences occurred only in patients with [pathological infiltration]**" ([Ariga et al. 2026, Curr Oncol, PMID 42930139](https://pmc.ncbi.nlm.nih.gov/articles/PMC13703746/), n=68).

**Step 9 — Stepwise progression at recurrence.** Each recurrence *accumulates* further cytogenetic aberrations, *leading to* grade escalation:

> "**Local recurrences showed increase in grade compared to their primary lesions. Interestingly, these recurrences showed more complex cytogenetic aberrations. Increase in grade seems to parallel increase in cytogenetic aberrations and malignant potential.**" — [Willems et al. 2006, PMID 16415793](https://www.nature.com/articles/3800550)

Clinically, "**19–50% of recurrent cases [progress] to higher grades**" ([Nishio & Nakayama 2023, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)), and relapses "exhibit a decreased response to radio and chemotherapy and an increased tendency to form metastases" ([Lucarelli et al. 2023, PMID 37958307](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)).

**Step 10 — Haematogenous metastasis, predominantly to lung.** Once grade II/III is reached, cells enter the circulation and *seed* the lungs (and, for the epithelioid variant, regional lymph nodes and retroperitoneum), *causing* death. Grade I lesions are "only locally aggressive whereas grade II and grade III lesions have metastatic potential" ([Willems et al. 2006, PMID 16415793](https://www.nature.com/articles/3800550)).

**Branch note — immune evasion (parallel, not sequential).** High-grade MFS maintains an immunosuppressive niche. Single-cell work links "high expression of collagen genes (**COL1A1, COL3A1, COL12A1**) … to an immunosuppressive microenvironment, including **reduced abundance of CD8+ cells**" ([Med Sci (Basel) scRNA-seq study of MFS vs UPS](https://doi.org/10.3390/medsci14010077) — abstract retrieved only via search summary; full record not accessible). Crucially, MFS and UPS **diverge immunologically despite genomic similarity** (see §6.4), which explains their divergent immunotherapy results.

### 6.2 Upstream vs downstream summary

- **Upstream / initiating:** chromothripsis; *TP53* loss; *CDKN2A/B* and *RB1* loss.
- **Midstream / amplifying:** *CDK6*/*MET* 7q amplification; *NF1* loss; *AXL* activation; *ATRX* loss; methylation reprogramming.
- **Downstream / phenotype-executing:** ITGA10–TRIO–RAC and ITGA10–RICTOR–mTORC2 signalling; myxoid ECM deposition; fascial-plane infiltration.
- **Terminal:** grade escalation at recurrence → pulmonary metastasis → death.

### 6.3 Cell types and biological processes

| Element | Term | Note |
|---|---|---|
| Neoplastic cell of origin | **CL:0000057** (fibroblast) | Fibroblastic lineage per WHO 5th ed. family assignment |
| Myofibroblastic differentiation | **CL:0000186** (myofibroblast cell) | Focal SMA/MSA positivity |
| Dermal/subcutaneous counterpart | **CL:0002620** (skin fibroblast) | For cutaneous MFS |
| Tumour-associated macrophages | **CL:0000235** (macrophage) | CD68+CD163+ M2-like; prognostic in UPS, **not** in MFS |
| Cytotoxic T lymphocytes | CD8-positive T cell (CL ID not verified in this session) | Subset of MFS shows high T-cell infiltration |
| Stromal fibroblasts/pericytes | — | TEM-1/CD248+; the FGS target |
| Process — ECM remodelling | **GO:0030198** | Myxoid matrix production |
| Process — cell-cycle deregulation | **GO:0000082** | G1/S checkpoint loss |
| Process — p53 signalling | **GO:0072331** | 51% of cases |
| Process — mTORC2 signalling | **GO:0038203** | ITGA10/RICTOR axis |

### 6.4 Molecular profiling

**Transcriptomics.** TCGA-SARC (n=206 including 44 UPS and 17 MFS) established that "within sarcoma types, genomic and regulomic diversity of driver pathways defines molecular subtypes associated with patient outcome" and that "the immune microenvironment, inferred from DNA methylation and mRNA profiles, associates with outcome and may inform clinical trials of immune checkpoint inhibitors" ([PMID 29100075](https://pmc.ncbi.nlm.nih.gov/articles/PMC5693358/)). A TCGA-derived two-gene signature, **ITGA10 + PPP2R2B**, carried independent prognostic value in UPS/MFS: risk score = 0.254×ITGA10 − 0.317×PPP2R2B; AUC 0.83 for relapse; RFS HR 2.966 (95% CI 1.995–4.410, P<.001); DSS HR 2.283 (95% CI 1.358–3.835, P=.002) ([Hu et al. 2020, J Cell Mol Med, PMID 31742892](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933343/)).

**Proteomics.** I found **no MFS-specific proteomic landscape study**. The adjacent UPS work (isobaric TMT on 80 UPS tumours vs 28 adjacent non-tumour muscle) is the closest available and is not transferable to MFS given the immunological divergence documented below.

**Metabolomics and lipidomics.** **No MFS-specific studies retrievable.** Record as absent.

**Single-cell analysis.** A comparative scRNA-seq study of MFS vs UPS identified differing cell–cell interaction architectures and linked collagen-gene–high programmes to CD8-depleted, immunosuppressive niches ([Med Sci (Basel) 2026](https://doi.org/10.3390/medsci14010077) — retrieved via search summary only; the MDPI full record returned HTTP 403 and the Europe PMC query for it returned 503, so **this is the one molecular claim I could not verify against a primary record**).

**Spatial / imaging mass cytometry.** The most rigorous MFS immune-microenvironment study used RNA-seq (13 UPS, 10 MFS), TCGA comparison (n=206), **imaging mass cytometry** (14 UPS, 15 MFS), and multispectral IF/IHC (23 UPS, 22 MFS):

> "UPS and MFS demonstrated immunogenic features compared to other soft tissue sarcomas, with subsets of UPS and MFS demonstrating high T cell infiltration, while **UPS demonstrated a higher infiltration by myeloid cells as compared to MFS**. Prognostically, **T cells and CD68+CD163+ macrophages were associated with metastasis-free survival in UPS but not in MFS**. Notably, **in UPS, neoadjuvant radiotherapy appeared to induce cytotoxic T cell infiltration and depletion of myeloid cells, whereas these effects were not observed in MFS.**"
> — [van Oost et al. 2025, Cancer Immunol Immunother, PMID 40601026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222583/)

This is the single most important recent mechanistic finding for therapy: **MFS is not immunologically interchangeable with UPS**, which directly predicts the divergent checkpoint-inhibitor results in §12.

**Functional genomics screens.** No DepMap/CRISPR screen specific to MFS was retrieved. The functional-precision-oncology approach (high-throughput drug screening on patient-derived sarco-spheres benchmarked against two other MFS lines and a benign fibroblast line) is the operative substitute ([Pauli et al. 2022, PMID 34728552](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)).

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary sites** (SEER, n=1,879, 1992–2022; [Obeidat 2026, PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)):

| Site | % | UBERON |
|---|---|---|
| Lower extremity | **45.4%** | **UBERON:0002103** (hindlimb; exact synonym "lower limb") |
| Upper extremity | **25.4%** | **UBERON:0002102** (forelimb; exact synonym "upper limb") |
| Trunk | **15.1%** | — |
| Pelvis | **5.4%** | — |
| Head/neck | **3.6%** | — |

Concordant single-institution data: lower extremity 55.2%, upper extremity 23.9%, thorax 9.0%, pelvis 8.2%, extremity overall **79.1%** ([The Oncologist 2024;29(4):e544](https://academic.oup.com/oncolo/article/29/4/e544/7492632), n=134). The thigh (**UBERON:0000376**, hindlimb stylopod) is a characteristic site.

**Rare primary sites documented:** heart ([PMID 42559995](https://doi.org/10.1016/j.jaccas.2026.109000)); breast ([PMID 42578207](https://pmc.ncbi.nlm.nih.gov/articles/PMC13456736/)); bone — primary osseous low-grade MFS of clavicle ([PMC7529489](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7529489/)); retroperitoneum; uterus (the Nara-F/Nara-H cell lines derive from a uterine mass, [Lucarelli et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)); skin (MedGen hierarchy term "myxofibrosarcoma of skin").

**Secondary organ involvement:** **lung (UBERON:0002048)** is the dominant metastatic target; regional lymph nodes and retroperitoneum in the epithelioid variant ([Nascimento et al. 2007, PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/); [Isaacson et al. 2025, PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/) — "frequently to regional lymph nodes"). Bone invasion occurs by direct extension ([PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).

**Body systems:** musculoskeletal/connective tissue (primary); respiratory (metastatic); lymphatic (epithelioid variant); peripheral nervous system by encasement (sciatic nerve, [PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)); cardiovascular (rare primary cardiac).

### 7.2 Tissue and cell level

- **Subcutaneous tissue / hypodermis — UBERON:0002072**, and **subcutaneous adipose tissue — UBERON:0002190**. This is the characteristic compartment: in the 44-case epithelioid series, **39 of 41 cases with known depth involved the subcutis**, one was limited to dermis, one to skeletal muscle ([Isaacson et al. 2025, PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/)).
- **Superficial fascia — UBERON:0011818.** The fascial plane is the conduit for the tail sign.
- **Skeletal muscle tissue — UBERON:0001134** (subfascial/deep tumours; ~6/17 in Nascimento's series; two-thirds deep-seated in [Willems et al. 2006](https://www.nature.com/articles/3800550)).
- **Cell populations:** neoplastic **fibroblasts (CL:0000057)** with variable **myofibroblastic (CL:0000186)** differentiation; stromal fibroblasts and tumour-vessel pericytes expressing **TEM-1/endosialin/CD248**; infiltrating **macrophages (CL:0000235)** and CD8+ T cells.

### 7.3 Subcellular level

No MFS-specific subcellular pathology (no misfolding/aggregation/organelle disease). The relevant compartments follow from the driver genes: **nucleus** (TP53, RB1, ATRX chromatin/telomeric function), **plasma membrane** (integrin-α10, AXL, MET receptors), **cytoplasm/cytoskeleton** (TRIO–RAC–PAK), and **extracellular space/ECM** (myxoid matrix). GO Cellular Component IDs were not individually verified in this session and are therefore not quoted.

### 7.4 Localization and lateralization

- **Unilateral and solitary** at presentation; MFS is not a bilateral or symmetric disease. No HPO lateralization term applies.
- **Depth:** classically superficial (subcutaneous), but deep/subfascial tumours are well recognized. Notably, "**superficial tumors were also associated with greater recurrence rate**" (p<0.05) ([Sci Rep 2024, PMID 38365844](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)) — a counter-intuitive finding plausibly reflecting unplanned "lumpectomy" excisions of superficial masses mistaken for benign lesions.
- **Growth pattern:** multinodular with "alternation of hypercellular and hypocellular myxoid areas" and discontinuous multidirectional fascial extension ([Nascimento et al. 2007, PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)).

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** adult/geriatric; **sixth to eighth decades** ([Nishio & Nakayama 2023, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); median 64 y (SEER), 62 y (SEER 2000–2015), 60.5 y (low-grade series), 71 y (epithelioid series), 66 y (cytogenetic series), 65 y mean (German series).
- **Age range is wide:** 14–90 years in the epithelioid series ([PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/)); 43–89 years in Nascimento's ([PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)).
- **Congenital/paediatric onset:** essentially absent. HPO onset term: adult onset (HP ID not verified in this session).
- **Onset pattern:** **insidious and chronic** — a painless, slowly enlarging mass. Symptom duration at presentation ranged 1–24 months, **median 3 months** ([PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)). This indolence drives diagnostic delay and unplanned excision.

### 8.2 Progression

**Staging:** AJCC TNM for soft-tissue sarcoma of trunk/extremity (e.g., T4N0M0 Stage IIIB for a 32-cm tumour, [PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)). **Grading** is the dominant prognostic axis.

**Three-tier histological grading** (Mentzel et al. 1996, Am J Surg Pathol 20:391–405 — *cited secondhand; I did not retrieve the primary record*), as operationalized by [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/):

| Grade | Cellularity | Nuclear pleomorphism | Mitoses | Necrosis |
|---|---|---|---|---|
| Low | Low | Rare | Rare | Absent |
| Intermediate | Moderate | Mild/moderate | <10/10 HPF | Absent |
| High | High | Pronounced | ≥10/10 HPF | Present |

Myxoid stroma must comprise **≥10%** of the tumour; elongated, curvilinear, thin-walled vessels are definitional.

**FNCLCC grading** is used in parallel; SEER grade distribution: G1 15.8%, G2 35.8%, G3 17.5%, G4 14.5%, unknown 16.4% ([Obeidat 2026, PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)).

**A key limitation of grading in low-grade disease**, from the definitive low-grade study (49 cases, strict criteria: ≥30% myxoid, ≤20% solid, ≤10% focal necrosis):

> "Neither grading scheme effectively differentiated grade I from grade II outcomes… **even the blandest LGMFS still carries a recurrent potential that cannot be foreseen by either different grading schemes or other clinicopathologic parameters**," though tumours >5 cm and those with necrosis face elevated metastatic risk.
> — [Huang et al. 2004, Hum Pathol, PMID 15138937](https://www.sciencedirect.com/science/article/abs/pii/S0046817704000553)

**Progression rate and course:** slow local growth; **relapsing–remitting locally, progressive systemically**. The disease course is best described as a **stepwise escalation model** (§6.1 Step 9).

- Local recurrence rate across series: **10–61%** ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); specific values: 16% ([Look Hong 2013, n=69](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)), 35.8% ([Oncologist 2024, n=134](https://academic.oup.com/oncolo/article/29/4/e544/7492632)), 48.1% ([Sci Rep 2024, n=52](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)), 57% ([Huang 2004, low-grade, n=49](https://www.sciencedirect.com/science/article/abs/pii/S0046817704000553)), 10% after neoadjuvant RT ([Cancers 2023, n=40, PMID 37345181](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).
- Median time to local recurrence: **16 months**; median time to distant recurrence: **10 months** ([Look Hong 2013, PMID 22890594](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)).
- Distant metastasis: **16–38%** for intermediate/high grade ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); 16% ([Look Hong 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)), 17.2% ([Oncologist 2024](https://academic.oup.com/oncolo/article/29/4/e544/7492632)), 7.7% ([Sci Rep 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)), 22.5% after neoadjuvant RT ([Cancers 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).
- **Duration:** chronic; surveillance is lifelong in practice, though "after 10 years, likelihood of recurrence is small and follow-up should be individualized by subtype" (NCCN STS, secondary summary).

### 8.3 Patterns

- **Remission is treatment-induced only.** No spontaneous regression is documented. Complete surgical resection with adequate margins is the only curative modality.
- **Critical period for intervention:** the **first, definitive operation**. Unplanned ("whoops") excision is a measurable, modifiable determinant of recurrence — "unplanned surgery showed significantly worse outcomes than planned surgery (p<0.05)," alongside positive margins (92.3% recurrence with R1/R2 vs 33.3% with R0) ([Sci Rep 2024, PMID 38365844](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)). "Mandatory pre-operative tissue biopsy and prompt referral to a specialist sarcoma center are essential to prevent diagnostic delay, unplanned excision, and the associated risk of tumor progression" ([PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).
- **Second critical window:** the first 12 months post-treatment — "local recurrence within 12 months associates with higher mortality" ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**Incidence — note the substantial inter-source discrepancy:**

| Estimate | Source |
|---|---|
| "less than **0.1 per 100,000** each year" | [Nishio & Nakayama 2023, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/) |
| Age-adjusted incidence rose from **0.01 to 0.29 per 100,000**, APC **6.4% (95% CI 5.4–7.5)**, 1992–2022 | [Obeidat 2026, SEER n=1,879, PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/) |
| MFS ~**3–5% of all soft-tissue sarcomas** | secondary summaries |
| Incidence of MFS rose faster than STS overall, 2000–2015 (**2.59% vs 1.25%** annual growth) | [Dahl et al. 2023, SEER n=1,440, PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824) |

The rising incidence is **very likely diagnostic reclassification rather than true biological increase** — MFS was carved out of "myxoid MFH" in 2002, so registry capture improved sharply thereafter. Orphanet (ORPHA:79105) prevalence data could not be retrieved; the Orphanet page returned a bot-verification interstitial.

**Expected future burden:** "Considering the ongoing trend of increasing lifespans across many nations, **MFS is likely to become the most common musculoskeletal sarcoma in the future**" ([Lucarelli et al. 2023, PMID 37958307](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)).

### 9.2 Genetic etiology parameters — **NOT APPLICABLE**

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** — somatic/sporadic; no OMIM entry; no familial MFS described |
| Penetrance | **Not applicable** |
| Expressivity | **Not applicable** (histological grade variability is somatic, not germline expressivity) |
| Genetic anticipation | **Not applicable** — no repeat expansion |
| Germline mosaicism | **Not applicable** |
| Founder effects | **Not applicable** |
| Consanguinity | **Not applicable** |
| Carrier frequency | **Not applicable** |

The only germline-genetics relevance is **downstream**: an MFS at an unusual site or in a young patient may warrant consideration of Li-Fraumeni syndrome, and a history of childhood radiotherapy for retinoblastoma is relevant context. Neither is an established indication supported by a primary MFS study I retrieved.

### 9.3 Population demographics

- **Race/ethnicity (SEER, n=1,879):** White 79.1%, Asian/Pacific Islander 11.9%, Black 6.5% ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)). These proportions largely track the US age-structured population and registry catchment; **no study I retrieved demonstrates a genuine ethnic predisposition.**
- **Sex ratio:** approximately **1.1–1.2 : 1 (M:F)**. SEER 53.7% male; MGH 55% male; German series 54.5% male; epithelioid series 28 M : 16 F; low-grade series 26 M : 23 F. [Willems et al. 2006](https://www.nature.com/articles/3800550) reported equal distribution.
  - One demographic nuance: "A greater proportion of patients **under 30** diagnosed with MFS were female when compared to STS (**49.6% vs 45.4%**)" ([Dahl et al. 2023, PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824)).
- **Geographic distribution:** no endemic area; MFS occurs worldwide. Large cohorts exist from the US (SEER, MSKCC, MGH), Japan (Ogura, Takeuchi), Germany/Austria (Heitzer, Oncologist series), Italy (Colia, Laranga, Vanni), the Netherlands (van Oost, Rijs), Taiwan (Tsai), and China (Sci Rep 2024). **No geographic clustering of specific variants has been reported.**
- **Age distribution:** heavily skewed to the elderly; sharply rising incidence with age; median 62–71 across series.

---

## 10. Diagnostics

### 10.1 Clinical tests

**Laboratory tests and biomarkers.** **There is no diagnostic blood test, no serum biomarker, and no circulating marker validated for MFS.** The single prognostic laboratory association retrieved is serum creatine kinase (§3.2), from one 52-patient cohort. Record this domain as an explicit gap.

**Imaging.**

*MRI is the primary modality* and MFS has a near-pathognomonic signature:

- **Signal:** low-to-intermediate T1, high T2 (reflecting myxoid water content), with diffuse enhancement; high-grade lesions add haemorrhage and necrosis ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)).
- **The "tail sign"** — multifocal, multidirectional fascial extension. Operational definition used in a neoadjuvant-RT cohort: **≥10 mm length, ≥2 mm width** ([Cancers 2023, PMID 37345181](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).
- **Prognostic MRI features:** high myxoid matrix content, high contrast enhancement, and the infiltrative tail pattern all mark elevated local-recurrence risk. Reported quantitative associations (secondary summaries of the imaging literature): 5-year RFS **75.6%** with tail-like pattern vs **90.9%** with solid pattern; 2-year local-relapse-free probability **64.8%** with tail sign vs **87.7%** without.
- **Most powerful retrieved MRI prognosticator:** "The presence of a **vascular pedicle** demonstrated the strongest prognostic value, associated with worse disease-free survival (**HR 5.85; p=0.009**) and overall survival (**HR 9.58; p=0.006**). Post-treatment tail sign presence predicted worse disease-free survival (**HR 6.99; p=0.019**). Tumor necrosis percentage showed no significant association" ([Cancers 2023, n=40, PMID 37345181](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).
- **Pathological vs radiological infiltration are not the same thing:** in 68 treatment-naïve UPS/MFS patients, MRI-defined diffuse infiltration (DI), tail-sign radiological infiltration (RI), and report-documented pathological infiltration (PI) occurred in 75.0%, 76.5%, and 60.3% respectively. "RI positivity was more frequent among patients with PI, whereas **DI showed no clear relationship with PI or RI**." Both DI (HR 3.30; 95% CI 1.05–16.51; p=0.040) and RI (HR 4.26; 95% CI 1.31–22.29; p=0.013) independently predicted worse PFS ([Ariga et al. 2026, Curr Oncol, PMID 42930139](https://pmc.ncbi.nlm.nih.gov/articles/PMC13703746/)).

*MRI pitfall — critical for knowledge-base capture:* "The tumor's **fluid-rich myxoid matrix produces MRI signal characteristics that closely mimic benign vascular lesions**" — a 35-cm MFS was initially reported as cavernous lymphangioma ([PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).

*FDG-PET/CT:* high-grade MFS shows higher FDG uptake than low-grade; useful for restaging and treatment-response assessment ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)). Caution: post-radiation inflammatory change also takes up FDG ([PMID 42877722](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)).

**Functional tests and electrophysiology:** **not applicable** to diagnosis. Functional assessment is relevant post-treatment (TESS, §3.3).

**Biopsy / histopathology — the diagnostic gold standard.** Core-needle or incisional biopsy at a sarcoma centre.

*Microscopic features:*
- Multinodular, infiltrative architecture with alternating hypercellular and hypocellular myxoid zones
- Myxoid stroma comprising ≥10% of the tumour
- **Elongated, thin-walled, curvilinear vessels** — the definitional vascular pattern
- **Pseudolipoblasts** — vacuolated cells whose vacuoles contain **acidic stromal mucin, not lipid**
- Variable nuclear pleomorphism, multinucleated giant cells, mitoses, and (high grade) necrosis
([Nascimento et al. 2007, PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/); [DermNet NZ, myxofibrosarcoma pathology](https://dermnetnz.org/topics/myxofibrosarcoma-pathology); [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/))

*Immunohistochemistry — the central diagnostic difficulty:*

> "The diagnosis of MFS is challenging due to a **lack of well-characterized immunohistochemical markers**."
> — [Nishio & Nakayama 2023, PMID 37835765](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)

> "The diagnosis is challenging due to the **unavailability of specific immunohistochemical markers** and is based on the analysis of cytomorphologic features."
> — [Vanni et al. 2022, PMID 35782752](https://doi.org/10.1177/17588359221093973)

| Marker | Result | Role |
|---|---|---|
| Vimentin | Positive | Non-specific |
| SMA, MSA, CD34 | Occasionally / weakly positive | Non-specific |
| **S-100, desmin, pan-keratin** | **Negative** | Exclusionary |
| TEM-1 / endosialin / CD248 | **88.2–100% positive** | Not diagnostic; a **surgical-guidance target** |
| GLUT-1 | — | Useful to distinguish MFS from nodular fasciitis |

In Nascimento's epithelioid series, "**Immunostains were negative for all markers studied**" (pan-keratin, S-100, desmin, α-SMA) ([PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)) — MFS is, operationally, a diagnosis of morphology plus exclusion.

*p53 IHC has prognostic rather than diagnostic value:* "a positive p53 immunostaining is related to a poor [prognosis]"; multivariate risk factors for poor OS were age >60, metastasis at presentation, and positive IHC-p53 (P=.003, P=.000, P=.002 respectively) ([Laranga et al. 2024, PMID 38825319](https://doi.org/10.1016/j.labinv.2024.102088)). MET IHC positivity correlated with high grade (P=.034).

### 10.2 Genetic testing

**Recommended approach:** **somatic tumour profiling, not germline testing.** Genetic testing in MFS serves three purposes: (a) excluding fusion-driven mimics, (b) identifying actionable targets for trial enrolment, (c) prognostication.

| Modality | Utility in MFS |
|---|---|
| **Fusion/translocation testing (FISH, RNA-based)** | **High — exclusionary.** Test *DDIT3* (myxoid liposarcoma) and *FUS::CREB3L2* (low-grade fibromyxoid sarcoma). "Fusion testing is used to **exclude** myxoid liposarcoma (DDIT3) and low-grade fibromyxoid sarcoma (FUS::CREB3L2), **not to confirm** myxofibrosarcoma" ([Pathology Outlines–derived summary](https://www.pathologyoutlines.com/topic/softtissuemyxofibrosarcoma.html)) |
| **Targeted NGS panels** | **Moderate–high.** "These findings support the use of expanded molecular profiling in myxofibrosarcomas to **detect drug-able targets to allow patients to participate in basket trials**" ([Heitzer et al. 2017, PMID 28776571](https://pubmed.ncbi.nlm.nih.gov/28776571/)). AACR Project GENIE is the reference panel dataset |
| **WES / WGS** | **Research-grade; superior for SV and chromothripsis detection.** Panels systematically under-call the deletions and SVs that dominate MFS |
| **CMA / karyotype** | Confirms complex karyotype; **no diagnostic specificity** ([Willems 2006](https://www.nature.com/articles/3800550)) |
| **Germline WES/WGS, single-gene, mtDNA, repeat expansion** | **Not indicated** |
| **Methylation profiling** | Research-grade; three prognostic subtypes defined ([Ogura 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/)) |
| **RNA-seq** | Research-grade; supports the ITGA10/PPP2R2B prognostic signature ([Hu 2020, PMID 31742892](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933343/)) |
| **Liquid biopsy / ctDNA** | **Investigational.** "Personalized, tumor-informed ctDNA assays can detect MRD and have prognostic value after definitive therapy, surgery and (neo)adjuvant radiotherapy, in localized STS patients" ([ASCO 2024 abstract, JCO 42(16_suppl):11537](https://ascopubs.org/doi/10.1200/JCO.2024.42.16_suppl.11537)). Circulating tumour cells have been isolated from a locally advanced MFS patient via microfluidic chip cell sorter. **No validated clinical assay for MFS exists** |

### 10.3 Clinical criteria and differential diagnosis

**Diagnostic criteria:** WHO Classification of Soft Tissue and Bone Tumours, 5th ed. (2020), supported by FNCLCC and Mentzel three-tier grading. There is no DSM/ICD symptom-based criterion set.

**Differential diagnosis:**

| Mimic | Distinguishing feature |
|---|---|
| **Myxoid liposarcoma** | Plexiform ("chicken-wire") capillary network vs MFS's curvilinear vessels; **true lipoblasts with clear lipid vacuoles** vs MFS pseudolipoblasts with mucin-filled vacuoles; **DDIT3 (FUS::DDIT3) fusion present** |
| **Low-grade fibromyxoid sarcoma** | **FUS::CREB3L2 fusion**; bland uniform cytology; MUC4 positive |
| **Nodular fasciitis** | Benign; tissue-culture–like growth; **GLUT-1 helps distinguish**; *USP6* rearrangement |
| **Undifferentiated pleomorphic sarcoma (UPS)** | Lacks the myxoid stroma and curvilinear vasculature; genomically near-identical but **immunologically distinct** (see §6.4) |
| **Intramuscular/cellular myxoma** | Benign; hypocellular, bland, *GNAS*-mutant |
| **Myxoid neurofibroma / neurothekeoma / schwannoma** | **S-100 / SOX10 positive** (MFS is negative) |
| **Carcinoma, melanoma, myoepithelial carcinoma** | Keratin / S-100 / SOX10 positive. Critical for the epithelioid variant — three "eMFS" cases at atypical sites were reclassified after **NRAS Q61R + UV mutational signature** were found ([Isaacson et al. 2025, PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/)) |
| **Pleomorphic liposarcoma / pleomorphic rhabdomyosarcoma** | Lineage markers (desmin, myogenin) |
| **Cardiac myxoma** (for cardiac MFS) | "When Recurrent Myxoma Is Not a Myxoma" ([PMID 42559995](https://doi.org/10.1016/j.jaccas.2026.109000)) |
| **Benign vascular lesion / lymphangioma** (on imaging) | MFS mimics these on MRI; **biopsy mandatory** ([PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)) |

### 10.4 Screening

**No population screening exists or is indicated.** MFS incidence (~0.1–0.3/100,000/yr) is far below any screening threshold, there is no precursor lesion, and no screening test exists. Newborn, carrier, cascade, and prenatal screening are **not applicable**.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

**Population-level (SEER, n=1,879, 1992–2022):**

| Endpoint | Rate (95% CI) |
|---|---|
| 5-year overall survival | **74.3% (72.2–76.5)** |
| 5-year cancer-specific survival | **85.2% (83.4–87.0)** |
| 10-year overall survival | **62.1% (59.5–64.9)** |
| 10-year cancer-specific survival | **80.1% (77.9–82.3)** |

— [Obeidat 2026, PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)

**Other series** (note the wide spread, driven by case mix and grade):

| Series | 5-y OS | Notes |
|---|---|---|
| SEER 2000–2015 (n=1,440) | **67%** (vs 79% for all STS) | [Dahl 2023, PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824) |
| Review-level pooled | **67.7%**; median OS ~155 months | [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/) |
| MGH surgical (n=69) | **61%** overall; **53%** for high grade | [Look Hong 2013, PMID 22890594](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/) |
| German localized (n=134) | **74.9%** | [Oncologist 2024;29(4):e544](https://academic.oup.com/oncolo/article/29/4/e544/7492632) |
| Chinese primary (n=52) | **75%** | [Sci Rep 2024, PMID 38365844](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/) |
| Low-grade MFS (n=49) | 5-y disease-specific mortality **4.4%**; metastasis-free **90%** | [Huang 2004, PMID 15138937](https://www.sciencedirect.com/science/article/abs/pii/S0046817704000553) |

**Survival is improving:** "Survival increased for patients diagnosed after 2008 for both STS (**9.4%**) and MFS (**13.2%**)" ([Dahl 2023, PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824)).

**Advanced/metastatic disease carries a poor prognosis:** median OS **~12 months** on first-line anthracycline+ifosfamide and **~12 months** on high-dose ifosfamide ([Colia et al. 2017, Clin Sarcoma Res, PMID 28852467](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568720/)).

**Competing mortality is a dominant feature** in this elderly population: the SEER competing-risks analysis "confirmed these associations with **attenuated effect sizes, particularly for age**," and the authors recommend "the competing risks framework offers clinically relevant estimates for counseling elderly patients with significant non-cancer mortality risks" ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)). Note the ~11-point gap between 5-year OS (74.3%) and CSS (85.2%) — much of the death in MFS cohorts is **not from MFS**.

### 11.2 Morbidity and function

- **Dominant morbidity:** repeated local recurrence and repeated surgery; progressive loss of limb function; risk of amputation. In 40–60% of patients who recur, recurrence is **multiple** ([Lucarelli et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)).
- **Treatment-related morbidity:** radiation fibrosis, traction bronchiectasis and architectural distortion after thoracic RT ([PMID 42877722](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)); ifosfamide encephalopathy (contributed to a death in a palliative setting, [PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)); second primary malignancy after re-irradiation.
- **QoL instruments:** TESS and EORTC QLQ-C30 (§3.3); TESS ≥80 as the clinically meaningful threshold ([Hikmet 2025, PMID 40812216](https://doi.org/10.1016/j.clon.2025.103910)).

### 11.3 Disease course and complications

Complications documented in retrieved literature: pulmonary metastasis; regional lymph-node metastasis (epithelioid variant); bone invasion and pathological fracture; cutaneous fungation; superinfection/bacteraemia of necrotic masses; neurovascular encasement; venous occlusion (cardiac variant).

**Recovery potential:** cure is achievable with complete resection, particularly for localized low-grade extremity tumours in younger patients. "Myxofibrosarcoma demonstrates **favorable intermediate-term survival, particularly for localized extremity tumors in younger patients**" ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)). Untreated or incompletely treated disease is progressive and ultimately fatal.

### 11.4 Prognostic factors

**Clinical/pathological — multivariate, SEER (n=1,879):**

| Factor | HR (95% CI) | p |
|---|---|---|
| Age 75+ vs <40 | **19.77 (12.10–32.30)** | <0.001 |
| Distant vs localized stage | **5.43 (3.66–8.05)** | <0.001 |
| Grade III | 1.87 (1.25–2.78) | 0.002 |
| Grade IV | 1.79 (1.23–2.61) | 0.002 |
| Non-extremity site | 1.43 (1.15–1.77) | 0.001 |
| No surgery | 1.82 (1.15–2.88) | 0.011 |
| No radiotherapy | 1.30 (1.05–1.60) | 0.015 |

— [Obeidat 2026, PMID 42363555](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/). **Age is the single dominant prognostic variable**, reflecting both cancer-specific and competing mortality.

**Additional validated factors:**
- **Margin status** is the dominant determinant of local control: "**Positive/close (<1 mm) margin status (HR 4.34, P = 0.030) predicted worsened local recurrence-free survival**" ([Look Hong 2013, PMID 22890594](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)); 92.3% recurrence with R1/R2 vs 33.3% with R0 ([Sci Rep 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)).
- **Tumour size** — OS HR 1.12 (P=0.004); distant metastasis HR 1.16 (P=0.004) ([Look Hong 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)); size >10 cm predicted worse 5-y EFS (P=.023) ([Laranga 2024](https://doi.org/10.1016/j.labinv.2024.102088)); >5 cm plus necrosis raised metastatic risk even in low-grade disease ([Huang 2004](https://www.sciencedirect.com/science/article/abs/pii/S0046817704000553)).
- **Unplanned surgery** ([Sci Rep 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)).
- **Imaging:** vascular pedicle (DFS HR 5.85, OS HR 9.58); tail sign; diffuse/radiological infiltration ([Cancers 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/); [Ariga 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13703746/)).

**Prognostic biomarkers (molecular/IHC):**

| Biomarker | Finding | Source |
|---|---|---|
| **RB1 loss** | "prognostic factor for adverse recurrence-free survival"; more frequent in high- than low-grade | [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/) |
| ***TP53* SNV+CNV together** | Correlated with local recurrence (P=.038) and distant metastasis (P=.016); 5-y EFS **HR 2.5, P=.017** | [Laranga 2024, PMID 38825319](https://doi.org/10.1016/j.labinv.2024.102088) |
| **p53 IHC positivity** | Independent risk factor for poor OS (P=.002) | [Laranga 2024](https://doi.org/10.1016/j.labinv.2024.102088) |
| **CDK6 overexpression** | "independently predicted inferior metastasis-free and disease-specific survival"; 27.2% overexpressed / 23.6% amplified | [Tsai 2012, PMID 22476749](https://link.springer.com/article/10.1245/s10434-012-2317-3) |
| **ITGA10 expression** | "the strongest predictor of disease-specific death and distant metastasis" among 64 high-grade MFS | [Okada 2016, PMID 27577794](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/) |
| **TRIO/RICTOR co-amplification** | Worse DSS in the ITGA10-high subset | [Okada 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/) |
| **ITGA10 + PPP2R2B 2-gene signature** | RFS HR 2.966; DSS HR 2.283; AUC 0.83 | [Hu 2020, PMID 31742892](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933343/) |
| Panel: ITGA10, CD109, CDK6, CDKN2A, MET, CCND1, EZR overexpression | Predicts adverse survival | [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/) |
| **Methylation subtype (A/B/C)** | Associated with driver combination, outcome, immune composition | [Ogura 2018, PMID 30018380](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/) |
| **Diffuse (>50%) epithelioid morphology** | All metastasizing eMFS had diffuse epithelioid primaries (P=0.09); grade did NOT predict recurrence or metastasis in eMFS (P=0.67, 0.90) | [Isaacson 2025, PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/) |

---

## 12. Treatment

### 12.1 Surgery — the backbone

**Wide R0 resection is the standard and the only curative modality** ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/); [Vanni 2022](https://doi.org/10.1177/17588359221093973)). A minimum **2 cm margin** is recommended to minimize recurrence ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)). Limb salvage is preferred over amputation. In SEER, **90.5%** of patients underwent surgery; surgery alone was the single most common modality (43.6%) ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)).

The rate-limiting problem is anatomical, not technical: the infiltrative tails extend beyond the macroscopic tumour, so wide excision still yields microscopically positive margins.

**NCIT:** Limb Salvage Procedure — **NCIT:C16042**.

**Fluorescence-guided surgery (investigational, directly addresses the margin problem):**

> "**TEM-1 was identified as the most suitable biomarker for FGS in MFS** based on higher tumor-to-background (TBR) staining intensity compared to VEGF-A and PDGFR-α, regardless of preoperative therapy… TEM-1-targeted FGS tracers should be further investigated to optimize MFS treatment."
> — [Rijs et al. 2023, Biomedicines, PMID 36979961](https://pmc.ncbi.nlm.nih.gov/articles/PMC10046284/)

TEM-1/CD248 expression is "absent or very limited on benign tissues such as subcutaneous fat, epidermis, muscle and fascia, suggesting that TEM-1 targeted fluorescence imaging can allow surgeons to assess tumor involvement of the fascia." Mean staining intensity 81 in tumour; mean TBR 3.1.

### 12.2 Radiotherapy

Combined surgery + RT is associated with lower local recurrence, at doses typically **50–70 Gy** ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); documented regimens include 66 Gy/33 fx IMRT ([PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)) and 60 Gy/30 fx adjuvant ([PMID 42877722](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)). **Neoadjuvant RT followed by surgery is favoured in MFS specifically because of its infiltrative growth pattern**, and a neoadjuvant-RT cohort achieved a notably low 10% local recurrence rate ([Cancers 2023, n=40, PMID 37345181](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).

Registry support: RT was used in 48.9% of SEER patients and "radiotherapy was associated with improved survival in adjusted analyses" (no-RT HR 1.30), though the authors caution that "unmeasured confounders (surgical margin status, radiation field and dose, and performance status) **preclude causal interpretation**" ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)). The benefit "remains controversial" per [Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/).

A mechanistically important negative: unlike in UPS, **neoadjuvant RT did not induce cytotoxic T-cell infiltration or deplete myeloid cells in MFS** ([van Oost 2025, PMID 40601026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222583/)) — radio-immunotherapy combinations may therefore not transfer from UPS to MFS.

**NCIT:** Radiation Therapy — **NCIT:C15313**.

### 12.3 Pharmacotherapy

**Chemotherapy is of limited and contested benefit in MFS.** Only 7.4% of SEER patients received it ([Obeidat 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)); 22.4% in the German localized series, where "**Chemotherapy did not have a significant impact on DMFS, regardless of tumor stage**" ([Oncologist 2024](https://academic.oup.com/oncolo/article/29/4/e544/7492632)). In the MGH series, receipt of chemotherapy was *associated with* distant metastasis (HR 3.50, P=0.048) — almost certainly confounding by indication ([Look Hong 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)).

| Agent / regimen | NCIT | Setting | Outcome |
|---|---|---|---|
| **Doxorubicin** (anthracycline) | **NCIT:C456** | 1st line advanced | Backbone |
| **Epirubicin 105 mg/m² + ifosfamide 9000 mg/m² q3w** | ifosfamide **NCIT:C564** | 1st line, n=13 | **31% PR**, 23% SD, 46% PD; **median PFS 4 mo, median OS 12 mo** ([Colia 2017, PMID 28852467](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568720/)) |
| **High-dose ifosfamide 14 g/m²/cycle, 14-day continuous infusion** | NCIT:C564 | 2nd+ line, n=28 | **36% PR**, 14% SD, 50% PD; **median PFS 4 mo, median OS 12 mo** ([Colia 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568720/)) |
| **Gemcitabine**-based (± docetaxel) | gemcitabine **NCIT:C66876** | Doxorubicin-refractory metastatic | **57% radiological response**; median OS 11.4 mo ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)) |
| **Trabectedin** | **NCIT:C1691** | Advanced | Median OS 8.1–11.3 mo ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)) |
| **Eribulin** | **NCIT:C96748** | Advanced (Japanese cohort) | Median OS 11.1 mo ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)) |
| **Pazopanib** (multi-TKI) | **NCIT:C74547** | Refractory STS; **the only FDA-approved agent for refractory UPS/MFS** | 50% SD; mixed efficacy ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)); historical ORR ~4% in this setting (ENVASARC comparator benchmark) |

The field's assessment: "**myxofibrosarcoma may be a chemotherapy-resistant entity**" ([Oncologist 2024](https://academic.oup.com/oncolo/article/29/4/e544/7492632)); "The systemic treatment options for advanced disease are limited" ([Nishio & Nakayama 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)).

**Pharmacogenomics:** No MFS-specific PharmGKB/CPIC guideline exists. General sarcoma-relevant PGx (e.g., anthracycline cardiotoxicity, ifosfamide neurotoxicity) applies but is not MFS-specific. Ifosfamide encephalopathy is a documented, sometimes fatal toxicity in this population ([PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)).

### 12.4 Immunotherapy — a cautionary record

This is the area where MFS-specific data most clearly diverge from UPS, and where a disease knowledge base is at greatest risk of over-stating benefit.

| Trial | Regimen | Result |
|---|---|---|
| **SARC028** (NCT02301039) | Pembrolizumab (**NCIT:C106432**) | 40% ORR in the initial 10-patient UPS cohort; **23%** in the UPS expansion. MFS ORR reported as **28.6%** in a secondary subtype analysis |
| **PEMBROSARC** (TLS-selected) | Pembrolizumab | 30% ORR overall; **0% response rate in MFS** |
| **SU2C-SARC032** | Neoadjuvant pembrolizumab + RT | 68% 2-year DFS |
| **SAINT** | Nivolumab/ipilimumab/trabectedin | 25.3% ORR overall; **50% ORR in the MFS cohort (1 CR, 1 PR)** — n is tiny |
| **Alliance A091401** | Nivolumab + ipilimumab | 16% ORR |
| **Durvalumab + pazopanib** | — | 75% UPS ORR; **0% in MFS** |
| **ENVASARC** (NCT04480502) | Envafolimab ± ipilimumab, UPS **or MFS** — a dedicated MFS-inclusive pivotal trial | **FAILED.** Required ≥9/82 responses (11%) by BICR to beat pazopanib's 4% benchmark; achieved **4/82**. TRACON terminated development 1 July 2024 |

Sources: [Wu et al. 2025, Curr Treat Options Oncol, PMID 40888855](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/); [ENVASARC, NCT04480502](https://clinicaltrials.gov/study/NCT04480502); ENVASARC failure reported via [TRACON SEC 8-K, 1 July 2024](https://www.sec.gov/Archives/edgar/data/1394319/000095017024079290/tcon-20240701.htm) and [CancerNetwork](https://www.cancernetwork.com/view/investigators-discontinue-development-of-envafolimab-for-sarcoma) — **company/news sources, not peer-reviewed**.

**Biomarkers under study:** tertiary lymphoid structures (TLS); PD-L1 expression (**23–73% in UPS; 16–35.6% in MFS**); CD8+ T-cell infiltration; TMB (**low in both**); and "**sarcoma ecotype 3 (SE3)**" — intermediate immune infiltration with M2-like macrophages, mature dendritic cells, and pro-inflammatory neutrophils — which showed superior ICI responsiveness ([Wu et al. 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/)).

**Honest summary:** the MFS-specific evidence for checkpoint blockade is **weak and internally contradictory** (0% in two cohorts, 50% in a 2-patient cohort, negative in the only dedicated pivotal trial). The mechanistic explanation is now available: MFS and UPS have genuinely different immune contextures and different responses to radiation priming ([van Oost 2025, PMID 40601026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222583/)). **Checkpoint inhibition is not standard of care in MFS.**

### 12.5 Targeted and experimental therapies

**Rationally supported targets (preclinical/translational evidence):**

| Target | Rationale | Evidence level |
|---|---|---|
| **CDK4/6** | *CDKN2A/B* deletion + *CDK6* amplification; functional drug screen showed "tumor-specific sensitivity to compounds targeting the cell cycle" | In vitro + PDX ([Pauli 2022, PMID 34728552](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to); [Tsai 2012](https://link.springer.com/article/10.1245/s10434-012-2317-3)) |
| **RAC/PAK + mTOR (dual)** | ITGA10→TRIO→RAC and ITGA10→RICTOR→mTORC2 axes; **EHop-016 + INK128 combination superior to monotherapy in subcutaneous and lung-metastasis models**; INK128 entered phase II for advanced sarcoma | In vivo mouse ([Okada 2016, PMID 27577794](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/)) |
| **AXL** | W451C is MFS-specific and functionally activating; AXL amplified and mRNA-high in MFS; "several AXL-targeted therapeutics are in early clinical trials" | Functional + genomic ([PMID 38369783](https://pmc.ncbi.nlm.nih.gov/articles/PMC11093512/)); **CAB-AXL-ADC trial NCT03425279 completed** |
| **MTAP-deleted (PRMT5/MAT2A synthetic lethality)** | *CDKN2A/B–MTAP* codeletion identified in an MFS patient | Genomic ([Pauli 2022](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)) |
| **p53 restoration / MDM2 axis** | TP53 altered in up to 86.4%; "potentially drugable target" | Correlative ([Laranga 2024](https://doi.org/10.1016/j.labinv.2024.102088)) |
| **PARP / BRCAness** | 40% of tumours carry a BRCAness mutational signature | Genomic hypothesis only — **no MFS PARP-inhibitor trial retrieved** ([Takeuchi 2022](https://pubmed.ncbi.nlm.nih.gov/35484982/)) |
| **MET** | Overexpressed in 46.7–67%, correlates with grade | Correlative ([Nishio 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/); [Laranga 2024](https://doi.org/10.1016/j.labinv.2024.102088)) |

**Gene therapy, cell therapy (CAR-T), and RNA-based therapies: none exist for MFS.** Record as explicit negatives.

### 12.6 Open and recent clinical trials (retrieved from ClinicalTrials.gov API)

| NCT | Title | Status | Phase |
|---|---|---|---|
| **NCT07944105** | **SPARK UPS/MFS**: BET inhibition with ZEN003694 + radiotherapy | Not yet recruiting (start 2027-05) | 1/2 |
| **NCT04480502** | **ENVASARC**: envafolimab ± ipilimumab in UPS/MFS | Unknown (development terminated 2024) | 2 |
| **NCT03425279** | CAB-AXL-ADC ± PD-1 inhibitor in sarcoma | Completed | 1/2 |
| **NCT05711615** | Liposomal doxorubicin + peposertib (DNA-PK inhibitor) | Recruiting | 1 |
| **NCT04332874** | Pembrolizumab + isolated limb infusion (melphalan/dactinomycin) | Recruiting | 2 |
| **NCT07169344** | Hypofractionated 3-week preoperative proton/X-ray RT, localized STS | Recruiting | 2 |
| **NCT07173972** | Dose-escalated hypofractionated definitive proton RT, inoperable STS | Recruiting | 2 |
| **NCT06789172** | OKN4395 + pembrolizumab, solid tumours | Recruiting | 1 |
| **NCT04242238** | DCC-3014 (CSF1R inhibitor) + avelumab | Completed | 1 |
| **NCT06239272** | NRSTS2021: pazopanib maintenance, limited-margin dose-escalated RT, selinexor | Recruiting | 1/2 |
| **NCT06370871** | Brightline-3: brigimadlin (MDM2–p53 inhibitor) + ezabenlimab | Withdrawn | 3 |
| NCT04906876 / NCT05116800 | 9-ING-41 (GSK-3β inhibitor) + gem/doce | Withdrawn | 2 |
| **NCT04991883** | Analysis of the molecular profile of myxofibrosarcoma of the extremities | (observational, identified via search) | — |

— [ClinicalTrials.gov API, query "myxofibrosarcoma"](https://clinicaltrials.gov/api/v2/studies?query.term=myxofibrosarcoma)

Note the pattern: the two MFS-dedicated therapeutic trials (ENVASARC, Brightline-3) failed or were withdrawn; the active pipeline is dominated by **radiotherapy optimization** and **DNA-damage/epigenetic targets** — a shift that matches the biology (chromothripsis, BRCAness, cell-cycle dependency) better than checkpoint blockade did.

### 12.7 Treatment algorithm and supportive care

1. **Suspicious soft-tissue mass → MRI → core-needle biopsy → referral to a sarcoma centre.** Never excise before biopsy.
2. **Localized disease:** wide R0 resection (≥2 cm margins where anatomy permits), with **neoadjuvant RT preferred** given infiltrative growth; adjuvant RT where neoadjuvant was not given.
3. **Positive/close margins:** re-excision; RT.
4. **High-risk large/high-grade tumours:** consider chemotherapy within a trial — the evidence for benefit is weak.
5. **Advanced/metastatic:** anthracycline ± ifosfamide first line; gemcitabine ± docetaxel, trabectedin, eribulin, or pazopanib subsequently; prioritize clinical-trial enrolment.
6. **Surveillance:** history and examination every 3–6 months for 2–3 years, then annually; **MRI preferred for extremity/trunk**, CT for retroperitoneum; chest imaging for pulmonary metastases (NCCN STS v1.2025, secondary summary).
7. **Supportive care:** pain control, wound management for fungating lesions, infection management, nutrition.
8. **Rehabilitation:** physical and occupational therapy post–limb salvage, guided by TESS; the documented recovery from bedridden to independent ambulation after nerve-sparing salvage plus rehabilitation illustrates the ceiling ([PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)).
9. **Goal-concordant care** matters in this elderly, competing-mortality-heavy population — explicitly modelled in the retrieved case-based review ([PMID 43049795](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)).

### 12.8 Personalized medicine

The operative model for MFS is **functional precision oncology**, because the genomics alone rarely yield a Tier I target:

> "In the absence of a large cohort of clinically similar cases, high-throughput drug screening was performed on the patient-derived cells, and compared with two other myxofibrosarcoma lines and a benign fibroblast line to functionally identify tumor-specific drug sensitivities… **This study demonstrates the potential of functional testing to aid clinical decision making for patients with rare or molecularly complex malignancies when combined with comprehensive genomic profiling.**"
> — [Pauli et al. 2022, Mol Cancer Res, PMID 34728552](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)

---

## 13. Prevention

### 13.1 Primary prevention

**None available.** MFS has no modifiable established risk factor other than avoiding unnecessary therapeutic radiation. There is no vaccine, no chemoprevention, and no lifestyle intervention with demonstrated effect. **Record as an explicit negative.**

The one actionable principle: minimize radiation dose and field in patients with germline cancer-predisposition syndromes (retinoblastoma, NF1, Li-Fraumeni), where radiosensitivity for second sarcomas is elevated (secondary sources, §2.2).

### 13.2 Secondary prevention — the highest-yield domain for MFS

Secondary prevention in MFS is not population screening (not feasible) but **prevention of the diagnostic error that drives bad outcomes**:

- **Mandatory pre-operative core biopsy** of any soft-tissue mass before excision.
- **Referral to a specialist sarcoma centre** before definitive surgery — 73.3% of patients in the German localized series were operated at a sarcoma centre ([Oncologist 2024](https://academic.oup.com/oncolo/article/29/4/e544/7492632)), and unplanned surgery independently worsened recurrence ([Sci Rep 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)).
- **Awareness of the MRI mimicry trap** — myxoid tumours reported as benign vascular lesions ([PMID 42598087](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)).
- **Structured post-treatment surveillance** (NCCN schedule, §12.7) to detect recurrence while still resectable — the real "early detection" lever in MFS, because recurrence is common and curable if caught early, whereas pulmonary metastasis generally is not.

### 13.3 Tertiary prevention

- Achieve R0 margins at the first operation — the strongest single determinant of local control.
- Neoadjuvant radiotherapy to address the infiltrative margin problem ([Cancers 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)).
- Surveillance imaging for lung metastasis and for second malignancy in re-irradiated fields ([PMID 42877722](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)).
- Functional rehabilitation to limit disability (TESS-guided).

### 13.4 Immunization, genetic screening, counseling, public health

- **Immunization:** not applicable (no infectious etiology).
- **Genetic screening / carrier screening / PGD / prenatal testing:** **not applicable** — no germline basis.
- **Genetic counseling:** not routinely indicated. Reasonable only if other features suggest an underlying cancer-predisposition syndrome (young age, multiple primaries, suggestive family history) — in which case counseling is for *that syndrome*, not for MFS.
- **Risk stratification models:** none validated for MFS incidence. Post-diagnosis prognostic stratification uses the factors in §11.4.
- **Public health / environmental interventions:** no MFS-specific intervention exists.
- **Prophylaxis:** none.

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy and natural occurrence

| Species | NCBI Taxon | Status |
|---|---|---|
| *Homo sapiens* | NCBI:txid9606 | Primary species |
| *Canis lupus familiaris* (dog) | NCBI:txid9615 | **Naturally occurring MFS documented** |
| *Felis catus* (cat) | NCBI:txid9685 | Myxosarcoma/myxofibrosarcoma described in the veterinary literature |
| *Mus musculus* | NCBI:txid10090 | Experimental models only (see §15) |

*Taxon IDs follow standard NCBI assignments but were not individually re-verified in this session.*

### 14.2 Natural disease in dogs

> "**Milovancev et al.: described 6 cases of canine MFS with 'clinical presentation and histological features equivalent to their human counterparts'** … **'MFS has only been found in dogs'** [among companion animals]; 'it is possible that we are not aware of other companion or domestic animals that can develop MFS'."
> — [Lucarelli et al. 2023, Cancers, PMID 37958307](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/), citing their ref [94] = Milovancev M, Hauck M, Keller C, Stranahan LW, Mansoor A, Malarkey DE. *J Comp Pathol.* 2015;152(1):22–27. **This primary record was not retrieved directly; the citation is secondhand via the review and a search summary.**

Veterinary nomenclature does not map cleanly onto human nomenclature: fibrosarcomas with abundant interstitial proteoglycans are called **myxosarcomas or myxofibrosarcomas**; canine **fibrosarcoma resembles high-grade human MFS**, while canine **myxosarcoma resembles low-grade human MFS** (veterinary review summaries; [Merck Veterinary Manual, Connective Tissue Tumors in Animals](https://www.merckvetmanual.com/integumentary-system/tumors-of-the-skin-and-soft-tissues/connective-tissue-tumors-in-animals)). These are infiltrative tumours of **middle-aged to older dogs and cats**, typically subcutaneous on trunk or limbs — an age and site distribution strikingly parallel to the human disease.

A feline soft-tissue sarcoma classification review explicitly compares feline, canine, and human grading ([Animals (Basel) 2022, PMC9597747](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9597747/)).

### 14.3 Orthologous genes

For the principal somatic drivers, mouse orthologues are *Trp53*, *Rb1*, *Cdkn2a*, *Atrx*, *Nf1*, *Cdk6*, *Itga10*, *Trio*, *Rictor*, *Axl*; canine orthologues exist for all. **NCBI Gene IDs were not individually retrieved in this session and are therefore not quoted.** All are deeply conserved across mammals; the checkpoint pathways (p53, RB/CDK) are conserved to invertebrates.

### 14.4 Veterinary relevance and comparative biology

- **Translational value:** "spontaneously occurring canine STS could represent valuable translational models, due to their higher incidence and clinical similarity to human counterparts" (veterinary review summary).
- **Advantages of the canine model** enumerated by [Lucarelli et al. 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/): spontaneous tumours are more representative than engineered ones; the **intact immune system preserves tumour heterogeneity and microenvironment**; the shorter canine lifespan compresses outcome data collection; dog body size approximates human for surgical/radiotherapy translation; reduced genetic variation within breeds may simplify genetic study.
- **Limitations:** documentation is sparse and no structured canine MFS research protocol exists.
- **A multi-omic human–canine STS comparison** was identified in search results ([bioRxiv preprint](https://www.biorxiv.org/content/10.64898/2026.02.19.701015v1.full)) claiming "extensive molecular homology across species"; **this is an unreviewed preprint and I did not verify its content — treat as unconfirmed.**
- **Breed (VBO):** no breed predisposition for MFS was retrievable. **Not available.**
- **Transmission:** **zero zoonotic potential**; cancer is not transmissible between species (with the unrelated exception of CTVT/DFTD, which are not MFS).

---

## 15. Model Organisms

The definitive resource retrieved is a dedicated review: [Lucarelli et al. 2023, *Modeling Myxofibrosarcoma: Where Do We Stand and What Is Missing?*, Cancers 15(21):5132, PMID 37958307, PMC10650645](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/). All model details below are drawn from it unless otherwise cited.

### 15.1 Model types available

**2D cell lines — ~35 published; Cellosaurus reportedly lists ~12.**

| Cell line | Origin | Notable characteristics |
|---|---|---|
| SFT85-06, SFT79-08, SFT81-12 | Primary tumours | First MFS lines (1992); "double population" morphology |
| **OH931** | Deep thigh mass, grade II–III | Single population; **the only orthotopic deep-tissue model** |
| Nara-F, Nara-H | Uterine mass | Double–single population |
| **NMFH-1** | Superficial knee recurrence | **Cellosaurus CVCL_4661**; >84 chromosomes; ALDH1+ cancer-stem-like fraction |
| **MUG-Myx1** | Thorax recurrence | STR/CNV/LOH-characterized; tumourigenic in NOD/SCID; ALDH1-high stem-like population ([BMC Cancer 2013, PMID 24289252](https://pmc.ncbi.nlm.nih.gov/articles/PMC4219478/)) |
| **MUG-Myx2a / MUG-Myx2b** | Grade 3 primary | Two sub-clones from one tumour — **an explicit intratumoral heterogeneity model**; MUG-Myx2a carries an additional **PTEN** mutation |
| Shef-MFS 01, 02 | Upper limb | ~120 chromosomes |
| NCC-MFS1-C1 … NCC-MFS6-C1 | Various | Series established 2019–2022; **NCC-MFS6-C1 failed to form tumours in nude mice** |
| MF-1, MF-2, MF-3 | Thigh, knee, arm | Grade 3 |
| **MF-R 3** | Patient-derived, spontaneously immortalized | Grows as propagable 3D "**myxospheres**" ([BMC Cancer 2023](https://link.springer.com/article/10.1186/s12885-023-11658-9)) |
| Short-term primary cultures | — | WCM197, USZ20-MFS1, MFS-SN1 |

**3D models:**
- **Spheroids/sarcospheres:** MUG-Myx1 spheroids (5,000 cells, used for 5-ALA photodynamic therapy); **NMFH-1 spheroids — ALDH1+ cells "showed higher resistance to doxorubicin and cisplatin" versus monolayer**, directly modelling the chemoresistance of the clinical disease; USZ20-MFS-1/-2 sarcospheres sensitive to doxorubicin, trabectedin, PU-H71 (HSP90i), and carfilzomib; WCM197 sarcospheres in Matrigel.
- **Collagen scaffolds:** MF-1/MF-2/MF-3 on 3D collagen tested against epirubicin, ifosfamide, and trabectedin, showing "a high degree of variability in the toxicity among the three cultures" — an explicit model of inter-patient heterogeneity ([De Vita et al. 2017, Ther Adv Med Oncol](https://doi.org/10.1177/1758834017737472)).

**In vivo:**
- **CAM (chicken chorioallantoic membrane):** MUG-Myx1, MFS-SN1, and PDX fragments for 5-ALA photosensitizer testing.
- **Subcutaneous xenografts (nude/NSG mice):** most MFS lines engraft readily.
- **Orthotopic:** **OH931 in thigh muscle of athymic mice** — "visible mass in two weeks"; at 6 weeks, histology showed "morphology comparable to the primary tumor with pleomorphic mononuclear cells and multinucleated cells with a complex karyotype immersed in a myxoid matrix." **Only one deep orthotopic MFS model exists.**
- **Lung metastasis model:** luminescent MXF8000 cells via tail vein in NSG mice; PAK and mTOR inhibitors reduced lung luminescence — the in vivo validation of the ITGA10 axis ([Okada 2016, PMID 27577794](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/)).
- **PDX:** Cornillie et al. established **7 successful PDX from 21 MFS patients** (33% take rate) via 25–75 mm³ subcutaneous fragments. Kiyuna et al. established **orthotopic PDX** (subcutaneous first, then re-fragmentation into biceps femoris), testing doxorubicin, pazopanib, temozolomide, irinotecan, cisplatin, and *S. typhimurium* — "irinotecan alone or in combination with temozolomide, or in combination with cisplatinum, decreased tumor growth."

**Genetically engineered mouse models:** **No MFS-specific GEMM exists.** The closest is the **Kirsch *Kras^G12D^;Trp53^fl/fl^* (KP) intramuscular Cre model**, which produces high-grade sarcoma with myofibroblastic differentiation, classified as **UPS, not MFS**. That model is "macrophage dense, lymphocyte poor, and resistant to immune checkpoint blockade" ([PLoS One 2021](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0253864)). Given that MFS is genomically defined by *TP53*/*RB1* loss rather than *KRAS* activation, and given the demonstrated immunological divergence between MFS and UPS ([van Oost 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222583/)), **KP mice should not be used as a proxy for MFS.**

**Zebrafish, organoids, iPSC models:** **none exist.** The review states explicitly: "to our knowledge, **no zebrafish models have been developed** to visualize the migration and invasion of MFS cells."

### 15.2 Phenotype recapitulation

**What the models capture:** complex karyotype and genomic instability; myxoid matrix production (orthotopic OH931); chemoresistance of ALDH1+ stem-like fractions; intratumoral heterogeneity (MUG-Myx2a/2b); the ITGA10–RAC/mTORC2 metastatic axis; drug-response heterogeneity across patients.

**What the models do NOT capture — the central gap:**

| Missing | Consequence |
|---|---|
| **The infiltrative "tail" phenotype** | The defining clinical feature of MFS is not modelled. "Minimal characterization of 'tail' invasive regions vs. tumor center cells" |
| Native MFS ECM | 3D scaffolds do not incorporate the glycosaminoglycan/heparan sulfate/chondroitin sulfate composition of MFS matrix |
| Immune microenvironment | No humanized-immune-system mice (e.g., MISTRG); PDX microenvironment is progressively replaced by mouse stroma |
| Metastatic and sequential-recurrence biology | Cell lines derive mostly from primaries; "none from metastases"; no paired sequential recurrences from one patient |
| Single-cell invasion mechanics | "No microfluidic platforms" |
| Large animal models | None beyond spontaneous canine disease |
| Standardization | "Uniform culture protocols lacking"; "passage number influences drug sensitivity" |

**The review's own conclusion:** "Different models are necessary to answer different scientific questions. If these models are used in a **complementary and integrated** manner, they can give us a better comprehension of the biology of the tumor and the data necessary to prove the effectiveness of new therapeutic strategies."

### 15.3 Research applications and resources

**Applications demonstrated:** cytotoxic drug screening (epirubicin, ifosfamide, trabectedin, doxorubicin, cisplatin); targeted-agent validation (RAC/mTOR dual inhibition); photodynamic therapy with 5-ALA; fluorescence-guided surgery tracer development (TEM-1); cancer-stem-cell biology (ALDH1); functional precision oncology on individual patients' tumours.

**Databases:** Cellosaurus (MFS cell lines, e.g. CVCL_4661); MGI/IMPC/IMSR for mouse alleles of orthologous drivers; DepMap for sarcoma line dependencies (**no MFS-specific screen retrieved**); cBioPortal/AACR Project GENIE/TCGA-SARC for human tumour genomics; GEO for the methylation and expression datasets underlying [Ogura 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/) and [TCGA 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5693358/). OMIA has no MFS entry that I could retrieve.

---

## Appendix A — Consolidated ontology term suggestions

All identifiers below were **verified by direct API lookup in this session** unless marked otherwise.

**Disease:** MONDO:0019202 (myxofibrosarcoma); parent MONDO:0018078 (soft tissue sarcoma); NCIT:C6496; DOID:0080534; ORPHA:79105; UMLS:C3714524; ICD-O 8811/3; MedGen 811359; GARD:0018941; MedDRA 10066948; OncoTree MFS.

**Phenotype (HPO — suggestions; no curated annotations exist):** HP:0030448 (Soft tissue sarcoma); HP:0031459 (Soft tissue neoplasm); HP:0100242 (Sarcoma); HP:0002664 (Neoplasm); HP:6000840 (Localized soft-tissue swelling on extremity); HP:0020127 (Periarticular soft-tissue mass); HP:0000969 (Edema).

**Anatomy (UBERON):** UBERON:0002072 (hypodermis); UBERON:0002190 (subcutaneous adipose tissue); UBERON:0011818 (superficial fascia); UBERON:0002103 (hindlimb / lower limb); UBERON:0002102 (forelimb / upper limb); UBERON:0000376 (hindlimb stylopod / thigh); UBERON:0008784 (lower limb segment); UBERON:0004482 (musculature of lower limb); UBERON:0001134 (skeletal muscle tissue); UBERON:0002048 (lung).

**Cell types (CL):** CL:0000057 (fibroblast); CL:0000186 (myofibroblast cell); CL:0002620 (skin fibroblast); CL:0000235 (macrophage).

**Biological processes (GO):** GO:0072331 (signal transduction by p53 class mediator); GO:0000082 (G1/S transition of mitotic cell cycle); GO:0030198 (extracellular matrix organization); GO:0038203 (TORC2 signaling).

**Treatments (NCIT):** NCIT:C456 (Doxorubicin); NCIT:C564 (Ifosfamide); NCIT:C66876 (Gemcitabine); NCIT:C1691 (Trabectedin); NCIT:C96748 (Eribulin); NCIT:C74547 (Pazopanib); NCIT:C106432 (Pembrolizumab); NCIT:C16042 (Limb Salvage Procedure); NCIT:C15313 (Radiation Therapy).

**Genes (HGNC symbols):** TP53, CDKN2A, CDKN2B, RB1, ATRX, NF1, HDLBP, NTRK1, GNAS, CDK6, MET, CCND1, CCNE1, JAK1, ITGA10, TRIO, RICTOR, AXL, PTEN, FGFR3, NCOR1, FLCN, MTAP, PPP2R2B, CD248 (TEM-1/endosialin), EZR, CD109.

---

## Appendix B — Explicit gaps (record as negatives, not as missing data)

| Domain | Status |
|---|---|
| OMIM entry | Does not exist |
| Germline causal gene / inheritance / penetrance / carrier frequency / anticipation / founder effects / consanguinity | Not applicable — somatic disease |
| Curated HPO phenotype annotations for MONDO:0019202 | None exist (Monarch returns zero) |
| Protective factors (genetic or environmental) | None identified |
| Gene–environment interactions, MFS-specific | None identified |
| Lifestyle risk factors | None established |
| Infectious etiology | None |
| Diagnostic blood biomarker / serum test | None exists |
| Diagnostic IHC marker | **None exists** — this is a defining diagnostic problem of the entity |
| Recurrent diagnostic fusion | None (contrast: myxoid liposarcoma, LGFMS) |
| MFS-specific proteomics, metabolomics, lipidomics | None retrievable |
| DepMap/CRISPR screen specific to MFS | None retrievable |
| Genetically engineered mouse model of MFS | None exists |
| Zebrafish, organoid, iPSC models | None exist |
| Population screening programme | None; not feasible or indicated |
| Primary prevention intervention | None |
| Gene therapy, cell therapy, RNA therapeutics | None in development |
| OMIA entry | None retrievable |
| VBO breed predisposition | None retrievable |
| Orphanet prevalence figure | Page inaccessible (bot interstitial) in this session |
| WHO Blue Book 5th ed. primary text | Paywalled; reclassification statement is secondary-sourced |
| Mentzel 1996 primary record; Milovancev 2015 primary record | Cited secondhand via reviews — flagged in text |
| ENVASARC peer-reviewed results | Only SEC filing and trade press retrieved; no peer-reviewed publication found |
| MFS scRNA-seq primary record (Med Sci 2026) | MDPI returned HTTP 403; Europe PMC returned 503 — claim verified only via search summary |
| SNOMED CT code | **Conflicting codes returned** (Monarch 253042009 vs MedGen 703609007) — requires manual reconciliation before knowledge-base entry |

---

## Sources

- [Monarch Initiative API — MONDO:0019202](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0019202)
- [NCBI MedGen 811359 — Myxofibrosarcoma](https://www.ncbi.nlm.nih.gov/medgen/811359)
- [Takeuchi Y et al. The landscape of genetic aberrations in myxofibrosarcoma. Int J Cancer. 2022. PMID 35484982](https://pubmed.ncbi.nlm.nih.gov/35484982/)
- [Ogura K et al. Integrated genetic and epigenetic analysis of myxofibrosarcoma. Nat Commun. 2018;9. PMID 30018380 / PMC6050269](https://pmc.ncbi.nlm.nih.gov/articles/PMC6050269/)
- [Nishio J, Nakayama S. Biology and Management of High-Grade Myxofibrosarcoma. Diagnostics. 2023;13(19):3022. PMID 37835765 / PMC10572210](https://pmc.ncbi.nlm.nih.gov/articles/PMC10572210/)
- [Vanni S et al. Myxofibrosarcoma landscape. Ther Adv Med Oncol. 2022. PMID 35782752 / PMC9244941](https://doi.org/10.1177/17588359221093973)
- [Obeidat A. Myxofibrosarcoma (fibromyxosarcoma): SEER population-based analysis. Medicine (Baltimore). 2026. PMID 42363555 / PMC13313637](https://pmc.ncbi.nlm.nih.gov/articles/PMC13313637/)
- [Dahl V et al. Epidemiology and survival factors of appendicular myxofibrosarcoma: a SEER-retrospective study. Rep Pract Oncol Radiother. 2023. PMID 38515824](https://pubmed.ncbi.nlm.nih.gov/38515824)
- [Nooney M et al. Describing the Mutational Characteristics of Myxofibrosarcoma: An AACR Project GENIE Analysis. Anticancer Res. 2026;46:819-833. PMID 41617429](https://pubmed.ncbi.nlm.nih.gov/41617429/)
- [Willems SM et al. Local recurrence of myxofibrosarcoma… multistep tumour progression model. Mod Pathol. 2006. PMID 16415793](https://www.nature.com/articles/3800550)
- [Look Hong NJ et al. Prognostic factors and outcomes of patients with myxofibrosarcoma. Ann Surg Oncol. 2013. PMID 22890594 / PMC3837421](https://pmc.ncbi.nlm.nih.gov/articles/PMC3837421/)
- [Tsai JW et al. Recurrent amplification at 7q21.2 targets CDK6… Ann Surg Oncol. 2012. PMID 22476749](https://link.springer.com/article/10.1245/s10434-012-2317-3)
- [Okada T et al. Integrin-α10 dependency identifies RAC and RICTOR as therapeutic targets in high-grade myxofibrosarcoma. Cancer Discov. 2016;6(10):1148-1165. PMID 27577794 / PMC5050162](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050162/)
- [Heitzer E et al. Expanded molecular profiling of myxofibrosarcoma reveals potentially actionable targets. Mod Pathol. 2017. PMID 28776571](https://pubmed.ncbi.nlm.nih.gov/28776571/)
- [Laranga R et al. p53 as a Potential Actionable Target in Myxofibrosarcoma. Lab Invest. 2024. PMID 38825319](https://doi.org/10.1016/j.labinv.2024.102088)
- [Cancer Genome Atlas Research Network. Comprehensive and Integrated Genomic Characterization of Adult Soft Tissue Sarcomas. Cell. 2017;171(4):950-965. PMID 29100075 / PMC5693358](https://pmc.ncbi.nlm.nih.gov/articles/PMC5693358/)
- [Pan-cancer Genomic Analysis of AXL Mutations… AXL W451C Specific to Myxofibrosarcoma. Am J Surg Pathol. 2024. PMID 38369783 / PMC11093512](https://pmc.ncbi.nlm.nih.gov/articles/PMC11093512/)
- [Pauli C et al. A Functional Precision Oncology Approach to Identify Treatment Strategies for Myxofibrosarcoma Patients. Mol Cancer Res. 2022;20(2):244. PMID 34728552 / PMC8900059](https://aacrjournals.org/mcr/article/20/2/244/678061/A-Functional-Precision-Oncology-Approach-to)
- [Lucarelli E et al. Modeling Myxofibrosarcoma: Where Do We Stand and What Is Missing? Cancers. 2023;15(21):5132. PMID 37958307 / PMC10650645](https://pmc.ncbi.nlm.nih.gov/articles/PMC10650645/)
- [Wu JT et al. Immunotherapy in the Treatment of UPS and Myxofibrosarcoma. Curr Treat Options Oncol. 2025. PMID 40888855 / PMC12511195](https://pmc.ncbi.nlm.nih.gov/articles/PMC12511195/)
- [van Oost S et al. Divergent therapeutic and prognostic impacts of immunogenic features in UPS and myxofibrosarcoma. Cancer Immunol Immunother. 2025. PMID 40601026 / PMC12222583](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222583/)
- [Colia V et al. Activity of anthracycline- and ifosfamide-based chemotherapy in advanced myxofibrosarcoma. Clin Sarcoma Res. 2017. PMID 28852467 / PMC5568720](https://pmc.ncbi.nlm.nih.gov/articles/PMC5568720/)
- [Localized Myxofibrosarcoma: Retrospective Analysis of 134 Patients. The Oncologist. 2024;29(4):e544](https://academic.oup.com/oncolo/article/29/4/e544/7492632)
- [Huang HY et al. Low-grade myxofibrosarcoma: 49 cases, 3-tier vs 4-tier grading. Hum Pathol. 2004. PMID 15138937](https://www.sciencedirect.com/science/article/abs/pii/S0046817704000553)
- [Nascimento AF, Bertoni F, Fletcher CD. Epithelioid variant of myxofibrosarcoma: 17 cases. Am J Surg Pathol. 2007. PMID 17197925](https://pubmed.ncbi.nlm.nih.gov/17197925/)
- [Isaacson AL et al. Myxofibrosarcoma with epithelioid morphology: 44 cases. Histopathology. 2025. PMID 39610041](https://pubmed.ncbi.nlm.nih.gov/39610041/)
- [Rijs Z et al. Immunohistochemical Evaluation of Candidate Biomarkers for Fluorescence-Guided Surgery of Myxofibrosarcoma. Biomedicines. 2023. PMID 36979961 / PMC10046284](https://pmc.ncbi.nlm.nih.gov/articles/PMC10046284/)
- [Hu Q et al. Systematic screening identifies a 2-gene signature… UPS/myxofibrosarcoma. J Cell Mol Med. 2020. PMID 31742892 / PMC6933343](https://pmc.ncbi.nlm.nih.gov/articles/PMC6933343/)
- [The Prognostic Relevance of MRI Characteristics in Myxofibrosarcoma Patients Treated with Neoadjuvant Radiotherapy. Cancers. 2023. PMID 37345181 / PMC10216260](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10216260/)
- [Ariga A et al. Pathological and MRI-Based Infiltrative Markers… Curr Oncol. 2026. PMID 42930139 / PMC13703746](https://pmc.ncbi.nlm.nih.gov/articles/PMC13703746/)
- [Analysis of clinical factors impacting recurrence in myxofibrosarcoma. Sci Rep. 2024. PMID 38365844 / PMC10873400](https://pmc.ncbi.nlm.nih.gov/articles/PMC10873400/)
- [Hikmet RG et al. Assessing Functional Outcomes and HR-QOL After Radiation Therapy in Extremity Soft Tissue Sarcoma. Clin Oncol. 2025. PMID 40812216](https://doi.org/10.1016/j.clon.2025.103910)
- [Ongkasuwan P. Patient-centered limb preservation in giant recurrent myxofibrosarcoma. J Cancer Res Clin Oncol. 2026. PMID 43049795 / PMC13782157](https://pmc.ncbi.nlm.nih.gov/articles/PMC13782157/)
- [Bhardwaj A, Sajeev S. Low-Grade Myxofibrosarcoma Presenting as a Pathological Pilon Fracture. J Orthop Case Rep. 2026. PMID 42598087 / PMC13470237](https://pmc.ncbi.nlm.nih.gov/articles/PMC13470237/)
- [Etukudoh B et al. Radiation-Associated Lung Adenosquamous Carcinoma… recurrent myxofibrosarcoma. Cureus. 2026. PMID 42877722 / PMC13664067](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664067/)
- [Shintaku M et al. Primary Cerebral Pleomorphic-Myxoid Sarcoma. Neuropathology. 2026. PMID 42702563 / PMC13547119](https://pmc.ncbi.nlm.nih.gov/articles/PMC13547119/)
- [Aguiar JF, Mioto BM. When Recurrent Myxoma Is Not a Myxoma: Cardiac Myxofibrosarcoma. JACC Case Rep. 2026. PMID 42559995](https://doi.org/10.1016/j.jaccas.2026.109000)
- [Patanawanitkul R et al. Primary breast sarcoma: 14-year case series. Int J Surg Case Rep. 2026. PMID 42578207 / PMC13456736](https://pmc.ncbi.nlm.nih.gov/articles/PMC13456736/)
- [The novel myxofibrosarcoma cell line MUG-Myx1… BMC Cancer. 2013. PMID 24289252 / PMC4219478](https://pmc.ncbi.nlm.nih.gov/articles/PMC4219478/)
- [A novel patient-derived immortalised cell line of myxofibrosarcoma (MF-R 3). BMC Cancer. 2023](https://link.springer.com/article/10.1186/s12885-023-11658-9)
- [De Vita A et al. Myxofibrosarcoma primary cultures: molecular and pharmacological profile. Ther Adv Med Oncol. 2017](https://doi.org/10.1177/1758834017737472)
- [ClinicalTrials.gov API — myxofibrosarcoma trials](https://clinicaltrials.gov/api/v2/studies?query.term=myxofibrosarcoma)
- [ENVASARC (NCT04480502)](https://clinicaltrials.gov/study/NCT04480502)
- [SARC028 (NCT02301039)](https://clinicaltrials.gov/study/NCT02301039)
- [TRACON Pharmaceuticals 8-K, 1 July 2024 (ENVASARC outcome)](https://www.sec.gov/Archives/edgar/data/1394319/000095017024079290/tcon-20240701.htm)
- [CancerNetwork — Investigators Discontinue Development of Envafolimab for Sarcoma](https://www.cancernetwork.com/view/investigators-discontinue-development-of-envafolimab-for-sarcoma)
- [ASCO 2024 abstract — ctDNA MRD in localized STS. JCO 42(16_suppl):11537](https://ascopubs.org/doi/10.1200/JCO.2024.42.16_suppl.11537)
- [Single-Cell RNA Sequencing Reveals Cellular and Molecular Differences Between Myxofibrosarcoma and UPS. Med Sci (Basel)](https://doi.org/10.3390/medsci14010077)
- [KrasG12D;Trp53fl/fl murine UPS model. PLoS One. 2021](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0253864)
- [Feline Soft Tissue Sarcomas: Classification and Histological Grading. Animals. 2022. PMC9597747](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9597747/)
- [Merck Veterinary Manual — Connective Tissue Tumors in Animals](https://www.merckvetmanual.com/integumentary-system/tumors-of-the-skin-and-soft-tissues/connective-tissue-tumors-in-animals)
- [DermNet NZ — Myxofibrosarcoma pathology](https://dermnetnz.org/topics/myxofibrosarcoma-pathology)
- [Pathology Outlines — Myxofibrosarcoma](https://www.pathologyoutlines.com/topic/softtissuemyxofibrosarcoma.html)
- [Pathology Outlines — WHO classification, soft tissue](https://www.pathologyoutlines.com/topic/softtissuewhoclassification.html)
- [WHO Blue Books — Soft Tissue and Bone Tumours](https://whobluebooks.iarc.who.int/structures/soft-tissue-and-bone-tumours/)
- [Cleveland Clinic — Myxofibrosarcoma](https://my.clevelandclinic.org/health/diseases/22563-myxofibrosarcoma)
- [NCCN Guidelines Insights: Soft Tissue Sarcoma, Version 1.2025. JNCCN 23(12)](https://jnccn.org/view/journals/jnccn/23/12/article-p498.xml?print=)
- [HPO/JAX ontology API](https://ontology.jax.org/api/hp/search)
- [EMBL-EBI OLS4 API (UBERON, CL, GO, NCIT lookups)](https://www.ebi.ac.uk/ols4/api/search)
- [Europe PMC REST API (abstract retrieval)](https://www.ebi.ac.uk/europepmc/webservices/rest/search)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 72 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 27 |
| Quoted claims checked | 23 |
| Quoted claims found in source | 17 |
| Quoted claims **not** found in source | 6 |
| Quoted claims with nothing to check against | 16 |
| References weighed for topical relevance | 45 |
| On topic | 33 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

5 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:34728552` *(abstract only)*: "High-throughput drug screening demonstrated **tumor-specific sensitivity to compounds targeting the cell cycle**… targeting the cell cycle in these tumors is a powerful approach"
  - closest text in source: "High-throughput drug screening demonstrated tumor-specific sensitivity to compounds targeting the cell cycle"
- `PMID:35782752`: "The high infiltration of the tail sign often leads to **microscopically positive yet wide margins, representing a major risk factor for local recurrence**."
  - closest text in source: "This is particularly relevant for MFS, since the high infiltration of the tail sign often lead to microscopically positive yet wide margins, representing a major risk factor for local recurrence"
- `PMID:37835765` *(abstract only)*: "**19–50% of recurrent cases [progress] to higher grades**"
  - closest text in source: "Histologically, MFS is classified into three grades: low, intermediate, and high"
- `DOI:10.3390/medsci14010077` *(abstract only)*: "high expression of collagen genes (**COL1A1, COL3A1, COL12A1**) … to an immunosuppressive microenvironment, including **reduced abundance of CD8+ cells**"
  - closest text in source: "In UPS cancer cells, the pathways maintaining extracellular matrix components (including collagens, proteoglycans, and other proteins) were highly active, while MXF cells were characterized by high activity of growth factors and angiogenesis pathways"
- `PMID:37345181` *(abstract only)*: "The presence of a **vascular pedicle** demonstrated the strongest prognostic value, associated with worse disease-free survival (**HR 5.85; p=0.009**) and overall survival (**HR 9.58; p=0.006**). Post-treatment tail sign presence predicted worse disease-free survival (**HR 6.99; p=0.019**). Tumor necrosis percentage showed no significant association"
  - closest text in source: "This retrospective study thus investigates the prognostic relevance of magnetic resonance imaging (MRI) characteristics before and after nRT in 40 MFS patients, as well as their association with disease-free survival (DFS) and overall survival (OS)"
- `DOI:10.1200/JCO.2024.42.16_suppl.11537` *(abstract only)*: "Personalized, tumor-informed ctDNA assays can detect MRD and have prognostic value after definitive therapy, surgery and (neo)adjuvant radiotherapy, in localized STS patients"
  - closest text in source: "Conclusions: Personalized, tumor-informed ctDNA assays can detect MRD and has prognostic value after definitive therapy, surgery and (neo)adjuvant radiotherapy, in localized STS patients"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC13782157`: "durable local and functional control coexisted with fatal systemic progression, underscoring that local control is not cure"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6050269`: "potentially actionable therapeutic targets seen in **37% of cases**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC6050269`: "**novel oncogenic BRAF fusion gene**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13703746`: "**Local recurrences occurred only in patients with [pathological infiltration]**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10572210`: "**19–50% of recurrent cases [progress] to higher grades**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10650645`: "exhibit a decreased response to radio and chemotherapy and an increased tendency to form metastases"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC5693358`: "the immune microenvironment, inferred from DNA methylation and mRNA profiles, associates with outcome and may inform clinical trials of immune checkpoint inhibitors"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13470237`: "Mandatory pre-operative tissue biopsy and prompt referral to a specialist sarcoma center are essential to prevent diagnostic delay, unplanned excision, and the associated risk of tumor progression"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10572210`: "local recurrence within 12 months associates with higher mortality"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10650645`: "Considering the ongoing trend of increasing lifespans across many nations, **MFS is likely to become the most common musculoskeletal sarcoma in the future**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10216260`: "The presence of a **vascular pedicle** demonstrated the strongest prognostic value, associated with worse disease-free survival (**HR 5.85; p=0.009**) and overall survival (**HR 9.58; p=0.006**). Post-treatment tail sign presence predicted worse disease-free survival (**HR 6.99; p=0.019**). Tumor necrosis percentage showed no significant association"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13313637`: "the competing risks framework offers clinically relevant estimates for counseling elderly patients with significant non-cancer mortality risks"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13313637`: "Myxofibrosarcoma demonstrates **favorable intermediate-term survival, particularly for localized extremity tumors in younger patients**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC3837421`: "**Positive/close (<1 mm) margin status (HR 4.34, P = 0.030) predicted worsened local recurrence-free survival**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC13313637`: "unmeasured confounders (surgical margin status, radiation field and dose, and performance status) **preclude causal interpretation**"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10572210`: "The systemic treatment options for advanced disease are limited"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 38 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019202` (17 mentions) - the report calls it "Mondo", "myxofibrosarcoma"; MONDO calls it **myxofibrosarcoma**
- `NCIT:C6496` (2 mentions) - the report calls it "NCI Thesaurus"; NCIT calls it **Myxofibrosarcoma**
- `DOID:0080534` (2 mentions) - the report calls it "DOID"; DOID calls it **myxofibrosarcoma**
- `GO:0030198` (4 mentions) - the report calls it "Process — ECM remodelling", "extracellular matrix organization"; GO calls it **extracellular matrix organization**
- `GO:0072331` (3 mentions) - the report calls it "Process — p53 signalling", "signal transduction by p53 class mediator"; GO calls it **signal transduction by p53 class mediator**
- `GO:0000082` (3 mentions) - the report calls it "Process — cell-cycle deregulation", "G1/S transition of mitotic cell cycle"; GO calls it **G1/S transition of mitotic cell cycle**
- `CL:0000057` (3 mentions) - the report calls it "Cell populations:** neoplastic **fibroblasts", "fibroblast"; CL calls it **fibroblast**
- `NCIT:C564` (3 mentions) - the report calls it "High-dose ifosfamide 14 g/m²/cycle, 14-day continuous infusion", "Ifosfamide"; NCIT calls it **Ifosfamide**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0038203` (3 mentions) - the report calls it "Process — mTORC2 signalling", "TORC2 signaling"; GO calls it **TORC2 signaling**
- `UBERON:0002103` (2 mentions) - the report calls it "hindlimb / lower limb"; UBERON calls it **hindlimb**, and lists "lower limb" among its other names
- `UBERON:0002102` (2 mentions) - the report calls it "forelimb / upper limb"; UBERON calls it **forelimb**, and lists "free upper limb" among its other names
- `UBERON:0000376` (2 mentions) - the report calls it "hindlimb stylopod / thigh"; UBERON calls it **hindlimb stylopod**
- `NCIT:C456` (2 mentions) - the report calls it "Doxorubicin** (anthracycline)", "Doxorubicin"; NCIT calls it **Doxorubicin**
- `NCIT:C74547` (2 mentions) - the report calls it "Pazopanib** (multi-TKI)", "Pazopanib"; NCIT calls it **Pazopanib**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0019202` - called "Mondo", "myxofibrosarcoma"
- `GO:0030198` - called "Process — ECM remodelling", "extracellular matrix organization"
- `GO:0072331` - called "Process — p53 signalling", "signal transduction by p53 class mediator"
- `GO:0000082` - called "Process — cell-cycle deregulation", "G1/S transition of mitotic cell cycle"
- `GO:0038203` - called "Process — mTORC2 signalling", "TORC2 signaling"
- `CL:0000057` - called "Cell populations:** neoplastic **fibroblasts", "fibroblast"
- `NCIT:C456` - called "Doxorubicin** (anthracycline)", "Doxorubicin"
- `NCIT:C564` - called "High-dose ifosfamide 14 g/m²/cycle, 14-day continuous infusion", "Ifosfamide"
- `NCIT:C74547` - called "Pazopanib** (multi-TKI)", "Pazopanib"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `GARD`, `UMLS`.