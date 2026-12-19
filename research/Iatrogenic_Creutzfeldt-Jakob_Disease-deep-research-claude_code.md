---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T11:22:27.116864'
end_time: '2026-12-02T11:51:29.610818'
duration_seconds: 1742.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Iatrogenic Creutzfeldt-Jakob Disease
  mondo_id: MONDO:0034976
  category: Infectious
  causal_genes: not recorded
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 4
  num_turns: 23
  total_cost_usd: 5.487646815000001
  session_id: 84960180-36b8-4b74-9e75-6fcad340d8fc
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 184
  retrieval_calls: 180
  assistant_text_blocks: 6
citation_count: 21
reference_validation:
  total_references: 45
  verified: 45
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 19
  quotes_valid: 19
  relevance_assessed: 45
  on_topic: 27
  off_topic: 1
  off_topic_references:
  - PMID:224433
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 90
  verified: 75
  not_found: 0
  obsolete: 0
  unverifiable: 15
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 6
  labels_mismatched: 9
  mislabelled_terms:
  - term_id: HP:0002066
    reported_labels:
    - Clinical sign
    ontology_label: Gait ataxia
  - term_id: HP:0001310
    reported_labels:
    - Clinical sign
    ontology_label: Dysmetria
  - term_id: HP:0002344
    reported_labels:
    - Clinical course
    ontology_label: Progressive neurologic deterioration
  - term_id: HP:0000639
    reported_labels:
    - Clinical sign
    ontology_label: Nystagmus
  - term_id: HP:0002321
    reported_labels:
    - Symptom
    ontology_label: Vertigo
  - term_id: HP:0002071
    reported_labels:
    - Clinical sign
    ontology_label: Abnormality of extrapyramidal motor function
  - term_id: HP:0012672
    reported_labels:
    - Clinical sign
    ontology_label: Akinetic mutism
  - term_id: HP:0100785
    reported_labels:
    - Symptom
    ontology_label: Insomnia
  - term_id: HP:0001347
    reported_labels:
    - Clinical sign
    ontology_label: Hyperreflexia
  labels_variant: 1
  unresolvable_prefixes:
  - GARD
  - NANDO
  - MIM
  service_unreachable: 7
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Iatrogenic Creutzfeldt-Jakob Disease
- **MONDO ID:** MONDO:0034976 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Infectious

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Iatrogenic Creutzfeldt-Jakob Disease** covering all of the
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

Clocking in. I'll pull sources first, then write the report.

Curl's off the table, so I'll use web search plus the fetch agent.

PubMed is behind a cookie wall for the fetcher. Trying Europe PMC's REST service instead.

Europe PMC works where PubMed blocked. Continuing retrieval.

Sources are in. Writing the report to disk first, then presenting it.

# Iatrogenic Creutzfeldt-Jakob Disease (MONDO:0034976) — Disease Characteristics Research Report

**Interpretation note / scope:** The template lists "Causal gene(s): not recorded." That is correct for this entity: iatrogenic CJD (iCJD) is an **acquired, transmitted** prion disease with **no causal germline mutation**. The gene that matters is **PRNP** (HGNC:9449, "prion protein (Kanno blood group)", 20p13, Ensembl ENSG00000171867, NCBI Gene 5621, UniProt P04156, OMIM 176640, MANE Select NM_000311.5) — but here PRNP acts as the *host substrate and susceptibility/incubation-time modifier* (chiefly the codon 129 M/V polymorphism, UniProt VAR_006467, rs1799990), not as the cause. Identifiers retrieved from the HGNC REST service and UniProt REST in this session. Causation is iatrogenic inoculation of exogenous PrP^Sc from a human donor with undiagnosed prion disease.

**Retrieval caveat applying to the whole report:** PubMed article pages were blocked by a cookie/CAPTCHA wall in this session, so bibliographic data and abstract quotes were retrieved from the **Europe PMC REST API**, CDC EID article/table pages, CDC clinical pages, NCBI MedGen, the Monarch Initiative API, EBI OLS4, HGNC REST and UniProt REST. **Orphanet (ORPHA576379) was behind a bot-check and could not be read**, so Orphanet-specific fields (prevalence class, ICD-10 mapping, age-of-onset class) are flagged as unverified below. Quotes from non-preapproved sources are short verbatim fragments.

---

## 1. Disease Information

### Overview

Iatrogenic CJD is a rare, acquired, uniformly fatal human prion disease caused by accidental transmission of prions during medical or surgical treatment. MedGen's record (ORDO-sourced definition) describes it as "A rare acquired human prion disease characterized by progressive, invariably fatal neurodegeneration," with accidental transmission via growth hormone, gonadotrophin, dura mater, corneal graft, or contaminated neurosurgical instruments (NCBI MedGen UID 908476).

The definitive modern synthesis is Brown P, Brandel JP, Sato T, Nakamura Y, MacKenzie J, Will RG, Ladogana A, Pocchiari M, Leschek EW, Schonberger LB. "Iatrogenic Creutzfeldt-Jakob disease, final assessment." *Emerg Infect Dis.* 2012 Jun;18(6):901–907 (**PMID 22607808**; doi:10.3201/eid1806.120116). Its abstract states: "The era of iatrogenic Creutzfeldt-Jakob disease (CJD) has nearly closed"; the principal sources were "contaminated growth hormone (226 cases) and dura mater grafts (228 cases)"; and "No new sources of disease have been identified."

An earlier benchmark is Brown P, Preece M, Brandel JP, et al. "Iatrogenic Creutzfeldt-Jakob disease at the millennium." *Neurology.* 2000 (**PMID 11071481**).

CDC states that "Less than 1% of CJD cases are classified as iatrogenic," against ~85% sporadic and 5–15% familial, with global CJD incidence "about 1 to 2 cases per 1 million people" (CDC, CJD Clinical Overview, last updated 21 Jan 2026).

### Key identifiers (retrieved)

| Resource | Identifier | Source |
|---|---|---|
| Mondo | **MONDO:0034976** "iatrogenic Creutzfeldt-Jakob disease" | Monarch API `/v3/api/entity/MONDO:0034976`; EBI OLS4 |
| Orphanet | **ORPHA576379** | Mondo xref / MedGen |
| MedGen | **908476** ("Iatrogenic Jakob-Creutzfeldt disease") | NCBI MedGen |
| UMLS CUI | **C2349757** | MedGen; Mondo xref |
| SNOMED CT | **715662009** | MedGen |
| GARD | **GARD:0022329** | Mondo xref |
| NANDO (Japan Nanbyo) | **NANDO:1200193** | Mondo xref |
| ICD-11 Foundation | **437591130** (`http://id.who.int/icd/entity/437591130`) | Mondo xref / OLS4 exact match |
| OMIM | **None for iCJD as an entity.** PRNP = OMIM 176640; CJD phenotype MIM 123400 | HGNC; UniProt P04156 |
| MeSH | **Not present** in the Mondo or MedGen cross-references retrieved | Monarch API; MedGen |
| ICD-10 | **No ICD-10 xref retrieved** for MONDO:0034976. A81.0 "Creutzfeldt-Jakob disease" exists as a generic CJD code, but I could not verify an iatrogenic-specific mapping | Monarch API (negative); web search (unresolved) |

Mondo places iCJD under two parents: **MONDO:0018686** "acquired Creutzfeldt-Jakob disease" and **MONDO:0043544** "nosocomial infection"; it has no subclasses (`has_children: false`, OLS4).

### Synonyms

From MedGen 908476: "Iatrogenic Creutzfeldt-Jakob disease", "Iatrogenic Jakob-Creutzfeldt disease", "Iatrogenic MCJ", "**iCJD**". Route-specific designations used in the literature: **dCJD** (dura mater graft-associated), **c-hGH-associated iCJD**, **CJD-MMiK** (a Japanese neurosurgery-linked subtype; Hamaguchi et al. 2020). The Monarch record returned `synonyms: null` — Mondo itself carries no synonyms for this term.

### Information provenance

