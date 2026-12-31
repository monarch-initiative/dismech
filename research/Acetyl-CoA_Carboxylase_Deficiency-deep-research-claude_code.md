---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-31T19:18:16.978050'
end_time: '2026-12-31T19:29:44.321109'
duration_seconds: 687.34
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Acetyl-CoA Carboxylase Deficiency
  mondo_id: MONDO:0013493
  category: Mendelian
  causal_genes: ACACA
  omim_id: OMIM:613933
  synonyms: ACACAD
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 34
  total_cost_usd: 2.38419356
  session_id: a1ab82c3-3251-4563-b50a-c42ffc9e03d5
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 245
  retrieval_calls: 239
  assistant_text_blocks: 5
citation_count: 25
reference_validation:
  total_references: 24
  verified: 23
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.042
  quotes_checked: 10
  quotes_valid: 7
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:15333468
  - PMID:34406647
  relevance_assessed: 23
  on_topic: 7
  unresolved_references:
  - PMID:32386572
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 87
  verified: 77
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 62
  labels_matching: 51
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0013493
    reported_labels:
    - acetyl-coa carboxylase deficiency
    - label "acetyl-coa carboxylase deficiency
    - Monarch API
    ontology_label: acetyl-coa carboxylase deficiency
  - term_id: HP:6000430
    reported_labels:
    - Reduced tissue acetyl-CoA carboxylase activity
    - ACC1 activity
    - Enzyme assay:** reduced tissue/cellular **ACC1 activity
    ontology_label: Reduced tissue acetyl-CoA carboxylase activity
  - term_id: GO:0016477
    reported_labels:
    - cell migration
    - impaired
    ontology_label: cell migration
  - term_id: GO:0061351
    reported_labels:
    - neural precursor cell proliferation
    - inferred
    ontology_label: neural precursor cell proliferation
  - term_id: NCIT:C15302
    reported_labels:
    - Physical Therapy
    - physical therapy
    - Supportive/rehabilitative:** developmental/**physical therapy
    ontology_label: Physical Therapy
  labels_variant: 6
  not_configured: 6
  not_configured_terms:
  - RHEA:11308
  - MIM:613933
  - OMIM:613933
  - MEDGEN:124338
  - MESH:C562678
  - UMLS:C0268603
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Acetyl-CoA Carboxylase Deficiency
- **MONDO ID:** MONDO:0013493 (if available)
- **Causal gene(s):** ACACA
- **OMIM:** OMIM:613933
- **Synonyms:** ACACAD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Acetyl-CoA Carboxylase Deficiency** covering all of the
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

Direct HTTP requests from the shell aren't permitted here, so I'll read pages with the page-fetch tool, run in the foreground.

PubMed abstract pages are blocked by a browser check, so I'll use Europe PMC's public API for the abstracts.

## ACACA report

**Failed or not obtained:**
- **gnomAD API** (https://gnomad.broadinstitute.org/api): HTTP 400 Bad Request. Permanent, so resending the URL will fail the same way.
- **GeneCards** (https://www.genecards.org/card/ACACA): HTTP 403 Forbidden. Permanent.
- **LOVD** (https://databases.lovd.nl/shared/diseases/03487): HTTP 403 Forbidden. Permanent.
- **pLI / LOEUF: not obtained.** I did not try UCSC, and I have no verified values to report.
- **ClinVar esummary, 19-ID batch:** the first attempt returned HTTP 429 with Retry-After 2. One retry succeeded.
- **Not queried:** A1680 was not searched on its own. It appears only as a ClinVar alias (see section 3).

### 1) UniProt Q13085 (ACACA_HUMAN, reviewed, canonical isoform 2346 aa)

Read in two windows: offset 0, then offset 39945. Quotes are kept under 125 characters.

- **Function:** "Cytosolic enzyme that catalyzes the carboxylation of acetyl-CoA to malonyl-CoA, the first and rate-limiting step of de novo fatty acid biosynthesis."
- **Catalytic reaction (Rhea:RHEA:11308, EC 6.4.1.2):** hydrogencarbonate + acetyl-CoA + ATP = malonyl-CoA + ADP + phosphate + H(+)
- **Pathway:** UniPathway UPA00655, "malonyl-CoA from acetyl-CoA: step 1/1"
- **Subunit:** monomer, homodimer and homotetramer; forms filaments. Binds BRCA1 BRCT domains in its phosphorylated form. Interacts with MID1IP1, which promotes oligomerization.
- **Subcellular location:** Cytoplasm, cytosol
- **Tissue specificity:** expressed in brain, placenta, skeletal muscle, renal, pancreatic and adipose tissue; low in lung; "not detected in the liver."
- **Regulation:** inhibited by phosphorylation; citrate promotes filament formation; inhibited by palmitoyl-CoA. Ser-80 phosphorylation by AMPK inactivates the enzyme (UniProt annotation).
- **Disease:** Acetyl-CoA carboxylase-alpha deficiency (ACACAD), MIM:613933. Described as an autosomal recessive "inborn error of de novo fatty acid synthesis" with brain damage, myopathy and poor growth. PMID 6114432 (Blom et al., NEJM 1981) is the only PMID UniProt gives for the disease.
- **Isoforms** (lengths for 2–4 are my calculations from the VSP descriptions):
  - Isoform 1 (Q13085-1, NM_198839.3 / NP_942136.1): 2346 aa, canonical
  - Isoform 2 (Q13085-2): 2288 aa (residues 1–75 replaced by 17 aa)
  - Isoform 3 (Q13085-3): 2268 aa (residues 1–78 missing)
  - Isoform 4 (Q13085-4, MANE Select, NM_198834.3 / NP_942131.1): 2383 aa (M1 replaced by 38 aa)
- **Natural variants (VARIANT lines):**
  - 838 R→W (rs2287351)
  - 1687 R→Q, somatic, colorectal cancer sample (rs1357271377)
  - 2271 A→V, frequency <0.004, "may play a role in breast cancer susceptibility" (rs146351326; PMID 15333468 per evidence tag)
  - None at 1620, 1680, 2161 or 2214 in UniProt.
- **Domains and sites:**
  - Biotin carboxylation 117–618
  - ATP-grasp 275–466
  - Biotinyl-binding 745–819 (biotin Lys786)
  - CoA carboxyltransferase N-terminal 1576–1914
  - CoA carboxyltransferase C-terminal 1918–2234
  - Carboxyltransferase region 1576–2234
  - Active site 441
  - Mg/Mn binding 424, 437, 439
- **Phosphorylation and acetylation:** Met1 acetylation; Ser80 phosphorylation; Ser1263 phosphorylation required for BRCA1 binding (PubMed 16698035).
- **GO terms:**
  - GO:0005829 cytosol
  - GO:0005739 mitochondrion
  - GO:0003989 acetyl-CoA carboxylase activity
  - GO:0005524 ATP binding
  - GO:0042802 identical protein binding
  - GO:0046872 metal ion binding
  - GO:0006084 acetyl-CoA metabolic process
  - GO:0006633 fatty acid biosynthetic process
  - GO:0046949 fatty-acyl-CoA biosynthetic process
  - GO:2001295 malonyl-CoA biosynthetic process
  - GO:0051289 protein homotetramerization

### 2) ClinVar counts (esearch, db=clinvar)

- ACACA[gene] AND single_gene[prop]: **Count 455** (retmax 0, no IDs returned)
- ACACA[gene] AND clinsig_pathogenic[prop]: **Count 133**; 50 IDs returned
- ACACA[gene] AND clinsig_likely_pathogenic[prop]: **Count 17**; all 17 IDs returned

Caveat: the pathogenic and likely-pathogenic queries were not restricted to single-gene records. Most returned records are 17q12 copy-number events in which ACACA is one of many listed genes. They are not ACACA-specific evidence.

**Likely pathogenic (17), esummary:**

| uid | Type | Classification (last evaluated) | Condition | Review status |
|---|---|---|---|---|
| 4086266 | Inversion | Likely pathogenic (2025/06/07) | Familial hypoplastic glomerulocystic kidney | single submitter |
| 3338433 | CNV gain | Likely pathogenic (2024/06/01) | Hyperphosphatasia with ID syndrome 5 | no assertion criteria |
| 2445208 | Deletion | Likely pathogenic (2021/03/08) | See cases | single submitter |
| 1799553 | SNV | Pathogenic/Likely pathogenic (2024/01/31) | Acetyl-CoA carboxylase deficiency | no assertion criteria |
| 1330160 | CNV loss | Likely pathogenic (2021/01/14) | 17q12 deletion syndrome | single submitter |
| 997067 | CNV gain | Likely pathogenic (2020/10/01) | Autism with high cognitive abilities | single submitter |
| 545221 | Duplication | Likely pathogenic (2018/03/20) | Autistic disorder of childhood onset | single submitter |
| 443555 | CNV gain | Likely pathogenic (2015/08/12) | See cases | no assertion criteria |
| 443554 | CNV gain | Likely pathogenic (2015/09/01) | See cases | no assertion criteria |
| 442749 | CNV gain | Likely pathogenic (2014/12/22) | See cases | no assertion criteria |
| 442359 | CNV gain | Likely pathogenic (2014/10/22) | See cases | no assertion criteria |
| 441910 | CNV gain | Likely pathogenic (model summary only) | not read | not read |
| 155596 | CNV gain | Likely pathogenic (2015/01/21) | See cases | no assertion criteria |
| 153818 | CNV gain | Likely pathogenic (2014/07/18) | See cases | no assertion criteria |
| 153446 | CNV gain | Likely pathogenic (2013/06/18) | See cases | no assertion criteria |
| 149866 | CNV gain | Likely pathogenic (2011/12/16) | See cases | no assertion criteria |
| 149614 | CNV gain | Likely pathogenic (2018/02/14) | See cases | no assertion criteria |

**Pathogenic (50 returned of 133), esummary:** 46 of the 50 were read in full. For uid 4890950 the classification was cut off in the verbatim text and is not reported. Two SNVs are in this set: 2443957 and 1799553. The other 48 are copy-number or structural records, mostly 17q12 deletions and duplications. Conditions include 17q12 deletion or microduplication syndrome, "See cases", "not provided", kidney and urinary anomalies, autism, HNF1B-related disorder, and BRCA-region records.

- SNVs:
  - 2443957: NM_198834.3 c.4969G>A (p.Ala1657Thr), alias A1680T. Pathogenic (2024/01/31), Acetyl-CoA carboxylase deficiency, no assertion criteria.
  - 1799553: NM_198834.3 c.6641C>A (p.Pro2214His). Pathogenic/Likely pathogenic (2024/01/31), Acetyl-CoA carboxylase deficiency, no assertion criteria.
- Placeholder "1/01/01" dates appear on several records. Two records, 3775095 (2026/06/09) and 1338823 (2026/08/20), carry dates that sit after the last-evaluated dates elsewhere in the set; these are as reported, not verified.

### 3) ClinVar variant search (ACACA AND Arg2161Trp / Ala1620Thr / Pro2214His / R2161W / R2198W)

Count 3: **2443958, 2443957, 1799553**

- **2443958**: NM_198834.3 c.6592C>T (p.Arg2198Trp), alias R2161W; chr17:37097958 (GRCh38); rs765969361. Uncertain significance (2024/10/29), trait "not provided", criteria provided by a single submitter.
- **2443957**: NM_198834.3 c.4969G>A (p.Ala1657Thr), alias A1680T; also lists A1620T among its protein changes; chr17:37179370; rs749657231. Pathogenic (2024/01/31), no assertion criteria.
- **1799553**: NM_198834.3 c.6641C>A (p.Pro2214His); chr17:37097909; rs2544608353. Pathogenic/Likely pathogenic (2024/01/31), no assertion criteria.

Numbering note: NM_198834.3 (MANE Select, 2383 aa) and NM_198839.3 (canonical 2346 aa) give different residue numbers. R2161, A1620 and P2214 are not all in the same numbering. The Pro2214 variant is P2177 on NM_198839.3.

### 4) Ensembl VEP (GRCh38, refseq=1)

- **NM_198839.3:c.6481C>T (R2161W):**
  - Colocated rs765969361, chr17:37097958, allele G/A.
  - Transcript NM_198839.3: missense, Cgg/Tgg, protein 2161 R/W. PolyPhen 0.546 (possibly damaging); SIFT 0 (deleterious_low_confidence).
  - gnomAD (keyed to allele T): genomes 4.602e-05; exomes 1.71e-05; genomes NFE 2.94e-05; genomes EAS 9.634e-04; exomes AFR 2.987e-05; exomes EAS 2.267e-04.
  - ClinVar via VEP: RCV003485861, RCV003152566, RCV005060989, VCV002443958. VEP clin_sig lists both uncertain_significance and pathogenic. OMIM 200350.0002; PMID 34552920.
- **NM_198839.3:c.4858G>A (A1620T):**
  - Colocated rs749657231, chr17:37179370, allele C/T.
  - Transcript NM_198839.3: missense, Gca/Aca, protein 1620 A/T. PolyPhen 0.018 (benign); SIFT 0.01 (deleterious_low_confidence).
  - gnomAD (keyed to allele A): genomes 2.629e-05; exomes 1.026e-05; genomes EAS 3.848e-04; genomes SAS 2.07e-04; genomes AMR 6.545e-05; exomes EAS 2.268e-04; exomes NFE 5.396e-06.
  - clin_sig: pathogenic. ClinVar RCV003485860, RCV003152565, VCV002443957. OMIM 200350.0001; PMID 34552920.
- **NM_198834.3:c.6641C>A (P2214H):**
  - Colocated rs2544608353, chr17:37097909, allele G/T.
  - Transcript NM_198834.3: missense, cCc/cAc, protein 2214 P/H. PolyPhen 1 (probably_damaging); SIFT 0 (deleterious_low_confidence).
  - No gnomAD frequencies returned, and ClinVar lists none either.
  - clin_sig: likely_pathogenic and pathogenic. ClinVar RCV002323523, VCV001799553. OMIM 200350.0003; PMID 36709796.

### 5) Constraint (pLI / LOEUF)

Not obtained. gnomAD returned 400 and GeneCards returned 403. I did not fetch UCSC, so there are no pLI or LOEUF values to report.

### 6) LOVD 03487

Not read. HTTP 403 Forbidden.

**URLs actually read:**
- https://rest.uniprot.org/uniprotkb/Q13085.txt (offsets 0 and 39945)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+single_gene%5Bprop%5D&retmax=0
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+clinsig_pathogenic%5Bprop%5D&retmax=50
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+clinsig_likely_pathogenic%5Bprop%5D&retmax=50
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+%28Arg2161Trp+OR+Ala1620Thr+OR+Pro2214His+OR+R2161W+OR+R2198W%29&retmax=20
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi (the 19-ID likely-pathogenic and variant batch, and the 50-ID pathogenic batch, read at offsets 0 and 139503)
- https://rest.ensembl.org/vep/human/hgvs/NM_198839.3:c.6481C>T?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_198839.3:c.4858G>A?content-type=application/json&refseq=1
- https://rest.ensembl.org/vep/human/hgvs/NM_198834.3:c.6641C>A?content-type=application/json&refseq=1

Failed: https://gnomad.broadinstitute.org/api (400), https://www.genecards.org/card/ACACA (403), https://databases.lovd.nl/shared/diseases/03487 (403).

# Acetyl-CoA Carboxylase Deficiency (ACACAD): research report

**Scope.** This report covers MONDO:0013493 (acetyl-coa carboxylase deficiency), OMIM 613933. It is caused by biallelic germline variants in **ACACA**, HGNC:84 (ACACA), at 17q12. ACACA encodes the cytosolic enzyme ACC1. ACACB/ACC2, biotin-cycle disorders and 17q12 copy-number disorders are treated as separate entities.

## Bottom line for curation

- **The evidence base is two molecularly confirmed patients.** They are reported in PMID 34552920 (2021) and PMID 36709796 (2023). A third patient, from 1981 (PMID 6114432), was defined by enzyme activity only and never genotyped. My searches of PubMed and Europe PMC found no further genotyped patient.
- **Gene–disease validity is contested.** GenCC lists PanelApp Australia as **Moderate** (evaluated 2025-01-17) and Ambry Genetics as **Limited** (evaluated 2024-05-03) ([GenCC HGNC:84](https://thegencc.org/genes/HGNC:84)). I found no ClinGen assertion there.
- **The two 2021 variants carry inconsistent residue numbers in the paper.** See the reconciliation in section 4.
- **Phenotype frequencies should not be given as percentages.** Use counts (n/2), with denominators stated.
- **The neurodevelopmental mechanism is inferred.** No study I retrieved deletes Acc1 in the developing brain.

**How sources were read**

| Source | What I read |
|---|---|
| Lou 2021 (PMID 34552920) | Full text, through a page-extraction tool |
| Shafieipour 2023 (PMID 36709796) | Abstract only (paywalled) |
| Blom 1981 (PMID 6114432) | Not read directly; NEJM returned 403 and the record has no abstract. Details are second-hand. |
| Most other papers | Europe PMC abstract only |
| OMIM, Orphanet, LOVD, gnomAD, both PanelApp sites | Blocked or empty |

Check all quoted snippets against the source record before committing them to YAML.

---

## 1. Disease information

**Overview.** ACACAD is an autosomal recessive defect of cytosolic de novo fatty acid synthesis. Reported features are global developmental delay, hypotonia or weakness, poor growth and facial dysmorphism. Microcephaly and seizure have each been reported in one genotyped patient (PMID 34552920; PMID 36709796).

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0013493 (acetyl-coa carboxylase deficiency) | [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0013493) |
| MONDO parent | MONDO:0003847 (hereditary disease) | Monarch |
| OMIM phenotype / gene | 613933 / 200350 | Monarch; [HGNC](https://rest.genenames.org/fetch/symbol/ACACA) |
| MedGen / UMLS | 124338 / C0268603 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0268603) |
| SNOMED CT | 4920001 | MedGen |
| MeSH (supplementary concept) | C562678 | Monarch |
| ICD-11 | 5C52.Y (under 5C52, inborn errors of lipid metabolism) | [KEGG H02711](https://www.kegg.jp/entry/H02711) |
| ICD-10, Orphanet | Not found; the Orphanet page was blocked, so absence is not established | – |

**Synonyms:** ACACAD, ACACA deficiency, ACC1 deficiency (MedGen); acetyl-CoA carboxylase-alpha deficiency (KEGG).

**Type of information:** Individual case reports, re-aggregated by databases. All six HPO annotations in Monarch derive from OMIM-based curation. Four cite PMID 34552920 and two have no PMID ([Monarch phenotype endpoint](https://api.monarchinitiative.org/v3/api/entity/MONDO:0013493/biolink:DiseaseToPhenotypicFeatureAssociation?limit=100)).

**Lump/split points to decide**

1. **The 1981 case.** Lou et al. noted that "it was difficult to tell the causation (ACACA or ACACB) of enzyme deficiency." I recommend recording it as historical or possible ACACAD and excluding it from frequency denominators.
2. **Naming.** The MONDO label does not specify the isoform, but its causal gene is ACACA only. A 2025 review states that "ACACB deficiency has not been described so far" (Vaz et al., [PMC11730842](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11730842/fullTextXML), PMID 38693715).

---

## 2. Etiology

- **Cause:** Biallelic germline ACACA variants. "Pathogenic variants in ACACA are the cause of acetyl-CoA carboxylase deficiency" (PMID 36709796, abstract).
- **Genetic risk:** Having two carrier parents. Consanguinity was present in the 2023 family and absent in the 2021 family (PMID 36709796; PMID 34552920).
- **Modifier genes, protective factors, environmental risks and gene–environment interactions:** No human evidence found.
- **Speculative modifier (my inference, not demonstrated):** ACC2 could partly buffer ACC1 loss. In one liver-specific mouse knockout, "hepatic ACC2 protein and activity were induced 1.4 and 2.2 times, respectively" (PMID 17210641). Global Acc1 nulls still die, so any compensation is insufficient in the embryo (PMID 16103361).

---

## 3. Phenotypes

Patients:
- **P1:** Girl, compound heterozygous (PMID 34552920).
- **P2:** Boy aged seven years, homozygous (PMID 36709796, abstract only).
- **1981 case:** Newborn girl, not genotyped (PMID 6114432, second-hand).

"NR" means not reported in the text I could read. It does not mean absent.

| Phenotype | HPO term | P1 | P2 | Count (genotyped) |
|---|---|---|---|---|
| Developmental delay, motor and intellectual | HP:0001263 (Global developmental delay) | Yes, recorded at 17 months | Yes | 2/2 |
| Language disorder | HP:0000750 (Delayed speech and language development) | Yes | Yes | 2/2 |
| Muscle weakness | HP:0001324 (Muscle weakness) | Yes | Yes | 2/2 |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | Yes, features not described | Yes, features not described in abstract | 2/2 |
| Poor growth | HP:0001510 (Growth delay) | Yes, height and weight both < −2 SD at 25 months | Yes | 2/2 |
| Hypotonia | HP:0001252 (Hypotonia) | Yes | Not in the abstract's proband list; cited there as a disease feature | 1/1 assessable |
| Microcephaly | HP:0000252 (Microcephaly) | Yes, 43.5 cm (< −3 SD) at 25 months | NR in abstract | 1/1 assessable |
| Seizure | HP:0001250 (Seizure) | NR | Yes | 1/1 assessable |
| Fatigue | HP:0012378 (Fatigue) | Yes | NR | 1/1 assessable |
| Raised lactate | HP:0002151 (Increased circulating lactate concentration) | Yes, 3.4 then 2.69 mM | NR | 1/1 assessable |
| Low ACC activity | HP:6000430 (Reduced tissue acetyl-CoA carboxylase activity) | Yes, lymphocytes | NR | 1/1 assessable |

**Annotation cautions**

- **MRI (P1).** The paper says "the sulcus and fissures of bilateral cerebral area were deepening." HP:0002059 (Cerebral atrophy) would over-interpret this. I found no exact HPO term for widened sulci.
- **Myopathy.** HP:0003198 (Myopathy) is in the HPO annotation set without a PMID. It probably traces to the 1981 case (my inference). Neither genotyped report, as read, documents muscle biopsy or EMG.
- **Microcephaly in P2.** Some search summaries attributed microcephaly to P2, but the abstract does not support that. Check the full text.
- **Anemia.** The paper reports "hypoxemia (10.7, 15–22 ml/dl)." This is ambiguous and should not be coded.
- **Acylcarnitines (P1).** C4, C6 and C16 were low, and the C5/C8 ratio was low. C5 was listed at the bottom of its reference range. The nearest term is HP:0033445 (Decreased circulating fatty acylcarnitine concentration), and this is a single-patient finding.

**1981 case (second-hand).**
- UniProt, citing PMID 6114432, describes an inborn error with brain damage, myopathy and poor growth ([Q13085](https://rest.uniprot.org/uniprotkb/Q13085.txt)).
- Search-engine text attributed to the letter describes severe respiratory and perinatal problems with hypotonic myopathy in a newborn girl ([NEJM](https://www.nejm.org/doi/10.1056/NEJM198108203050820)).
- HP:0002098 (Respiratory distress) should therefore not be attributed to genotyped ACACAD.

**Onset, severity, course.** Onset is infancy or early childhood by first recognition. P1 was born at 40 weeks weighing 3.3 kg with length 50 cm, so growth failure and possibly microcephaly may be postnatal. Birth head circumference was not reported, so congenital microcephaly is not excluded. Severity appears moderate to severe. Neither report shows regression.

**Quality of life.** No formal instruments were used. P1's Griffith scores were well below age expectations in all domains (section 12).

---

## 4. Genetic and molecular information

**Gene.** ACACA: HGNC:84 (ACACA), NCBI Gene 31, OMIM 200350, UniProt Q13085, 17q12.

### Reported disease variants

| | Variant 1 (P1, maternal) | Variant 2 (P1, paternal) | Variant 3 (P2, homozygous) |
|---|---|---|---|
| NM_198839 (2,346 aa) | c.4858G>A, p.Ala1620Thr | c.6481C>T, p.Arg2161Trp | p.Pro2177His |
| NM_198834.3 (MANE Select, 2,383 aa) | c.4969G>A, p.Ala1657Thr | c.6592C>T, p.Arg2198Trp | c.6641C>A, p.Pro2214His |
| rsID | rs749657231 | rs765969361 | rs2544608353 |
| ClinVar variation ID | 2443957 | 2443958 | 1799553 |
| ClinVar classification | Pathogenic, no assertion criteria | **Uncertain significance**, single submitter with criteria (2024-10-29) | Pathogenic/Likely pathogenic, no assertion criteria |
| Authors' classification | Pathogenic | Likely pathogenic | Described as "pathogenic" in abstract; ACMG criteria not seen |
| gnomAD, East Asian genomes | 3.85 × 10⁻⁴ | 9.63 × 10⁻⁴ | None returned |
| gnomAD, all genomes | 2.63 × 10⁻⁵ | 4.60 × 10⁻⁵ | None returned |
| PolyPhen (VEP) | 0.018, benign | 0.546, possibly damaging | 1.0, probably damaging |

Sources: PMID 34552920; PMID 36709796; ClinVar via [NCBI E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+%28Arg2161Trp+OR+Ala1620Thr+OR+Pro2214His+OR+R2161W+OR+R2198W%29&retmax=20); [Ensembl VEP](https://rest.ensembl.org/vep/human/hgvs/NM_198839.3:c.4858G%3EA?content-type=application/json&refseq=1). P2177 is derived from the 37-residue offset between isoforms.

**Discrepancies to record**

- **A1680T versus A1620T.** The 2021 paper uses "p.Ala1680Thr" in its text and "p.A1620T" in its tables. VEP places c.4858G>A at codon **1620** on NM_198839, and codon arithmetic agrees. "A1680T" therefore appears to be a publication error that ClinVar carries as an alias. Use p.Ala1620Thr or the MANE form p.Ala1657Thr.
- **Population frequency.** The paper says both variants were absent from gnomAD, yet its own table lists ExAC frequencies of 0.0001 and 0.0009. Current VEP output shows both in gnomAD, enriched in East Asians. This weakens any argument based on absence from controls.
- **Variant 1 evidence is mixed.** Several predictors call it tolerated or benign. The functional data come from cells carrying both variants, so neither allele's effect has been isolated.

**Variant class and mechanism.**
- All reported disease variants are missense and germline.
- The proposed effect is partial loss of function. Lou et al. found reduced ACC1 protein with no significant change in mRNA.
- Two of the three residues (1620 and 2161, canonical numbering) and P2177 fall in the carboxyltransferase region, residues 1576–2234 (UniProt Q13085). That clustering is my observation, and three alleles are too few to establish a hotspot.

**ClinVar background.** ACACA has 455 single-gene records. Most "pathogenic" hits for the gene are 17q12 copy-number events and are **not** ACACAD evidence ([ClinVar query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=ACACA%5Bgene%5D+AND+single_gene%5Bprop%5D&retmax=0)).

**An uncertain lead.** An exome study of couples lists ACACA c.81A>G (p.Ile27Met) as a variant of unknown significance shared by both partners, in a family with "Recurrent neonatal deaths" (PMID 34406647, Table 2). It is not a confirmed ACACAD family.

**Constraint (pLI/LOEUF), modifier genes, epigenetic changes:** Not retrieved, or no evidence found.

**Chromosomal abnormalities.** ACACA lies within the region affected in MONDO:0013797 (chromosome 17q12 deletion syndrome). That is a separate entity. A 17q12 deletion could in principle unmask a recessive ACACA variant (my inference; no such case found).

---

## 5. Environmental information

No environmental, lifestyle or infectious cause has been reported. Pharmacological ACC inhibition is a relevant exposure in pregnancy: the dual ACC1/ACC2 inhibitor PF-05175157 caused "growth retardation and dysmorphogenesis associated with disrupted midline fusion" in animal studies (PMID 33247737, rat and rabbit). This is a developmental-toxicity finding, not a cause of ACACAD.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic ACACA missense variants** lead to reduced ACC1 protein. *Demonstrated in P1 lymphocytes; destabilization itself is predicted computationally.*
2. **Reduced ACC1 protein, with probable reduced specific activity,** results in low acetyl-CoA carboxylase activity. *Demonstrated in P1 lymphocytes, with statistical caveats below.*
3. **Low ACC1 activity** leads to reduced cytosolic malonyl-CoA. *Inferred; malonyl-CoA measurement was not reported in the text read.*
4. **Reduced malonyl-CoA** limits two processes:
   - **4a.** De novo fatty acid synthesis. *Inferred. Palmitate was not significantly changed in P1 cells.*
   - **4b.** Elongation of fatty acids beyond C16. *Supported by reduced >C16 species in patient PG and PC.*
5. **Altered fatty acid supply** results in remodeled membrane phospholipids. *Demonstrated in P1 lymphocytes.*
6. **Membrane lipid imbalance** leads to impaired cell motility. *Demonstrated in patient lymphocytes and ACC1-knockdown fibroblasts; partly rescued by palmitate.* The mechanism then branches:
   - **6a. Brain:** impaired progenitor polarity, proliferation or migration leads to microcephaly and developmental delay. *Inferred by analogy with FASN loss.*
   - **6b. Face:** impaired neural crest migration leads to dysmorphism. *Speculation by Lou et al., untested.*
   - **6c. Muscle:** lipid or energy disturbance leads to weakness and hypotonia. *Inferred; no muscle data in genotyped patients.*
7. **Near-complete loss of ACC1** results in early embryonic death. *Demonstrated in mice.* Lou et al. suggest residual activity "may partly explain the escape from embryonic lethality."

### Supporting detail

**Biochemical defect.** UniProt describes ACC1 as a "Cytosolic enzyme that catalyzes the carboxylation of acetyl-CoA to malonyl-CoA, the first and rate-limiting step of de novo fatty acid biosynthesis." It requires biotin as a covalently bound cofactor (Lys786). Citrate promotes active filament formation. AMPK phosphorylation at Ser80 inactivates the enzyme (UniProt Q13085). Cryo-EM shows distinct active (citrate-bound) and inactive (BRCT-bound) human ACC1 filaments ([PDB 6G2D](https://rcsb.org/structure/6G2D), [6G2H](https://rcsb.org/structure/6G2H); Hunkeler et al., Nature 2018).

**Enzyme activity in P1 lymphocytes (PMID 34552920)**

| Normalization | vs control 1 | vs control 2 |
|---|---|---|
| Total cytoplasmic protein | −95% (p = 0.08) | −90% (p = 0.007) |
| ACC1 protein | −70% (p = 0.12) | −60% (p = 0.025) |

Only the comparisons with control 2 reached p < 0.05. The authors caution that western blot "may not be reliable for absolute quantification of ACC1."

**Lipidomics in P1 lymphocytes (n = 6 replicates, one patient; MetaboLights MTBLS3336)**

- PG, PC and PE decreased; PI and PS unchanged.
- Fatty acids longer than C16 decreased in PG and PC.
- Saturated species increased and monounsaturated species decreased.
- Polyunsaturated species decreased in PG but increased in PC.
- Authors' summary: "ACC1 deficiency mainly leads to a shift in membrane lipid composition."

**Cell function.** Abstract quotes: "In vitro functional studies revealed a deficit of cell motility in patient-derived cells"; "The cell motility deficit in both patient-derived cells and ACC1-KD were attenuated by palmitate." Lymphocyte proliferation and apoptosis did not differ from controls.

**Neurodevelopmental analogy (FASN, one step downstream; mouse and human organoids).** "Loss of FASN causes severe microcephaly, largely due to altered polarity of apical, radial glia progenitors and reduced progenitor proliferation" (PMID 34996870). FASN loss or missense change also impairs adult hippocampal neural stem cell activity in mice (PMID 23201681; PMID 32386572). ACC and FAS mRNA levels peak around postnatal day 5 in mouse brain (PMID 9051261).

These data make 6a plausible but do not prove it. FASN loss may also raise malonyl-CoA whereas ACC1 loss should lower it, so the two defects are not equivalent (my reasoning).

**Immune involvement, tissue injury, transcriptomics, proteomics, single-cell and spatial data:** None found in patients.

**Suggested terms**

- **GO process:** GO:0006633 (fatty acid biosynthetic process); GO:2001295 (malonyl-CoA biosynthetic process); GO:0030497 (fatty acid elongation); GO:0008654 (phospholipid biosynthetic process); GO:0055088 (lipid homeostasis); GO:0016477 (cell migration); GO:0061351 (neural precursor cell proliferation), inferred only.
- **GO function:** GO:0003989 (acetyl-CoA carboxylase activity).
- **CL, demonstrated:** CL:0000542 (lymphocyte); CL:0000057 (fibroblast).
- **CL, inferred:** CL:0000681 (radial glial cell); CL:0011020 (neural progenitor cell); CL:0011012 (neural crest cell).
- **CHEBI:** CHEBI:15351 (acetyl-CoA); CHEBI:15531 (malonyl-CoA); CHEBI:15756 (hexadecanoic acid); CHEBI:15956 (biotin); CHEBI:17517 (phosphatidylglycerol); CHEBI:64482 (phosphatidylcholine); CHEBI:16038 (phosphatidylethanolamine).

---

## 7. Anatomical structures affected

| Level | Structure | Basis |
|---|---|---|
| Organ | UBERON:0000955 (brain) | Delay, microcephaly, MRI (P1); seizure (P2) |
| Region | UBERON:0000956 (cerebral cortex) | Bilateral sulcal deepening in P1; cortical origin inferred |
| Tissue | UBERON:0001134 (skeletal muscle tissue) | Weakness; primary muscle involvement unproven |
| Region | UBERON:0001456 (face) | Dysmorphism in both patients |
| Subcellular | GO:0005829 (cytosol) | ACC1 localization (UniProt) |

- **Heart:** P1's cardiac testing was unremarkable.
- **Liver:** No liver disease was reported. Low hepatic ACC activity in the 1981 case is described second-hand by Lou et al.
- **Vision and hearing:** No abnormality in P1 at 25 months.
- **Laterality:** Cerebral findings were bilateral.

---

## 8. Temporal development

- **Onset:** P1 was first evaluated at 17 months and referred at 25 months. P2's onset age is not in the abstract. The 1981 case presented neonatally.
- **Pattern:** Insidious and developmental, without reported metabolic crises.
- **Course:** Chronic. P1 gained skills slowly between 25 and 51 months.
- **Stages, remission:** None defined.
- **Critical period:** Prenatal and early postnatal brain growth is a plausible window, inferred from PMID 34996870 and PMID 9051261. No treatment-timing evidence exists.

---

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence, incidence:** Unknown. The disorder is ultra-rare by case count, and under-ascertainment is likely.
- **Penetrance, expressivity:** Cannot be estimated from two patients.
- **Anticipation, germline mosaicism:** No reports; anticipation is not expected for this mechanism.
- **Founder effects:** Not established. East Asian enrichment of both P1 alleles merits attention but is not proof of a founder effect.
- **Carrier frequency:** No disease-wide figure is available. From VEP/gnomAD genome data, about 1 in 520 East Asians would carry c.6481C>T and about 1 in 1,300 would carry c.4858G>A (my calculation, 2 × allele frequency). Pathogenicity remains uncertain for the former in ClinVar.
- **Demographics:** One Chinese girl and one Iranian boy. No sex ratio can be inferred.
- **Fetal loss:** Lou et al. suggest ACACA screening in recurrent miscarriage could be informative. This is a hypothesis, supported by mouse lethality.

---

## 10. Diagnostics

**Genetic testing**

- **Exome sequencing found both genotyped patients**, with Sanger confirmation (PMID 34552920; PMID 36709796). NCIT:C101295 (Whole Exome Sequencing). Genome sequencing is a reasonable alternative (inference).
- **Confirm phase** by parental testing.
- **Include copy-number analysis**, because 17q12 deletions remove ACACA.
- **Available tests:** MedGen lists 18 tests, covering sequencing and deletion/duplication analysis.
- Karyotype, FISH, mitochondrial DNA and repeat-expansion testing have no specific role in confirming ACACAD.

**Biochemical testing**

- **No validated biomarker exists.**
- **Routine screens may miss it.** In P1, urine organic acids were unremarkable, lactate was mildly raised, and several acylcarnitines were low.
- **Functional confirmation:** ACC activity and ACC1 protein in lymphocytes, with lipidomics as research support. Assays should distinguish ACC1 from ACC2.

**Imaging and neurophysiology.** MRI showed sulcal deepening in P1. P1's electrophysiology was described as unremarkable, though the paper confuses the EEG and ECG labels. P2 had seizures, but EEG results are not in the abstract.

**Diagnostic criteria:** None published.

**Differential diagnosis**

The disease identities below are looked up. The distinguishing features are model inference from general knowledge and need sourcing before curation.

| Condition | Distinguishing approach |
|---|---|
| MONDO:0009666 (holocarboxylase synthetase deficiency) | Combined carboxylase defect with abnormal organic acids; biotin-responsive |
| MONDO:0009665 (biotinidase deficiency) | Low biotinidase activity; biotin-responsive |
| MONDO:0009949 (pyruvate carboxylase deficiency disease) | More marked lactic acidosis |
| MONDO:0013797 (chromosome 17q12 deletion syndrome) | Copy-number testing |
| FASN-related disorder | A de novo FASN variant, p.Ala2132Val, was reported with hypopituitarism, hypoparathyroidism, deafness, retinal dystrophy and developmental delay (PMID 40185395) |

**Screening.** I found no evidence of newborn screening for ACACAD. Cascade testing is feasible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** No survival statistics exist. P1 was alive at 51 months and P2 at seven years.
- **1981 case:** Outcome not retrieved.
- **Morbidity:** Persistent multi-domain developmental impairment. P2 also had epilepsy-spectrum involvement (seizure; epilepsy diagnosis not confirmed from the abstract).
- **Recovery:** Partial developmental gains in P1, not clearly attributable to treatment.
- **Prognostic factors:** None established. Residual enzyme activity is a plausible but untested factor.

---

## 12. Treatment

**No approved or proven disease-specific therapy exists.** The only treatment data are uncontrolled observations in P1.

| Intervention | Dose in P1, from 25 months | Term |
|---|---|---|
| Riboflavin | 60 mg/day | NCIT:C808 (Riboflavin); CHEBI:17015 (riboflavin) |
| Levocarnitine | 0.5 g/day | NCIT:C26657 (Levocarnitine); CHEBI:16347 ((R)-carnitine) |
| MCT oil | 10 mL/day | No exact NCIT term found |

**Response in P1 (Griffith scales, PMID 34552920)**

| Domain | At 25 months | After 19 months of treatment |
|---|---|---|
| Personal-social | 36% | 41% |
| Language | 30% | 45% |
| Eye-hand coordination | 20% | 41% |
| Vision | 34% | 49% |
| Gross motor | 44% | 44% |

The authors caution that "all the evaluations failed to exclude the normal biological development effect."

- **Palmitate:** Partial rescue of cell migration in vitro only. It is not a clinical recommendation.
- **Very-long-chain fatty acids:** Suggested by Lou et al., untested.
- **Biotin:** I found no evidence of benefit in ACACA-related disease.
- **ACC inhibitors:** These would be expected to worsen the defect (inference), and carry the developmental-toxicity signal noted in section 5.
- **Seizure management:** NCIT:C64172 (Anticonvulsant Therapy). No agent-specific data. Valproate caution might be considered given low acylcarnitines in P1, but this is my inference, not published ACACAD guidance.
- **Supportive care (general practice, no ACACAD-specific evidence):** NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C159273 (Speech Language Therapy); NCIT:C15433 (Nutritional Support); NCIT:C159269 (Special Education).
- **Gene, cell or RNA therapy; surgery; pharmacogenomics:** None found.
- **Trials:** ClinicalTrials.gov returned no studies for this condition ([API query](https://clinicaltrials.gov/api/v2/studies?query.cond=%22acetyl-CoA+carboxylase+deficiency%22)).

---

## 13. Prevention

- **Primary:** Reproductive options for known carrier couples, with NCIT:C15240 (Genetic Counseling). Recurrence risk is 25% per pregnancy when both parents are carriers. Prenatal or preimplantation testing requires confident classification of **both** familial variants, which is a real limitation given ClinVar's uncertain classification of p.Arg2161Trp.
- **Secondary:** Early exome sequencing in unexplained delay with microcephaly or hypotonia. No evidence yet shows that early diagnosis improves outcome.
- **Tertiary:** Growth, head circumference, development, nutrition and seizure monitoring. This is reasoned from the reported features; no surveillance guideline exists.
- **Immunization, public health and environmental measures:** No disease-specific measures found.

---

## 14. Other species and natural disease

- **Natural disease:** No naturally occurring animal ACACAD was found. OMIA was not searched directly.
- **Zoonotic potential:** Not applicable.

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | Acaca (one-to-one ortholog per Ensembl) | 107476 |
| NCBITaxon:10116 (Rattus norvegicus) | Acaca | 60581 |
| NCBITaxon:7955 (Danio rerio) | acaca | 559403 |

Source: [NCBI Gene](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&id=31,107476,559403,60581&retmode=json).

**Conservation of function.** ACC loss disrupts development or viability across distant species:
- In NCBITaxon:6239 (Caenorhabditis elegans), the embryonic polarity gene pod-2 "encodes acetyl-CoA carboxylase" (PMID 14527340).
- In NCBITaxon:7227 (Drosophila melanogaster), "ACC disruption in the oenocytes through RNA-interference or tissue-targeted mutation induces lethality" (PMID 22956916).

---

## 15. Model organisms

| Model | Key finding | Relevance and limits | PMID |
|---|---|---|---|
| Global Acc1 knockout mouse | Embryos "already undeveloped at embryonic day (E)7.5"; "they die by E8.5, and are completely resorbed at E11.5" | Shows ACC1 is essential; death is too early to model the human phenotype | 16103361 |
| Acc1 heterozygous mouse | mRNA halved, but protein and malonyl-CoA similar to wild type | Consistent with unaffected human carriers | 16103361 |
| Liver-specific knockout (Mao) | "accumulated 40-70% less triglycerides"; "no obvious health problem under normal feeding conditions" | Liver-restricted; no neurological readout | 16717184 |
| Liver-specific knockout (Harada) | Hepatic lipogenesis and malonyl-CoA maintained; ACC2 induced | Conflicts with Mao on hepatic lipogenesis | 17210641 |
| Platelet-specific knockout | "ACC1 deficiency profoundly reshaped the platelet phospholipidome" | Supports the membrane-lipid mechanism; mouse model | 40609082 |
| Drosophila germline Acc loss | "shifts cellular metabolism toward fatty acid oxidation"; oogenesis defects | Conserved metabolic role; no neural data | 41309601 |
| Rat and rabbit ACC inhibition | Growth retardation and dysmorphogenesis | Inhibits ACC1 and ACC2

I have enough retrieved material to write the report. Writing it now.

---

# Comprehensive Research Report: Acetyl-CoA Carboxylase Deficiency (ACACAD)

**Disease:** Acetyl-CoA carboxylase deficiency (ACC1 deficiency / acetyl-CoA carboxylase-alpha deficiency, ACACAD)
**MONDO:** MONDO:0013493 (acetyl-coa carboxylase deficiency) · **OMIM:** 613933 · **Causal gene:** *ACACA* (HGNC:84, encoding cytosolic acetyl-CoA carboxylase 1 / ACC1)

### Interpretation note and scope

This report concerns the autosomal-recessive inborn error of de novo fatty acid synthesis caused by biallelic variants in **ACACA** (the cytosolic ACC1 isoform), **not** *ACACB*/ACC2 (HGNC:85, OMIM 601557, a distinct mitochondria-associated regulator of fatty-acid oxidation whose human deficiency has not been described). *ACACA* is the gene named in the template (OMIM 200350 is the **gene** entry; OMIM **613933** is the **phenotype/disease** entry — both map to the same condition; MONDO:0013493 cross-references OMIM:613933, MEDGEN:124338, MESH:C562678, UMLS:C0268603, per the Monarch Initiative API).

