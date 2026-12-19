---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T21:49:41.105256'
end_time: '2026-11-30T22:12:39.632102'
duration_seconds: 1378.53
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lipid Storage Myopathy Due to Flavin Adenine Dinucleotide Synthetase
    Deficiency
  mondo_id: MONDO:0009703
  category: Mendelian
  causal_genes: FLAD1
  omim_id: OMIM:255100
  synonyms: LSMFLAD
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
  web_search_requests: 10
  num_turns: 45
  total_cost_usd: 4.0865303299999995
  session_id: 2790c3be-dde5-4883-905c-12dd49400b7d
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 210
  retrieval_calls: 207
  assistant_text_blocks: 5
citation_count: 13
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 10
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:31392824
  relevance_assessed: 45
  on_topic: 29
  off_topic: 2
  off_topic_references:
  - PMID:38688286
  - PMID:39846587
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 106
  verified: 99
  not_found: 0
  obsolete: 0
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 50
  labels_matching: 10
  labels_mismatched: 31
  mislabelled_terms:
  - term_id: HP:0001290
    reported_labels:
    - Sign
    ontology_label: Generalized hypotonia
  - term_id: HP:0003701
    reported_labels:
    - Sign
    ontology_label: Proximal muscle weakness
  - term_id: HP:0003546
    reported_labels:
    - Symptom
    ontology_label: Exercise intolerance
  - term_id: HP:0003326
    reported_labels:
    - Symptom
    ontology_label: Myalgia
  - term_id: HP:0001283
    reported_labels:
    - Sign
    ontology_label: Bulbar palsy
  - term_id: HP:0030319
    reported_labels:
    - Sign
    ontology_label: Weakness of facial musculature
  - term_id: HP:0001260
    reported_labels:
    - Symptom
    ontology_label: Dysarthria
  - term_id: HP:0002093
    reported_labels:
    - Sign
    ontology_label: Respiratory insufficiency
  - term_id: HP:0011951
    reported_labels:
    - Complication
    ontology_label: Aspiration pneumonia
  - term_id: HP:0001638
    reported_labels:
    - Sign
    ontology_label: Cardiomyopathy
  - term_id: HP:0004755
    reported_labels:
    - Sign
    ontology_label: Supraventricular tachycardia
  - term_id: HP:0002650
    reported_labels:
    - Sign
    ontology_label: Scoliosis
  - term_id: HP:0000518
    reported_labels:
    - Sign
    ontology_label: Cataract
  - term_id: HP:0001385
    reported_labels:
    - Physical
    ontology_label: Hip dysplasia
  - term_id: HP:0003128
    reported_labels:
    - Lab
    ontology_label: Lactic acidosis
  - term_id: HP:0001946
    reported_labels:
    - Lab
    ontology_label: Ketosis
  - term_id: HP:0045045
    reported_labels:
    - Lab
    ontology_label: Elevated circulating fatty acylcarnitine concentration
  - term_id: HP:0003219
    reported_labels:
    - Lab
    ontology_label: Ethylmalonic aciduria
  - term_id: HP:0003150
    reported_labels:
    - Lab
    ontology_label: Glutaric aciduria
  - term_id: HP:0003215
    reported_labels:
    - Lab
    ontology_label: Elevated urinary dicarboxylic acid level
  - term_id: HP:0001992
    reported_labels:
    - Lab
    ontology_label: Organic aciduria
  - term_id: HP:0003236
    reported_labels:
    - Lab
    ontology_label: Elevated circulating creatine kinase activity
  - term_id: HP:0003688
    reported_labels:
    - Pathology
    ontology_label: Cytochrome C oxidase-negative muscle fibers
  - term_id: HP:0012548
    reported_labels:
    - Imaging / pathology
    ontology_label: Fatty replacement of skeletal muscle
  - term_id: HP:0001522
    reported_labels:
    - Outcome
    ontology_label: Death in infancy
  - term_id: GO:0006747
    reported_labels:
    - UniProt, IDA
    ontology_label: FAD biosynthetic process
  - term_id: GO:0006694
    reported_labels:
    - for the adrenal branch
    ontology_label: steroid biosynthetic process
  - term_id: GO:0005759
    reported_labels:
    - isoform 1; UniProt IDA
    ontology_label: mitochondrial matrix
  - term_id: GO:0005743
    reported_labels:
    - respiratory chain, ETF-QO
    ontology_label: mitochondrial inner membrane
  - term_id: GO:0005829
    reported_labels:
    - isoform 2
    ontology_label: cytosol
  - term_id: GO:0005634
    reported_labels:
    - PMID 23946482
    ontology_label: nucleus
  labels_variant: 9
  unresolvable_prefixes:
  - OMIM
  - Rhea
  - OMIA
  - MGI
  - RGD
  - SGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lipid Storage Myopathy Due to Flavin Adenine Dinucleotide Synthetase Deficiency
- **MONDO ID:** MONDO:0009703 (if available)
- **Causal gene(s):** FLAD1
- **OMIM:** OMIM:255100
- **Synonyms:** LSMFLAD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lipid Storage Myopathy Due to Flavin Adenine Dinucleotide Synthetase Deficiency** covering all of the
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

I'm collecting the primary FLAD1/LSMFLAD literature (the Olsen 2016 cohort, later case reports, OMIM/MedGen and KEGG) and will read the key papers in full before writing the report.

Database identifiers are mostly confirmed (MONDO, MedGen, KEGG, UniProt, HGNC, orthologs). I'm making one last attempt to find the Orphanet code, then writing the report.

# Lipid Storage Myopathy Due to FAD Synthetase Deficiency (LSMFLAD; FLAD1-related MADD): Research Report

**How I scoped this.** The report covers the disease defined by **MONDO:0009703 / OMIM #255100**, which is caused by **biallelic variants in *FLAD1***. *FLAD1* (HGNC:24671; OMIM *610595; 1q21.3) encodes FAD synthase (FADS), the last enzyme in the riboflavin → FMN → FAD pathway. MONDO's preferred label for this ID is the older OMIM title, "myopathy with abnormal lipid metabolism," with LSMFLAD as a related synonym. In the literature the disorder usually appears as "FLAD1-associated multiple acyl-CoA dehydrogenase deficiency (MADD)" or "FAD synthase deficiency." Everything below is limited to *FLAD1*. MADD caused by ETFA, ETFB, ETFDH or SLC52A1–3 comes up only as a differential diagnosis.

**Sources and their limits.** PubMed and PMC web pages were blocked by bot checks during this session. Abstracts came instead from NCBI E-utilities and Europe PMC, and full text was read for Olsen et al. 2016 (PMC4908180), Muru et al. 2019 (PMC6732309) and part of Averina et al. 2026 (JCI Insight). The retrieval tool limited verbatim quotation, so quotes are short excerpts. I could not retrieve the Orphanet disease page, the OMIM entry itself, or the full texts of García-Villoria 2018, Ryder 2019, Lee 2021 and Wen 2024. Where those gaps matter, the relevant section says so.

**Evidence tags:** [H] human clinical; [IV] in vitro or cellular; [MO] model organism; [DB] database or computational.

---

## 1. Disease Information

### Overview
LSMFLAD is an autosomal recessive inborn error of riboflavin (vitamin B2) metabolism. Too little FAD synthase activity produces a biochemical picture of **multiple acyl-CoA dehydrogenase deficiency (MADD)**, often with **combined mitochondrial respiratory-chain deficiency** and **lipid storage myopathy**. Severity ranges from lethal neonatal or infantile disease to adult-onset muscle weakness. Some patients respond to riboflavin, and response depends on genotype.

