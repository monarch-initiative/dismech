---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T06:37:19.573763'
end_time: '2026-12-04T06:41:08.897304'
duration_seconds: 229.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TNNC2-Related Congenital Myopathy
  mondo_id: MONDO:0859335
  category: Mendelian
  causal_genes: TNNC2
  omim_id: OMIM:620161
  synonyms: CMYO15; TNNC2-related myopathy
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
  web_search_requests: 8
  num_turns: 14
  total_cost_usd: 0.8091755249999999
  session_id: c47613ab-4ff0-4cbe-9cab-689a371b31c5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 20
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  quotes_checked: 3
  quotes_valid: 0
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:40560134
  - PMID:33755597
  - PMID:20925115
  relevance_assessed: 9
  on_topic: 5
  unresolved_references:
  - DOI:10.1177/22143602251341413
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 32
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 20
  labels_matching: 0
  labels_mismatched: 19
  mislabelled_terms:
  - term_id: MONDO:0859335
    reported_labels:
    - cross-referenced in MedGen
    ontology_label: congenital myopathy 15
  - term_id: HP:0001561
    reported_labels:
    - Core feature (PMID 33755597); exact n not retrievable
    ontology_label: Polyhydramnios
  - term_id: HP:0001558
    reported_labels:
    - MedGen/OMIM
    ontology_label: Decreased fetal movement
  - term_id: HP:0001252
    reported_labels:
    - Core (MedGen; F1:P1 at 6 weeks)
    ontology_label: Hypotonia
  - term_id: HP:0002093
    reported_labels:
    - Core; some needed ventilation (DO/MedGen)
    ontology_label: Respiratory insufficiency
  - term_id: HP:0030244
    reported_labels:
    - verify
    ontology_label: Maternal fever in pregnancy
  - term_id: HP:0011968
    reported_labels:
    - MedGen/OMIM
    ontology_label: Feeding difficulties
  - term_id: HP:0030319
    reported_labels:
    - F2:P1 (Fig 2D)
    ontology_label: Weakness of facial musculature
  - term_id: HP:0000597
    reported_labels:
    - verify
    ontology_label: Ophthalmoparesis
  - term_id: HP:0001382
    reported_labels:
    - MedGen/OMIM
    ontology_label: Joint hypermobility
  - term_id: HP:0002515
    reported_labels:
    - MedGen/OMIM
    ontology_label: Waddling gait
  - term_id: HP:0001270
    reported_labels:
    - MedGen/OMIM
    ontology_label: Motor delay
  - term_id: HP:0001605
    reported_labels:
    - MedGen/OMIM
    ontology_label: Vocal cord paralysis
  - term_id: HP:0005180
    reported_labels:
    - MedGen/OMIM (single patient; relevance uncertain)
    ontology_label: Tricuspid regurgitation
  - term_id: HP:0000938
    reported_labels:
    - MedGen/OMIM
    ontology_label: Osteopenia
  - term_id: HP:0003557
    reported_labels:
    - 2/2 biopsied
    ontology_label: Increased variability in muscle fiber diameter
  - term_id: CL:0000190
    reported_labels:
    - primary
    ontology_label: fast muscle cell
  - term_id: CL:0000189
    reported_labels:
    - secondary hypertrophy
    ontology_label: slow muscle cell
  - term_id: UBERON:0001103
    reported_labels:
    - Respiratory muscles, including the diaphragm
    ontology_label: diaphragm
  labels_variant: 1
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TNNC2-Related Congenital Myopathy
- **MONDO ID:** MONDO:0859335 (if available)
- **Causal gene(s):** TNNC2
- **OMIM:** OMIM:620161
- **Synonyms:** CMYO15; TNNC2-related myopathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TNNC2-Related Congenital Myopathy** covering all of the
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

Quick update: I've pulled the main 2021 paper on TNNC2 (PMID 33755597). Next I'm looking for later case reports, animal models, therapy data and database identifiers.

**TNNC2-Related Congenital Myopathy (CMYO15; OMIM:620161; MONDO:0859335): Research Report**

