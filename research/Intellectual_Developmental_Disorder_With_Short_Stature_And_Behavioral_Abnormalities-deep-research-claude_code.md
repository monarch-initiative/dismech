---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-05T09:22:26.309764'
end_time: '2026-12-05T09:28:59.440185'
duration_seconds: 393.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Short Stature And Behavioral
    Abnormalities
  mondo_id: MONDO:0032870
  category: Mendelian
  causal_genes: IQSEC1
  omim_id: OMIM:618687
  synonyms: IDDSSBA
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 4
  num_turns: 16
  total_cost_usd: 2.334819995
  session_id: 5cc8d36c-2194-4e2e-be24-b3cfe8769dbf
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 67
  retrieval_calls: 65
  assistant_text_blocks: 2
citation_count: 16
reference_validation:
  total_references: 23
  verified: 22
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.043
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 22
  on_topic: 6
  off_topic: 4
  off_topic_references:
  - PMID:20547133
  - PMID:26884337
  - PMID:41708290
  - PMID:41632558
  unresolved_references:
  - DOI:10.1016/j.neures.2016.06.007
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 18
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 17
  labels_matching: 15
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0032870
    reported_labels:
    - MONDO
    ontology_label: intellectual developmental disorder with short stature and behavioral
      abnormalities
  - term_id: DOID:0111674
    reported_labels:
    - Disease Ontology
    ontology_label: intellectual developmental disorder with short stature and behavioral
      abnormalities
  unresolvable_prefixes:
  - OMIM
  - GARD
  - MGI
  - RGD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Short Stature And Behavioral Abnormalities
- **MONDO ID:** MONDO:0032870 (if available)
- **Causal gene(s):** IQSEC1
- **OMIM:** OMIM:618687
- **Synonyms:** IDDSSBA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Short Stature And Behavioral Abnormalities** covering all of the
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

Database identifiers and the HPO phenotype list are in hand; PubMed/PMC pages are bot-blocked, so I'm pulling the primary papers' abstracts and full text through Europe PMC instead.

Research is finished (full text of the two clinical papers was paywalled/bot-blocked, so details beyond abstracts come from curated databases); writing the report now.

# Intellectual Developmental Disorder with Short Stature and Behavioral Abnormalities (IDDSSBA; IQSEC1-related)

**Scope and limitations.** This report covers MONDO:0032870 / OMIM:618687, the autosomal recessive disorder caused by bi-allelic variants in **IQSEC1** (HGNC:29112; aliases BRAG2, GEP100). It is not the X-linked IQSEC2 disorder or the IQSEC3-related literature.

- Full text of the two clinical papers, OMIM, Orphanet, GTR and the gnomAD browser could not be retrieved (paywalled or bot-blocked). Per-patient details therefore come from abstracts and curated databases (HPO/JAX, Monarch, MedGen, UniProt, ClinVar, ClinGen, PanelApp, MGI, Alliance).
- The retrieval tool limited verbatim quotes to short excerpts, so full abstracts are not reproduced.
- Only ontology IDs retrieved in this session are given. Other suggested terms are given as labels, to be resolved to IDs by a curator.
- ClinicalTrials.gov was not queried.

---

## 1. Disease Information

**Overview.** IDDSSBA is an ultra-rare autosomal recessive neurodevelopmental syndrome caused by bi-allelic loss-of-function variants in IQSEC1. IQSEC1 encodes a brain-enriched guanine nucleotide exchange factor (GEF) for the small GTPase ARF6. The core picture is severe intellectual disability, global developmental delay, absent or severely delayed speech, hypotonia and short stature, with seizures and behavioral problems in a subset.

