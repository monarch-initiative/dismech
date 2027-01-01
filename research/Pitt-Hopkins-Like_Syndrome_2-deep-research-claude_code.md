---
provider: claude_code
model: claude-fable-5, claude-haiku-5-5
cached: false
start_time: '2026-12-29T14:10:09.075717'
end_time: '2026-12-29T14:18:18.298635'
duration_seconds: 489.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pitt-Hopkins-Like Syndrome 2
  mondo_id: MONDO:0013690
  category: Mendelian
  causal_genes: NRXN1
  omim_id: OMIM:614325
  synonyms: NRXN1 Pitt-Hopkins-like syndrome; NRXN1-related severe neurodevelopmental
    disorder-motor stereotypies-chronic constipation-sleep-wake cycle disturbance;
    PTHSL2; Pitt-Hopkins-like syndrome caused by mutation in NRXN1; Pitt-Hopkins-like
    syndrome type 2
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
  - claude-fable-5
  - claude-haiku-5-5
  web_search_requests: 8
  num_turns: 23
  total_cost_usd: 3.6447079349999996
  session_id: 558ebca1-cd2b-474b-b0c4-297d0934ce4b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 86
  retrieval_calls: 84
  assistant_text_blocks: 5
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderAuthError
  status_code: 403
  remedy: the API key is missing, invalid, or lacks access to this endpoint
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 20
reference_validation:
  total_references: 22
  verified: 22
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 22
  on_topic: 16
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 52
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 33
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: UBERON:0000956
    reported_labels:
    - cognition, language, epilepsy
    ontology_label: cerebral cortex
  - term_id: UBERON:0002421
    reported_labels:
    - model-system synaptic phenotypes; one patient's MRI cyst deflecting the hippocampus
    ontology_label: hippocampal formation
  - term_id: UBERON:0001896
    reported_labels:
    - respiratory rhythm; arcuate-nucleus hypoplasia in the related fatal case
    ontology_label: medulla oblongata
  obsolete_terms:
  - term_id: MONDO:0035774
    ontology_label: obsolete NRXN1-related severe neurodevelopmental disorder-motor
      stereotypies-chronic constipation-sleep-wake cycle disturbance
    replaced_by: MONDO:0013690
  not_configured: 7
  not_configured_terms:
  - OMIM:614325
  - ORPHA:600663
  - DOID:0111332
  - ECO:0000304
  - MGI:1096391
  - Chr17:90
  - MGI:3042794
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pitt-Hopkins-Like Syndrome 2
- **MONDO ID:** MONDO:0013690 (if available)
- **Causal gene(s):** NRXN1
- **OMIM:** OMIM:614325
- **Synonyms:** NRXN1 Pitt-Hopkins-like syndrome; NRXN1-related severe neurodevelopmental disorder-motor stereotypies-chronic constipation-sleep-wake cycle disturbance; PTHSL2; Pitt-Hopkins-like syndrome caused by mutation in NRXN1; Pitt-Hopkins-like syndrome type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pitt-Hopkins-Like Syndrome 2** covering all of the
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

I'll research Pitt-Hopkins-Like Syndrome 2 (PTHSL2, caused by biallelic NRXN1 mutations). Let me start by loading my search tools and gathering sources.

PubMed's web interface blocked fetching, so I'll pull abstracts directly from NCBI E-utilities via curl.

Sandbox blocks curl; I'll use the web-fetch agent for the E-utilities endpoints instead.

I have nearly everything needed. One final round: ClinGen dosage curation, the remaining biallelic case reports (Imitola 2014, Ruiz-Botero), and any clinical trials.

I now have everything needed — the original case reports, systematic review, HPO/Monarch annotations, ClinGen dosage data, mouse and iPSC model literature, and verified ontology IDs. Here is the full report.

---

# Disease Characteristics Research Report: Pitt-Hopkins-Like Syndrome 2 (PTHSL2)

**Scope note:** This report covers Pitt-Hopkins-like syndrome 2 — MONDO:0013690 (Pitt-Hopkins-like syndrome 2), OMIM:614325 — the autosomal **recessive** neurodevelopmental disorder caused by **biallelic** (homozygous or compound heterozygous) loss-of-function variants in **NRXN1** (HGNC:8008). It is distinct from (a) classic Pitt-Hopkins syndrome (TCF4), (b) Pitt-Hopkins-like syndrome 1 (CNTNAP2), and (c) the far more common **heterozygous** 2p16.3/NRXN1 deletion, which is a variably penetrant susceptibility allele for autism, schizophrenia and developmental delay rather than this Mendelian disease. Because fewer than ~15 biallelic patients have been reported worldwide, heterozygous-deletion data are included only where needed for context, and they are labeled as such. Where a requested section has no retrievable disease-specific data (a common situation for an ultra-rare recessive condition), that is stated explicitly rather than filled from general knowledge.

---

## 1. Disease Information

**Overview.** Pitt-Hopkins-like syndrome 2 (PTHSL2) is a rare, genetic neurodevelopmental disorder caused by biallelic loss-of-function of the presynaptic cell-adhesion molecule neurexin-1. Orphanet's definition (retrieved via NCBI MedGen and the Orphadata API): *"A rare, genetic, neurodevelopmental disorder characterized by global developmental delay, severe intellectual disability and absence of expressive language. Muscular hypotonia, seizures, autistic behavior and stereotypic movements are common."* ([MedGen 482109](https://www.ncbi.nlm.nih.gov/medgen/482109); [Orphadata API, ORPHA:600663](https://api.orphadata.com/rd-cross-referencing/orphacodes/600663)). It was delineated by Zweier et al. (2009), who identified compound heterozygous NRXN1 defects in a girl whose presentation overlapped Pitt-Hopkins syndrome (PMID 19896112, Am J Hum Genet 85:655–66, doi 10.1016/j.ajhg.2009.10.004).