Evidence for iCJD is overwhelmingly **aggregated, registry- and surveillance-derived** rather than EHR-derived: national CJD surveillance systems (EUROCJD/NCJDRSU, the Japanese CJD Surveillance Committee, CDC's National Prion Disease Pathology Surveillance Center), treated-cohort follow-up studies (UK MRC hGH cohort; US National Hormone and Pituitary Program), and autopsy case series. Representative aggregate sources: Brown 2012 (PMID 22607808); Ae R, Hamaguchi T, Nakamura Y, et al. "Update: Dura Mater Graft-Associated Creutzfeldt-Jakob Disease — Japan, 1975–2017." *MMWR* 2018 (**PMID 29518068**); Ladogana A, Puopolo M, Croes EA, et al. *Neurology* 2005 (**PMID 15883321**).

---

## 2. Etiology

### Disease causal factors

The cause is **infectious/transmissible**: inoculation of PrP^Sc from human tissue or a tissue-derived product sourced from a donor with unrecognized prion disease. There is no genetic cause and no required environmental toxin. The prion hypothesis itself: Prusiner SB. "Novel proteinaceous infectious particles cause scrapie." *Science* 1982 Apr 9;216(4542):136–144 (**PMID 6801762**).

**Documented transmission routes and worldwide case counts (Brown 2012, Table 1, "Global distribution of cases of iatrogenic Creutzfeldt-Jakob disease"):**

| Route | Cases (total row) |
|---|---|
| Dura mater grafts | 228 |
| Surgical instruments | 4 |
| Stereotactic EEG depth needles | 2 |
| Corneal transplants | 2 |
| Cadaveric pituitary growth hormone | 226 |
| Cadaveric pituitary gonadotropin | 4 |
| Packed red blood cells (vCJD) | 3 |
| **Total** | **469** |

Country-level single values unambiguous in the retrieved table: Japan 142 (dura mater), Spain 14 (dura mater), France 119 (growth hormone), UK 65 (growth hormone), US 29 (growth hormone), Argentina 1. Brown 2012 prose adds attack rates: France 119/1,880 recipients (6.3%), UK 65/1,800 (3.6%), US 29/7,700 (0.4%); and "In the United States, there have been only 4 cases of dura mater–associated disease." Table footnotes record that growth hormone used in Brazil and New Zealand was US-manufactured and that used in Qatar was French-manufactured, and that possible single corneal and growth-hormone cases in several countries are excluded.

Brown 2000 (PMID 11071481) quantified route-specific risk: "The proportion of recipients acquiring CJD from growth hormone varies from 0.3 to 4.4% in different countries"; "acquisition from dura mater varies between 0.02 and 0.05% in Japan (where most cases occurred)."

CDC's infection-control page states iatrogenic transmission "has been reported in more than 500 patients," mostly from contaminated growth hormone and dura mater grafts, and that for neurosurgical-instrument transmission "No such transmission has been reported since 1976, when decontamination procedures were improved."

**Landmark route-establishing primary reports retrieved:**
- Neurosurgery / stereotactic depth electrodes: Bernoulli C, Siegfried J, Baumgartner G, et al. "Danger of accidental person-to-person transmission of Creutzfeldt-Jakob disease by surgery." *Lancet* 1977;1:478–479 (**PMID 65575**; letter, no abstract).
- Corneal graft: Heckmann JG, Lang CJ, Petruch F, et al. *J Neurol Neurosurg Psychiatry* 1997 (**PMID 9328261**) — "Thirty years earlier the patient had undergone corneal transplantation for keratoconus," and "death was caused by intercurrent pneumonia subsequent to subacute spongiform encephalopathy confirmed by necropsy."
- Blood components (variant CJD): Llewelyn CA, Hewitt PE, Knight RS, et al. *Lancet* 2004;363(9407):417–421 (**PMID 14962520**) — "48 individuals were identified as having received a labile blood component from a total of 15 donors"; "One of these recipients was identified as developing symptoms of vCJD 6.5 years after receiving a transfusion"; absent transfusion transmission, the chance of such a case "is about 1 in 15000 to 1 in 30000."
- Cadaveric pituitary growth hormone cohorts: Buchanan CR, Preece MA, Milner RD. *BMJ* 1991 (**PMID 2025705**) — "Six patients died of Creutzfeldt-Jakob disease…"; Swerdlow AJ, Higgins CD, Adlard P, et al. *Neurology* 2003 (**PMID 14504321**) — "CJD developed in 38 patients"; "the estimated lifetime cumulative risk of CJD in Wilhelmi-treated patients was 4.5%"; "The peak risk of CJD was estimated to occur 20 years after first exposure."

### Risk factors

**Genetic risk factors — PRNP codon 129 (p.Met129Val; rs1799990).** The only well-established host genetic determinant. Collinge J, Palmer MS, Dryden AJ. "Genetic predisposition to iatrogenic Creutzfeldt-Jakob disease." *Lancet* 1991;337(8755):1441–1442 (**PMID 1675319**; the most-cited iCJD paper, 339 citations per Europe PMC): "In the UK, 1908 individuals were exposed to potentially contaminated growth hormone, of whom 6 have so far manifested CJD," and "4 had the uncommon valine 129 homozygous genotype indicating genetic susceptibility to prion infection."

Brandel JP, Preece M, Brown P, et al. *Lancet* 2003;362:128–130 (**PMID 12867116**): "The proportion of MM genotype in UK patients was surprisingly low (4%) compared with that in French patients (62%)"; "An excess of VV homozygotes was noted among those with iatrogenic CJD compared with sporadic CJD cases." This France/UK divergence implies the *prion strain* in the contaminated product interacts with host codon 129 — a genotype–inoculum interaction, not a fixed susceptibility ranking.

**Brown 2012 Table 3 ("Comparison of PRNP codon 129 genotype frequencies and incubation periods in growth hormone– and dura mater–associated cases of iatrogenic CJD"), % genotype / mean incubation in years:**

| Group | MM | VV | Homozygotes | Heterozygotes |
|---|---|---|---|---|
| Healthy Caucasian, % | 40 | 10 | 50 | 50 |
| European sporadic CJD, % | 67 | 17 | 84 | 16 |
| Healthy Japanese, % | 92 | 0 | 92 | 8 |
| Japanese sporadic CJD, % | 97 | 1 | 98 | 2 |
| hGH France (n=111), % | 54 | 15 | 69 | 31 |
| hGH France, incubation y | 12 | 9 | 11 | 17 |
| hGH UK (n=28), % | 4 | 50 | 54 | 46 |
| hGH UK, incubation y | 21 | 18 | 20 | 23 |
| hGH US (n=11), % | 55 | 18 | 73 | 27 |
| hGH US, incubation y | 21 | 18 | 20 | 23 |
| hGH combined (n=150), % | 45 | 22 | 67 | 33 |
| hGH combined, incubation y | 13 | 12 | 13 | 17 |
| Dura mater Japan (n=54), % | 96 | 0 | 96 | 4 |
| Dura mater Japan, incubation y | 16 | NA | 16 | 13 |
| Dura mater non-Japan (n=54), % | 65 | 15 | 80 | 20 |
| Dura mater non-Japan, incubation y | 12 | 12 | 12 | 16 |
| Dura mater combined (n=108), % | 81 | 7 | 88 | 12 |
| Dura mater combined, incubation y | 14 | 12 | 14 | 16 |

*Caveat: the retrieved UK and US hGH incubation rows are numerically identical (21/18/20/23), which may be a table-extraction artifact; verify against the published PDF before loading into a knowledge base.* Non-Japan dura mater cases comprised France 11, Spain 11, Germany 10, Italy 8, Netherlands 5, and 1–2 each from six other countries (Table 3 footnote). The Japan dura mater genotype data is attributed to a personal communication (Kanazawa University Hospital).

Rudge P, Jaunmuktane Z, Adlard P, et al. "Iatrogenic CJD due to pituitary-derived growth hormone with genetically determined incubation times of up to 40 years." *Brain* 2015;138(Pt 11):3386–3399 (**PMID 26268531**): "Of the 77 patients who have developed iatrogenic Creutzfeldt-Jakob disease, 56 have been genotyped," and "The incubation period of iatrogenic Creutzfeldt-Jakob disease is significantly different between all three genotypes."

**Environmental / exposure risk factors (the actual drivers):**
- Receipt of cadaveric pituitary-derived hGH (treatment era ~1959–1985) or gonadotropin.
- Receipt of a cadaveric dura mater graft, especially pre-1987 lots.
- Neurosurgery with inadequately decontaminated instruments or reused stereotactic depth electrodes.
- Penetrating corneal graft.
- Transfusion of labile blood components from a donor who later developed vCJD.
- **Dose/duration of exposure** (cumulative hGH exposure; PMID 14504321).
- **Younger age at exposure** is characteristic (hGH recipients treated in childhood; PMID 38287166) but reflects indication, not biological susceptibility.
- **Country/era of product manufacture**, a strong determinant via strain and purification method (Brown 2012; PMID 12867116).

Hamaguchi T, Sakai K, Noguchi-Shinohara M, et al. *J Neurol Neurosurg Psychiatry* 2013 (**PMID 23595947**): "Data were obtained for 142 dCJD patients in Japan and 53 dCJD patients elsewhere"; "Patients with dCJD in Japan received dura mater graft more often for non-life-threatening conditions," differences "significantly different between Japan and other countries (p<0.001)" — a *practice-pattern* risk factor.

**Sex and family history:** No sex-specific susceptibility was retrieved; observed sex ratios track the treated population. Family history is not a risk factor — by definition iCJD excludes inherited prion disease (Ribeiro 2025: "genetic analysis was negative for pathogenic mutations").

### Protective factors

- **PRNP codon 129 heterozygosity (MV)** is the best-supported protective/incubation-prolonging genotype. UniProt P04156 annotates the valine-129 allele as protective in heterozygotes against acquired, sporadic and some inherited prion diseases (VAR_006467). Brown 2012 Table 3 shows longer mean incubation in heterozygotes (hGH combined: 17 y MV vs 13 y homozygotes). Rudge 2015 found incubation significantly different across all three genotypes.
- **Removal of the exposure** is the only true environmental protective factor: cadaveric hGH was withdrawn in 1985 and replaced by recombinant hGH; cadaveric dura mater grafts were replaced. Brown 2012: "No new sources of disease have been identified."
- Donor screening: Netuková M, Okál M, Studený P, et al. "Optimizing Corneal Transplant Safety: The Impact of Mandatory Prion Protein Testing on Iatrogenic Creutzfeldt-Jakob Disease Prevention in the Czech Republic." *Cornea* 2024 (**PMID 39297313**): "A total of 8030 donors were tested"; "The remaining 8026 tests yielded negative results confirming the safety of donor screening"; "We did not observe any cases of proven transmissible spongiform encephalopathies (TSEs)."
- **No dietary, lifestyle or nutritional protective factor has been established** and none should be asserted. The PRNP G127V kuru-resistance variant is often cited in this context; I did **not** retrieve a source for it in this session and therefore do not assert it.

### Gene–environment interactions

The central G×E interaction is **PRNP codon 129 genotype × prion strain/route of inoculum**, and it is demonstrated, not inferred:

1. **Genotype × product origin.** UK hGH-iCJD was 4% MM and 50% VV; French hGH-iCJD was 62% MM (PMID 12867116; Brown 2012 Table 3). Same drug class, different manufacturing and presumably different strain/dose → inverted genotype selection.
2. **Genotype × incubation period.** Heterozygotes consistently show the longest incubation (Brown 2012 Table 3; PMID 26268531).
3. **Genotype × route.** Dura mater grafts (direct CNS placement) show MM over-representation tracking background population frequency in Japan (96% MM vs 92% in healthy Japanese), whereas peripheral hGH exposure shows marked VV/MV enrichment relative to sporadic CJD (Brown 2012 Table 3).
4. **Genotype × strain, shown experimentally.** Takeuchi A, Kobayashi A, Parchi P, et al. "Distinctive properties of plaque-type dura mater graft-associated Creutzfeldt-Jakob disease in cell-protein misfolding cyclic amplification." *Lab Invest* 2016 (**PMID 26878132**): "p-dCJD prions were drastically amplified with the 129 V substrates," whereas "no amplification of np-dCJD prions was observed with either 129 M or 129 V substrate."

---

## 3. Phenotypes

Important framing: **iCJD phenotype is route-dependent.** Brown 2012 Table 2 ("Incubation periods and clinical presentations of iatrogenic Creutzfeldt-Jakob disease, according to source of infection") lists clinical signs in order of decreasing frequency by route:

| Source | n | Mean incubation, y (range) | Clinical signs (decreasing frequency) |
|---|---|---|---|
| Dura mater graft | 228 | 12 (1.3–30) | Cerebellar, visual, dementia |
| Neurosurgical instruments | 4 | 1.4 (1–2.3) | Visual, dementia, cerebellar |
| Stereotactic EEG needles | 2 | 1.3, 1.7 | Dementia, cerebellar |
| Corneal transplant | 2 | 1.5, 27 | Dementia, cerebellar |
| Growth hormone | 226 | 17 (5–42) | **Cerebellar** |
| Gonadotropin | 4 | 13.5 (12–16) | Cerebellar |
| Packed red blood cells | 3 | 6.5, 7.8, 8.3 | Psychiatric, sensory, dementia, cerebellar |

Brown 2012 prose: growth-hormone cases "almost never" presented with dementia, which "if it occurred at all, was typically a late component." Dura mater cases outside Japan resembled sporadic CJD; in Japan about one third had atypical features. Footnote: hGH incubation by country — France 13 (5–24) y, UK 20 (7–39) y, US 22 (10–42) y.

### Phenotype table with HPO suggestions

All HP IDs below were resolved against EBI OLS4 in this session.

| Phenotype | Type | HPO term | Onset | Severity | Progression | Frequency / evidence |
|---|---|---|---|---|---|---|
| Cerebellar ataxia | Clinical sign | **HP:0001251** "Ataxia" (exact synonym "Cerebellar ataxia"); progressive form **HP:0002073** | Adult | Moderate→severe | Progressive | **Dominant/near-universal presenting sign in hGH- and gonadotropin-iCJD**, and most frequent sign in dCJD (Brown 2012 Table 2, PMID 22607808) |
| Gait ataxia | Clinical sign | **HP:0002066** | Adult | Moderate→severe | Progressive | Component of the cerebellar presentation |
| Dysmetria | Clinical sign | **HP:0001310** | Adult | Variable | Progressive | Cerebellar syndrome component (inferred from "cerebellar" grouping) |
| Dementia / cognitive decline | Clinical sign | **HP:0000726**; **HP:0100543** "Cognitive impairment" | Adult | Severe by end-stage | Progressive | **Route-dependent:** leading feature in instrument-, electrode- and cornea-associated iCJD; "almost never" the presentation in hGH-iCJD and "typically a late component" (Brown 2012). CDC: "Dementia is the primary symptom" of CJD generally |
| Progressive neurologic deterioration | Clinical course | **HP:0002344** | Adult | Severe | Progressive | Universal. Rudge 2015: "progressive decline in neurological and cognitive function leading to death after 5-32 (mean 14) months" (PMID 26268531) |
| Visual impairment / cortical visual disturbance | Clinical sign | **HP:0000505**; diplopia **HP:0000651** | Adult | Variable→severe | Progressive | Second-ranked sign in dCJD, first-ranked in instrument-associated cases (Brown 2012 Table 2) |
| Myoclonus | Clinical sign | **HP:0001336** | Adult | Moderate | Progressive | Core CJD criteria feature (Zerr 2009, PMID 19773352); iCJD-specific frequency not retrieved |
| Dysarthria / scanning speech | Clinical sign | **HP:0001260**; **HP:0002168** "Scanning speech" (HPO definition: "An abnormal pattern of speech in which the words are as if measured or scanned; there is a pause after every syllable…", ontology.jax.org) | Adult | Variable | Progressive | Cerebellar speech in hGH-iCJD (inferred) |
| Nystagmus | Clinical sign | **HP:0000639** | Adult | Mild→moderate | Progressive | Cerebellar/oculomotor component (inferred) |
| Vertigo | Symptom | **HP:0002321** | Adult, often earliest | Mild→moderate | Progressive | Early cerebellar complaint (inferred) |
| Pyramidal signs | Clinical sign | **HP:0007256** "Abnormal pyramidal sign" | Adult, later | Variable | Progressive | Standard CJD feature (Zerr 2009) |
| Extrapyramidal dysfunction | Clinical sign | **HP:0002071** | Adult, later | Variable | Progressive | Standard CJD feature (Zerr 2009) |
| Akinetic mutism | Clinical sign | **HP:0012672** | Terminal | Severe | Terminal plateau | End-stage of CJD generally |
| Psychiatric symptoms | Behavioral | **HP:0000716** "Depression"; **HP:0000738** "Hallucinations" | Adult | Variable | Progressive | First-ranked in transfusion-associated (vCJD) cases (Brown 2012 Table 2) |
| Sensory symptoms | Symptom | No single exact HPO term retrieved | Adult | Variable | Progressive | Second-ranked in transfusion-associated cases (Brown 2012 Table 2) |
| Insomnia | Symptom | **HP:0100785** | Adult | Variable | Progressive | Not quantified for iCJD in retrieved sources |
| Periodic sharp-wave complexes / abnormal EEG | Laboratory (electrophysiology) | **HP:0002353** "EEG abnormality" (synonym "Abnormal EEG") | At/after onset | — | — | Frequently **absent** in neurosurgery-linked atypical cases: "Five of those 27 (18.5%) had no periodic sharp-wave complexes on EEG" (Hamaguchi et al., *Emerg Infect Dis* 2020;26(6)) |
| Hyperreflexia | Clinical sign | **HP:0001347** | Adult | Variable | Progressive | Standard CJD finding; not iCJD-quantified |

Note: OLS4 returned **no HPO term** for "rapidly progressive dementia" (only HP:0000726) and **none** for "spongiform encephalopathy." Use HP:0000726 + HP:0002344 together.

**Quality-of-life impact.** No iCJD-specific EQ-5D, SF-36 or PROMIS data were retrieved; this is a genuine gap. What is documented is catastrophic functional loss over months: "progressive decline in neurological and cognitive function leading to death after 5-32 (mean 14) months" (PMID 26268531), and CDC's median survival of 4–5 months for CJD generally. The cerebellar-onset phenotype of hGH-iCJD means ambulation and self-care are lost early, typically in patients in their 20s–50s (autopsy series aged 36–51; PMID 26354483) — decades of life lost. Mead 2022 (PMID 35305340) used neurological rating scales as the clinical outcome framework, implying no validated iCJD-specific QoL instrument exists.

---

## 4. Genetic / Molecular Information

- **Causal genes: none.** iCJD is acquired. Any PRNP pathogenic mutation reclassifies the case as inherited prion disease. Ribeiro AS, Wolf AB, Leschek EW, et al. "Cadaveric Human Growth Hormone-Associated Creutzfeldt-Jakob Disease with Long Latency Period, United States." *Emerg Infect Dis* 2025 (**PMID 40439459**): "iCJD was pathologically confirmed; genetic analysis was negative for pathogenic mutations." Banerjee 2024 likewise excluded inherited AD mutations in the c-hGH cohort (PMID 38287166).
- **Host substrate gene: PRNP.** HGNC:9449; approved name "prion protein (Kanno blood group)" (previous names "prion protein (p27-30)", "prion protein"); locus 20p13; gene with protein product; Ensembl ENSG00000171867; NCBI Gene 5621; UniProt P04156 (plus isoform F7VJQ1); OMIM 176640; Orphanet gene 118023; MANE Select NM_000311.5 / ENST00000379440.9 (HGNC REST).
- **Protein:** UniProt **P04156** / PRIO_HUMAN, "Major prion protein" (PrP), 253 aa, reviewed. Disease annotations: Creutzfeldt-Jakob disease (MIM:123400), fatal familial insomnia (MIM:600072), Gerstmann-Sträussler disease (MIM:137440), Huntington disease-like 1 (MIM:603218), kuru (MIM:245300), spongiform encephalopathy with neuropsychiatric features (MIM:606688).

### Variant of interest: PRNP codon 129

- **Nomenclature:** p.Met129Val (M129V); UniProt natural variant **VAR_006467** ("M -> V"); **dbSNP rs1799990**.
- **Classification:** a **common benign polymorphism**, not a pathogenic variant — a susceptibility/incubation-time modifier. No ACMG pathogenic classification applies; I did not retrieve a ClinVar record in this session and assert none.
- **Variant type:** missense (single-nucleotide substitution).
- **Origin:** **germline**, constitutional. No somatic contribution; COSMIC/TCGA not applicable.
- **Allele frequency:** genotype frequencies from Brown 2012 Table 3 — healthy Caucasians ~40% MM / 50% MV / 10% VV; healthy Japanese ~92% MM / 8% MV / 0% VV (Brown 2012 prose: Japan has >90% M allele frequency). **I did not retrieve gnomAD allele frequencies in this session**; use the Table 3 figures with their stated provenance rather than quoting gnomAD numbers.
- **Functional consequence:** not loss or gain of function in the classical sense. Codon 129 identity governs **conformational compatibility between host PrP^C and the incoming PrP^Sc conformer** — a template/strain-selection effect. UniProt notes the same residue determines phenotype in carriers of a codon-178 mutation (M129 → FFI; V129 → CJD), direct evidence that 129 is a conformational switch. Experimental demonstration in iCJD: Takeuchi 2016 (PMID 26878132).

### Modifier genes

**PRNP codon 129 is the only robustly established modifier** of iCJD susceptibility and incubation in the retrieved sources (PMID 1675319; 12867116; 26268531; Brown 2012 Table 3). Other candidate modifiers (PRNP octapeptide repeat variants, non-PRNP incubation-time loci) were **not retrieved in this session** and are not asserted.

### Epigenetic information

**No iCJD-specific DNA-methylation, histone-modification or chromatin data were retrieved.** Mark as "not available / not studied for this entity."

### Chromosomal abnormalities

**Not applicable.** No aneuploidy, translocation, inversion or CNV is associated. Karyotyping, CMA and FISH have no diagnostic role.

---

## 5. Environmental Information

### Environmental factors

The operative "environmental" exposures are entirely **medical-product and procedural** (§2). Supporting specifics retrieved:

- **Dura mater product:** the Japanese outbreak dominates; Brown 2012 Table 1 gives Japan 142 dura mater cases (updated to 154, §9). Hamaguchi 2013 (PMID 23595947) showed Japanese recipients more often received grafts for non-life-threatening indications.
- **Instrument-borne protein residue is the measurable exposure variable.** Smith A, Winter S, Lappin D, et al. "Reducing the risk of iatrogenic Creutzfeldt-Jakob disease by improving the cleaning of neurosurgical instruments." *J Hosp Infect* 2018 (**PMID 29530742**): "163 out of 187 (87%) neurosurgical instruments had <5 μg residual protein per instrument side," with pre-cleaning wetting agents "equivalent in efficacy to commercial pre-cleaning wetting products and significantly less expensive."
- **Instrument traceability failure** amplifies exposure: Belay ED, Blase J, Sehulster LM, et al. *Infect Control Hosp Epidemiol* 2013 (**PMID 24225612**): "Nineteen incidents of patient exposure to potentially CJD-contaminated instruments were reported to the CDC"; "Inability to trace instruments complicates appropriate management of exposure incidents."
- Relevant CHEBI entities (decontamination chemistry per CDC/WHO protocols): **CHEBI:32145** sodium hydroxide, **CHEBI:32146** sodium hypochlorite (OLS4-resolved).

**No role for toxins, radiation, pollution or occupational chemical exposure** is established; CTD/TOXNET/EPA sources yielded nothing applicable, and none should be asserted.

### Lifestyle factors

**None established.** Smoking, diet, alcohol and exercise have no demonstrated effect on iCJD risk or course. Unlike variant CJD (dietary BSE exposure), iCJD risk is wholly determined by medical exposure. Leave lifestyle fields empty for this entity.

### Infectious agents

The agent is a **prion** — a proteinaceous infectious particle lacking nucleic acid. Prusiner 1982 (PMID 6801762) reported that the scrapie agent "shows heterogeneity with respect to size, apparently a result of its hydrophobicity; the smallest form may have a molecular weight of 50,000 or less."

- **No NCBI Taxonomy identifier applies** — prions are not organisms. The correct value for an "infectious agent taxon" field is *not applicable — non-taxonomic agent (host-encoded PrP^Sc conformer)*.
- The transmitted entity is the **misfolded conformer of the host's own PrP**, so "pathogen" and "host protein" are the same polypeptide (UniProt P04156) in different conformations.
- **Strain diversity exists within iCJD:** plaque-type (p-dCJD) and non-plaque-type (np-dCJD) dura mater prions behave as distinct strains with distinct 129-substrate preferences — Kobayashi A, Matsuura Y, Mohri S, et al. "Distinct origins of dura mater graft-associated Creutzfeldt-Jakob disease: past and future problems." *Acta Neuropathol Commun* 2014;2:32 (**PMID 24685293**): "Dura mater graft-associated Creutzfeldt-Jakob disease (dCJD) can be divided into two subgroups"; plus PMID 26878132.
- **Co-transmitted non-prion seeds:** archived c-hGH also carried amyloid-β and tau. Purro SA, Farrow MA, Linehan J, et al. "Transmission of amyloid-β protein pathology from cadaveric pituitary growth hormone." *Nature* 2018;564(7736):415–419 (**PMID 30546139**) — the vials "have substantial levels of Aβ40, Aβ42 and tau proteins," "this material can seed the formation of Aβ plaques and cerebral Aβ-amyloid angiopathy," and "These results confirm the presence of Aβ seeds in archived c-hGH vials."

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating exposure → clinical manifestation)

