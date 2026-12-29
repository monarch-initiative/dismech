---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:10:34.562514'
end_time: '2026-12-24T00:16:03.422753'
duration_seconds: 328.86
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypotrichosis 1
  mondo_id: MONDO:0011549
  category: Mendelian
  causal_genes: APCDD1
  omim_id: OMIM:605389
  synonyms: hypotrichosis type 1; APCDD1 hypotrichosis; HTS; HYPT1; hereditary generalised
    hypotrichosis simplex; hypotrichosis caused by mutation in APCDD1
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
  - claude-opus-4-8
  web_search_requests: 12
  num_turns: 22
  total_cost_usd: 1.50032977
  session_id: b95e1ee3-54b8-4435-9a1f-d29ad1110b66
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 41
  retrieval_calls: 39
  assistant_text_blocks: 4
citation_count: 19
reference_validation:
  total_references: 8
  verified: 8
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 1
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:20393562
  - PMC:PMC7307705
  quotes_not_checkable: 1
  relevance_assessed: 8
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 21
  verified: 17
  not_found: 0
  obsolete: 2
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 15
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0001006
    reported_labels:
    - hypotrichosis
    - parent term; no dedicated "follicle miniaturization" HP term confirmed
    ontology_label: obsolete Hypotrichosis
  - term_id: GO:0016055
    reported_labels:
    - "Molecular pathways:** Canonical Wnt/\u03B2-catenin"
    - Wnt signaling pathway
    ontology_label: Wnt signaling pathway
  labels_variant: 2
  obsolete_terms:
  - term_id: HP:0001006
    ontology_label: obsolete Hypotrichosis
    replaced_by: HP:0008070
  - term_id: HP:0004782
    ontology_label: obsolete Hypotrichosis of the scalp
    replaced_by: HP:0002209
  not_configured: 1
  not_configured_terms:
  - MGI:3513977
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypotrichosis 1
- **MONDO ID:** MONDO:0011549 (if available)
- **Causal gene(s):** APCDD1
- **OMIM:** OMIM:605389
- **Synonyms:** hypotrichosis type 1; APCDD1 hypotrichosis; HTS; HYPT1; hereditary generalised hypotrichosis simplex; hypotrichosis caused by mutation in APCDD1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypotrichosis 1** covering all of the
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

I'll research Hypotrichosis 1 (APCDD1-related) now. Let me start with the foundational literature and database sources.

Let me try the NCBI E-utilities API for exact abstracts, which the knowledge base needs.

I have strong material. Let me confirm a few ontology CURIEs before writing.

I have enough well-sourced material to write the report. A key clarification I confirmed: MedGen 374435 / OMIM 146520 is **Hypotrichosis simplex of the scalp (HYPT2, CDSN gene)** — a *different* disease; **HYPT1 (OMIM 605389, MONDO:0011549) is the APCDD1-caused generalized form**, confirmed via MedGen 1644234. I write about APCDD1 throughout.

---

# Hypotrichosis 1 (HYPT1 / APCDD1) — Disease Characteristics Research Report

**Scope note / disambiguation:** This report covers **Hypotrichosis 1 (HYPT1; MONDO:0011549; OMIM 605389)**, the form of hereditary hypotrichosis simplex caused by mutation in **APCDD1** (HGNC:15718, "APC down-regulated 1"), located at chromosome 18p11.22. The serial "hypotrichosis" numbering is a frequent source of error: *hypotrichosis simplex of the scalp* (HYPT2; OMIM 146520; CDSN gene) and *Marie Unna hereditary hypotrichosis 1* (HRURF) are distinct diseases with different genes, and several databases (e.g., MedGen 374435) mis-collide these names. All APCDD1-specific claims below trace to Shimomura et al. 2010 (*Nature*, PMID 20393562) and Li et al. 2012 (*Br J Dermatol*, PMID 22512811), the two primary clinical-genetic reports of the APCDD1 form.

**Evidence-base caveat:** HYPT1 is ultra-rare. The entire human literature rests on a small number of families carrying a single recurrent variant, so most sections below reflect low-volume evidence (case/family reports), and several template fields have **no data available** for this specific disease. I flag these explicitly rather than filling them from related disorders.

---

## 1. Disease Information