**Identifiers** (all retrieved this session from Monarch, MedGen, and Orphadata):

| Resource | ID |
|---|---|
| MONDO | MONDO:0013690 (Pitt-Hopkins-like syndrome 2) |
| OMIM | 614325 (phenotype); gene NRXN1 = OMIM 600565 (per MedGen cross-reference) |
| Orphanet | ORPHA:600663 (exact, validated mapping to OMIM 614325) |
| UMLS | C3280479 (MedGen); Orphanet also maps to UMLS C5681528 |
| MedGen | 482109 |
| DOID | DOID:0111332 |
| GARD | 0024939 |
| ICD-10 | G96.8 (attributed, "narrower than" mapping per Orphadata) |
| ICD-11 | Not returned by the Orphadata cross-referencing endpoint |

Note a cross-reference discrepancy retrieved this session: Monarch maps ORPHA:600663 to MONDO:0013690, while the Orphadata API record lists MONDO:0035774; the OMIM mapping (614325) is consistent in both.

**Synonyms** (verbatim from the Monarch entity record): NRXN1 Pitt-Hopkins-like syndrome; NRXN1-related severe neurodevelopmental disorder-motor stereotypies-chronic constipation-sleep-wake cycle disturbance (Orphanet's current preferred name); PTHSL2; Pitt-Hopkins-like syndrome caused by mutation in NRXN1; Pitt-Hopkins-like syndrome type 2.

**Data provenance.** All information below is from aggregated disease-level resources (OMIM-derived HPO annotations, Orphanet, MedGen, ClinGen) and from individual published case reports/series — not from EHR-level patient data. The entire phenotype literature for the biallelic disease comprises roughly 10–12 patients: Rochtus et al. stated in 2019 that *"only six case reports of biallelic loss of NRXN1 in humans have been described"* (PMID 30709877), to which at least the two siblings of Aksu Uzunhan & Ayaz (PMID 35101781) and the Ruiz-Botero case (PMID 28343708) have since been added.

---

## 2. Etiology

**Causal factor.** PTHSL2 is purely genetic: biallelic loss-of-function of NRXN1 at 2p16.3. Monarch records the causal relation as germline mutation in HGNC:8008 (NRXN1) with inheritance HP:0000007 (Autosomal recessive inheritance). Documented biallelic genotypes include:

- Compound heterozygous NRXN1 defects in an 18-year-old girl with a Pitt-Hopkins-like presentation — the index case (Zweier et al. 2009, PMID 19896112). Harrison et al. describe this prior case as one heterozygous deletion plus one nonsense mutation (PMID 21964664); Rochtus et al.'s comparison table lists the nonsense variant p.Ser979Ter and a splice variant c.2880-1G>A among reported biallelic-case alleles (PMID 30709877).
- Compound heterozygous NRXN1 **deletions** in two sisters of healthy non-consanguineous parents, with *"biallelic NRXN1 deletions identified by array CGH"*, early-onset epilepsy and profound developmental delay (Harrison et al. 2011, PMID 21964664).
- A 451-kb deletion of the promoter/first introns plus a point mutation, compound heterozygous, in a multiply affected family (Duong et al. 2012, PMID 22337556).
- Biallelic deletions (one allele ~272–282 kb, the other ~135–174 kb, both removing the promoter and exons 1–5 of α-NRXN1) in fraternal twins with autism, severe cognitive deficit and epilepsy (Imitola et al. 2014, PMID 25149956).
- A **homozygous** exonic deletion of NRXN1 exons 2–5 in two siblings, one presenting as West syndrome and one as autism spectrum disorder (Aksu Uzunhan & Ayaz 2022, PMID 35101781).

**Risk factors.** Genetic only. The key population-level risk context (heterozygous data, for carrier-risk framing): NRXN1 exonic deletions were found at 0.11% in a large patient cohort versus 0.02% in controls (P = 6.08 × 10⁻⁷) (Dabell et al. 2013, as tabulated in the Pavone 2024 review, PMID 39655047). Parents of affected children are heterozygous carriers who may be unaffected or mildly affected — the search-retrieved OMIM summary of heterozygous 2p16.3 deletions notes: *"The presence of NRXN1 deletions in normal parents and siblings suggests reduced penetrance and/or variable expressivity"* ([MedGen 814824](https://www.ncbi.nlm.nih.gov/medgen/814824) search summary). Consanguinity is a plausible risk factor for the homozygous form (the Aksu Uzunhan siblings had a homozygous deletion), though most reported families, including Harrison's non-consanguineous family, carried compound heterozygous alleles. No modifier genes for the biallelic disease have been established; Castronovo et al. recommend that *"other genetic risk factors should be sought"* when counseling NRXN1 deletions because of pleiotropy and incomplete penetrance (PMID 30873608), and secondary rare CNVs were found in ~20% of heterozygous-deletion patients (Béna et al. 2013, PMID 23533028).

**Protective factors.** None identified in the retrieved literature — no protective variants, modifier alleles, or environmental protective factors have been reported for this condition.

**Gene–environment interactions.** None reported. No CTD or epidemiological data specific to PTHSL2 were retrievable.

---

## 3. Phenotypes

The HPO annotation set for OMIM:614325 (16 terms, retrieved from the Monarch API; source: HPO annotations of OMIM:614325, evidence ECO:0000304) matches the clinical-feature list on the MedGen page. Terms marked ✓ were returned verbatim by the Monarch API or independently verified against OLS this session; the remainder came from the Monarch record via a summarized portion of the same API response and align with MedGen's feature list.

| Phenotype | HPO term | Type | Frequency / notes |
|---|---|---|---|
| Severe intellectual disability | HP:0010864 (Severe intellectual disability) ✓ | cognitive | 4/4 PTHSL2 cases severe DD/ID (Pavone 2024 Table 2, PMID 39655047); "Severe" in all 6 biallelic cases tabulated by Rochtus (PMID 30709877) |
| Global developmental delay | HP:0001263 (Global developmental delay) ✓ | developmental | universal; walking achieved at 2–5 years in tabulated biallelic cases (PMID 30709877) |
| Absent/severely limited speech | HP:0001344 (Absent speech) ✓ | developmental | speech "absent to 20–25 words" across biallelic cases (PMID 30709877) |
| Developmental regression | HP:0002376 | developmental | reported in the index case (Zweier 2009 per MedGen/search summaries) |
| Seizures / epileptic encephalopathy | HP:0001250 (Seizure) ✓; HP:0200134 (annotated "Frequent") | neurological | 2/4 PTHSL2 table cases (PMID 39655047); biallelic-case seizure onset 4 months–6.5 years; types include EIEE, infantile spasms, tonic-clonic, atypical absence (PMID 30709877); West syndrome in one homozygous sibling (PMID 35101781) |
| Hypotonia | HP:0001252 (Hypotonia) ✓; HP:0001290 | neuromuscular sign | common per Orphanet definition |
| Motor stereotypies | HP:0000733 (Motor stereotypy) ✓ | behavioral | 4/4 PTHSL2 cases (PMID 39655047); hand licking and hypermotoric behavior described in biallelic cases ([BMC Med Genet 2011 table](https://bmcmedgenet.biomedcentral.com/articles/10.1186/1471-2350-12-106/tables/5)) |
| Autistic behavior | HP:0000729 (Autistic behavior) ✓ | behavioral | 2/4 PTHSL2 cases (PMID 39655047); both Imitola twins and one Aksu Uzunhan sibling (PMIDs 25149956, 35101781) |
| Breathing anomalies (hyperventilation, breath-holding, apnea) | HP:0002883; HP:0005957 (Breathing dysregulation) ✓; HP:0002104 (Apnea) ✓ | autonomic/respiratory | 4/4 PTHSL2 cases had breathing anomalies (PMID 39655047); hyperventilation in 3 tabulated biallelic cases; *"Some of the reported patients with biallelic loss of NRXN1 variants have severe breathing abnormalities"* (PMID 30709877) |
| Constipation | HP:0002019 (Constipation) ✓; chronic form HP:0012450 ✓ | gastrointestinal | 3/4 PTHSL2 cases (PMID 39655047); in Orphanet's preferred disease name |
| Gastroesophageal reflux | HP:0002020 (Gastroesophageal reflux) ✓ | gastrointestinal | reported in the Harrison sisters (PMID 21964664) |
| Feeding difficulties | HP:0011968 (Feeding difficulties) ✓ | gastrointestinal | annotated (Monarch) |
| Sleep–wake cycle disturbance | HP:0002360 (Sleep disturbance) ✓ | behavioral | 2/4 PTHSL2 cases (PMID 39655047); in Orphanet's preferred name |
| Broad-based gait | HP:0002136 (Broad-based gait) ✓ | neurological sign | annotated "Occasional" (HP:0040283) (Monarch) |
| Wide mouth / facial features | HP:0000154 (Wide mouth) ✓; HP:0010808 (Protruding tongue); HP:0002307 (Drooling) | physical | mild/undistinctive facial dysmorphism in 4/4 PTHSL2 cases (PMID 39655047); unlike TCF4-PTHS, facies are "rather unsuspicious" (search-retrieved commentary on Zweier 2009) |
| Strabismus | HP:0000486 | ophthalmologic | MedGen feature list |
| Scoliosis | HP:0002650 | skeletal | MedGen feature list |
| Pulmonic stenosis | HP:0001642 | cardiovascular | MedGen feature list; cardiac/pulmonary or other anomalies in 3/4 PTHSL2 cases (PMID 39655047) |

**Onset:** neonatal–infantile (see §8). **Severity:** uniformly severe for cognition/communication in biallelic cases; one family (Imitola twins; one Aksu Uzunhan sibling with ASD only) shows the milder end, with Imitola et al. noting their report "expands the phenotype" relative to the 3 earlier, more severe cases (PMID 25149956). **Progression:** largely stable neurodevelopmental impairment; developmental regression was reported in the index case; one reported infant with epileptic encephalopathy and respiratory failure died at day 49 (heterozygous digenic NRXN1/NRXN2 case, PMID 30709877 — see §6 caveats). **Quality-of-life impact:** no formal QoL instruments (EQ-5D/SF-36) have been applied in any retrieved publication; functionally, absent speech, severe ID, seizures and sleep disturbance imply lifelong full dependence on caregivers. No laboratory abnormality is characteristic; diagnosis is genomic.

---

## 4. Genetic / Molecular Information

**Causal gene.** NRXN1 — HGNC:8008 (neurexin 1); NCBI Gene 9378; OMIM gene 600565; location 2p16.3, GRCh38 chr2:49,918,503–51,225,575 (minus strand); UniProt P58400 and Q9ULB1 (identifiers retrieved from the MGI marker page's human-homology section and Monarch). NRXN1 is one of the largest human genes (the deletion cases above span up to ~627 kb within it; Pavone 2024, PMID 39655047). It has two internal promoters producing long **α-neurexin** and short **β-neurexin** isoforms, with alternative splicing at six sites (SS1–SS6) generating *"thousands of spliced variants"* (PMID 39655047); 123 high-confidence in-frame NRXN1α isoforms were catalogued in human neurons/brain by long-read sequencing (Flaherty et al. 2019, PMID 31784728).

**Pathogenic variants in biallelic patients** (all germline; classifications from the cited reports):
- Exonic/whole-gene deletions ~79–451 kb, a 287-kb deletion, nonsense p.Ser979Ter, splice c.2880-1G>A (tabulated across Zweier 2009, Harrison 2011, Duong 2012, Béna 2013, Imitola 2014 in PMID 30709877; the subagent flagged that per-patient variant-to-case mapping in that flattened table should be checked against the original).
- Homozygous intragenic deletion of exons 2–5 (PMID 35101781).
- Biallelic promoter+exons 1–5 deletions of the α-isoform (PMID 25149956).
- ClinVar holds pathogenic loss-of-function NRXN1 variants linked to this condition, e.g. a pathogenic frameshift under [RCV001862752](https://ncbi.nlm.nih.gov/clinvar/RCV001862752) (search-retrieved).

**Functional consequence:** loss of function. Biallelic cases cluster around disruption of α-NRXN1; Rochtus et al. note that *"epilepsy is a more consistent feature in patients with more carboxy-terminal deletions, including the β-isoform"* (heterozygous-deletion genotype–phenotype data from Schaaf 2012/Dabell 2013; PMID 30709877). Schaaf et al. found that in heterozygous exonic deletions, C-terminal deletions affecting the β isoform were associated with high seizure frequency (88%) (PMID 22617343).

**Population frequency / constraint:** NRXN1 has gnomAD **pLI = 1** and DECIPHER %HI = 0.81, and ClinGen scores it haploinsufficiency **3** (sufficient evidence) with triplosensitivity 0 (last evaluated 2021-06-08) ([ClinGen dosage page](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=NRXN1), search-retrieved). Heterozygous exonic deletions: 0.11% of patients vs 0.02% controls (Dabell et al., via PMID 39655047); 0.47% of schizophrenia cases vs 0.15% of controls in a 2,977-case European study ([PMC2695245](https://pmc.ncbi.nlm.nih.gov/articles/PMC2695245) search summary).

**Somatic variants:** the disease is germline, but recurrent **somatic** NRXN1 exon 1–5 deletions were reported in five schizophrenia cases among 12,834 patients vs 11,648 controls (Maury et al., cited as ref 47 in PMID 39655047) — relevant to NRXN1 biology, not to PTHSL2 diagnosis.

**Modifier genes:** none established. Candidate modifier phenomena: second rare CNVs in ~20% of heterozygous-deletion carriers (PMID 23533028) and a proposed digenic NRXN1/NRXN2 contribution in one fatal epileptic-encephalopathy infant (both variants ACMG VUS; PMID 30709877). **Epigenetics:** no disease-specific DNA-methylation or chromatin data were retrievable. **Chromosomal abnormalities:** the causal CNVs are intragenic/contiguous 2p16.3 microdeletions detectable by CMA, not karyotype-visible rearrangements.

---

## 5. Environmental Information

Not applicable. PTHSL2 is a fully genetic Mendelian disorder; no environmental, lifestyle, or infectious contributing factors have been reported in any retrieved source. (No CTD records specific to this disease were found.)

---

## 6. Mechanism / Pathophysiology

**Causal chain** (steps 1–3 are demonstrated in model systems; steps 4–5 are inferred correlations between model phenotypes and patient features):

1. Biallelic loss-of-function variants (deletions, nonsense, splice) in NRXN1 **lead to** absence or severe reduction of functional neurexin-1α (± β) protein on the presynaptic membrane — GO:0042734 (presynaptic membrane). [Demonstrated at the variant level; protein-level loss in patients is inferred from variant class.]
2. Loss of neurexin-1 **results in** failure of trans-synaptic adhesion signaling: neurexins are presynaptic receptors that bind postsynaptic neuroligins in a Ca²⁺-dependent complex — GO:0007155 (cell adhesion), GO:0005509 (calcium ion binding) — central to synaptogenesis (GO:0007416, synapse assembly) and to coupling of presynaptic Ca²⁺ channels to vesicular release (PMIDs 39655047, 30709877). In α-neurexin-knockout mice, impaired excitatory and inhibitory transmission is attributable at least in part to reduced presynaptic Ca²⁺ influx through voltage-gated Ca²⁺ channels (Missler et al. 2003, as summarized in later retrieved papers, e.g. [PMC4333794](https://pmc.ncbi.nlm.nih.gov/articles/PMC4333794)). [Demonstrated in mouse.]
3. Impaired presynaptic function **leads to** reduced neurotransmitter release — GO:0007269 (neurotransmitter secretion), GO:0016079 (synaptic vesicle exocytosis), GO:0007268 (chemical synaptic transmission). In human ES-cell-derived neurons, even heterozygous conditional NRXN1 loss *"had no effect on neuronal differentiation and synaptogenesis, but severely impaired neurotransmitter release"*, with increased CASK levels; notably this was not reproduced in equivalently engineered mouse neurons, indicating a human-specific severity (Pak et al. 2015, Cell Stem Cell, [PMC4560990](https://pmc.ncbi.nlm.nih.gov/articles/PMC4560990) search summary). Mouse Nrxn1α-KO hippocampus shows selectively decreased mEPSC frequency and reduced excitatory input–output strength without inhibitory changes (Etherton et al. 2009, [PMC2764944](https://pmc.ncbi.nlm.nih.gov/articles/PMC2764944)). [Demonstrated in vitro/in vivo models.]
4. Branch A — **cortical/limbic circuits**: synaptic dysfunction in glutamatergic (CL:0000679) and GABAergic (CL:0000617) neurons (CL:0000540, neuron) of the cerebral cortex (UBERON:0000956) and hippocampal formation (UBERON:0002421) **is inferred to result in** the severe intellectual disability, absent language, autistic behavior, stereotypies and epilepsy of patients. Patient iPSC-derived neurons with NRXN1 deletions show aberrant NRXN1α splicing with many novel isoforms and perturbed splicing programs differing between glutamatergic and GABAergic neurons (Flaherty et al. 2019, PMID 31784728; Sebastian et al. 2023 reported misregulated neuronal splicing regulators producing an immature global splicing program, [Nat Commun](https://www.nature.com/articles/s41467-023-39420-6.pdf) search summary). [Inferred from models + clinical correlation.]
5. Branch B — **brainstem respiratory network**: loss of neurexin function in the medulla oblongata (UBERON:0001896) **is inferred to cause** the breathing dysregulation (hyperventilation, breath-holding, apnea). Supporting evidence: Nrxn1α/Nrxn2α double-knockout mice have breathing difficulties as severe as triple knockouts, with the irregular respiratory rhythm intrinsic to the brainstem; most α-neurexin double-KOs die within the first postnatal week and triple-KOs die on day 1 (Missler 2003/Etherton 2009, as cited in PMID 30709877). In the fatal human infant case, postmortem examination *"revealed hypoplasia of the arcuate nucleus of the medulla"* (PMID 30709877 — caveat: that infant carried heterozygous digenic NRXN1/NRXN2 VUS, not confirmed biallelic NRXN1 loss). [Inferred; strongest cross-species concordance of any step.]
6. Branch C — **autonomic/enteric involvement** **is inferred** from the chronic constipation, reflux and feeding difficulties that recur across biallelic cases; no direct mechanistic study of enteric neurons in NRXN1 deficiency was retrieved.

**Cross-cutting notes.** The original Drosophila work showed that both CNTNAP2 and NRXN1 orthologs *"determine the level of a common synaptic protein"* — the active-zone protein bruchpilot — implying a shared synaptic active-zone mechanism for Pitt-Hopkins-like syndromes 1 and 2 (Zweier et al. 2009, PMID 19896112). Rochtus et al. conclude: *"it seems plausible that biallelic loss of NRXN1 in humans could lead to a fully penetrant, severe neurodevelopmental phenotype, whereas the heterozygous deletion likely represents a susceptibility factor"* (PMID 30709877). No immune involvement, metabolic signature, proteomics, metabolomics, lipidomics, spatial-transcriptomics or CRISPR-screen data specific to PTHSL2 were retrievable. Brain MRI is normal in several biallelic cases; one showed moderate atrophy and a cyst deflecting the right hippocampus (PMID 30709877).

---

## 7. Anatomical Structures Affected

- **Primary organ:** brain — UBERON:0000955 (brain); specifically cerebral cortex UBERON:0000956 (cognition, language, epilepsy), hippocampal formation UBERON:0002421 (model-system synaptic phenotypes; one patient's MRI cyst deflecting the hippocampus), and medulla oblongata UBERON:0001896 (respiratory rhythm; arcuate-nucleus hypoplasia in the related fatal case) (PMIDs 30709877, 31784728).
- **Secondary systems:** gastrointestinal (constipation, reflux, feeding problems), respiratory control (hyperventilation/apnea — a central, not pulmonary, defect), musculoskeletal (hypotonia, scoliosis), cardiovascular (pulmonic stenosis in the MedGen feature list), ocular (strabismus).
- **Tissue/cell level:** nervous tissue; neurons — CL:0000540 (neuron), including glutamatergic CL:0000679 (glutamatergic neuron) and GABAergic CL:0000617 (GABAergic neuron) populations, both showing splicing/functional perturbation in patient-derived models (PMID 31784728).
- **Subcellular:** the presynaptic terminal — GO:0042734 (presynaptic membrane); the trans-synaptic neurexin–neuroligin adhesion complex and the active zone (bruchpilot in Drosophila; PMID 19896112).
- **Lateralization:** bilateral/global; no lateralized pathology reported (seizure foci in the Rochtus infant were midline and bilateral parietal, PMID 30709877).

---

## 8. Temporal Development

- **Onset:** congenital/neonatal-to-infantile. Developmental delay is evident from infancy; seizure onset in biallelic cases ranged from 4 months to 6.5 years (PMID 30709877); West syndrome (infantile spasms) onset in infancy in one homozygous sibling (PMID 35101781). Reported PTHSL2 patients were aged 7–18 years at publication (PMID 39655047).
- **Pattern:** chronic and insidious developmental course with superimposed episodic epilepsy; developmental regression was described in the 18-year-old index patient (Zweier 2009, via MedGen/search summaries).
- **Progression/stages:** no staging system exists. The condition is a chronic, lifelong, largely stable severe neurodevelopmental disorder rather than a classically progressive one; walking was achieved (at 2–5 years) in tabulated biallelic cases (PMID 30709877). No formal natural-history study exists — Pavone et al. 2024 give no prognosis or natural-history statement beyond ages at report (PMID 39655047).
- **Remission:** not applicable; no spontaneous remission reported.
- **Critical periods:** not formally defined. Infancy is the implicit critical window for seizure control (epileptic-encephalopathy presentations) and for initiating developmental therapy; this is inference from the case reports, not a demonstrated intervention window.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive — HP:0000007 (Autosomal recessive inheritance) (Monarch/HPO annotation of OMIM:614325). Both compound heterozygous (most families) and homozygous (PMID 35101781) genotypes occur.
- **Penetrance:** biallelic loss appears fully penetrant for a neurodevelopmental phenotype, though expressivity varies — the same homozygous deletion produced West syndrome in one sibling and ASD in the other (PMID 35101781); Rochtus et al. explicitly contrast this plausibly "fully penetrant" biallelic state with the heterozygous susceptibility deletion (PMID 30709877). Heterozygous carriers (obligate in parents) show incomplete penetrance/variable expressivity; deletions confined to exons 1–5 occur in healthy controls (PMID 39655047).
- **Epidemiology:** no prevalence or incidence figures exist in any retrieved source. Roughly 10–12 biallelic patients have been published worldwide since 2009 (six as of 2019 per PMID 30709877, plus subsequent reports). Orphanet's cross-referencing record returned no prevalence field. Carrier context: heterozygous exonic deletions ~0.11% in patient cohorts vs 0.02% in controls (Dabell et al. via PMID 39655047).
- **Anticipation, germline mosaicism, founder effects:** none reported. **Consanguinity:** relevant to homozygous cases; the Harrison compound-heterozygous family was explicitly non-consanguineous (PMID 21964664).
- **Demographics:** cases reported from Europe, the US, Turkey and Colombia; no ethnic clustering or sex bias is establishable from ~12 patients (tabulated biallelic cases were "mostly female, with two males" — PMID 30709877 table reading; too few for inference).

---

## 10. Diagnostics

- **Clinical criteria:** none standardized. Diagnosis is molecular. Pavone et al. found "No relevant similarities" between NRXN1-deletion twins and the Zollino consensus criteria for TCF4-Pitt-Hopkins, and concluded *"the clinical diagnosis remains inconclusive without the support of genetic analysis"* (PMID 39655047).
- **Genetic testing (the diagnostic mainstay):**
  - **Chromosomal microarray (CMA/array-CGH)** detects the exonic deletions that constitute most alleles; Harrison's sisters and the Imitola twins were diagnosed this way, and Imitola et al. recommend CMA as first-tier testing in ASD (PMIDs 21964664, 25149956). Aksu Uzunhan & Ayaz suggest array-CGH as a first test in epileptic encephalopathy (PMID 35101781).
  - **Sequencing of the second allele is essential:** Castronovo et al.'s systematic review concludes that children with early severe psychomotor delay, a Pitt-Hopkins-like phenotype and one exonic NRXN1 deletion should have the other allele sequenced for point mutations (PMID 30873608). Exome/genome sequencing with CNV calling can capture both allele types in one assay (the homozygous exon 2–5 deletion in PMID 35101781 was found by CNV analysis of exome data).
  - **Test availability:** MedGen lists 31 GTR-registered tests for this condition — 22 deletion/duplication analyses and 25 full-coding-region sequence analyses ([MedGen 482109](https://www.ncbi.nlm.nih.gov/medgen/482109)).
  - Karyotype, FISH, mtDNA and repeat-expansion testing have no specific role.
- **Supporting clinical workup:** EEG/video-EEG for seizures (burst-suppression and focal seizures documented in the severe infantile presentation, PMID 30709877); brain MRI (often normal; PMID 30709877); multi-organ assessment including heart, thorax and internal organs (PMID 39655047); sleep and respiratory observation for hyperventilation/apnea.
- **Biomarkers / laboratory tests / omics diagnostics:** none exist; no characteristic biochemical abnormality has been reported.
- **Differential diagnosis:** Pitt-Hopkins syndrome (TCF4; distinguished by its characteristic facial gestalt, which PTHSL2 lacks — facial features in the recessive cases are "rather unsuspicious"); Pitt-Hopkins-like syndrome 1 (CNTNAP2, the other condition in the original Zweier report, PMID 19896112); and for presentations with breathing anomalies and stereotypies, Rett and Angelman syndrome territory (clinical-overlap inference from the shared feature set; a formal differential list was not retrieved). Heterozygous NRXN1 deletion with a second diagnosis should also be excluded.
- **Screening:** no newborn or population screening. Carrier/cascade testing of relatives after a proband's diagnosis follows from the recessive inheritance (see §13).

---

## 11. Outcome / Prognosis

- **Survival:** no survival statistics exist. Reported biallelic patients were alive at ages 7–33 at publication (PMID 30709877); the one reported death in the related literature — day of life 49, after redirection of care for epileptic encephalopathy with respiratory failure — was the digenic NRXN1/NRXN2 VUS infant, not a confirmed biallelic NRXN1 case (PMID 30709877). The α-neurexin mouse data (early postnatal death from respiratory failure in double/triple KOs) raise the possibility that the most severe human biallelic genotypes are under-ascertained because of early mortality — an inference, not a retrieved claim.
- **Morbidity/function:** lifelong severe disability: severe ID in all reported biallelic cases, absent or minimal speech (0–25 words), delayed walking (2–5 years), epilepsy in roughly half, chronic GI dysfunction and sleep disturbance (PMIDs 30709877, 39655047). No EQ-5D/SF-36/PROMIS data exist.
- **Complications:** epilepsy (including epileptic encephalopathy/West syndrome), breathing dysregulation, recurrent airway infections (one tabulated case), constipation, reflux, scoliosis; early puberty was noted in the Harrison sisters (PMIDs 30709877, 21964664).
- **Recovery potential:** none for the core deficits; *"Regrettably, there is no cure for this disorder"* (PMID 39655047).
- **Prognostic factors:** not established. Within the broader NRXN1-deletion literature, deletion position (C-terminal/β-isoform involvement) correlates with epilepsy (PMIDs 22617343, 30709877), and biallelic genotypes disrupting α-NRXN1 exons beyond 1–5 appear more severe — but with ~12 patients, no validated prognostic model exists. No prognostic biomarkers.

---

## 12. Treatment

There is no disease-specific or disease-modifying therapy. Management is symptomatic and supportive (PMID 39655047):

- **Pharmacotherapy:** antiseizure medication for epilepsy — NCIT:C264 (Anticonvulsant Agent) — *"treatment should be administered, particularly addressing brain-associated anomalies such as epileptic seizures"* (PMID 39655047). No drug has been evaluated specifically in PTHSL2; no pharmacogenomic guidance exists (no PharmGKB/CPIC entries were retrieved for this condition). Infantile spasms in the West-syndrome presentation would follow standard spasm protocols (inference; the case report retrieved did not detail treatment).
- **Supportive/rehabilitative:** individualized psychotherapeutic and pharmacological interventions "supplemented by educational and support services" (PMID 39655047); in practice this means NCIT:C15747 (Supportive Care), NCIT:C15302 (Physical Therapy), NCIT:C121351 (Occupational Therapy), NCIT:C159273 (Speech Language Therapy), plus management of constipation, reflux and feeding (gastroenterology/nutrition) and of sleep disturbance — these modality mappings are standard-of-care framing around the review's general recommendation, not a published PTHSL2 protocol.
- **Advanced therapeutics:** no gene therapy, ASO, cell therapy or targeted therapy exists or is in trials for NRXN1 deficiency. A conceptual direction retrieved: Fernando et al. propose stratifying NRXN1 patients by loss- versus gain-of-function (aberrant isoform) mechanisms for future therapeutic design (cited as ref 46 in PMID 39655047); the Flaherty/Sebastian iPSC work showing mutant-allele production of novel isoforms (PMID 31784728) is the mechanistic basis for that idea.
- **Surgery:** none disease-specific; orthopedic (scoliosis) or cardiac (pulmonic stenosis) intervention as per the individual anomaly (inference from feature list).
- **Experimental/registries (not interventional trials):** no NCT-numbered interventional trial for NRXN1 was identified. Observational programs enrolling NRXN1 patients include [Simons Searchlight](https://simonssearchlight.org/gene-guide/nrxn2) (multi-gene registry; NRXN1 listed among conditions), the [Penn ASPE neurexin study](https://aspe.med.upenn.edu/research/neurexin) (currently NRXN1 2p16.3 deletions/duplications), and the Trinity College Dublin/KCL [Synaptic Gene Study](https://www.tcd.ie/media/tcd/medicine/psychiatry/pdf/nrxn-newsletter-nov2019.pdf).
- **Treatment outcomes:** no response-rate data exist for this population.

---

## 13. Prevention

- **Primary prevention:** not possible for the affected individual; prevention operates at the reproductive level. For couples who are both carriers (e.g., parents of a proband), each pregnancy carries a 25% recurrence risk (standard autosomal-recessive risk; inheritance per Monarch HP:0000007). Prenatal diagnosis and preimplantation genetic testing are technically feasible once both familial alleles are known (inference from the molecular diagnosis; no PTHSL2-specific guideline was retrieved).
- **Genetic counseling** — NCIT:C15240 (Genetic Counseling) — is the central preventive intervention, and it is complicated on the carrier side: Castronovo et al. conclude that incomplete penetrance and pleiotropy of heterozygous NRXN1 deletions limit *"prognosis after prenatal detection"* and advise seeking additional genetic risk factors (PMID 30873608). Sciacca et al. recommend neurobehavioral follow-up for newborn deletion carriers (PMID 35626875).
- **Secondary prevention:** early molecular diagnosis (first-tier CMA in ASD/epileptic encephalopathy; second-allele sequencing per PMIDs 25149956, 35101781, 30873608) enables early seizure management and early developmental intervention, and cascade carrier testing of siblings.
- **Tertiary prevention:** anticipatory management of seizures, aspiration/feeding risk, constipation, scoliosis surveillance and sleep problems (framing of the feature list; no published surveillance guideline exists).
- **Immunization, behavioral, public-health and prophylactic measures:** no disease-specific recommendations exist (routine care applies).

---

## 14. Other Species / Natural Disease

- **No naturally occurring NRXN1 disease** in companion animals or wildlife was retrieved (no OMIA record surfaced in searches).
- **Orthologs** (identifiers retrieved from the MGI marker page): mouse *Nrxn1* — MGI:1096391, NCBI Gene 18189, Chr17 (GRCm39 Chr17:90,341,059–91,400,499, minus strand) — NCBITaxon:10090 (Mus musculus); rat ortholog (1 gene; ID not retrieved); zebrafish *nrxn1a* and *nrxn1b* (duplicated ortholog pair; IDs not retrieved). Drosophila melanogaster (NCBITaxon:7227) has a neurexin ortholog whose manipulation alters synaptic bruchpilot levels (Zweier et al. 2009, PMID 19896112); Homo sapiens = NCBITaxon:9606. Caenorhabditis elegans (NCBITaxon:6239) also has a neurexin gene per general knowledge, but no C. elegans disease-model data were retrieved this session, so none are claimed.
- **Comparative biology:** the synaptic-adhesion mechanism is deeply conserved (fly → mouse → human), but with a notable species difference directly relevant to modeling: heterozygous NRXN1 loss severely impairs neurotransmitter release in human neurons while equivalent engineered mouse neurons were unaffected (Pak et al. 2015, [PMC4560990](https://pmc.ncbi.nlm.nih.gov/articles/PMC4560990) search summary).
- **Zoonotic transmission:** not applicable.

---

## 15. Model Organisms

- **Mouse (primary mammalian model).** MGI lists 28 mutations/alleles for *Nrxn1* (14 targeted, 9 endonuclease-mediated, 4 gene-trap, 1 transposon-induced), 105 IMSR-available strains/lines, and 31 phenotype annotations from 5 alleles; the designated disease-model allele is **Nrxn1^tm1Sud** (MGI:3042794), annotated by MGI as a model for autism spectrum disorder, schizophrenia, and — as the human-disease annotation — **Pitt-Hopkins-like syndrome 2 (DOID:0111332, OMIM:614325)** ([MGI:1096391](https://www.informatics.jax.org/marker/MGI:1096391)). Knockout biology: reduced Ca²⁺-dependent α-latrotoxin binding and Ca²⁺-dependent reduction of glutamate release from synaptosomes (MGI summary); Nrxn1α-KO hippocampus shows selectively reduced mEPSC frequency and weakened excitatory input–output relation with normal inhibition (Etherton et al. 2009, [PMC2764944](https://pmc.ncbi.nlm.nih.gov/articles/PMC2764944)); α-neurexin double/triple knockouts show severe presynaptic Ca²⁺-channel-coupled transmission deficits and early postnatal death with brainstem-intrinsic breathing irregularity (Missler et al. 2003, as summarized in PMIDs 30709877 and [PMC4333794](https://pmc.ncbi.nlm.nih.gov/articles/PMC4333794)).
  - **Recapitulation:** good for the synaptic-transmission deficit, breathing dysregulation and early-death severity gradient of complete α-neurexin loss. **Limitations:** single Nrxn1 KO mice are far milder than human biallelic patients, and the human-specific severity of NRXN1 loss in neurons (Pak 2015) plus redundancy with Nrxn2/Nrxn3 limit direct translation.
- **Human iPSC/ESC neurons (key human model).** Conditional heterozygous NRXN1-null human ESC-derived neurons: normal differentiation/synapse numbers but severely impaired neurotransmitter release and elevated CASK (Pak et al. 2015). Patient-derived hiPSC neurons with NRXN1 deletions: aberrant NRXN1α splicing against a background of 123 wild-type in-frame isoforms, with mutant alleles expressing novel isoforms, and effects differing between glutamatergic and GABAergic neurons (Flaherty et al. 2019, Nat Genet, PMID 31784728); follow-up work reports misregulated splicing regulators producing an immature global splicing program (Sebastian et al. 2023, [Nat Commun](https://www.nature.com/articles/s41467-023-39420-6.pdf)). These model the heterozygous state; no published biallelic-patient iPSC line was retrieved.
- **Drosophila.** Neurexin-ortholog loss alters synaptic structure and levels of the active-zone protein bruchpilot — the founding cross-species mechanistic evidence for PTHSL1/2 (Zweier et al. 2009, PMID 19896112).
- **Resources:** MGI (marker MGI:1096391; phenotype detail at the MGI phenotype page), IMSR (105 lines), Simons Searchlight/SFARI Gene ([NRXN1 entry](https://gene.sfari.org/GeneDetail/NRXN1)) for human cohort resources.

---

## Key limitations of the evidence base

1. The entire biallelic-disease literature is ~10–12 patients in case reports; every frequency above has a single-digit denominator.
2. The nosology is actively debated: Pavone et al. 2024 state the *"Relationship between PTHSL2 and NRXN1 remains to be established"* while still endorsing the separate ORPHA:600663 entry (PMID 39655047).
3. OMIM's full entry (clinical synopsis, per-variant molecular genetics) could not be fetched (HTTP 403), so OMIM-specific details are reported only as relayed by MedGen, Monarch and search summaries; several abstracts were likewise available only in paraphrase with short verbatim quotes.
4. Ten of the 16 HPO term-ID/label pairings came from a partially summarized Monarch API response (cross-checked against MedGen's feature list); the six marked verbatim plus the OLS-verified terms are fully confirmed.

## Principal sources

[MedGen 482109](https://www.ncbi.nlm.nih.gov/medgen/482109) · [Monarch MONDO:0013690](https://api.monarchinitiative.org/v3/api/entity/MONDO:0013690) · [Orphadata ORPHA:600663](https://api.orphadata.com/rd-cross-referencing/orphacodes/600663) · [ClinGen NRXN1 dosage](https://dosage.clinicalgenome.org/clingen_gene.cgi?sym=NRXN1) · [MGI Nrxn1](https://www.informatics.jax.org/marker/MGI:1096391) · Zweier 2009 (PMID 19896112; [PMC2775834](https://pmc.ncbi.nlm.nih.gov/articles/PMC2775834)) · Harrison 2011 (PMID 21964664) · Duong 2012 (PMID 22337556) · Schaaf 2012 (PMID 22617343) · Béna 2013 (PMID 23533028) · Imitola 2014 (PMID 25149956) · Ruiz-Botero 2019 (PMID 28343708) · Rochtus 2019 (PMID 30709877; [PMC6371743](https://pmc.ncbi.nlm.nih.gov/articles/PMC6371743)) · Castronovo 2020 (PMID 30873608) · Aksu Uzunhan 2022 (PMID 35101781) · Sciacca 2022 (PMID 35626875) · Pavone 2024 (PMID 39655047; [PMC11627049](https://pmc.ncbi.nlm.nih.gov/articles/PMC11627049/)) · Flaherty 2019 (PMID 31784728) · Pak 2015 ([PMC4560990](https://pmc.ncbi.nlm.nih.gov/articles/PMC4560990)) · Etherton 2009 ([PMC2764944](https://pmc.ncbi.nlm.nih.gov/articles/PMC2764944)) · [BMC Med Genet 2011 biallelic-case table](https://bmcmedgenet.biomedcentral.com/articles/10.1186/1471-2350-12-106/tables/5) · [Rujescu schizophrenia CNV study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2695245) · [SFARI Gene NRXN1](https://gene.sfari.org/GeneDetail/NRXN1) · [Penn ASPE study](https://aspe.med.upenn.edu/research/neurexin) · [Simons Searchlight](https://simonssearchlight.org/gene-guide/nrxn2)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 22 |
| On topic | 16 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Not in the configured ontologies | 7 |
| Terms whose name was checked | 36 |
| Terms named correctly | 33 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0000956` (2 mentions) - the report calls it "cognition, language, epilepsy"; UBERON calls it **cerebral cortex**
- `UBERON:0002421` (2 mentions) - the report calls it "model-system synaptic phenotypes; one patient's MRI cyst deflecting the hippocampus"; UBERON calls it **hippocampal formation**
- `UBERON:0001896` (2 mentions) - the report calls it "respiratory rhythm; arcuate-nucleus hypoplasia in the related fatal case"; UBERON calls it **medulla oblongata**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `MONDO:0035774` (obsolete NRXN1-related severe neurodevelopmental disorder-motor stereotypies-chronic constipation-sleep-wake cycle disturbance) (1 mention) - replaced by `MONDO:0013690`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:8008` - called "NRXN1", "neurexin 1"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614325` (5 mentions)
- `ORPHA:600663` (5 mentions), reported as "exact, validated mapping to OMIM 614325"
- `DOID:0111332` (2 mentions), reported as "DOID"
- `ECO:0000304` (1 mention)
- `MGI:1096391` (6 mentions)
- `Chr17:90` (1 mention)
- `MGI:3042794` (1 mention), reported as "Nrxn1^tm1Sud"