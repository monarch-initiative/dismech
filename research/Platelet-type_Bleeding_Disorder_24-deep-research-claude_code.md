---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T17:01:39.191527'
end_time: '2026-12-24T17:12:16.212943'
duration_seconds: 637.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Platelet-type Bleeding Disorder 24
  mondo_id: MONDO:0030996
  category: Mendelian
  causal_genes: ITGB3
  omim_id: OMIM:619271
  synonyms: BDPLT24; Glanzmann Thrombasthenia-Like With Macrothrombocytopenia 2; ITGB3-related
    thrombocytopenia; bleeding disorder, platelet-type, 24, autosomal dominant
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
  web_search_requests: 3
  num_turns: 21
  total_cost_usd: 1.9161171750000003
  session_id: bb403f8e-0474-416e-ba74-65b082eb0c2b
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 77
  retrieval_calls: 72
  assistant_text_blocks: 10
citation_count: 18
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 3
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:18065693
  - PMID:41503871
  relevance_assessed: 34
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 28
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 4
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0030996
    reported_labels:
    - is caused by variants in **_ITGB3
    - 'label: *bleeding disorder, platelet-type, 24'
    ontology_label: bleeding disorder, platelet-type, 24
  not_configured: 3
  not_configured_terms:
  - OMIM:619271
  - ORPHA:140957
  - ORPHA:849
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Platelet-type Bleeding Disorder 24
- **MONDO ID:** MONDO:0030996 (if available)
- **Causal gene(s):** ITGB3
- **OMIM:** OMIM:619271
- **Synonyms:** BDPLT24; Glanzmann Thrombasthenia-Like With Macrothrombocytopenia 2; ITGB3-related thrombocytopenia; bleeding disorder, platelet-type, 24, autosomal dominant
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Platelet-type Bleeding Disorder 24** covering all of the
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

I'll research this disease now. Let me start by retrieving authoritative sources.

Let me run several searches in parallel to gather the primary literature.

Let me retrieve the key primary sources in detail.

The main databases are blocked by bot checks. Let me check the proxy README for workarounds.

Let me use the Europe PMC and NCBI E-utilities APIs via curl, which avoid the bot checks.

Curl needs approval which I can't get non-interactively. Let me use the web-fetch agent against the Europe PMC REST API, which returns JSON and avoids bot checks.

Excellent — I now have verified PMIDs. Let me retrieve the comprehensive 2026 review's full text and the key abstracts, plus find the foundational 2011 papers.

## Source status

- **URL read:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12780958/fullTextXML (HTTP 200, JATS XML, non-preapproved source)
- **Verbatim coverage:** Two reads, each returning about 40,000 characters of verbatim XML text. The first covered the front matter, abstract, Introduction, Sections 2–3, and the start of Table 1. The second, using the offset returned by the first, covered the rest of Table 1, Section 4 (4.1–4.3), Section 4.2 (transmembrane variants), Section 5 (Discussion), and Section 6 (Prospect). The verbatim text ends at the Author Contributions section.
- **Not verified verbatim:** About 54,500 characters after Author Contributions, which the tool's summary describes as back matter and references.
- **Discrepancy:** The summaries that accompanied both reads say the abstract, Table 1, and the Discussion are missing. That is wrong, since the verbatim text contains all three. I relied on the verbatim text and did not use those summary claims.
- **Quoting:** Under the non-preapproved-source rules, I paraphrase the abstract and keep every quote under 125 characters. The article has no HGVS "p." strings. It uses residue names with signal-peptide-inclusive numbers in parentheses. Per footnote a, the αIIb offset is 31 residues and the β3 offset is 26.

## 1. Abstract (paraphrased; verbatim text exists in the first read)

The abstract covers these points:
- Glanzmann thrombasthenia is autosomal recessive and involves impaired αIIbβ3 function, with normal platelet counts in the classical form.
- "very rare mutations in ITGA2B (encoding αIIb) and/or ITGB3 (encoding β3) cause macrothrombocytopenia" and increased anisotropy.
- These mutations mainly sit in the membrane-proximal region and are autosomal dominant. The authors treat the condition as a subset of congenital macrothrombocytopenia.
- Gain-of-function mutations underlie most cases and distinguish it from classical GT.
- "recent reports have documented non-activating ITGB3 mutations that also cause macrothrombocytopenia."
- The review summarises reported gain-of-function cases and discusses the molecular pathways involved.

## 2. ITGA2B and ITGB3 variants

Table 1 has 13 rows, and I read all of them verbatim. The footnote states that "β3Arg734-to-Cys has been shown to be a non-activating mutation in the latest study." The table's "Protein region" column uses "Salt-bridge," "CT," "TMD," and "EMD." The footnote defines CT, ECD, and TMD, but not EMD. The text describes the EMD-labelled variants as membrane-proximal (Asp621–Glu660) or extracellular (Cys560).

| Gene | Variant (source numbering; signal-peptide-inclusive) | Region | Report | Platelets | Surface αIIbβ3 (% normal) | Activation evidence |
|---|---|---|---|---|---|---|
| ITGA2B | Arg995→Gln (Arg1026→Gln) | Salt bridge (membrane-proximal) | 1992 | 100–160; giant platelets | 15–20 | Table: "Increased AI (transfected CHO cell)"; text: no spontaneous activation in CHO, AI 23 vs 8 |
| ITGA2B | Arg995→Trp (Arg1026→Trp) | Salt bridge | 2011, 4 Japanese pedigrees | 65–122 | 50–70 | Spontaneous partial activation, FAK phosphorylation |
| ITGB3 | Asp723→His (Asp749→His) | Salt bridge with αIIb Arg995 | 2008 | 80; MPV 17 fL | Decreased | Spontaneous PAC-1 binding |
| ITGA2B | Gly991→Cys (Gly1022→Cys) | CT (GFFKR) | 2013 row | 22–102 | 3–11 | Spontaneous PAC-1, FAK phosphorylation (293T); compound heterozygote with Arg422* |
| ITGA2B | Phe993del (Phe1024del) | CT | 2013 row | 59–111 | 74–78 | Spontaneous PAC-1, FAK phosphorylation (293T) |
| ITGB3 | Arg734→Cys (Arg760→Cys) | Distal CT | 2020 | 115; MPV 13 fL | 77 | Spontaneous PAC-1 in patient; later mouse data non-activating |
| ITGB3 | Leu718→Pro (Leu744→Pro) | TMD | 2010 (Jayo, Spanish woman) | 127 | 47 | Spontaneous PAC-1 in CHO |
| ITGB3 | Leu718→Pro | TMD | 2013 (Kobayashi, 4-generation family, 6 affected) | 49–72; normal size | 43–75 | Raised resting PAC-1 binding |
| ITGB3 | Thr720del (Thr746del) | TMD | 2018 (Japanese family) | 58–86; MPV 12.8–14.5 fL | 40 | Spontaneous PAC-1, FAK phosphorylation |
| ITGB3 | Cys560→Arg (Cys586→Arg) | Extracellular (third cysteine-rich repeat) | 2001, homozygous | 100–150 | 20 (about 80% reduction) | Spontaneous PAC-1 and fibrinogen binding; LIBS exposed |
| ITGB3 | Asp621–Glu660 deletion (Asp647–Glu686), splice C.2134+1G>C | Membrane-proximal β-tail (table: EMD) | 2009, Italian pedigrees | 26–79; MPV 14.2 fL | Decreased | No direct spontaneous activation shown |
| ITGB3 | Asp621–Glu660 deletion, splice C.2134+1G>A | Same | 2013, Japanese | 29–113 | 67 | Spontaneous PAC-1, FAK phosphorylation (293T) |
| ITGB3 | Asn331→Ser (Asn357→Ser; text: Asn305→Ser) | Extracellular βI-like domain | 2018 (Bury); compound heterozygote with Arg760→Trp | 64–90; MPV 13 fL | Decreased | Spontaneous PAC-1; enhanced internalisation |

