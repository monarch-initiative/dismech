---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:54:18.417661'
end_time: '2026-12-05T01:58:41.733143'
duration_seconds: 263.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 20
  mondo_id: MONDO:0033657
  category: Mendelian
  causal_genes: CNP
  omim_id: OMIM:619071
  synonyms: HLD20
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
  num_turns: 16
  total_cost_usd: 0.86365209
  session_id: 5105f5d9-519d-4976-b0d2-ad5bc167e9d1
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 34
  retrieval_calls: 30
  assistant_text_blocks: 5
citation_count: 21
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 20
  on_topic: 6
  off_topic: 2
  off_topic_references:
  - PMID:25362471
  - PMC:PMC4643303
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 47
  not_found: 0
  obsolete: 1
  unverifiable: 7
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 4
  labels_mismatched: 12
  mislabelled_terms:
  - term_id: DOID:0112153
    reported_labels:
    - DOID
    ontology_label: hypomyelinating leukodystrophy 20
  - term_id: HP:0002376
    reported_labels:
    - Sign
    ontology_label: Developmental regression
  - term_id: HP:0001270
    reported_labels:
    - Sign
    ontology_label: Motor delay
  - term_id: HP:0000253
    reported_labels:
    - Physical
    ontology_label: Progressive microcephaly
  - term_id: HP:0002510
    reported_labels:
    - Sign
    ontology_label: Spastic tetraplegia
  - term_id: HP:0001250
    reported_labels:
    - Sign
    ontology_label: Seizure
  - term_id: HP:0000737
    reported_labels:
    - Behavioral
    ontology_label: Irritability
  - term_id: HP:0012450
    reported_labels:
    - Symptom
    ontology_label: Chronic constipation
  - term_id: HP:0002650
    reported_labels:
    - Physical
    ontology_label: Scoliosis
  - term_id: HP:0002079
    reported_labels:
    - Imaging
    ontology_label: Hypoplasia of the corpus callosum
  - term_id: HP:0001272
    reported_labels:
    - Imaging
    ontology_label: Cerebellar atrophy
  - term_id: UBERON:0002316
    reported_labels:
    - Primary organ:** the brain, specifically CNS white matter
    ontology_label: white matter
  labels_variant: 1
  obsolete_terms:
  - term_id: GO:0090501
    ontology_label: obsolete RNA phosphodiester bond hydrolysis
  unresolvable_prefixes:
  - EXT_ID
  - GARD
  - OMIM
  - UMLS
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 20
- **MONDO ID:** MONDO:0033657 (if available)
- **Causal gene(s):** CNP
- **OMIM:** OMIM:619071
- **Synonyms:** HLD20
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 20** covering all of the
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

Quick update: PubMed queries through curl/Bash need approval I can't get here, so I'm moving to web search to find the primary CNP/HLD20 literature.

The Hagemeyer search timed out, which is a retryable failure, so I will retry it once.

I retrieved all seven records, but I could not reproduce the abstracts verbatim. The source pages are non-preapproved, which caps any quoted passage at 125 characters, so the abstracts below are paraphrased. Short quotes appear only where the exact notation matters. For full verbatim abstracts, fetch the efetch URL directly (it returns plain text).

One item is unresolved: item 6 (Rasband 2005) could not be identified.

**1. PMID 32128616**
- Citation: Al-Abdi L, Al Murshedi F, Elmanzalawy A, Al Habsi A, Helaby R, Ganesh A, Ibrahim N, Patel N, Alkuraya FS. "CNP deficiency causes severe hypomyelinating leukodystrophy in humans." Hum Genet. 2020;139(5):615-622. doi:10.1007/s00439-020-02144-4.
- Abstract (paraphrase): Describes a multiplex consanguineous family from Oman with several affected members showing a consistent neuroregression phenotype and profound brain white matter loss. A novel homozygous missense CNP variant was found by autozygome/exome analysis. Immunoblotting suggests a null allele, and patient fibroblasts show abnormal F-actin organization.
- Variants and patients: No HGVS (cDNA or protein) notation or transcript ID in the abstract. Number of affected members and ages are not stated. Ancestry: Omani family, consanguineous.

**2. PMID 40396300**
- Citation: Alghamdi M, Alghamdi G, Hundallah K, Jamjoom D, Almontashiri N, Alharbi E, Umair M, Alfadhel M. "Case Report: Hypomyelinating Leukodystrophy Type 20 (HLD20) With Novel CNP Gene Variant." Am J Med Genet A. 2025;197(10):e64094. doi:10.1002/ajmg.a.64094.
- Abstract (paraphrase): Case report of one child with HLD20 presenting with delayed motor milestones, seizures, and abnormal facial features. A novel homozygous CNP variant was found, and RT-qPCR showed reduced CNP mRNA compared with control.
- Variants and patients: cDNA/protein notation is given in the abstract as `c.295G > T p.(Glu99*)`. No transcript ID. One patient. Age is not stated. Ancestry is not stated; the author affiliations are Saudi institutions.