**The most important caveat for a knowledge-base entry:** this is an **extremely rare disorder with a genuinely tiny evidence base** — essentially **one biochemically-and-genetically characterized proband** (Lou 2021, PMID 34552920), **one additional molecularly-confirmed proband** (Shafieipour 2023, PMID 36709796), and **one historical biochemical case** from 1981 (Blom, PMID 6114432) that predates sequencing. Gene–disease validity is rated only **Moderate** (PanelApp Australia) to **Limited** (Ambry Genetics) by GenCC. Much of the "mechanism" below is necessarily extrapolated from *ACACA*/*Fasn* animal and cell models and is labeled as such. I was unable to retrieve the full text of the 1981 NEJM letter (403) or OMIM 613933 directly (403); details attributed to them come from secondary sources and are flagged.

Evidence-source classes are labeled throughout: **[human clinical]**, **[model organism]**, **[in vitro]**, **[structured database]**, **[review]**, **[computational/inference]**.

---

## 1. Disease Information

**Overview.** ACACAD is a rare autosomal-recessive inborn error of **de novo fatty acid synthesis**. ACC1, the *ACACA* product, is a cytosolic biotin-dependent enzyme catalyzing the carboxylation of acetyl-CoA to malonyl-CoA — described by UniProt (Q13085) as *"the first and rate-limiting step of de novo fatty acid biosynthesis."* **[structured database]** The clinical picture in the two sequenced patients is a **neurodevelopmental disorder**: global/motor + intellectual developmental delay, hypotonia, poor growth, dysmorphic facial features, and (variably) microcephaly, with seizure reported once (PMID 36709796, 34552920). **[human clinical]**

**Key identifiers** (all retrieved):
- **MONDO:** MONDO:0013493 — label "acetyl-coa carboxylase deficiency"; exact synonym "ACACAD"; no definition in MONDO; parent MONDO:0003847 (hereditary disease) (Monarch API). **[structured database]**
- **OMIM:** 613933 (phenotype, ACACAD); 200350 (gene *ACACA*; HGNC gives *ACACA* omim_id 200350). **[structured database]**
- **MeSH:** C562678 (per MONDO xref; KEGG's "C562678"/"67562678" forms were inconsistent — verify). **[structured database]**
- **MedGen:** UID 124338 / CUI **C0268603**. **SNOMED CT:** 4920001. **ICD-11:** 5C52.Y (under 5C52 "Inborn errors of lipid metabolism") per KEGG. **KEGG DISEASE:** H02711. **[structured database]** ICD-10, Orphanet (ORPHA), and GARD codes were **not retrievable** (Orphanet served a browser-check interstitial; MalaCards 403).
- **HGNC:** *ACACA* = HGNC:84, 17q12; UniProt Q13085; NCBI Gene 31; Ensembl ENSG00000278540. **[structured database]**

**Synonyms / alternative names:** ACACAD; ACACA deficiency; ACC1 deficiency; acetyl-CoA carboxylase-alpha deficiency; "Acetyl-CoA: carboxylase deficiency" (MedGen); SNOMED variants "Deficiency of acetyl-CoA carboxylase," "Deficiency of acetyl-coenzyme A carboxylase." **[structured database]**

**Data derivation:** Disease-level knowledge derives from **individual published case reports** (not EHR aggregates) plus aggregated database curation (OMIM/MONDO/MedGen/KEGG) that itself rests on those same few cases.

---

## 2. Etiology

**Primary cause (genetic).** Biallelic (autosomal-recessive) pathogenic variants in ***ACACA*** causing loss of ACC1 function. This is a monogenic inborn error of metabolism; no environmental or infectious cause. **[human clinical / structured database]**

**Genetic risk factors — the reported disease alleles** (ClinVar/VEP, retrieved):
- **Patient 1 (Lou 2021, compound heterozygous)** [human clinical]:
  - *ACACA* **c.4858G>A, p.(Ala1620Thr)** on NM_198839.3 (= **c.4969G>A, p.(Ala1657Thr)** on MANE NM_198834.3; the paper labels it both "A1680T" and "A1620T" — internally inconsistent numbering). ClinVar VCV002443957 / rs749657231, **Pathogenic** (2024-01-31, no assertion criteria); maternal. gnomAD (VEP) genomes ~2.6×10⁻⁵, exomes ~1.0×10⁻⁵, highest in East Asian (~3.8×10⁻⁴ genomes). PolyPhen 0.018 (benign), SIFT 0.01. OMIM 200350.0001.
  - *ACACA* **c.6481C>T, p.(Arg2161Trp)** on NM_198839.3 (= **p.(Arg2198Trp)** on NM_198834.3). ClinVar VCV002443958 / rs765969361, **Uncertain significance** (2024-10-29, single submitter); paternal. gnomAD (VEP) genomes ~4.6×10⁻⁵, EAS genomes ~9.6×10⁻⁴. PolyPhen 0.546, SIFT 0. OMIM 200350.0002.
- **Patient 2 (Shafieipour 2023, homozygous)** [human clinical]:
  - *ACACA* **NM_198834.3:c.6641C>A, p.(Pro2214His)** (= p.Pro2177His on NM_198839.3). ClinVar VCV001799553 / rs2544608353, **Pathogenic/Likely pathogenic** (2024-01-31). No gnomAD frequency returned. PolyPhen 1.0, SIFT 0. OMIM 200350.0003.

All three are **missense**; none is recurrent in the population; all are rare/absent in gnomAD. **Variant type/class:** missense only in confirmed cases. No confirmed LoF (nonsense/frameshift/splice/structural) biallelic cases are reported — consistent with the inference that complete LoF is embryonic-lethal (see §6). **[computational/inference]**

**ClinVar landscape** [structured database]: 455 *ACACA* single-gene records total; of the "pathogenic"/"likely pathogenic" sets, **the large majority are 17q12 copy-number events** (deletions/duplications) in which *ACACA* is merely one of many genes (HNF1B-centered 17q12 deletion/duplication syndrome, MONDO:0013797), and are **not ACACA-specific evidence**. Only three SNVs tie to "Acetyl-CoA carboxylase deficiency": the two A1657Thr/Pro2214His pathogenic calls and the R2198Trp VUS. Note these calls carry "no assertion criteria" review status.

**Modifier genes:** *ACACB*/ACC2 is a plausible functional modifier — in mouse liver, hepatic ACC2 protein/activity were induced "1.4 and 2.2 times" to compensate for ACC1 loss (PMID 17210641) **[model organism]** — but no human modifier is established.