**How to read this report:** This entry covers congenital myopathy 15, caused by variants in **TNNC2**. TNNC2 encodes fast skeletal troponin C (fsTnC) and sits at 20q13.12 (NCBI Gene 7125; HGNC:11944). Only two primary human reports exist:
- The defining 2021 study of two dominant families: van de Locht et al., *J Clin Invest* 2021;131(9):e145700, **PMID 33755597**, DOI 10.1172/JCI145700.
- A 2025 report of one recessive loss-of-function family: Maino et al., *J Neuromuscul Dis* 2025, PMID 40560134. This PMID is as given on the Institut de Myologie page and was not opened on PubMed.

Several limits apply to everything below:
- **OMIM, MDPI and SAGE pages returned HTTP 403.** OMIM content here comes through NCBI MedGen.
- **Per-patient tables of the 2021 paper did not render.** Frequencies are therefore given as counts out of the 4 published dominant patients where known.
- **Most quotes are short fragments.** The source pages limited verbatim quoting.
- **Ontology IDs marked "(verify)" were not retrieved in this session.** They are suggestions from standard ontologies and must be checked before entry.

---

## 1. Disease Information

**Overview.** CMYO15 is a skeletal-muscle disorder that starts at or soon after birth. It is caused by pathogenic variants in TNNC2, which had not been linked to any muscle disease before 2021 ([PMC8087209](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087209/); PMID 33755597). In the authors' words, "Patients present with a distinct, dominantly inherited congenital muscle disease."