1. **A tissue donor harbours unrecognized prion disease** (usually sporadic CJD), so their CNS or CNS-adjacent tissue contains PrP^Sc. → **Leads to** contamination of the derived product or instrument. (Demonstrated: PMID 22607808.)
2. **Pooled or physically transferred material delivers PrP^Sc to a recipient** — injection of pooled pituitary extract (hGH, gonadotropin), intracranial dura mater allograft, re-used instrument or depth electrode, corneal graft, or transfusion. → **Results in** an inoculation event whose dose and site differ sharply by route. (Demonstrated.)
3. **Route determines the next step; the chain branches here.**
   - **3a. Direct CNS inoculation** (dura mater, instrument, depth electrode): PrP^Sc is deposited on or near brain parenchyma → **leads directly to** local seeding, bypassing any peripheral phase. This explains short mean incubation for instruments (1.4 y) and electrodes (1.3–1.7 y) and the intermediate 12 y mean for dura mater (Brown 2012 Table 2).
   - **3b. Peripheral inoculation** (hGH, gonadotropin, transfusion, cornea): PrP^Sc must first replicate peripherally — lymphoreticular tissue and peripheral nerve are the accepted intermediate compartments — then **neuroinvade** to the CNS. This extra stage is the standard explanation for far longer incubations (hGH mean 17 y, range 5–42 y; up to 48.3 y, PMID 40439459). *The lymphoreticular/neuroinvasion stage is **inferred** for human iCJD by analogy with experimental scrapie and vCJD lymphoid findings; I did not retrieve direct human iCJD lymphoid-replication data.*
4. **Template-directed conformational conversion.** PrP^Sc templates the refolding of host PrP^C (GPI-anchored, cell-surface, membrane-raft-associated) from a largely α-helical to a β-sheet-rich, protease-resistant conformer. → **Results in** autocatalytic PrP^Sc amplification. (Demonstrated in vitro for iCJD prions specifically: PMID 26878132; PMID 6801762.)
   - GO: **GO:0006457** protein folding; **GO:0042026** protein refolding; **GO:1990000** amyloid fibril formation; **GO:0034235** GPI anchor binding; **GO:0005886** plasma membrane. (OLS4-resolved; OLS4 returned no exact "lipid raft" GO term — nearest is GO:0001765 "membrane raft assembly.")
5. **Host codon 129 genotype gates step 4.** Conformational compatibility between inoculum strain and host PrP^C sequence sets whether conversion proceeds and how fast. → **Results in** genotype-dependent incubation times and genotype selection within exposed cohorts (PMID 1675319; 12867116; 26268531; Brown 2012 Table 3; experimentally PMID 26878132).
6. **Aggregation and deposition.** PrP^Sc oligomers and fibrils accumulate as diffuse synaptic deposits or, in plaque-type disease, as **kuru-type amyloid plaques**. → **Leads to** strain-specific neuropathological signatures (p-dCJD vs np-dCJD; PMID 24685293).
7. **Neuronal dysfunction and death, plus glial activation.** PrP^Sc accumulation **results in** synaptic failure, neuronal apoptosis, spongiform vacuolation, reactive astrogliosis and microglial activation.
   - GO: **GO:0051402** neuron apoptotic process; **GO:0001774** microglial cell activation; **GO:0048143** astrocyte activation; **GO:0006914** autophagy; **GO:0030968** ER unfolded protein response; **GO:0005764** lysosome. (OLS4-resolved; *the specific contribution of UPR and autophagy in human iCJD tissue was not verified from a retrieved iCJD paper, so treat those two as plausible rather than demonstrated for this entity.*)
8. **Region-selective damage produces the route-specific syndrome.** In peripherally inoculated hGH-iCJD, cerebellar circuitry bears the brunt → **leads to** the near-stereotyped cerebellar presentation with dementia late or absent. After direct CNS inoculation, cortical and occipital/visual involvement dominates → **leads to** dementia- and visual-onset presentations. (Demonstrated by sign-ordering in Brown 2012 Table 2 and prose: hGH cases "almost never" demented at onset.)
9. **Relentless progression to akinetic mutism and death**, median months. Rudge 2015: death after "5-32 (mean 14) months" (PMID 26268531); CDC gives median survival 4–5 months for CJD generally.

### Parallel/branching chain: co-transmitted Aβ seeds → iatrogenic CAA and iatrogenic Alzheimer's disease

