---
provider: claude_code
model: claude_code default (not recorded)
cached: false
start_time: '2026-12-01T14:56:12.683300'
end_time: '2026-12-01T15:01:44.598124'
duration_seconds: 331.91
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia Type 14
  mondo_id: MONDO:0011540
  category: Mendelian
  causal_genes: PRKCG
  omim_id: OMIM:605361
  synonyms: SCA14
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
  models_used: []
  web_search_requests: 24
  num_turns: 32
  total_cost_usd: 1.7776581999999999
  session_id: a5794460-6b9a-4251-a552-0607ecd3d887
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 25
  assistant_text_blocks: 4
citation_count: 38
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 31
  on_topic: 25
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 21
  labels_matching: 8
  labels_mismatched: 10
  mislabelled_terms:
  - term_id: MONDO:0011540
    reported_labels:
    - MONDO
    ontology_label: spinocerebellar ataxia type 14
  - term_id: HP:0001260
    reported_labels:
    - Very common
    ontology_label: Dysarthria
  - term_id: HP:0000639
    reported_labels:
    - Common
    ontology_label: Nystagmus
  - term_id: HP:0001336
    reported_labels:
    - Subset (~1/3 "complex" phenotype)
    ontology_label: Myoclonus
  - term_id: HP:0001332
    reported_labels:
    - Minority
    ontology_label: Dystonia
  - term_id: HP:0001337
    reported_labels:
    - Minority
    ontology_label: Tremor
  - term_id: HP:0010829
    reported_labels:
    - Minority
    ontology_label: Impaired temperature sensation
  - term_id: GO:0036503
    reported_labels:
    - ERAD/ER stress response
    ontology_label: ERAD pathway
  - term_id: GO:0098734
    reported_labels:
    - protein aggregation
    ontology_label: macromolecule depalmitoylation
  - term_id: UBERON:0002129
    reported_labels:
    - dentate nucleus
    ontology_label: cerebellar cortex
  labels_variant: 3
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia Type 14
- **MONDO ID:** MONDO:0011540 (if available)
- **Causal gene(s):** PRKCG
- **OMIM:** OMIM:605361
- **Synonyms:** SCA14
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia Type 14** covering all of the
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

Let me write a script file instead.

I'm still searching the literature for SCA14 (PRKCG). Next I'm pulling the mouse-model, cell-death and epidemiology papers, then I'll write the report.

# Spinocerebellar Ataxia Type 14 (SCA14; PRKCG): Disease Characteristics Report

**Scope and how this was researched.** This report covers **spinocerebellar ataxia type 14 (SCA14; MONDO:0011540; OMIM 605361)**. It is caused by heterozygous variants in **PRKCG**, the gene for protein kinase C gamma (PKCγ). It is not autosomal recessive SCA14 (ORPHA:352403, caused by SPTBN2), which is a different disease. My direct PubMed E-utilities queries were blocked by the shell's permissions, so all evidence comes from web searches that returned PubMed, PMC, NCBI Bookshelf, Orphanet-derived and publisher records. Text shown in quotation marks is copied from those abstract or record snippets. Anything I could not retrieve is marked as not retrieved, not filled in from memory.

---

## 1. Disease Information