The OMIM-derived definition shown in MedGen reads: "Affected infants are hypotonic and have severe respiratory insufficiency and feeding problems … there is gradual improvement of the severe muscle weakness with time" ([MedGen C5774273](https://www.ncbi.nlm.nih.gov/medgen/C5774273)).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | 620161 |
| OMIM (gene) | *191039 TNNC2 ([OMIM](https://omim.org/entry/191039)) |
| MONDO | MONDO:0859335 (cross-referenced in MedGen) |
| MedGen | C5774273 (UID 1824046) |
| Disease Ontology | DOID:0081347 ([DO](https://disease-ontology.org/term/DOID:0081347/owl); [MGI](https://www.informatics.jax.org/disease/OMIM:620161)) |
| KEGG Disease | H01810, the congenital myopathy group ([KEGG](https://www.kegg.jp/entry/H01810)) |
| Orphanet | No disease-specific ORPHA code found. Falls under the general "congenital myopathy" grouping. |
| ICD-10 / ICD-11 / MeSH | No specific code. Use the congenital myopathy parent codes (G71.2 in ICD-10, "Congenital myopathies") (verify). |

**Synonyms:** congenital myopathy 15; CMYO15; MYONRI ("Myopathy, congenital, with neonatal respiratory insufficiency") (MedGen; [GeneCards](https://www.genecards.org/card/TNNC2)); TNNC2-related myopathy.

**Evidence source:** All information comes from individual patient case reports, aggregated into disease-level resources (OMIM, MedGen, PanelApp). There are no EHR or registry data.

## 2. Etiology

**Causal factors:** Germline TNNC2 variants.

- **Dominant form (OMIM 620161):** heterozygous missense variants.
  - p.Asp34Tyr, inherited and segregating in a three-generation family.
  - p.Met79Ile, de novo.
  - Both reduce the Ca²⁺ sensitivity of force in fast-twitch fibers (PMID 33755597).
- **Recessive form (2025):** a homozygous splice variant with absent protein, in a sibling pair. Myologie's summary calls it "the first case ever described of autosomal recessive inheritance for the TNNC2 gene" ([Institut Myologie, Sept 2025](https://www.institut-myologie.org/en/research/a-broad-genotype-range-for-the-tnnc2-gene/); PMID 40560134).

**Genetic risk factors:** Only the causal variants above. No susceptibility loci, GWAS signals or modifier genes have been reported. Exome sequencing found no pathogenic variants in other neuromuscular genes in either 2021 family (PMID 33755597).

**Environmental risk factors:** None known.

**Protective factors:** None known, genetic or environmental.

**Gene–environment interactions:** None reported.

## 3. Phenotypes

The core phenotype, verbatim from PMID 33755597: "polyhydramnios during gestation, weakness, and severe respiratory muscle involvement in the immediate postnatal period followed by clinical improvement over time with nonobligatory external ophthalmoparesis."

The authors note that improvement over time is atypical for congenital myopathies. The OMIM clinical synopsis, as listed in MedGen, adds the features marked "MedGen/OMIM" below.

| Phenotype | Type | Onset / course | Frequency (n=4 dominant cases) | HPO (verify) |
|---|---|---|---|---|
| Polyhydramnios | Prenatal sign | Gestation | Core feature (PMID 33755597); exact n not retrievable | HP:0001561 |
| Decreased fetal movement | Prenatal sign | Gestation | MedGen/OMIM | HP:0001558 |
| Neonatal hypotonia | Sign | Neonatal; improves | Core (MedGen; F1:P1 at 6 weeks) | HP:0001252 |
| Muscle weakness (generalized; lower limb noted) | Sign | Congenital; improves | 4/4 | HP:0001324 |
| Respiratory insufficiency, neonatal, severe | Sign | Neonatal; improves | Core; some needed ventilation (DO/MedGen) | HP:0002093 |
| Reduced forced vital capacity | Functional test | Persists | MedGen/OMIM | HP:0030244 (verify) |
| Feeding difficulties, sometimes needing tube feeding | Symptom | Neonatal | MedGen/OMIM | HP:0011968 |
| Facial muscle weakness | Sign | Infancy | F2:P1 (Fig 2D) | HP:0030319 |
| External ophthalmoparesis | Sign | Variable ("nonobligatory") | Subset | HP:0000597 (verify) |
| Retrognathia | Physical | Childhood/adult | F2:P1 | HP:0000278 |
| Contractures of long finger flexors / camptodactyly | Physical | Adult (F1:P1 at 26 y) | ≥1/4 | HP:0012385 |
| Jaw contractures | Physical | — | Reported in a model-generated summary of the paper; not confirmed against source text | — |
| Joint hypermobility | Sign | — | MedGen/OMIM | HP:0001382 |
| Waddling gait | Sign | Childhood | MedGen/OMIM | HP:0002515 |
| Motor delay | Sign | Infancy | MedGen/OMIM | HP:0001270 |
| Vocal cord paralysis | Sign | — | MedGen/OMIM | HP:0001605 |
| Tricuspid regurgitation | Sign | — | MedGen/OMIM (single patient; relevance uncertain) | HP:0005180 |
| Osteopenia | Lab/imaging | — | MedGen/OMIM | HP:0000938 |
| Fatty replacement of skeletal muscle (MRI) | Imaging | — | F1:P1 | (verify) |
| Increased variability in muscle fiber diameter | Pathology | — | 2/2 biopsied | HP:0003557 |
| Type 1 fiber hypertrophy/predominance | Pathology | — | MedGen lists "muscle fiber hyperplasia type I" | (verify) |

**Severity and course:** Severe in the neonatal period, then milder. Weakness and respiratory function improve over time; a model-generated summary of the paper states that patients achieved ambulation and respiratory independence (not confirmed against source text). The recessive loss-of-function form is far more severe: one neonatal death and one medical termination of pregnancy (Myologie summary).

**Quality of life:** No EQ-5D, SF-36 or other QoL data exist. The main impacts are inferred from the phenotype: neonatal intensive care, ventilator and feeding-tube dependence early, and later mild fixed weakness and contractures.

## 4. Genetic / Molecular Information

**Gene**
- TNNC2, troponin C2, fast skeletal type.
- HGNC:11944; NCBI Gene 7125; OMIM *191039; 20q13.12.
- The protein binds Ca²⁺ through EF-hand sites I (residues 27–37) and II (residues 64–74) in its N-lobe (PMID 33755597).

**Variants** (transcript NM_003279.3 for the splice variant)

| Variant | Type | Inheritance | Location | Evidence |
|---|---|---|---|---|
| c.100G>T, p.(Asp34Tyr) "D34Y" | Missense | AD, segregates in 3 affected members of family 1; absent in an unaffected relative | "located in calcium-binding site I" | Absent from dbSNP, EVS and gnomAD (>125,000 individuals); predicted damaging (PMID 33755597) |
| c.237G>C, p.(Met79Ile) "M79I" | Missense | De novo (both parents negative) | "located in an α-helix next to calcium-binding site II" | Absent from population databases (PMID 33755597) |
| c.314+1G>C | Canonical splice donor | AR, homozygous; heterozygous parents | — | Protein absent; loss of function (PMID 40560134; variant string from [SAGE search snippet](https://journals.sagepub.com/doi/10.1177/22143602251341413)) |

- **Conservation:** human and mouse TnC are 99% identical, and both mutated residues are conserved across all species queried.
- **gnomAD missense constraint:** 71 observed vs 106 expected rare missense variants (z = 1.2), which the authors read as intolerance to heterozygous variation (PMID 33755597).
- **ACMG classification:** ClinVar entries were not retrieved this session. PanelApp rates TNNC2 **green (high evidence)** for congenital myopathy ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/225/gene/TNNC2/)).

**Functional consequence**
- *Dominant missense variants:* consistent with dominant-negative action (mutant TnC incorporated into the thin filament), not haploinsufficiency.
  - In a 50:50 WT/D34Y mix, the Ca²⁺-sensitivity shift was about half that of mutant protein alone.
  - A 50:50 WT/M79I mix caused no shift (PMID 33755597).
- *Recessive splice variant:* complete loss of function.
- *Inference:* heterozygous carriers of the null allele were apparently unaffected, which suggests heterozygous loss of function is tolerated. This is inferred and not formally phenotyped in the sources retrieved.

**Origin:** All variants are germline.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported.

## 5. Environmental Information

There are no environmental, lifestyle or infectious contributors. This is a monogenic disorder; not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain (dominant missense form)**

1. A heterozygous TNNC2 missense variant (D34Y or M79I) **leads to** a structurally altered fsTnC that is still incorporated into the troponin complex of fast-twitch fibers. Incorporation is inferred from the exchange experiments.
2. Two branches follow, both from molecular dynamics simulation (computational):
   - **2a, D34Y:** the variant disrupts Ca²⁺ coordination in EF-hand site I. AB-loop Ca²⁺-coordinating oxygens fall from 6 to about 2.5, which **results in** reduced Ca²⁺ binding.
   - **2b, M79I:** the variant greatly increases the mobility of residues 45–55, the region that binds the troponin I switch peptide. This **results in** impaired TnC–TnI coupling.
3. Both branches **lead to** a reduced Ca²⁺ sensitivity of thin-filament activation in fast-twitch fibers (ex vivo human fibers):
   - Ca²⁺ needed for 50% maximal force rose by about 2.59 µM (F1:P1) and 1.35 µM (F2:P1), both P<0.001.
   - Maximal force was normal, and slow-twitch fibers (which express TNNC1) were unaffected.
4. Reduced force at physiological submaximal Ca²⁺ **results in** weakness, because fast-fiber force output is low during normal neural activation (inferred). Respiratory, facial and limb muscles are affected. Prenatally, weak swallowing and fetal movement are the presumed cause of polyhydramnios (inferred, not demonstrated).
5. Adaptation follows (inferred): slow-fiber hypertrophy and a slight increase in slow-fiber proportion. This **may contribute to** the clinical improvement over time, together with postnatal shifts in fiber-type maturation.
   - The authors call the improvement atypical. The mechanism behind it is not demonstrated.

**Proof of causality (in vitro)**
- Replacing native TnC in control fibers with recombinant mutant protein reproduced the defect. The Ca²⁺ requirement rose by about 80% (D34Y) and about 137% (M79I).
- Replacing patient TnC with wild-type protein restored normal Ca²⁺ sensitivity.
- Tirasemtiv 10 µM restored Ca²⁺ sensitivity in both patients' fast fibers (PMID 33755597).

**Recessive branch:** biallelic c.314+1G>C **leads to** absent fsTnC. This **results in** a presumed failure of Ca²⁺-triggered fast-fiber contraction, which in turn **results in** lethal neonatal or fetal disease (PMID 40560134; mechanism partly inferred).

**Checklist**

| Category | Findings |
|---|---|
| Pathway | Excitation–contraction coupling / Ca²⁺ regulation of the thin filament. There is no signaling-cascade involvement. |
| Protein dysfunction | Altered Ca²⁺ affinity (D34Y), altered TnI interaction (M79I), or total loss (splice). |
| Tissue damage | None: no necrosis, inflammation or fibrosis on biopsy. |
| Immune or metabolic involvement | None reported. |
| Omics | No transcriptomic, proteomic or single-cell data. Only X-ray diffraction, which showed normal thin-filament structure in D34Y fast fibers (actin layer line 6 and Tn3 reflections comparable). |

**Ontology suggestions (verify IDs)**
- GO biological process: skeletal muscle contraction GO:0003009; regulation of muscle contraction GO:0006937; calcium-mediated signaling.
- GO molecular function: calcium ion binding GO:0005509; troponin I binding GO:0031013.
- GO cellular component: troponin complex GO:0005861; striated muscle thin filament GO:0005865; sarcomere GO:0030017.
- CL: fast muscle cell CL:0000190 (primary); slow muscle cell CL:0000189 (secondary hypertrophy).
- CHEBI: calcium(2+) CHEBI:29108.

## 7. Anatomical Structures Affected

- **Primary:** skeletal muscle tissue (UBERON:0001134).
  - Respiratory muscles, including the diaphragm (UBERON:0001103).
  - Facial and extraocular muscles.
  - Axial muscles: MRI showed paraspinal muscles "significantly affected."
  - Limbs: proximal thigh muscles more affected than lower-leg muscles.
- **MRI pattern:** in F1:P1, MRI showed "mild, focal fatty infiltration … in a patchy and heterogeneous pattern" (PMID 33755597, Fig 2B).
- **Secondary:** respiratory system (insufficiency), feeding/oropharynx, joints (contractures, camptodactyly), bone (osteopenia). Tricuspid regurgitation is listed in OMIM. TNNC2 is not expressed in the heart, so a primary cardiac link is unlikely (inference).
- **Cellular:** fast-twitch fibers carry the defect; slow fibers are spared but hypertrophic.
- **Subcellular:** sarcomere and thin filament. EM showed "preserved, intact myofibrillar ultrastructure."
- **Laterality:** bilateral and symmetric (inferred from the generalized pattern).

## 8. Temporal Development

- **Onset:** prenatal (polyhydramnios, reduced fetal movement) and neonatal. Onset is congenital.
- **Course:** most severe at birth, then gradual improvement — a non-progressive or improving course, which is unusual.
  - Ambulation and ventilator weaning are reported in a model-generated summary of the paper (not confirmed against source text).
  - Fixed contractures can appear in adulthood (finger flexors at 26 years).
- **Duration:** lifelong, with mild residual weakness.
- **Critical period:** the neonatal respiratory period carries the greatest risk.
- **Remission:** partial improvement happens on its own. There is no treatment-induced remission.

## 9. Inheritance and Population

- **Inheritance:**
  - Autosomal dominant: one multigenerational family plus one de novo case (PMID 33755597).
  - Autosomal recessive: one consanguinity-unspecified family (PMID 40560134).
  - DrugMap labels the AD evidence as "limited" ([DrugMap](https://drugmap.idrblab.net/data/disease/details/DISKRRQ0)).
- **Penetrance:** complete in family 1 (3/3 carriers affected; one unaffected relative tested negative). Data are too few to say more.
- **Expressivity:** variable; ophthalmoparesis is "nonobligatory."
- **Not reported:** anticipation, germline mosaicism, founder effects.
- **Prevalence:** unknown and ultra-rare. Published cases: 4 dominant patients in 2 families, plus 2 recessive affected siblings.
- **Carrier frequency, sex ratio, geography:** no data. The recessive family was reported from French centers (Grenoble), as given on the Myologie page.

## 10. Diagnostics

- **Genetic testing:** the diagnosis rests on molecular testing.
  - TNNC2 is on the Genomics England congenital myopathy panel (green).
  - Exome or genome sequencing identified all reported cases.
  - Sanger sequencing is used for segregation and de novo confirmation.
  - CMA, karyotype, FISH, mtDNA and repeat testing are not relevant.
- **Muscle biopsy (PMID 33755597):**
  - Mild variation in fiber size.
  - No necrosis or inflammation, and normal dystrophin-glycoprotein complex staining.
  - No nemaline rods or inclusions on Gömöri trichrome.
  - NADH staining showed "occasional, scattered atrophic fast-twitch myofibers."
  - Slow-fiber hypertrophy.
  - Normal ultrastructure on EM.
- **Specialized functional assay:** force–pCa measurement in permeabilized single fibers. A rightward shift confined to fast fibers is the hallmark (research setting).
- **Imaging:** muscle MRI shows patchy fatty infiltration with paraspinal and proximal thigh predominance.
- **Lab tests:** CK values were not retrievable.
- **Pulmonary function:** FVC is reduced.
- **Prenatal:** ultrasound shows polyhydramnios.
- **Differential diagnosis** (no standardized criteria exist):
  - Other thin-filament and troponin myopathies: TNNT1, TNNT3 and TNNI2 (distal arthrogryposis) ([TNNT3 2025 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12745331/)).
  - Nemaline myopathy (ACTA1, NEB): distinguished by the absence of rods.
  - Congenital myasthenic syndromes; spinal muscular atrophy; congenital myotonic dystrophy (also causes polyhydramnios and neonatal respiratory failure).
- **Screening:** no newborn screening. Cascade testing and prenatal or preimplantation testing are possible once the familial variant is known.

## 11. Outcome / Prognosis

- **Survival:**
  - *Dominant form:* all 4 reported patients survived into childhood or adulthood (biopsies at 9 and 16 years; a clinical exam at 26 years).
  - *Recessive null form:* lethal. One neonatal death and one pregnancy termination (PMID 40560134).
- **Morbidity:** the greatest risk is from neonatal ventilator and feeding dependence. Later, mild weakness, gait abnormality and contractures.
- **Survival statistics, life expectancy, QoL:** no formal data.
- **Prognostic factors:** genotype. Biallelic null variants are severe; dominant missense variants carry a better prognosis. No biomarkers are known.

## 12. Treatment

**No approved disease-specific therapy exists.**

- **Supportive care:** inferred from the phenotype and general congenital myopathy care; no CMYO15-specific guideline was retrieved.
  - Neonatal respiratory support (mechanical ventilation; NCIT "Mechanical Ventilation" (verify)).
  - Nasogastric or gastrostomy feeding.
  - Physiotherapy and occupational therapy for contractures.
  - Pulmonary function monitoring.
- **Precision pharmacology (ex vivo only):**
  - *Tirasemtiv* is a fast skeletal troponin activator. It "sensitiz[es] the sarcomere to calcium by slowing the rate of calcium ion release" from the fast troponin complex.
  - At 10 µM it restored Ca²⁺ sensitivity and raised maximal force in patient fast fibers (saturating-Ca²⁺ force up about 40%), with no effect on control fibers (PMID 33755597).
  - In ALS, the phase III VITALITY-ALS trial found no benefit on slow vital capacity (−13.4% vs −14.4%, p=0.56) and high discontinuation (34.2% vs 12.2%) ([Shefner et al. 2019, DOI 10.1080/21678421.2019.1612922](https://informahealthcare.com/doi/full/10.1080/21678421.2019.1612922)). Its tolerability is a concern.
  - The second-generation activator reldesemtiv was tested in ALS in FORTITUDE-ALS (NCT03160898).
  - No TNNC2 trials exist.
- **Gene, cell and RNA therapies:** none. Allele-specific silencing of dominant-negative alleles is conceptually plausible, because heterozygous loss appears tolerated. This is speculative.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling:**
  - *AD:* 50% recurrence risk for an affected parent's offspring. After a de novo case, the risk is low but germline mosaicism cannot be excluded.
  - *AR:* 25% recurrence risk.
  - Prenatal diagnosis and PGT are possible once the familial variant is known.
- **Antenatal planning:** polyhydramnios in an at-risk pregnancy should prompt delivery at a center with neonatal respiratory support. This is a recommendation, not a published guideline.
- **Tertiary prevention:** respiratory surveillance, contracture prevention, bone health (osteopenia).

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none found in animals; no OMIA entry identified.
- **Orthologs:**
  - Mouse *Tnnc2*: MGI:98780, NCBI Gene 21925, chromosome 2 ([MGI](https://www.informatics.jax.org/marker/MGI:98780)).
  - Zebrafish *tnnc2*: described as "the zebrafish homolog of the sTnC gene" (PMID 20925115).
- **Conservation:** 99% human–mouse protein identity.
- **Taxa** (standard NCBI Taxonomy IDs, verify): Homo sapiens 9606; Mus musculus 10090; Danio rerio 7955.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Zebrafish (morpholino knockdown):** Sogah et al., *Dev Dyn* 2010, PMID 20925115 ([PMC2965274](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965274/)).
  - At 2 dpf, *tnnc2* morphants showed "decreased touch-response" in 138/138 (100%), with a normal heart in 137/138.
  - Co-knockdown with *tnnc1a* or *tnnc1b* gave paralysis (58% and 100% respectively).
  - This recapitulates the skeletal-specific, loss-of-function weakness, best matching the recessive null form. Limitations: transient knockdown, and no dominant missense model.
- **Mouse:** MGI lists 7 *Tnnc2* alleles (3 gene-trapped, 4 targeted) and 6 phenotype references; their phenotypes were not retrieved. No knock-in mouse of D34Y or M79I has been reported.
- **Human ex vivo model:** permeabilized patient myofibers with recombinant TnC exchange (PMID 33755597).
  - This is the current best system for testing variants and drugs.
  - It cannot capture developmental or respiratory features, or the improvement over time.
- **Computational:** 18-µs molecular dynamics of the fsTnC N-lobe (PMID 33755597).
- **iPSC or organoid models:** none reported.
- **Key review:** van de Locht M, Borsboom TC, Winter JM, Ottenheijm CAC. "Troponin variants in congenital myopathies: how they affect skeletal muscle mechanics." *Int J Mol Sci* 2021;22(17):9187 ([PMC8430961](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8430961/)). The third author is listed as "Winter JM" here; it is likely de Winter, but the byline was not checked. PMID not retrieved.

---

### Main evidence items

| PMID | Type | Key quote / finding |
|---|---|---|
| 33755597 | Human clinical + ex vivo + computational | "Patients present with a distinct, dominantly inherited congenital muscle disease."; D34Y "located in calcium-binding site I"; M79I "located in an α-helix next to calcium-binding site II"; Ca²⁺ sensitivity reduced in fast fibers; rescue by WT TnC and tirasemtiv |
| 40560134 | Human clinical + functional (recessive) | Homozygous splice variant; "functional studies confirmed the absence of protein, validating a loss-of-function mechanism" (Myologie summary) |
| 20925115 | Zebrafish knockdown | *tnnc2* knockdown causes 100% decreased touch-response with normal hearts |

### Gaps

- The OMIM clinical synopsis, ClinVar classifications, Orphanet code, per-patient frequencies (Table 1), CK values, and the Maino 2025 full text (detailed clinical, RNA and biopsy data) could not be retrieved.
- No epidemiology, quality-of-life, natural-history or trial data exist for this disease.

### Sources
- [van de Locht et al. 2021, PMC8087209](https://pmc.ncbi.nlm.nih.gov/articles/PMC8087209/) · [PubMed 33755597](https://pubmed.ncbi.nlm.nih.gov/33755597/) · [JCI](https://www.jci.org/articles/view/145700)
- [Maino et al. 2025, SAGE](https://journals.sagepub.com/doi/10.1177/22143602251341413) · [Institut Myologie summary](https://www.institut-myologie.org/en/research/a-broad-genotype-range-for-the-tnnc2-gene/)
- [MedGen C5774273](https://www.ncbi.nlm.nih.gov/medgen/C5774273) · [OMIM 191039](https://omim.org/entry/191039) · [MGI OMIM:620161](https://www.informatics.jax.org/disease/OMIM:620161) · [Disease Ontology](https://disease-ontology.org/term/DOID:0081347/owl) · [PanelApp](https://panelapp.genomicsengland.co.uk/panels/225/gene/TNNC2/) · [GeneCards](https://www.genecards.org/card/TNNC2) · [KEGG H01810](https://www.kegg.jp/entry/H01810) · [MalaCards](https://www.malacards.org/card/congenital_myopathy_15) · [DrugMap](https://drugmap.idrblab.net/data/disease/details/DISKRRQ0)
- [MGI Tnnc2](https://www.informatics.jax.org/marker/MGI:98780) · [Sogah et al. 2010, PMC2965274](https://pmc.ncbi.nlm.nih.gov/articles/PMC2965274/)
- [van de Locht et al. 2021 review, PMC8430961](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8430961/)
- [VITALITY-ALS (tirasemtiv)](https://informahealthcare.com/doi/full/10.1080/21678421.2019.1612922) · [TNNT3 2025 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12745331/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 9 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1177/22143602251341413` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40560134`: "the first case ever described of autosomal recessive inheritance for the TNNC2 gene"
  - closest text in source: "We report here the first family case of a recessive form of myopathy related to TNNC2"
- `PMID:33755597`: "mild, focal fatty infiltration … in a patchy and heterogeneous pattern"
  - closest text in source: "LE MRI imaging (age) Mild, focal fatty infiltration of lower extremity muscles in a patchy and heterogeneous pattern"
- `PMID:20925115` *(abstract only)*: "the zebrafish homolog of the sTnC gene"
  - closest text in source: "We have identified the genetic lesion in the zebrafish homolog of the slow twitch skeletal/cardiac troponin C gene"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 20 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 19 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859335` (2 mentions) - the report calls it "cross-referenced in MedGen"; MONDO calls it **congenital myopathy 15**
- `HP:0001561` (1 mention) - the report calls it "Core feature (PMID 33755597); exact n not retrievable"; HP calls it **Polyhydramnios**
- `HP:0001558` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Decreased fetal movement**
- `HP:0001252` (1 mention) - the report calls it "Core (MedGen; F1:P1 at 6 weeks)"; HP calls it **Hypotonia**
- `HP:0002093` (1 mention) - the report calls it "Core; some needed ventilation (DO/MedGen)"; HP calls it **Respiratory insufficiency**
- `HP:0030244` (1 mention) - the report calls it "verify"; HP calls it **Maternal fever in pregnancy**
- `HP:0011968` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Feeding difficulties**
- `HP:0030319` (1 mention) - the report calls it "F2:P1 (Fig 2D)"; HP calls it **Weakness of facial musculature**
- `HP:0000597` (1 mention) - the report calls it "verify"; HP calls it **Ophthalmoparesis**
- `HP:0001382` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Joint hypermobility**
- `HP:0002515` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Waddling gait**
- `HP:0001270` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Motor delay**
- `HP:0001605` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Vocal cord paralysis**
- `HP:0005180` (1 mention) - the report calls it "MedGen/OMIM (single patient; relevance uncertain)"; HP calls it **Tricuspid regurgitation**
- `HP:0000938` (1 mention) - the report calls it "MedGen/OMIM"; HP calls it **Osteopenia**
- `HP:0003557` (1 mention) - the report calls it "2/2 biopsied"; HP calls it **Increased variability in muscle fiber diameter**
- `CL:0000190` (1 mention) - the report calls it "primary"; CL calls it **fast muscle cell**
- `CL:0000189` (1 mention) - the report calls it "secondary hypertrophy"; CL calls it **slow muscle cell**
- `UBERON:0001103` (1 mention) - the report calls it "Respiratory muscles, including the diaphragm"; UBERON calls it **diaphragm**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001134` (1 mention) - the report calls it "Primary:** skeletal muscle tissue"; UBERON calls it **skeletal muscle tissue**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.