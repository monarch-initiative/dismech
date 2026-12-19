---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T17:52:56.197070'
end_time: '2026-12-01T18:07:25.840723'
duration_seconds: 869.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FEZF2-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0700369
  category: Mendelian
  causal_genes: FEZF2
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
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 6
  num_turns: 25
  total_cost_usd: 2.240565895
  session_id: becbba10-21ab-4bb3-9159-fb81b8b67ffd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 223
  retrieval_calls: 221
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 34
  on_topic: 13
  validator_version: 0.8.0
term_validation:
  total_terms: 100
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 19
  labels_mismatched: 13
  mislabelled_terms:
  - term_id: HP:0001256
    reported_labels:
    - Mild ID
    ontology_label: Mild intellectual disability
  - term_id: HP:0002311
    reported_labels:
    - closest term
    ontology_label: Incoordination
  - term_id: HP:0001999
    reported_labels:
    - closest
    ontology_label: Abnormal facial shape
  - term_id: NCIT:C137913
    reported_labels:
    - Brain MRI is typically normal
    ontology_label: Magnetic Resonance Imaging of the Brain with and without Contrast
  - term_id: NCIT:C121351
    reported_labels:
    - Case 1
    ontology_label: Occupational Therapy
  - term_id: NCIT:C15302
    reported_labels:
    - Case 1
    ontology_label: Physical Therapy
  - term_id: NCIT:C159269
    reported_labels:
    - Cases 1 and 3
    ontology_label: Special Education
  - term_id: NCIT:C15184
    reported_labels:
    - General ASD care (not specifically reported)
    ontology_label: Behavioral Intervention
  - term_id: NCIT:C29536
    reported_labels:
    - 'Case 2: EEG epileptiform discharges; "some behavioral improvement'
    ontology_label: Valproic Acid
  - term_id: NCIT:C29416
    reported_labels:
    - 'Case 2: discontinued over concern about precocious puberty'
    ontology_label: Risperidone
  - term_id: NCIT:C47403
    reported_labels:
    - 'Case 2: at night for sleep difficulties'
    ontology_label: Aripiprazole
  - term_id: NCIT:C62045
    reported_labels:
    - ADHD per standard care; **not reported** in FEZF2 patients
    ontology_label: Methylphenidate
  - term_id: NCIT:C15240
    reported_labels:
    - All families
    ontology_label: Genetic Counseling
  labels_variant: 4
  unresolvable_prefixes:
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FEZF2-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0700369 (if available)
- **Causal gene(s):** FEZF2
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FEZF2-Related Neurodevelopmental Disorder** covering all of the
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

Gathering sources now: I have the MONDO record and the SFARI variant list, and I'm pulling the key FEZF2 papers next.

# FEZF2-Related Neurodevelopmental Disorder (MONDO:0700369): research report

**Scope.** This report covers MONDO:0700369, the neurodevelopmental disorder caused by heterozygous variants in **FEZF2** (FEZ family zinc finger 2; HGNC:13506; 3p14.2). FEZF2 encodes a C2H2 zinc-finger transcriptional repressor that specifies deep-layer cortical projection neurons. FEZF2 is the only causal gene. No OMIM phenotype entry was found.

**Evidence base.** The disorder was delineated recently and is ultra-rare. The core human evidence is one case series of 7 individuals (Garber et al. 2024, PMID 38425142), a few cases from autism exome cohorts, and 3p14 microdeletions that include FEZF2. The mechanism draws mainly on mouse and zebrafish biology. Most sections below therefore say "not available" for some items, which reflects the literature rather than an incomplete search.

**Sources I could not reach.** Several sources could not be accessed in this session: PubMed web pages (cookie wall), OMIM (HTTP 403), ClinVar (CAPTCHA), Orphanet (bot check), DECIPHER (HTTP 500), and the gnomAD browser (did not render). Where these matter, the report says so.

**Evidence labels:** [Human] clinical; [Mouse] / [Zebrafish] model organism; [In vitro] stem cells or organoids; [Comp] computational; [DB] curated database.

---

## 1. Disease Information