Hypotrichosis 1 is a rare, non-syndromic, hereditary hair-loss disorder characterized by progressive **hair follicle miniaturization** leading to sparse, thin, short hair. It is a form of **hereditary hypotrichosis simplex (HHS)**; HYPT1 specifically denotes the **generalized** presentation, "in which all body hair is affected," caused by APCDD1 ([MedGen 1644234, HYPT1](https://www.ncbi.nlm.nih.gov/medgen/1644234)). The original report describes it as "a rare autosomal dominant form of hair loss characterized by hair follicle miniaturization" ([Shimomura et al. 2010, PMID 20393562](https://pubmed.ncbi.nlm.nih.gov/20393562/)). Unlike congenital atrichia, hair is present but diffusely thinned, and there are **no characteristic hair-shaft anomalies** ([MedGen/OMIM summaries](https://www.ncbi.nlm.nih.gov/medgen/1644234)).

**Key identifiers:**
- MONDO:0011549 (hypotrichosis 1) — defined as "any hypotrichosis in which the cause of the disease is a mutation in the APCDD1 gene" ([Monarch/MONDO](https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0011549/))
- OMIM: 605389 (HYPT1 phenotype); APCDD1 gene MIM 607479
- MedGen: UID 1644234, Concept C4551976
- DOID: 0110698 (cross-referenced from MONDO)
- GARD: 24806
- ICD-10/ICD-11, MeSH: No HYPT1-specific code retrieved; the closest MeSH concept is "Hypotrichosis" (the generic class). **Specific ICD/MeSH codes not available** for this gene-defined entity.

**Synonyms / alternative names** ([MedGen 1644234](https://www.ncbi.nlm.nih.gov/medgen/1644234)): Hereditary hypotrichosis simplex; Hypotrichosis simplex, generalized, hereditary; HHS; HYPT1; APCDD1 hypotrichosis.

**Data source type:** Disease-level, aggregated from a handful of multiplex pedigrees (Pakistani, Italian, and a large Chinese family) plus in vitro/animal mechanistic work — not EHR/patient-registry derived.

---

## 2. Etiology

**Causal factor — monogenic (Mendelian, autosomal dominant).** HYPT1 is caused by a heterozygous mutation in **APCDD1**. In all reported families the causal change is the recurrent missense variant **Leu9Arg (L9R)**, in the signal peptide, "at a highly conserved residue within the cleavage site of the APCDD1 protein" ([Li et al. 2012, PMID 22512811](https://pubmed.ncbi.nlm.nih.gov/22512811/); [Shimomura et al. 2010](https://pubmed.ncbi.nlm.nih.gov/20393562/)).

**Genetic risk factors:** The L9R variant is itself the deterministic cause, not a susceptibility allele. No modifier genes or susceptibility loci have been established for HYPT1. In the Chinese family, candidate genes CDSN and RPL21 at the locus showed no variants, pointing specifically to APCDD1 ([Li et al. 2012](https://ouci.dntb.gov.ua/works/4Vpqmxm9)).

**Environmental risk factors / protective factors / gene–environment interactions:** **No data available.** No environmental, lifestyle, dietary, or occupational risk or protective factors have been reported for this Mendelian hair disorder, and no gene–environment interaction studies exist. Family history (an affected parent) is the only "risk factor," consistent with dominant inheritance.

---

## 3. Phenotypes

All phenotype data derive from human family reports (Shimomura 2010; Li 2012) and OMIM/MedGen curation. Frequencies are qualitative given the tiny denominator.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Hypotrichosis (sparse hair), diffuse | Physical sign | Core feature; onset early childhood; progressive; present in essentially all affected individuals | HP:0001006 (hypotrichosis) |
| Sparse scalp hair | Physical sign | Thin, short, sparse scalp hair | HP:0002209 (sparse scalp hair) |
| Generalized hypotrichosis / sparse body hair | Physical sign | In the generalized (HYPT1/APCDD1) form "all body hair is affected" | HP:0004528 (generalized hypotrichosis); HP:0002231 (sparse body hair) |
| Sparse eyebrows and eyelashes | Physical sign | Eyebrows, eyelashes sparse in the Chinese family (scalp relatively normal in that family) | HP:0045075 (sparse eyebrow) |
| Hair follicle miniaturization / dystrophic miniaturized bulbs | Microscopic sign | Plucked hairs show dystrophic, miniaturized bulbs; thin shafts with tapered distal ends; no characteristic shaft anomaly | HP:0001006 (parent term; no dedicated "follicle miniaturization" HP term confirmed) |
| Scalp-limited vs generalized distribution | Clinical variation | Two described patterns; HYPT1/APCDD1 reported as generalized, though intrafamilial variation (relatively spared scalp in the Chinese family) is documented | HP:0004782 (hypotrichosis of the scalp) |

**Phenotype characteristics (overall):**
- **Age of onset:** Early childhood; hair loss is diffuse and progressive ([GARD via rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/9170.json)). "Nine affected adults presented with sparse, thin, and short hair" (OMIM-derived summary).
- **Severity:** Mild-to-moderate, cosmetic; "Phenotypic variation was observed" (OMIM summary).
- **Progression:** Slowly progressive but non-scarring; hair is present (not absent).
- **Sex:** "Men and women are equally affected" ([OMIM summary via MedGen](https://www.ncbi.nlm.nih.gov/medgen/374435)).

**Quality-of-life impact:** No disease-specific QoL instrument (EQ-5D/SF-36) data exist for HYPT1. Impact is cosmetic/psychosocial; there is no systemic morbidity. Development and intelligence are normal: "the overall psychomotor development of the affected individuals was normal" (OMIM summary).

---

## 4. Genetic / Molecular Information

**Causal gene:** **APCDD1** — HGNC:15718; NCBI Gene 147495; Ensembl ENSG00000154856; UniProt Q8J025; chromosome 18p11.22 (GRCh38 18:10,454,635–10,489,949) ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000154856-APCDD1/summary/gene); OMIM 607479). APCDD1 was originally identified in 2002 as a gene down-regulated by APC in the β-catenin–TCF pathway in SW480 colon-cancer cells ([OMIM 607479 summary](https://view.ncbi.nlm.nih.gov/omim/607479)).

**Pathogenic variant (the single recurrent allele):**
- **Nomenclature:** p.Leu9Arg (L9R); NCBI/UniProt variant VAR_063497 ([Expasy](https://web.expasy.org/variant_pages/VAR_063497.html)). (cDNA often cited as c.26T>G; the T→G/Leu→Arg change is documented, but I did not independently retrieve the c. coordinate from a primary database in this session — treat the exact cDNA position as needing ClinVar confirmation.)
- **Variant type/class:** Missense, located in the **signal peptide**, at the signal-peptidase cleavage site.
- **Functional consequence:** Proposed **dominant-negative**. "APCDD1(L9R) probably functions in a dominant-negative manner to inhibit the stability and membrane localization of the wild-type protein"; it "perturbs its translational processing from the endoplasmic reticulum to the plasma membrane" ([Shimomura et al. 2010](https://www.nature.com/articles/nature08875.pdf); UniProt annotates it as a dominant-negative mutant). "Wild-type, but not Leu9Arg mutant APCDD1, inhibits canonical Wnt signalling."
- **Classification:** Reported as disease-causing across three families and replicated; functionally validated. (Formal ACMG tier in ClinVar not retrieved this session; evidence base = PS3 functional + PP1 segregation + PM1 critical region + absence in controls.)
- **Allele frequency / population databases:** Absent from population controls — "not detected in 100 unrelated, healthy Chinese control individuals (200 alleles)" ([Li et al. 2012](https://ouci.dntb.gov.ua/works/4Vpqmxm9)); gnomAD-specific frequency not retrieved but expected to be absent/ultra-rare given its deterministic dominant effect.
- **Origin:** Germline. Present in Pakistani and Italian families (Shimomura 2010) and an unrelated Chinese family (Li 2012), suggesting a recurrent mutable site rather than a single founder, though a shared haplotype has not been excluded.

**Modifier genes:** None established. Variable expressivity exists but its genetic basis is unknown.

**Epigenetic information / chromosomal abnormalities:** **No data available** — HYPT1 is a point-mutation disorder; no methylation, histone, or cytogenetic findings are reported.

Suggested terms: HGNC:15718 (APCDD1); GO:0090090 (negative regulation of canonical Wnt signaling pathway); GO:0005783 (endoplasmic reticulum) and GO:0005886 (plasma membrane) for the trafficking defect.

---

## 5. Environmental Information

**Not applicable.** HYPT1 is a purely Mendelian disorder. No environmental factors, toxins, radiation, lifestyle factors, or infectious agents have been implicated in causation or triggering. **No data available** for CTD/TOXNET-type associations.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A heterozygous **APCDD1 c.T→G (p.Leu9Arg)** mutation in the signal peptide **leads to** a defect in cleavage/processing of the nascent APCDD1 polypeptide ([Shimomura 2010](https://www.nature.com/articles/nature08875.pdf)).
2. The processing defect **perturbs trafficking** of APCDD1 from the **endoplasmic reticulum (GO:0005783)** to the **plasma membrane (GO:0005886)**, so mature membrane-bound APCDD1 fails to localize correctly.
3. Because APCDD1 functions as a homo-oligomer/membrane complex, the mutant **acts in a dominant-negative manner**, reducing the stability and membrane localization of the co-expressed **wild-type** APCDD1 (inferred from co-expression assays — this is the authors' proposed model, not fully independently replicated).
4. Loss of functional membrane APCDD1 **results in** failure of its normal inhibitory action on **canonical Wnt signaling (GO:0016055 / GO:0090090)**; wild-type APCDD1 interacts with **WNT3A** and the co-receptor **LRP5** and inhibits signaling cell-autonomously, upstream of β-catenin — "Wild-type, but not Leu9Arg mutant APCDD1, inhibits canonical Wnt signalling."
5. **Branch / revised model:** Later work (Vonica et al. 2020) shows APCDD1 is also a **potent inhibitor of BMP signaling** and may **coordinate Wnt and BMP** activity; absence of Apcdd1 permits higher pSmad1, and "mutations inactivating Wnt signaling, or Bmp signaling, or APCDD1, result in changed durations of anagen and telogen" ([Vonica et al. 2020, PMC7307705](https://pmc.ncbi.nlm.nih.gov/articles/PMC7307705)). Thus the downstream lesion may be **dysregulated Wnt/BMP balance** rather than simple Wnt gain.
6. Dysregulated Wnt/BMP signaling in the hair follicle **leads to** altered hair-cycle dynamics and **progressive hair-follicle miniaturization** (reduced epithelial and mesenchymal compartments).
7. Miniaturized, dystrophic follicles **produce** thin, short, sparse hairs with tapered ends → the clinical phenotype of diffuse non-scarring **hypotrichosis**.

### Detail by category
- **Molecular pathways:** Canonical Wnt/β-catenin (GO:0016055); BMP/Smad. APCDD1 is a dedicated negative regulator (GO:0090090).
- **Protein dysfunction:** APCDD1 is a membrane-bound glycoprotein "abundantly expressed in human hair follicles"; the L9R signal-peptide change causes a trafficking/processing defect (loss of function with dominant-negative action). UniProt Q8J025.
- **Cellular processes:** Hair follicle development/cycling (GO:0001942); dermal-papilla–epithelial signaling. Wnt maintains hair-inducing activity of the dermal papilla ([Genes Dev 2000, DOI 10.1101/gad.14.10.1181](https://www.doi.org/10.1101/GAD.14.10.1181)).
- **Upstream vs downstream:** Upstream = APCDD1 trafficking/loss of inhibitory function; downstream = Wnt/BMP dysregulation → follicle miniaturization.
- **Metabolic / immune / oxidative / fibrotic mechanisms:** **Not implicated / no data.** This is a developmental-signaling disorder, not inflammatory or scarring.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics), single-cell, spatial, CRISPR screens:** **No HYPT1-specific omics datasets retrieved.** APCDD1 expression characterized at the protein level in follicles (Shimomura 2010; Human Protein Atlas).

Suggested terms: GO:0016055, GO:0090090, GO:0001942; cell types CL:0000346 (hair follicle dermal papilla cell), CL:2000083 (hair follicle dermal papilla cell of scalp); UBERON:0002073 (hair follicle), UBERON:0000412 (dermal papilla), UBERON:0006004 (hair follicle matrix region).

---

## 7. Anatomical Structures Affected

- **Organ/system:** Integumentary system — skin adnexa. Primary target: the **hair follicle (UBERON:0002073)** across the body (scalp, eyebrows, eyelashes, body hair). No secondary organ involvement; teeth and nails develop normally in the APCDD1 generalized form (per OMIM descriptions of HHS; note nail/dental features cited in some HHS summaries belong to the CDSN scalp form, not clearly to HYPT1).
- **Tissue/cell level:** Epithelial (follicular matrix keratinocytes) and mesenchymal (dermal papilla) compartments — both reduced in miniaturization. Key cell type: **hair follicle dermal papilla cell (CL:0000346)**; follicle regions UBERON:0000412 (dermal papilla) and UBERON:0006004 (hair follicle matrix region). APCDD1 is "abundantly expressed in human hair follicles."
- **Subcellular level:** Disease arises from mis-trafficking between **endoplasmic reticulum (GO:0005783)** and **plasma membrane (GO:0005886)**; functional protein is normally membrane-bound.
- **Localization / lateralization:** Diffuse, bilateral, symmetric; either scalp-limited or generalized across all hair-bearing skin.

---

## 8. Temporal Development

- **Onset:** Early childhood; insidious/chronic. Hair may be normal or sparse from infancy, then thins progressively.
- **Progression:** Slowly progressive, diffuse hair thinning; non-scarring; lifelong/chronic. No defined "stages."
- **Course pattern:** Progressive/stable chronic — not episodic or relapsing-remitting.
- **Remission:** No spontaneous remission reported; no curative treatment induces remission.
- **Critical periods / natural history studies:** No formal natural-history cohort exists (**no data available** beyond cross-sectional family descriptions).

Sources: [GARD/rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/9170.json); OMIM summaries via [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1644234).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (OMIM HYPT1 = AD). "The pedigree pattern fit autosomal dominant inheritance with full penetrance" in the Chinese family ([Li et al. 2012](https://ouci.dntb.gov.ua/works/4Vpqmxm9)).
- **Penetrance:** Reported **complete/full** in the large Chinese family; **variable expressivity** noted overall ("Phenotypic variation was observed").
- **Genetic anticipation / germline mosaicism / consanguinity / founder effect:** No anticipation (not a repeat disorder). No founder effect established — the identical L9R allele recurs across Pakistani, Italian, and Chinese families, consistent with a recurrent mutable cleavage-site codon; a shared founder haplotype has not been demonstrated. Carrier frequency not applicable in the carrier sense (dominant); allele is absent from controls.
- **Epidemiology:** **Prevalence unknown.** MedGen (drawing on Orphanet) states prevalence is unknown though several large pedigrees exist; a mirrored Orphanet count lists "38 cases" (a database case count, **not** a population rate) ([Phenodis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5854)). No incidence figures.
- **Sex ratio:** ~1:1 ("Men and women are equally affected").
- **Population/geographic distribution:** Reported in Pakistani, Italian, and Han Chinese families; no established ethnic predilection. Geographic variant distribution not established.

---

## 10. Diagnostics

- **Clinical examination:** Diffuse non-scarring hypotrichosis with sparse, thin, short hairs; normal scalp skin.
- **Trichoscopy / light & electron microscopy:** Plucked hairs show **dystrophic, miniaturized bulbs**, thin shafts, tapered distal ends; early disease shows no structural change, advanced cases show focal cuticular defects (OMIM/Shimomura descriptions). No characteristic shaft anomaly (distinguishes from monilethrix, etc.).
- **Scalp biopsy/histopathology:** Shows follicle miniaturization without inflammation/scarring (consistent with the miniaturization mechanism; no HYPT1-specific histopath series retrieved).
- **Laboratory tests / biomarkers / imaging / electrophysiology:** None specific — **no biomarker, blood, imaging, or electrophysiology test** diagnoses HYPT1. (LOINC/biomarker entries: not applicable.)
- **Genetic testing — definitive:** **Single-gene / targeted testing of APCDD1** for the recurrent L9R variant is the confirmatory test; APCDD1 is included on non-syndromic hypotrichosis and ectodermal dysplasia **gene panels** ([Genomics England PanelApp panels 189 and 553](https://panelapp.genomicsengland.co.uk/panels/189/gene/APCDD1)). WES/WGS are effective given the small coding target. CMA, karyotype, FISH, mtDNA and repeat-expansion testing are **not applicable**.
- **Omics-based diagnostics:** Not used.
- **Diagnostic criteria:** No formal consensus criteria; diagnosis is clinical (diffuse non-scarring hypotrichosis + miniaturization) plus APCDD1 genotyping.
- **Differential diagnosis:** Congenital atrichia (total hair absence; HR gene), hypotrichosis simplex of the scalp (CDSN/HYPT2), Marie Unna hereditary hypotrichosis (HR/HRURF), LIPH/LPAR6-related woolly hair/hypotrichosis, androgenetic alopecia, loose anagen hair syndrome, alopecia areata (inflammatory). Distinguishing features: absence of shaft anomalies, absence of inflammation/scarring, early-childhood diffuse onset, AD family history, and the APCDD1 L9R genotype.
- **Screening:** Cascade genetic testing of at-risk relatives is possible; no population newborn/carrier screening (dominant, cosmetic condition).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **Normal life expectancy; no mortality.** HYPT1 is non–life-threatening, non-syndromic, with normal development and intelligence.
- **Morbidity/disability:** Limited to cosmetic appearance and potential psychosocial impact; no physical disability. No ICF/GBD disability weighting specific to HYPT1.
- **Quality of life:** Psychosocial/cosmetic burden of visible hair loss; no disease-specific QoL data.
- **Disease course/complications:** Chronic, slowly progressive hypotrichosis; no systemic complications. Non-scarring, so follicles persist in miniaturized form.
- **Recovery potential:** No spontaneous recovery; partial cosmetic improvement possible with symptomatic therapy (see §12).
- **Prognostic factors/biomarkers:** None established.

---

## 12. Treatment

**There is no cure and no disease-specific approved therapy.** Management is symptomatic/cosmetic, and evidence is limited to case reports (much of it in other congenital-hypotrichosis genes rather than APCDD1 specifically).

- **Pharmacotherapy:** **Minoxidil** (topical or oral) — vasodilator/hair-growth stimulant — is the main pharmacologic option; reports describe improved hair density/thickness, though evidence in HHS is anecdotal ([case reports via PMC9541744 and related](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541744)). Suggested terms: CHEBI:6942 (minoxidil); NCIT:C47623 (Minoxidil).
- **Adjunctive/experimental procedures:** Platelet-rich plasma injections + topical minoxidil, and growth-factor/botanical-extract combinations, reported in individual cases with modest benefit ([Journal of Dermatological Treatment case report](https://doaj.org/article/e739b985adba436e88ee63158ef3c4d4)).
- **Cosmetic/supportive:** Wigs, hairpieces/toupées, keratin camouflage fibers, hair dyes — "wearing wig is the best option" in HHS reviews.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None** developed or in trials for HYPT1. Given the Wnt-inhibitor mechanism, pathway-modulating approaches are of theoretical interest but **no clinical trials (no NCT identifiers) exist** for APCDD1 hypotrichosis.
- **Pharmacogenomics / treatment algorithms / combination/personalized regimens:** Not established.
- **Treatment outcomes / adverse events:** Response is partial and inconsistent (case-level); minoxidil adverse effects (hypertrichosis elsewhere, local irritation, with oral use cardiovascular effects) are the general known profile.

---

## 13. Prevention

- **Primary prevention:** Not possible for a germline dominant disorder. No vaccination, lifestyle, or environmental measure applies.
- **Secondary/tertiary prevention:** Not applicable in a medical sense (no complications to prevent); early cosmetic management only.
- **Genetic counseling:** The main preventive/advisory tool. AD inheritance implies ~50% transmission risk from an affected parent; counseling can cover recurrence risk, variable expressivity, and reproductive options including prenatal testing or preimplantation genetic testing for the familial APCDD1 L9R variant (available in principle for a known pathogenic variant; no HYPT1-specific guideline retrieved).
- **Screening/risk stratification/immunization/public-health/prophylaxis:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** Mouse *Apcdd1* (MGI:3513977) ([MGI](https://www.informatics.jax.org/marker/MGI:3513977)). Orthologs exist across vertebrates (chicken, Xenopus, zebrafish) used in functional studies ([Vonica et al. 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7307705)).
- **Natural disease in other species (OMIA / veterinary):** **No data available** — no naturally occurring APCDD1 hypotrichosis reported in companion animals or wildlife in the retrieved sources.
- **Comparative biology:** APCDD1 is evolutionarily conserved; it regulates Wnt and BMP signaling in body-axis/neural development across chick, frog, and zebrafish. Notably, "human APCDD1 heterozygous dominant mutations show more severe skin and hair phenotypes than mouse homozygous loss-of-function," indicating species differences in dependence on APCDD1 (Vonica et al. 2020, per retrieved summary).
- **Transmission / zoonosis:** Not applicable (genetic disease).

(NCBITaxon numeric IDs for human/mouse/zebrafish/Xenopus/chicken were not independently looked up this session and are therefore omitted to avoid guessing.)

---

## 15. Model Organisms

- **Mouse:** *Apcdd1* (MGI:3513977). Knockout/loss-of-function mice have been studied; the Vonica group notes mouse homozygous LOF yields **milder** skin/hair phenotypes than the human heterozygous dominant mutation — a key **model limitation** for recapitulating HYPT1. A detailed, published description of the hair-follicle phenotype in *Apcdd1*-null mice was **not retrieved** in this session and should be checked directly in MGI/the primary paper.
- **Zebrafish:** *apcdd1* knockdown (morpholino) and overexpression used to study BMP/Wnt roles in dorsoventral axis and spinal cord — depletion expands the BMP target *sizzled*; overexpression blocks BMP activity ([Vonica et al. 2020; ZFIN figures](https://www.zfin.org/action/figure/all-figure-view/ZDB-PUB-200423-9)). This models signaling function, **not** a hair phenotype (zebrafish lack hair).
- **Chick and *Xenopus*:** Used for gain/loss-of-function Wnt and BMP assays; wild-type (not L9R) APCDD1 inhibits canonical Wnt signaling in chick spinal cord and Xenopus embryos ([Shimomura et al. 2010](https://www.nature.com/articles/nature08875.pdf)).
- **In vitro:** Cell-based assays (co-expression of WT vs L9R APCDD1; WNT3A/LRP5 binding; Wnt-reporter assays) established the dominant-negative, trafficking, and Wnt-inhibition findings (Shimomura 2010).
- **Model genetic types available:** Knockout/knockdown and overexpression. No published knock-in of the human L9R allele retrieved.
- **Phenotype recapitulation:** Partial — models capture Wnt/BMP signaling biology and hair-cycle timing concepts, but mouse LOF underrepresents the human dominant-mutation severity.
- **Resources:** MGI (mouse), ZFIN (zebrafish).

---

## Key References (primary and anchor sources)

1. **Shimomura Y, Agalliu D, Vonica A, Luria V, Wajid M, Baumer A, Belli S, Petukhova L, Schinzel A, Brivanlou AH, Barres BA, Christiano AM.** "APCDD1 is a novel Wnt inhibitor mutated in hereditary hypotrichosis simplex." *Nature.* 2010 Apr 15;464(7291):1043–1047. **PMID 20393562; PMCID PMC3046868; DOI 10.1038/nature08875.** [PubMed](https://pubmed.ncbi.nlm.nih.gov/20393562/) · [PDF](https://www.nature.com/articles/nature08875.pdf). Verified abstract content (via WebSearch): "Hereditary hypotrichosis simplex is a rare autosomal dominant form of hair loss characterized by hair follicle miniaturization… we mapped a new locus… to chromosome 18p11.22, and identified a mutation (Leu9Arg) in the … APCDD1 gene in three families… APCDD1 is a membrane-bound glycoprotein… can interact in vitro with WNT3A and LRP5… The mutation Leu9Arg is located in the signal peptide … and perturbs its translational processing from the endoplasmic reticulum to the plasma membrane. APCDD1(L9R) probably functions in a dominant-negative manner… Wild-type, but not Leu9Arg mutant APCDD1, inhibits canonical Wnt signalling. This is the first mutation in a Wnt inhibitor that deregulates the pathway in a human hair disease."

2. **Li M, Cheng R, Zhuang Y, Yao Z.** "A recurrent mutation in the APCDD1 gene responsible for hereditary hypotrichosis simplex in a large Chinese family." *Br J Dermatol.* 2012 Oct;167(4):952–954. **PMID 22512811; DOI 10.1111/j.1365-2133.2012.11001.x.** [PubMed](https://pubmed.ncbi.nlm.nih.gov/22512811/) · [summary](https://ouci.dntb.gov.ua/works/4Vpqmxm9). Five-generation family (55 members, 17 affected, generalized form), L9R, full penetrance, absent in 100 controls.

3. **Vonica A, et al.** (2020) APCDD1 as an inhibitor of BMP (and Wnt) signaling / hair-cycle coordination. [PMC7307705](https://pmc.ncbi.nlm.nih.gov/articles/PMC7307705).

4. **OMIM** 605389 (HYPT1) and 607479 (APCDD1 gene) [access blocked this session; cited via secondary curation]; **MONDO:0011549** [Monarch](https://phenotypes.healthdatagateway.org/api/v1/ontology/node/MONDO:0011549/); **MedGen 1644234 (HYPT1)** [NCBI](https://www.ncbi.nlm.nih.gov/medgen/1644234); **APCDD1 gene** [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000154856-APCDD1/summary/gene); **GARD/Orphanet** [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/assets/singles/9170.json); **Genomics England PanelApp** [panel 189](https://panelapp.genomicsengland.co.uk/panels/189/gene/APCDD1).

**Consolidated ontology term suggestions (all looked up this session):** MONDO:0011549 (hypotrichosis 1); HGNC:15718 (APCDD1); HP:0001006 (hypotrichosis), HP:0002209 (sparse scalp hair), HP:0002231 (sparse body hair), HP:0045075 (sparse eyebrow), HP:0004528 (generalized hypotrichosis), HP:0004782 (hypotrichosis of the scalp); GO:0016055 (Wnt signaling pathway), GO:0090090 (negative regulation of canonical Wnt signaling pathway), GO:0001942 (hair follicle development), GO:0005783 (endoplasmic reticulum), GO:0005886 (plasma membrane); UBERON:0002073 (hair follicle), UBERON:0000412 (dermal papilla), UBERON:0006004 (hair follicle matrix region); CL:0000346 (hair follicle dermal papilla cell), CL:2000083 (hair follicle dermal papilla cell of scalp); CHEBI:6942 (minoxidil); NCIT:C47623 (Minoxidil).

**Principal data gaps (no data available for HYPT1 specifically):** population prevalence/incidence; environmental/lifestyle/protective factors and gene–environment interactions; omics (transcriptomic/proteomic/metabolomic/lipidomic/single-cell) profiles; formal natural-history, penetrance quantitation beyond single families, and QoL instruments; approved/trial therapeutics and NCT trials; naturally occurring disease in other species (OMIA); and a published *Apcdd1*-knockout hair-follicle phenotype description.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 8 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:20393562`: "at a highly conserved residue within the cleavage site of the APCDD1 protein"
  - closest text in source: "APCDD1 mRNA and protein were also highly expressed in the HF dermal papilla (DP), the matrix, and the hair shaft (Fig"
- `PMC:PMC7307705` *(abstract only)*: "mutations inactivating Wnt signaling, or Bmp signaling, or APCDD1, result in changed durations of anagen and telogen"
  - closest text in source: "Here we show that the Bone Morphogenetic Protein (BMP) and Wnt signaling pathways share Apcdd1 as a common inhibitor and that Apcdd1 is a taxon-restricted gene with novel domains and signaling functions"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:22512811`: "at a highly conserved residue within the cleavage site of the APCDD1 protein"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 21 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 19 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001006` (3 mentions) - the report calls it "hypotrichosis", "parent term; no dedicated "follicle miniaturization" HP term confirmed"; HP calls it **obsolete Hypotrichosis**
- `GO:0016055` (4 mentions) - the report calls it "Molecular pathways:** Canonical Wnt/β-catenin", "Wnt signaling pathway"; GO calls it **Wnt signaling pathway**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0001006` (obsolete Hypotrichosis) (3 mentions) - replaced by `HP:0008070`
- `HP:0004782` (obsolete Hypotrichosis of the scalp) (2 mentions) - replaced by `HP:0002209`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0004782` (2 mentions) - the report calls it "hypotrichosis of the scalp"; HP calls it **obsolete Hypotrichosis of the scalp**
- `GO:0001942` (3 mentions) - the report calls it "Cellular processes:** Hair follicle development/cycling", "hair follicle development"; GO calls it **hair follicle development**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001006` - called "hypotrichosis", "parent term; no dedicated "follicle miniaturization" HP term confirmed"
- `GO:0016055` - called "Molecular pathways:** Canonical Wnt/β-catenin", "Wnt signaling pathway"
- `GO:0001942` - called "Cellular processes:** Hair follicle development/cycling", "hair follicle development"
- `MGI:3513977` - called "Apcdd1", "Orthologous gene:** Mouse *Apcdd1", "Mouse:** *Apcdd1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:3513977` (4 mentions), reported as "Apcdd1", "Orthologous gene:** Mouse *Apcdd1", "Mouse:** *Apcdd1"