- MedGen's OMIM-derived definition calls it an "autosomal recessive inborn error of metabolism" with variable mitochondrial dysfunction. Some patients have severe infantile onset with cardiac and respiratory insufficiency and die early; others have a milder course with muscle weakness starting in adulthood; some improve with riboflavin (MedGen 934789, https://www.ncbi.nlm.nih.gov/medgen/934789) [DB].
- KEGG describes it as "recently reported as a novel riboflavin metabolism disorder resembling multiple acyl-CoA dehydrogenase deficiency (MADD)" (KEGG H02527, https://www.kegg.jp/entry/H02527) [DB].
- The founding report is Olsen et al. 2016, *Am J Hum Genet* 98:1130–1145, **PMID 27259049**. Its title is "Riboflavin-Responsive and -Non-responsive Mutations in FAD Synthase Cause Multiple Acyl-CoA Dehydrogenase and Combined Respiratory-Chain Deficiency." The abstract says FAD added in vitro had a "chaperone-like action" on one mutant protein [H/IV].

### Identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0009703 ("myopathy with abnormal lipid metabolism"). Parents: MONDO:0005336 myopathy; MONDO:0700223 hereditary skeletal muscle disorder | OLS4 |
| OMIM (phenotype) | #255100 | MedGen, KEGG, UniProt |
| OMIM (gene) | *610595 (*FLAD1*) | HGNC, Olsen 2016 |
| MedGen / UMLS | 934789 / C4310822 | MedGen |
| MeSH | C562935 (supplementary concept) | KEGG, MONDO xref |
| GARD | 0024689 | MONDO xref |
| SNOMED CT | 240095001 | MONDO xref |
| ICD-11 | 5C52.Y, under 5C52 "Inborn errors of lipid metabolism" | KEGG H02527 |
| KEGG Disease | H02527 | KEGG |
| ICD-10 | **Not retrieved.** No ICD-10 code was found in KEGG, MONDO or MedGen | — |
| Orphanet | **Disease ORPHA code not retrieved** (the site was bot-blocked). HGNC lists the Orphanet *gene* ID 470342. Snippets in search results said GeneCards links *FLAD1* to "MADD, mild type," which I could not verify on Orphanet | HGNC; GeneCards via search |
| ClinGen | A ClinGen condition page exists for MONDO:0009703 (https://search.clinicalgenome.org/kb/conditions/MONDO:0009703); curation status not retrieved | MONDO xref |

### Synonyms
- Lipid storage myopathy due to flavin adenine dinucleotide synthetase deficiency (LSMFLAD)
- Myopathy with abnormal lipid metabolism (MONDO and MedGen preferred label)
- Lipid storage myopathy due to FLAD1 deficiency (KEGG)
- FAD synthase deficiency
- FLAD1-associated multiple acyl-CoA dehydrogenase deficiency (PMID 31392824)
- Riboflavin-responsive MADD due to *FLAD1* variants (FLAD1-RRMADD; PMID 38228875)

### Type of evidence
Everything here comes from **published case reports and small case series** (about two dozen individuals) plus disease-level databases (OMIM, MedGen, KEGG, MONDO, HPO). There are no EHR-derived or registry data and no natural-history studies.

---

## 2. Etiology

### Causal factors
- **Genetic, monogenic, autosomal recessive.** Biallelic loss-of-function or hypomorphic *FLAD1* variants reduce FAD synthase activity (PMID 27259049) [H/IV].
- **Mechanism:** shortage of FAD cofactor impairs FAD-dependent mitochondrial flavoproteins (acyl-CoA dehydrogenases, ETF and ETF-QO, complex II). This produces a MADD-like defect in fatty-acid oxidation and a respiratory-chain deficiency (see Section 6).

### Genetic risk factors
- **Causal variants:** see Section 4. Recurrent alleles include c.745C>T p.(Arg249*), reported homozygous in at least three patients, and c.1588C>T p.(Arg530Cys), found in several compound heterozygotes.
- **Susceptibility loci, GWAS and modifier genes:** none reported in the retrieved literature.

### Environmental risk factors
No environmental *cause* has been described. Some factors plausibly modify expression:
- **Riboflavin intake.** Biochemical and clinical response to riboflavin supplementation (PMIDs 27259049, 28433476, 30311138, 34454814) shows that flavin availability modifies the phenotype [H].
- **Catabolic stress, infection and fasting.** The Muru et al. NBS case was managed with "shortened breastfeeding intervals and acute-illness contingency planning" (PMID 31392824). This is a precaution taken by analogy with other fatty-acid oxidation disorders, not an effect demonstrated in FLAD1 disease [H].
- **Analogous MADD data (not FLAD1):** In ETFDH-related riboflavin-responsive MADD, a vegetarian diet independently predicted recurrence (PMID 34718578). In carriers of a single heterozygous *ETFDH* variant, riboflavin deficiency plus a high-fat diet triggered the disease phenotype in knock-in mice (PMID 42231330). These results suggest, but do not show, that low dietary riboflavin could worsen FLAD1 disease [MO/H, by analogy].

### Protective factors
- **Riboflavin supplementation** is the only candidate protective factor (Section 12).
- **Genetic protection:** Alternative *FLAD1* transcripts encode isoforms that contain only the FADS domain (isoform 6 / FADS6, starting at Met268). These are proposed to preserve residual FAD synthesis in patients with frameshifts upstream in the MPTb domain, which would explain why biallelic frameshift genotypes are survivable (PMIDs 27259049, 29316637, 31835305) [IV]. No population-level protective alleles have been reported.

### Gene–environment interactions
These have not been studied directly in FLAD1 disease. The mechanistic logic is that hypomorphic FADS variants, especially p.Ser495del with its raised K<sub>m</sub> for FMN, should be sensitive to cellular riboflavin and FMN levels. Olsen et al. state that this variant "is expected to be more sensitive to physiological changes in cellular amounts of riboflavin" (PMID 27259049) [IV]. In patient fibroblasts homozygous for c.745C>T, reduced expression of the riboflavin transporter RFVT2 (*SLC52A2*) adds a defect in vitamin uptake (PMID 36480241) [IV]. I did not search CTD for curated FLAD1 chemical–gene interactions.

---

## 3. Phenotypes

### Clinical spectrum
- **Founding cohort** (Olsen 2016, PMID 27259049; 9 patients, 7 families) [H]:
  - **Onset:** 32 hours of life to 44 years.
  - **Deaths:** 5 of 9 in Table 1 (at 3 days, 4 months, 6 months, 9 months and 16 years). The Discussion says "four died," which conflicts with the table.
  - **Typical features:** "Typical clinical phenotypes were hypotonia and swallowing and speech difficulties"; "many developed respiratory insufficiencies or arrest"; scoliosis in 3 of 9; cardiomyopathy in 1 of 9; 2 needed pacemakers "because of tachycardia or sudden cardiac arrest."
  - **Absent features:** no hearing or visual impairment, normal nerve conduction, and no "progressive neurological signs" of the kind seen in riboflavin-transporter disease.
- **Later reports** add:
  - lactic acidosis, vocal-cord paralysis and stridor (PMID 30982706);
  - facial and bulbar weakness (PMID 34454814);
  - Gowers sign (PMID 37229023);
  - dysmorphic auricular helix and hypospadias (PMID 30061063);
  - cataract (title of PMID 30427553);
  - Beevor's sign and bulbar symptoms (PMID 35342266);
  - **neonatal adrenal insufficiency**, hip dysplasia and Klippel–Feil anomaly (PMID 42708366, 2026).

### Phenotype table (HPO IDs checked against the JAX HPO annotation for OMIM:255100 and OLS4)

| Phenotype | Type | HPO | Onset / course | Frequency (from retrieved data) | Key source(s) |
|---|---|---|---|---|---|
| Generalized hypotonia | Sign | HP:0001290 | Neonatal to infantile; can improve with riboflavin | "Typical"; in most early-onset cases | 27259049; 30061063 (both sibs at 2 mo) |
| Myopathy / lipid storage myopathy | Sign / pathology | HP:0003198; HP:0009058 (Increased muscle lipid content) | Any age | LSM on biopsy in 6 of 9 (Olsen); also 30061063, 34454814, 38228875 | 27259049 |
| Proximal muscle weakness | Sign | HP:0003701 | Childhood to adult; fluctuating | Main feature of late-onset cases (onset at 20 y and 44 y) | 27259049; 28433476; 37229023 |
| Exercise intolerance | Symptom | HP:0003546 | Childhood or adult | In HPO annotation; frequency not quantified | MedGen / HPO |
| Myalgia (exertional) | Symptom | HP:0003326 | Adolescent or adult | All 11 LSM patients in the Indian cohort, which included 1–2 with *FLAD1* | 35342266 |
| Gowers sign | Sign | HP:0003391 | Age 3 y | 1 case report | 37229023 |
| Dysphagia / feeding difficulties | Symptom | HP:0002015 / HP:0011968 | Infancy | "Typical" (Olsen); 30061063; 34454814 | 27259049 |
| Bulbar palsy | Sign | HP:0001283 | Infancy (3 mo) to adult | Several reports | 30982706; 34454814; 35342266 |
| Weakness of facial musculature | Sign | HP:0030319 | Infancy | 1 case (progressive bilateral) | 34454814 |
| Dysarthria / speech difficulty | Symptom | HP:0001260 | Childhood | "Typical" (Olsen) | 27259049 |
| Vocal cord paralysis; stridor | Sign | HP:0001605; HP:0010307 | 3 months | 1 case | 30982706 |
| Respiratory insufficiency | Sign | HP:0002093 | Infancy most often; also episodic | "Many" (Olsen); recurrent respiratory distress (34454814); 30061063 | 27259049 |
| Aspiration pneumonia | Complication | HP:0011951 | Infancy | 1 case (led to hypoxic-ischemic encephalopathy) | 30982706 |
| Cardiomyopathy | Sign | HP:0001638 | Variable | 1 of 9 (Olsen); HPO "Occasional" | 27259049 |
| Supraventricular tachycardia / arrhythmia (pacemaker) | Sign | HP:0004755 | Variable | 2 of 9 needed pacemakers | 27259049 |
| Scoliosis | Sign | HP:0002650 | Childhood | 3 of 9 (Olsen); also 30427553 and 42708366 (severe, with Klippel–Feil) | 27259049 |
| Cataract | Sign | HP:0000518 | Not retrieved | 1 case (letter title only) | 30427553 |
| Hypospadias; Abnormal helix morphology | Physical | HP:0000047; HP:0011039 | Congenital | 2 Turkish siblings ("suggested" additional features) | 30061063 |
| Adrenal insufficiency (with hyponatremia, hyperkalemia) | Lab / endocrine | HP:0000846; HP:0002902; HP:0002153 | Neonatal (day 6 and day 17) | 2 siblings, one family | 42708366 |
| Hip dysplasia | Physical | HP:0001385 | 4–6 months | 2 siblings | 42708366 |
| Lactic acidosis | Lab | HP:0003128 | Neonatal or infantile; persistent | 1 case (pH 7.197, lactate 61 mg/dL); lactate also noted in Olsen S2 | 30982706; 27259049 |
| Ketosis | Lab | HP:0001946 | Infancy | Olsen S4a | 27259049 |
| Elevated circulating fatty acylcarnitines (C4–C18) | Lab | HP:0045045 | From newborn period | Nearly universal when measured | 27259049; 31392824; 30982706 |
| Ethylmalonic aciduria | Lab | HP:0003219 | Newborn onward | Most patients | 27259049; 31392824 |
| Glutaric aciduria | Lab | HP:0003150 | Newborn onward | Several | 27259049; 31392824 |
| Elevated urinary dicarboxylic acids (adipic, suberic, sebacic) | Lab | HP:0003215 | Newborn onward | Several | 27259049; 31392824 |
| Organic aciduria | Lab | HP:0001992 | — | "all reported individuals… showed MADD or ethylmalonic and/or adipic aciduria" | 27259049 |
| Elevated circulating creatine kinase activity | Lab | HP:0003236 | Variable | HPO "Occasional"; CK 330 U/L in the NBS case | 31392824 |
| Decreased activity of mitochondrial complex I / II / IV | Lab (muscle) | HP:0011923 / HP:0008314 / HP:0008347 | — | Combined defects in 5 of 7 muscle samples studied | 27259049 |
| Cytochrome C oxidase-negative muscle fibers (faint COX) | Pathology | HP:0003688 | — | More common in FLAD1 than ETFDH RR-MADD | 38228875; 27259049 |
| Fatty replacement of skeletal muscle | Imaging / pathology | HP:0012548 | Adult | In HPO annotation | MedGen / HPO |
| Death in infancy | Outcome | HP:0001522 | — | 4 of 9 died before 1 year (Olsen table); both Yıldız siblings at about 6 months | 27259049; 30061063 |
| Autosomal recessive inheritance; Variable expressivity | Inheritance | HP:0000007; HP:0003828 | — | — | MedGen |
| Infantile onset | Onset | HP:0003593 | — | Most reported cases | HPO |

**HPO annotation quality flag [DB].** The JAX HPO annotation for OMIM:255100 cites **PMID 24311462** for "Infantile onset," "Respiratory insufficiency," "Decreased activity of mitochondrial complex I/IV" and "Autosomal recessive inheritance." That PMID is a Frías syndrome / *BMP4* deletion paper (Am J Med Genet A 2014). This looks like a mis-citation; PMID 27259049 is the probable intended source. The annotation should be corrected before anyone imports it.

### Severity, progression and quality of life
- **Severity** is very variable. In Olsen's grouping, carriers of at least one in-frame or missense FADS-domain allele (S1b, S2, S3) had milder, riboflavin-responsive disease. Biallelic MPTb-domain frameshifts gave early lethal disease, with exceptions (PMID 27259049).
- **Course:** episodic or fluctuating weakness in late-onset cases. In the early-onset form, progression to respiratory failure is rapid (PMIDs 30982706, 30061063).
- **Quality of life:** no EQ-5D, SF-36 or PROMIS data exist. The functional effects reported are being bedridden after hypoxic-ischemic encephalopathy (PMID 30982706), dependence on feeding support (inferred from dysphagia and feeding difficulty), and pacemaker dependence (PMID 27259049).

---

## 4. Genetic / Molecular Information

### Causal gene
- **Gene:** *FLAD1*, flavin adenine dinucleotide synthetase 1.
  - HGNC:24671; Entrez 80308; Ensembl ENSG00000160688.
  - MANE Select: ENST00000292180.8 / **NM_025207.5** / NP_079483.3 (isoform 1, 587 aa). Most papers use NM_025207.4.
  - Location 1q21.3. Aliases PP591 and FAD1.
  - OMIM *610595; UniProt **Q8NFF5** (FAD1_HUMAN) (HGNC REST; UniProt) [DB].
- **Protein:** a bifunctional enzyme (UniProt Q8NFF5) [DB]:
  - **FAD synthase (FMN adenylyltransferase), EC 2.7.7.2:** "FMN + ATP + H(+) = FAD + diphosphate" (Rhea:17237). Needs Mg²⁺ (or Co²⁺).
  - **FAD diphosphatase (FADHy), EC 3.6.1.18:** FAD → FMN + AMP. Needs Co²⁺ and K⁺. NADH pyrophosphatase activity is also recorded.
  - **Regions:** mitochondrial transit peptide 1–17; FAD diphosphatase (molybdopterin-binding/MoaB-Mog fold, Pfam PF00994) 110–354; FAD synthase (PAPS-reductase fold, Pfam PF01507) 355–587; FLAD1_M (PF24102).
  - **Structures:** PDB 8ROM (FADS domain 355–553, 1.69 Å) and 8RON (110–587, 2.60 Å) (Leo et al. 2024, *Structure*, **PMID 38688286**). hFADS2 forms a C2-symmetric dimer. The N-terminal molybdopterin-binding and KH domains together are the minimal unit for FAD hydrolysis, and the C-terminal domain binds FAD tightly and catalyzes its synthesis [IV].
- **Isoforms** (PMIDs 27259049, 16643857, 29316637, 31835305; UniProt) [IV/DB]:
  - **Isoform 1 (FADS1):** mitochondrial matrix, with transit peptide.
  - **Isoform 2 (FADS2, 490 aa):** cytosolic. Olsen found it the most abundant transcript in fibroblasts and blood.
  - **Isoform 6 (FADS6, 320 aa):** contains only the PAPS/FADS domain, starts at Met268, and lacks hydrolase activity. It was found in patients with frameshift variants and is called an "emergency protein": "a shorter isoform (hFADS6) containing the sole FADSy domain is produced representing an emergency protein" (PMID 31835305). Recombinant FADS6 makes FAD in a "strictly Mg2+-dependent manner" and "lacks the ability to hydrolyze FAD" (PMID 29316637).
  - **Subcellular pools:** FAD synthase is also present in the **nucleus**, where isolated rat-liver nuclei synthesize FAD at 18.1 pmol/min/mg (PMID 23946482).

### Pathogenic variants reported in patients

| Variant (NM_025207.4 unless noted) | Protein | Region (exon) | Zygosity / patient(s) | Phenotype / riboflavin (RF) response | PMID |
|---|---|---|---|---|---|
| c.1484_1486delCCT | p.Ser495del (in-frame) | FADS domain | Homozygous: S1a, S1b (consanguineous siblings) | S1a died at 3 days, untreated; S1b onset 3 mo, alive at 22 y, RF-responsive | 27259049 |
| c.568_569dupGC + c.1588C>T | p.Val191Glnfs\*10 + p.Arg530Cys | MPTb (fs) + FADS | Compound het: S2 | Onset 20 y; alive at 44 y; RF-responsive | 27259049 (likely also 28433476) |
| c.836delT + c.1588C>T | p.Phe279Serfs\*45 + p.Arg530Cys | MPTb (fs) + FADS | Compound het: S3 | Onset 44 y; alive at 56 y; RF-responsive | 27259049 |
| c.526_537delinsCA | p.Ala176Glnfs\*8 | MPTb (fs) | Homozygous: S4a, S4b | S4a onset 4 mo, partial response, alive at 8 y; S4b onset 8 mo, died at 16 y, stopped RF because of side effects | 27259049 |
| c.401_404delTTCT | p.Phe134Cysfs\*8 | MPTb (fs) | Homozygous: S5, S7 (two families) | Died at 6 mo and 4 mo, untreated | 27259049 |
| c.324delG + [c.498delC; c.508T>C] | p.Arg109Alafs\*3 + [p.Ser167Profs\*20; p.Phe170Leu] | MPTb (fs) | Compound het: S6 | Onset at birth; died at 9 mo; no RF benefit | 27259049 |
| c.442C>T + c.1588C>T | p.Arg148\* + p.Arg530Cys | Exon 2 + FADS | Compound het (Estonian NBS infant); maternal and paternal inheritance confirmed | Asymptomatic at 18 mo; biochemistry normalized before RF | 31392824 |
| c.745C>T | p.Arg249\* | Exon 2 | Homozygous: 8-year-old boy (Ryder) | Clear biochemical and clinical RF response | 30311138; 31392824 |
| c.745C>T | p.Arg249\* | Exon 2 | Homozygous: Japanese boy | Severe course; "poor responsiveness to riboflavin" | 30982706 |
| c.745C>T | p.Arg249\* | Exon 2 | Homozygous: Korean girl, 28 mo | Facial and bulbar weakness; improved and caught up in growth on RF | 34454814 |
| c.745C>T | p.Arg249\* | Exon 2 | Homozygous fibroblasts (patient identity unclear; possibly a re-studied case) | RF-responsive | 36480241 |
| c.554A>T (printed "c.A554T") | p.Asp185Val | Exon 2 | Homozygous: Iranian 5-year-old boy | Proximal weakness and Gowers sign from age 3 | 37229023 |
| c.1588C>T + c.1589G>C | p.Arg530Cys + p.Arg530Pro | FADS domain | Compound het: Chinese patient | RF-responsive LSM | 38228875 |
| c.1253C>T + c.1624C>T (NM_025207) | p.Ala418Val + p.Arg542\* | Exon 3 (FADS) + exon 6 | Compound het: 2 siblings, non-consanguineous parents | Neonatal adrenal insufficiency; acylcarnitines normalized after 6 months of RF 100 mg/day | 42708366 |
| "Frameshift variants in exon 2" (nomenclature not in abstract) | — | MPTb | 2 Turkish siblings, diagnosed post-mortem | Died at about 6 mo despite partial RF response | 30061063 |
| Not retrieved | — | — | 1 patient (myopathy, scoliosis, cataracts) | — | 30427553 |

**Variant classification and ClinVar [DB].**
- Olsen et al. submitted their nine variants to ClinVar (SCV000266355–SCV000266363).
- A ClinVar query returned 87 FLAD1 records, but the query was not restricted to germline classification. Records I could read include:
  - c.233del p.(Leu78fs), Likely pathogenic, condition OMIM 255100;
  - c.1153C>T p.(Gln385Ter), Likely pathogenic, "FLAD1-related disorders";
  - c.790del p.(Val264fs), Likely pathogenic (from a summary, not verified verbatim).
- UniProt lists **R530C** as an LSMFLAD variant (decreased stability, lower FMN affinity, lower V<sub>max</sub>). This is from a summarized part of the record.
- I could not compile the full ACMG classifications.

**Variant types.**
- Frameshifts in exons 1–2 (MPTb domain) are the most common class.
- Then nonsense (p.Arg148\*, p.Arg249\*, p.Arg542\*), missense (p.Arg530Cys, p.Arg530Pro, p.Asp185Val, p.Ala418Val) and an in-frame deletion (p.Ser495del).
- No structural variants or CNVs specific to *FLAD1* have been reported in patients.

**Allele frequencies [DB/H].**
- In ExAC, c.1588C>T was seen 3 times in 121,410 alleles and c.508T>C 2 times in 121,408. None of the predicted loss-of-function patient variants were present (PMID 27259049).
- **Constraint pattern:** ExAC contained 47 predicted LoF alleles in exons 1–2 (MPTb, 1,117 bp) but only 2 in exons 3–7 (FADS domain, 647 bp), p = 10⁻⁷. So LoF in the FADS domain is strongly depleted, consistent with an essential FADS domain and dispensable upstream exons (PMID 27259049).
- I did not retrieve current gnomAD v4 frequencies or carrier frequencies.

**Origin:** germline, biallelic. No somatic role in this disease. (*FLAD1* amplification and over-expression in cancer, e.g. PMIDs 39890808 and 41162372, is a separate topic.)

**Functional consequences** (loss of function or hypomorphism, no gain of function) [IV]:
- **Patient fibroblasts:** FAD synthesis at 50% (S1a), 38% (S2) and 25% (S4a) of control (PMID 27259049).
- **Recombinant mutants:** p.Arg530Cys V<sub>max</sub> 7.9 and p.Ser495del 10.2, versus wild type 43.3 nmol·min⁻¹·mg⁻¹. p.Ser495del K<sub>m</sub>(FMN) 0.98 versus 0.32 µM. Both mutants were "severely less catalytically active" and more sensitive to proteolysis. Excess FAD restored the stability of p.Ser495del only (PMID 27259049).
- **Ryder 2019 fibroblasts (p.Arg249\* homozygous):** marked reduction in FADS protein, FAD synthesis rate and cellular FAD (PMID 30311138).
- **Muru 2019 fibroblasts (Arg148\*/Arg530Cys):** full-length 50 kDa FADS significantly decreased (p < .001). The 26 kDa FADS band was "equally expressed" in patient and control cells. SCAD protein was also significantly decreased (PMID 31392824).

**Modifier genes:** none identified.
**Epigenetics:** no data for this disease. FADS contributes FAD to nuclear flavoproteins such as LSD1 (PMID 25954742; see also 23946482), which suggests possible but unstudied effects on chromatin.
**Chromosomal abnormalities:** none described. ClinVar includes large 1q21–q25 gains that contain *FLAD1*, but these are not disease-specific.

---

## 5. Environmental Information

- **Toxins and occupational exposures:** none implicated.
- **Diet and lifestyle:** riboflavin status is the plausible modifier (Section 2). Plasma riboflavin was low in late-onset MADD (mostly ETFDH; PMID 34718578). There are no FLAD1-specific dietary data.
- **Drugs (differential, not cause):**
  - Sertraline-associated acquired lipid storage myopathy / MADD with respiratory-chain deficiency is a phenocopy. Titles retrieved: Hedberg-Oldfors 2024, *Acta Neuropathol*, PMID 39586906; Sunebo 2026, *Eur J Neurol*, PMID 41808636.
  - Maternal riboflavin deficiency can mimic MADD on newborn screening. Titles retrieved: Chiong 2007, PMID 17689999; Gramer 2021, PMID 33732619; Hagemeijer 2021, PMID 34485012.
- **Infectious agents:** none causal. Infections such as aspiration pneumonia and severe bilateral pneumonia are complications or decompensation triggers (PMIDs 30982706, 42708366). A 2026 mouse study found that lower FLAD1/FAD **releases** inhibition of the cGAS and RIG-I nucleic-acid sensors, which enhances type I interferon responses and protects against viral infection (Wang et al., *Immunity*, **PMID 42442359**) [MO]. The relevance to patients is unknown.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *FLAD1* variants** (germline, autosomal recessive) **lead to** less functional FAD synthase. This happens through nonsense-mediated decay of long transcripts (only about 50% transcript reduction in S4a, so NMD is partial), protein instability, or lower catalytic efficiency [H/IV; PMID 27259049].
   - **Branch A, frameshift or nonsense in exons 1–2 (MPTb domain):** isoforms 1 and 2 are lost. **Residual activity persists** through alternative transcripts encoding the FADS domain alone (isoform 6 / FADS6, about 26 kDa). Olsen showed that "the FADS domain alone, without the MPTb domain, is able to mediate FADS activity." Muru proposed that "a FADS isoform that lacks exon 2, but has an intact and functional FADS domain" explains survival [IV; PMIDs 27259049, 29316637, 31392824]. The phenotype runs from lethal infantile to riboflavin-responsive, depending on how much of the emergency isoform is made. This last point is an inference.
   - **Branch B, missense or in-frame changes in the FADS domain (p.Arg530Cys, p.Ser495del, p.Ala418Val):** every isoform is affected, but each keeps partial activity. FAD can stabilize some of these proteins ("chaperone-like," shown for p.Ser495del) [IV; PMID 27259049]. This branch is associated with milder, later-onset, riboflavin-responsive disease.
   - **Biallelic truncation of the FADS domain** (for example, homozygous p.Arg542\* in mice) **results in** embryonic lethality [MO; PMID 42708366]. This fits the LoF depletion of the FADS domain seen in ExAC [DB; PMID 27259049].
2. **Reduced FADS activity leads to** a shortage of **FAD in the mitochondrial compartment.** In S4a fibroblasts, mitochondrial FAD was 1,310 versus about 1,900–2,090 pmol/mg in controls, while whole-cell flavins stayed "within the control range." Muscle FAD in S5 was "slightly below the control range (174–471 nmol/L)" at 145 nmol/L [H/IV; PMID 27259049]. Because FADS also delivers FAD directly to apo-flavoproteins (shown with dimethylglycine dehydrogenase and LSD1; PMID 25954742), losing this **FAD-chaperone** function probably adds to the problem. That contribution is inferred.
3. **Mitochondrial FAD shortage leads to** less flavinylation and stability of FAD-dependent mitochondrial flavoproteins. Examples: lower ETFDH and SDHA (complex II flavoprotein) in S4a fibroblasts (PMID 27259049), lower SCAD protein (PMID 31392824), and lower ETFDH protein in the *C. elegans flad-1* knockdown (PMID 34558787) [IV/MO].
4. **Branch 4a, fatty-acid oxidation:** impaired acyl-CoA dehydrogenases and ETF/ETF-QO **result in** a block in mitochondrial **fatty-acid β-oxidation** (GO:0006635) and in branched-chain amino-acid catabolism. Acyl-CoA intermediates accumulate and are exported as **acylcarnitines (C4–C18)** and urinary **ethylmalonic, glutaric, adipic, suberic and sebacic acids**, which is the MADD biochemical phenotype [H; PMIDs 27259049, 31392824].
   **Branch 4b, respiratory chain:** shortage of FAD/FMN-dependent components **results in** **combined respiratory-chain deficiency** (complexes I, II, II+III, IV), faint COX and SDH staining, and higher citrate synthase as a sign of compensatory mitochondrial proliferation [H; PMID 27259049]. Pyruvate dehydrogenase was also low in S4a.
5. **Steps 4a and 4b together lead to** an energy deficit and unused fatty acids in oxidative muscle fibers. These **result in lipid-droplet accumulation** (GO:0005811), i.e. **lipid storage myopathy** [H].
6. **Lipid storage myopathy and the energy failure lead to** the clinical picture: hypotonia, proximal and bulbar/facial weakness, dysphagia, respiratory insufficiency (from respiratory and bulbar muscle involvement, inferred), exercise intolerance, myalgia, and cardiac involvement (cardiomyopathy, tachyarrhythmia) [H]. Persistent lactic acidosis in severe cases reflects respiratory-chain failure (PMID 30982706).
7. **Secondary amplifying loop (cellular evidence):** in c.745C>T fibroblasts, reduced expression of the riboflavin transporter **RFVT2 (*SLC52A2*)** (whose promoter carries an antioxidant response element) **leads to** lower cellular riboflavin and FMN. This comes with abnormal mitochondrial morphology, impaired bioenergetics, more **ROS**, mtDNA oxidative damage, and upregulated PGC-1α and peroxiredoxin III, described as a retrograde response [IV; PMID 36480241]. High-dose riboflavin is proposed to bypass the transport defect.
8. **Branch to the endocrine system (new, 2026):** FADS deficiency **is associated with** **adrenal insufficiency**. In the A418V/R542\* mouse, adrenal FAD fell about 1.7-fold, the adrenal cortex was reduced and disorganized, basal corticosterone and aldosterone were low, and the ACTH response was blunted. These mouse details come from a summary of the full text and need verification. The authors propose that FAD-dependent mitochondrial steroidogenesis (the FDXR → CYP11A1/CYP11B1 electron-transfer chain) and/or adrenal cortical development is limited by FAD supply. This mechanism is **hypothesized, not demonstrated** [H/MO; PMID 42708366].
9. **Therapeutic reversal:** pharmacological riboflavin **leads to** more FMN substrate. That improves flux through hypomorphic FADS, stabilizes mutant protein through FAD binding, and makes up for impaired uptake. The result is biochemical and clinical improvement in a genotype-dependent subset [H/IV; PMIDs 27259049, 36480241, 34558787].

### Mechanism checklist

- **Pathways:** riboflavin metabolism (KEGG hsa00740); biosynthesis of cofactors (hsa01240); mitochondrial fatty-acid β-oxidation; respiratory electron transport.
- **Suggested GO terms (biological process):** FAD biosynthetic process GO:0006747 (UniProt, IDA); riboflavin metabolic process GO:0006771; fatty acid beta-oxidation GO:0006635; respiratory electron transport chain GO:0022904; mitochondrial electron transport, ubiquinol to cytochrome c GO:0006122; response to oxidative stress GO:0006979; steroid biosynthetic process GO:0006694 (for the adrenal branch); protein-FAD linkage GO:0018293.
- **Molecular function:** FMN adenylyltransferase activity GO:0003919; FAD diphosphatase activity GO:0047884; flavin adenine dinucleotide binding GO:0050660.
- **Protein dysfunction:** LoF or hypomorphism through instability (p.Ser495del, p.Arg530Cys), catalytic impairment (lower V<sub>max</sub>, higher K<sub>m</sub>), and truncation. Redox-active cysteines (C303/C312) are needed for catalysis (PMID 25135855). FADS is described as a "redox sensing" enzyme (PMID 27271694). Catalysis follows an ordered bi-bi mechanism: "ATP binds prior to FMN, and pyrophosphate is released before FAD" (PMID 25954742).
- **Metabolic changes:** acylcarnitine accumulation; dicarboxylic, ethylmalonic and glutaric aciduria; lactic acidosis; ketosis; lower mitochondrial FAD and FMN. In the inducible knockout mouse, FAD and ATP fall (PMID 41702188).
- **Immune involvement:** none clinically. The FAD–cGAS/RIG-I link comes from mice (PMID 42442359).
- **Tissue damage:** lipotoxic and bioenergetic myopathy; oxidative stress (ROS, mtDNA damage) shown in fibroblasts (PMID 36480241).
- **Molecular profiling:**
  - **Transcriptomics:** RNA-seq of control fibroblasts and blood defined the isoform repertoire, with isoform 2 dominant and isoform 6 reads present (PMID 27259049). No disease transcriptome in muscle was found.
  - **Proteomics:** mass spectrometry confirmed the 50 kDa and 26 kDa FADS bands (PMID 27259049).
  - **Biomarkers:** **GDF15** was higher in serum and muscle in FLAD1-RRMADD and ETFDH-RRMADD (PMID 38228875).
  - **Metabolomics and lipidomics:** none beyond acylcarnitine and organic-acid profiling.
- **Single-cell, spatial, CRISPR screens:** none for this disease.
- **Suggested CL terms:** skeletal muscle fiber CL:0008002; type I muscle cell CL:0002211; cardiac muscle cell CL:0000746; skin fibroblast CL:0002620 (the diagnostic and model cell); hepatocyte CL:0000182; cortical cell of adrenal gland CL:0002097 (adrenal branch).

---

## 7. Anatomical Structures Affected

### Organ level
- **Primary:** skeletal muscle (UBERON:0001134), including proximal limb and girdle muscles (muscle of pelvic girdle UBERON:0001497), bulbar, facial and tongue muscles (facial muscle UBERON:0001577; tongue UBERON:0001723), and respiratory muscle (diaphragm UBERON:0001103; respiratory involvement is inferred from respiratory insufficiency).
- **Secondary:**
  - heart (UBERON:0000948): cardiomyopathy, arrhythmia;
  - adrenal cortex (UBERON:0001235): adrenal insufficiency in one family;
  - liver (UBERON:0002107): a faint 26 kDa FADS band in S5 liver; hepatomegaly is a general MADD feature but was **not** specifically documented in the retrieved FLAD1 cases;
  - vertebral column (UBERON:0001130): scoliosis, Klippel–Feil;
  - lens (UBERON:0000965): cataract in one case;
  - hip joint (UBERON:0001486): dysplasia in one family.
- **Body systems:** neuromuscular, respiratory, cardiovascular, metabolic, endocrine (rare), skeletal.

### Tissue and cell level
Striated skeletal and cardiac muscle. Cell types are listed in Section 6. Diagnostic tissues are muscle biopsy and skin fibroblasts.

### Subcellular level (GO cellular component)
- mitochondrial matrix GO:0005759 (isoform 1; UniProt IDA);
- mitochondrial inner membrane GO:0005743 (respiratory chain, ETF-QO);
- cytosol GO:0005829 (isoform 2);
- nucleus GO:0005634 (PMID 23946482);
- lipid droplet GO:0005811 (the pathological accumulation);
- electron transfer flavoprotein complex GO:0045251.

### Localization and laterality
Involvement is bilateral and symmetric: proximal-limb-girdle weakness and **bilateral** facial and bulbar weakness (PMID 34454814). Laterality is otherwise not described.

---

## 8. Temporal Development

- **Onset** (PMID 27259049 unless noted) [H]:
  - neonatal: 32 hours, or at birth;
  - infantile: 2–8 months;
  - childhood: age 3 (PMID 37229023);
  - adult: 20 years and 44 years.
  - Asymptomatic infants are found by NBS (PMIDs 31392824, 30982706).
  - Early-onset disease starts acutely or subacutely; late-onset disease is insidious or fluctuating.
- **Progression:** there is no formal staging.
  - Early-onset: rapid progression to respiratory failure and death within months (PMIDs 30061063, 30982706).
  - Late-onset: chronic and fluctuating, stabilized by riboflavin over follow-up of up to 20 years (PMID 28433476).
- **Remission:**
  - Treatment-induced improvement is documented in late-onset and some infantile cases (PMIDs 27259049, 34454814, 30311138).
  - Spontaneous biochemical normalization by 12 months occurred in one NBS-detected infant who was still asymptomatic at 18 months (PMID 31392824).
- **Critical periods:**
  - **The neonatal and early-infantile window.** Early riboflavin "may have attenuated an otherwise severe phenotype" (PMID 30311138, abstract paraphrase). Olsen noted that an untreated sibling's death "stresses the importance of early diagnosis and treatment" (PMID 27259049).
  - **Intercurrent illness** is a period of vulnerability.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007), with biallelic variants in every reported case. Heterozygous parents are asymptomatic (PMIDs 27259049, 31392824).
- **Penetrance and expressivity:** penetrance of biallelic genotypes appears high but is not formally assessed; one NBS-detected compound heterozygote was asymptomatic at 18 months. **Variable expressivity** (HP:0003828) is marked, even within a sibship (S4a alive at 8 y versus S4b died at 16 y; S1a died at 3 d versus S1b alive at 22 y).
- **Anticipation, germline mosaicism:** not reported; not expected for this mechanism.
- **Consanguinity:** present in 6 of 9 Olsen patients (4 of 7 families) (PMID 27259049). The Averina siblings were born to non-consanguineous parents (PMID 42708366).
- **Founder effects and recurrent alleles:**
  - **c.745C>T p.(Arg249\*)** was reported homozygous in patients from Japan (PMID 30982706), Korea (PMID 34454814) and a Canadian centre (Ryder et al., PMID 30311138; ancestry not retrieved).
  - **c.1588C>T p.(Arg530Cys)** was reported in Olsen S2 and S3 (European), an Estonian infant, and a Chinese patient (with p.Arg530Pro; PMID 38228875). Wen et al. emphasize p.Arg530.
  - c.401_404delTTCT recurred in two families (PMID 27259049).
  - No haplotype studies were found, so founder status is unproven.
- **Carrier frequency:** not retrieved.
- **Epidemiology:** ultra-rare, and no prevalence or incidence figure was retrieved.
  - Muru 2019 counted "at least 13 patients" (PMID 31392824). Adding later reports (Yamada 2019, Lee 2021, Vengalil 2022 with 1–2, Hosseini 2023, Wen 2024, Averina 2026 with 2) gives roughly **20–25 individuals** published through 2026. This is my tally; overlap between reports, e.g. the Tolomeo 2022 fibroblasts, is possible.
  - **Relative frequency among MADD:** 1 of 110 late-onset MADD patients at a Chinese referral centre (PMID 34718578). In a Japanese series of 37 MADD patients, 1 had a "riboflavin metabolism disorder" with the gene unspecified (PMID 36406819). In an Indian series of 11 primary lipid storage myopathies, 1–2 had *FLAD1* variants (PMID 35342266).
- **Geography:**
  - Olsen's subjects were from Australia, Finland, Italy, Austria, Turkey and France;
  - later patients were from Turkey, Spain (author affiliation of PMID 30427553, not otherwise verified), Canada, Estonia, Japan, Korea, India, Iran, China and Russia (author affiliations of PMID 42708366; the patients' ancestry was not stated).
- **Sex ratio:** 7 female and 2 male in Olsen (PMID 27259049). Later case reports are mixed. There is no evidence of a sex bias, and numbers are too small to judge.
- **Age distribution:** bimodal, with deaths in infancy and survivors into adulthood (to at least 56 years).

---

## 10. Diagnostics

### Laboratory and biochemical tests
- **Plasma or dried-blood-spot acylcarnitines (tandem MS):**
  - Elevated short-, medium- and long-chain species, e.g. C4, C5, C6, C8, C10, C10:1, C12, C14:1, C16, C18:1 (PMID 27259049).
  - **NBS example** (PMID 31392824) at 72 h, µmol/L (reference): C4 1.33 (<0.87), C5 0.6 (<0.5), C6 0.39 (<0.36), C8 0.43 (<0.33), C10 0.43 (<0.32), C10:1 0.11 (<0.05). The authors noted: "The two highest peaks in the acylcarnitine profile were C8 … and C10 …, which were most suggestive of MCADD, but MADD could not be excluded."
  - Japanese NBS case: elevated C5 and C14:1 with a raised C14:1/C2 ratio (PMID 30982706).
  - Ryder case: C6–C12 elevated as a newborn (per PMID 31392824).
  - Profiles can be normal or intermittent; S4b was "normal or" abnormal on different occasions (PMID 27259049).
- **Urine organic acids:** ethylmalonic, glutaric, 2-OH-glutaric, adipic, suberic and sebacic acids; hexanoylglycine; tiglylglycine (PMIDs 27259049, 31392824).
- **Other tests:** CK (normal to mildly raised), lactate (PMID 30982706), and, in endocrine presentations, cortisol, ACTH and electrolytes (PMID 42708366).
- **Specialized tests:**
  - FAD synthesis rate in fibroblasts (HPLC) and FADS immunoblot (PMIDs 27259049, 30311138, 31392824);
  - flavin (riboflavin/FMN/FAD) levels in cells, mitochondria, muscle and erythrocytes. Erythrocyte FMN was raised in S4a and S4b (PMID 27259049).
- **Biomarker:** serum **GDF15** is elevated (PMID 38228875). It is not specific to FLAD1.

### Muscle biopsy and pathology
- **Lipid storage myopathy:** lipid droplets in fibers on Oil Red O / Sudan staining. The specific stains used were not retrieved.
- **Combined respiratory-chain deficiency** on spectrophotometry: complexes I, II, III and IV reduced, with raised citrate synthase.
- **Histochemistry:** faint COX, absent or faint SDH, and some NADH- and COX-negative fibers (PMID 27259049).
- **Comparison with ETFDH** (PMID 38228875): "fibers with faint COX staining were more common in FLAD1-RRMADD" (search-result abstract), whereas atypical ragged-red fibers were more frequent in ETFDH-RRMADD.

### Imaging, electrophysiology and function
- **Muscle MRI** was used in follow-up (PMID 28433476); specific patterns were not retrieved. HPO lists fatty replacement of skeletal muscle.
- **Spiroergometry** (PMID 28433476).
- **Echocardiography and ECG** for cardiomyopathy and arrhythmia (PMIDs 27259049, 31392824).
- **Nerve conduction** was normal (PMID 27259049); this helps exclude riboflavin-transporter neuronopathy.

### Genetic testing
- **Exome sequencing** has diagnosed most cases:
  - Taylor et al. 2014 (*JAMA*, **PMID 25058219**) used WES in 53 patients with multiple respiratory-chain deficiencies, reaching a 60% diagnostic yield. It flagged *FLAD1* among "potential novel mutations in 4 possible mitochondrial disease genes (VARS2, GARS, FLAD1, and PTCD1)."
  - Exome or panel sequencing was used in PMIDs 31392824, 30982706, 34454814, 37229023 and 42708366.
- **Recommended approach (synthesis):**
  1. Biochemical MADD or lipid storage myopathy prompts a gene panel or exome covering ETFA, ETFB, ETFDH, FLAD1, SLC52A1–3 and SLC25A32. These are the eight genes reviewed by Mereis et al. 2021 (**PMID 33279678**), which reports "∼436 causative mutations" across them.
  2. Hosseini et al. conclude that FLAD1 should be checked in all patients with MADD (PMID 37229023).
  3. *FLAD1* has been absent from some early ETF/ETFDH-focused panels (PMID 31392824), so exome sequencing is advisable when a panel is negative.
- **WGS:** no FLAD1-specific data. It could detect deep-intronic or structural variants, but none have been reported.
- **Not indicated** except to exclude other conditions: CMA, karyotype, FISH, mtDNA testing, repeat-expansion testing. A 1q21 deletion on one allele would be detectable by CMA in theory, but none has been reported.
- **RNA studies:** fibroblast RT-PCR and qRT-PCR for isoform and NMD analysis (PMID 27259049) can support interpretation of exon 1–2 variants.
- **Omics diagnostics:** none established beyond acylcarnitine and organic-acid profiling.

### Clinical criteria and differential diagnosis
There are no standardized diagnostic criteria; diagnosis is biochemical MADD plus biallelic *FLAD1* variants.

| Differential | Distinguishing features | Source |
|---|---|---|
| ETFDH-, ETFA- or ETFB-related MADD (glutaric aciduria type II) | Far more common (106 of 110 late-onset MADD were ETFDH). More atypical ragged-red fibers, fewer faint-COX fibers | 34718578; 38228875 |
| Riboflavin transporter deficiency (SLC52A2/3, Brown–Vialetto–Van Laere) | Progressive sensorineural hearing loss, optic atrophy, motor neuronopathy. These are absent in FLAD1 disease, which has no "progressive neurological signs" | 27259049; 27271694; 22740598 (title) |
| Mitochondrial FAD transporter deficiency (SLC25A32) | Riboflavin-responsive. Systematic review: "FAD transporter deficiency (n = 5, 100%)" effective | 33279678; 42046426 |
| MCAD deficiency | C8 > C10 pattern can mislead on NBS; *ACADM* negative | 31392824 |
| Acquired MADD / LSM (sertraline) | Drug history; respiratory-chain deficiency also present | 39586906; 41808636 (titles) |
| Transient neonatal MADD-like profile from maternal riboflavin deficiency | Maternal vitamin status; resolves | 17689999; 33732619; 34485012 (titles) |
| Other primary lipid storage myopathies (CPT2, ACADVL, PNPLA2, primary carnitine deficiency) | Different acylcarnitine signature; gene testing | 35342266; 42266408 (title) |
| ACAD8 deficiency with secondary riboflavin-homeostasis disturbance | MADD-like profile without FLAD1 or SLC52A variants | 35822092 |
| ACAD9 deficiency, complex I deficiency | Riboflavin-responsive mitochondrial disease | 42046426 |

### Screening
- Expanded NBS by tandem MS **can detect** FLAD1 deficiency. Muru et al.: "FLAD1 genotypes associated with a mild and late‐onset disease can be detected and potentially prevented by early newborn screening" (PMID 31392824).
- NBS also detected the cases in PMID 30982706 and Ryder's patient.
- The NBS phenotype may mimic MCADD or VLCADD.
- No FLAD1-specific carrier screening programmes were found. Cascade testing of siblings is appropriate given the variable expressivity; this is standard AR practice, not specifically sourced.

---

## 11. Outcome / Prognosis

- **Survival:**
  - No survival statistics exist.
  - Olsen cohort (Table 1): 5 of 9 died, at 3 d, 4 mo, 6 mo, 9 mo and 16 y 2 mo. The 4 survivors were 8, 22, 44 and 56 years old (PMID 27259049).
  - Both Yıldız siblings died at about 6 months (PMID 30061063).
  - The Japanese p.Arg249\* patient survived but was bedridden from 4 months (PMID 30982706).
- **Prognostic factors (from case reports only):**
  - *Genotype:* at least one FADS-domain missense or in-frame allele generally means milder, late-onset, riboflavin-responsive disease (PMID 27259049). Biallelic MPTb frameshift or nonsense usually means severe infantile disease. Exceptions: homozygous p.Arg249\* responded in two patients (PMIDs 30311138, 34454814) but not in a third (PMID 30982706). Homozygous p.Asp185Val in exon 2 was described as "more severe and less responsive to riboflavin treatment" (PMID 37229023).
  - *Age at onset:* neonatal or early-infantile onset predicts poor outcome.
  - *Timing of riboflavin:* early treatment may improve outcome (PMID 30311138).
  - *Severe features:* persistent lactic acidosis and bulbar involvement mark severity (PMID 30982706).
- **Prognostic biomarkers:** none validated. GDF15 is a candidate (PMID 38228875).
- **Morbidity and disability:** respiratory failure needing ventilation, feeding difficulty, chronic weakness, scoliosis, cardiac conduction or rhythm disease needing pacemakers, and, rarely, lifelong corticosteroid replacement (PMIDs 27259049, 42708366).
- **Complications:** aspiration pneumonia, hypoxic-ischemic encephalopathy after respiratory arrest (PMID 30982706), sudden cardiac arrest (PMID 27259049), and adrenal crisis risk (PMID 42708366).
- **Recovery potential:**
  - Good in riboflavin-responsive late-onset disease, with long-term benefit over 20 years of follow-up (PMID 28433476).
  - Catch-up growth and symptom improvement in a riboflavin-treated infant (PMID 34454814).
  - Poor in non-responsive infantile disease.
- **Quality-of-life measures:** none published.

---

## 12. Treatment

### Pharmacotherapy

| Intervention | NCIT | Rationale / mechanism | Evidence and outcomes |
|---|---|---|---|
| **Riboflavin** (vitamin B2), high-dose oral | NCIT:C808 (CHEBI:17015) | Raises FMN substrate for residual or emergency FADS isoforms; FAD stabilizes some mutant FADS (chaperone effect); may overcome low RFVT2 | Olsen: responsive in 3 of 5 treated, partial in 1, none in 1; benefits included "improvement of cardiac and muscular functions, some decreases in acylcarnitine species, and normalization of urine organic acids" (PMID 27259049). Long-term benefit over 20 y in an adult (PMID 28433476). Response in homozygous p.Arg249\* (PMIDs 30311138, 34454814); poor response in another (PMID 30982706). **Dose:** 100 mg/day (PMIDs 31392824, 42708366); other reports' doses not retrieved. Systematic review: FAD synthase deficiency is in the **"uncertain"** effectiveness category (definition of effective: >75% of patients responding); adverse effects "infrequent and mild" (Jaeger 2026, **PMID 42046426**). Olsen: "all FLAD1-defective individuals should initially be treated with riboflavin no matter their type of mutation." |
| **L-carnitine** (levocarnitine) | NCIT:C26657 (CHEBI:16347) | Supports carnitine pool and acylcarnitine export | Used with riboflavin (PMID 30982706); efficacy not separately assessed |
| **Coenzyme Q10** (ubidecarenone) | NCIT:C916 (CHEBI:46245) | ETF-QO / respiratory-chain support | Used in a MADD-like (non-FLAD1) case (PMID 35822092); no FLAD1-specific data |
| **D,L-3-hydroxybutyrate** | (CHEBI:20067) | Alternative energy substrate in MADD | Used in severe MADD (van Rijt 2020, PMID 31904027, title only) and in the case of PMID 35822092; no FLAD1-specific data |
| **Hydrocortisone and fludrocortisone** | NCIT:C555; NCIT:C71629 (CHEBI:17650; CHEBI:50885) | Glucocorticoid and mineralocorticoid replacement for adrenal insufficiency | Used in the Averina siblings; ACTH stayed elevated (PMID 42708366) |

- **Pharmacogenomics:** none described. Note the sertraline-induced MADD phenocopy (Section 5). Whether FLAD1 heterozygotes or patients are more susceptible is unstudied.
- **Advanced therapies:** gene therapy, cell therapy, RNA-based therapy (ASOs, siRNA, mRNA) and targeted therapy are **none reported**. Two hypotheses follow from the isoform biology, and both are untested: promoting expression of the FADS6 emergency isoform, and splice-modulation for exon 1–2 variants.
- **Clinical trials:** a ClinicalTrials.gov API search for "FLAD1" returned **zero studies**. The authors of the riboflavin systematic review call for trials with defined outcome criteria for the "uncertain" conditions, which include FAD synthase deficiency (PMID 42046426).

### Supportive and interventional care
- Respiratory support: mechanical ventilation (NCIT:C70909).
- Nutritional support: gastrostomy (NCIT:C52006) for dysphagia.
- Cardiac pacemaker (NCIT:C94198): needed in 2 of 9 Olsen patients.
- Physical therapy (NCIT:C15302).
- Orthopedic management of scoliosis.
- Dietary measures (NCIT:C15447, Dietary Intervention): avoid prolonged fasting, and keep an acute-illness plan (PMID 31392824). I found no FLAD1-specific diet studies.

### Treatment strategy (synthesis from the retrieved literature)
1. Start riboflavin empirically as soon as biochemical MADD is suspected, including after a positive newborn screen, before molecular confirmation (PMIDs 27259049, 30311138).
2. Add carnitine as needed.
3. Monitor acylcarnitines, organic acids, CK, cardiac function and respiratory function.
4. Screen for adrenal insufficiency in neonates or in patients with suggestive electrolytes. This is a newly reported association (PMID 42708366), and routine screening is not yet established practice.
5. There are no formal guidelines.

---

## 13. Prevention

- **Primary prevention:** no vaccines and no avoidable environmental cause. Genetic counseling (NCIT:C15240) for at-risk couples covers the 25% recurrence risk for AR inheritance. Carrier testing of relatives, prenatal diagnosis and preimplantation genetic testing are possible once familial variants are known. These are standard AR practice; I found no FLAD1-specific guideline.
- **Secondary prevention:**
  - Expanded **newborn screening** (NCIT:C81178) by tandem MS (NCIT:C18142) can identify asymptomatic infants (PMIDs 31392824, 30982706) and so allow early riboflavin.
  - Recently proposed **DNA-first NBS** frameworks consider treatability as an inclusion criterion (Veldman 2024, PMID 39846587; Sörensen 2025, PMID 40981303; titles only, so FLAD1 inclusion was not verified).
  - Testing siblings of probands is warranted because penetrance and expressivity vary.
- **Tertiary prevention:**
  - Lifelong riboflavin.
  - Avoid catabolic stress and keep an emergency plan (PMID 31392824).
  - Cardiac surveillance for arrhythmia (pacemakers in PMID 27259049).
  - Respiratory surveillance and swallowing assessment to prevent aspiration (PMID 30982706).
  - Endocrine evaluation for adrenal insufficiency (PMID 42708366).
- **Prophylaxis:** riboflavin supplementation for asymptomatic genotype-positive infants has been used (100 mg/day from 15 months in PMID 31392824), but its preventive efficacy is unproven.
- **Public health:** not applicable beyond NBS policy.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none found. An OMIA search did not filter properly, and I did not see a *FLAD1* entry in the portion read, so I cannot confirm absence. Canine MCAD deficiency (OMIA:002585-9615, *ACADM*) is the nearest documented veterinary fatty-acid oxidation disorder.
- **Orthologs** (Alliance of Genome Resources; NCBI Gene) [DB]:

| Species (NCBI Taxon) | Gene | ID |
|---|---|---|
| Human (9606) | *FLAD1* | NCBI Gene 80308; HGNC:24671 |
| Mouse (10090) | *Flad1* (chr 3) | NCBI Gene 319945; MGI:2443030 |
| Rat (10116) | *Flad1* | NCBI Gene 751787; RGD:1593292 |
| Zebrafish (7955) | *flad1* | NCBI Gene 445492; ZFIN:ZDB-GENE-040822-44 |
| Dog (9615) | *FLAD1* | NCBI Gene 490438 |
| Cattle (9913) | *FLAD1* | NCBI Gene 506682 |
| Pig (9823) | *FLAD1* | NCBI Gene 100153896 |
| Chicken (9031) | *FLAD1* (interim) | NCBI Gene 100857898 |
| *Xenopus tropicalis* | *flad1* | Xenbase:XB-GENE-5915965 |
| *Drosophila melanogaster* | *Flad2* (best match); *Flad1* (moderate) | FBgn0032522; FBgn0030431 (NCBI 32240) |
| *C. elegans* | *flad-1* | WBGene00011271 (NCBI 3565030) |
| *S. cerevisiae* | *FAD1* | SGD:S000002203 |

- **Comparative biology:**
  - FAD synthesis from FMN is conserved from yeast (Fad1p) to humans. Yeast Fad1p localizes to mitochondria and cytosol as "echoforms" generated at the post-transcriptional level (PMID 34575116).
  - Human FADS was the first FADS cloned from an organism higher than yeast (Brizio 2006, **PMID 16643857**): "Both isoforms possessed FADS activity and had a strict requirement for MgCl(2)."
  - Bacterial FAD synthetases are bifunctional riboflavin kinase/FMNAT enzymes, which differ from the human architecture (e.g. *S. aureus*, PMID 42822689, title only).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Type | Key phenotypes | Recapitulation and limitations | PMID |
|---|---|---|---|---|
| **Inducible *Flad1* knockout mouse** (tamoxifen-inducible, adult deletion) | Mammalian, conditional KO | "inducible Flad1 depletion in adult mice results in gradual lethality within approximately one month"; marked weight loss, severe spinal curvature, muscle dysfunction; lower FAD and ATP | Reproduces the myopathy, scoliosis-like spinal curvature and energy

My report was cut off partway through Section 15 (Model Organisms), and I won't regenerate the rest of it.

**What you already have:** Sections 1–14 in full, and the start of Section 15 (the first row of the model table, the inducible *Flad1* knockout mouse, PMID 41702188).

**What's missing:**
- the rest of the Section 15 model table;
- the model limitations and research-applications notes for Section 15;
- the closing list of key references.

**Where the missing material comes from.** All of it is in sources already cited above:
- the compound-heterozygous A418V/R542\* knock-in mouse (PMID 42708366);
- the *C. elegans flad-1* knockdown, which riboflavin rescued (PMID 34558787);
- the yeast *FAD1* work (PMID 34575116);
- patient fibroblast studies (PMIDs 27259049, 30311138, 31392824, 36480241);
- recombinant protein work (PMIDs 27259049, 29316637, 31835305, 16643857);
- the IMPC status for *Flad1* (MGI:2443030): ES cells produced, no phenotyping data;
- the *Flad1*-ablation innate-immunity mouse study

The report was cut off mid-table in Section 15. Here is the remainder, completing the model organism section and the closing notes.

## 15. Model Organisms (continued)

| Model | Type | Key phenotypes | Recapitulation / limitations | PMID |
|---|---|---|---|---|
| **Inducible *Flad1* knockout mouse** (tamoxifen-inducible, adult deletion) | Mammalian conditional KO | Gradual lethality within ~1 month of induction; marked weight loss; severe spinal curvature; muscle dysfunction; reduced FAD and ATP | Captures myopathy, spinal deformity and the bioenergetic deficit; adult-onset ablation does not model developmental or neonatal disease, and no patient variant is modelled | 41702188 |
| **Knock-in mouse carrying the patient alleles A418V and R542\*** | Mammalian humanized knock-in (CRISPR/Cas9, backcrossed to C57BL/6J) | Homozygous A418V viable with minimal difference from WT; homozygous R542\* lethal (blastocysts viable, later embryos resorbed); compound heterozygous A418V/R542\* "recapitulated the physiological, biochemical, and endocrine manifestations" of the patients — lower body weight and grip strength, raised acylcarnitines, reduced adrenal FAD, disorganized adrenal cortex, low basal corticosterone and aldosterone, blunted ACTH response | The only genotype-matched model; demonstrates allele-specific severity and the adrenal phenotype. Limitations: no scoliosis; riboflavin response was not tested; most mouse details came from a summarized portion of the full text and need verification against the PDF | 42708366 |
| **FLAD1-ablated mice (innate immunity study)** | Mammalian, ablation strategy not stated in the abstract | Exacerbated autoinflammation and cellular senescence; enhanced type I interferon signalling after viral infection; protection from viral infection | Not a disease model; it probes FAD as an endogenous inhibitor of cGAS and RIG-I. Relevance to patients unknown | 42442359 |
| ***C. elegans flad-1* RNAi** (strain hypersensitive to neuronal RNAi) | Invertebrate knockdown | Reduced total flavins; reduced FAD-dependent ETFDH protein with increased ETFDH mRNA; secondary down-regulation of the riboflavin transporter *rft-1*; impaired fertility and locomotion via altered cholinergic transmission (aldicarb hypersensitivity). Riboflavin restored flavin content, raised *rft-1* transcript and abolished the locomotion defect | Reproduces the flavin deficit, the secondary transporter down-regulation and riboflavin responsiveness. Proposed as "a low-cost model for studying riboflavin therapy." Limitations: no lipid storage myopathy, no mammalian muscle or cardiac phenotype, and the cholinergic defect has no clear human counterpart | 34558787 |
| ***S. cerevisiae* FAD1** | Yeast | Fad1p present in mitochondria; recombinant Fad1p can be targeted to mitochondria or cytosol; at least two transcripts with different 3′UTRs (128 bp and 759 bp) proposed to generate compartment-specific "echoforms" | Used to study isoform targeting, which is the central puzzle of FLAD1 genotype–phenotype correlation; not a disease model | 34575116 |
| **Patient dermal fibroblasts** | Primary human cells (in vitro) | Reduced FAD synthesis (25–50% of control), reduced FADS protein, reduced mitochondrial FAD/FMN, reduced ETFDH/SDHA/SCAD; in c.745C>T cells, reduced RFVT2, abnormal mitochondrial morphology, impaired bioenergetics, increased ROS, mtDNA oxidative damage, raised PGC-1α and peroxiredoxin III | The workhorse system for functional validation and for testing riboflavin in vitro. Limitation: fibroblasts are not the affected tissue, and whole-cell flavins can be normal while mitochondrial pools are reduced | 27259049; 30311138; 31392824; 36480241 |
| ***E. coli* recombinant FADS** | Bacterial expression (in vitro) | Mutant proteins p.Ser495del and p.Arg530Cys: reduced V<sub>max</sub> (10.2 and 7.9 vs 43.3 nmol·min⁻¹·mg⁻¹), raised K<sub>m</sub>(FMN) for Ser495del (0.98 vs 0.32 µM), increased proteolytic sensitivity; excess FAD rescued Ser495del stability only. Recombinant FADS6 (320 aa) makes FAD (k<sub>cat</sub> ≈ 2.8 min⁻¹) Mg²⁺-dependently and cannot hydrolyse FAD | Directly supports the chaperone-like and substrate-sensitivity mechanisms underlying riboflavin responsiveness. Limitation: no cellular or tissue context | 27259049; 29316637; 31835305; 16643857 |
| **Riboflavin-deficiency / induced models** | Cell and animal | Reviewed as tools for studying flavoproteome alterations and riboflavin therapy | A pharmacological phenocopy rather than a genetic model | 32722651; 33751442 |

**Model availability.** IMPC has **no phenotyping data** for *Flad1*: a direct query of the IMPC genotype–phenotype endpoint returned zero records, `embryo_data_available` and `phenotyping_data_available` are both `false`, and the gene sits at "Selected for production" with ES cells produced (MGI:2443030). So there is no IMPC viability or lethality call; the lethality evidence comes from the Averina knock-in and the inducible knockout instead. Repository identifiers for the published mouse lines were not retrieved; MGI, RGD, ZFIN, WormBase and SGD hold the ortholog records listed in Section 14.

**Research applications supported by existing models:** allele-specific severity and embryonic essentiality (knock-in mouse); adult-onset bioenergetic and muscle failure (inducible knockout); riboflavin pharmacology and dose-finding (*C. elegans*, fibroblasts, recombinant protein); isoform targeting and the emergency-isoform hypothesis (yeast, *E. coli*, fibroblast RNA-seq/proteomics); the adrenal branch (knock-in mouse only).

**Gaps in the model repertoire:** no model reproduces the lipid storage myopathy histology itself; no zebrafish or iPSC/myotube model of *FLAD1* was found (a related zebrafish study of *etfa* haploinsufficiency causing hepatic steatosis exists, PMID 34141984, title only); and no model has been used to test riboflavin against a hard clinical endpoint.

---

## Summary of evidence quality and gaps

**Strongest evidence.** The gene–disease relationship rests on nine patients from seven families with biochemical, enzymatic, proteomic and recombinant-protein support (PMID 27259049), corroborated by at least a dozen later independent patients. The isoform-based explanation for survivable biallelic frameshifts is supported by RNA-seq, mass spectrometry and recombinant FADS6 work.

**Weakest areas, where this entry should carry explicit caveats.**
1. **Epidemiology** — no prevalence or incidence estimate exists; my tally of ~20–25 published patients is an estimate, not a published figure.
2. **Riboflavin efficacy** — graded "uncertain" in the 2026 systematic review (PMID 42046426); doses are reported in only two papers (100 mg/day); no trials exist.
3. **Genotype–phenotype rules** — the "FADS-domain missense = mild/responsive" rule has clear exceptions (three patients homozygous for the same p.Arg249\* allele had divergent responses).
4. **HPO annotation error** — the OMIM:255100 annotation cites PMID 24311462, a *BMP4*/Frías syndrome paper, for several terms; this should not be propagated.
5. **Unretrieved primary sources** — García-Villoria 2018 (PMID 30427553, cataract phenotype), Ryder 2019 (PMID 30311138) and Wen 2024 (PMID 38228875) were available only as abstracts, so their variant nomenclature and frequency tables are incomplete here.
6. **Unretrieved identifiers** — ICD-10 and the Orphanet disease ORPHA code; current gnomAD frequencies; full ClinVar classification set.

**Sources:**
- [Olsen et al. 2016, Am J Hum Genet (PMC4908180)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908180) — PMID 27259049
- [Muru et al. 2019, Mol Genet Genomic Med](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6732309/) — PMID 31392824
- [Averina et al. 2026, JCI Insight](https://insight.jci.org/articles/view/198799) — PMID 42708366
- [MedGen 934789](https://www.ncbi.nlm.nih.gov/medgen/934789)
- [KEGG H02527](https://www.kegg.jp/entry/H02527)
- [UniProt Q8NFF5](https://rest.uniprot.org/uniprotkb/Q8NFF5.txt)
- [HGNC FLAD1](https://rest.genenames.org/fetch/symbol/FLAD1)
- [MONDO:0009703 via OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009703)
- [HPO annotations for OMIM:255100](https://ontology.jax.org/api/network/annotation/OMIM:255100)
- [Alliance of Genome Resources orthologs, HGNC:24671](https://www.alliancegenome.org/api/gene/HGNC:24671/orthologs)
- [IMPC Flad1 gene record](https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Flad1&wt=json)
- [Wen et al. 2024, J Hum Genet](https://www.nature.com/articles/s10038-023-01216-3) — PMID 38228875 (abstract only; full text paywalled)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 10 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 45 |
| On topic | 29 |
| Off topic | 2 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:31392824`: "shortened breastfeeding intervals and acute-illness contingency planning"
  - closest text in source: "Short feeding intervals and contingency planning for management in the setting of acute illness as would be done for MCADD and MADD was recommended, but no carnitine or riboflavin trial treatment were initiated"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38688286` (1 mention) - Structural insights into the bifunctional enzyme human FAD synthase.
  - shared terms: fad
- `PMID:39846587` (1 mention) - Newborn Screening by DNA-First: Systematic Evaluation of the Eligibility of Inherited Metabolic Disorders Based on Treatability.
  - shared terms: gene

Weighed against this report's own most characteristic terms: `flad1`, `riboflavin`, `patient`, `disease`, `fad`, `olsen`, `variant`, `madd`, `fads`, `respiratory`, `muscle`, `lipid`, `myopathy`, `deficiency`, `gene`, `phenotype`, `fibroblast`, `found`, `adrenal`, `mitochondrial`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 106 |
| Resolved | 99 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 7 |
| Terms whose name was checked | 50 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 31 |
| Terms whose name is worth a second look | 9 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001290` (1 mention) - the report calls it "Sign"; HP calls it **Generalized hypotonia**
- `HP:0003701` (1 mention) - the report calls it "Sign"; HP calls it **Proximal muscle weakness**
- `HP:0003546` (1 mention) - the report calls it "Symptom"; HP calls it **Exercise intolerance**
- `HP:0003326` (1 mention) - the report calls it "Symptom"; HP calls it **Myalgia**
- `HP:0001283` (1 mention) - the report calls it "Sign"; HP calls it **Bulbar palsy**
- `HP:0030319` (1 mention) - the report calls it "Sign"; HP calls it **Weakness of facial musculature**
- `HP:0001260` (1 mention) - the report calls it "Symptom"; HP calls it **Dysarthria**
- `HP:0002093` (1 mention) - the report calls it "Sign"; HP calls it **Respiratory insufficiency**
- `HP:0011951` (1 mention) - the report calls it "Complication"; HP calls it **Aspiration pneumonia**
- `HP:0001638` (1 mention) - the report calls it "Sign"; HP calls it **Cardiomyopathy**
- `HP:0004755` (1 mention) - the report calls it "Sign"; HP calls it **Supraventricular tachycardia**
- `HP:0002650` (1 mention) - the report calls it "Sign"; HP calls it **Scoliosis**
- `HP:0000518` (1 mention) - the report calls it "Sign"; HP calls it **Cataract**
- `HP:0001385` (1 mention) - the report calls it "Physical"; HP calls it **Hip dysplasia**
- `HP:0003128` (1 mention) - the report calls it "Lab"; HP calls it **Lactic acidosis**
- `HP:0001946` (1 mention) - the report calls it "Lab"; HP calls it **Ketosis**
- `HP:0045045` (1 mention) - the report calls it "Lab"; HP calls it **Elevated circulating fatty acylcarnitine concentration**
- `HP:0003219` (1 mention) - the report calls it "Lab"; HP calls it **Ethylmalonic aciduria**
- `HP:0003150` (1 mention) - the report calls it "Lab"; HP calls it **Glutaric aciduria**
- `HP:0003215` (1 mention) - the report calls it "Lab"; HP calls it **Elevated urinary dicarboxylic acid level**
- `HP:0001992` (1 mention) - the report calls it "Lab"; HP calls it **Organic aciduria**
- `HP:0003236` (1 mention) - the report calls it "Lab"; HP calls it **Elevated circulating creatine kinase activity**
- `HP:0003688` (1 mention) - the report calls it "Pathology"; HP calls it **Cytochrome C oxidase-negative muscle fibers**
- `HP:0012548` (1 mention) - the report calls it "Imaging / pathology"; HP calls it **Fatty replacement of skeletal muscle**
- `HP:0001522` (1 mention) - the report calls it "Outcome"; HP calls it **Death in infancy**
- `GO:0006747` (1 mention) - the report calls it "UniProt, IDA"; GO calls it **FAD biosynthetic process**
- `GO:0006694` (1 mention) - the report calls it "for the adrenal branch"; GO calls it **steroid biosynthetic process**
- `GO:0005759` (1 mention) - the report calls it "isoform 1; UniProt IDA"; GO calls it **mitochondrial matrix**
- `GO:0005743` (1 mention) - the report calls it "respiratory chain, ETF-QO"; GO calls it **mitochondrial inner membrane**
- `GO:0005829` (1 mention) - the report calls it "isoform 2"; GO calls it **cytosol**
- `GO:0005634` (1 mention) - the report calls it "PMID 23946482"; GO calls it **nucleus**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003391` (1 mention) - the report calls it "Sign"; HP calls it **Gowers sign**, and lists "Gower sign" among its other names
- `HP:0003593` (1 mention) - the report calls it "Onset"; HP calls it **Infantile onset**
- `GO:0006635` (2 mentions) - the report calls it "fatty-acid β-oxidation"; GO calls it **fatty acid beta-oxidation**
- `GO:0005811` (2 mentions) - the report calls it "result in lipid-droplet accumulation"; GO calls it **lipid droplet**
- `CL:0002097` (1 mention) - the report calls it "adrenal branch"; CL calls it **cortical cell of adrenal gland**, and lists "adrenal cortex cell" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "Primary:** skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names
- `NCIT:C70909` (1 mention) - the report calls it "Respiratory support: mechanical ventilation"; NCIT calls it **Mechanical Ventilation**
- `NCIT:C52006` (1 mention) - the report calls it "Nutritional support: gastrostomy"; NCIT calls it **Gastrostomy**
- `NCIT:C81178` (1 mention) - the report calls it "newborn screening", "Expanded **newborn screening"; NCIT calls it **Newborn Screening**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `NCIT:C81178` - called "newborn screening", "Expanded **newborn screening"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `Rhea`, `OMIA`, `MGI`, `RGD`, `SGD`.