1. Archived c-hGH vials contain Aβ40, Aβ42 and tau (PMID 30546139). →
2. Injected material **seeds** Aβ pathology — "this material can seed the formation of Aβ plaques and cerebral Aβ-amyloid angiopathy" (PMID 30546139). →
3. In humans, autopsies of iCJD patients show premature Aβ and vascular amyloid: Jaunmuktane Z, Mead S, Ellis M, et al. "Evidence for human transmission of amyloid-β pathology and cerebral amyloid angiopathy." *Nature* 2015;525(7568):247–250 (**PMID 26354483**) — "in four we found moderate to severe grey matter and vascular amyloid-β (Aβ) pathology"; "None of these patients had pathogenic mutations, APOE ε4 or other high-risk alleles"; and in a comparison series of "116 patients with other prion diseases" there was "minimal or no Aβ pathology in cases of similar age range, or a decade older." →
4. In recipients who did **not** die of iCJD, the Aβ branch can surface decades later: Banerjee G, Farmer SF, Hyare H, et al. "Iatrogenic Alzheimer's disease in recipients of cadaveric pituitary-derived growth hormone." *Nat Med* 2024;30(2):394–402 (**PMID 38287166**) — "Here we describe recipients who developed dementia and biomarker changes within the phenotypic spectrum of AD"; "This raised the possibility that c-hGH recipients who did not die from iCJD may eventually develop AD"; with the caveat "Although iatrogenic AD may be rare, and there is no suggestion that Aβ can be transmitted between individuals" in ordinary life.
5. Clinically the branch manifests chiefly as **iatrogenic CAA with intracerebral haemorrhage**: Fandler-Höfler S, Storti B, Kaushik K, et al. "Disease Progression in Iatrogenic Cerebral Amyloid Angiopathy." *Neurology* 2026 (**PMID 42809801**) — "We included 82 patients (59.8% male, median age at presentation 50 years, median latency from exposure 39 years)"; "74 symptomatic ICH occurred, corresponding to a rate of 19.2 per 100 patient-years"; "Six patients (7.3%) died during the follow-up period." See also Ikeda S, Hamaguchi T, Hirano T, et al. "Iatrogenic cerebral amyloid angiopathy: a scoping review." *J Neurol Neurosurg Psychiatry* 2026, epub 13 Nov 2026 (**PMID 42601217**; no abstract in record), and Jensen-Kondering U, Heß K, Flüh C, et al. *Dtsch Arztebl Int* 2024 (**PMID 38427943**; no abstract in record).

### Molecular pathways, cellular processes, immunity, metabolism

- **Canonical signalling pathways (Wnt, MAPK, mTOR, PI3K-AKT) are not the organizing axis**, and I retrieved no iCJD-specific KEGG/Reactome/WikiPathways evidence. The mechanism is proteostatic and conformational, not signalling-driven. Do not populate those fields by analogy.
- **Immune system:** no autoimmune or immunodeficiency component; prions evoke no protective adaptive immune response (PrP^Sc is a self protein). The immune involvement that exists is (i) innate glial activation in the CNS (GO:0001774, GO:0048143) and (ii) lymphoreticular tissue as a peripheral replication site (CL:0000442 follicular dendritic cell) — *the latter inferred for iCJD, not verified here.*
- **Metabolic / biochemical abnormalities:** no enzyme deficiency, receptor defect or ion-channel defect. The "biochemical abnormality" is conformational — accumulation of protease-resistant PrP (PrP^res), which immunoblot and histoblot detect and which underlies type 1 vs type 2 strain typing (Kunii M, Kishida H, Tada M, et al. *BMC Neurol* 2024, **PMID 39578797** — "Brain autopsy identified type 2 pathogenic PrP…").
- **Tissue damage mechanisms:** spongiform vacuolation, neuronal loss, astrogliosis, amyloid plaque deposition. Oxidative stress, ischaemia and fibrosis are not the operative mechanisms (haemorrhage/ischaemia becomes relevant only in the iatrogenic-CAA branch, via vascular amyloid).
- **Epigenetic changes:** not retrieved; mark unavailable.
- **Molecular profiling (transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, multi-omics, CRISPR/RNAi screens):** **no iCJD-specific datasets were retrieved** from GEO, PRIDE, MetaboLights, LIPID MAPS, Human Cell Atlas or DepMap. Leave these fields empty for MONDO:0034976 rather than importing sporadic-CJD or mouse-scrapie data, which would misattribute evidence. The one near-omics tool with direct iCJD relevance is **cell-PMCA strain discrimination** (PMID 26878132), framed by its authors as "a useful tool for easily and rapidly identifying acquired CJD."

### Cell types involved (CL, OLS4-resolved)

**CL:0000540** neuron, **CL:0000598** pyramidal neuron, **CL:0001031** cerebellar granule cell, **CL:0000121** Purkinje cell, **CL:0000127** astrocyte, **CL:0000129** microglial cell, **CL:0000128** oligodendrocyte, **CL:0000442** follicular dendritic cell.

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: brain** (**UBERON:0000955**). Body system: **nervous system** (central, with peripheral/autonomic nerve involvement as the presumed neuroinvasion conduit in peripherally acquired cases).
- **Secondary involvement** is largely a consequence of neurological disability: aspiration pneumonia and other intercurrent infection are the usual proximate causes of death — "death was caused by intercurrent pneumonia subsequent to subacute spongiform encephalopathy" (PMID 9328261). The respiratory system is thus a secondary site.
- **Cerebral vasculature** is a genuine secondary target in the Aβ branch: iatrogenic CAA with lobar intracerebral haemorrhage (PMID 42809801; 26354483).
- **Exposure-site structures** (not disease sites, but needed for provenance modelling): **UBERON:0002363** dura mater, **UBERON:0000964** cornea, **UBERON:0002196** adenohypophysis (donor source tissue for c-hGH and gonadotropin).

### Region-level localization (UBERON, OLS4-resolved)

| Structure | UBERON | Basis |
|---|---|---|
| Cerebellum | **UBERON:0002037** | Dominant target in hGH- and gonadotropin-iCJD (Brown 2012 Table 2) |
| Cerebral cortex | **UBERON:0000956** | Dementia-onset routes; spongiform change |
| Occipital lobe | **UBERON:0002021** | Visual signs ranked high in dura mater and instrument cases (Brown 2012 Table 2) |
| Thalamus | *OLS4 returned no exact "thalamus" term in top hits; nearest retrieved were nuclei, e.g. UBERON:0002739 medial dorsal nucleus of thalamus, UBERON:0001900 ventral thalamus* | Thalamic lesions in atypical/MM2-type CJD (PMID 39578797) |
| Basal ganglia (caudate, putamen) | **UBERON:0010011** collection of basal ganglia; **UBERON:0001873** caudate nucleus; **UBERON:0001874** putamen | Extrapyramidal signs; MRI signal change in CJD criteria (PMID 19773352) |
| Spinal cord | **UBERON:0002240** | Part of the prion-affected CNS axis |
| Olfactory epithelium | **UBERON:0001997** | Diagnostic site: nasal-brushing RT-QuIC (PMID 25099576) |
| Skin | *term not retrieved in this session* | Prion seeding activity detectable in skin (PMID 29167394) |
| Retina | **UBERON:0000966** | CDC high-infectivity tissue (eyes); corneal-graft route |
| Lymph node / tonsil / spleen | **UBERON:0000029** / **UBERON:0002372** / **UBERON:0002106** | Lymphoreticular replication compartment — *inferred for iCJD* |

CDC designates **brain, spinal cord and eyes** as high-infectivity tissues (CDC Infection Control for CJD).

### Tissue and cell level

Affected tissue is **nervous tissue** — grey-matter neuropil above all. Cell populations: neurons (CL:0000540), cerebellar granule cells (CL:0001031) and Purkinje cells (CL:0000121) in the cerebellar-predominant hGH form, cortical pyramidal neurons (CL:0000598), with reactive astrocytes (CL:0000127) and activated microglia (CL:0000129). Follicular dendritic cells (CL:0000442) are the putative peripheral replication cell (inferred).

### Subcellular level (GO Cellular Component)

PrP^C is a GPI-anchored cell-surface protein: **GO:0005886** plasma membrane (membrane-raft localization; OLS4 returned no exact "lipid raft" term), with trafficking through endosomal/lysosomal compartments — **GO:0005764** lysosome. **GO:0034235** GPI anchor binding is the relevant molecular function. *ER/ER-stress compartment involvement is implicated in prion biology generally but was not verified from an iCJD-specific source here.*

### Lateralization

CNS involvement is **bilateral**, though often **asymmetric** early, especially on MRI. Zerr 2009 (PMID 19773352) built criteria on MRI patterns in 436 sCJD patients and 141 controls. Asymmetric DWI hyperintensity progression is documented with positive CSF RT-QuIC (Li P, Wang W, Li L, et al. *J Med Case Rep* 2025, **PMID 41219908**). The iatrogenic-CAA branch produces **lobar, often multifocal** haemorrhages (PMID 42809801).

---

## 8. Temporal Development

### Onset

- **Age of onset: adult, but atypically young for a CJD.** Onset age is a function of age at exposure plus incubation, not intrinsic ageing. Jaunmuktane 2015 (PMID 26354483) studied "an autopsy study of eight individuals with iCJD, aged 36-51 years" — two decades younger than typical sporadic CJD, for which CDC gives "typically age 55 and older." The iatrogenic-CAA cohort had median age at presentation 50 (PMID 42809801).
- **Onset pattern: subacute to insidious**, then rapidly progressive. In the peripherally acquired cerebellar form, gait/balance disturbance is usually first noticed.

### Incubation period (exposure → first symptom)

The most distinctive temporal feature of iCJD. Brown 2012 Table 2:

- Growth hormone: mean **17 y**, range **5–42 y** (France 13 [5–24], UK 20 [7–39], US 22 [10–42])
- Dura mater graft: mean **12 y**, range **1.3–30 y**
- Gonadotropin: mean **13.5 y**, range 12–16 y
- Neurosurgical instruments: mean **1.4 y**, range 1–2.3 y
- Stereotactic EEG needles: 1.3 y and 1.7 y
- Corneal transplant: 1.5 y and 27 y
- Packed red blood cells (vCJD): 6.5, 7.8, 8.3 y

Japanese dCJD surveillance gives an interval from surgery to onset of **1–30 years** (Ae 2018, PMID 29518068, as cited in Hamaguchi 2020 EID). The extreme tail keeps extending: Ribeiro 2025 (PMID 40439459) reports iCJD "after a 48.3-year incubation period in a patient treated with cadaveric human growth hormone." For context on human prion incubation generally, Collinge J, Whitfield J, McKintosh E, et al. "Kuru in the 21st century—an acquired human prion disease with very long incubation periods." *Lancet* 2006 (**PMID 16798390**): "The minimum estimated incubation periods ranged from 34 to 41 years" and "Incubation periods of infection with human prions can exceed 50 years."

Incubation is genotype-dependent (Brown 2012 Table 3; PMID 26268531: "The incubation period of iatrogenic Creutzfeldt-Jakob disease is significantly different between all three genotypes") and, for hGH, risk peaks about two decades post-exposure (PMID 14504321: "The peak risk of CJD was estimated to occur 20 years after first exposure").

### Progression and stages

- **Clinical duration: months.** "progressive decline in neurological and cognitive function leading to death after 5-32 (mean 14) months" (PMID 26268531). CDC: median survival 4–5 months for CJD generally — iCJD, particularly the hGH cerebellar form, can run longer.
- **Stages:** (i) prodrome/early — isolated cerebellar or behavioural symptoms; (ii) intermediate — multi-domain deficit, myoclonus, pyramidal/extrapyramidal signs, dementia; (iii) advanced/end-stage — akinetic mutism (HP:0012672), total dependence; death usually from intercurrent infection.
- **Course pattern: uniformly progressive**, never relapsing-remitting or episodic. Plaque-type dCJD is the exception in *rate* — the atypical, slower-progressing minority dura mater subtype (PMID 24685293, which divides dCJD into two subgroups; also PMID 26878132).
- **Duration: not self-limited; invariably fatal** — MedGen's ORDO definition: "progressive, invariably fatal neurodegeneration."

### Remission patterns

**No spontaneous remission has been reported,** and no treatment-induced remission exists. The only transient responses recorded are in the PRION-1 quinacrine trial — "Four of 40 patients who took quinacrine had a transient response on neurological rating scales" (PMID 19278902).

### Critical periods