**Environmental / lifestyle / protective factors, gene–environment interactions:** None established. **[inference]** The one mechanistic hint that is *dietary* is that cellular phenotypes were partially rescued by **palmitate** in vitro (PMID 34552920; see §12), suggesting fatty-acid/lipid supplementation could in principle be protective — unproven in vivo.

**Carrier frequency / consanguinity:** Patient 2's parents were **consanguineous** (homozygous variant); Patient 1's parents were non-consanguineous (compound heterozygous). No carrier-frequency estimate is available (gnomAD constraint/pLI/LOEUF could not be retrieved — gnomAD API 400, GeneCards 403).

---

## 3. Phenotypes

Phenotype frequencies cannot be given as true percentages — the denominator is 2–3 patients. I give per-patient presence. The **HPO disease annotation for MONDO:0013493** (Monarch/HPOA, all from PMID 34552920 unless noted) comprises six terms; none carries a frequency qualifier. **[structured database / human clinical]**

| Phenotype | HPO term (retrieved) | Type | Patient 1 (Lou 2021) | Patient 2 (Shafieipour 2023) | 1981 case | Onset / course |
|---|---|---|---|---|---|---|
| Global developmental delay | **HP:0001263** (Global developmental delay) | symptom/sign | yes | yes (motor+intellectual) | — | infantile; course appears stable/slowly improving |
| Intellectual disability | **HP:0001249** (Intellectual disability) | sign | implied | yes | — | childhood |
| Motor delay | **HP:0001270** (Motor delay) | sign | yes | yes | — | infantile |
| Hypotonia | **HP:0001252** (Hypotonia) | clinical sign | yes (dx 17 mo) | (in disease background) | "hypotonic myopathy" | neonatal–infantile |
| Microcephaly | **HP:0000252** (Microcephaly) | physical | yes (HC 43.5 cm, <−3SD at 25 mo) | not in abstract | — | early childhood |
| Dysmorphic facial features | **HP:0001999** (Abnormal facial shape) | physical | yes (unspecified) | "facial dysmorphism" | — | — |
| Growth delay / poor growth | **HP:0001510** (Growth delay); short stature **HP:0004322** | physical | yes (ht & wt <−2SD) | "poor growth" | "poor growth" | infantile |
| Muscle weakness / myopathy | **HP:0001324** (Muscle weakness); **HP:0003198** (Myopathy, OMIM-sourced) | sign | yes ("muscle weakness," "fatigue") | yes ("muscle weakness") | "persistent myopathy" | — |
| Delayed speech / language disorder | **HP:0000750** (Delayed speech and language development) | behavioral/sign | yes ("language disorder") | yes ("language disorder") | — | childhood |
| Seizure | **HP:0001250** (Seizure) | sign | not reported | **yes** (novel finding) | — | childhood |
| Increased circulating lactate | **HP:0002151** (Increased circulating lactate concentration) | lab | yes (3.4 then 2.69 mM; ref 0.7–2.1) | — | — | — |
| Reduced tissue ACC activity | **HP:6000430** (Reduced tissue acetyl-CoA carboxylase activity) | lab | yes | — | yes (liver) | — |
| Decreased circulating carnitine | **HP:0003234** (Decreased circulating carnitine concentration) | lab | low acylcarnitines (C4/C5/C6/C16) | — | — | — |
| Fatigue | **HP:0012378** (Fatigue) | symptom | yes | — | — | — |