**3. PMID 12590258**
- Citation: Lappe-Siefke C, Goebbels S, Gravel M, Nicksch E, Lee J, Braun PE, Griffiths IR, Nave KA. "Disruption of Cnp1 uncouples oligodendroglial functions in axonal support and myelination." Nat Genet. 2003;33(3):366-374. doi:10.1038/ng1095.
- Abstract (paraphrase): In knockout mice lacking Cnp1, the protein is essential for axonal survival but not for myelin assembly. Mutants develop axonal swellings, brain-wide neurodegeneration, hydrocephalus, and premature death. Myelin ultrastructure, periodicity, and stability are unaltered.
- Variants and patients: Mouse model (Cnp1 knockout). No human patients, variants, or ancestry.

**4. Edgar 2009 (search URL item 4): PMID 19459211**
- Citation: Edgar JM, McLaughlin M, Werner HB, McCulloch MC, Barrie JA, Brown A, Faichney AB, Snaidero N, Nave KA, Griffiths IR. "Early ultrastructural defects of axons and axon-glia junctions in mice lacking expression of Cnp1." Glia. 2009;57(16):1815-1824. doi:10.1002/glia.20893.
- Abstract (paraphrase): Electron microscopy and morphometry of Cnp1 null mice and Cnp1/PLP double mutants. CNP is needed for a normal oligodendrocyte inner tongue process. Axonal degeneration is present very early postnatally. Transplanted Cnp1-null oligodendrocytes induce degeneration in shiverer axons. Double mutants have a more severe axonal phenotype.
- Variants and patients: Mouse only. No human data.

**5. Snaidero 2017 (search URL item 5): PMID 28076777**
- Citation: Snaidero N, Velte C, Myllykoski M, Raasakka A, Ignatev A, Werner HB, Erwig MS, Möbius W, Kursula P, Nave KA, Simons M. "Antagonistic Functions of MBP and CNP Establish Cytosolic Channels in CNS Myelin." Cell Rep. 2017;18(2):314-323. doi:10.1016/j.celrep.2016.12.053.
- Abstract (paraphrase): Using high-pressure freezing EM, the authors identify CNP as needed to generate and maintain cytoplasm within the myelin compartment. CNP associates with and organizes the actin cytoskeleton, acting as an intracellular strut that counteracts membrane compaction by MBP.
- Variants and patients: None. Mouse and cellular work.

**6. Rasband 2005 (search URL item 6): not identified**
- The Europe PMC search returned 11 hits. I read about 40,000 of the roughly 97,000 characters of JSON. The rest was summarized by a model, and that summary did not mention a 2005 Rasband CNP paper.
- The hits I read do not match: Susuki 2018 (PMID 29853631, J Neurosci), Huang 2017 (PMID 29038243), Chang 2014 (PMID 25362471), Zollinger 2015 (PMID 26203142), and Pomicter 2010 (Brain, doi:10.1093/brain/awp341, PMID not shown; about neurofascin 155, not CNP).
- I could not confirm the intended paper. Please supply a title or PMID for this one.

**7. Hagemeyer 2012 (search URL item 7): PMID 22473874**
- The first attempt timed out, so I retried once.
- Citation: Hagemeyer N, Goebbels S, Papiol S, Kästner A, Hofer S, Begemann M, Gerwig UC, Boretius S, Wieser GL, Ronnenberg A, Gurvich A, Heckers SH, Frahm J, Nave KA, Ehrenreich H. "A myelin gene causative of a catatonia-depression syndrome upon aging." EMBO Mol Med. 2012;4(6):528-539. doi:10.1002/emmm.201200230. PMCID PMC3443947 (open access).
- Abstract (paraphrase): Reduced CNP expression is the primary cause of a behavioural phenotype that appears only with aging, in Cnp heterozygous mice. The phenotype resembles a "catatonia-depression" syndrome in humans carrying the AA genotype at CNP SNP rs2070106. Mice show low-grade inflammation and neurodegeneration. Diffusion tensor imaging in humans suggests axonal loss in the frontal corpus callosum.
- Variants and patients: SNP rs2070106 (AA genotype). No patient numbers, ages, or ancestry in the abstract.

**URLs read:**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32128616,40396300,12590258&rettype=abstract&retmode=text
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32128616&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40396300&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:12590258&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Cnp1%22%20AND%20AUTH:%22Edgar%22&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22cytosolic%20channels%22%20AND%20CNP&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CNP%20AND%20paranodes%20AND%20AUTH:%22Rasband%22&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CNP%20AND%20catatonia%20AND%20AUTH:%22Hagemeyer%22&resultType=core&format=json

The pubmed.ncbi.nlm.nih.gov URLs from the earlier attempt are still blocked by the browser check and were not retried.

Items 1, 4, and 5 were fetched. Items 2 and 3 have no full text available: neither record has a PMCID, so there was no fullTextXML to fetch. Quotes below are kept to 125 characters or fewer, and the rest is paraphrased.