- **Exposure prevention is the only effective window** (pre-inoculation). Once inoculated, no human intervention window has been demonstrated.
- The **long asymptomatic incubation is in principle the therapeutic window**, and animal data support intervening even near clinical onset: Raymond GJ, Zhao HT, Race B, et al. "Antisense oligonucleotides extend survival of prion-infected mice." *JCI Insight* 2019 (**PMID 31361599**) — "Prophylactic treatments given every 2-3 months extended survival times 61-98%" and "a single injection at 120 days post-infection, near the onset of clinical signs, extended survival 55% (87 days)." *Mouse evidence; no human preclinical-intervention trial in iCJD exists.*
- A **secondary-transmission critical window** also exists: an incubating, asymptomatic iCJD patient who undergoes neurosurgery can seed a further iatrogenic case — "the potential risks of secondary infection from dCJD, particularly from p-dCJD, may be considerable" (PMID 24685293).

---

## 9. Inheritance and Population

### Epidemiology

- **Proportion of all CJD:** "Less than 1% of CJD cases are classified as iatrogenic" (CDC Clinical Overview, 21 Jan 2026), against ~85% sporadic and 5–15% familial.
- **Background all-CJD rates:** CDC gives ~1–2 cases per million globally. Ladogana 2005 (PMID 15883321), covering Europe, Australia and Canada: "The overall annual mortality rate between 1999 and 2002 was 1.67 per million for all cases" and "1.39 per million for sporadic CJD," from "Four thousand four hundred forty-one cases… [including] 3,720 cases of sporadic CJD." Taking the <1% iatrogenic share against 1.67/million implies an iCJD mortality rate on the order of **≤0.02 per million per year (≤0.002 per 100,000/year)** in that era — *this is my arithmetic from two retrieved figures, not a published rate.*
- **Cumulative global case total: 469** across all seven routes (Brown 2012 Table 1), of which dura mater 228 and growth hormone 226. CDC's infection-control page says "more than 500 patients," consistent with later accrual.
- **Cohort attack rates:** France 119/1,880 hGH recipients = 6.3%; UK 65/1,800 = 3.6%; US 29/7,700 = 0.4% (Brown 2012). Brown 2000 (PMID 11071481): hGH "varies from 0.3 to 4.4% in different countries"; dura mater "between 0.02 and 0.05% in Japan." UK lifetime cumulative risk in Wilhelmi-process-treated patients was 4.5% (PMID 14504321). UK exposure denominators: "1908 individuals were exposed to potentially contaminated growth hormone" (PMID 1675319); Banerjee 2024 gives "at least 1,848 patients in the United Kingdom" treated with c-hGH between 1959 and 1985 (PMID 38287166).
- **Incidence trend: essentially closed.** Brown 2012: "The era of iatrogenic Creutzfeldt-Jakob disease (CJD) has nearly closed" and "No new sources of disease have been identified." Figure 1 of that paper plots annual incidence 1982–2011 for vCJD, dura-mater iCJD and hGH iCJD. Residual cases are long-incubation stragglers (PMID 40439459).
- **Orphanet prevalence class: not retrieved** (ORPHA576379 blocked). Leave unpopulated or source separately.

### Inheritance

**Not heritable. No inheritance pattern applies** — the appropriate value for MONDO:0034976 is "not applicable / acquired." Consequently **penetrance, expressivity, genetic anticipation, germline mosaicism, consanguinity and carrier frequency are all not applicable.** The only meaningful genetic field is the **PRNP codon 129 modifier genotype** (§2, §4), with population frequencies of ~40% MM / 50% MV / 10% VV in healthy Caucasians and ~92% MM / 8% MV / 0% VV in healthy Japanese (Brown 2012 Table 3).

Caveat for KB modelling: a "founder effect" field would be mis-populated here. What looks like a population effect is really **product-distribution geography** interacting with background codon 129 frequencies.

### Population demographics and geographic distribution

- **Japan dominates dura mater-associated disease.** Ae 2018 (PMID 29518068): "This report summarizes the epidemiologic features of 154 cases of dCJD identified in Japan during 1975-2017"; "these cases account for >60% of dCJD cases reported worldwide"; "underscoring the importance of maintaining surveillance for dCJD." Earlier counts: Brown 2012 Table 1 gives Japan 142; Hamaguchi 2013 (PMID 23595947): "Data were obtained for 142 dCJD patients in Japan and 53 dCJD patients elsewhere." **Note the count evolution 142 (2012/2013) → 154 (2018); use 154 as current.**
- **France, UK and US dominate growth-hormone-associated disease**: 119, 65 and 29 cases (Brown 2012 Table 1). Other dura mater countries: Spain 14, France 11, Spain 11, Germany 10, Italy 8, Netherlands 5, plus 1–2 cases in six further countries (Table 3 footnote). Countries appearing in Table 1 include Argentina, Australia, Austria, Brazil, Canada, Croatia, France, Germany, Ireland, Italy, Japan, Netherlands, New Zealand, South Korea, Qatar, South Africa, Spain, Switzerland, Thailand, UK, US. *The retrieved Table 1 lost per-column cell alignment for multi-value rows, so only the single-value country assignments above should be treated as verified.*
- **Variant geography follows product geography, not ancestry:** growth hormone used in Brazil and New Zealand was US-manufactured; that used in Qatar was French-manufactured (Table 1 footnotes).
- **Sex ratio:** no iCJD-wide sex ratio was retrieved. For the iatrogenic-CAA branch, 59.8% male among 82 patients (PMID 42809801). Sex distribution otherwise reflects the treated indication population.
- **Age distribution:** notably young for a prion disease — autopsy series aged 36–51 (PMID 26354483); iatrogenic CAA median presentation age 50 (PMID 42809801). Contrast CDC's "typically age 55 and older" for CJD overall.
- **Cyprus illustrates the low background:** Papacostas S, Malikides A, Petsa M, et al. *East Mediterr Health J* 2008 (**PMID 18720636**) — "5 cases were identified out of a population of 749,000, giving an incidence of 0.7 cases per million population per year."

---

## 10. Diagnostics

### Clinical criteria

CDC publishes **iatrogenic-specific diagnostic criteria**, verbatim from the CJD Clinical Overview page (updated 21 Jan 2026):

- "Progressive cerebellar syndrome in a recipient of human cadaveric-derived pituitary hormone"
- "Sporadic CJD with a recognized exposure risk, such as neurosurgery with dura mater implantation"

That is, iCJD diagnosis = a compatible neurological syndrome **plus a documented iatrogenic exposure**. Exposure history is the linchpin, which is why Hamaguchi T, Sakai K, Kobayashi A, Kitamoto T, Ae R, Nakamura Y, et al. "Characterization of Sporadic Creutzfeldt-Jakob Disease and History of Neurosurgery to Identify Potential Iatrogenic Cases" (*Emerg Infect Dis* 2020;26(6)) systematically re-interrogated surgical history: of 1,155 patients, 27 (2.3%) had neurosurgery more than a year before onset; "We confirmed 1 case of CJD-MMiK and suspected another."

For the underlying CJD syndrome, the standard criteria are Zerr I, Kallenberg K, Summers DM, et al. "Updated clinical diagnostic criteria for sporadic Creutzfeldt-Jakob disease." *Brain* 2009;132(Pt 10):2659–2668 (**PMID 19773352**): "Magnetic resonance imaging scans were evaluated in 436 sporadic Creutzfeldt-Jakob disease patients and 141 controls"; "magnetic resonance imaging was positive in 83% of cases"; "In all definite cases, the amended criteria would cover the vast majority of suspected cases, being positive in 98%."

**Definitive diagnosis remains neuropathological:** "Confirming CJD in a patient requires neuropathologic and/or immunodiagnostic testing of brain tissue" — biopsy or autopsy (CDC Clinical Overview).

### Biomarkers and laboratory tests

- **CSF RT-QuIC** (real-time quaking-induced conversion) is the key seed-amplification assay; CSF sensitivity was 77% in the comparison group of Orrú CD, Bongianni M, Tonoli G, et al. "A test for Creutzfeldt-Jakob disease using nasal brushings." *N Engl J Med* 2014;371(6):519–529 (**PMID 25099576**).
- **Olfactory mucosa (nasal brushing) RT-QuIC:** same paper — "The RT-QuIC assays seeded with nasal brushings were positive in 30 of 31 patients with Creutzfeldt-Jakob disease," "indicating a sensitivity of 97% (95% confidence interval [CI], 82 to 100) and specificity of 100%," and "Individual brushings contained approximately 10(5) to 10(7) prion seeds." Sample site: olfactory epithelium, **UBERON:0001997**.
- **Inter-laboratory reliability:** McKenzie N, Piconi G, Culeux A, et al. "Concordance of cerebrospinal fluid real-time quaking-induced conversion across the European Creutzfeldt-Jakob Disease Surveillance Network." *Eur J Neurol* 2022 (**PMID 35524506**) — "All 13 laboratories correctly identified five of the seven sCJD cases"; "A single false positive CSF RT-QuIC result was observed in this study."
- **Skin RT-QuIC** is an emerging, less invasive option: Orrú CD, Yuan J, Appleby BS, et al. "Prion seeding activity and infectivity in skin samples from patients with sporadic Creutzfeldt-Jakob disease." *Sci Transl Med* 2017;9(417):eaam7785 (**PMID 29167394**) — "the more sensitive RT-QuIC assay detected prion seeding activity in skin from all 23 CJD decedents"; "Although sCJD patient skin contained ~10³- to 10⁵-fold lower prion seeding activity" than brain; and "all 12 mice from two transgenic mouse lines inoculated with sCJD skin homogenates" succumbed "within 564 days after inoculation" — also a **biosafety** finding.
- **CSF 14-3-3 and total tau** are standard supportive markers within CJD criteria frameworks (Zerr 2009 context); I retrieved no iCJD-specific sensitivity figures, so no numbers should be attached.
- LOINC codes for these assays were not retrieved in this session.

### Imaging

- **MRI (DWI/FLAIR)** cortical and/or striatal hyperintensity is a criteria-level finding — positive in 83% of sCJD cases (PMID 19773352). Progressive multifocal DWI hyperintensity with positive CSF RT-QuIC is illustrated in PMID 41219908.
- For the Aβ/CAA branch, MRI including SWI (lobar microbleeds/haemorrhage) is principal; the iatrogenic-CAA cohort tracked symptomatic ICH at "19.2 per 100 patient-years" (PMID 42809801). Imaging contributed to the iatrogenic-AD assessment in PMID 38287166.

### Electrophysiology

**EEG periodic sharp-wave complexes (PSWCs)** support sporadic-pattern CJD but are **unreliable in iCJD** — diagnostically important: "Five of those 27 (18.5%) had no periodic sharp-wave complexes on EEG" in the neurosurgery-history cohort (Hamaguchi 2020, EID 26(6)). Atypical subtypes similarly evade standard criteria: Chen Z, Kong Y, Zhang J, et al. "Toward an early clinical diagnosis of MM2-type sporadic Creutzfeldt-Jakob disease." *Ann Clin Transl Neurol* 2023 (**PMID 37278248**) — "Fifty-one (24.4%) patients were clinically diagnosed with MM2-type sCJD"; "In the absence of RT-QuIC, 27 (61.3%) patients of MM2C-type sCJD did not meet the US CDC sCJD criteria." HPO: **HP:0002353**.

### Biopsy / pathology

Neuropathology is definitive: spongiform change, neuronal loss, astrogliosis, PrP immunohistochemistry. **Strain typing** matters specifically for iCJD attribution:
- Kuru-type amyloid plaques define **plaque-type dCJD (p-dCJD)** versus non-plaque-type (PMID 24685293).
- **PrP^res fragment typing** (type 1 vs type 2) and MM1/MM2 classification (PMID 39578797: "Brain autopsy identified type 2 pathogenic PrP and the absence of the M2-thalamic prion strain," classified "MM2C (sv + lv)").
- **Cell-PMCA** discriminates p-dCJD from np-dCJD by 129 substrate preference and is proposed as a tool "for easily and rapidly identifying acquired CJD" (PMID 26878132).
- Jaunmuktane 2015 (PMID 26354483) shows autopsy must also assess **Aβ and vascular amyloid**, not PrP alone.

### Genetic testing

PRNP testing in suspected iCJD serves two purposes, neither of which is finding a cause:
1. **Exclusionary single-gene PRNP sequencing** to rule out inherited prion disease — standard practice: "genetic analysis was negative for pathogenic mutations" (PMID 40439459); "None of these patients had pathogenic mutations, APOE ε4 or other high-risk alleles" (PMID 26354483); inherited AD mutations excluded in PMID 38287166.
2. **PRNP codon 129 genotyping** for prognostic/incubation and strain-compatibility interpretation (PMID 26268531; 12867116; Brown 2012 Table 3).

Target gene: **PRNP** (HGNC:9449; NM_000311.5). **WGS, WES, gene panels, chromosomal microarray, karyotyping, FISH, mtDNA testing and repeat-expansion testing have no established role** and should be recorded as not applicable. (The PRNP octapeptide repeat region is a sequencing consideration within PRNP, not a repeat-expansion disorder test.)