**Patient 1 detail (PMID 34552920)** [human clinical]: born 40 wk, BW 3.3 kg, BL 50 cm; evaluated at 17 mo (motor/intellectual delay, hypotonia, lactate 3.4 mM); at 25 mo HC 43.5 cm (<−3SD), ht/wt <−2SD. Brain MRI: *"the sulcus and fissures of bilateral cerebral area were deepening"* (authors relate this to brain malformation and cognitive deficit). Vision/hearing normal; EEG/ECG/echocardiogram "unremarkable"; urine organic acids and ceruloplasmin unremarkable; abnormal urine amino-acid ratios (Arg/Orn low, Cit/Arg high) and low serum acylcarnitines (C16 0.53 µM vs 0.75–6.2).

**Patient 2 detail (PMID 36709796)** [human clinical]: 7-year-old boy, consanguineous parents; *"motor and intellectual developmental delay, muscle weakness, language disorder, facial dysmorphism, and poor growth,"* plus **seizure** — *"we were able to identify seizure that has hitherto not been reported."* Microcephaly not mentioned in the abstract; EEG/MRI details not retrievable (full text behind paywall).

**1981 case (Blom)** [human clinical, pre-genomic]: newborn girl, severe respiratory/perinatal problems, *"hypotonic myopathy"* as the striking abnormality, later severe brain damage, persistent myopathy, poor growth; decreased ACC1 (plus G6PD and 6PGD) activity on liver biopsy (per secondary reviews). Causation (*ACACA* vs *ACACB*) could not be assigned (Lou 2021 discussion). I could **not** retrieve the primary letter to confirm metabolite/fibroblast details; a reported urinary organic-aciduria finding is from secondary sources only.