**What it is.** SCA14 is an autosomal dominant cerebellar ataxia caused by heterozygous pathogenic variants in **PRKCG** (19q13.42). GeneReviews (Chen, Bird & Raskind; PMID 20301573; https://www.ncbi.nlm.nih.gov/books/NBK1399) describes it as "slowly progressive cerebellar ataxia, dysarthria, and nystagmus," with "axial myoclonus, cognitive impairment, tremor, and sensory loss" sometimes present. Orphanet calls it a rare, mild subtype of type I autosomal dominant cerebellar ataxia (ADCA type I) (ORPHA:98763, via https://rarediseases.org/mondo-disease/spinocerebellar-ataxia-type-14/).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011540 | Orphanet/NORD cross-reference |
| OMIM | 605361 | same |
| Orphanet | ORPHA:98763 | same |
| MedGen / UMLS | C1854369 | https://www.ncbi.nlm.nih.gov/gtr/conditions/C1854369 |
| GeneReviews | NBK1399 (PMID 20301573) | NCBI Bookshelf |
| ICD-10 / ICD-11 / MeSH | Not retrieved in this session (in ICD-10 it would fall under hereditary ataxia G11.x, but I did not confirm a specific code) | — |

**Synonyms.** SCA14; spinocerebellar ataxia 14; SCA-PRKCG (the term used in PMID 33739604); PRKCG-related ataxia. "SCA14" is also an alias of the PRKCG gene in NCBI Gene (Gene ID 5582).

**Type of evidence.** All of this is aggregated, disease-level information: GeneReviews, Orphanet, OMIM cross-references, family reports and cohort studies. No EHR-derived datasets were found.

---

## 2. Etiology

**Cause.** The disease is monogenic and is caused by germline heterozygous PRKCG variants. They are mostly missense changes, clustered in the regulatory C1 domain, with others in the C2 and kinase domains. "The diagnosis of SCA14 is established in a proband with a pathogenic variant in PRKCG identified by molecular genetic testing" (GeneReviews, PMID 20301573). GenCC lists PRKCG–SCA14 (autosomal dominant) as **Definitive** (https://search.thegencc.org/genes/HGNC:9402). PanelApp Australia rates it "established," with more than 20 families reported (https://panelapp-aus.org/panels/268/gene/PRKCG).

**Genetic risk factors**
- **Causal variants.** These are typically missense variants affecting the C1A or C1B domains (e.g., H36R, H101Q/Y, G118D, S119P/F, C150F, ΔF48, D115Y), plus kinase-domain variants such as S361G. A nonsense variant (p.R76X; PMID 31158466) and a C1A variant (C52R; https://vivo.weill.cornell

**Interpretation note:** This report covers **Spinocerebellar Ataxia Type 14 (SCA14; MONDO:0011540; OMIM 605361)**, the autosomal dominant cerebellar ataxia caused by heterozygous variants in **PRKCG**, which encodes **protein kinase C gamma (PKCγ)**. It should not be confused with "autosomal recessive spinocerebellar ataxia 14" (SCAR14, SPTBN2-related), a distinct entity. All factual claims are tied to sources retrieved in this session; where a claim could not be independently retrieved, that is stated in place.

---

## 1. Disease Information

**Overview.** SCA14 is a rare, slowly progressive, largely "pure" autosomal dominant cerebellar ataxia (a type I ADCA) caused by heterozygous pathogenic variants in *PRKCG* (protein kinase C gamma). The core phenotype is slowly progressive cerebellar ataxia with dysarthria and nystagmus; axial/action myoclonus, dystonia, tremor, mild cognitive/affective disturbance, and sensory signs occur in a subset. Life span is generally not shortened. ([GeneReviews, NBK1399, PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/); [Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))

**Key identifiers.**
- **MONDO:** MONDO:0011540
- **OMIM:** 605361 (SCA14); gene *PRKCG* OMIM 176980
- **Orphanet:** ORPHA:98763 ("a rare mild subtype of ADCA type I"), linked to MONDO:0011540 and OMIM 605361 ([Orphanet/aggregators](https://rarediseases.org/mondo-disease/spinocerebellar-ataxia-type-14/))
- **Gene:** *PRKCG*, HGNC:9402, NCBI Gene ID 5582, Ensembl ENSG00000126583, UniProt P05129 ([NCBI Gene 5582](https://www.ncbi.nlm.nih.gov/gene/5582))
- **MeSH / ICD / SNOMED / MedGen:** MedGen C1854369; grouped under ICD-10 G11.2 (late-onset cerebellar ataxia) / ICD-11 8A03.1 (hereditary ataxia). I was not able to retrieve an SCA14-specific ICD or MeSH code in this session; the specific code should be verified directly.

**Synonyms / alternative names.** SCA14; spinocerebellar ataxia 14; "dominant nonepisodic cerebellar ataxia" (historical, from the founding report); ADCA type I (Orphanet classification). ([Orphanet](https://globalgenes.org/disorder/spinocerebellar-ataxia-type-14/))

**Data source type.** The knowledge here is derived from aggregated disease-level resources (OMIM, Orphanet, GeneReviews) and from primary case series/cohorts (individual-patient clinical and molecular data), not from a single EHR system.

---

## 2. Etiology

**Primary cause.** SCA14 is a monogenic (Mendelian), autosomal dominant disorder caused by heterozygous, mostly **missense** variants in *PRKCG*. The founding report (Chen DH, Brkanac Z, Verlinde CL, et al., *Am J Hum Genet* 2003;72:839–849) identified missense mutations in the **regulatory domain of PKCγ** as "a new mechanism for dominant nonepisodic cerebellar ataxia." Most variants cluster in the **C1 (C1A/C1B) regulatory region**, with additional variants in the C2 and in the catalytic (kinase) domain. ([via GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/); mechanism synthesis in [Pilo 2022, PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/))

**Genetic risk factors.** The causal variant in *PRKCG* is both necessary and (with high penetrance) largely sufficient; there are no established common susceptibility loci for this Mendelian disease. No robustly validated **modifier genes** in humans were retrieved. Sex is an emerging modifier of *age of onset* (see §9).

**Environmental risk factors / protective factors / gene-environment interactions.** For a highly penetrant dominant Mendelian disease, no environmental risk factors, protective factors, or gene-environment interactions have been established. I retrieved no credible evidence of diet, toxin, occupational, or lifestyle contributions. This category is **not applicable / not established** for SCA14. (Protective *molecular* factors such as Hsp70 upregulation are cellular, not environmental — see §6/§12.)

---

## 3. Phenotypes

Phenotype frequencies in SCA14 come from small family cohorts; percentages should be read as indicative, not population-calibrated. The most systematic recent cohort is Schmitz-Hübsch 2021 (33 *PRKCG* carriers; 25 confirmed SCA-PRKCG). ([PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))

| Phenotype | Type | Onset/severity/progression | Frequency | Suggested HPO |
|---|---|---|---|---|
| Progressive cerebellar ataxia (gait + limb) | Clinical sign | Adult-onset (often 30s; range ~4–50 y); slowly progressive | Near-universal (core feature) | HP:0001251 (cerebellar ataxia), HP:0002066 (gait ataxia), HP:0002070 (limb ataxia) |
| Dysarthria | Clinical sign | Follows ataxia; progressive | Very common | HP:0001260 |
| Nystagmus / oculomotor signs | Clinical sign | Variable | Common | HP:0000639 |
| Action/axial myoclonus | Clinical sign | Can be presenting feature | Subset (~1/3 "complex" phenotype) | HP:0001336 |
| Dystonia (focal/segmental) | Clinical sign | Variable | Minority | HP:0001332 |
| Tremor | Clinical sign | Variable | Minority | HP:0001337 |
| Cognitive/affective disturbance (mild) | Behavioral/cognitive | Mild | Subset | HP:0100543 / HP:0000708 |
| Hyperreflexia / pyramidal signs; rare spastic paraparesis | Clinical sign | Variable | Minority | HP:0001347, HP:0002061 |
| Sensory loss | Clinical sign | Variable | Minority | HP:0010829 |
| Episodic ataxia; severe infantile presentation (developmental delay, feeding difficulty) | Clinical sign | Rare, expands spectrum | Rare | HP:0002131; HP:0001263; HP:0011968 |

**Characteristics.** Onset averages in the 30s (range childhood to ~7th decade; one series mean 33.5 ± 14.2 y, range 15–60) and the course is slow and non–life-shortening. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/)) Chelban 2018 found that although most patients have slowly progressive pure ataxia, **more than a third** had a complex phenotype, with the most complex related to a **catalytic-domain (exon 11) missense** variant. ([Chelban 2018, Mov Disord, DOI 10.1002/mds.27334](https://pubmed.ncbi.nlm.nih.gov/35760954/)) De Michele et al. expanded the spectrum to include episodic ataxia, spastic paraparesis, and unusually severe childhood-onset cases (developmental delay/feeding difficulty as presenting features). ([De Michele, J Neurol; PMC8857164](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857164)) Myoclonus can be the presenting symptom ("Ramsay Hunt–like" phenotype). ([PMID 17343273](https://pubmed.ncbi.nlm.nih.gov/17343273/))

**Quality-of-life impact.** No SCA14-specific EQ-5D/SF-36/PROMIS data were retrieved; impact is inferred from progressive gait/speech disability. This is a documentation gap.

---

## 4. Genetic / Molecular Information

**Causal gene.** *PRKCG* (PKCγ), HGNC:9402, Gene ID 5582, 19q13.42, ~20 exons, Ensembl ENSG00000126583, UniProt P05129. Expression is "solely in the brain and spinal cord," restricted to neurons, and the kinase participates in LTP/LTD; it is highly enriched in cerebellar Purkinje cells. ([NCBI Gene 5582](https://www.ncbi.nlm.nih.gov/gene/5582))

**Pathogenic variants.**
- **Type/class:** Predominantly **missense**; also a documented **nonsense** variant (p.R76X) and small in-frame changes (e.g., ΔF48). ([nonsense PMID 31158466](https://pubmed.ncbi.nlm.nih.gov/31158466); ΔF48 model [PMID 39990445](https://pubmed.ncbi.nlm.nih.gov/39990445/))
- **Domain distribution:** Clustered in **C1A/C1B** regulatory (cysteine-rich) domains; some in **C2** and in the **catalytic (C3/C4/kinase)** domain. Examples retrieved: H36R, H101Q, H101Y, D115Y, S119F/S119P, G118D, C150F, S361G, ΔF48, A24E (engineered pseudosubstrate), C52R. ([Chen 2003 via GeneReviews](https://pubmed.ncbi.nlm.nih.gov/20301573/); [Wong 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931); [Pilo 2022](https://pubmed.ncbi.nlm.nih.gov/36166510/))
- **Classification:** Multiple variants are pathogenic/likely pathogenic in ClinVar; VUS exist and protein modeling is used as an adjunct for classification. GenCC lists PRKCG–SCA14 as **"Definitive"** (AD). ([Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/); [GenCC HGNC:9402](https://search.thegencc.org/genes/HGNC:9402))
- **Allele frequency:** Pathogenic variants are private/rare, essentially absent from population databases (consistent with a highly penetrant dominant disease); a specific gnomAD frequency was not retrieved.
- **Origin:** **Germline**, autosomal dominant. (PRKCG is also studied in cancer, but SCA14 variants are germline.)
- **Functional consequence:** Debated — see §6. Current synthesis favors **impaired autoinhibition → increased basal kinase activity** (a gain/change-of-function), combined with **mislocalization/aggregation** and possible dominant-negative action on wild-type PKCγ, plus a loss of normal membrane-targeted PKCγ function. ([Pilo 2022, PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/); [Wong 2018, PMID 30249303](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931))

**Modifier genes.** None validated in humans. **Sex** modifies onset (§9).

**Epigenetics / chromosomal abnormalities.** No SCA14-specific DNA-methylation, histone, or large structural/chromosomal findings were retrieved; SCA14 is **not** a repeat-expansion disorder (distinguishing it from polyglutamine SCAs), and no aneuploidy/translocation mechanism applies. Treat epigenetics as **not established**.

---

## 5. Environmental Information

Not applicable/not established. SCA14 is a monogenic dominant disease; no toxins, radiation, occupational exposures, lifestyle factors, or infectious agents have an established causal or triggering role in the literature retrieved.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation).** Note that several steps are supported mainly by in vitro/cell and mouse data, not demonstrated in patient Purkinje cells; those are flagged as *inferred*.

1. A **heterozygous germline missense variant in *PRKCG*** (most often in the C1A/C1B regulatory domain) alters a residue involved in keeping PKCγ in its closed, autoinhibited conformation. ([Chen 2003 via GeneReviews](https://pubmed.ncbi.nlm.nih.gov/20301573/))
2. This **impairs autoinhibition**, which **leads to increased basal (agonist-independent) kinase activity**; the degree of autoinhibition loss correlates inversely with patient age of onset. ([Pilo 2022, PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/))
3. Branch A — **Aberrant signaling:** elevated basal PKCγ activity **results in** rewired substrate phosphorylation (demonstrated as an altered cerebellar phosphoproteome in SCA14-mutant mice, with enhanced CaMKII signaling in the ΔF48 model). ([Pilo 2022](https://pubmed.ncbi.nlm.nih.gov/36166510/); [ΔF48 model, PMID 39990445](https://pubmed.ncbi.nlm.nih.gov/39990445/))
4. Branch B — **Protein misfolding/aggregation:** C1-domain mutants are prone to **misfolding and cytoplasmic mislocalization/aggregation**, and the aggregates are **not efficiently degraded**; this *leads to* impairment of the ubiquitin–proteasome system and **ER stress**. ([Wong 2018, PMID 30249303](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931); Seki 2005, *J Biol Chem*, via [PMID 30093405](https://pubmed.ncbi.nlm.nih.gov/30093405/))
5. ER stress **activates caspase-12 and caspase-3**, which *results in* **apoptotic cell death** in neuronal cell lines and cultured Purkinje cells (*inferred* for patient cerebellum). (Seki 2005; [trehalose/Hsp70 studies PMID 24021284, 30093405](https://pubmed.ncbi.nlm.nih.gov/24021284/))
6. Branch C — **Dominant-negative / loss of normal function:** mutant PKCγ **colocalizes with and sequesters wild-type PKCγ** (and reduces PKCα membrane residence), interpreted as a **dominant-negative effect** that *leads to* loss of normally membrane-targeted PKCγ signaling. ([Shuvaev 2011, PMID 21976518](https://pubmed.ncbi.nlm.nih.gov/21976518/); [Wong 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931))
7. These converging effects **disrupt Purkinje-cell development and physiology**: impaired **dendritic growth/maturation** (short, thickened dendrites typical of PKC activation), **impaired climbing-fiber synapse elimination**, and **loss of parallel-fiber–Purkinje-cell LTD**. ([Shuvaev 2011](https://pubmed.ncbi.nlm.nih.gov/21976518/); [Shimobayashi & Kapfhammer 2021, PMC7939089](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7939089/); G118D [PMC12027260](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12027260/))
8. **Purkinje-cell dysfunction** (more than frank cell loss) **leads to** impaired cerebellar motor control. Mouse models show an SCA14-like phenotype "in the absence of widespread Purkinje cell loss," and the field increasingly frames SCA14 as Purkinje-cell *dysfunction* rather than degeneration. ([Ji 2014, PMID 24937631](https://pubmed.ncbi.nlm.nih.gov/24937631); Kapfhammer & Shimobayashi 2023 viewpoint)
9. Clinically, this **manifests as** slowly progressive ataxia, dysarthria, nystagmus (± myoclonus/dystonia), with MRI showing (often non-progressive) cerebellar atrophy and a T2-hyperintense dentate nucleus. ([Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))

**Upstream vs downstream.** Upstream = the germline variant and loss of autoinhibition; midstream = aberrant phosphorylation + aggregation/ER stress + dominant-negative sequestration; downstream = Purkinje dendritic/synaptic and LTD defects → cerebellar dysfunction → ataxia.

**Mechanistic controversy (flagged honestly).** The "increased activity" model is contested. Verbeek 2005 found SCA14 mutants (G118D, C150F) **increase** intrinsic activity and translocate faster to membrane ([PMID 15618281](https://pubmed.ncbi.nlm.nih.gov/15618281/)); a 2008 *J Cell Sci* study reported **reduced** reporter phosphorylation and altered MAPK signaling ([PMID 18577575](https://pubmed.ncbi.nlm.nih.gov/18577575/?dopt=Abstract)); C1 mutants were constitutively active in vitro yet **failed to phosphorylate TRPC3 in vivo** ([PMID 18499672](https://pubmed.ncbi.nlm.nih.gov/18499672/)); and Shimobayashi/Kapfhammer 2017 concluded increased biological activity "is not required," arguing different domains act by different mechanisms ([PMID 28738819](https://pubmed.ncbi.nlm.nih.gov/28738819/)). Pilo 2022 reconciles much of this by distinguishing **basal activity (via autoinhibition loss)** from agonist-stimulated activity. ([PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/))

**Pathways / processes / compartments.** PKCγ sits in **Ca²⁺/DAG-dependent PKC signaling**, intersecting MAPK, TRPC3-dependent Ca²⁺ influx, IP3R1/CAR8 calcium signaling, and CaMKII. Cellular processes: apoptosis, ubiquitin–proteasome impairment, ER stress, dendritic morphogenesis, synapse elimination, synaptic plasticity (LTD). ([PMID 28554312](https://pubmed.ncbi.nlm.nih.gov/28554312/); [Pilo 2022](https://pubmed.ncbi.nlm.nih.gov/36166510/))

**Suggested ontology terms.** GO:0004697 (diacylglycerol-dependent serine/threonine kinase activity), GO:0007268 (chemical synaptic transmission), GO:0021692/GO:0021930 (cerebellar development), GO:0050885 (neuromuscular process controlling balance), GO:0036503 (ERAD/ER stress response), GO:0006915 (apoptotic process), GO:0098734 (protein aggregation); CL:0000121 (Purkinje cell); CHEBI:17334 relevant lipids/DAG signaling context. Proteomics evidence: altered cerebellar phosphoproteome (Pilo 2022; ΔF48 model).

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Central nervous system — the **cerebellum** is the primary affected organ; the body system is the **nervous system** (motor coordination). Secondary involvement of pyramidal/sensory pathways in a minority. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Regions:** Cerebellar cortex and the **dentate nucleus** (novel T2-hyperintense dentate sign in all SCA-PRKCG cases). ([Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))
- **Tissue/cell level:** Cerebellar cortical neurons, with the **Purkinje cell** as the central target cell type (dendritic maturation, climbing-fiber innervation, and LTD defects). ([Shuvaev 2011, PMID 21976518](https://pubmed.ncbi.nlm.nih.gov/21976518/); [Shimobayashi & Kapfhammer 2021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7939089/))
- **Subcellular:** Cytoplasm (mislocalization/aggregation), plasma membrane (impaired targeting), endoplasmic reticulum (ER stress). ([Wong 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931))
- **Localization/lateralization:** Bilateral, generally symmetric cerebellar involvement; cerebellar atrophy on MRI, often non-progressive.

**Suggested ontology terms.** UBERON:0002037 (cerebellum), UBERON:0002129 (dentate nucleus), UBERON:0002129/UBERON:0002956 (cerebellar cortex); CL:0000121 (Purkinje cell); GO cellular component GO:0005783 (ER), GO:0005886 (plasma membrane), GO:0005737 (cytoplasm).

---

## 8. Temporal Development

- **Onset:** Typically adult, mean ~30s; full range childhood (even infantile) to ~7th decade. Onset pattern is usually insidious/chronic; rare episodic presentations exist. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/); [De Michele, PMC8857164](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857164))
- **Progression:** Slow and progressive; some patients have early non-progressive symptoms preceding progressive ataxia. MRI cerebellar atrophy is often **non-progressive**. ([Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))
- **Course/duration:** Chronic, lifelong; **life span not shortened**. No spontaneous remission; no established treatment-induced remission. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Critical periods:** Mouse data implicate **cerebellar development/Purkinje maturation** as a vulnerable window, suggesting a possible developmental component in addition to progressive dysfunction. ([Shimobayashi & Kapfhammer 2021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7939089/); transcriptome [PMID 36011327](https://pubmed.ncbi.nlm.nih.gov/36011327/))

---

## 9. Inheritance and Population

- **Epidemiology / frequency:** SCA14 accounts for roughly **1–4% of autosomal dominant cerebellar ataxias**, varying by population: ~1.5% of French ADCA families and 0% of German families in one screen; ~3.5% in a Norwegian dominant-ataxia cohort; very rare in the Japanese SCA population. A precise prevalence/incidence per 100,000 was not retrieved (Orphanet lists it as rare without a firm point estimate). ([Norway PMID 21434874](https://pubmed.ncbi.nlm.nih.gov/21434874/); [Japan PMID 16763984](https://pubmed.ncbi.nlm.nih.gov/16763984/); [GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Inheritance:** **Autosomal dominant**; each child of an affected individual has a 50% risk. More than 60 families/individuals reported. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Penetrance / expressivity:** High penetrance with **variable expressivity** (phenotype ranges from pure ataxia to complex ataxia-plus); intrafamilial variability documented. ([Chelban 2018](https://pubmed.ncbi.nlm.nih.gov/35760954/))
- **Anticipation:** Not a feature — SCA14 is **not** a repeat-expansion disease, so classic genetic anticipation does not apply.
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** No established founder mutations; variants are typically private to families. Consanguinity is irrelevant (dominant). Carrier-frequency screening is not applicable (dominant, not recessive). No retrieved data on germline mosaicism specific to SCA14.
- **Demographics:** No strong ethnic predilection beyond reporting bias. **Sex:** SCA14 shows a significantly **earlier age of onset in males** (reported means female ≈ 37 ± 2 y, male ≈ 29 ± 2 y), mirrored by more severe phenotypes in male mice in the ΔF48 model. ([PMID 39990445](https://pubmed.ncbi.nlm.nih.gov/39990445/))

---

## 10. Diagnostics

- **Clinical criteria:** No formal consensus diagnostic criteria exist; diagnosis rests on finding a pathogenic *PRKCG* variant in a proband with a compatible phenotype. SARA scoring is used to quantify ataxia severity. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/); [German families, PMID 24030789](https://pubmed.ncbi.nlm.nih.gov/24030789/))
- **Genetic testing (the definitive test):** Because SCA14 is phenotypically indistinguishable from many hereditary ataxias, testing is usually via a **multigene ataxia panel** or exome/genome sequencing rather than single-gene testing first; single-gene *PRKCG* sequencing confirms a suspected case. Repeat-expansion testing is **not** relevant for *PRKCG* (used to exclude polyQ SCAs). Protein structural modeling is a useful adjunct for classifying *PRKCG* VUS. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/); [Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))
- **Imaging:** MRI typically shows cerebellar (especially vermian) atrophy, often non-progressive; a **T2-hyperintense dentate nucleus** was reported in all SCA-PRKCG cases and no controls and is proposed as a supportive marker. ([Schmitz-Hübsch 2021, PMID 33739604](https://pubmed.ncbi.nlm.nih.gov/33739604/))
- **Electrophysiology:** Neurophysiologic studies have characterized myoclonus/other features in SCA14 families. ([PMID 24030789](https://pubmed.ncbi.nlm.nih.gov/24030789/))
- **Laboratory/biomarkers/omics-based diagnostics:** No validated blood/CSF biomarker or omics diagnostic is established for routine use; phosphoproteomic signatures are research findings, not clinical tests.
- **Differential diagnosis:** Other ADCAs (SCA1/2/3/6, episodic ataxias), acquired cerebellar ataxias; distinguished by the *PRKCG* variant, the relatively "pure"/slowly progressive course, and the dentate T2 sign.
- **Screening:** Asymptomatic/predictive testing is possible in families via cascade testing with genetic counseling; no newborn/population screening exists (and none is warranted for a rare adult-onset dominant disease).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **Life span is not shortened** in typical SCA14; it is not a directly fatal disease. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Morbidity/function:** Progressive gait and speech disability over years to decades; most patients remain ambulatory for a long period given the slow course, though complex phenotypes (catalytic-domain variants) can be more disabling. ([Chelban 2018](https://pubmed.ncbi.nlm.nih.gov/35760954/))
- **Complications:** Falls, dysarthria-related communication difficulty, and (in severe/childhood cases) developmental delay and feeding difficulty. ([De Michele, PMC8857164](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857164))
- **Prognostic factors:** **Mutation location/type** (catalytic-domain/exon-11 variants → more complex phenotype; degree of autoinhibition loss → earlier onset) and **sex** (male → earlier onset). ([Chelban 2018](https://pubmed.ncbi.nlm.nih.gov/35760954/); [Pilo 2022, PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/); [sex PMID 39990445](https://pubmed.ncbi.nlm.nih.gov/39990445/))
- **Recovery:** No disease-reversing therapy; management is symptomatic (see §12). No validated SCA14-specific QoL instrument data retrieved.

---

## 12. Treatment

**There is no approved disease-modifying or curative therapy for SCA14.** Management is **symptomatic and supportive**.

- **Pharmacotherapy (symptomatic):** No PRKCG-targeted drug is approved. Symptom-directed agents used in ataxias generally (for myoclonus, tremor, dystonia, spasticity) may be applied case-by-case; I retrieved no SCA14-specific controlled drug trial. (Report as off-label/symptomatic; evidence gap.)
- **Supportive & rehabilitative (mainstay):** Physical therapy, occupational therapy, speech therapy; gait aids; fall prevention. (General ataxia standard of care; NCIT:C15328 Physical Therapy; NCIT:C15381 Rehabilitation Therapy — suggested terms.)
- **Preclinical / experimental directions (not clinical therapies):**
  - **Protein-stabilizing / anti-aggregation:** **Trehalose** stabilizes mutant γPKC conformation and reduces aggregation and apoptosis in SH-SY5Y and primary Purkinje cells; **Congo red** also identified as a candidate. ([trehalose, PMID 20705605](https://pubmed.ncbi.nlm.nih.gov/20705605); J Pharmacol Sci review [PMID 21666345](https://curehunter.com/public/pubmed21666345.do))
  - **Chaperone induction:** Pharmacological induction/upregulation of **Hsp70** diminishes mutant PKCγ aggregation and cytotoxicity. ([PMID 24021284](https://pubmed.ncbi.nlm.nih.gov/24021284/); [PMID 30093405](https://pubmed.ncbi.nlm.nih.gov/30093405/))
  - **Apoptosis protection:** Gap-junction inhibitors protected against ataxia-linked apoptosis in a model system. ([PMID 17822669](https://pubmed.ncbi.nlm.nih.gov/17822669/))
  - **Kinase-activity modulation:** The "impaired-autoinhibition/increased-basal-activity" model implies PKCγ-activity normalization as a rational target, but no clinical agent exists. ([Pilo 2022, PMID 36166510](https://pubmed.ncbi.nlm.nih.gov/36166510/))
- **Advanced therapeutics (gene/cell/RNA/immuno/targeted):** None in clinical use for SCA14; no NCT trials were retrieved in this session. This is a gap worth a dedicated ClinicalTrials.gov check.
- **Pharmacogenomics:** Not applicable/not established for SCA14.

---

## 13. Prevention

- **Primary prevention:** Not applicable in the classical sense (monogenic germline disease). The relevant "prevention" tools are **reproductive/genetic:** genetic counseling, predictive/cascade testing, prenatal diagnosis, and **preimplantation genetic testing (PGT)** for at-risk families, given autosomal dominant 50% transmission. ([GeneReviews PMID 20301573](https://pubmed.ncbi.nlm.nih.gov/20301573/))
- **Secondary prevention:** Early symptomatic management and rehabilitation to preserve function; surveillance of at-risk relatives.
- **Tertiary prevention:** Fall prevention, assistive devices, speech/swallow support to limit complications.
- **Immunization / public-health / environmental / prophylaxis interventions:** Not applicable (no infectious or environmental etiology).
- **Counseling:** Genetic counseling is central — 50% offspring risk, variable expressivity, and (emerging) sex-related onset differences should be conveyed.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** *PRKCG* is conserved across vertebrates. Mouse *Prkcg* (NCBI Gene 18752) and rat *Prkcg* (RGD 732858) are orthologs. ([Rat PRKCG, RGD](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=732858))
- **Natural disease in other species:** I retrieved **no OMIA record of a naturally occurring PRKCG/SCA14-equivalent disease** in companion animals or wildlife in this session; this appears to be primarily a human disease studied via engineered animal models (see §15). Treat natural animal disease as **not established/not retrieved**.
- **Comparative biology:** PKCγ-null and PKCγ-mutant mice recapitulate cerebellar phenotypes, and climbing-fiber multi-innervation biology is shared between mouse and human, supporting evolutionary conservation of the relevant Purkinje-cell circuitry. ([Chen/Kano 1995, PMID 8548809](https://pubmed.ncbi.nlm.nih.gov/8548809/?dopt=Abstract) / [PMID 8548808](https://pubmed.ncbi.nlm.nih.gov/8548808/))
- **Zoonotic potential:** None (genetic disease).

---

## 15. Model Organisms

SCA14 is studied chiefly in **mouse** models and **patient-derived iPSCs/cell lines**; no natural animal model exists.

- **PKCγ knockout mice (foundational):** *Prkcg*-null mice show impaired motor coordination and persistent **multiple climbing-fiber innervation** of Purkinje cells (~41% still multiply innervated in adults), establishing PKCγ's role in cerebellar synapse elimination. These model **loss of PKCγ**, not the SCA14 mutant gain/change-of-function. ([PMID 8548809](https://pubmed.ncbi.nlm.nih.gov/8548809/?dopt=Abstract); [PMID 8548808](https://pubmed.ncbi.nlm.nih.gov/8548808/))
- **L7/Pcp2 transgenic S361G (Ji 2014):** Purkinje-cell-specific expression of the SCA14 kinase-domain mutant S361G gives an **SCA14-like phenotype without widespread Purkinje-cell loss** — altered (stunted) dendrites, mild rotarod/beam ataxia, focal Purkinje loss without global atrophy. Limitation: two endogenous normal *Prkcg* alleles remain; effects subtle. ([PMID 24937631](https://pubmed.ncbi.nlm.nih.gov/24937631))
- **A24E pseudosubstrate knock-in (Shimobayashi & Kapfhammer 2021):** Constitutively active PKCγ knock-in → short/thickened Purkinje dendrites, marked ataxia, abnormal climbing-fiber termination; RNA-seq implies altered cerebellar development, with homozygotes more severe and heterozygotes better mirroring human disease. Used to identify Mtss1 as a PKCγ target in dendritic development. ([PMC7939089](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7939089/); transcriptome [PMID 36011327](https://pubmed.ncbi.nlm.nih.gov/36011327/))
- **ΔF48 knock-in (Newton group, 2025):** Patient-mimicking knock-in with ataxia-related phenotypes and an altered cerebellar phosphoproteome (enhanced CaMKII signaling), **more severe in males**, matching human sex-biased onset. ([PMID 39990445](https://pubmed.ncbi.nlm.nih.gov/39990445/))
- **In vivo lentiviral mutant (Shuvaev 2011):** S119P mutant expressed in Purkinje cells disrupts climbing-fiber synapse elimination and abolishes LTD, colocalizes with (sequesters) wild-type PKCγ (dominant-negative), and aggregates without overt degeneration. ([PMID 21976518](https://pubmed.ncbi.nlm.nih.gov/21976518/))
- **Patient iPSCs + post-mortem cerebellum (Wong 2018):** iPSC lines (H36R ×2, H101Q ×2) recapitulate post-mortem SCA14 features — cytoplasmic mislocalization/aggregation, inefficient degradation, and hyperactivated PKCγ with increased substrate phosphorylation. Model-validity statement: iPSCs "accurately recapitulate pathological features observed in post-mortem SCA14 cerebellum." ([PMID 30249303 / PMC6151931](https://pmc.ncbi.nlm.nih.gov/articles/PMC6151931))
- **Cellular models:** SH-SY5Y, HT22, COS7 for aggregation/ER-stress/apoptosis and drug screening (trehalose, Congo red, Hsp70). (Seki 2005; [PMID 20705605](https://pubmed.ncbi.nlm.nih.gov/20705605))

**Phenotype recapitulation & limitations.** Mouse models reproduce ataxia, Purkinje dendritic abnormalities, and synapse/LTD defects, supporting a **dysfunction-over-degeneration** view; limitations include subtlety of morphological change versus human disease, reliance on the L7 promoter in transgenics, and residual normal alleles. Suggested resources: MGI (*Prkcg*), IMPC/IMSR, Cellosaurus (iPSC lines), Alliance of Genome Resources.

---

### Evidence-type summary
- **Human clinical/genetic:** Chen 2003 (founding); GeneReviews PMID 20301573; Schmitz-Hübsch 2021 (PMID 33739604); Chelban 2018 (PMID via 10.1002/mds.27334); De Michele (PMC8857164); population screens (PMID 21434874, 16763984, 15313841, 17343273).
- **Patient tissue/iPSC:** Wong 2018 (PMID 30249303).
- **In vivo model:** Shuvaev 2011 (21976518), Ji 2014 (24937631), Shimobayashi & Kapfhammer 2021 (PMC7939089), ΔF48 (39990445), KO mice (8548808/8548809).
- **In vitro/biochemical:** Verbeek 2005 (15618281), Adachi/TRPC3 (18499672), J Cell Sci 2008 (18577575), Pilo 2022 (36166510), aggregation/ER-stress & drug work (20705605, 24021284, 30093405, 17822669).

### Principal documentation gaps (not retrievable this session)
Precise prevalence/incidence per 100,000; SCA14-specific ICD/MeSH code confirmation; gnomAD allele frequencies for specific variants; validated clinical biomarkers; SCA14-specific QoL data; active interventional clinical trials (NCT numbers); any natural animal (OMIA) disease. These should be verified directly in Orphadata, gnomAD, ClinicalTrials.gov, and OMIA before entry into the knowledge base.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 31 |
| On topic | 25 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 21 |
| Terms named correctly | 8 |
| Terms named as a **different** term | 10 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011540` (5 mentions) - the report calls it "MONDO"; MONDO calls it **spinocerebellar ataxia type 14**
- `HP:0001260` (1 mention) - the report calls it "Very common"; HP calls it **Dysarthria**
- `HP:0000639` (1 mention) - the report calls it "Common"; HP calls it **Nystagmus**
- `HP:0001336` (1 mention) - the report calls it "Subset (~1/3 "complex" phenotype)"; HP calls it **Myoclonus**
- `HP:0001332` (1 mention) - the report calls it "Minority"; HP calls it **Dystonia**
- `HP:0001337` (1 mention) - the report calls it "Minority"; HP calls it **Tremor**
- `HP:0010829` (1 mention) - the report calls it "Minority"; HP calls it **Impaired temperature sensation**
- `GO:0036503` (1 mention) - the report calls it "ERAD/ER stress response"; GO calls it **ERAD pathway**
- `GO:0098734` (1 mention) - the report calls it "protein aggregation"; GO calls it **macromolecule depalmitoylation**
- `UBERON:0002129` (2 mentions) - the report calls it "dentate nucleus"; UBERON calls it **cerebellar cortex**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0021930` (1 mention) - the report calls it "cerebellar development"; GO calls it **cerebellar granule cell precursor proliferation**
- `UBERON:0002956` (1 mention) - the report calls it "cerebellar cortex"; UBERON calls it **granular layer of cerebellar cortex**
- `GO:0005783` (1 mention) - the report calls it "ER"; GO calls it **endoplasmic reticulum**, and lists "ER" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:98763` - called "Orphanet", "a rare mild subtype of ADCA type I"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.