### Omics-based diagnostics

RT-QuIC and cell-PMCA are protein-conformation amplification assays, not conventional omics. **No validated transcriptomic, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic for iCJD was retrieved.** Blood-based preclinical detection remains unvalidated — Brown 2012 notes a blood screening test for preclinical infection is still not validated for human use.

### Differential diagnosis

- **Sporadic CJD** — distinguished only by exposure history; dura mater cases outside Japan are clinically "similar to sporadic CJD" (Brown 2012), which is why systematic surgical-history review is needed (Hamaguchi 2020).
- **Inherited prion disease** (GSS, FFI, genetic CJD) — excluded by PRNP sequencing.
- **Variant CJD** — the transfusion-associated cases are vCJD-strain (PMID 14962520); psychiatric and sensory onset.
- **Other rapidly progressive dementias:** autoimmune/paraneoplastic encephalitis, Alzheimer's disease, dementia with Lewy bodies, CNS vasculitis, toxic-metabolic encephalopathies — the differential underlying the Zerr 2009 criteria (PMID 19773352).
- **For the Aβ branch:** sporadic CAA and sporadic early-onset AD; distinguishing features are young age, exposure history, latency (median 39 y), and absence of APOE ε4/pathogenic AD mutations (PMID 26354483; 42809801; 38287166).
- **Atypical CJD subtypes** (MM2-cortical, thalamic) are under-captured by criteria without RT-QuIC (PMID 37278248; 39578797).

### Screening

- **No screening test exists for asymptomatic exposed individuals** — Brown 2012 states the blood screening test for preclinical infection is not validated for human use. This is the central unmet need.
- **Donor screening is implemented** in some tissue-banking systems: mandatory prion protein testing of corneal donors in the Czech Republic — "A total of 8030 donors were tested," 8,026 negative, "We did not observe any cases of proven transmissible spongiform encephalopathies" (PMID 39297313).
- **Newborn, carrier and cascade screening are not applicable** (no heritable cause).
- **Cohort-based surveillance of exposed recipients** (UK MRC hGH cohort, US NHPP, Japanese dCJD registry) is the operative "screening" modality — observational, not test-based (PMID 14504321; 2025705; 29518068).

---

## 11. Outcome / Prognosis

### Survival and mortality

- **Case-fatality: effectively 100%.** MedGen's ORDO definition: "progressive, invariably fatal neurodegeneration."
- **Survival from onset:** "death after 5-32 (mean 14) months" in the UK hGH-iCJD series (PMID 26268531). CDC gives median survival 4–5 months for CJD generally; iCJD, particularly cerebellar hGH cases and plaque-type dCJD, tends longer.
- **5-year and 10-year survival: effectively 0%.** No long-term survivors are reported.
- **Life expectancy with vs without treatment:** no treatment alters survival (§12).
- **Years of life lost is unusually high** because of young onset — autopsy series aged 36–51 (PMID 26354483).
- **Population-level disease-specific mortality:** iCJD contributes <1% of CJD deaths (CDC), against all-CJD mortality of 1.67 per million/year in the EUROCJD-era analysis (PMID 15883321).
- **Proximate cause of death** is typically intercurrent infection, e.g. pneumonia following spongiform encephalopathy (PMID 9328261).
- **For the Aβ/CAA branch**, mortality is lower and slower: "Six patients (7.3%) died during the follow-up period" among 82 iatrogenic-CAA patients (PMID 42809801).

### Morbidity and function

Progressive loss of ambulation, speech, continence and cognition over months, ending in akinetic mutism (HP:0012672) and total care dependence. **No iCJD-specific ICF, EQ-5D, SF-36 or PROMIS data were retrieved** — a real gap. Neurological rating scales served as the functional endpoint in treatment studies (PMID 19278902; 35305340).

### Complications

Aspiration and pneumonia, immobility complications, dysphagia and malnutrition, seizures/myoclonic status, and — in the Aβ branch — recurrent lobar intracerebral haemorrhage at "19.2 per 100 patient-years" (PMID 42809801). A complication specific to iCJD: **the patient becomes a potential secondary iatrogenic source**, "particularly from p-dCJD" (PMID 24685293), and incubating patients who undergo neurosurgery trigger instrument-management incidents (PMID 24225612).

### Recovery potential

**None.** No recovery, remission or plateau is documented. The only recorded responses are transient: "Four of 40 patients who took quinacrine had a transient response on neurological rating scales" (PMID 19278902).

### Prognostic factors

- **PRNP codon 129 genotype** — determines incubation length; heterozygotes have longer incubation (Brown 2012 Table 3; PMID 26268531).
- **Route of inoculation** — sets incubation period and presenting syndrome (Brown 2012 Table 2).
- **Prion strain / pathological subtype** — plaque-type dCJD progresses more slowly than non-plaque type (PMID 24685293); MM2-cortical sCJD likewise runs a slower course (PMID 37278248).
- **Prognostic biomarkers:** none validated specifically for iCJD. RT-QuIC is diagnostic, not prognostic.

---

## 12. Treatment

### Bottom line

**There is no disease-modifying treatment for iCJD.** Care is symptomatic, supportive and palliative. Every interventional trial retrieved was negative for survival.

### Pharmacotherapy

| Agent | Class / mechanism | Evidence retrieved | Ontology |
|---|---|---|---|
| **Quinacrine** | Acridine antimalarial; inhibits PrP^Sc formation in cell culture | Collinge J, Gorham M, Hudson F, et al. "Safety and efficacy of quinacrine in human prion disease (PRION-1 study): a patient-preference trial." *Lancet Neurol* 2009;8(4):334–344 (**PMID 19278902**). "78 (73%) patients died: one randomly assigned to deferred treatment, 26 of 38 who chose immediate quinacrine"; "Four of 40 patients who took quinacrine had a transient response on neurological rating scales"; "Only two of 14 reported serious adverse events were judged quinacrine-related." **Negative for survival benefit.** | NCIT:C87656 "Quinacrine"; CHEBI:8711 |
| **Doxycycline** | Tetracycline; anti-aggregation in vitro | Haïk S, Marcon G, Mallet A, et al. "Doxycycline in Creutzfeldt-Jakob disease: a phase 2, randomised, double-blind, placebo-controlled trial." *Lancet Neurol* 2014;13(2):150–158 (**PMID 24411709**). "Efficacy analyses did not show significant differences between patients treated with doxycycline and placebo" "(HR 1.1, 95% CI 0.8-1.7, p=0.50)"; "The first interim analysis showed absence of superiority of doxycycline compared with placebo"; "Doxycycline at a dose of 100 mg per day was well tolerated but did not significantly affect the course of CJD." **Negative.** See also Pocchiari M, Ladogana A. *J Neurol Neurosurg Psychiatry* 2015 (**PMID 25632154**, editorial). | NCIT:C457 "Doxycycline"; CHEBI:50845 |
| **Flupirtine** | Non-opioid analgesic; studied for cognitive endpoints in CJD | NCIT term resolved; **no trial retrieved in this session** — do not assert efficacy | NCIT:C72116 "Flupirtine" |
| **Pentosan polysulfate** | Polyanionic; intraventricular administration attempted in CJD | **No trial retrieved in this session**; do not assert efficacy | CHEBI:749457 "pentosan polysulfate sodium" (no exact "pentosan polysulfate" CHEBI term per OLS4) |

**Symptomatic pharmacotherapy** (standard neurology practice; no iCJD-specific trial retrieved — flag as expert practice, not trial-supported): clonazepam (**NCIT:C28935**), levetiracetam (**NCIT:C47581**) or valproic acid (**NCIT:C29536**) for myoclonus and seizures; antidepressants and antipsychotics for mood and psychotic symptoms; analgesia.

**Pharmacogenomics:** **no CPIC/PharmGKB guideline applies.** PRNP codon 129 modifies disease biology, not drug metabolism. Do not populate pharmacogenomic fields.

### Advanced therapeutics

- **Immunotherapy — anti-PrP monoclonal antibody.** Mead S, Khalili-Shirazi A, Potter C, et al. "Prion protein monoclonal antibody (PRN100) therapy for Creutzfeldt-Jakob disease: evaluation of a first-in-human treatment programme." *Lancet Neurol* 2022;21(4):342–354 (**PMID 35305340**): "We treated six patients (two men; four women) with CJD for 7-260 days at UCLH"; the regimen "reached the target CSF drug concentration (50 nM) in four patients after 22-70 days"; "no clinically significant adverse reactions were seen." Establishes feasibility and safety, **not efficacy**. Ontology: NCIT:C15490 "Monoclonal Antibody Therapy".
- **RNA-based therapy — PRNP-lowering antisense oligonucleotides.** The strongest preclinical rationale, and mechanistically well-matched to iCJD's long incubation. Raymond 2019 (**PMID 31361599**): "Prophylactic treatments given every 2-3 months extended survival times 61-98%"; "a single injection at 120 days post-infection, near the onset of clinical signs, extended survival 55% (87 days)"; "a non-targeting control ASO was ineffective." **Mouse evidence only.** Ontology: NCIT:C1291 "Antisense Oligonucleotides".
- **Gene therapy, cell therapy, CAR-T, checkpoint inhibitors, small-molecule targeted therapy:** **no approved or trial-stage intervention retrieved for iCJD.** Record as not available.

### Surgical and interventional

**No surgical treatment exists.** Surgery's role in iCJD is as the *cause* and as a *transmission hazard* — any neurosurgical procedure on a known or suspected CJD patient triggers the instrument-management protocols in §13 (PMID 24225612; CDC Infection Control).

### Supportive and rehabilitative

- **Palliative care** (**NCIT:C15292** "Palliative Therapy", exact synonym "Palliative Care") and **supportive care** (**NCIT:C15747**) are the mainstay: symptom control, nutrition/feeding decisions, aspiration prevention, caregiver support, advance care planning over a months-long trajectory.
- **Physical therapy** (**NCIT:C15302**) for the cerebellar/gait phase; **speech-language therapy** (OLS4 best match **NCIT:C159273** "Speech Language Therapy"; no exact "Speech Therapy" label) for dysarthria and dysphagia assessment.
- *These are standard-of-care inferences; no iCJD-specific rehabilitation trial was retrieved.*

### Experimental treatments and trial identifiers

I did **not** query ClinicalTrials.gov in this session and therefore **list no NCT identifiers**. The retrieved trial literature (PRION-1, PMID 19278902; doxycycline phase 2, PMID 24411709; PRN100 first-in-human, PMID 35305340) should be matched to NCT numbers before the KB entry is finalized. PRNP-lowering ASO programmes have advanced since Raymond 2019, but **I did not retrieve a human iCJD trial record in this session and assert none.**

### Treatment strategy

No algorithm with disease-modifying branches exists. Practical pathway: (1) establish diagnosis with exposure history + MRI + CSF/olfactory RT-QuIC (§10); (2) exclude inherited prion disease by PRNP sequencing and rule out treatable mimics; (3) genotype codon 129 for prognostic context; (4) initiate palliative and multidisciplinary supportive care early given median survival in months; (5) report to national CJD surveillance and apply instrument-management/infection-control protocols; (6) discuss research participation and brain donation, since autopsy is required for definite diagnosis and for strain typing that informs public-health tracing. **No personalized or genotype-guided therapy exists.**

---

## 13. Prevention

Prevention is where iCJD is a genuine success story — and the only effective lever.

### Primary prevention

- **Eliminate the source materials.** Cadaveric pituitary-derived hGH was withdrawn in 1985 and replaced by recombinant hGH; because c-hGH is no longer used there is no risk of new transmission by that route (PMID 38287166). Cadaveric dura mater grafts were replaced by alternatives. Brown 2012's governing statement: "No new sources of disease have been identified," and current practice should continue to combine "improved recognition of potentially infected persons with new disinfection methods for fragile surgical instruments and biological products."
- **Donor screening and deferral.** Mandatory prion protein testing of corneal donors: 8,030 tested, 8,026 negative, no TSE transmission observed (PMID 39297313). Blood-donor deferral for transfusion-transmitted vCJD risk follows from PMID 14962520.
- **Instrument decontamination — the operational core.** CDC's Infection Control for CJD page (updated 21 Jan 2026), citing WHO Infection Control Guidelines (1999), lists three reprocessing methods: (1) 1N NaOH then gravity autoclave 121 °C for 30 min; (2) 1N NaOH **or** hypochlorite for 1 hour then 121 °C for 1 hour; (3) 1N NaOH **or** hypochlorite for 1 hour then 134 °C porous-load autoclave for 1 hour. The page also instructs "Do not let instruments air dry during the surgical procedure," designates brain, spinal cord and eyes as high-infectivity tissues, and directs incineration of disposables that contact prion-infected tissue. CHEBI: **CHEBI:32145** sodium hydroxide, **CHEBI:32146** sodium hypochlorite.
- **Improved pre-cleaning to reduce residual protein.** PMID 29530742: "163 out of 187 (87%) neurosurgical instruments had <5 μg residual protein per instrument side," with cheap wetting agents "equivalent in efficacy to commercial pre-cleaning wetting products."
- **Single-use and quarantine policies, plus instrument traceability.** PMID 24225612: 19 CDC-reported exposure incidents, and "Inability to trace instruments complicates appropriate management of exposure incidents."
- **Efficacy in outcome terms:** for neurosurgical-instrument transmission, "No such transmission has been reported since 1976, when decontamination procedures were improved" (CDC).