Variants described in the text but not in Table 1:
- **ITGB3 Arg760→Trp (Arg786→Trp), cytoplasmic tail:** Found with Asn305→Ser in Bury et al. Alone, it "only affected outside-in signalling without exhibiting a dominant effect."
- **ITGB3 Leu718 in-frame 3-bp deletion (c.2230_2232delCTC), TMD:** Autosomal dominant moderate macrothrombocytopenia. "decreased but not spontaneous activation," with enlarged α-granules.
- **ITGB3 Thr720→Pro and His722→Pro (TIH motif):** Macrothrombocytopenia with no spontaneous activation observed. The text places the L717–D723 sequence in the membrane-proximal region.
- **ITGB3 Leu705→Arg (Leu731→Arg):** Platelets 51 × 10⁹/L, MPV 11 fL. "functional assays to evaluate spontaneous activation... were not conducted."

Numbering note for your examples: p.Asp723His = Asp723→His (Asp749); p.Thr720del = Thr720del (Thr746del); p.Leu718del = the c.2230_2232delCTC deletion (Leu718 also appears as Leu744 with the Pro substitution); p.Cys560Arg = Cys560→Arg (Cys586); p.Arg760Cys = Arg734→Cys (Arg760); p.Arg995Trp/Gln = ITGA2B Arg995 (Arg1026).

## 3. Mechanism and pathophysiology (verbatim Introduction, Section 2–3, and Discussion)

- **Salt bridge and conformation:** Gain-of-function changes disrupt the αIIb Arg995/β3 Asp723 salt bridge. The verbatim text says "The activation of αIIbβ3 requires disruption of the αIIb‐Arg995/β3‐Asp723 salt bridge within the IMC."
- **Two consequences** (Introduction): constitutive activation, and impaired megakaryocytopoiesis "due to defective cytoskeletal remodelling caused by aberrant integrin signalling."
- **Outside-in signalling:** "constitutive activation of αIIbβ3‐mediated outside‐in signalling negatively influences proplatelet formation." Discussion: "FAK phosphorylation... negatively regulate[s] megakaryocyte maturation by inhibiting TPO signalling."
- **(a) Platelet dysfunction:** Aggregation and spreading are impaired. The Discussion says the mutations "impair platelet aggregation and spreading functions." Platelet lifespan is also shortened: "shortened platelet lifespan," described for Arg995Trp.
- **(b) Macrothrombocytopenia, RhoA/ROCK and proplatelets:**
  - "Gain‐of‐function mutations in αIIbβ3 downregulate RhoA activity, relieving its inhibitory effect on PPF." Physiologically, "downregulation of active RhoA is a prerequisite for microtubule polymerisation during PPF."
  - "This leads megakaryocytes to form precocious proplatelets." Early platelet release in the marrow niche may lead to poor entry into circulation or early clearance.
  - Asp723His: aberrant proplatelet formation, with "enlarged tips and reduced branches." The authors propose "αIIbβ3‐mediated RhoA/ROCK inhibition and microtubule reorganisation."
  - Arg995Trp (mouse knock-in): reduced proplatelet tips, larger platelets, and "Megakaryocyte development... remains unaffected."
  - Actin and microtubules: "excessive actin polymerisation with impaired depolymerization and aberrant microtubule reorganisation," producing proplatelets with fewer tips that are larger and asymmetric.
- **Myosin light chain:** No mention found in the verbatim text.
- **Receptor internalisation and surface loss:** "Persistent activation of αIIbβ3 likely triggers enhanced internalisation and lysosomal degradation." Surface levels fall, as the table shows.
- **Two routes to one pathway:** "both gain‐of‐function mutations and non‐activating mutations induce macrothrombocytopenia through suppression" of the RhoA/cytoskeletal axis.

## 4. Non-activating ITGB3 variants

- **Arg734→Cys (Arg760→Cys):** The text says "recent studies utilising mouse models have demonstrated that β3Arg734‐to‐Cys mutations caused macrothrombocytopenia without inducing spontaneous activation." It adds: "This provided the first evidence that a non‐activating ITGB3 mutation could lead to macrothrombocytopenia." The 2020 patients had a higher resting PAC-1 signal with normal fibrinogen binding, which the authors call "ineffective" activation.
- **Thr720→Pro and His722→Pro (TIH motif):** Macrothrombocytopenia with no spontaneous activation observed.
- **Leu718 deletion (c.2230_2232delCTC):** Decreased but not spontaneous activation.
- **Leu705→Arg:** Activation not tested.
- **Arg760→Trp (alone):** Affected outside-in signalling without a dominant effect.

## 5. Clinical features, inheritance, diagnosis, management

- **Clinical features:** Mucocutaneous bleeding in most reported cases. Some patients are asymptomatic or have no significant bleeding (Leu705Arg). Counts range from mild thrombocytopenia to normal. Anisocytosis or anisotropy and macrothrombocytopenia are common. Aggregation to ADP, collagen, and other agonists is often reduced, while ristocetin response is typically normal (Jayo; Gresele). Gresele reports a prolonged PFA-100 closure time.
- **Inheritance:** Autosomal dominant. "classical GT is inherited in an autosomal recessive manner," whereas "this gain‐of‐function mutation exerts a dominant effect." Exceptions in the table are the homozygous Cys560Arg case and compound heterozygotes (Arg995Gln with a splicing defect; Gly991Cys with Arg422*; Arg760Trp with Asn305Ser).
- **Diagnosis:** The verbatim text reports these assays: flow cytometry for surface αIIbβ3; resting and activated PAC-1 and fibrinogen binding; activation index (resting PAC-1 relative to PMA-stimulated); LIBS epitope staining; FAK phosphorylation; electron microscopy; aggregation; clot retraction; spreading; western blot for β3 bands; and proplatelet analysis of CD34+-derived megakaryocytes. No explicit diagnostic algorithm appears.
- **Management:** The Discussion says "targeted modulation of the RhoA/ROCK pathway may represent a therapeutic strategy." The Prospect section adds that in vivo validation with mutant mice is still needed to test "whether targeted modulation of the RhoA/ROCK pathway can rescue" the abnormalities. I found no clinical treatment section in the verbatim text.

## 6. Key sentences on the causal chain (verbatim, each under 125 characters)

- "Gain‐of‐function mutations in αIIbβ3 downregulate RhoA activity, relieving its inhibitory effect on PPF."
- "This leads megakaryocytes to form precocious proplatelets"
- "Persistent activation of αIIbβ3 likely triggers enhanced internalisation and lysosomal degradation"
- "non‐activating αIIbβ3 mutations can also cause macrothrombocytopenia by disrupting the RhoA/cytoskeletal axis"
- "both gain‐of‐function mutations and non‐activating mutations induce macrothrombocytopenia through suppression"
- "Downregulation of RhoA activity represents the common core mechanism"

URLs read: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12780958/fullTextXML (two reads, the second using an offset of 39913).

I have strong primary-literature coverage. Let me gather ontology term identifiers (looked up, not recalled) and a couple more sources while the review full-text fetch runs.