**Quality-of-life impact:** No formal QoL instruments (EQ-5D/SF-36/PROMIS) reported. The only functional-outcome data are **Griffiths Mental Development Scales** scores in Patient 1 (§12), which improved on treatment but could not be separated from normal maturation.

---

## 4. Genetic/Molecular Information

- **Causal gene:** *ACACA*, HGNC:84, NCBI Gene 31, 17q12, UniProt **Q13085** (ACACA_HUMAN). Canonical isoform 1 (Q13085-1, NM_198839.3, 2346 aa); **MANE Select isoform 4** (Q13085-4, NM_198834.3, 2383 aa) — this numbering difference is the source of the A1620/A1657/A1680 confusion. **[structured database]**
- **Pathogenic variants:** see §2. All missense; functional consequence **loss of function / reduced enzyme activity** (patient cells: ACC1 protein "decreased remarkably," activity ~5–10% of controls normalized to total protein, ~30–40% normalized to ACC1 protein; PMID 34552920). **[in vitro]** In-silico stability (SDM): both A1620T (ΔΔG −1.55) and R2161W (ΔΔG −0.3) predicted destabilizing. **[computational]**
- **Variant classification note:** A key curation subtlety — the Lou patient is a **compound heterozygote of one Pathogenic allele and one allele ClinVar still lists as a VUS (R2198Trp)**; treat the "pathogenic" labeling cautiously (no assertion criteria). The disorder's own *Pro2214His* and *Ala1657Thr* ClinVar entries are also "no assertion criteria."
- **Somatic vs germline:** All disease variants are **germline**. (Separately, *ACACA* appears in cancer somatic datasets — UniProt lists a somatic colorectal p.Arg1687Gln and a breast-cancer-susceptibility p.Ala2271Val — but these are unrelated to ACACAD. Keep germline syndrome separate from somatic associations.) **[structured database]**
- **Modifier genes:** *ACACB*/ACC2 (compensatory, model-based). **[model organism]**
- **Epigenetic / chromosomal:** No disease-specific methylation/histone data. *ACACA* lies within the **17q12 recurrent CNV region**; 17q12 deletion/duplication syndromes (MONDO:0013797) are a *distinct* contiguous-gene/HNF1B-driven entity and should **not** be conflated with monogenic ACACAD, even though *ACACA* is deleted/duplicated in them. **[structured database]**