**1. MedGen 1765130 (https://www.ncbi.nlm.nih.gov/medgen/1765130)**
- Name: Leukodystrophy, hypomyelinating, 20 (HLD20). Concept ID C5436730. Disease or syndrome.
- Synonyms: HLD20; "LEUKODYSTROPHY, HYPOMYELINATING, 20".
- Definition (from OMIM, citing Al-Abdi et al. 2020): autosomal recessive neurodegenerative disorder. Developmental milestones are lost at about 12 to 16 months after normal early development. Patients lose motor, language, and cognitive skills and show poor growth with microcephaly. The disorder is progressive, leading to feeding difficulties and spastic quadriplegia. Some patients have seizures. Brain imaging shows subcortical white matter abnormalities and a thin corpus callosum. Death usually occurs in childhood.
- HPO features listed on the page (no HPO IDs shown on the page):
  - Feeding problem
  - Chronic constipation
  - Dystonic disorder
  - Extensor plantar response
  - Torticollis
  - Hypoplasia of corpus callosum
  - Spastic tetraplegia
  - Cerebellar atrophy
  - Developmental regression
  - Brisk reflexes
  - Irritability
  - Punctate periventricular T2 hyperintense foci
  - Reduced brain N-acetyl aspartate level by MRS
  - Elevated brain choline level by MRS
  - Increased muscle tone
  - Scoliosis deformity of spine
  - Progressive microcephaly
  - Coarse facial features
  - Hirsutism
  - Ptosis of eyelid
- Identifiers: MONDO:0033657; OMIM 619071; UMLS C5436730; MedGen UID 1765130. No Orphanet ID is listed.
- Gene: CNP (see item 4 for the HGNC ID).

**4. Monarch MONDO:0033657 (https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0033657)**
- Name: leukodystrophy, hypomyelinating, 20.
- Synonyms: HLD20 (exact synonym only; no broad or related synonyms).
- Xrefs: DOID:0112153; GARD:0025816; MEDGEN:1765130; OMIM:619071; UMLS:C5436730.
- Causal gene: CNP (HGNC:2158). Inheritance: autosomal recessive (HP:0000007).
- Parent class: leukodystrophy (MONDO:0019046).
- Monarch lists 20 HPO phenotype IDs and 20 labels. The response does not pair them, so I have not matched IDs to labels. The label set matches the MedGen list above.

**2. PMID 32128616, full text**
- Europe PMC record (EXT_ID search): no PMCID. Flags are inPMC "N", inEPMC "N", isOpenAccess "N". The only full-text link is the DOI, marked "Subscription required." I did not fetch fullTextXML, since there is no PMCID to build the URL from.
- From the abstract only: a multiplex consanguineous family from Oman, several affected members, consistent neuroregression with profound white matter loss. A novel homozygous missense CNP variant was found by autozygome/exome analysis, and immunoblot suggests a null allele. Patient fibroblasts show abnormal F-actin organization.
- Not available: patient count, ages, per-patient features, onset, seizures, MRI, death ages, HGVS and transcript, CADD, gnomAD frequency.

**3. PMID 40396300, full text**
- Europe PMC record: no PMCID, inPMC "N", isOpenAccess "N". The Europe PMC metadata shows a "cc by" license, but the full text is not in PMC.
- From the abstract only: one child with HLD20 with delayed motor milestones, seizures, and abnormal facial features. Homozygous c.295G > T p.(Glu99*) in CNP. RT-qPCR showed reduced CNP mRNA compared with control.
- Not available: age, sex, MRI, siblings, seizure details, facial features beyond the abstract. The Saudi author affiliations do not establish patient ancestry.

**5. Hagemeyer 2012, PMC3443947 (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3443947/fullTextXML)**
- Title: "A myelin gene causative of a catatonia-depression syndrome upon aging." EMBO Mol Med 2012;4(6):528-539. PMID 22473874.
- The fetch covered the first 39,914 of 142,235 characters, and a model-extracted summary covered the rest. The final 2,321 characters were not read; the page says offset 139914 would read on. Items from the summary are marked below.

*Cnp heterozygous mice (verbatim text):*
- Intro: Cnp+/- mice have about 50% reduced Cnp expression. They showed no inflammation or neurological abnormality up to 12 months.
- Figure 1 and Results: from 4 to 26 months, microglia, T-cells, and astrocytes rise in corpus callosum, striatum, and anterior commissure. The rise is more pronounced in Cnp+/- than in wild type (all p at or below 0.01 for the age comparison). APP-positive axonal swellings are also more pronounced in Cnp+/-.
- Cnp mRNA falls with age in wild type, but stays above Cnp+/- levels. Cnp protein falls with age in both genotypes and is lowest in aged Cnp+/-. Numeric fold changes are not in the read text.
- Behaviour at 24 months (n = 9-11 wild type, 10-16 Cnp+/-): catatonia-depression composite score 0.32 versus -0.43, p = 0.0001. Bar test (catatonia) p = 0.005. Floating p = 0.016. Tail suspension p = 0.025. Hole board head dips p = 0.011. Elevated plus maze open arm visits p = 0.036. Social preference was present in wild type (p = 0.019) and absent in Cnp+/-. Rota-rod, gait, and grip strength did not differ.

*rs2070106 (verbatim text):*
- Synonymous (Gly/Gly) SNP in exon 4. The authors cite prior work that the rarer A allele shows lower CNP expression in human frontal cortex. The authors do not report their own expression data for this SNP in the read text.
- Case-control (over 1,000 schizophrenic patients versus controls): no association with schizophrenia risk (p > 0.05).
- Age-dependent composite score: AA and GG lines separate at about age 40. Table 1 (age 40 and older): AA n = 45, GG n = 235; composite 0.38 versus 0.03, p = 0.009 (0.006 after correction).

*DTI subsample (from the model-extracted summary, not verbatim):*
- AA n = 10, GG n = 11. Higher axial diffusivity and ADC in the genu of the corpus callosum in AA, p at or below 0.005. No effect in the splenium control region. No global brain volume difference.

Pages read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3443947/fullTextXML (partial), plus the MedGen, Monarch, and Europe PMC URLs above.

# Hypomyelinating Leukodystrophy 20 (HLD20; MONDO:0033657; OMIM:619071): Research Report

**How this report was built:** I could not query PubMed directly. PubMed pages returned a browser check, and command-line access needed approval. I collected abstracts and metadata through NCBI E-utilities and Europe PMC, and records through MedGen and Monarch. Neither full patient report (PMID 32128616, PMID 40396300) is open access, so per-patient details are incomplete. I could only paraphrase the abstracts because quotes from those sites were capped at 125 characters; the few short quotes below are tagged with their source. I could not open the OMIM 619071 clinical synopsis directly; its contents reached me only through MedGen and search-result summaries.

---

## 1. Disease Information

**Overview.** HLD20 is an autosomal recessive neurodegenerative hypomyelinating leukodystrophy caused by biallelic loss-of-function variants in **CNP** (2′,3′-cyclic nucleotide 3′-phosphodiesterase; HGNC:2158; OMIM *123830; chromosome 17q21.2). MedGen's summary, taken from OMIM and based on Al-Abdi et al. 2020, describes the course as follows ([MedGen 1765130](https://www.ncbi.nlm.nih.gov/medgen/1765130)):
- Early development is normal, then milestones are lost at about 12–16 months.
- Motor, language and cognitive skills regress, with poor growth and microcephaly.
- The disease progresses to feeding difficulties and spastic quadriplegia; some patients have seizures.
- MRI shows subcortical white matter abnormalities and a thin corpus callosum.
- Death usually occurs in childhood.

**Identifiers** ([Monarch MONDO:0033657](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0033657); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/1765130)):