The disorder was defined by Ansar et al. 2019 (PMID:31607425): "We report two consanguineous families with probands that exhibit intellectual disability" ([Europe PMC record](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:31607425%20AND%20src:med&resultType=core&format=json); [PubMed](https://pubmed.ncbi.nlm.nih.gov/31607425/)).

**Identifiers** (from [MedGen C5231462](https://www.ncbi.nlm.nih.gov/medgen/C5231462) and [Monarch MONDO:0032870](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032870)):

| Resource | ID |
|---|---|
| MONDO | MONDO:0032870 |
| OMIM (phenotype) | 618687 |
| OMIM (gene) | 610166 (per HGNC) |
| Disease Ontology | DOID:0111674 |
| GARD | GARD:0022581 |
| UMLS / MedGen | C5231462 / MedGen UID 1684812 |
| Orphanet disease code | None found in Monarch or MedGen cross-references; the Orphanet site itself was not readable |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved |

The PubMed MeSH indexing of the defining paper uses generic headings (Dwarfism; Developmental Disabilities; Intellectual Disability).

**Synonyms.** IDDSSBA; "intellectual disability, developmental delay, and short stature" (DDG2P phenotype label, [PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/IQSEC1/?format=json)); IQSEC1-related neurodevelopmental disorder.

**Data source type.** All knowledge is aggregated from individual published case descriptions. HPO frequencies are counts out of 5 patients from PMID:31607425, plus one further patient (PMID:41738068). There are no registry or EHR cohort data.

---

## 2. Etiology

**Causal factor.** Germline bi-allelic (homozygous or compound heterozygous) IQSEC1 variants. Monarch records the relation "has material basis in germline mutation in" HGNC:29112, with autosomal recessive inheritance (HP:0000007).

**Genetic risk factors.**
- Parental consanguinity: both original families were consanguineous (PMID:31607425).
- No susceptibility loci or modifier genes are known.
- The 2026 case shows that compound heterozygosity also occurs (PMID:41738068).

**Environmental risk factors, protective factors, gene–environment interactions.** None reported. One preliminary clinical observation exists: a 2016 American Epilepsy Society abstract described fever- or illness-triggered seizures and status epilepticus in Saudi siblings homozygous for an IQSEC1 variant ([AES abstract 3.322](https://aesnet.org/abstractslisting/iqsec1---a-novel-gene-mutation-in-a-family-with-dravet-like-syndrome)). This is a meeting abstract, not peer-reviewed.

---

## 3. Phenotypes

The HPO annotations for OMIM:618687 are below (source: [HPO/JAX](https://ontology.jax.org/api/network/annotation/OMIM:618687), concordant with Monarch; frequencies derive from PMID:31607425, n=5).

| Phenotype | HPO ID | Frequency | Type | Onset / course (inferred from descriptions) |
|---|---|---|---|---|
| Short stature | HP:0004322 | 5/5 | Physical sign | Childhood; persistent |
| Severe intellectual disability | HP:0010864 | 5/5 | Neurocognitive | Lifelong, non-progressive |
| Global developmental delay | HP:0001263 | 5/5 | Developmental | Infancy |
| Motor delay | HP:0001270 | 5/5 | Developmental | Infancy |
| Generalized hypotonia | HP:0001290 | 5/5 | Sign | Infancy |
| Delayed ability to walk | HP:0031936 | 3/5 | Developmental | Early childhood |
| Seizure | HP:0001250 | 3/5 | Symptom | Infancy/childhood; episodic |
| Status epilepticus | HP:0002133 | 3/5 | Symptom | Episodic |
| Attention deficit hyperactivity disorder | HP:0007018 | 3/5 | Behavioral | Childhood |
| Aggressive behavior | HP:0000718 | 3/5 | Behavioral | Childhood |
| Absent speech | HP:0001344 | 2/5 | Developmental | Childhood ("aphasia" in the abstract) |
| Microcephaly | HP:0000252 | 2/5 | Sign | Not specified |
| Visual impairment | HP:0000505 | 1/5 | Symptom | Not specified |
| Gait ataxia | HP:0002066 | 1/5 | Sign | Not specified |

**Phenotypic expansion (PMID:41738068; Kashevarova et al., Am J Med Genet A 2026).** The patient was "an 8-year-old boy with short stature, speech delay, dysmorphic facial features, hypotonia, and behavioral disorders" who also had corpus callosum dysgenesis. The authors describe this as the first report of brain anomalies with IQSEC1 variants and recommend MRI ([PubMed](https://pubmed.ncbi.nlm.nih.gov/41738068/); [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ajmga.70062)). Suggested additional HPO labels (IDs not retrieved): abnormal corpus callosum morphology / dysgenesis of the corpus callosum; abnormal facial shape; delayed speech and language development.

**Seizure detail (AES 2016 abstract, non-peer-reviewed).**
- Onset at about 2 months; febrile seizures followed by generalized tonic-clonic, absence and myoclonic seizures.
- Recurrent status epilepticus triggered by fever; drug resistance.
- EEG initially normal, later showing background slowing and frontocentral sharp discharges.
- MRI/MRS and metabolic work-up unremarkable; SCN1A negative.
- One affected sibling died at 6 years.
- This is probably the Saudi family of Ansar 2019 (my inference). Authors overlap, and the abstract's variant, NM_014869.4:c.1004G>A (protein change printed as "p.(Agr335Gin)", evidently Arg335Gln), matches UniProt's numbering (R335Q) of the Saudi variant p.Arg321Gln.

**Quality-of-life impact.** No formal QoL instruments (EQ-5D, SF-36, PROMIS) have been reported. Severe ID with absent speech implies lifelong dependence for daily activities. Refractory seizures and aggression add caregiver burden (inference).

**Laboratory abnormalities.** None characteristic; metabolic screening was normal in the AES abstract.

---

## 4. Genetic / Molecular Information

**Gene.** IQSEC1 (HGNC:29112; NCBI Gene 9922; ENSG00000144711; UniProt Q6DN90), at 3p25.2. MANE Select transcript NM_001134382.3 / ENST00000613206.2 ([HGNC](https://rest.genenames.org/fetch/symbol/IQSEC1)). Aliases: BRAG2, GEP100, ARF-GEP100, KIAA0763.

**Protein.** 963 amino acids, with an IQ motif (134–163), SEC7 catalytic domain (517–710) and PH domain (774–866) ([UniProt Q6DN90](https://rest.uniprot.org/uniprotkb/Q6DN90.json)). The two original missense variants lie between the IQ motif and the SEC7 domain; p.Arg321 falls in a UniProt-annotated disordered region (312–332).

**Reported variants.**

| Variant (NM_001134382.3) | Family | Zygosity | ClinVar | Functional evidence |
|---|---|---|---|---|
| c.1028C>T p.Thr343Met (rs765723607; UniProt T357M) | Pakistani, consanguineous | Homozygous | VCV000695122, Pathogenic, no assertion criteria, 1 submission | Fails to rescue fly *schizo* lethality (PMID:31607425) |
| c.962G>A p.Arg321Gln (rs758170522; UniProt R335Q) | Saudi, consanguineous | Homozygous | VCV000695123, Likely pathogenic, criteria provided, multiple submitters, no conflicts (3 submissions) | Fails to rescue fly *schizo* lethality (PMID:31607425) |
| p.Pro1095ArgfsTer97 and p.Thr485Met (transcript and c. nomenclature not retrieved) | 8-year-old boy (authors affiliated in Tomsk, Russia) | Compound heterozygous | Not retrieved | None retrieved (PMID:41738068) |
| c.1470dup p.Tyr491fs (rs2125304158) | ClinVar only | Unknown | VCV001331647, Likely pathogenic, single submitter, condition "not provided" | None |

- ClinVar holds 344 IQSEC1 records, 25 of them pathogenic or likely pathogenic. Of those 25, 22 are large 3p copy-number/region records in which IQSEC1 is one of many genes ([ClinVar via E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&term=IQSEC1[gene]&retmax=0)).
- **Variant classes:** missense (hypomorphic or loss-of-function) and frameshift.
- **Origin:** germline. Somatic IQSEC1 fusions (e.g., IQSEC1::RAF1 in mesenchymal neoplasms, PMID:42236131) are unrelated to this disorder.
- **Functional consequence:** loss of function: "These data indicate that the variants behave as loss-of-function mutations." (PMID:31607425).
- **Population frequency and constraint:** exact gnomAD allele frequencies for the two missense variants were not retrieved. ClinGen displays gnomAD v4.0 constraint for ENST00000613206 as pLI 1 and LOEUF 0.47, with DECIPHER %HI 55.81 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:29112)). The gene is LoF-intolerant, yet heterozygous carrier parents are described as phenotypically unaffected (AES abstract).

**Gene–disease validity.**
- ClinGen Intellectual Disability and Autism GCEP: **Limited** for autosomal recessive complex neurodevelopmental disorder (MONDO:0100038, includes MIM 618687), dated 21 April 2026.
- GenCC submissions as displayed by ClinGen range from Limited to Strong.
- PanelApp: Green on DDG2P (biallelic); Amber ("watchlist") on the Genomics England Intellectual disability panel.

**Modifier genes, epigenetics, chromosomal abnormalities.** No modifier genes or epigenetic signatures are reported. No recurrent chromosomal abnormality causes IDDSSBA. 3p25 deletions encompassing IQSEC1 exist in ClinVar, but are multi-gene and would be causal for this recessive disorder only alongside a second-allele hit (inference).

---

## 5. Environmental Information

Not applicable. This is a monogenic disorder with no known toxic, lifestyle or infectious contributors. Fever or intercurrent illness may precipitate seizures and status epilepticus (AES 2016 abstract; low-level evidence).

---

## 6. Mechanism / Pathophysiology

**Causal chain.**

1. **Bi-allelic IQSEC1 variants** (missense p.Arg321Gln or p.Thr343Met, or frameshift plus missense) **lead to** loss or severe reduction of IQSEC1/BRAG2 function. *Demonstrated in vivo by failure to rescue fly lethality: "the p.Arg321Gln and p.Thr343Met variants failed to rescue embryonic lethality"; PMID:31607425. Direct GEF-activity loss of the mutant proteins was not confirmed from the sources retrieved.*
2. Loss of IQSEC1 GEF function **results in** reduced GDP→GTP exchange on ARF6 (and ARF1) at postsynaptic and endosomal membranes. *Inferred for patients; the normal function is established: UniProt; PMID:20547133.*
3. Reduced ARF6 activation **leads to** two branches:
   - **3a. Impaired activity-dependent AMPA-receptor endocytosis.** IQSEC1 binds GluA2 (GRIA2), and receptor-triggered ARF6 activation internalizes synaptic AMPARs. Scholz et al. call this "the convergent step of different forms of LTD", and deleting BRAG2 in CA1 neurons prevents LTD (mouse; PMID:20547133). The BRAG2a isoform, anchored through PSD-95 and endophilin 3, mediates mGluR-dependent AMPAR internalization (rodent neurons; PMID:32341099). Conditional Iqsec1 deletion impairs mGluR-LTD in wild-type slices (PMID:33125726).
   - **3b. Dysregulated ARF6-dependent actin and membrane remodeling** in dendritic spines and growth cones. Conditional Iqsec1 deletion in mouse cortical neurons increases dendritic spine density with immature spine morphology (PMID:31607425). The fly ortholog *schizo* is required for midline growth-cone guidance (PMID:31607425, abstract).
4. Branches 3a and 3b **result in** defective synaptic depression, pruning and maturation of excitatory synapses during postnatal development. IQSEC1 becomes the dominant NMDAR-coupled ARF6 GEF after the GluN2B→GluN2A switch, with BRAG2 depletion reducing AMPAR miniature events at postnatal weeks 4–5 (rodent; PMID:26884337). *The link to human circuit dysfunction is inferred.*
5. Abnormal excitatory circuit refinement **leads to** intellectual disability, absent speech, hypotonia/motor delay, behavioral dysregulation and, plausibly through excitation/inhibition imbalance, seizures. *Inferred.*
6. **Branch – axon guidance:** by analogy with *schizo*, defective commissural guidance could **lead to** corpus callosum dysgenesis (reported in 1 patient, PMID:41738068). *Speculative; n=1.*
7. **Branch – growth:** short stature (5/5) has **no demonstrated mechanism**. Candidates are non-neuronal ARF6 trafficking roles or hypothalamic–pituitary effects (speculative). Supporting a broad developmental role, constitutive Iqsec1 knockout mice show "embryonic lethality with severe growth retardation" in ~99% of homozygotes, with loss of large apical vacuoles in the visceral endoderm (PMID:39561249).
8. **Branch – vision:** *schizo* is required in fly photoreceptors for phototransduction (PMID:31607425), and BRAG2a "is a novel component of the photoreceptor DGC" (dystrophin-associated glycoprotein complex) at mouse photoreceptor terminals (PMID:28744553). This may relate to the visual impairment in 1/5 patients. *Inferred.*

**Upstream versus downstream.** Upstream: GEF loss and reduced ARF6-GTP. Intermediate: AMPAR trafficking and actin/spine remodeling. Downstream: circuit dysfunction and clinical features.

**Related disease biology.** ARF6 is persistently dysregulated in Fmr1-knockout (fragile X) neurons, and IQSEC1 or IQSEC2 knockdown reproduces that imbalance (PMID:33125726). This places IDDSSBA within a shared ARF6-synaptopathy group that includes X-linked IQSEC2 disorder (review: PMID:27369185, "IQSEC1 binds to PSD-95").

**Checklist items.**
- Pathways: ARF6 small-GTPase signaling; clathrin/endophilin-mediated AMPAR endocytosis; NMDAR and mGluR-dependent LTD; actin cytoskeleton.
- Metabolic, immune, tissue-damage and epigenetic mechanisms: none reported.
- Molecular profiling (transcriptomics, proteomics, single-cell, spatial, multi-omics, CRISPR screens): no patient-derived data found. A proteomic study lists IQSEC1 among calpain-5 substrates (PMID:40650235); relevance to the disease is unknown.

**Suggested ontology labels (IDs to be resolved).**
- GO biological process: regulation of ARF protein signal transduction; long-term synaptic depression; AMPA glutamate receptor internalization / receptor-mediated endocytosis; dendritic spine morphogenesis; axon guidance; actin cytoskeleton organization.
- GO molecular function: guanyl-nucleotide exchange factor activity.
- CL: pyramidal neuron (hippocampal CA1, cortical); glutamatergic neuron; retinal photoreceptor cell.

---

## 7. Anatomical Structures Affected

- **Primary organ system:** central nervous system — cerebral cortex and hippocampus (excitatory synapses); corpus callosum (1 patient).
- **Secondary:** skeletal/growth axis (short stature, microcephaly 2/5); visual system (1/5); muscle tone (central hypotonia).
- **Cell level:** excitatory pyramidal neurons of cortex and hippocampal CA1 (mouse evidence); photoreceptor terminals (mouse and fly).
- **Subcellular:** postsynaptic density, cytoplasm, nucleus and synaptic/cytoplasmic vesicles (UniProt). Suggested GO cellular component labels: postsynaptic density; glutamatergic synapse; dendritic spine.
- **Lateralization:** bilateral/generalized.
- **Suggested UBERON labels (IDs not retrieved):** brain; cerebral cortex; hippocampus (CA1 field); corpus callosum; retina.

---

## 8. Temporal Development

- **Onset:** congenital or infantile. Hypotonia and developmental delay appear from infancy; seizures began at about 2 months in the AES-abstract family; walking came just before age 3 in that family.
- **Course:** chronic, lifelong, apparently static neurodevelopmental impairment with episodic seizures and status epilepticus. No regression or staging has been described. Natural history beyond childhood is unknown.
- **Remission:** none reported.
- **Critical period:** rodent data place IQSEC1's synaptic role in postnatal maturation after the NMDAR subunit switch (PMID:26884337). The therapeutic implication is speculative.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (HP:0000007).
- **Penetrance:** assumed complete in bi-allelic individuals (PanelApp records "Complete"). Heterozygotes are unaffected.
- **Expressivity:** variable for seizures, behavior, microcephaly and brain malformation; consistent for ID and short stature.
- **Epidemiology:** prevalence is unknown and under 1 per 1,000,000 is likely. Three families and about six affected individuals have been published. As of 2026, the authors of PMID:41738068 state that only two families had previously been described.
- **Anticipation, germline mosaicism, founder effects:** none reported. Each family carries a private variant.
- **Consanguinity:** present in 2 of 3 families.
- **Carrier frequency:** not established; expected to be very low.
- **Populations:** Pakistani, Saudi Arabian, and one patient reported from a Russian center.
- **Sex ratio and age distribution:** not determinable; all reported patients are children.

---

## 10. Diagnostics

- **Genetic testing (definitive).** Exome or genome sequencing with trio analysis is the route. IQSEC1 is included in DDG2P (green) and the Genomics England Intellectual disability panel (amber). Single-gene testing is rarely indicated.
  - Chromosomal microarray may show regions of homozygosity in consanguineous families or 3p25 deletions unmasking a recessive allele.
  - Karyotype, FISH, mitochondrial DNA and repeat-expansion testing are non-contributory.
  - GTR test counts were not retrievable.
- **Variant interpretation.** Most IQSEC1 missense variants are VUS, and ClinGen validity is Limited. The Drosophila *schizo* rescue assay is the only published functional test (PMID:31607425).
- **Imaging.** Brain MRI is recommended (corpus callosum dysgenesis, PMID:41738068). MRI/MRS was unremarkable in the AES-abstract siblings.
- **Electrophysiology.** EEG where seizures occur (background slowing and frontocentral sharp discharges in the AES abstract).
- **Laboratory, biomarkers, biopsy, omics.** No specific biomarkers exist; metabolic screens were normal. No RNA-seq, methylation episignature or proteomic diagnostic has been described.
- **Clinical criteria.** None exist; the diagnosis is molecular.
- **Differential diagnosis.**
  - IQSEC2-related X-linked ID/epileptic encephalopathy.
  - Other autosomal recessive ID with short stature.
  - SCN1A-negative Dravet-like encephalopathy when fever-sensitive seizures dominate (AES abstract).
  - Fragile X syndrome.
- **Screening.** No newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Survival:** there are no survival statistics. One affected child reportedly died at 6 years without a diagnosis (AES abstract; cause not stated).
- **Morbidity:** severe lifelong intellectual disability, absent or minimal speech, motor delay with eventual ambulation in most, short stature, behavioral problems, and potentially drug-resistant epilepsy with status epilepticus.
- **Prognostic factors and biomarkers:** none established. Seizure burden and status epilepticus plausibly worsen outcome (inference).
- **Recovery potential:** developmental gains are slow; no recovery has been documented.
- **QoL measures:** none published.

---

## 12. Treatment

There is no disease-specific or approved therapy, and no treatment trials, response rates or pharmacogenomic data were found. Management is supportive and extrapolated from general practice for neurodevelopmental disorders.

- **Seizures:** standard antiseizure medication. The AES abstract reports continued seizures "despite multiple medication trials", with drugs unnamed. Fever management and rescue plans for status epilepticus are sensible.
- **Behavior (ADHD, aggression):** behavioral therapy and standard pharmacotherapy; no disorder-specific evidence.
- **Rehabilitation:** physiotherapy, occupational therapy, and speech/augmentative communication.
- **Growth:** endocrine evaluation of short stature. No growth hormone data were retrieved.
- **Vision:** ophthalmological assessment.
- **Gene, RNA and cell therapy:** none in development to my knowledge from the sources retrieved. Dosage will matter, because overexpression of reference IQSEC1 cDNA was lethal in flies (PMID:31607425).
- **Targeted pharmacology (context only):** peptides that block the BRAG2–GluA2 interaction to inhibit AMPAR endocytosis are being developed for ischemic stroke (rat tMCAO; PMID:41708290, PMID:41632558). These inhibit the pathway already deficient in IDDSSBA, so they are not therapeutic candidates here.
- **Suggested NCIT intervention labels (IDs not retrieved):** Anticonvulsant Agent; Physical Therapy; Occupational Therapy; Speech Therapy; Behavioral Intervention; Genetic Counseling; Supportive Care.

---

## 13. Prevention

- **Primary:** genetic counseling for the 25% recurrence risk in autosomal recessive inheritance; carrier testing of relatives, especially in consanguineous kindreds; prenatal or preimplantation genetic testing once variants are known.
- **Secondary:** early genomic diagnosis in infants with hypotonia, delay and poor growth; early developmental intervention; MRI and EEG surveillance.
- **Tertiary:** seizure action plans, fever control, growth and vision monitoring, behavioral support.
- **Not applicable:** immunization-based, public-health or environmental prevention, and pharmacological prophylaxis.

---

## 14. Other Species / Natural Disease

No naturally occurring IQSEC1 disease in animals was found (OMIA was not queried directly). There is no zoonotic or transmissible dimension. Orthologs ([Alliance of Genome Resources](https://www.alliancegenome.org/api/gene/HGNC:29112/orthologs?limit=50)):

| Species | Gene | ID |
|---|---|---|
| Mouse | Iqsec1 | MGI:1196356 (NCBI Gene 232227) |
| Rat | Iqsec1 | RGD:1596313 |
| Zebrafish | iqsec1a / iqsec1b | ZFIN:ZDB-GENE-120813-2 / ZDB-GENE-120813-1 |
| Drosophila | Iqsec (*schizo*/*siz*) | FBgn0026179 |
| C. elegans | bris-1 | WBGene00019726 |
| Xenopus tropicalis | iqsec1 | XB-GENE-997008 |

The ARF6-GEF function is conserved from flies to humans: human IQSEC1 partially rescues *schizo* loss (PMID:31607425).

---

## 15. Model Organisms

| Model | Type | Findings | Recapitulation / limits |
|---|---|---|---|
| *Drosophila schizo* loss-of-function with human cDNA rescue (PMID:31607425) | Invertebrate; humanized rescue | Loss causes embryonic lethality and midline growth-cone guidance defects. Reference human cDNA rescues to second-instar larvae; patient variants do not. Required in photoreceptors for phototransduction. | Serves as a variant-pathogenicity assay; lethality is not the human phenotype. |
| Fly overexpression (PMID:31607425) | Transgenic | "Overexpression of the reference IQSEC1 cDNA in wild-type flies is lethal"; variant cDNAs are tolerated. | Indicates dosage sensitivity. |
| Mouse conditional Iqsec1 deletion in cortical neurons (PMID:31607425) | Conditional knockout | Increased dendritic spine density with immature morphology. | Cellular correlate of ID; behavior and growth not reported in the abstract. |
| Mouse conditional deletion in CA1 / hippocampal neurons (PMID:20547133; PMID:33125726) | Conditional knockout | Loss of mGluR- and NMDAR-dependent LTD. MGI summarizes: "fail to exhibit mGluR- and NMDAR-mediated long term depression". | Models the synaptic plasticity defect only. |
| Mouse constitutive Iqsec1 knockout, CRISPR (PMID:39561249) | Knockout | ~99% embryonic lethality with severe growth retardation; visceral endoderm apical vacuole defect. | Much more severe than the human disease, which suggests patient missense alleles are hypomorphic (inference). |
| Rodent neuron knockdown (PMID:32341099; PMID:26884337) | In vitro | Blocked mGluR-dependent AMPAR internalization; reduced AMPAR miniature currents at later developmental stages. | Mechanistic only. |

**Gaps.**
- No patient-variant knock-in mouse, zebrafish model or patient iPSC-derived neuron study was found.
- IMPC lists no significant phenotypes for Iqsec1 ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1196356)).
- MGI lists 6 alleles (4 targeted, 1 gene-trap, 1 spontaneous) ([MGI](https://www.informatics.jax.org/marker/MGI:1196356)).

**Resources.** MGI, IMPC, FlyBase (FBgn0026179), ZFIN, WormBase, Alliance of Genome Resources.

---

## Key references

| PMID | Citation | Evidence type |
|---|---|---|
| 31607425 | Ansar M, et al. Am J Hum Genet 2019;105(5):907-920. doi:10.1016/j.ajhg.2019.09.013 | Human clinical, fly, mouse |
| 41738068 | Kashevarova AA, et al. Am J Med Genet A 2026;200(7):1651-1656. doi:10.1002/ajmga.70062 | Human case report |
| 20547133 | Scholz R, et al. Neuron 2010;66(5):768-780. doi:10.1016/j.neuron.2010.05.003 | Mouse / in vitro |
| 32341099 | Fukaya M, et al. J Neurosci 2020;40(22):4277-4296. doi:10.1523/jneurosci.1645-19.2020 | Rodent / in vitro |
| 26884337 | Elagabani MN, et al. J Biol Chem 2016;291(17):9105-9118. doi:10.1074/jbc.m115.691717 | Rodent neurons |
| 33125726 | Briševac D, et al. J Neurochem 2021;157(3):666-683. doi:10.1111/jnc.15230 | Mouse |
| 39561249 | Sakagami H, et al. FEBS Lett 2025;599(4):581-591. doi:10.1002/1873-3468.15058 | Mouse knockout |
| 28744553 | Sakagami H, et al. Invest Ophthalmol Vis Sci 2017;58(9):3795-3803. doi:10.1167/iovs.17-21746 | Mouse retina |
| 27369185 | Um JW. Neurosci Res 2017;116:54-59. doi:10.1016/j.neures.2016.06.007 | Review |
| 41708290 | Liang R, et al. J Med Chem 2026;69(5):5594-5609. doi:10.1021/acs.jmedchem.5c02803 | Preclinical pharmacology |
| — | Abd Majid T, et al. AES 2016, abstract 3.322 ([link](https://aesnet.org/abstractslisting/iqsec1---a-novel-gene-mutation-in-a-family-with-dravet-like-syndrome)) | Human, meeting abstract |

PMID:41632558, PMID:40650235 and PMID:42236131 are cited in the text from PubMed listing titles only; their abstracts were not retrieved.

**Database sources:** [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5231462) · [Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0032870) · [HPO/JAX](https://ontology.jax.org/api/network/annotation/OMIM:618687) · [UniProt Q6DN90](https://rest.uniprot.org/uniprotkb/Q6DN90.json) · [HGNC](https://rest.genenames.org/fetch/symbol/IQSEC1) · [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:29112) · [PanelApp](https://panelapp.genomicsengland.co.uk/api/v1/genes/IQSEC1/?format=json) · [Alliance](https://www.alliancegenome.org/api/gene/HGNC:29112/orthologs?limit=50) · [MGI](https://www.informatics.jax.org/marker/MGI:1196356) · [IMPC](https://www.mousephenotype.org/data/genes/MGI:1196356)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 6 |
| Off topic | 4 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1016/j.neures.2016.06.007` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:20547133` (3 mentions) - AMPA receptor signaling through BRAG2 and Arf6 critical for long-term synaptic depression.
  - shared terms: none
- `PMID:26884337` (3 mentions) - Subunit-selective N-Methyl-d-aspartate (NMDA) Receptor Signaling through Brefeldin A-resistant Arf Guanine Nucleotide Exchange Factors BRAG1 and BRAG2 during Synapse Maturation.
  - shared terms: none
- `PMID:41708290` (1 mention) - Discovery of Stable and Permeable N-Methylated Cyclic Peptides to Block the Endocytosis of GluA2 AMPAR for Ischemic Stroke Therapy.
  - shared terms: none
- `PMID:41632558` (2 mentions) - Stapled Peptides with Therapeutic Potential for Ischemic Stroke by Blocking the Endocytosis of GluA2 AMPAR.
  - shared terms: none

Weighed against this report's own most characteristic terms: `iqsec1`, `abstract`, `seizure`, `variant`, `stature`, `developmental`, `aes`, `disorder`, `intellectual`, `behavioral`, `recessive`, `autosomal`, `patient`, `disability`, `rescue`, `delay`, `epilepticus`, `status`, `hypotonia`, `label`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 17 |
| Terms named correctly | 15 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032870` (6 mentions) - the report calls it "MONDO"; MONDO calls it **intellectual developmental disorder with short stature and behavioral abnormalities**
- `DOID:0111674` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **intellectual developmental disorder with short stature and behavioral abnormalities**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `MGI`, `RGD`.