**Protein architecture** (UniProt Q13085) [structured database]: biotin-carboxylase domain 117–618; ATP-grasp 275–466; biotinyl-binding 745–819 (biotinylated Lys786); carboxyltransferase region 1576–2234. EC 6.4.1.2; RHEA:11308. Regulatory sites: Ser80 phosphorylation by AMPK inactivates; Ser1263 phosphorylation required for BRCA1-BRCT binding. The confirmed patient missense variants (≈1620/1657, 2161/2198, 2214) cluster in/near the **C-terminal carboxyltransferase region**.

---

## 5. Environmental Information

No environmental, lifestyle, occupational, or infectious contributors are implicated — ACACAD is monogenic. **[inference]** The only environment-adjacent modifier is **dietary lipid**: palmitate rescued cell-motility defects in vitro (§12), motivating (unproven) fatty-acid/MCT supplementation. No toxin/CTD associations relevant to the germline disease were retrieved.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic *ACACA* missense variants** reduce ACC1 protein level and stability → **leads to** markedly reduced cytosolic ACC1 enzyme activity (patient lymphocytes ~5–10% of control normalized to total protein; ACC1-knockdown fibroblasts reproduce this). **[in vitro, demonstrated]** (PMID 34552920)
2. Reduced ACC1 activity → **results in** decreased carboxylation of acetyl-CoA to **malonyl-CoA** (the rate-limiting step of de novo fatty-acid synthesis; UniProt). **[inferred from enzymology; malonyl-CoA not directly measured in patient]**
3. Decreased malonyl-CoA → **leads to** reduced de novo synthesis and, importantly, **impaired elongation of fatty acids beyond C16** — in patient cells *"the longer chain (n > 16) fatty acids were reduced … in both PG and PC"* while palmitic acid (C16:0) itself was unchanged. **[in vitro, demonstrated]**
4. Altered fatty-acyl supply → **results in** a **shift in membrane phospholipid composition**: decreased phosphatidylglycerol (PG), phosphatidylcholine (PC) and phosphatidylethanolamine (PE); increased saturated and decreased monounsaturated fatty acids; divergent PUFA changes (↓ in PG, ↑ in PC). Authors: *"ACC1 deficiency mainly leads to a shift in membrane lipid composition."* **[in vitro, demonstrated]**
5. Disrupted membrane lipid homeostasis → **leads to** a **cell-motility/migration deficit** (patient lymphocytes and ACC1-KD fibroblasts; proliferation and apoptosis unchanged). **[in vitro, demonstrated]**
6. (Branch, **partly rescuable**) Exogenous **palmitate** (150 µM) **attenuates** the migration deficit in both patient cells and knockdown cells → supports lipid-supply causality. **[in vitro, demonstrated]**
7. Impaired lipid-dependent cellular function during development → **proposed to lead to** defective neurodevelopment (the authors hypothesize impaired **neural-crest / progenitor migration**). **This developmental step is inferred, not demonstrated in patient tissue.** **[inference]**
8. → Clinical **global developmental delay, microcephaly, hypotonia, dysmorphic features, poor growth, seizure**. **[human clinical, correlational]**

**Branch on dose/severity:** Complete ACC1 loss is **embryonic-lethal** (mouse *Acc1*⁻/⁻ "already undeveloped at E7.5," "die by E8.5, … completely resorbed at E11.5"; PMID 16103361). **[model organism]** Human patients therefore likely retain **partial/residual activity** — Lou et al.: *"the partly residual enzyme activity in our patient may partly explain the escape from embryonic lethality."* **[inference]** This predicts that true null biallelic genotypes present as **recurrent pregnancy loss** rather than live-born disease — consistent with (but not proven by) a 17q12-unrelated exome study listing an *ACACA* VUS in a family with "recurrent neonatal deaths" (PMID 34406647; unconfirmed significance).

**Supporting mechanistic analogy (distinct gene).** The sister enzyme in the same pathway, **FASN**, when deleted in mouse embryonic telencephalon and in human forebrain organoids, *"causes severe microcephaly, largely due to altered polarity of apical, radial glia progenitors and reduced progenitor proliferation"* (PMID 34996870) **[model organism / in vitro]**, and FASN is required for adult hippocampal neurogenesis (PMID 23201681). A human de novo *FASN* variant causes a multisystem disorder with developmental delay (PMID 40185395). These make a **de-novo-lipogenesis–dependent brain-development mechanism** biologically plausible for ACACAD, but they are **FASN, not ACACA** — label any such claim as cross-gene inference.

**Categories mapped:**
- **Molecular pathway:** de novo fatty acid biosynthesis (malonyl-CoA from acetyl-CoA, UniPathway UPA00655); GO:0006633 (fatty acid biosynthetic process), GO:2001295 (malonyl-CoA biosynthetic process), GO:0006084 (acetyl-CoA metabolic process), GO:0046949 (fatty-acyl-CoA biosynthetic process), GO:0008654 (phospholipid biosynthetic process), GO:0055088 (lipid homeostasis).
- **Cellular processes:** cell migration GO:0016477 (impaired); neural precursor cell proliferation GO:0061351 (inferred). Proliferation/apoptosis **not** affected in patient lymphocytes.
- **Protein dysfunction:** reduced stability + reduced activity → **loss of function** (GO:0003989 acetyl-CoA carboxylase activity).
- **Metabolic changes:** reduced long-chain FA elongation; membrane phospholipid remodeling; mild lactic acidemia (mechanism unclear — possibly secondary mitochondrial/energetic).
- **Subcellular compartment:** cytosol (GO:0005829; ACC1 is cytosolic — contrast ACC2 at the mitochondrial outer membrane).
- **Immune involvement:** none (disease). ACC1 is studied in T-cell/Th17 biology but not in this germline disorder.
- **Tissue damage:** not oxidative/ischemic/fibrotic; the lesion is developmental/metabolic.

**Omics retrieved:** Lipidomics on patient lymphocytes (MetaboLights **MTBLS3336**, Novogene platform) as above. No patient transcriptomics/proteomics/single-cell/spatial data.