I now have comprehensive, retrieved source material. Writing the report inline.

---

# Comprehensive Research Report: Bleeding Disorder, Platelet-Type, 24 (BDPLT24)

**MONDO:0030996 · OMIM:619271 · Causal gene: _ITGB3_ (HGNC:6156)**

> **Interpretation note / scope:** The disease assigned here — **bleeding disorder, platelet-type, 24 (BDPLT24)**, OMIM 619271, MONDO:0030996 — is caused by variants in **_ITGB3_** (integrin subunit beta-3, which encodes the platelet integrin β3 / GPIIIa subunit of the αIIbβ3 / GPIIb-IIIa fibrinogen receptor), confirmed via the NCBI MedGen record for concept C5543280 (MedGen UID 1785711), which lists gene *ITGB3* (17q21.32, NCBI Gene 3690), MONDO:0030996 and OMIM:619271. BDPLT24 is the **ITGB3**-linked form of autosomal dominant Glanzmann thrombasthenia–like macrothrombocytopenia; the closely related **ITGA2B**-linked form is a separate entry (BDPLT16 / OMIM 187800). I have kept the two distinct throughout and flag where literature mixes αIIb (*ITGA2B*) and β3 (*ITGB3*) data.
>
> **Source-access caveat:** OMIM (omim.org), ClinVar record pages, and the HTML of PMC/Haematologica were blocked to automated access during this session (HTTP 403 / reCAPTCHA / proxy refusal). I therefore could **not** read the primary OMIM 619271 text verbatim. The molecular, clinical and mechanistic content below is built from sources I *did* retrieve: the NCBI MedGen record, the Orphanet/ORDO and HPO/GO/CL/UBERON/CHEBI/NCIT entries via EBI OLS4, and the full text or verbatim abstracts of the primary papers (via Europe PMC APIs). Where a claim would require OMIM's own text I say so.
>
> **Numbering caveat:** Two residue-numbering conventions appear in this literature — mature-protein numbering (used by most clinical reports, e.g. D723H, R760C) and signal-peptide-inclusive numbering (used in the 2026 review, e.g. Asp749, Arg786). I use mature numbering and give the review's conversion in brackets where needed.

---

## 1. Disease Information

**Overview.** BDPLT24 is an autosomal dominant congenital **macrothrombocytopenia** (low platelet count with abnormally large, size-variable platelets) caused by heterozygous variants in *ITGB3*. It belongs to the group variously called **Glanzmann thrombasthenia (GT)-like syndrome (GTLS)**, **αIIbβ3- / ITGA2B/ITGB3-related macrothrombocytopenia**, or **ITGB3-related thrombocytopenia**. Per the OMIM-derived MedGen definition, it is "an autosomal dominant form of congenital macrothrombocytopenia associated with platelet anisocytosis," a disorder of platelet production in which affected individuals "may have no or only mildly increased bleeding tendency" and show "mild platelet functional abnormalities" in vitro (NCBI MedGen C5543280). It is mechanistically distinct from classic autosomal **recessive** Glanzmann thrombasthenia: most BDPLT24 variants are **gain-of-function**, producing a constitutively (partially) activated αIIbβ3 receptor, whereas classic GT is a quantitative/qualitative loss of the same receptor (Wu et al. 2026, PMID 41503871; Ghevaert et al. 2008, PMID 18065693).

**Key identifiers (retrieved):**
- **OMIM:** 619271
- **MONDO:** MONDO:0030996 (label: *bleeding disorder, platelet-type, 24*) — confirmed in MedGen C5543280
- **UMLS/MedGen:** CUI C5543280; MedGen UID 1785711
- **Gene:** *ITGB3* — **HGNC:6156** (confirmed via OLS4); OMIM gene 173470; NCBI Gene 3690; locus 17q21.32
- **Orphanet:** No ITGB3-specific ORPHA code was retrievable. The nearest ORDO concepts are **ORPHA:140957** ("Autosomal dominant macrothrombocytopenia") and **ORPHA:849** ("Glanzmann thrombasthenia"); neither was explicitly cross-linked to OMIM 619271 in the data I retrieved. *(Not confirmed: exact Orphanet mapping.)*
- **ICD-10/ICD-11, MeSH:** Not retrieved with a confirmed specific code for BDPLT24. *(Information not available in this session — likely coded under general inherited thrombocytopenia / platelet function disorder categories.)*

**Synonyms / alternative names** (from the template and MedGen): BDPLT24; **Glanzmann thrombasthenia-like with macrothrombocytopenia 2** (confirmed synonym in MedGen C5543280); ITGB3-related thrombocytopenia; bleeding disorder, platelet-type, 24, autosomal dominant. Broader literature umbrella terms: Glanzmann thrombasthenia-like syndrome (GTLS), ITGA2B/ITGB3-related macrothrombocytopenia (Wu et al. 2026, PMID 41503871).

**Source type.** The knowledge base here is **aggregated disease-level** (OMIM/MedGen/Orphanet) combined with **individual patient / family case reports and functional studies** in the primary literature (small pedigrees, transfected cell lines, and knock-in mice). No EHR-scale cohort was identified; this is a rare Mendelian disorder described in dozens of families worldwide.

---

## 2. Etiology

**Primary cause — genetic.** Heterozygous (occasionally homozygous/compound heterozygous) germline variants in *ITGB3* (β3 / GPIIIa subunit of integrin αIIbβ3). The dominant disease mechanism is **gain-of-function**: variants that destabilize the resting conformation of αIIbβ3 and lock it in a partially activated state. Ghevaert et al. described a 3-generation pedigree with "a dominantly inherited macrothrombocytopenia" segregating the ITGB3 **D723H** variant, which disrupts the membrane-proximal cytoplasmic salt bridge (PMID 18065693). The 2026 review states the overarching rule: gain-of-function mutations in *ITGA2B* or *ITGB3* "underlie the pathogenesis of most" cases and mechanistically distinguish the disorder from classical GT (Wu et al. 2026, PMID 41503871).

A second, more recently recognized class is **non-activating** *ITGB3* variants that still cause macrothrombocytopenia — e.g., **R760C** (Arg734 mature), shown in knock-in mice to cause thrombocytopenia "without inducing spontaneous activation" and to impair the αIIbβ3/RhoA pathway (Nakata et al. 2025, PMID 40766875; discussed in Wu et al. 2026, PMID 41503871).

**Genetic risk factors (causal variants / loci).** The causal locus is *ITGB3* itself (17q21.32). No separate susceptibility loci or modifier genes specific to BDPLT24 were retrieved. Reported disease-defining variants cluster in the **cytoplasmic tail, transmembrane domain, and membrane-proximal extracellular region** of β3 (see §4). Dominant inheritance means a single pathogenic allele and a positive **family history** are the principal genetic risk determinants.

**Environmental / lifestyle risk factors.** None established as causing the disorder — this is a monogenic condition. However, *bleeding severity* is modulated by acquired/environmental factors common to platelet disorders: antiplatelet/anticoagulant drugs, trauma, surgery, and (in affected women) **menstruation and childbirth** (menorrhagia and peripartum bleeding are documented features; MedGen C5543280 lists menorrhagia). *(No formal epidemiological risk-factor study specific to BDPLT24 was retrieved.)*

**Protective factors.** No genetic or environmental protective factors specific to BDPLT24 were retrieved. (Conceptually, avoidance of antiplatelet agents and prophylactic antifibrinolytics reduce bleeding — see §12/§13 — but these are management, not disease-protective factors.)