### Secondary prevention

Limited, because **no validated preclinical test exists** (Brown 2012). What is done instead:
- **Long-term surveillance of exposed cohorts** — UK MRC hGH cohort (PMID 2025705; 14504321), US NHPP (PMID 40439459 reports a US c-hGH case at 48.3 years, which is exactly why cohorts must not be closed), Japanese dCJD registry (PMID 29518068).
- **Retrospective case-finding by surgical history** in apparently sporadic CJD — Hamaguchi 2020 (*Emerg Infect Dis* 26(6)) screened 1,155 patients, found 27 (2.3%) with prior neurosurgery, and "confirmed 1 case of CJD-MMiK and suspected another."
- **RT-QuIC on accessible tissue** (olfactory mucosa, skin) shortens time to diagnosis once symptoms begin (PMID 25099576; 29167394).
- Ribeiro 2025's clinical message: "Clinicians should consider iCJD in patients with progressive neurologic signs" with a relevant history (PMID 40439459).

### Tertiary prevention

- Palliative symptom control and aspiration prevention (§12).
- **Preventing secondary iatrogenic transmission from a known case** is the distinctive tertiary measure: single-use instruments or quarantine for procedures on known/suspected CJD patients; incineration of disposables; notification of exposed patients where indicated (CDC Infection Control; PMID 24225612). The hazard is real and strain-dependent — "the potential risks of secondary infection from dCJD, particularly from p-dCJD, may be considerable" (PMID 24685293). Skin infectivity adds a biosafety dimension: all 12 transgenic mice inoculated with sCJD skin homogenates developed prion disease within 564 days (PMID 29167394).

### Immunization

**No vaccine exists and none is in prospect.** PrP is a self-protein and prion infection elicits no protective immunity. Record as not applicable.

### Genetic screening, counseling, risk stratification

- **Carrier screening, PGD and prenatal testing are not applicable** (no heritable cause).
- **Genetic counseling** has a narrow but real role: explaining that iCJD is **not inherited** and carries **no familial recurrence risk** — a frequent family concern given CJD's association with genetic forms — and interpreting codon 129 genotype if obtained.
- **Risk stratification** of exposed individuals rests on **product lot/era, cumulative exposure, country of manufacture and route** (Brown 2012; PMID 14504321), with PRNP codon 129 as a secondary modifier (PMID 1675319; 12867116). No validated risk calculator was retrieved.

### Behavioural and environmental interventions

**No lifestyle or behavioural intervention reduces iCJD risk.** The relevant environmental intervention is entirely within healthcare systems: product substitution, sterilization standards, tissue-bank regulation and instrument traceability (above).

### Prophylaxis

**No post-exposure prophylaxis exists for humans.** The only prophylactic efficacy data are murine: prophylactic ASO dosing extended survival 61–98% (PMID 31361599). Preclinical only.

---

## 14. Other Species / Natural Disease

### Candid statement of retrieval limits

**I did not retrieve OMIA, VetCompass or NCBI Taxonomy records in this session**, so species/breed/orthologue identifiers are given only where a retrieved source supports them, and otherwise marked unavailable.

### Taxonomy and the "agent" question

iCJD is a **human-only clinical entity by definition** — it is created by human medicine using human-derived tissue. Host: *Homo sapiens* (**NCBITaxon:9606** is the commonly used identifier; *not independently retrieved in this session*). **There is no taxon for the agent**, since prions are not organisms (PMID 6801762).

### Breed

**Not applicable.** No VBO identifier applies to a human iatrogenic condition.

### Orthologous genes

PRNP is deeply conserved across mammals, and the retrieved experimental literature depends on that conservation (mouse *Prnp*, and humanized transgenic constructs below). **I did not retrieve NCBI Gene IDs for non-human PRNP orthologues** and list none; human PRNP is NCBI Gene 5621 (HGNC REST).

### Naturally occurring analogous disease in other species

Transmissible spongiform encephalopathies occur naturally in animals — scrapie in sheep and goats, BSE in cattle, chronic wasting disease in cervids. The sources retrieved here concern **CWD** in the context of species-barrier testing: Race B, Williams K, Chesebro B. "Transmission studies of chronic wasting disease to transgenic mice overexpressing human prion protein using the RT-QuIC assay." *Vet Res* 2019;50:6 (**PMID 30670087**); Race B, Baune C, Williams K, et al. "Second passage experiments of chronic wasting disease in transgenic mice overexpressing human prion protein." *Vet Res* 2022;53:111 (**PMID 36527166**).

**On iatrogenesis in veterinary medicine:** the historical louping-ill vaccine incident (scrapie transmitted by a formalinised sheep-tissue vaccine) is the classic animal parallel to iCJD. **I could not retrieve a primary source for it in this session** — my title query returned only unrelated louping-ill immunosuppression work (PMID 224433) and a 2025 veterinary news item — so I do **not** state it as a sourced claim. Source it separately before entering the KB.

### Comparative biology and evolutionary conservation

The mechanism — template-directed PrP misfolding — is conserved across mammalian TSEs, which is what makes animal models informative. The **species barrier**, governed by PrP sequence compatibility, is the comparative centrepiece, and it is the same principle as the codon 129 effect within humans. Race 2019 found CWD did not transmit efficiently to human-PrP transgenic mice: "One hundred and eight mice were inoculated intracerebrally with three different sources of CWD"; "However, four mice with inconsistent positive RT-QuIC reactions were detected"; and "No IHC or immunoblot evidence was found to suggest transmission had occurred." The 2022 second-passage study resolved those equivocal signals: "we identified 4 tg66 mice that produced inconsistent positive RT-QuIC reactions"; "input CWD prion seeding activity was eliminated by 180 days in tg66 mice and PrPKO mice"; "second passage experiments using brains from mice with weak prion seeding activity showed they were not infectious" (PMID 36527166).

### Transmission: zoonotic potential and cross-species susceptibility

- **iCJD itself is not zoonotic** — its source is human tissue. (Variant CJD is the zoonotic prion disease, via BSE, and it then became iatrogenic through transfusion: PMID 14962520.)
- **Human-to-animal transmissibility is experimentally established**, underpinning both bioassay and biosafety: sCJD skin homogenates killed "all 12 mice from two transgenic mouse lines" within 564 days (PMID 29167394).
- **Animal-to-human susceptibility** for CWD remains unsupported in human-PrP transgenic models (PMID 30670087; 36527166).

---

## 15. Model Organisms

### Retrieval caveat

**I did not query MGI, IMPC, RGD, ZFIN, IMSR, Cellosaurus or the Alliance of Genome Resources in this session.** The content below rests only on primary papers retrieved here. Strain-specific identifiers (MGI allele IDs, IMSR stock numbers, Cellosaurus CVCLs) should be sourced before the KB entry is finalized.

### Model types and specific systems retrieved

| Model | Type | Retrieved use | Source |
|---|---|---|---|
| **Humanized PrP transgenic mice (tg66; a second human-PrP line)** | Mammalian, transgenic, humanized, overexpressing human PrP | Species-barrier and bioassay work; readout for human-tissue infectivity | PMID 30670087; 36527166; 29167394 |
| **PrP knockout mice (PrPKO)** | Mammalian, knockout | Negative control for seeding clearance: "input CWD prion seeding activity was eliminated by 180 days in tg66 mice and PrPKO mice" | PMID 36527166 |
| **Prion-infected wild-type mice** | Mammalian, induced (intracerebral inoculation) | Therapeutic testing of PRNP-lowering ASOs: survival extended 61–98% prophylactically; 55% with a single near-onset injection | PMID 31361599 |
| **Transgenic mouse Aβ/CAA seeding models** | Mammalian, transgenic, induced by inoculation with archived c-hGH | Direct experimental proof of the iCJD Aβ branch: c-hGH "can seed the formation of Aβ plaques and cerebral Aβ-amyloid angiopathy" | PMID 30546139 |
| **Cell-PMCA (cell-based protein misfolding cyclic amplification)** | In vitro, with 129M and 129V PrP substrates | Strain discrimination of iCJD prions: "p-dCJD prions were drastically amplified with the 129 V substrates," none with np-dCJD | PMID 26878132 |
| **RT-QuIC** | In vitro recombinant-PrP amplification | Detection/bioassay surrogate across human and animal tissue | PMID 25099576; 29167394; 30670087 |

**Genetic model types available and used:** transgenic (human PRNP overexpression, including 129M vs 129V), knockout (*Prnp*-null). Humanized codon-129 transgenic lines are the model class that directly addresses iCJD's defining genetic modifier. **Knock-in, conditional and iPSC/organoid models of iCJD were not retrieved in this session**; do not assert them.

### Phenotype recapitulation

**Captured well:**
- Transmission itself, by multiple routes, with reproducible incubation periods — the core of iCJD.
- **Strain properties and the codon 129 compatibility effect**, now shown in vitro for the exact human iCJD subtypes (PMID 26878132).
- The species/sequence barrier (PMID 30670087; 36527166).
- Spongiform neuropathology, PrP^res accumulation, fatal progressive neurological disease.
- Infectivity of peripheral tissues, validating diagnostic sampling and biosafety policy (PMID 29167394).
- **The co-transmitted Aβ seeding phenomenon**, from the actual human-derived product (PMID 30546139) — an unusually direct model of a human iatrogenic exposure.
- Therapeutic proof-of-concept with a measurable survival endpoint (PMID 31361599).

**Limitations:**
- **Incubation-period scaling is wrong by construction.** Mice compress years-to-decades human incubations into months, so they cannot model the 5–48-year human latency (Brown 2012 Table 2; PMID 40439459) or the natural history of a decades-long asymptomatic carrier state.
- **Overexpression artifacts:** tg66 and similar lines *overexpress* human PrP, shortening incubation and potentially altering susceptibility relative to physiological expression.
- **Route realism:** most experiments use intracerebral inoculation, bypassing the peripheral replication and neuroinvasion stages that define hGH- and gonadotropin-associated iCJD.
- **Clinical phenotype divergence:** the route-specific human syndromes — near-pure cerebellar presentation with dementia late or absent in hGH-iCJD versus dementia/visual onset after direct CNS inoculation (Brown 2012 Table 2) — are not reproduced as distinct model phenotypes in anything retrieved here.
- **No model of the late Alzheimer's-type clinical syndrome:** Purro 2018 models Aβ *seeding*, but clinical iatrogenic AD and iatrogenic CAA with 39-year median latency (PMID 38287166; 42809801) are not captured.
- **Therapeutic translation has repeatedly failed:** agents with cell-culture and rodent support (quinacrine, doxycycline) showed no human benefit (PMID 19278902; 24411709).

### Research applications

Transmission and strain typing; species-barrier and risk assessment for new exposures; codon 129/substrate compatibility; decontamination and tissue-infectivity validation; diagnostic assay development (RT-QuIC, cell-PMCA); therapeutic screening with survival endpoints (ASOs, antibodies); mechanistic study of cross-seeding between PrP and Aβ.

### Resources

Primary-literature systems are named above. **Database identifiers (MGI, IMSR, EMMA, MMRRC, Cellosaurus) were not retrieved in this session** and are left blank rather than guessed.

---

## Appendix A — Evidence table (retrieved citations)