---

## 7. Anatomical Structures Affected

- **Organ/system — primary: central nervous system** (UBERON:0000955 brain; UBERON:0000956 cerebral cortex — "deepened sulci/fissures" on MRI) and **musculoskeletal/skeletal muscle** (UBERON:0001134; hypotonia, myopathy, weakness). **Craniofacial** (UBERON:0001456 face — dysmorphism). Body systems: **nervous** and **musculoskeletal**; growth (endocrine/somatic) secondarily. **[human clinical]**
- **Secondary:** seizure focus (CNS); possible metabolic (lactate).
- **Tissue/cell level:** No primary patient CNS histology exists. Inferred target cells: **neural progenitor cells** (CL:0011020), **radial glial cells** (CL:0000681), and possibly **neural crest cells** (CL:0011012) — all **inference**, by analogy to FASN. Cells actually studied in vitro were patient **lymphocytes** (CL:0000542) and **fibroblasts** (CL:0000057).
- **Subcellular:** **cytosol** (GO:0005829) — site of ACC1 and de novo lipogenesis.
- **Localization / lateralization:** MRI changes described as **bilateral** cerebral; microcephaly is global.

---

## 8. Temporal Development

- **Onset:** Congenital/neonatal-to-infantile. Patient 1 symptomatic by ~17 months (likely earlier); 1981 case neonatal. Onset pattern **insidious/chronic** (developmental), not acute. **[human clinical]**
- **Progression:** Appears **static-to-slowly-improving** rather than neurodegenerative over the short follow-up available; Patient 1 showed developmental gains on treatment (confounded by maturation). No staging system exists. **[human clinical]**
- **Duration:** chronic/lifelong. **Remission:** none described; gains are developmental, not remission. **Critical period:** if the FASN-analogy mechanism holds, the **prenatal/early-postnatal period of cortical neurogenesis** would be the window of vulnerability (and of any intervention) — **inference**.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (HP:0000007) — both sequenced families (compound-het and homozygous), OMIM/MONDO/KEGG concordant. **[structured database / human clinical]**
- **Penetrance / expressivity:** Cannot be estimated from n≈2; both biallelic patients were affected (apparent complete penetrance in the homozygote). Expressivity appears variable (seizure in one, microcephaly prominent in the other). **Anticipation:** not applicable (not a repeat disorder). **Germline mosaicism:** none reported.
- **Consanguinity / founder:** Consanguinity relevant (homozygous Iranian family, PMID 36709796). No founder variant established.
- **Epidemiology:** **No prevalence or incidence figures exist** — Orphanet point prevalence not retrievable; the literature base is ~3 patients worldwide. Shafieipour 2023: *"only two acetyl-CoA carboxylase deficiency patients have been reviewed in the literature"* before their report. **Ultra-rare.** **[human clinical]**
- **Demographics / geography / sex:** Reported patients: Chinese (F), Iranian (M), and 1981 (F). Too few for sex ratio or geographic pattern. Two variants showed higher gnomAD frequency in East Asian populations (VEP), but no disease clustering is established. **Carrier frequency:** unavailable.

---

## 10. Diagnostics

- **Biochemical/lab (non-specific):** mild **hyperlactatemia** (HP:0002151); abnormal **plasma acylcarnitine** profile (low C16 etc.) and abnormal urine amino-acid ratios in Patient 1; urine **organic acids typically unremarkable/non-diagnostic**. Newborn-screening acylcarnitine/organic-acid panels are **not designed to detect** this disorder. **[human clinical]**
- **Enzyme assay:** reduced tissue/cellular **ACC1 activity** (HP:6000430) — historically on liver biopsy (1981), and in patient lymphocytes with Western-blot + activity assay (Lou 2021). Specialized, research-grade. **[in vitro / human clinical]**
- **Imaging:** brain **MRI** may show deepened cerebral sulci/fissures and microcephaly (non-specific). **[human clinical]**
- **EEG:** unremarkable in Patient 1; relevant given seizure in Patient 2.
- **Genetic testing — the diagnostic cornerstone.** Diagnosis is **molecular**: biallelic *ACACA* variants by **whole-exome sequencing** (NCIT:C101295 Whole Exome Sequencing) confirmed by **Sanger**, as in both patients. WES/WGS or a broad neurodevelopmental/IEM gene panel including *ACACA* is the realistic route; **single-gene testing is rarely the first step** because the phenotype is non-specific. **Chromosomal microarray** will detect 17q12 CNVs but those are a different disorder. **[human clinical]**
- **Omics diagnostics:** research **lipidomics** of patient cells (membrane phospholipid shift) is supportive but not clinical. Functional studies (ACC1 Western/activity, migration assays) are used to upgrade VUS evidence. **[in vitro]**
- **Clinical criteria:** none standardized. **Differential diagnosis:** other inborn errors with hypotonia + developmental delay ± lactic acidemia — **biotin-dependent multiple carboxylase deficiencies** (holocarboxylase synthetase deficiency MONDO:0009666 / HLCS HGNC:4976; biotinidase deficiency MONDO:0009665 / BTD HGNC:1122), **pyruvate carboxylase deficiency** (MONDO:0009949), mitochondrial disorders, and **17q12 deletion syndrome** (MONDO:0013797). The *ACACA*-specific pointer is reduced de novo lipogenesis with normal biotin-responsive carboxylases. **[inference / structured database]**
- **Screening:** No population newborn screen. In families with a known variant, **cascade/carrier testing** and **prenatal/preimplantation testing** are applicable.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No survival data; the two sequenced patients were alive at report (ages ~4 and 7). The 1981 infant had severe brain damage and poor growth (outcome not retrievable in detail). The dominant prognostic consideration is that **complete deficiency is incompatible with life** (embryonic lethality), so liveborn patients necessarily have residual function. **[human clinical / model organism inference]**
- **Morbidity/function:** chronic **intellectual disability, motor delay, hypotonia/weakness, poor growth**, and (variably) **epilepsy** — i.e., lifelong neurodevelopmental disability. Griffiths scores in Patient 1 were low but improved over 19 months of treatment (language 30→45–48%, eye-hand 20→37–41%), *"failed to exclude the normal biological development effect."* **[human clinical]**
- **Prognostic factors:** amount of **residual ACC1 activity** (inferred key determinant of severity vs lethality); presence of seizure/microcephaly. No validated prognostic biomarkers. **[inference]**

---

## 12. Treatment

**No approved or trial-tested therapy exists** (ClinicalTrials.gov returned **no studies** for this condition). Management is **empiric and supportive**, extrapolated from fatty-acid-oxidation-disorder practice. **[human clinical]**