**Gene-environment interactions.** Not formally characterized for BDPLT24. The clinically relevant interaction is between the constitutively primed receptor and **hemostatic challenges** (surgery, delivery, trauma) that unmask bleeding in otherwise mildly symptomatic carriers. *(No GxE database entry retrieved.)*

---

## 3. Phenotypes

Phenotype data below are drawn from MedGen C5543280 (HPO-linked features), the primary pedigree reports, and Wu et al. 2026. Frequencies are qualitative because cohorts are small.

| Phenotype | Type | Suggested HPO term | Onset / severity / course | Frequency | Notes & source |
|---|---|---|---|---|---|
| Macrothrombocytopenia (large platelets + low count) | Lab/clinical sign | **HP:0040185** (Macrothrombocytopenia) | Congenital; mild–moderate; stable/lifelong | Core/near-universal | Defining feature (PMID 18065693; 41503871) |
| Thrombocytopenia | Lab | **HP:0001873** (Thrombocytopenia) | Congenital; often mild | Common; counts ~26–160 ×10⁹/L across variants | Table 1, Wu 2026 (PMID 41503871) |
| Increased mean platelet volume (MPV) | Lab | **HP:0011877** (Increased mean platelet volume) | Congenital; MPV ~12.8–17 fL reported | Common | PMID 18065693; 41503871 |
| Platelet anisocytosis | Lab/morphology | **HP:0032438** (Platelet anisocytosis) | Congenital | Common | MedGen C5543280 |
| Abnormal / impaired platelet aggregation | Lab | **HP:0030402** (Abnormal platelet aggregation) | Congenital | Common (reduced ADP/collagen/epinephrine; ristocetin usually normal) | PMID 41503871; MedGen C5543280 |
| Epistaxis | Symptom | **HP:0000421** (Epistaxis) | Childhood onset; mild–moderate; episodic | Common | Mucocutaneous pattern (PMID 41503871) |
| Menorrhagia | Symptom | **HP:0000132** (Menorrhagia) | From menarche; variable | Common in affected women | MedGen C5543280 |
| Bruising susceptibility (easy bruising) | Sign | **HP:0000978** (Bruising susceptibility) | Childhood; mild–moderate | Common | Mucocutaneous pattern |
| Gingival bleeding | Symptom | **HP:0000225** (Gingival bleeding) | Variable | Reported | Mucocutaneous pattern |
| Prolonged bleeding time / prolonged bleeding after surgery | Lab/sign | **HP:0003010** (Prolonged bleeding time); **HP:0004846** (Prolonged bleeding after surgery) | Lifelong; provoked | Variable | Prolonged PFA-100 closure reported (PMID 41503871) |

**Phenotype characteristics (overall).**
- **Age of onset:** Congenital/neonatal (thrombocytopenia and large platelets present from birth); bleeding symptoms typically manifest in childhood.
- **Severity:** Generally **mild**, variable. The MedGen/OMIM definition stresses "no or only mildly increased bleeding tendency." A minority are essentially asymptomatic (e.g., the Leu705Arg carriers; PMID 41503871). Severe bleeding is unusual and tends to occur with compound/biallelic states that behave like variant GT (PMID 29439184).
- **Progression:** **Stable/non-progressive** (a production defect), lifelong; bleeding is **episodic/provoked** by hemostatic challenge.
- **Quality of life:** Not formally quantified for BDPLT24 (no EQ-5D/SF-36 data retrieved). Impact is driven by menorrhagia, surgical/dental and peripartum bleeding, and need to avoid antiplatelet agents. *(Per-phenotype QoL scores not available.)*

---

## 4. Genetic / Molecular Information

**Causal gene.** *ITGB3* (β3 integrin subunit / platelet GPIIIa), **HGNC:6156**, OMIM gene 173470, NCBI Gene 3690, chromosome **17q21.32**. β3 pairs with αIIb (*ITGA2B*) to form the platelet fibrinogen receptor αIIbβ3 (GPIIb-IIIa).