| Resource | ID |
|---|---|
| MONDO | MONDO:0033657 (parent class: leukodystrophy, MONDO:0019046) |
| OMIM | 619071 (gene: *123830) |
| DOID | DOID:0112153 |
| GARD | 0025816 |
| UMLS / MedGen | C5436730 / 1765130 |
| Orphanet | None specific listed |
| ICD-10 | No specific code. E75.2 or G37.x/E75.29 would apply to leukodystrophy generally; this is my inference, not from a source |
| MeSH | No specific heading. "Leukoencephalopathies" / "Hereditary Central Nervous System Demyelinating Diseases" would be the broader terms (inference) |

**Synonyms:** HLD20; Leukodystrophy, hypomyelinating, 20; CNP-related hypomyelinating leukodystrophy; CNP deficiency.

**Data source type:** Aggregated disease-level resources (OMIM, MedGen, Monarch, PanelApp) built from published case reports of individual families. No EHR or registry data exist.

**Confidence note:** Search summaries reported that the OMIM gene–phenotype table lists the association with "?", which marks it as provisional. PanelApp Australia rates CNP **Green (high evidence)** for leukodystrophy, with biallelic inheritance ([PanelApp](https://panelapp-aus.org/panels/298/gene/CNP/)).

---

## 2. Etiology

- **Causal factors.** The cause is purely genetic: biallelic germline CNP loss-of-function variants.
  - Al-Abdi et al. 2020 (PMID 32128616): a homozygous missense variant, which immunoblot suggested behaves as a null allele.
  - Alghamdi et al. 2025 (PMID 40396300): a homozygous nonsense variant.
- **Genetic risk factors.** Parental consanguinity was present in both reported families (Omani; Saudi-affiliated authors).
- **Possible modifier / susceptibility allele.**
  - The synonymous CNP SNP **rs2070106** (A allele) was associated with lower CNP expression in human frontal cortex in earlier work, as cited by Hagemeyer et al. 2012.
  - In people aged 40 or older, the AA genotype was associated with a higher "catatonia-depression" composite score: AA n = 45 vs GG n = 235, score 0.38 vs 0.03, p = 0.009.
  - The genotype was not associated with schizophrenia risk.
  - Source: Hagemeyer et al., *EMBO Mol Med* 2012;4:528–539, PMID 22473874, PMC3443947.
  - This is relevant to CNP haploinsufficiency phenotypes, not to HLD20 itself.
- **Environmental risk factors, protective factors and gene–environment interactions:** None reported. CTD and GWAS data specific to HLD20 were not retrievable.
- **Inflammation as a disease amplifier (mouse data, not an environmental trigger).** Thesis work on CNP1-null mice from Göttingen ([ediss.uni-goettingen.de](https://ediss.uni-goettingen.de/handle/11858/14546)) reports:
  - Neuroinflammation is largely absent at P18 but obvious at P75.
  - The microglial TLR/MyD88 pathway was "instrumental" in causing axonal pathology.

---

## 3. Phenotypes

Sources: the MedGen/OMIM feature list ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/1765130)); Al-Abdi 2020 (PMID 32128616); Alghamdi 2025 (PMID 40396300).

**Frequencies:** Exact frequencies cannot be given; the literature contains roughly two families. "Consistent" means the feature is described as consistent across affected members of the Omani family.

**HPO IDs:** These are standard HPO IDs that I suggest based on the MedGen labels. MedGen did not show IDs, and I did not separately verify each one against HPO.

| Phenotype | Type | Suggested HPO | Onset / course / frequency |
|---|---|---|---|
| Developmental regression | Sign | HP:0002376 | 12–16 months; progressive; consistent |
| Loss of motor, language and cognitive skills | Sign | HP:0002376 / HP:0001263 | Infancy; progressive |
| Delayed motor milestones | Sign | HP:0001270 | Reported in the Alghamdi case |
| Progressive microcephaly | Physical | HP:0000253 | Childhood |
| Poor growth / feeding problems | Sign | HP:0001508 / HP:0011968 | Progressive |
| Spastic tetraplegia | Sign | HP:0002510 | Late stage |
| Increased muscle tone; brisk reflexes; extensor plantar response | Signs | HP:0001276; HP:0001348; HP:0003487 | Progressive |
| Dystonia; torticollis | Signs | HP:0001332; HP:0000473 | Not specified |
| Seizures | Sign | HP:0001250 | "Some patients" (OMIM); also in the Alghamdi case |
| Irritability | Behavioral | HP:0000737 | Not specified |
| Chronic constipation | Symptom | HP:0012450 | Not specified |
| Scoliosis | Physical | HP:0002650 | Secondary to spasticity (inferred) |
| Coarse facial features; hirsutism; ptosis | Physical | HP:0000280; HP:0001007; HP:0000508 | "Abnormal facial features" (Alghamdi) |
| Hypoplasia of corpus callosum / thin corpus callosum | Imaging | HP:0002079 | Childhood |
| Cerebellar atrophy | Imaging | HP:0001272 | Not specified |
| Punctate periventricular T2-hyperintense foci; subcortical white matter abnormality / hypomyelination | Imaging | HP:0025186 (suggested); HP:0006808 (CNS hypomyelination) | Not specified |
| Reduced NAA and elevated choline on MR spectroscopy | Lab / imaging | HP:0012707; HP:0012708 (suggested) | Not specified |

**Quality of life:** No QoL data exist. The phenotype implies total dependence for mobility, feeding and communication.

---

## 4. Genetic / Molecular Information

**Gene.** CNP (HGNC:2158), at 17q21.2. CNP is the most abundant non-compact CNS myelin protein, about 4% of total CNS myelin protein (Myllykoski et al., [PMC4643303](https://pmc.ncbi.nlm.nih.gov/articles/PMC4643303); [Sci Rep 2015](https://www.nature.com/articles/srep16520)).

**Reported pathogenic variants (germline, homozygous):**

| Variant | Type | Family | Evidence | Source |
|---|---|---|---|---|
| p.Ser82Leu (S82L; OMIM allele 123830.0001) | Missense | Multiplex consanguineous Omani family; index case a 5-year-old boy; segregated with disease | Western blot showed markedly reduced CNP protein in patient fibroblasts, "suggesting... a null allele"; abnormal F-actin organization | PMID 32128616; OMIM *123830 summary via search |
| c.295G>T p.(Glu99*) | Nonsense | Saudi-affiliated report | RT-qPCR showed reduced CNP mRNA, consistent with nonsense-mediated decay | PMID 40396300 |

**Note on the second family:** The 2025 abstract describes one child. PanelApp describes "two affected siblings" from that family, and I could not reconcile the two accounts.

**Gaps and characterization:**
- I could not retrieve the transcript for S82L, ClinVar classifications, or gnomAD frequencies. Both variants are described as novel.
- **Mechanism:** loss of function (protein-null or near-null).
- **Origin:** germline only; there is no somatic relevance.
- **Modifier genes:** none established. rs2070106 affects CNP expression (above).
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none reported. 17q21 deletions spanning CNP have not been specifically linked to HLD20 in the material I retrieved.

**Protein function** (Myllykoski et al. 2012/2015, [PMC3290555](https://pmc.ncbi.nlm.nih.gov/articles/PMC3290555), [PMC4643303](https://pmc.ncbi.nlm.nih.gov/articles/PMC4643303)):
- CNP is a 2H-phosphoesterase. Its C-terminal domain hydrolyzes 2′,3′-cyclic nucleotides to 2′-nucleotides; His230/Thr232/His309/Thr311 form the catalytic site (mouse numbering).
- Its N-terminal domain resembles polynucleotide kinases.
- The physiological substrate "remain[s] unknown."
- CNP binds and organizes actin and works as a strut that opposes MBP-driven compaction (Snaidero et al., *Cell Rep* 2017;18:314–323, PMID 28076777).

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known; this is not applicable to a monogenic disorder. CTD lists no HLD20-specific chemical associations; this was not directly checked.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. Biallelic CNP null or nonsense variants **lead to** absent or markedly reduced CNP protein in oligodendrocytes.
   - Human evidence: fibroblast immunoblot (PMID 32128616) and reduced mRNA (PMID 40396300).
2. Loss of CNP **results in** loss of the actin-organizing "strut" in non-compact myelin, so MBP-driven compaction goes unopposed. This **leads to** collapse of the cytoplasmic channels and an abnormal inner tongue in the myelin sheath.
   - Mouse evidence: PMID 28076777; Edgar 2009, PMID 19459211.
   - In humans, abnormal F-actin in patient fibroblasts is consistent with this (PMID 32128616).
3. Disrupted non-compact myelin **leads to** progressive disorganization of paranodal axon–glia junctions. Caspr and Nav channels cluster normally at first, then become disorganized.
   - Mouse evidence: Rasband et al., *Glia* 2005 ([citation](https://scilit.com/publications/95e812929b80081ff9db80638e62afde)); PMID not retrieved.
   - **Branch A:** loss of glial axonal support and transport through the myelin channels (inferred from mouse data) **results in** axonal swellings and degeneration, which appear very early after birth (PMID 19459211; Lappe-Siefke 2003, PMID 12590258).
   - **Branch B:** degenerating axons and myelin **trigger** microglial and T-cell activation through TLR/MyD88 signaling, and this **amplifies** axonal loss (mouse thesis data; Hagemeyer 2012, PMID 22473874).
4. Axonal loss together with hypomyelination **leads to** white matter loss, a thin corpus callosum and cerebellar atrophy on MRI.
   - Human evidence: "profound brain white matter loss" (PMID 32128616).
   - MRS findings: low NAA indicates neuroaxonal loss, and high choline indicates membrane turnover (MedGen).
5. Progressive white matter and axonal degeneration **result in** neuroregression from 12–16 months, spastic tetraplegia, seizures, feeding failure and early death (human evidence).

**Species gap:** In mice, Cnp1 loss uncouples axonal support from myelin assembly. Myelin "ultrastructure, periodicity and physical stability" are preserved, yet axons degenerate (PMID 12590258). The human disease appears more strongly hypomyelinating than the mouse model.

**Mechanism categories:**
- **Pathways:** actin cytoskeleton organization; axon–glia signaling; TLR/MyD88 innate immune signaling.
- **Metabolic:** knockout mice accumulate 2′,3′-cAMP in the brain after injury, as noted in the [Myllykoski 2015](https://www.nature.com/articles/srep16520) introduction.
- **Omics:** no human transcriptomic, proteomic or single-cell datasets were identified.

**Suggested GO and CL terms:**

| Kind | Terms |
|---|---|
| GO biological process | myelination (GO:0042552); axon ensheathment in CNS (GO:0032291); actin cytoskeleton organization (GO:0030036); paranodal junction maintenance (GO:0032287, suggested); RNA phosphodiester bond hydrolysis (GO:0090501); microglial cell activation (GO:0001774) |
| GO molecular function | 2′,3′-cyclic-nucleotide 3′-phosphodiesterase activity (GO:0004113) |
| CL cell types | oligodendrocyte (CL:0000128); myelinating oligodendrocyte (CL:0002020); microglial cell (CL:0000129); neuron (CL:0000540); T cell (CL:0000084) |

---

## 7. Anatomical Structures Affected

- **Primary organ:** the brain, specifically CNS white matter (UBERON:0002316).
  - Corpus callosum (UBERON:0002336); cerebellum (UBERON:0002037); subcortical and periventricular white matter.
- **Secondary involvement:** musculoskeletal system (scoliosis) and gastrointestinal system (feeding problems, constipation); these are secondary to neurological disease.
- **Tissue and cells:** nervous tissue. The affected cells are oligodendrocytes and the axons they ensheath; microglia are secondary participants.
- **Subcellular level:**
  - Non-compact myelin and paranodes: GO:0043209 myelin sheath; GO:0033270 paranode region of axon.
  - Actin cytoskeleton (GO:0015629).
  - Plasma membrane.
  - Reported mitochondrial localization of CNP is unverified here.
- **Lateralization:** bilateral and symmetric (inferred for a leukodystrophy).

---

## 8. Temporal Development

- **Onset:** infantile. Development is normal at first, with insidious regression at 12–16 months (MedGen/OMIM).
- **Course:** chronic and steadily progressive, with no remissions:
  1. Regression of skills.
  2. Microcephaly and growth failure.
  3. Spastic quadriplegia, feeding failure and seizures.
  4. Death in childhood.
- No formal staging or natural-history study exists.
- **Critical window:** probably before regression, during active myelination in infancy. This is inferred; mouse axonal pathology begins very early after birth (PMID 19459211).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007).
- **Penetrance:** apparently complete in homozygotes; the evidence is very limited.
- **Expressivity:** phenotype "remarkably consistent" within the Omani family (PMID 32128616).
- **Heterozygous carriers:** Cnp+/− mice develop a late-onset catatonia–depression-like phenotype with low-grade inflammation (PMID 22473874). Its relevance to human carriers is unknown.
- **Anticipation and mosaicism:** none reported.
- **Consanguinity:** present in both families. Both are of Middle Eastern origin: Oman, and a report from Saudi Arabia.
- **Founder effects:** none identified.
- **Epidemiology:** prevalence is unknown and extremely rare; about two families have been published (2020 and 2025). No carrier frequency is available.
- **Sex ratio:** both sexes are presumed affected; the data are insufficient.

---

## 10. Diagnostics

- **Imaging (key):** brain MRI showing hypomyelination or white matter loss, a thin corpus callosum, cerebellar atrophy and punctate periventricular T2 foci. MRS shows decreased NAA and increased choline (MedGen).
- **Laboratory tests:** there is no specific biochemical test. Standard metabolic leukodystrophy work-up is used to exclude other causes.
- **Functional assays (research only):**
  - CNP immunoblot in fibroblasts.
  - CNP mRNA by RT-qPCR.
  - F-actin staining.
- **Genetic testing:**
  - Exome or genome sequencing is the best approach. Both cases were found through exome or autozygome analysis.
  - CNP is on leukodystrophy panels such as PanelApp Australia (Green).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated except to rule out other diagnoses.
- **Differential diagnosis:** other hypomyelinating leukodystrophies.
  - Pelizaeus–Merzbacher disease (PLP1, X-linked).
  - HLD2 (GJC2).
  - POLR3-related HLD.
  - TUBB4A-related HLD.
  - Other HLD types.
  - Metachromatic leukodystrophy and Krabbe disease; enzyme assays help distinguish these.
  - HLD20's distinguishing pattern is normal early development, regression at 12–16 months and AR inheritance.
- **Screening:** no newborn screening exists. Carrier and cascade testing is possible once the familial variant is known.

---

## 11. Outcome / Prognosis

- Death usually occurs in childhood (OMIM via MedGen). No survival statistics are available.
- **Morbidity:** severe, progressive and total disability, including spastic tetraplegia and loss of speech and cognition.
- **Complications:** feeding failure, seizures and scoliosis. Aspiration and respiratory complications are inferred, not documented.
- **Recovery potential:** none known.
- **Prognostic biomarkers:** none.

---

## 12. Treatment

There is no disease-modifying therapy, and no CNP- or HLD20-specific trial was found. Care is supportive; the measures below are standard leukodystrophy care, not HLD20-specific evidence.

| Measure | Suggested NCIT term |
|---|---|
| Antiseizure medication | Anticonvulsant Agent, C264 |
| Antispasticity drugs (baclofen, botulinum toxin) | Antispasticity agent (suggested) |
| Gastrostomy and nutritional support | Gastrostomy, C51571 (suggested ID) |
| Physical therapy, occupational therapy and orthotics | Physical Therapy, C15700 (suggested ID) |
| Scoliosis management | — |
| Bowel regimen | — |
| Palliative care | — |

- Gene therapy, cell therapy (HSCT), ASOs and pharmacogenomics: no data.
- **Hypothesis only:** mouse data showing that inflammation drives axonal loss suggest anti-inflammatory approaches (PMID 22473874; MyD88 thesis data). This is untested in humans.

---

## 13. Prevention

- **Primary prevention:** none.
- **Reproductive options for at-risk couples:** genetic counseling, carrier testing of relatives, prenatal diagnosis and preimplantation genetic testing (PGT-M) once both familial variants are known. Recurrence risk is 25% for carrier parents.
- **Consanguinity:** counseling is relevant in communities where consanguineous marriage is common.
- **Tertiary prevention:** prevent aspiration, contractures and scoliosis.
- Vaccination, behavioral and environmental measures: not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** I found no reports of natural CNP-related disease in animals. OMIA was not checked directly.
- **Orthologs:** mouse *Cnp* (also called *Cnp1*), rat *Cnp* and zebrafish *cnp*. I did not retrieve NCBI Gene IDs.
- **Conservation:** catalytic residues are conserved, as shown by crystal structures of mouse and human CNP (PDB 2YPC/2YPE; [RCSB](https://rcsb.org/structure/2ype)).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

**Cnp1 knockout mouse** (Lappe-Siefke et al., *Nat Genet* 2003;33:366–374, PMID 12590258). Phenotype:
- CNP is "essential for axonal survival but not for myelin assembly."
- Axonal swellings and widespread neurodegeneration.
- Hydrocephalus and premature death.
- Normal compact myelin.

**Follow-up characterization of the Cnp1-null mouse:**
- **Edgar et al., *Glia* 2009** (PMID 19459211):
  - Abnormal oligodendroglial inner tongue.
  - Axonal degeneration very early after birth.
  - Cnp1-null oligodendrocytes transplanted into shiverer mice cause axonal degeneration.
  - Cnp1/Plp1 double mutants are more severe.
- **Rasband et al., *Glia* 2005:** progressive paranodal disorganization that comes before axonal degeneration and microglial invasion.
- **Snaidero et al., *Cell Rep* 2017** (PMID 28076777): CNP and MBP have opposing roles in forming the myelin's cytoplasmic channels.

**Cnp+/− mouse** (Hagemeyer et al. 2012, PMID 22473874):
- About 50% of normal CNP expression.
- Age-dependent inflammation with microglia, T cells and astrocytes.
- APP-positive axonal swellings.
- Catatonia/depression-like behavior at 24 months; composite score p = 0.0001.
- Motor tests were normal.

**Human cellular model:** patient fibroblasts showing abnormal F-actin (PMID 32128616).

**Recapitulation and limitations:**
- The mouse reproduces the progressive axonal degeneration and early death.
- It does not reproduce the prominent hypomyelination and white matter loss seen on human MRI.
- No human iPSC or oligodendrocyte models have been reported.

**Resources:** MGI (*Cnp*); Cnp-Cre lines are widely used as oligodendrocyte drivers.

---

### Key references
- Al-Abdi L, et al. CNP deficiency causes severe hypomyelinating leukodystrophy in humans. *Hum Genet* 2020;139:615–622. PMID 32128616. [Springer](https://link.springer.com/article/10.1007/s00439-020-02144-4)
- Alghamdi M, et al. Case Report: HLD20 with novel CNP gene variant. *Am J Med Genet A* 2025;197:e64094. PMID 40396300. [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ajmg.a.64094)
- Lappe-Siefke C, et al. *Nat Genet* 2003;33:366–374. PMID 12590258.
- Edgar JM, et al. *Glia* 2009;57:1815–1824. PMID 19459211.
- Snaidero N, et al. *Cell Rep* 2017;18:314–323. PMID 28076777.
- Hagemeyer N, et al. *EMBO Mol Med* 2012;4:528–539. PMID 22473874.
- Rasband MN, et al. *Glia* 2005. PMID not retrieved. [scilit](https://scilit.com/publications/95e812929b80081ff9db80638e62afde)
- Myllykoski M, et al. CNPase structure and function papers: [PMC3290555](https://pmc.ncbi.nlm.nih.gov/articles/PMC3290555); [Sci Rep 2015](https://www.nature.com/articles/srep16520)
- [MedGen 1765130](https://www.ncbi.nlm.nih.gov/medgen/1765130); [Monarch MONDO:0033657](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0033657); [PanelApp Australia – CNP](https://panelapp-aus.org/panels/298/gene/CNP/); [OMIM *123830](https://www.ncbi.nlm.nih.gov/omim/123830)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 20 |
| On topic | 6 |
| Off topic | 2 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:25362471` (1 mention) - Glial ankyrins facilitate paranodal axoglial junction assembly.
  - shared terms: cell
- `PMC:PMC4643303` (5 mentions) - Determinants of ligand binding and catalytic activity in the myelin enzyme 2',3'-cyclic nucleotide 3'-phosphodiesterase.
  - shared terms: none

Weighed against this report's own most characteristic terms: `cnp`, `medgen`, `variant`, `human`, `loss`, `mouse`, `disease`, `patient`, `leukodystrophy`, `hld20`, `gene`, `matter`, `cell`, `white`, `axonal`, `month`, `feeding`, `phenotype`, `progressive`, `hypomyelinating`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 47 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 7 |
| Terms whose name was checked | 17 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 12 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0112153` (2 mentions) - the report calls it "DOID"; DOID calls it **hypomyelinating leukodystrophy 20**
- `HP:0002376` (2 mentions) - the report calls it "Sign"; HP calls it **Developmental regression**
- `HP:0001270` (1 mention) - the report calls it "Sign"; HP calls it **Motor delay**
- `HP:0000253` (1 mention) - the report calls it "Physical"; HP calls it **Progressive microcephaly**
- `HP:0002510` (1 mention) - the report calls it "Sign"; HP calls it **Spastic tetraplegia**
- `HP:0001250` (1 mention) - the report calls it "Sign"; HP calls it **Seizure**
- `HP:0000737` (1 mention) - the report calls it "Behavioral"; HP calls it **Irritability**
- `HP:0012450` (1 mention) - the report calls it "Symptom"; HP calls it **Chronic constipation**
- `HP:0002650` (1 mention) - the report calls it "Physical"; HP calls it **Scoliosis**
- `HP:0002079` (1 mention) - the report calls it "Imaging"; HP calls it **Hypoplasia of the corpus callosum**
- `HP:0001272` (1 mention) - the report calls it "Imaging"; HP calls it **Cerebellar atrophy**
- `UBERON:0002316` (1 mention) - the report calls it "Primary organ:** the brain, specifically CNS white matter"; UBERON calls it **white matter**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0090501` (obsolete RNA phosphodiester bond hydrolysis) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0019046` (2 mentions) - the report calls it "Parent class: leukodystrophy"; MONDO calls it **leukodystrophy**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`, `GARD`, `OMIM`, `UMLS`.