- **Reported regimen (Patient 1, Lou 2021):** **riboflavin/vitamin B2 60 mg/day** (NCIT:C808 Riboflavin), **levocarnitine 0.5 g/day** (NCIT:C26657 Levocarnitine), and **MCT oil 10 mL/day** (medium-chain triglycerides; closest NCIT retrieved was NCIT:C79837 "MCT/LCT Lipid Emulsion" — no exact "medium-chain triglyceride" NCIT term found). Parents reported improved endurance and language; authors: *"MCT oil could be a good supplementation for the patient,"* but *"larger randomized, controlled, therapeutic trials are needed."* They also suggest **very-long-chain fatty-acid supplementation** (untested). **[human clinical]**
- **Mechanistic rationale / experimental lead:** **palmitate** rescued cell motility in vitro — supporting the idea that supplying the missing long-chain fatty-acid product could be therapeutic; **not tested clinically.** **[in vitro]**
- **Seizures:** standard **anticonvulsant therapy** (NCIT:C64172) as clinically indicated (Patient 2). **[human clinical, inferred standard care]**
- **Supportive/rehabilitative:** developmental/**physical therapy** (NCIT:C15302), **occupational therapy** (NCIT:C121351), **speech-language therapy** (NCIT:C159273), **special education** (NCIT:C159269), **nutritional support** (NCIT:C15433). **[standard-of-care inference]**
- **Pharmacogenomics, gene/cell/RNA/targeted/immuno-therapy, surgery:** none applicable/reported.

---

## 13. Prevention

- **Primary:** None at population level (monogenic, not vaccine-/exposure-preventable). For at-risk couples: **genetic counseling** (NCIT:C15240), carrier/cascade testing, and reproductive options — **prenatal diagnosis** and **preimplantation genetic testing** (no exact NCIT retrieved for either). **[standard genetics practice]**
- **Secondary:** no population newborn screen; early molecular diagnosis enables early developmental intervention and seizure management.
- **Tertiary:** supportive/rehabilitative care, seizure control, nutritional/growth support (§12).
- **Counseling note (pediatric/reproductive):** given the embryonic-lethality inference for null genotypes, recurrent pregnancy loss in a consanguineous family with a known *ACACA* variant may warrant counseling — **hypothesis-level**. **[inference]**

---

## 14. Other Species / Natural Disease

- **Orthologous genes (NCBI Gene, retrieved)** [structured database]:
  - Mouse *Acaca* — **Gene 107476**, NCBITaxon:10090, chr 11 (Ensembl ENSMUSG00000020532, one-to-one ortholog of human).
  - Rat *Acaca* — **Gene 60581**, NCBITaxon:10116, 10q26.
  - Zebrafish *acaca* — **Gene 559403**, NCBITaxon:7955, chr 5.
  - (Human *ACACA* Gene 31, NCBITaxon:9606.)
- **Natural disease in other species:** **None retrieved** (OMIA not reached). No companion-animal or wildlife ACACAD described in sources I accessed.
- **Comparative/evolutionary conservation:** de novo lipogenesis via ACC is deeply conserved and **essential**: mouse *Acc1* null embryonic-lethal (PMID 16103361); *Drosophila* ACC loss in oenocytes lethal via spiracle waterproofing failure (PMID 22956916); *C. elegans* **pod-2** = acetyl-CoA carboxylase, required for one-cell embryonic polarity (PMID 14527340); plant/yeast ACC essential (cited in Lou 2021). Essentiality is conserved; the **neurodevelopmental** presentation is specific to hypomorphic mammalian states. **[model organism]**
- **Zoonotic/cross-species transmission:** not applicable (genetic disease).

---

## 15. Model Organisms

**No model engineered to carry the patient *ACACA* missense alleles exists.** Available models address *ACACA* biology, not the human disease per se. **[model organism]**

- **Global *Acc1* knockout mouse (Abu-Elheiga 2005, PMID 16103361):** *"Acc(-/-) embryos are already undeveloped at embryonic day (E)7.5,"* *"they die by E8.5, and are completely resorbed at E11.5."* Heterozygotes: *ACC1* mRNA halved but *"the protein level of ACC1 and the total malonyl-CoA level were similar,"* with normal fatty-acid synthesis/oxidation and no phenotype. **Recapitulation:** models **essentiality/lethality** (and hence the inferred basis for residual-activity survival in patients) but **not** the postnatal neurodevelopmental phenotype. **Type:** constitutive KO; conditional alleles exist.
- **Liver-specific *Acc1* KO (Mao 2006, PMID 16717184):** *"liver-specific ACC1 knockout (LACC1KO) mice,"* *"accumulated 40–70% less triglycerides,"* otherwise healthy — demonstrates tissue-specific dispensability and ACC2 compensation.
- **Harada 2007 (PMID 17210641):** hepatic DNL/malonyl-CoA maintained; **ACC2 induced 1.4×/2.2×** — compensation mechanism.
- **Platelet-specific *Acc1* deletion (Octave 2025, PMID 40609082):** *"profoundly reshaped the platelet phospholipidome,"* ↓ arachidonic-acid PE plasmalogens — illustrates membrane-lipid remodeling from ACC1 loss (parallels the patient lipidomics).
- **In-vitro human models:** patient-derived **lymphocytes** and **ACC1-knockdown fibroblasts** (RNAi) reproduced reduced activity + migration deficit + palmitate rescue (Lou 2021) — the closest "disease model." No patient iPSC/organoid model exists; the relevant organoid work is **FASN**, not *ACACA* (PMID 34996870).
- **Pharmacologic developmental model:** dual ACC1/ACC2 inhibitor PF-05175157 in rat/rabbit caused *"developmental toxicity (growth retardation and dysmorphogenesis associated with disrupted midline fusion)"* (PMID 33247737) — supports a developmental role of ACC activity.
- **Resources:** MGI (mouse *Acaca*, Gene 107476), RGD (rat), ZFIN (zebrafish *acaca*). **Limitations:** rodent nulls are embryonic-lethal (no viable whole-animal disease model); no model carries human hypomorphic alleles; the human neurodevelopmental phenotype is not recapitulated in any existing animal.

---

## Key references (retrieved this session)

- **Lou X, et al.** *Biallelic Mutations in ACACA Cause a Disruption in Lipid Homeostasis That Is Associated With Global Developmental Delay, Microcephaly, and Dysmorphic Facial Features.* Front Cell Dev Biol. 2021;9:618492. **PMID 34552920**, PMC8450402, DOI 10.3389/fcell.2021.618492. (Open access; MetaboLights MTBLS3336.) **[human clinical + in vitro]**
- **Shafieipour N, et al.** *The third patient of ACACA-related acetyl-CoA carboxylase deficiency with seizure and literature review.* Eur J Med Genet. 2023;66(4):104707. **PMID 36709796**, DOI 10.1016/j.ejmg.2023.104707. **[human clinical]**
- **Blom W, de Muinck Keizer SM, Scholte HR.** *Acetyl-CoA carboxylase deficiency: an inborn error of de novo fatty acid synthesis.* N Engl J Med. 1981;305(8):465–466. **PMID 6114432**, DOI 10.1056/NEJM198108203050820. (Full text not retrievable — details from secondary sources.) **[human clinical, pre-genomic]**
- **Abu-Elheiga L, et al.** *Mutant mice lacking acetyl-CoA carboxylase 1 are embryonically lethal.* PNAS. 2005;102(34):12011–12016. **PMID 16103361**, PMC1189351. **[model organism]**
- **Mao J, et al.** PNAS. 2006;103(22):8552–8557. **PMID 16717184**. · **Harada N, et al.** Mol Cell Biol. 2007;27(5):1881–1888. **PMID 17210641**. · **Octave M, et al.** Blood Adv. 2025. **PMID 40609082**. **[model organism]**
- **Gonzalez-Bohorquez D, et al.** *FASN-dependent de novo lipogenesis is required for brain development.* PNAS. 2022;119(2):e2112040119. **PMID 34996870**. · **Knobloch M, et al.** Nature. 2013. **PMID 23201681**. · **Catlin NR, et al.** Toxicol Sci. 2021. **PMID 33247737** (cross-gene / pharmacologic analogy). **[model organism / in vitro]**
- **Vaz FM, et al.** *Disorders of fatty acid homeostasis.* J Inherit Metab Dis. 2025. **PMID 38693715** (review; notes Lou 2021 "followed by the identification of additional patients" — unverified beyond the two known cases). **[review]**
- Structured databases: UniProt **Q13085**; MONDO:0013493 (Monarch API); MedGen C0268603; KEGG H02711; HGNC:84; ClinVar (VCV002443957, VCV002443958, VCV001799553); Ensembl VEP; GenCC SGC-176360.1 (Moderate) & SGC-103172.1 (Limited).

## Gaps / unretrieved (explicit)

- **OMIM 613933 full entry, the 1981 NEJM letter, Orphanet, MalaCards, LOVD, ClinVarMiner, GeneCards** — all blocked (403 / browser-check). Prevalence, ORPHA code, ICD-10, and primary 1981 metabolite/fibroblast data are therefore **not confirmed from primary sources**.
- **gnomAD constraint (pLI/LOEUF)** for *ACACA* — not retrieved.
- Several template sections (epigenetics, immune involvement, formal QoL, staging, trials, veterinary natural disease) **have no disease-specific data** and are marked as such rather than filled from memory.
- The claim of "additional patients" beyond the three (Vaz 2025 review) could **not** be substantiated with a specific citation; treat the confirmed patient count as **two molecularly-confirmed + one historical**.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 23 |
| On topic | 7 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:32386572` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:15333468` *(abstract only)*: "may play a role in breast cancer susceptibility"
  - closest text in source: "In order to investigate if certain ACCalpha alleles may be high-risk breast cancer susceptibility alleles, 37 extended breast and breast/ovarian cancer families negative for BRCA1 and BRCA2 mutations were exhaustively screened for sequence variations in the entire coding sequence, intron-exon junctions, 5'UTR, 3'UTR (untranslated regions) and the promoter regions of the ACCalpha gene"
- `PMID:34406647` *(abstract only)*: "Recurrent neonatal deaths"
  - Text part not found as substring: 'Recurrent neonatal deaths' (note: only abstract available for PMID:34406647, full text may contain this excerpt)
- `PMID:34406647` *(abstract only)*: "recurrent neonatal deaths"
  - Text part not found as substring: 'recurrent neonatal deaths' (note: only abstract available for PMID:34406647, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 87 |
| Resolved | 77 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 62 |
| Terms named correctly | 51 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013493` (11 mentions) - the report calls it "acetyl-coa carboxylase deficiency", "label "acetyl-coa carboxylase deficiency", "Monarch API"; MONDO calls it **acetyl-coa carboxylase deficiency**
- `HP:6000430` (3 mentions) - the report calls it "Reduced tissue acetyl-CoA carboxylase activity", "ACC1 activity", "Enzyme assay:** reduced tissue/cellular **ACC1 activity"; HP calls it **Reduced tissue acetyl-CoA carboxylase activity**
- `GO:0016477` (2 mentions) - the report calls it "cell migration", "impaired"; GO calls it **cell migration**
- `GO:0061351` (2 mentions) - the report calls it "neural precursor cell proliferation", "inferred"; GO calls it **neural precursor cell proliferation**
- `NCIT:C15302` (2 mentions) - the report calls it "Physical Therapy", "physical therapy", "Supportive/rehabilitative:** developmental/**physical therapy"; NCIT calls it **Physical Therapy**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005829` (4 mentions) - the report calls it "cytosol", "Subcellular:** **cytosol"; GO calls it **cytosol**
- `HP:0002151` (3 mentions) - the report calls it "Increased circulating lactate concentration", "hyperlactatemia"; HP calls it **Increased circulating lactate concentration**, and lists "Elevated lactate" among its other names
- `MONDO:0013797` (5 mentions) - the report calls it "chromosome 17q12 deletion syndrome", "17q12 deletion syndrome"; MONDO calls it **chromosome 17q12 deletion syndrome**, and lists "17q12 deletion syndrome" among its other names
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance:** **Autosomal recessive"; HP calls it **Autosomal recessive inheritance**, and lists "Autosomal recessive" among its other names
- `MONDO:0009949` (2 mentions) - the report calls it "pyruvate carboxylase deficiency disease", "pyruvate carboxylase deficiency"; MONDO calls it **pyruvate carboxylase deficiency disease**
- `NCIT:C64172` (2 mentions) - the report calls it "Anticonvulsant Therapy", "anticonvulsant therapy", "Seizures:** standard **anticonvulsant therapy"; NCIT calls it **Anticonvulsant Therapy**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005829` - called "cytosol", "Subcellular:** **cytosol"
- `MONDO:0013493` - called "acetyl-coa carboxylase deficiency", "label "acetyl-coa carboxylase deficiency", "Monarch API"
- `HP:0002151` - called "Increased circulating lactate concentration", "hyperlactatemia"
- `HP:6000430` - called "Reduced tissue acetyl-CoA carboxylase activity", "ACC1 activity", "Enzyme assay:** reduced tissue/cellular **ACC1 activity"
- `MONDO:0013797` - called "chromosome 17q12 deletion syndrome", "17q12 deletion syndrome"
- `GO:0016477` - called "cell migration", "impaired"
- `GO:0061351` - called "neural precursor cell proliferation", "inferred"
- `CL:0000542` - called "lymphocyte", "lymphocytes"
- `CL:0000057` - called "fibroblast", "fibroblasts"
- `CL:0000681` - called "radial glial cell", "radial glial cells"
- `CL:0011020` - called "neural progenitor cell", "neural progenitor cells"
- `CL:0011012` - called "neural crest cell", "neural crest cells"
- `HP:0000007` - called "Autosomal recessive inheritance", "Autosomal recessive", "Inheritance:** **Autosomal recessive"
- `MONDO:0009949` - called "pyruvate carboxylase deficiency disease", "pyruvate carboxylase deficiency"
- `NCIT:C64172` - called "Anticonvulsant Therapy", "anticonvulsant therapy", "Seizures:** standard **anticonvulsant therapy"
- `NCIT:C15302` - called "Physical Therapy", "physical therapy", "Supportive/rehabilitative:** developmental/**physical therapy"
- `NCIT:C121351` - called "Occupational Therapy", "occupational therapy"
- `NCIT:C159273` - called "Speech Language Therapy", "speech-language therapy"
- `NCIT:C15433` - called "Nutritional Support", "nutritional support"
- `NCIT:C159269` - called "Special Education", "special education"
- `NCIT:C15240` - called "Genetic Counseling", "genetic counseling"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `RHEA:11308` (2 mentions)
- `MIM:613933` (1 mention)
- `OMIM:613933` (1 mention)
- `MEDGEN:124338` (1 mention)
- `MESH:C562678` (1 mention)
- `UMLS:C0268603` (1 mention)