**Pathogenic variants (mature-protein numbering; review's signal-peptide-inclusive numbering in brackets).** Retrieved from Table 1 and text of Wu et al. 2026 (PMID 41503871) and the cited primary reports:

| *ITGB3* variant | Domain/region | Functional effect | Key report(s) |
|---|---|---|---|
| **p.Asp723His (D723H)** [Asp749] | Cytoplasmic salt-bridge (with αIIb Arg995) | GOF — constitutive partial activation; spontaneous PAC-1 binding | Ghevaert 2008 (PMID 18065693) |
| **p.Arg760Cys (R760C)** [Arg734/Arg786 depending on convention] | Distal cytoplasmic tail | **Non-activating** in mouse KI; impairs αIIbβ3/RhoA; patient platelets showed raised resting PAC-1 | Morais 2020 (PMID 33276370); Nakata 2025 (PMID 40766875) |
| **p.Leu718Pro (L718P)** [Leu744] | Transmembrane domain | GOF — spontaneous PAC-1 (CHO); reduced surface expression | Jayo (Spanish patient) & Kobayashi 2013 (4-generation family), cited in PMID 41503871 |
| **p.Thr720del (T720del)** [Thr746] | Transmembrane/membrane-proximal | GOF — spontaneous activation + FAK phosphorylation; disrupts αIIb-R995/β3-D723 interaction | Miyashita 2018 (PMID 29380037) |
| **p.Thr720Pro; p.His722Pro (TIH motif)** | Membrane-proximal | Macrothrombocytopenia, **no** spontaneous activation | cited in PMID 41503871 |
| **p.Leu718del (c.2230_2232delCTC)** | Transmembrane | Decreased but not spontaneous activation; enlarged α-granules | cited in PMID 41503871 |
| **p.Leu705Arg (L705R)** [Leu731] | Cytoplasmic/membrane-proximal | Macrothrombocytopenia; activation not tested; often asymptomatic | cited in PMID 41503871 |
| **p.Cys560Arg (C560R)** [Cys586] | Extracellular, 3rd cysteine-rich repeat | GOF — spontaneous PAC-1 + fibrinogen binding; ~80% reduced surface αIIbβ3; **homozygous** | Hauschner 2015 (PMID 25806962); cited in PMID 41503871 |
| **β3 Asp647–Glu686 deletion** (splice c.2134+1G>C / G>A) [Asp621–Glu660] | Membrane-proximal β-tail | Reduced surface αIIbβ3; dominant-negative/LOF element (Italian & Japanese pedigrees) | Hauschner 2015 (PMID 25806962); Kashiwagi 2013 (PMID 24498605) |
| **p.Asn331Ser (N331S)** [Asn357/Asn305] | Extracellular βI-like domain | GOF — spontaneous PAC-1, enhanced internalization; compound het with R760W | Bury 2018 (PMID 29439184) |
| **p.Arg760Trp (R760W)** [Arg786] | Cytoplasmic tail | Affects outside-in signaling only; **no dominant effect alone** | Bury 2018 (PMID 29439184) |
| Novel **splice-donor-site** variant | Intronic/splicing | Inherited macrothrombocytopenia | Komeno 2023 (PMID 37515626) |
| **p.Phe153Ser (F153S)** [βI domain] | Extracellular βI domain | GOF — constitutive activation; "variant GT" with mild bleeding (with splice allele in trans) | Koukouritaki 2023 (PMID 36884296) |

**Comparator — _ITGA2B_ (the "type 1"/BDPLT16 counterpart, not BDPLT24):** p.Arg995Trp (4 Japanese pedigrees; Kunishima 2011, PMID 21454453) and p.Arg995Gln — these are the αIIb salt-bridge partners and cause the analogous dominant macrothrombocytopenia through the same mechanism.

**Variant classification (ACMG/AMP).** I could **not** retrieve ClinVar's per-variant classifications in this session (record pages blocked). Published variants are predominantly reported as **pathogenic/likely pathogenic** on functional + segregation evidence. *(Exact ClinVar significance and review status not confirmed here.)*

**Variant types/classes.** Missense (most, e.g. D723H, R760C, C560R, L718P, N331S, F153S), **in-frame deletions** (T720del, L718del, the 40-residue β-tail deletion), and **splice-site** variants (Komeno 2023; the del647-686 splice variants).

**Allele frequency.** Not retrieved. These are ultra-rare private/family variants; gnomAD/1000G frequencies were not accessible this session. *(Not confirmed — expected to be absent or singleton in population databases.)*

**Somatic vs germline.** **Germline** (constitutional, inherited). No somatic/COSMIC relevance.

**Functional consequences.** Predominantly **gain-of-function / activating** (dominant), producing a constitutively partially activated αIIbβ3; a subset are **non-activating** yet still pathogenic via the RhoA/cytoskeletal axis (Nakata 2025, PMID 40766875); some deletion/splice alleles carry **loss-of-function / dominant-negative** components affecting surface receptor expression (Hauschner 2015, PMID 25806962; Bury 2018, PMID 29439184). Bury et al. specifically titled their report around "a dominant effect of gain-of-function mutations" when co-inherited with a loss-of-function allele (PMID 29439184).

**Modifier genes.** No established BDPLT24-specific modifiers. Co-inherited platelet-gene variants can modify phenotype (e.g., a *TUBB1*-related macrothrombocytopenia co-occurring in a GT family, PMID 31565851; co-inheritance of *ITGA2B* and *TUBB1*, PMID 41881807) — context, not proven BDPLT24 modifiers.

**Epigenetics / chromosomal abnormalities.** No epigenetic mechanism or large-scale chromosomal abnormality is implicated; disease arises from point/small variants in *ITGB3*. *(No DNA-methylation/ENCODE data specific to this disorder retrieved.)*

**Suggested gene annotation:** HGNC:6156 (*ITGB3*); GO process **GO:0007229** (integrin-mediated signaling pathway).

---

## 5. Environmental Information

Not applicable as a cause — BDPLT24 is a monogenic constitutional disorder. **No environmental toxins, radiation, occupational exposures, lifestyle factors, or infectious agents** are implicated in its etiology (no CTD/TOXNET association retrieved). Environmental elements are relevant only as **bleeding triggers/aggravators**: antiplatelet drugs (e.g., aspirin/NSAIDs), anticoagulants, trauma, surgery, dental procedures, menstruation and childbirth. *(No disease-specific environmental database entry retrieved.)*

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A heterozygous **_ITGB3_ variant** (e.g., D723H in the cytoplasmic tail, T720del/L718P in/near the transmembrane domain, C560R extracellularly, or R760C distally) **leads to** destabilization of the resting αIIbβ3 conformation — for salt-bridge variants, by disrupting the αIIb-Arg995/β3-Asp723 cytoplasmic salt bridge within the inner membrane clasp (Ghevaert 2008, PMID 18065693; Wu 2026, PMID 41503871: "The activation of αIIbβ3 requires disruption of the αIIb-Arg995/β3-Asp723 salt bridge within the IMC").
2. This **results in** a **constitutively (partially) activated αIIbβ3** — demonstrated as spontaneous PAC-1 binding on resting platelets/transfectants and LIBS-epitope exposure (PMID 18065693; 24498605; 29380037). *(Branch: some variants, e.g. R760C and the TIH-motif changes, are "non-activating" yet still pathogenic — see step 6.)*
3. Constitutive activation **triggers** **spontaneous outside-in signaling**, including **FAK phosphorylation** (PMID 24498605; 29380037), which **negatively regulates** megakaryocyte maturation by inhibiting thrombopoietin (TPO) signaling (Wu 2026, PMID 41503871).
4. Aberrant integrin signaling **downregulates RhoA activity**: "Gain-of-function mutations in αIIbβ3 downregulate RhoA activity, relieving its inhibitory effect on PPF [proplatelet formation]" (PMID 41503871). Because "downregulation of active RhoA is a prerequisite for microtubule polymerisation during PPF," the normal timing control is lost.
5. Loss of RhoA/ROCK restraint **leads to** disordered cytoskeletal remodeling — "excessive actin polymerisation with impaired depolymerization and aberrant microtubule reorganisation" — and **causes** megakaryocytes to form **precocious / abnormal proplatelets** with "enlarged tips and reduced branches" (PMID 41503871; aberrant proplatelet formation first shown for D723H, PMID 18065693).
6. Abnormal proplatelet formation **produces** **fewer, larger, size-variable platelets** → **macrothrombocytopenia** (PMID 18065693; 41503871). *(Convergent branch: non-activating variants reach the same endpoint — Wu 2026: "both gain-of-function mutations and non-activating mutations induce macrothrombocytopenia through suppression" of the RhoA/cytoskeletal axis; "Downregulation of RhoA activity represents the common core mechanism.")*
7. In parallel, "Persistent activation of αIIbβ3 likely triggers enhanced internalisation and lysosomal degradation" of the receptor (PMID 41503871; internalization shown for the β-tail deletion), **reducing surface αIIbβ3** (to ~3–77% of normal across variants) and **impairing agonist-induced aggregation and spreading** → the **Glanzmann-like platelet dysfunction** and **mucocutaneous bleeding** (PMID 41503871).
8. Reduced platelet number + impaired platelet function **result in** the clinical phenotype: **mild mucocutaneous bleeding, epistaxis, easy bruising, menorrhagia, prolonged bleeding** (PMID 18065693; 41503871).

**Upstream vs downstream.** Upstream = the *ITGB3* variant and the conformational/salt-bridge disruption → constitutive activation / signaling. Downstream = RhoA downregulation → cytoskeletal/microtubule dysregulation → defective proplatelet formation (→ macrothrombocytopenia) and receptor internalization (→ reduced surface αIIbβ3 → platelet dysfunction).

**Molecular pathways / cellular processes.** Integrin αIIbβ3 outside-in signaling; FAK phosphorylation; **RhoA/ROCK signaling** (GO:0007266, Rho protein signal transduction); actin and microtubule cytoskeletal remodeling; **proplatelet formation** (GO:0030220, platelet formation); **platelet aggregation** (GO:0070527). A recent study links αIIbβ3 deficiency in megakaryocytes to **serine metabolic dysregulation** affecting platelet formation (Ramaekers et al. 2026, Blood, PMID 42213640) — relevant to αIIbβ3 biology in thrombopoiesis.

**Protein dysfunction.** Altered β3 conformation → constitutive high/intermediate-affinity αIIbβ3; for salt-bridge variants a specific loss of the inner-membrane-clasp interaction; enhanced receptor internalization/degradation reduces surface density (PMID 41503871).

**Immune involvement / tissue damage / metabolic / epigenetic.** No autoimmune or inflammatory mechanism; tissue "damage" is limited to bleeding from impaired hemostasis. A megakaryocyte serine-metabolism link is emerging (PMID 42213640). No disease-specific epigenetic mechanism retrieved.

**Molecular profiling / advanced technologies.** Mechanistic evidence comes largely from **transfected CHO/293T cells**, **CD34+-derived megakaryocytes / proplatelet assays**, and **knock-in mouse models** (Arg995Trp αIIb KI; R760C β3 KI, PMID 40766875). No single-cell/spatial-omics datasets specific to BDPLT24 were retrieved.

**Suggested ontology terms:** processes — **GO:0007229** (integrin-mediated signaling pathway), **GO:0007266** (Rho protein signal transduction), **GO:0070527** (platelet aggregation), **GO:0030220** (platelet formation); cell types — **CL:0000556** (megakaryocyte), **CL:0000233** (platelet).

---

## 7. Anatomical Structures Affected

- **Body system:** Hematologic / hemostatic system (circulating blood and bone marrow).
- **Primary cells affected:** **Megakaryocytes** (**CL:0000556**) — the site of the proplatelet-formation defect — and **platelets/thrombocytes** (**CL:0000233**), which are reduced in number, enlarged, and functionally impaired.
- **Tissue/organ level:** **Bone marrow** (**UBERON:0002371**), where megakaryocytes reside and release proplatelets; **blood** (**UBERON:0000178**), where the abnormal platelet population circulates. No solid-organ pathology; "secondary" involvement is bleeding into skin/mucosa (epistaxis, gingival, menstrual) rather than organ injury.
- **Subcellular level:** Plasma membrane (αIIbβ3 receptor and the inner-membrane-clasp salt bridge); **actin cytoskeleton and microtubules** (proplatelet remodeling); endolysosomal compartment (receptor internalization/degradation). *(Specific GO cellular-component CURIEs not individually looked up this session beyond the above.)*
- **Localization / lateralization:** Systemic (blood-borne); not a localized or lateralized process.

---

## 8. Temporal Development

- **Onset:** **Congenital** — macrothrombocytopenia is present from birth and is often an incidental finding; bleeding symptoms, when present, typically appear in childhood (PMID 18065693; 41503871).
- **Onset pattern:** Chronic/constitutional (a production defect), **insidious** rather than acute.
- **Progression / course:** **Stable, non-progressive, lifelong.** Platelet counts and morphology remain largely constant; bleeding is **episodic/provoked** by hemostatic challenge. No disease "staging" applies (not a neoplastic or degenerative disorder).
- **Remission:** Not applicable — constitutional and permanent; no spontaneous or treatment-induced remission of the underlying trait (treatment is symptomatic/peri-procedural).
- **Critical periods:** Windows of clinical vulnerability are **surgery, dental extractions, trauma, menstruation and childbirth**, when prophylaxis is most relevant.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (single heterozygous *ITGB3* allele sufficient). "This gain-of-function mutation exerts a dominant effect," contrasted with classical GT which "is inherited in an autosomal recessive manner" (Wu 2026, PMID 41503871). Exceptions: a homozygous C560R case and compound-heterozygous "variant GT" presentations (PMID 25806962; 29439184; 36884296).
- **Penetrance / expressivity:** **Variable expressivity** — the hematologic trait (large platelets, mild thrombocytopenia) is highly penetrant within families, but **bleeding severity varies widely**, from asymptomatic (e.g., Leu705Arg carriers) to mild mucocutaneous bleeding; severe bleeding is unusual (PMID 41503871). Dominant segregation was documented across a 3-generation/5-affected pedigree (D723H; PMID 18065693) and a 4-generation/6-affected family (L718P/Kobayashi; cited in PMID 41503871).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity:** Not specifically documented; de novo occurrence is plausible but not quantified. Consanguinity is relevant only for the rare homozygous (C560R) presentation. *(Not confirmed in retrieved sources.)*
- **Carrier frequency:** Not applicable in the classic recessive sense (dominant disorder); population carrier data not retrieved.
- **Epidemiology — prevalence/incidence:** **Not established.** BDPLT24 is **ultra-rare**, described in scattered families worldwide (Japanese, Italian, Spanish, Portuguese, and other pedigrees across the cited reports). No prevalence/incidence figure per 100,000 was retrievable (no Orphanet point-prevalence for the ITGB3-specific entity obtained).
- **Population demographics / geography:** Reported across multiple ethnicities; no clear ethnic predominance. Specific variants recur in specific families/populations (e.g., the β-tail deletion in Italian and Japanese pedigrees; PMID 25806962). *(No systematic geographic distribution data retrieved.)*
- **Sex ratio:** Autosomal → expected **~1:1**; women are **more often clinically symptomatic** because of menorrhagia and peripartum bleeding. *(No formal sex-ratio study retrieved.)*
- **Age distribution:** All ages (congenital trait); detected at any age, often incidentally on blood count.

---

## 10. Diagnostics

**Clinical/laboratory tests (from Wu 2026, PMID 41503871, unless noted):**
- **CBC with platelet indices + blood smear:** low platelet count with **increased MPV** and **anisocytosis** / giant platelets (MedGen C5543280).
- **Flow cytometry:** reduced **surface αIIbβ3 (GPIIb-IIIa)** expression; **resting and PMA/agonist-stimulated PAC-1 binding** and **fibrinogen binding**; **activation index** (resting PAC-1 vs stimulated); **LIBS-epitope** staining to detect constitutive activation.
- **Light-transmission platelet aggregometry (LTA):** impaired/reduced aggregation to **ADP (CHEBI:16761)**, **collagen**, **epinephrine/adrenaline (CHEBI:33568)**, arachidonic acid; **ristocetin-induced agglutination typically normal** (distinguishes from Bernard-Soulier). *(Caveat: LTA reliability is reduced in thrombocytopenic samples — PMID 40550479.)*
- **PFA-100 closure time:** can be prolonged (PMID 41503871).
- **Clot retraction, platelet spreading on fibrinogen, Western blot for β3, FAK-phosphorylation assays, electron microscopy (α-granule morphology), and CD34+-derived megakaryocyte proplatelet analysis** are used in specialized/research settings.
- **Quantitative immunofluorescence microscopy** on blood smears is an emerging diagnostic approach for hereditary thrombopathies including GT (PMID 40565512).

**Genetic testing (recommended, definitive):**
- **Next-generation sequencing gene panels** for inherited platelet disorders / thrombocytopenia (including *ITGB3*, *ITGA2B*) — the mainstay; high-throughput panels have been developed specifically for congenital thrombocytopenia/platelet disorders (PMID 39231703; panel utility in children, PMID 40941697; 5-year virtual-panel WES experience, PMID 42011486).
- **Single-gene *ITGB3* sequencing** (full coding region) and **deletion/duplication analysis** are listed as available tests (GTR links in MedGen C5543280).
- **WES/WGS** useful when panels are negative; splice/intronic variants (e.g., Komeno 2023, PMID 37515626) may require careful interpretation.
- Karyotype/FISH/CMA/mtDNA/repeat-expansion testing are **not applicable** (no chromosomal, mitochondrial, or repeat mechanism).

**Clinical criteria / differential diagnosis.** No formal consensus diagnostic criteria exist. Key differentials to exclude: **classic (recessive) Glanzmann thrombasthenia** (normal platelet count and size; distinguished by inheritance and by the *absence* of constitutive activation), **Bernard-Soulier syndrome** (GPIb/IX, abnormal ristocetin), **MYH9-related disorders** (Döhle-like inclusions, PMID 41938364), **TUBB1-related macrothrombocytopenia**, **gray platelet syndrome**, and **immune thrombocytopenia (ITP)** — the latter frequently misdiagnosed in inherited platelet disorders (molecular overlap, PMID 42973712; role of genetic sequencing in chronic ITP workup, PMID 39808791). "Variant GT" phenotypes arise with compound/biallelic *ITGB3* states (PMID 36884296; 40994361).

**Omics-based diagnostics.** RNA-seq helps resolve splice variants; proteomic/membrane-glycoprotein analysis supports classification. No validated metabolomic/epigenomic/liquid-biopsy diagnostic exists for BDPLT24.

**Screening.** **Cascade family testing** of first-degree relatives once a variant is identified is the principal screening strategy (dominant inheritance). Not part of newborn screening programs.

---

## 11. Outcome / Prognosis

- **Survival / mortality:** **Normal life expectancy** is expected; BDPLT24 is not associated with reduced survival. No disease-specific mortality figures were retrieved (and none are expected, given the generally mild phenotype). The principal risk is **bleeding during surgery, trauma, or childbirth**, which is manageable.
- **Morbidity / function:** Generally low. Morbidity relates to **menorrhagia** (possible iron-deficiency anemia), peri-procedural/peripartum bleeding, and avoidance of antiplatelet drugs. QoL instruments (EQ-5D/SF-36/PROMIS) have not been applied specifically to this disorder (not retrieved).
- **Disease course / complications:** Stable lifelong; complications are bleeding-related rather than organ failure. Chronic menorrhagia → anemia is the most common ongoing issue in affected women.
- **Recovery potential:** The trait does not resolve; bleeding events respond well to standard hemostatic management.
- **Prognostic factors:** Bleeding risk correlates with **genotype/zygosity** (biallelic/compound-heterozygous "variant GT" presentations bleed more; PMID 29439184; 36884296) and with **hemostatic challenges**. No validated prognostic biomarker beyond platelet count/function. *(Formal prognostic models not available.)*

---

## 12. Treatment

There is **no curative or disease-modifying therapy**; management is symptomatic and peri-procedural (general inherited-platelet-disorder principles; Wu 2026 PMID 41503871 discusses mechanism-based prospects).

- **Antifibrinolytics:** **Tranexamic acid** (**CHEBI:48669**; **NCIT:C47765**) for mucosal bleeding, dental procedures, and menorrhagia — first-line supportive agent. *(Standard for platelet-function disorders; specific BDPLT24 trial data not retrieved.)*
- **Platelet transfusion** (**NCIT:C15366**): for severe bleeding or major surgery (as in GT). HLA-matched/leukoreduced products preferred to limit alloimmunization.
- **Recombinant activated factor VII (rFVIIa / eptacog alfa)** (**NCIT:C81125**): a recognized hemostatic agent in Glanzmann-type platelet disorders, used for bleeding/surgery when transfusion is to be avoided or in refractory cases. *(Extrapolated from GT management; BDPLT24-specific efficacy data not retrieved.)*
- **Thrombopoietin-receptor agonists (TPO-RAs), e.g. eltrombopag** (**NCIT:C71634**): **Eltrombopag has been reported to raise platelet counts peri-operatively in inherited thrombocytopenia**, "expanding the role of thrombopoietin-receptor agonists" in surgical settings (Oliveira et al. 2026, PMID 42620598). Useful to boost counts before procedures in selected inherited thrombocytopenias.
- **Menorrhagia management:** hormonal therapy (combined oral contraceptives, levonorgestrel IUD) plus tranexamic acid; iron supplementation for anemia. *(General gynecologic-hematology practice; see narrative review of bleeding in women, PMID 41701891.)*
- **Local/supportive measures:** nasal packing/cautery for epistaxis, local hemostatics, meticulous surgical/dental hemostasis; **avoid aspirin/NSAIDs and other antiplatelet agents.**

**Advanced / experimental / mechanism-based.** No gene, cell, or RNA therapy exists for BDPLT24. The 2026 review proposes that "targeted modulation of the RhoA/ROCK pathway may represent a therapeutic strategy," while noting in-vivo validation in mutant mice is still required (PMID 41503871) — **preclinical/hypothetical**, no NCT trials retrieved.

**Pharmacogenomics.** None specific to BDPLT24 retrieved.

**Treatment strategy.** Individualized, bleeding-phenotype- and procedure-driven (antifibrinolytics → TPO-RA pre-procedure for count elevation → platelet transfusion/rFVIIa for major bleeding). No formal published algorithm specific to BDPLT24.

*Suggested NCIT terms:* **NCIT:C47765** (Tranexamic Acid), **NCIT:C15366** (Platelet Transfusion), **NCIT:C81125** (Eptacog Alfa), **NCIT:C71634** (Eltrombopag).

---

## 13. Prevention

The disorder cannot be prevented (constitutional genetic trait); "prevention" means preventing **bleeding events** and informed reproductive choice.

- **Primary prevention (of bleeding):** avoid antiplatelet/anticoagulant drugs; prophylactic **tranexamic acid** and/or platelet-count optimization (TPO-RA, PMID 42620598) before surgery/dental work/delivery; good dental hygiene; trauma precautions.
- **Secondary prevention / early detection:** **cascade genetic testing** of relatives after a family variant is identified, so at-risk individuals are counseled before hemostatic challenges.
- **Tertiary prevention:** treat menorrhagia to prevent iron-deficiency anemia; peri-procedural hemostatic planning to prevent major hemorrhage.
- **Genetic counseling:** autosomal dominant → **50% transmission risk** to offspring; counseling on variable expressivity (large platelets highly penetrant, bleeding variable). Prenatal/preimplantation genetic testing is theoretically possible once the familial variant is known; given the generally mild phenotype, uptake is expected to be limited. *(No BDPLT24-specific counseling guideline retrieved.)*
- **Immunization / public-health / environmental interventions:** not applicable.
- **Caution:** affected individuals should inform surgeons/dentists/obstetricians and carry documentation of the platelet disorder.

---

## 14. Other Species / Natural Disease

- **Human gene:** *ITGB3*, HGNC:6156, NCBI Gene 3690; species *Homo sapiens* (**NCBITaxon:9606**). *(NCBITaxon label not separately looked up this session — ID widely standard; treat as provisional.)*
- **Orthologs / model organisms:** *ITGB3* is conserved in mouse (*Itgb3*) and other mammals; murine knock-in models exist (see §15). Specific NCBI Gene IDs for orthologs were not looked up this session (not stated to avoid guessing).
- **Natural disease in other species — Glanzmann thrombasthenia analogs:** Naturally occurring αIIbβ3 disorders occur in animals, though via the partner gene *ITGA2B* rather than *ITGB3* in the retrieved examples: a **novel *ITGA2B* frameshift causing Glanzmann thrombasthenia in a cat** (Rivas et al. 2024, *J Vet Intern Med*, PMID 38426552). Classic GT is also well documented in dogs and horses in the veterinary literature (OMIA). *(A naturally occurring ITGB3-specific macrothrombocytopenia analog to BDPLT24 in animals was not retrieved.)*
- **Comparative biology / zoonosis:** The αIIbβ3 fibrinogen-receptor mechanism is evolutionarily conserved, making animal GT a comparative model for human disease. Not transmissible; no zoonotic relevance.

*(OMIA-specific accession numbers for ITGB3 animal disease were not retrieved in this session.)*

---

## 15. Model Organisms

- **Mouse knock-in models:**
  - **β3 R760C knock-in mouse** (heterozygous and homozygous): recapitulates **reduced platelet counts**, impaired αIIbβ3 and GPVI responses, and impaired **RhoA activation** — establishing that a **non-activating** *ITGB3* variant causes macrothrombocytopenia (Nakata et al. 2025, PMID 40766875). This is the most directly relevant *ITGB3*-specific BDPLT24 model retrieved.
  - **αIIb R995W knock-in mouse** (the *ITGA2B* counterpart): shows reduced proplatelet tips and larger platelets while "Megakaryocyte development… remains unaffected" (cited in Wu 2026, PMID 41503871) — models the shared salt-bridge mechanism.
- **Cellular / in vitro systems:**
  - **Transfected CHO and 293T cells** expressing mutant αIIbβ3 — used to demonstrate constitutive activation (spontaneous PAC-1 binding), FAK phosphorylation, LIBS exposure, accelerated spreading, and reduced surface expression (Ghevaert 2008 PMID 18065693; Kashiwagi 2013 PMID 24498605; Miyashita 2018 PMID 29380037; Koukouritaki 2023 PMID 36884296).
  - **CD34+-derived / fetal-liver megakaryocytes and proplatelet-formation assays** — used to show abnormal/precocious proplatelets with enlarged tips and reduced branching (PMID 18065693; 41503871). A CRISPR homology-directed-repair approach in CD34+-derived megakaryocytes has been developed to functionally classify platelet-gene variants (PMID 41349512).
  - **αIIbβ3-deficient megakaryocyte models** linking the receptor to serine metabolism and platelet formation (Ramaekers et al. 2026, PMID 42213640).
- **Model types available:** knock-in (point mutation) mice; transfected mammalian cell lines; patient-derived and iPSC/CD34+-derived megakaryocyte cultures.
- **Phenotype recapitulation:** The R760C knock-in mouse reproduces macrothrombocytopenia, receptor dysfunction, and the RhoA defect — a strong mechanistic match (PMID 40766875). Cell models faithfully reproduce the **activation/signaling** phenotype but only partially the **in-vivo thrombopoiesis** phenotype.
- **Limitations:** Transfected cell lines cannot model proplatelet biology; mouse platelet physiology differs from human (size, count); human bleeding severity (mild, variable) is not fully captured.
- **Resources:** MGI (*Itgb3*), IMPC/KOMP for engineered alleles. *(Specific accession IDs not retrieved this session.)*

*Suggested cell-type terms:* **CL:0000556** (megakaryocyte), **CL:0000233** (platelet).

---

## Evidence source-type summary

- **Human clinical/genetic (pedigrees, patient platelets):** PMID 18065693 (D723H), 29380037 (T720del), 33276370 (10 families; R760C etc.), 29439184 (N331S + R760W, variant GT), 25806962 (C560R, β-tail deletion), 36884296 (F153S), 37515626 (splice), 40994361 (additive ITGB3 variants), 21454453 & 22102273 (ITGA2B comparator / review).
- **Model organism (mouse KI):** PMID 40766875 (β3 R760C).
- **In vitro (CHO/293T, megakaryocyte cultures):** PMID 18065693, 24498605, 29380037, 36884296, 42213640, 41349512.
- **Review / synthesis:** PMID 41503871 (Wu et al. 2026, *J Cell Mol Med*, DOI 10.1111/jcmm.70988) — primary structured source for the variant table and RhoA/cytoskeletal mechanism; PMID 22102273 (Nurden 2011 review).
- **Disease-level aggregated resources:** NCBI MedGen C5543280 (definition, synonym, identifiers, HPO features); EBI OLS4 for ontology CURIEs and Orphanet/ORDO concepts.

## Confirmed ontology term CURIEs used (looked up this session)

MONDO:0030996 · HGNC:6156 (ITGB3) · HP:0040185, HP:0001873, HP:0011877, HP:0032438, HP:0030402, HP:0000421, HP:0000132, HP:0000978, HP:0003010, HP:0004846, HP:0000225 · GO:0007229, GO:0007266, GO:0070527, GO:0030220 · CL:0000556, CL:0000233 · UBERON:0002371, UBERON:0000178 · CHEBI:16761 (ADP), CHEBI:33568 (adrenaline), CHEBI:48669 (tranexamic acid) · NCIT:C15366, NCIT:C81125, NCIT:C47765, NCIT:C71634 · ORPHA:140957, ORPHA:849.

## Key gaps / not retrieved in this session
- OMIM 619271 primary text and its exact defining variant/family (site blocked); ClinVar per-variant ACMG classifications and rsIDs (pages blocked).
- gnomAD/population allele frequencies for the *ITGB3* variants.
- A confirmed Orphanet code and ICD-10/ICD-11/MeSH codes specific to BDPLT24.
- Quantitative prevalence/incidence, formal sex ratio, and validated QoL data.
- NCBITaxon label verification and OMIA accession numbers for animal orthologs.

**Sources (URLs):**
- MedGen BDPLT24: https://www.ncbi.nlm.nih.gov/medgen/C5543280
- Wu et al. 2026 review (PMC12780958): https://pmc.ncbi.nlm.nih.gov/articles/PMC12780958/
- Ghevaert 2008 (PMID 18065693): https://europepmc.org/abstract/MED/18065693
- Kunishima 2011 (PMID 21454453): https://europepmc.org/abstract/MED/21454453
- Nurden 2011 review (PMID 22102273): https://europepmc.org/abstract/MED/22102273
- Kashiwagi 2013 (PMID 24498605, PMC3865572): https://pmc.ncbi.nlm.nih.gov/articles/PMC3865572/
- Bury 2018 (PMID 29439184, PMC6058799): https://pmc.ncbi.nlm.nih.gov/articles/PMC6058799/
- Miyashita 2018 (PMID 29380037): https://europepmc.org/abstract/MED/29380037
- Morais 2020 (PMID 33276370, PMC7717987): https://pmc.ncbi.nlm.nih.gov/articles/PMC7717987/
- Koukouritaki 2023 (PMID 36884296, PMC10338211): https://pmc.ncbi.nlm.nih.gov/articles/PMC10338211/
- Nakata 2025 (PMID 40766875, PMC12320448): https://pmc.ncbi.nlm.nih.gov/articles/PMC12320448/
- Hauschner 2015 (PMID 25806962): https://europepmc.org/abstract/MED/25806962
- Komeno 2023 (PMID 37515626): https://europepmc.org/abstract/MED/37515626
- Oliveira 2026 eltrombopag (PMID 42620598): https://europepmc.org/abstract/MED/42620598
- Ramaekers 2026 (PMID 42213640): https://europepmc.org/abstract/MED/42213640
- Rivas 2024 feline GT (PMID 38426552): https://europepmc.org/abstract/MED/38426552
- Orphanet via OLS4: https://www.ebi.ac.uk/ols4/ontologies/ordo

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 34 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:18065693` *(abstract only)*: "enlarged tips and reduced branches"
  - Text part not found as substring: 'enlarged tips and reduced branches' (note: only abstract available for PMID:18065693, full text may contain this excerpt)
- `PMID:41503871`: "Megakaryocyte development… remains unaffected"
  - Text part not found as substring: 'Megakaryocyte development… remains unaffected'

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 5 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030996` (5 mentions) - the report calls it "is caused by variants in **_ITGB3", "label: *bleeding disorder, platelet-type, 24"; MONDO calls it **bleeding disorder, platelet-type, 24**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0030996` - called "is caused by variants in **_ITGB3", "label: *bleeding disorder, platelet-type, 24"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619271` (2 mentions)
- `ORPHA:140957` (2 mentions)
- `ORPHA:849` (2 mentions)