| PMID | Short citation | Evidence type | Used for |
|---|---|---|---|
| 22607808 | Brown et al., *Emerg Infect Dis* 2012;18(6):901–907 | Human, surveillance synthesis | Case counts, routes, incubation, codon 129, era closure |
| 11071481 | Brown et al., *Neurology* 2000 | Human, review | Route-specific attack rates |
| 29518068 | Ae et al., *MMWR* 2018 | Human, surveillance | 154 Japanese dCJD cases; >60% worldwide |
| 23595947 | Hamaguchi et al., *JNNP* 2013 | Human, comparative epidemiology | 142 Japan vs 53 elsewhere; indication patterns |
| — | Hamaguchi et al., *Emerg Infect Dis* 2020;26(6) | Human, cohort re-analysis | 1,155 patients; 27 (2.3%) prior neurosurgery; CJD-MMiK; EEG PSWC absence |
| 24685293 | Kobayashi et al., *Acta Neuropathol Commun* 2014;2:32 | Human, review/neuropathology | p-dCJD vs np-dCJD; secondary transmission risk |
| 26878132 | Takeuchi et al., *Lab Invest* 2016 | In vitro (cell-PMCA) | Strain × codon 129 substrate specificity |
| 1675319 | Collinge, Palmer, Dryden, *Lancet* 1991 | Human, genetic | 1,908 UK exposed; 6 CJD; 4 VV |
| 12867116 | Brandel et al., *Lancet* 2003 | Human, genetic epidemiology | UK 4% MM vs France 62% MM; VV excess |
| 26268531 | Rudge et al., *Brain* 2015 | Human, cohort | 77 iCJD / 56 genotyped; genotype-dependent incubation; 5–32 (mean 14) months |
| 14504321 | Swerdlow et al., *Neurology* 2003 | Human, cohort | 38 UK CJD cases; 4.5% lifetime risk; peak at 20 y |
| 2025705 | Buchanan et al., *BMJ* 1991 | Human, cohort mortality | Early UK hGH CJD deaths |
| 40439459 | Ribeiro et al., *Emerg Infect Dis* 2025 | Human, case report | 48.3-year incubation; no pathogenic mutations |
| 26354483 | Jaunmuktane et al., *Nature* 2015;525:247–250 | Human, autopsy series | Aβ/CAA in 4 of 8 iCJD aged 36–51; 116-patient comparison |
| 30546139 | Purro et al., *Nature* 2018;564:415–419 | In vitro + mouse | Aβ40/Aβ42/tau in c-hGH vials; seeding of plaques and CAA |
| 38287166 | Banerjee et al., *Nat Med* 2024;30:394–402 | Human, case series | Iatrogenic Alzheimer's disease in c-hGH recipients |
| 42809801 | Fandler-Höfler et al., *Neurology* 2026 | Human, cohort | 82 iCAA patients; median age 50; latency 39 y; ICH 19.2/100 py; 7.3% died |
| 42601217 | Ikeda et al., *JNNP* 2026 (epub 13 Nov 2026) | Human, scoping review | Iatrogenic CAA (no abstract in record) |
| 38427943 | Jensen-Kondering et al., *Dtsch Arztebl Int* 2024 | Human, case report | Iatrogenic prion-like CAA (no abstract in record) |
| 14962520 | Llewelyn et al., *Lancet* 2004;363:417–421 | Human, surveillance | Transfusion-transmitted vCJD; 48 recipients / 15 donors; 6.5-y onset |
| 9328261 | Heckmann et al., *JNNP* 1997 | Human, case report | Corneal-graft transmission at 30 years |
| 65575 | Bernoulli et al., *Lancet* 1977;1:478–479 | Human, case report (letter) | Surgical/electrode transmission |
| 19773352 | Zerr et al., *Brain* 2009;132:2659–2668 | Human, diagnostic accuracy | MRI positive 83%; amended criteria 98% |
| 25099576 | Orrú et al., *N Engl J Med* 2014;371:519–529 | Human, diagnostic | Nasal RT-QuIC 97% sens / 100% spec; CSF 77% |
| 29167394 | Orrú et al., *Sci Transl Med* 2017;9:eaam7785 | Human + mouse | Skin prion seeding in 23/23; mouse infectivity |
| 35524506 | McKenzie et al., *Eur J Neurol* 2022 | Human, multi-lab validation | RT-QuIC concordance across 13 labs |
| 41219908 | Li et al., *J Med Case Rep* 2025 | Human, case report | Progressive DWI hyperintensities with positive RT-QuIC |
| 37278248 | Chen et al., *Ann Clin Transl Neurol* 2023 | Human, cohort | MM2-type sCJD 24.4%; 61.3% missed without RT-QuIC |
| 39578797 | Kunii et al., *BMC Neurol* 2024 | Human, case report | Type 2 PrP; MM2C classification |
| 15883321 | Ladogana et al., *Neurology* 2005 | Human, surveillance | 1.67/million all CJD; 1.39/million sCJD; 4,441 cases |
| 18720636 | Papacostas et al., *East Mediterr Health J* 2008 | Human, surveillance | 0.7 cases per million per year, Cyprus |
| 16798390 | Collinge et al., *Lancet* 2006 | Human, kuru cohort | Incubation 34–41 y minimum; can exceed 50 y |
| 19278902 | Collinge et al., *Lancet Neurol* 2009 | Human trial (PRION-1) | Quinacrine: no survival benefit; 4/40 transient response |
| 24411709 | Haïk et al., *Lancet Neurol* 2014 | Human, phase 2 RCT | Doxycycline negative; HR 1.1 (0.8–1.7), p=0.50 |
| 25632154 | Pocchiari & Ladogana, *JNNP* 2015 | Editorial | Doxycycline reappraisal |
| 35305340 | Mead et al., *Lancet Neurol* 2022;21:342–354 | Human, first-in-human | PRN100 in 6 patients; CSF 50 nM in 4; safe |
| 31361599 | Raymond et al., *JCI Insight* 2019 | Mouse | ASO survival extension 61–98%; 55% at near-onset |
| 29530742 | Smith et al., *J Hosp Infect* 2018 | Healthcare intervention | 87% of instruments <5 μg residual protein |
| 24225612 | Belay et al., *Infect Control Hosp Epidemiol* 2013 | Human, public health | 19 CDC-reported exposure incidents |
| 39297313 | Netuková et al., *Cornea* 2024 | Human, screening programme | 8,030 corneal donors tested; no TSE |
| 6801762 | Prusiner, *Science* 1982;216:136–144 | Foundational | Prion concept |
| 30670087 | Race et al., *Vet Res* 2019;50:6 | Mouse, transgenic | CWD → human-PrP mice: no transmission evidence |
| 36527166 | Race et al., *Vet Res* 2022;53:111 | Mouse, transgenic | Second passage; seeding cleared by 180 days |

## Appendix B — Fields deliberately left empty (evidence not retrieved in this session)

Populating these from background knowledge would violate the retrieval requirement. Each needs a targeted search before the KB entry is complete.

1. **ICD-10 mapping** for iCJD specifically (no xref in Mondo; A81.0 is generic CJD and the iatrogenic mapping is unverified).
2. **MeSH identifier** (absent from both the Mondo xrefs and the MedGen record retrieved).
3. **Orphanet record fields** (ORPHA576379 prevalence class, age-of-onset class, ICD mappings) — site blocked.
4. **gnomAD allele frequencies** for rs1799990 by population.
5. **ClinVar record** for PRNP M129V.
6. **Epigenetics** — no methylation/histone/chromatin data for iCJD.
7. **All molecular-profiling modalities** — transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, multi-omics, CRISPR/RNAi screens.
8. **Validated QoL instrument data** (EQ-5D, SF-36, PROMIS, ICF) for iCJD or CJD.
9. **LOINC codes** for RT-QuIC, CSF 14-3-3, CSF total tau.
10. **NCT identifiers** for PRION-1, the doxycycline trial, the PRN100 programme, and any PRNP-lowering ASO human trial.
11. **Model-organism database identifiers** (MGI alleles, IMSR stocks, Cellosaurus lines) for human-PrP transgenic and PrP-null mice.
12. **OMIA / veterinary records** and the louping-ill-vaccine scrapie iatrogenesis precedent (primary source not retrieved).
13. **NCBI Gene IDs for non-human PRNP orthologues** and an independently retrieved NCBITaxon ID for *Homo sapiens*.
14. **Sex ratio and full age distribution** for iCJD overall.
15. **Primary source for the PRNP G127V kuru-resistance variant** (not retrieved; deliberately not asserted).

---

Sources:
- [Brown et al. 2012, Iatrogenic Creutzfeldt-Jakob Disease, Final Assessment (EID 18:6)](https://wwwnc.cdc.gov/eid/article/18/6/12-0116_article)
- [Brown 2012 Table 1 — global distribution of cases](https://wwwnc.cdc.gov/eid/article/18/6/12-0116-t1.htm)
- [Brown 2012 Table 2 — incubation periods and clinical presentations](https://wwwnc.cdc.gov/eid/article/18/6/12-0116-t2.htm)
- [Brown 2012 Table 3 — PRNP codon 129 genotype frequencies](https://wwwnc.cdc.gov/eid/article/18/6/12-0116-t3.htm)
- [Brown 2012 Figure 1 — annual incidence 1982–2011](https://wwwnc.cdc.gov/eid/article/18/6/12-0116-f1)
- [Brown 2012 full text, PMC3358170](https://pmc.ncbi.nlm.nih.gov/articles/PMC3358170)
- [Hamaguchi et al. 2020, Sporadic CJD and history of neurosurgery (EID 26:6)](https://wwwnc.cdc.gov/eid/article/26/6/18-1969_article)
- [CDC — Clinical Overview of Creutzfeldt-Jakob Disease](https://www.cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/index.html)
- [CDC — Infection Control for Creutzfeldt-Jakob Disease](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html)
- [NCBI MedGen 908476 — Iatrogenic Jakob-Creutzfeldt disease](https://www.ncbi.nlm.nih.gov/medgen/908476)
- [Monarch Initiative — MONDO:0034976](https://api.monarchinitiative.org/v3/api/entity/MONDO:0034976)
- [EBI OLS4 — ontology term resolution (Mondo, HP, GO, CL, UBERON, NCIT, CHEBI)](https://www.ebi.ac.uk/ols4)
- [HPO API — HP:0002168 Scanning speech](https://ontology.jax.org/api/hp/terms/HP:0002168)
- [HGNC — PRNP (HGNC:9449)](https://rest.genenames.org/fetch/symbol/PRNP)
- [UniProt — P04156 (PRIO_HUMAN)](https://rest.uniprot.org/uniprotkb/P04156.txt)
- [Europe PMC REST API — bibliographic records and abstract quotes](https://www.ebi.ac.uk/europepmc/webservices/rest)
- [Banerjee et al. 2024, Iatrogenic Alzheimer's disease in c-hGH recipients (PMID 38287166)](https://pubmed.ncbi.nlm.nih.gov/38287166/)
- [UCL news summary of Banerjee et al. 2024](https://www.ucl.ac.uk/news/2024/jan/alzheimers-disease-acquired-historic-medical-treatments)
- [Kobayashi et al. 2014, Distinct origins of dura mater graft-associated CJD](https://link.springer.com/article/10.1186/2051-5960-2-32)
- [NORD / Mondo disease page — iatrogenic Creutzfeldt-Jakob disease](https://rarediseases.org/mondo-disease/iatrogenic-creutzfeldt-jakob-disease/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 19 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 45 |
| On topic | 27 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:224433` (1 mention) - Immunosuppression in bovine trypanosomiasis: studies with louping-ill vaccine.
  - shared terms: none

Weighed against this report's own most characteristic terms: `icjd`, `disease`, `cjd`, `prion`, `brown`, `human`, `patient`, `iatrogenic`, `dura`, `mater`, `creutzfeldt-jakob`, `exposure`, `hgh`, `prnp`, `codon`, `prp`, `incubation`, `clinical`, `rt-quic`, `session`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 90 |
| Resolved | 75 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 15 |
| Terms whose name was checked | 16 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 9 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0002066` (1 mention) - the report calls it "Clinical sign"; HP calls it **Gait ataxia**
- `HP:0001310` (1 mention) - the report calls it "Clinical sign"; HP calls it **Dysmetria**
- `HP:0002344` (2 mentions) - the report calls it "Clinical course"; HP calls it **Progressive neurologic deterioration**
- `HP:0000639` (1 mention) - the report calls it "Clinical sign"; HP calls it **Nystagmus**
- `HP:0002321` (1 mention) - the report calls it "Symptom"; HP calls it **Vertigo**
- `HP:0002071` (1 mention) - the report calls it "Clinical sign"; HP calls it **Abnormality of extrapyramidal motor function**
- `HP:0012672` (3 mentions) - the report calls it "Clinical sign"; HP calls it **Akinetic mutism**
- `HP:0100785` (1 mention) - the report calls it "Symptom"; HP calls it **Insomnia**
- `HP:0001347` (1 mention) - the report calls it "Clinical sign"; HP calls it **Hyperreflexia**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001336` (1 mention) - the report calls it "Clinical sign"; HP calls it **Myoclonus**, and lists "Myoclonic jerks" among its other names

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MIM:123400` (1 mention)
- `GO:0005886` (2 mentions)
- `GO:0001765` (1 mention)
- `UBERON:0010011` (1 mention)
- `UBERON:0000029` (1 mention)
- `NCIT:C28935` (1 mention)
- `NCIT:C47581` (1 mention)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001347` (1 mention)
- `UBERON:0000966` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`, `NANDO`, `MIM`.