**Overview.** MONDO defines the disorder as *"A neurodevelopmental disorder caused by variation in the FEZF2 gene,"* characterised by developmental delay, intellectual disability, autism spectrum disorder and/or ADHD. The definition cites PMID 38425142 and EBI Gene2Phenotype ([OLS4 MONDO:0700369](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0700369); [SAIL Concept Library](https://conceptlibrary.saildatabank.com/ontology/MONDO:0700369/)). Its single direct parent is MONDO:0100500, "Mendelian neurodevelopmental disorder". The term has no children, no synonyms and no cross-references (OLS4, retrieved 2026-12).

**Defining publication.** Garber A, Weingarten LS, Abreu NJ, … Chung WK. *Rare predicted deleterious FEZF2 variants are associated with a neurodevelopmental phenotype.* Am J Med Genet A 2024;194(7):e63578. PMID 38425142; PMCID PMC11161304; DOI 10.1002/ajmg.a.63578.

- Abstract, paraphrased from Europe PMC: 7 heterozygous predicted-deleterious FEZF2 variants in unrelated individuals with DD/ID, autism and/or ADHD. The variants are 3 frameshift, 1 recurrent missense (2 cases), 1 nonsense and 1 whole-gene deletion. Five were confirmed de novo and one was inherited from an affected father.
- The authors call it *"the largest study of individuals with FEZF2 variants"* (full text, [PMC11161304](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161304/)).

**Identifiers**

| Resource | Identifier / status |
|---|---|
| MONDO | MONDO:0700369 "FEZF2-related neurodevelopmental disorder" |
| Gene2Phenotype (DD panel) | G2P03755, "FEZF2-related neurodevelopmental disorder"; monoallelic_autosomal; loss of function; **moderate** confidence; last updated 2025-07-24 ([G2P API](https://www.ebi.ac.uk/gene2phenotype/api/gene/FEZF2/summary)) |
| GenCC | **Strong**: "neurodevelopmental disorder" (MONDO:0700092), AD, PanelApp Australia (evaluated 2025-01-17). **Limited**: "complex neurodevelopmental disorder" (MONDO:0100038), AD, Ambry Genetics (evaluated 2024-05-15) ([GenCC](https://thegencc.org/genes/HGNC:13506)) |
| ClinGen | No gene–disease validity or dosage curations: "ClinGen has not yet published curations for FEZF2" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:13506)) |
| OMIM | Gene MIM 607414 (from HGNC). No phenotype MIM number located; the OMIM page itself returned HTTP 403 |
| Orphanet | Not determined (site returned a bot-verification page) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code or heading found. Generic codes for intellectual disability or ASD would apply (codes not retrieved) |
| SFARI Gene | FEZF2 score **2 ("Strong Candidate")**; 12 reports, 6 of them autism reports ([SFARI](https://gene.sfari.org/database/human-gene/FEZF2)) |

**Synonyms.** None recorded in MONDO. Descriptive alternatives: "FEZF2-related NDD", "FEZF2 haploinsufficiency". Gene aliases (HGNC): ZNF312, FEZL, TOF ("too few"), Zfp312, FKSG36, FLJ10142.

**Data provenance.** All entries are aggregated, disease-level curations (MONDO, G2P, GenCC, SFARI) built on published case reports and cohort exome data. No EHR-derived or registry data exist.

---

## 2. Etiology

**Causal factors.** Heterozygous germline loss-of-function (LoF) variants in FEZF2: whole-gene deletion, frameshift, nonsense, and at least one recurrent missense in a zinc finger (Garber 2024, PMID 38425142). G2P records the mechanism as "loss of function". Recorded consequences are "absent gene product" and "altered gene product structure". Recorded variant types are missense, stop_gained_NMD_escaping, frameshift_variant_NMD_escaping, and whole/partial gene deletion ([G2P](https://www.ebi.ac.uk/gene2phenotype/api/gene/FEZF2/summary)).

**Genetic risk factors**
- Rare de novo or inherited FEZF2 variants (see §4).
- 3p14.2 microdeletions spanning FEZF2. The smallest is about 500 kb, covering *FEZF2, CADPS, PTPRG* (Parmeggiani 2018, PMID 30140195) [Human].
- A common-variant association in autism (promoter variant c.-1476A>G) is listed by SFARI from Wang 2009 (PMID 19404256) and Connolly 2012 (PMID 22935194). SFARI itself calls it *"a single unreplicated association"*. The Wang 2009 abstract concerns the 5p14.1 CDH9–CDH10 locus and does not mention FEZF2, so this association could not be verified from retrieved text.
- A heterozygous in-frame 12-bp deletion, p.Arg237_Ala240del, was reported in ASD probands from consanguineous families. It was also carried by unaffected parents, and the authors concluded *"the damaging FEZF2 mutation did not appear to be sufficient to induce the disease"* (Bensaid et al., bioRxiv 2019, [10.1101/759480](https://www.biorxiv.org/content/10.1101/759480v1); not peer-reviewed). The same variant is listed from Anazi 2016/2017 (PMID 27431290) as familial (SFARI). It is best treated as a possible low-penetrance or risk allele, not a fully penetrant causal allele.

**Modifiers.** None identified. Garber et al. note variable expressivity and suggest that genetic modifiers may contribute (full text).

**Environmental risk factors, protective factors, gene–environment interactions.** None reported. No CTD, GWAS or GxE data exist for this disorder.

---

## 3. Phenotypes

**Data source.** Garber 2024 (n = 7; 4 M / 3 F; ages 4–23 y; PMID 38425142, full text PMC11161304). Detailed narratives exist only for individuals 1–4: *"Additional clinical information beyond what is included in Table 1 is not available for individuals 5 through 7."* Counts are from the paper's summary text. Table-level mappings for cases 5–7 are uncertain because the table did not extract cleanly.

| Phenotype (type) | HPO | Frequency (n = 7) | Onset / severity / course | Notes |
|---|---|---|---|---|
| DD and/or ID (clinical sign) | HP:0001263 Global developmental delay; HP:0001249 ID | 6/7 | Infancy–early childhood; ID ranges from none (case 1, above-average cognition) to moderate; static | Moderate ID: case 2 (Vineland-III ABC 56) and case 3 (IQ 53, deletion). IQ 64 and 68 also reported |
| Mild ID | HP:0001256 | ≥1 (IQ 64–68 range) | — | Parmeggiani 3p14.2 deletion adult: mild ID |
| Moderate ID | HP:0002342 | 2/7 | — | — |
| Autism / autistic features (behavioural) | HP:0000717; HP:0000729 | 6/7 | Diagnosed at 4–7 y | ADOS 9 (case 1); CARS-2 40.5 (case 2) |
| ADHD / attention deficit / hyperactivity (behavioural) | HP:0007018; HP:0000752 | 5/7 | Childhood | Includes "hyperkinetic disorder" (case 5) |
| Delayed speech and language (sign) | HP:0000750 | 4/4 with detailed data | First words at 1.3–3.5 y | Most prominent delay in case 2 (first word at 3 y) |
| Speech apraxia | HP:0011098 | 1/7 | — | Case 4; receptive and sign language better than speech |
| Motor delay / delayed walking | HP:0001270; HP:0031936 | Mild, most cases | Sat at 7.5–8 mo; walked at 13–19 mo | — |
| Specific learning disability | HP:0001328 | 3/7 | School age | — |
| Hypotonia | HP:0001252 | 2/7 | Infancy | Cases 1 and 4 |
| Incoordination (developmental coordination disorder) | HP:0002311 (closest term) | 1/7 | — | Case 1 |
| Febrile seizures | HP:0002373 | 1/7 | — | Case 7 |
| EEG with focal epileptiform discharges (lab/EP) | HP:0011185 | 1/7 | — | Case 2: left occipital sleep-potentiated discharges, later bifrontal slowing |
| Mild nonspecific facial dysmorphism | HP:0001999 (closest) | 4/7 | — | Paper: "mild nonspecific" |
| – Deeply set eye | HP:0000490 | 3/7 (cases 1, 3, 4) | — | Also in case 4's affected father and brother |
| – Smooth philtrum | HP:0000319 | 3/7 (cases 1, 2, 3) | — | — |
| – Simple ear | HP:0020206 | 1/7 | — | — |
| – Long nose / broad nasal tip | HP:0003189; HP:0000455 | 1/7 | — | — |
| – Malar flattening | HP:0000272 | 1/7 | — | — |
| – Mandibular prognathia | HP:0000303 | 1/7 (deletion case) | — | — |
| Enuresis nocturna | HP:0010677 | 2/7 | After age 7 | — |
| Aggressive / oppositional behaviour | HP:0000718; HP:0010865 | 1/7 | — | Case 2, with catatonic features (no HPO match found) |
| Anxiety | HP:0000739 | 1/7 | — | — |
| Sleep disturbance | HP:0002360 | 1/7 | — | Case 2, treated with aripiprazole |
| Polyphagia / hyperphagia | HP:0002591 | 1/7 (deletion case; BMI Z 2.1) | — | May reflect other deleted genes |
| Strabismus, hypermetropia | HP:0000486; HP:0000540 | 1/7 (deletion case) | — | — |
| Atrial septal defect | HP:0001631 | 1/7 (deletion case) | — | Haemodynamically insignificant |
| Ankle clonus, lower-limb weakness | HP:0011448; HP:0007340 | 1/7 | — | Case 4 (2 beats of ankle clonus) |

**Negative and normal findings.** Growth was within the normal range, with no microcephaly. Brain MRI was normal or non-diagnostic in cases 2, 3 and 4. The authors report *"no consistent significant medical issues beyond the nervous system"* (full text).

**3p14 deletion phenotypes [Human]**

- 500-kb deletion: *"mild intellectual disability, severe speech delay, and mild dysmorphism"* (PMID 30140195).
- 8-Mb deletion: *"speech and social interaction difficulties, learning disability, and slight facial dysmorphism"* (PMID 26075115).
- 3p14.1–p14.3 deletions: *"severe ID, psychomotoric delay, autistic features, and only mild facial dysmorphisms"* (PMID 23949945).

**Quality of life.** No EQ-5D, SF-36, PROMIS or disease-specific QoL data exist. Functional impact is inferred from case narratives. For example, case 2 needs help with feeding and toileting, and case 3 attends mainstream school with support.

---

## 4. Genetic / Molecular Information

**Gene** ([HGNC](https://rest.genenames.org/fetch/symbol/FEZF2); [UniProt Q8TBJ5](https://rest.uniprot.org/uniprotkb/search?query=gene_exact:FEZF2+AND+organism_id:9606+AND+reviewed:true))

- FEZF2, HGNC:13506, NCBI Gene 55079, Ensembl ENSG00000153266, OMIM 607414.
- MANE Select NM_018008.4 / ENST00000283268.8; CCDS2897; 3p14.2 (GRCh38 chr3:62,369,681–62,373,550, per ClinGen).
- Protein: 459 aa. Engrailed homology-1 (EH1) repressor motif at aa 27–42. Six C2H2 zinc fingers: ZF1 277–299, ZF2 305–327, ZF3 333–355, ZF4 361–383, ZF5 389–411, ZF6 417–440.
- UniProt function: *"Transcription repressor. Required for the specification of corticospinal motor neurons and other subcerebral projection neurons."*

**Constraint [Comp/DB]**
- gnomAD v4.0: pLI 1, LOEUF 0.23; DECIPHER %HI 4.54 (both as displayed on ClinGen).
- Garber cites pLI 0.99: *"Gene constraint metrics for FEZF2 suggest intolerance to haploinsufficiency."*

**Reported variants** (NM_018008.4). Domain placement is my inference from UniProt coordinates.

| Variant | Type | Domain (inferred) | Inheritance | Source |
|---|---|---|---|---|
| arr[hg19] 3p14.2(60331268_62939276)x1 (~2.6 Mb; FEZF2, CADPS, PTPRG, C3orf14, part of FHIT) | Whole-gene deletion | Whole gene | de novo | Garber case 3 (PMID 38425142) |
| c.352dup p.(Ala118Glyfs*67) | Frameshift, NMD predicted (exon 2/5) | Before ZF1 | Unknown | Garber case 5 |
| c.907dup p.(Arg303Lysfs*32) | Frameshift, NMD predicted (exon 3/5) | ZF1–ZF2 linker | de novo | Garber case 1 |
| c.1030C>T p.(Arg344Cys) — **recurrent** | Missense; CADD 31 | ZF3 | de novo (case 7; Sanders 2012, PMID 22495306) and paternal from affected father (case 4) | Garber cases 4 and 7 |
| c.1191del p.(Phe398Serfs*7) | Frameshift, last exon (NMD escape) | ZF5 | de novo | Garber case 6 = Feliciano 2019 SPARK (PMID 31452935). SFARI lists it as c.1193del; same protein change |
| c.1257C>A p.(Cys419*) | Nonsense, last exon | ZF6 | de novo | Garber case 2 |
| c.1298_1302del p.(Lys433Thrfs*21) | Frameshift, last exon | ZF6 | de novo | Listed by SFARI from Musgrave et al. (PMID 40756852). **Not found in the main text** of that paper; may be in supplementary data |
| c.710_721del p.(Arg237_Ala240del) | In-frame deletion | Between EH1 and ZF1 | Familial; present in unaffected carriers | Anazi (PMID 27431290, via SFARI); Bensaid bioRxiv 2019 |

- **Classification.** ACMG classifications and ClinVar entries could not be retrieved (CAPTCHA). Population allele frequencies were not retrieved either; Garber does not state gnomAD absence explicitly.
- **Origin.** All reported variants are germline. Somatic FEZF2 alterations were not evaluated for this disorder.
- **Functional consequence.** The authors favour LoF/haploinsufficiency: *"the totality of these reported cases suggests that haploinsufficiency of FEZF2 is associated with a neurodevelopmental disorder and ASD."* They caution that *"it is unclear whether the mechanism of action is only loss of function or whether the missense variants act via another mechanism."* On p.Arg344Cys: *"This variant has a CADD score of 31, supporting a predicted damaging effect on DNA binding"*; the residue is *"evolutionarily conserved"* and lies *"within a critical zinc finger binding domain."* No functional assays on patient variants have been published.
- **Open hypothesis.** Truncations in the last exon (p.Cys419*, p.Phe398Serfs*7) would be expected to escape NMD and retain the EH1 co-repressor motif while losing ZF5–6. Whether these act as pure LoF or interfere with wild-type protein is untested.
- **Modifier genes and epigenetics.** None reported.
- **Chromosomal abnormalities.** 3p14.2–p14.1 interstitial deletions (0.5–8 Mb) that include FEZF2 (PMIDs 30140195, 26075115, 23949945, 25193415). In the larger deletions, co-deleted genes such as PRICKLE2 may contribute. Okumura et al.: *"We consider that PRICKLE2 is the most likely causative gene for the autistic features"* (PMID 25193415). Garber notes that PRICKLE2 lies outside the region shared by all cases.

---

## 5. Environmental Information
No environmental, lifestyle or infectious contributors are known. Not applicable for this monogenic developmental disorder.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. **Heterozygous germline FEZF2 LoF variant** (deletion, NMD-predicted frameshift) **leads to** roughly 50% reduction of FEZF2 transcriptional repressor dosage. *Inferred* from the variant spectrum and constraint (pLI 1, LOEUF 0.23); reduced expression has not been demonstrated in patient cells.
   - **Branch 1a.** Recurrent ZF3 missense p.Arg344Cys and last-exon truncations **are predicted to result in** loss of sequence-specific DNA binding (CADD 31). *Inferred*; possible altered-function or dominant-negative effects are not excluded (Garber 2024).
2. Reduced FEZF2 in deep-layer cortical progenitors and postmitotic layer 5/6 neurons during corticogenesis **leads to** de-repression of alternative-identity genes and loss of FEZF2-activated targets [Mouse]:
   - *"Fezf2(-/-) neurons adopt the fate of callosal projection neurons"*; Ctip2/Bcl11b is *"a major downstream effector of Fezf2"* (Chen B 2008, PMID 18678899).
   - *"FEZF2 functions as a transcriptional repressor"*; it recruits TLE4 to silence inappropriate genes (Tsyporin 2021, PMID 34161768).
   - Fezf2 *"directly induces the glutamatergic identity of CSMN via activation of Vglut1"* and represses Gad1 (Lodato 2014, PMID 24997765).
   - FEZF2 sits in a mutual-repression network with SATB2 and TBR1: *"a complex genetic switch that uses mutual repression to produce subcortical or callosal projections"* (Srinivasan 2012, PMID 23144223); *"TBR1 promotes the identity of corticothalamic neurons and represses subcerebral fates"* (McKenna 2011, PMID 21228164).
3. Mis-specification of subcerebral and corticothalamic projection neurons **results in** loss or misrouting of corticofugal axons, abnormal dendrites and subplate defects [Mouse]:
   - *"the absence of subcerebral projection neurons is due to a failure in fate specification"* (Molyneaux 2005, PMID 16157277).
   - *"The corticospinal tract was absent in Fezl(-/-) mice"* (Chen B 2005, PMID 16284245).
   - Knockdown *"dramatically reduced the number of subcortical axonal projections"* (Chen JG 2005, PMID 16314561).
   - *"fezl is required for differentiation or survival of the subplate neurons"*, with defective thalamocortical axons (Hirata 2004, PMID 15188439).
4. Altered cortical output and thalamocortical circuitry **is hypothesised to lead to** the clinical phenotype: DD/ID, language delay or apraxia, ASD, ADHD/hyperactivity, hypotonia and motor incoordination. *Inferred link*, supported by:
   - Hyperactivity in Fezf2-null mice (Hirata 2004).
   - Adult motor-cortex knockdown changing genes enriched for learning, social interaction and hyperactivity: *"a regulatory role for Fezf2 in the mature brain"* (Clare 2017, PMID 28936162).
   - Branch: continued postnatal or adult FEZF2 function may add to ongoing circuit dysfunction (Clare 2017).
5. **Peripheral branch (thymus), not observed clinically.** Fezf2 in medullary thymic epithelial cells *"directly regulates various TRA genes in mTECs independently of Aire,"* and *"Mice lacking Fezf2 in mTECs displayed severe autoimmune symptoms"* (Takaba 2015, PMID 26544942) [Mouse]. No autoimmunity has been reported in FEZF2-NDD patients; heterozygous effects in humans are unknown.
6. **Evolutionary branch (monoaminergic neurons).** Zebrafish *tof/fezf2* is required for hypothalamic dopaminergic and serotonergic neurons: *"tof/fezl is a key component in regulating the development of monoaminergic neurons in the vertebrate brain"* (Levkowitz 2003, PMID 12469125). It does this via Neurogenin1 progenitor domains (Jeong 2006, PMID 16549779) [Zebrafish]. Relevance to humans is untested.

### Supporting detail
- **Upstream regulation.** A cortex-specific enhancer E4 is controlled by SOX4/SOX11 (activators) and SOX5 (repressor): *"a conserved non-exonic element (E4) that acts as a cortex-specific enhancer for the nearby gene Fezf2"* (Shim 2012, PMID 22678282) [Mouse].
- **Sufficiency.** *"the expression of a single transcription factor, Fezf2, is sufficient to generate corticofugal neurons"* from striatal progenitors (Rouaux 2010, PMID 20953195).
- **Human cortical models [In vitro].** In human cortical organoids and chimeroids, *"both FEZF2 and TSHZ3 are required to drive module 20 activity"*, a deep-layer gene module, and FEZF2 regulates *"deep layer neuron specification"* (Nano 2025, PMID 40259073). Human ESC-derived Fezf2-YFP⁺ corticofugal neurons project axons toward the spinal cord after transplantation (Kmet 2013, PMID 23826257).
- **Pathway class.** This is a transcriptional fate-specification network (FEZF2–BCL11B/CTIP2–SATB2–TBR1–TLE4–SOX4/5/11), not a canonical signalling cascade. No KEGG or Reactome pathway is assigned. No metabolic, tissue-damage, lipidomic or proteomic disease signatures exist.
- **Molecular profiling.** Transcriptomics data exist only for mouse knockdown (Clare 2017) and human organoid knockdown (Nano 2025). There are no patient-derived omics.

**GO terms** (verified in OLS4)
- Molecular function: GO:0001227 DNA-binding transcription repressor activity, RNA Pol II-specific.
- Biological process: GO:0000122 negative regulation of transcription by RNA Pol II; GO:0021895 cerebral cortex neuron differentiation; GO:0048665 neuron fate specification; GO:0045165 cell fate commitment; GO:0021966 corticospinal neuron axon guidance; GO:0007411 axon guidance; GO:0048813 dendrite morphogenesis; GO:0021987 cerebral cortex development; GO:0021537 telencephalon development; GO:0030900 forebrain development; GO:0071542 dopaminergic neuron differentiation; GO:0002508 central tolerance induction; GO:0045060 negative thymic T cell selection.
- Cellular component: GO:0005634 nucleus.

**CL terms**
- CL:4023009 extratelencephalic-projecting glutamatergic cortical neuron (subcerebral/corticospinal)
- CL:4023013 corticothalamic-projecting glutamatergic cortical neuron
- CL:0000598 pyramidal neuron
- CL:0000679 glutamatergic neuron
- CL:0010012 cerebral cortex neuron
- CL:0000681 radial glial cell
- CL:0000700 dopaminergic neuron; CL:0000850 serotonergic neuron (zebrafish relevance)
- CL:0002365 medullary thymic epithelial cell
- No CL terms were found for "corticospinal neuron", "subplate neuron" or "callosal projection neuron". The nearest alternatives are CL:0008049 Betz cell and CL:4023008 intratelencephalic-projecting glutamatergic cortical neuron.

---

## 7. Anatomical Structures Affected
- **Organ and system.** Primary: brain (UBERON:0000955) in the nervous system, specifically cerebral cortex / neocortex (UBERON:0000956 / UBERON:0001950). Secondary or occasional findings (ASD, strabismus) occurred only in the deletion case and may reflect co-deleted genes.
- **Tissue and cell.**
  - Cortical layer V (UBERON:0005394) and layer VI projection neurons.
  - Cortical subplate (UBERON:0004035) [Mouse].
  - Corticospinal tract (UBERON:0002707) and corpus callosum (UBERON:0002336). Agenesis of the corpus callosum occurs with one mouse allele (MGI).
  - Hypothalamus (UBERON:0001898) [Zebrafish].
  - Thymus (UBERON:0002370) [Mouse].
- **Human expression.** Human Protein Atlas: "Tissue enriched (Brain)". Single-cell "enhanced" categories include brain excitatory neurons, astrocytes, retinal bipolar cells, oocytes and medullary thymic epithelial cells ([HPA](https://www.proteinatlas.org/ENSG00000153266-FEZF2); values from a summarised page).
- **Subcellular.** Nucleus (GO:0005634; UniProt SL-0191).
- **Lateralisation.** Bilateral or diffuse developmental involvement. Brain MRI was normal in the 3 patients imaged.

---

## 8. Temporal Development
- **Onset.** Congenital or developmental, recognised in infancy or early childhood: HP:0003593 infantile onset / HP:0011463 childhood onset. Recognition comes through speech or motor delay, and ASD is diagnosed between 4 and 7 years (Garber 2024).
- **Course.** Static, non-progressive neurodevelopmental course. No regression was reported. Case 2 had a behavioural deterioration with catatonic features at age 6. Lifelong.
- **Stages, remission.** Not applicable. No natural-history data exist; the oldest reported patients were 23 y (FEZF2 SNV) and 60 y (3p14.2 deletion).
- **Critical period.** Mid-gestation corticogenesis, when deep-layer neuron fate is specified [Mouse]. Adult cortical roles have also been reported (Clare 2017). The window for intervention is not defined.

---

## 9. Inheritance and Population
- **Inheritance.** Autosomal dominant (HP:0000006). Mostly de novo: 5/7 confirmed de novo, 1/7 paternally inherited from an affected father, 1/7 unknown.
- **Penetrance and expressivity.** Variable expressivity (HP:0003828): the same p.Arg344Cys variant gave milder findings in case 4's father (developmental and learning history, bipolar disorder) and an affected brother. Penetrance is unknown. Incomplete penetrance is suggested for the in-frame deletion p.Arg237_Ala240del (unaffected carrier parents; Bensaid 2019).
- **Prevalence and incidence.** Unknown; ultra-rare. Fewer than 15 published individuals with FEZF2 SNVs, plus a few 3p14.2 deletion cases.
- **Sex ratio.** 4 M : 3 F in the Garber series.
- **Other.** No founder effects, anticipation, carrier frequency or population or geographic clustering has been described. The Garber cohort included Ashkenazi Jewish/European, Jordanian/Libyan and Spanish ancestries. Parental germline mosaicism has not been reported but is possible for de novo cases (general principle, not specifically documented). Consanguinity is not relevant to AD transmission.

---

## 10. Diagnostics
- **Genetic testing** (how the published cases were found)
  - Trio or proband exome sequencing identified 6/7 cases; GeneDx did 3 of them. A SNP microarray identified the deletion case.
  - Cases were matched through GeneMatcher (Garber 2024; Sobreira 2015, PMID 26220891).
  - Two patients had normal chromosomal microarrays before exome sequencing.
  - Recommended approach: exome or genome sequencing plus CMA (or CNV calling from ES/GS) for unexplained DD/ID/ASD. FEZF2 is on PanelApp Australia (GenCC "Strong") and on the G2P DD panel.
- **Not useful:** karyotype, FISH, mtDNA testing and repeat-expansion testing have no specific role. Case 4 had a low-level (2%) MT-TL1 m.3243A>G variant, judged incidental.
- **Clinical tests.**
  - No biochemical biomarkers. CK, lactate and GDF15 were normal in case 4.
  - Brain MRI is typically normal (NCIT:C137913).
  - EEG (NCIT:C38054) is indicated if there are spells; epileptiform discharges were seen in 1/7.
  - Developmental and psychometric testing: ADOS, CARS-2, Vineland, KABC-II.
- **Omics diagnostics.** None established. No episignature has been reported.
- **Clinical criteria.** No disease-specific criteria. Diagnosis requires a heterozygous P/LP FEZF2 variant together with a compatible neurodevelopmental phenotype.
- **Differential diagnosis.**
  - Other monogenic DD/ID/ASD disorders, which cannot be distinguished clinically because the features are nonspecific.
  - Mechanistically related cortical fate-network disorders: TBR1-related disorder (intellectual developmental disorder with autism and speech delay, MONDO:0011627) and SATB2-associated disorder (MONDO:0100147), both noted by Garber 2024.
  - Larger 3p14 deletions involving PRICKLE2 or CADPS.
- **Screening.** No newborn or carrier screening. Cascade testing of parents is relevant (see §13).

---

## 11. Outcome / Prognosis
- **Survival.** No data. No deaths or life-limiting complications have been reported, and one deletion carrier was 60 years old (Parmeggiani 2018). In contrast, homozygous Fezf2-null mice show "altered feeding behavior leading to delayed growth and premature death" ([MGI](https://www.informatics.jax.org/marker/MGI:1859823)); this is not seen in heterozygous humans.
- **Morbidity.** Lifelong ID (none to moderate), language impairment, ASD and ADHD. Some patients need help with daily living (feeding and toileting in case 2) and educational support.
- **Prognostic factors and biomarkers.** None known. Severity ranges from above-average cognition with ASD/ADHD (case 1) to moderate ID with severe behavioural problems (case 2).
- **QoL instruments.** No data.

---

## 12. Treatment
No disease-specific or disease-modifying therapy exists. ClinicalTrials.gov returned **0 studies** for "FEZF2" ([API query](https://clinicaltrials.gov/api/v2/studies?query.term=FEZF2)). Management is supportive and symptom-based. The examples below are from Garber 2024.

| Intervention | Indication / outcome in reports | NCIT | CHEBI |
|---|---|---|---|
| Speech therapy | Language delay / apraxia (case 1) | not found ("Speech Therapist" is NCIT:C19177) | — |
| Occupational therapy | Case 1 | NCIT:C121351 | — |
| Physical therapy | Case 1 | NCIT:C15302 | — |
| Special education / school support | Cases 1 and 3 | NCIT:C159269 | — |
| Behavioural therapy (e.g., for ASD) | General ASD care (not specifically reported) | NCIT:C15184 | — |
| Valproic acid | Case 2: EEG epileptiform discharges; "some behavioral improvement" | NCIT:C29536 | CHEBI:39867 |
| Risperidone | Case 2: discontinued over concern about precocious puberty | NCIT:C29416 | CHEBI:8871 |
| Aripiprazole | Case 2: at night for sleep difficulties | NCIT:C47403 | CHEBI:31236 |
| Stimulants (e.g., methylphenidate) | ADHD per standard care; **not reported** in FEZF2 patients | NCIT:C62045 | CHEBI:6887 |
| Genetic counselling | All families | NCIT:C15240 | — |

- **Pharmacogenomics, gene, cell, RNA, targeted or immune therapies:** none.
- **Response rates and adverse events:** no systematic data.

---

## 13. Prevention
- **Primary prevention.** Not applicable, since most cases are de novo.
- **Genetic counselling.**
  - Recurrence risk is low for de novo cases (residual risk from germline mosaicism, not quantified).
  - For inherited cases (e.g., case 4), each child has a 50% risk, with variable expressivity.
  - Parental testing is recommended to establish de novo vs inherited status, since an affected parent may be mildly affected (case 4).
  - Prenatal or preimplantation testing is technically possible once the familial variant is known; no FEZF2-specific guidance exists.
- **Secondary and tertiary prevention.** Early developmental and ASD evaluation and early intervention services. EEG if there are spells. Monitoring of behaviour, sleep and ADHD. No immunisation, prophylaxis or public-health measures apply.
- **Theoretical immune surveillance.** Monitoring for autoimmunity is theoretical only (based on the mouse mTEC phenotype) and is not supported by human data.

---

## 14. Other Species / Natural Disease
- **Orthologs** ([Alliance](https://www.alliancegenome.org/api/gene/HGNC:13506/orthologs?limit=50))

| Species | NCBI Taxon | Gene | ID |
|---|---|---|---|
| Mouse | 10090 | Fezf2 (Fezl, Zfp312) | MGI:1859823; NCBI Gene 54713; UniProt Q9ESP5 (455 aa) |
| Rat | 10116 | Fezf2 | RGD:1311068; NCBI Gene 305719 |
| Zebrafish | 7955 | fezf2 (*too few*) | ZFIN:ZDB-GENE-001103-3 (NCBI Gene ID not resolved) |
| *X. tropicalis* | 8364 | fezf2 | Xenbase:XB-GENE-1006432 |
| *X. laevis* | 8355 | fezf2.L / fezf2.S | Xenbase:XB-GENE-1006438 / XB-GENE-17333320 |
| *Drosophila* | 7227 | erm (moderate confidence) | FB:FBgn0031375 |
| *C. elegans* | 6239 | fezf-1 (moderate confidence) | WB:WBGene00012639 |

- **Natural disease.** No naturally occurring FEZF2 disease was confirmed in OMIA; the search was inconclusive. No breed associations. Not zoonotic.
- **Conservation.** The role in forebrain neuron specification is conserved from zebrafish (monoaminergic and hypothalamic neurons) to mouse (corticospinal and corticothalamic neurons). The E4 enhancer is evolutionarily conserved and linked to evolution of the corticospinal system (Shim 2012).

---

## 15. Model Organisms

| Model | Type | Key phenotype | Fit to human disease |
|---|---|---|---|
| Fezf2/Fezl⁻/⁻ mouse (Hirata 2004, PMID 15188439; Molyneaux 2005, PMID 16157277; Chen B 2005, PMID 16284245) | Germline knockout | No corticospinal tract or subcerebral neurons; fate shift to callosal identity; subplate and thalamocortical defects; hyperactivity; feeding problems, growth delay, early death (MGI) | Recapitulates the cortical fate mechanism and hyperactivity. **Limitation: homozygous null, whereas patients are heterozygous.** Heterozygous phenotypes were not described in the retrieved sources |
| Fezf2;Ctip2, Fezf2;Satb2 double mutants (Chen 2008, PMID 18678899; Srinivasan 2012, PMID 23144223) | Compound knockouts | Defines the fate-switch network | Mechanistic |
| In utero siRNA knockdown (Chen JG 2005, PMID 16314561); adult lentiviral shRNA (Clare 2017, PMID 28936162) | Knockdown | Fewer subcortical axons, altered dendrites; adult transcriptome changes linked to learning, social interaction and hyperactivity | Partial dosage reduction, closer to haploinsufficiency |
| Fezf2 conditional deletion in mTECs (Takaba 2015, PMID 26544942) | Conditional knockout | Loss of tissue-restricted antigen expression; autoimmunity | Not reflected in patients |
| Fezf2⁻/⁻ × Sod1^G86R (Burg 2020, PMID 32588450) | Compound | *"Absence of subcerebral projection neurons delayed disease onset, reduced weight loss and motor impairment"* | ALS research tool; not an NDD model |
| Zebrafish *too few* (tof^m808) (Levkowitz 2003, PMID 12469125; Jeong 2006, PMID 16549779) | Mutant | Loss of hypothalamic dopaminergic and serotonergic neurons | Conserved forebrain role; relevance to cortex is limited |
| Human ESC Fezf2-YFP reporter (Kmet 2013, PMID 23826257); human cortical organoids/chimeroids with FEZF2 shRNA (Nano 2025, PMID 40259073) | In vitro | Corticofugal neuron derivation; FEZF2 required for the deep-layer module and TSHZ3 | Human-specific developmental context. **No patient-iPSC models or variant knock-ins reported** |

- **MGI resources.** 16 Fezf2 alleles (8 targeted, 5 endonuclease-mediated, 2 transgenic, 1 gene-trapped); 31 phenotypes from 6 alleles; 48 IMSR lines ([MGI](https://www.informatics.jax.org/marker/MGI:1859823)). Related resources: IMSR, MMRRC, ZFIN.
- **Research applications.** Cortical projection-neuron fate specification, corticospinal circuit development, the dosage sensitivity of the fate network, and functional testing of patient variants (DNA binding, repression assays, NMD escape). The last of these has not been done and is the main evidence gap.

---

## Key evidence gaps
1. There is a single case series (n = 7) and no functional validation of any patient variant.
2. Heterozygous mouse phenotypes are uncharacterised.
3. ClinVar/ACMG classifications, gnomAD variant frequencies, and the OMIM, Orphanet and DECIPHER records could not be retrieved in this session.
4. The SFARI-listed variant p.Lys433Thrfs*21 (Musgrave et al.) could not be confirmed in the paper's main text.
5. There is a nomenclature discrepancy for the SPARK frameshift: c.1191del (Garber) vs c.1193del (SFARI).

## Sources
- MONDO term: [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0700369); [SAIL Concept Library](https://conceptlibrary.saildatabank.com/ontology/MONDO:0700369/)
- Garber et al. 2024: [PMC11161304](https://pmc.ncbi.nlm.nih.gov/articles/PMC11161304/); [PubMed 38425142](https://pubmed.ncbi.nlm.nih.gov/38425142/)
- Curation and gene resources: [SFARI Gene FEZF2](https://gene.sfari.org/database/human-gene/FEZF2); [G2P](https://www.ebi.ac.uk/gene2phenotype/api/gene/FEZF2/summary); [GenCC](https://thegencc.org/genes/HGNC:13506); [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:13506); [HGNC](https://rest.genenames.org/fetch/symbol/FEZF2); [UniProt Q8TBJ5](https://rest.uniprot.org/uniprotkb/search?query=gene_exact:FEZF2+AND+organism_id:9606+AND+reviewed:true); [MGI:1859823](https://www.informatics.jax.org/marker/MGI:1859823); [Alliance orthologs](https://www.alliancegenome.org/api/gene/HGNC:13506/orthologs?limit=50); [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000153266-FEZF2); [ClinicalTrials.gov API](https://clinicaltrials.gov/api/v2/studies?query.term=FEZF2)
- Preprint and other human or in vitro studies: [Bensaid et al. bioRxiv 2019](https://www.biorxiv.org/content/10.1101/759480v1); [Kmet 2013, PMC3691138](https://pmc.ncbi.nlm.nih.gov/articles/PMC3691138/)
- Zebrafish: [Levkowitz 2003, Nat Neurosci](https://link.springer.com/article/10.1038/nn979)
- Primary literature abstracts were retrieved via the Europe PMC REST API: PMIDs 16157277, 16284245, 16314561, 15188439, 18678899, 21228164, 23144223, 34161768, 24997765, 20953195, 22678282, 26544942, 28936162, 32588450, 12469125, 16549779, 24913420, 40259073, 40756852, 27431290, 31452935, 22495306, 19404256, 30140195, 26075115, 23949945, 25193415.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 34 |
| On topic | 13 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 100 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 36 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 13 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001256` (1 mention) - the report calls it "Mild ID"; HP calls it **Mild intellectual disability**
- `HP:0002311` (1 mention) - the report calls it "closest term"; HP calls it **Incoordination**
- `HP:0001999` (1 mention) - the report calls it "closest"; HP calls it **Abnormal facial shape**
- `NCIT:C137913` (1 mention) - the report calls it "Brain MRI is typically normal"; NCIT calls it **Magnetic Resonance Imaging of the Brain with and without Contrast**
- `NCIT:C121351` (1 mention) - the report calls it "Case 1"; NCIT calls it **Occupational Therapy**
- `NCIT:C15302` (1 mention) - the report calls it "Case 1"; NCIT calls it **Physical Therapy**
- `NCIT:C159269` (1 mention) - the report calls it "Cases 1 and 3"; NCIT calls it **Special Education**
- `NCIT:C15184` (1 mention) - the report calls it "General ASD care (not specifically reported)"; NCIT calls it **Behavioral Intervention**
- `NCIT:C29536` (1 mention) - the report calls it "Case 2: EEG epileptiform discharges; "some behavioral improvement"; NCIT calls it **Valproic Acid**
- `NCIT:C29416` (1 mention) - the report calls it "Case 2: discontinued over concern about precocious puberty"; NCIT calls it **Risperidone**
- `NCIT:C47403` (1 mention) - the report calls it "Case 2: at night for sleep difficulties"; NCIT calls it **Aripiprazole**
- `NCIT:C62045` (1 mention) - the report calls it "ADHD per standard care; **not reported** in FEZF2 patients"; NCIT calls it **Methylphenidate**
- `NCIT:C15240` (1 mention) - the report calls it "All families"; NCIT calls it **Genetic Counseling**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0002342` (1 mention) - the report calls it "Moderate ID"; HP calls it **Moderate intellectual disability**, and lists "Moderate mental deficiency" among its other names
- `HP:0000750` (1 mention) - the report calls it "Delayed speech and language (sign)"; HP calls it **Delayed speech and language development**
- `HP:0011185` (1 mention) - the report calls it "EEG with focal epileptiform discharges (lab/EP)"; HP calls it **EEG with focal epileptiform discharges**
- `HP:0002591` (1 mention) - the report calls it "Polyphagia / hyperphagia"; HP calls it **Polyphagia**, and lists "Hyperphagia" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`, `RGD`.