---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T17:57:09.389219'
end_time: '2026-12-01T18:07:32.074936'
duration_seconds: 622.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ataxia With Oculomotor Apraxia Type 3
  mondo_id: MONDO:0014084
  category: Mendelian
  causal_genes: PIK3R5
  omim_id: OMIM:615217
  synonyms: ataxia-oculomotor apraxia 3; ataxia-oculomotor apraxia type 3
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
  web_search_requests: 25
  num_turns: 38
  total_cost_usd: 2.25153526
  session_id: 8c6ea9cb-d2dc-42e7-aafa-3df909741dc3
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 91
  assistant_text_blocks: 1
citation_count: 17
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 15
  on_topic: 10
  validator_version: 0.8.0
term_validation:
  total_terms: 60
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 5
  confabulation_rate: 0.0
  labels_checked: 23
  labels_matching: 13
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: MONDO:0014084
    reported_labels:
    - MONDO
    ontology_label: ataxia with oculomotor apraxia type 3
  - term_id: DOID:0060557
    reported_labels:
    - Disease Ontology
    ontology_label: ataxia-oculomotor apraxia 3
  - term_id: HP:0001251
    reported_labels:
    - Ataxia (gait instability, frequent falls)
    ontology_label: Ataxia
  - term_id: HP:0000007
    reported_labels:
    - Autosomal recessive inheritance
    - GenCC; HPO
    ontology_label: Autosomal recessive inheritance
  labels_variant: 6
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ataxia With Oculomotor Apraxia Type 3
- **MONDO ID:** MONDO:0014084 (if available)
- **Causal gene(s):** PIK3R5
- **OMIM:** OMIM:615217
- **Synonyms:** ataxia-oculomotor apraxia 3; ataxia-oculomotor apraxia type 3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ataxia With Oculomotor Apraxia Type 3** covering all of the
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

# Ataxia with Oculomotor Apraxia Type 3 (AOA3; MONDO:0014084): Disease Characteristics Report

**Scope.** This report covers the disease with **MONDO:0014084 / OMIM:615217**, whose proposed causal gene is ***PIK3R5*** (phosphoinositide-3-kinase regulatory subunit 5, also called p101; HGNC:30035; gene MIM 611317). It does not cover the other AOA subtypes, which are caused by *APTX* (AOA1), *SETX* (AOA2), *PNKP* (AOA4) and *XRCC1* (AOA5).

**The main caveat applies to every section.** The whole evidence base is one consanguineous Saudi family with four affected siblings, described in a single paper (Al Tassan et al., 2012, PMID 22065524). The gene–disease link has not been replicated.
- In April 2025, ClinGen's Cerebellar Ataxia expert panel classed the *PIK3R5*–AOA3 link as **"Disputed Evidence"** ([GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_30035-MONDO_0014084-HP_0000007-GENCC_100005)).
- A 2026 review by movement-disorder specialists dropped AOA3 from its gene-based classification of these ataxias (Novis et al., PMID 42827272).

Most knowledge-base fields below are therefore either single-family data or "not available". Where something is my own inference rather than a retrieved fact, it is labelled as such.

**Sources and limits.** PubMed and OMIM pages blocked automated access. Abstracts were read through Europe PMC, and data came from NCBI dbSNP/MedGen, UniProt, MGI, GenCC, the HPO API, Human Protein Atlas and EBI OLS. Abstract quotes are limited to short verbatim excerpts.

---

## 1. Disease Information

**Overview.** MedGen, drawing on OMIM, defines AOA3 as "an autosomal recessive progressive neurologic disorder with onset in the second decade of life" ([MedGen 767604](https://www.ncbi.nlm.nih.gov/medgen/767604)). The phenotype is close to AOA2:
- cerebellar ataxia;
- oculomotor apraxia with slow saccades;
- dysarthria;
- distal sensory-predominant axonal neuropathy with areflexia;
- distal muscle wasting;
- cerebellar atrophy on MRI;
- persistently raised serum alpha-fetoprotein (AFP), without low albumin.

These features come from the Arizona Hereditary Ocular Diseases summary ([disorders.eyes.arizona.edu/node/3312](https://disorders.eyes.arizona.edu/node/3312)).

The defining paper, Al Tassan et al., *Hum Mutat* 2012;33(2):351–354 (PMID **22065524**; DOI 10.1002/humu.21650), says:
> "We report on a consanguineous family with autosomal recessive inheritance and clinical characteristics of AOA2, and no mutations in the SETX gene."

### Identifiers

| Resource | Identifier | Source / note |
|---|---|---|
| MONDO | MONDO:0014084 | MedGen; HPO API |
| OMIM (phenotype) | 615217 | MedGen |
| OMIM (gene) | 611317 (*PIK3R5*) | MedGen; UniProt |
| MedGen / UMLS | UID 767604; CUI C3554690 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/767604) |
| Disease Ontology | DOID:0060557 | [MGI disease page](https://www.informatics.jax.org/disease/615217) |
| NCIt | NCIT:C173403 "Ataxia-Oculomotor Apraxia Type 3" | EBI OLS4 |
| Orphanet | **No AOA3-specific ORPHA code found.** Orphanet links *PIK3R5* to ORPHA:64753, "Spinocerebellar ataxia with axonal neuropathy type 2" (the AOA2/SCAN2 entity, MONDO:0018996), rated "Supportive" (evaluated 2021-09-14) | [GenCC gene page](https://thegencc.org/genes/HGNC:30035); UniProt Q8WYR1 cross-reference |
| MeSH | No AOA3-specific descriptor or supplementary concept found. The index paper is indexed under *Cerebellar Ataxia*, *Apraxias*, *Mutation, Missense* and *Class Ib Phosphatidylinositol 3-Kinase* | Europe PMC record for PMID 22065524 |
| ICD-10 | No disease-specific code. Suggested parent: **G11.1 Early-onset cerebellar ataxia** (onset usually before age 20). This mapping is my inference | [gesund.bund.de G11.1](https://gesund.bund.de/en/icd-code-search/g11-1) |
| ICD-11 | No disease-specific code. Suggested: **8A03.1Y Other specified hereditary ataxia**, under 8A03.1 Hereditary ataxia, which lists "autosomal recessive ataxia" as a synonym. This mapping is also my inference | [findacode 8A03.1](https://www.findacode.com/icd-11/code-442347652.html) |

**Synonyms:** ataxia-oculomotor apraxia 3; ataxia-oculomotor apraxia type 3; ataxia with oculomotor apraxia type 3; AOA3; AOA-3 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/767604); [LOVD disease #00853](https://databases.lovd.nl/shared/diseases/00853)).

**Data provenance.** All clinical data come from individual-patient description of one family of four siblings (PMID 22065524). Database entries in OMIM, HPO, MedGen, UniProt and Orphanet are summaries of that single paper. No EHR, registry or cohort data exist.

**Curation status**

| Curator | Classification | Date |
|---|---|---|
| ClinGen (Cerebellar Ataxia GCEP) | **Disputed Evidence** | evaluated 2025-04-09 |
| PanelApp Australia | **Limited** | evaluated 2025-01-17 |
| Orphanet | **Supportive** (mapped to the SCAN2 entity) | 2021-09-14 |
| Genomics England PanelApp | Red (low evidence), "disputed" tag | — |

Sources: [GenCC](https://thegencc.org/genes/HGNC:30035); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/20/gene/PIK3R5/).

ClinGen's summary concludes that "no valid evidence remains to support the claim. More evidence is needed to either support or entirely refute" it.

---

## 2. Etiology

### Disease causal factors
- **Proposed cause (genetic, disputed).** A homozygous germline missense variant in *PIK3R5*: NM_014308.4:c.1885C>T, p.(Pro629Ser), dbSNP **rs61761068** (PMID 22065524; [dbSNP](https://www.ncbi.nlm.nih.gov/snp/rs61761068)).
  > "We mapped the AOA locus in this family to chromosome 17p12-p13."
  > "Sequencing of all genes in the refined region identified a homozygous missense mutation in PIK3R5 that was absent in 477 normal controls." (PMID 22065524)
- **Evidence against causality** (ClinGen via [GenCC](https://thegencc.org/submissions/GENCC_000102-HGNC_30035-MONDO_0014084-HP_0000007-GENCC_100005)):
  - The variant "has a total minor allele frequency of 0.001525 in the general population."
  - It is common in African/African-American alleles: gnomAD v4.1 Grpmax filtering allele frequency 0.02622, with **30 homozygotes**.
  - "no publications in scientific literature can be found indicating protein function studies or non-human models."
- **Interpretation (inference).** A variant seen homozygous in about 30 people in gnomAD, who are presumably unaffected, is hard to reconcile with a fully penetrant recessive ataxia. The family's disease may instead be due to an unidentified variant elsewhere in the linked 17p12–p13 interval, or outside it. This is unproven.
- **Environmental, infectious or toxic causes:** none reported.

### Risk factors
- **Genetic:** homozygosity for rs61761068 under the original hypothesis; parental consanguinity, which raises autozygosity (PMID 22065524). There are no GWAS, susceptibility-locus or modifier-gene data.
- **Environmental:** none reported. There are no data on sex, lifestyle or occupational factors.

### Protective factors
None reported, genetic or environmental. Not applicable on current evidence.

### Gene–environment interactions
None reported. No CTD or other G×E data were found for *PIK3R5* in the context of ataxia.

---

## 3. Phenotypes

All phenotype frequencies come from the HPO annotation of OMIM:615217, which is derived entirely from PMID 22065524 (n = 4 siblings) ([HPO API](https://ontology.jax.org/api/network/annotation/OMIM:615217)). Clinical descriptions come from the [Arizona HOD summary](https://disorders.eyes.arizona.edu/node/3312).

| Phenotype | HPO ID | Type | Frequency | Onset / course / severity notes |
|---|---|---|---|---|
| Ataxia (gait instability, frequent falls) | HP:0001251 | Sign/symptom | 4/4 | Gait instability starts in the 2nd decade; progressive |
| Frequent falls | HP:0002359 | Symptom | 4/4 | Early feature |
| Dysmetria (limb and axial) | HP:0001310 | Sign | 4/4 | — |
| Dysarthria | HP:0001260 | Sign | 4/4 | Appears together with the eye-movement signs |
| Slow saccadic eye movements | HP:0000514 | Sign | 4/4 | With head–eye lag; smooth pursuit normal |
| Oculomotor apraxia | HP:0000657 | Sign | 3/4 | Not universal even in this family |
| Nystagmus | HP:0000639 | Sign | 3/4 | — |
| Distal sensory impairment | HP:0002936 | Sign | 4/4 | Lower limbs first, with absent sensory nerve action potentials; upper limbs later and milder |
| Peripheral axonal neuropathy | HP:0003477 | Sign (electrophysiological) | 3/4 | — |
| Areflexia | HP:0001284 | Sign | 3/4 | — |
| Hyporeflexia | HP:0001265 | Sign | 1/4 | — |
| Distal amyotrophy | HP:0003693 | Physical manifestation | 4/4 | Progressive |
| Muscle weakness | HP:0001324 | Sign | 3/4 | Distal |
| Cerebellar atrophy (folia and vermis) | HP:0001272 | Imaging | 3/3 imaged | Brain and spinal MRI |
| Elevated circulating alpha-fetoprotein | HP:0006254 | Laboratory | 4/4 | Persistently raised |
| Hypoalbuminemia | — | Laboratory (absent) | 0 reported | Explicitly absent; this helps separate AOA3 from AOA1 |
| Juvenile onset / Early young adult onset | HP:0003621 / HP:0025708 | Onset | 2/4 each | — |
| Progressive course | HP:0003676 | Course | — | — |
| Autosomal recessive inheritance | HP:0000007 | Inheritance | — | — |

The Arizona summary describes loss of independent mobility by the third decade. A secondary summary returned by web search said the proband's symptoms began at about age 14 and he used a wheelchair by 23. I could not verify these numbers against the primary text.

**Additional term suggested from the clinical description (not annotated in HPO for this disease):**
- *Cerebellar vermis atrophy*. The description mentions the vermis, but the HPO ID was not retrieved in this session.

**Behavioural or cognitive changes:** none reported.

**Quality of life:** no EQ-5D, SF-36 or other QoL data exist. By inference from the reported course:
- the largest functional impacts are on mobility (loss of independent walking by the third decade);
- communication is affected (dysarthria);
- visual tasks such as reading and gaze shifts are affected (slow saccades, oculomotor apraxia);
- hand function is affected later, through sensory loss and distal weakness.

---

## 4. Genetic / Molecular Information

### Causal gene (proposed, disputed)

| Field | Value | Source |
|---|---|---|
| Symbol / name | *PIK3R5*, phosphoinositide-3-kinase regulatory subunit 5 (p101, FOAP-2, p101-PI3K) | [UniProt Q8WYR1](https://rest.uniprot.org/uniprotkb/Q8WYR1.txt) |
| HGNC | HGNC:30035 | UniProt; GenCC |
| NCBI Gene | 23533 | MedGen |
| Ensembl | ENSG00000141506; MANE Select ENST00000447110.6 / NM_001142633.3 (NP_001136105.1) | UniProt |
| Location | 17p13.1; GRCh38 chr17:8,878,911–8,965,726 (minus strand) | [MGI](https://www.informatics.jax.org/marker/MGI:2443588); MedGen |
| Protein | 880 aa, 97.3 kDa | UniProt |
| Domains and regions | Heterodimerization region with p110γ, aa 25–101; Gβγ-interaction region, aa 653–753; disordered regions 315–339, 389–416, 454–510 and 565–601; InterPro IPR019522; Pfam PF10486 (PI3K_1B_p101) | UniProt |

### Pathogenic variant

| Field | Value |
|---|---|
| HGNC gene | *PIK3R5* (HGNC:30035) |
| Variant | NM_014308.4:c.1885C>T, p.(Pro629Ser). Also described as NM_001142633:c.1885C>T in LOVD ([LOVD](https://databases.lovd.nl/shared/variants/0000305657)). Another isoform: p.Pro243Ser |
| Genomic position | GRCh38 chr17:8887116 G>A; GRCh37 chr17:8790433 G>A |
| dbSNP / UniProt | rs61761068; UniProt VAR_067052, still annotated "in AOA3" |
| Type | Missense. Position 629 lies just N-terminal to the Gβγ-interaction region (653–753). The functional effect has not been tested |
| Origin | Germline, homozygous, in a consanguineous family |
| ClinVar | RCV000041972.5: **Uncertain significance** (AOA3). RCV001777146.2: **Benign/Likely benign** (not specified) ([dbSNP](https://www.ncbi.nlm.nih.gov/snp/rs61761068)) |
| ACMG (inference) | Population data would support benign criteria: BS1 (frequency too high for the disorder) and BS2 (homozygotes in gnomAD). Aggregators report a "Benign" verdict, but the aggregator page could not be fetched to confirm |
| Functional consequence | Unknown; no functional studies exist (ClinGen) |

**Allele frequency of rs61761068 (A allele)** ([dbSNP build 157](https://www.ncbi.nlm.nih.gov/snp/rs61761068))

| Dataset | African / African-American | Global |
|---|---|---|
| gnomAD v4 exomes | 0.02781 | 0.000796 |
| gnomAD v4 genomes | 0.02671 | 0.00799 |
| 1000 Genomes | 0.0340 | 0.0098 |
| ExAC | 0.02835 | — |
| GO-ESP | 0.0263 | — |
| ALFA | 0.01952 | 0.00255 |
| TOPMed | — | 0.00916 |

The variant is rare in Europeans (gnomAD v4 genomes 0.00011) and absent in East Asians.

By Hardy–Weinberg (my calculation): at q ≈ 0.027, about 0.07% of African-ancestry individuals, roughly 1 in 1,300, would be homozygous. That is incompatible with a fully penetrant, ultra-rare recessive ataxia.

**Other ClinVar *PIK3R5* variants:** none established as pathogenic for ataxia. A Brazilian AOA panel study of 52 patients reported "No mutations in PIK3R5 or XRCC1 were identified" (da Costa et al., *Mov Disord* 2022, PMID **35426160**).

### Modifier genes, epigenetics, chromosomal abnormalities
None reported. No ENCODE- or Roadmap-derived disease-relevant epigenetic findings, and no CNV, aneuploidy or DECIPHER data, exist for AOA3. Not applicable on current evidence.

---

## 5. Environmental Information

- **Environmental factors and toxins:** none reported. CTD contains no AOA3-specific associations, as far as could be determined.
- **Lifestyle factors:** none reported.
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

The chain is **largely hypothetical**. Only step 1 is a demonstrated human observation, and even its causal role is disputed.

1. **Initiating lesion (observed in humans; causality disputed).** A homozygous germline *PIK3R5* c.1885C>T p.(Pro629Ser) variant segregated with disease in four siblings of a consanguineous family (PMID 22065524). In theory this **leads to** an altered p101 regulatory subunit.
2. **Protein dysfunction (inferred, not demonstrated).** Pro629 sits next to the p101 Gβγ-interaction region (aa 653–753; UniProt). Any loss of p101 function would **result in** weaker Gβγ-dependent recruitment of the p110γ–p101 heterodimer to the plasma membrane.
   - Supporting biology: "p101 mediates activation through its Gβγ-binding domain, recruiting the heterodimer to the membrane" (Rathinaswamy et al., *Sci Adv* 2021, PMID **34452907**).
   - Stephens et al. showed "p101 amplified the effect of G beta gammas on the PI3K activity of p120 from less than 2-fold to greater than 100-fold" (*Cell* 1997, PMID **9094719**).
   - **No functional study of P629S exists** (ClinGen).
3. **Signalling defect (inferred from mouse neutrophils, not neurons).** Less class IB PI3K activity **leads to** less GPCR-stimulated PtdIns(3,4,5)P3 (PIP3; CHEBI:16618) and less downstream AKT/PKB signalling.
   - In *Pik3r5*⁻/⁻ mice, "Loss of p101 leads to major reductions in the accumulation of PtdIns(3,4,5)P(3)" (Suire et al., *Nat Cell Biol* 2006, PMID **17041586**).
   - "p101(-/-) neutrophils have a similar phenotype to that of p110γ(-/-) neutrophils, except that ROS responses are normal" (Deladeriere et al., *Sci Signal* 2015, PMID **25605974**).
4. **The mechanism then branches at the tissue level (hypothetical).**
   - **4a. Cerebellum.** Al Tassan et al. suggest that p101 "may play a role in the development of the cerebellum and vermis" (PMID 22065524). UniProt's tissue annotation says p101 is abundant in cerebellum, cerebral cortex, meninges and vermis. Disrupted PI3Kγ–PIP3 signalling would then **lead to** cerebellar cortical degeneration or maldevelopment, then **cerebellar (folia and vermis) atrophy**, which **results in** ataxia, dysmetria, dysarthria, nystagmus, slow saccades and oculomotor apraxia. The cell type is hypothesized to be the Purkinje cell (CL:0000121), but this is not demonstrated.
   - **4b. Peripheral nerve.** Hypothetical effects on peripheral sensory and motor axons **lead to** length-dependent axonal sensory > motor neuropathy, which **results in** absent sensory nerve action potentials, distal sensory loss, areflexia, distal amyotrophy and weakness. No mechanistic data exist.
   - **4c. AFP elevation.** The mechanism is unknown. AFP elevation is also unexplained in AOA2, AOA4 and ataxia-telangiectasia.
5. **Clinical outcome.** Progressive ataxic–neuropathic syndrome, with loss of independent mobility by the third decade (Arizona HOD).

**Alternative branch (inference, consistent with the ClinGen dispute).** p.Pro629Ser is a benign polymorphism that happened to be homozygous within the linked autozygous segment. If so, the true cause sits elsewhere, either in the 17p12–p13 linkage interval or outside it, and every step from 2 to 4 is moot.

**Evidence that weighs against the cerebellar hypothesis**
- Human Protein Atlas expression:
  - Low brain regional specificity.
  - Cerebellum about 5.7 nTPM; cerebellar cortex 0.8 nTPM; vermis 0.7 nTPM.
  - In brain, "Group enriched (Microglia, Lymphocytes, Macrophages & Monocytes)".
  - Overall, "Cell type enhanced (Neutrophils)".
  - Sources: [HPA brain](https://www.proteinatlas.org/ENSG00000141506-PIK3R5/brain); [HPA single cell](https://www.proteinatlas.org/ENSG00000141506-PIK3R5/single+cell).
- The *Pik3r5* knockout mouse has only neutrophil and immune phenotypes; MGI annotates no nervous-system phenotype ([MGI](https://www.informatics.jax.org/marker/MGI:2443588)).
- The catalytic partner p110γ (*Pik3cg*) does have neural roles. *Pik3cg*⁻/⁻ mice show impaired hippocampal NMDA-receptor-dependent long-term depression and reduced behavioural flexibility (Kim et al., *Nat Neurosci* 2011;14:1447, DOI 10.1038/nn.2937; PMID not retrieved). No cerebellar ataxia was described.
- p101 is unlike the DNA-repair proteins behind the established AOA subtypes (APTX, SETX, PNKP, XRCC1). Novis et al. note it acts in phosphoinositide signalling rather than DNA repair (PMID 42827272).

### Checklist annotations

| Category | Content |
|---|---|
| Molecular pathways | GPCR → Gβγ → class IB PI3K (p110γ–p101) → PIP3 → AKT; this is the PI3K–AKT pathway |
| GO biological processes (UniProt) | G protein-coupled receptor signaling pathway **GO:0007186**; phosphatidylinositol 3-kinase/protein kinase B signal transduction **GO:0043491**; positive regulation of PI3K/PKB signal transduction **GO:0051897**; positive regulation of MAP kinase activity **GO:0043406**; phosphatidylinositol metabolic process **GO:0046488**; immune response **GO:0006955** |
| Additional GO suggestions | Cerebellum development **GO:0021549** (hypothesized only); neutrophil chemotaxis **GO:0030593** (mouse-model phenotype) |
| Molecular function | 1-phosphatidylinositol-3-kinase regulator activity **GO:0046935**; G-protein beta/gamma-subunit complex binding **GO:0031683** |
| Protein dysfunction | Unknown. Loss of function is presumed but untested |
| Metabolic changes | Reduced PIP3 (CHEBI:16618) production, inferred from the mouse model |
| Immune involvement | p101 is mainly a leukocyte protein. Knockout mice show impaired neutrophil chemotaxis and recruitment and an "aseptically inflamed peritoneum" (PMID 17041586). No immune phenotype was reported in the AOA3 family |
| Tissue damage | Cerebellar atrophy and axonal neuropathy; the mechanism is not studied |
| Epigenetic changes | None reported |
| Molecular profiling (transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, CRISPR screens) | No AOA3 patient-derived datasets exist. Normal-tissue single-cell expression is from HPA, as above |
| Structural data | Cryo-EM of p110γ–p101 at 2.89 Å (PDB 7MEZ; PMID 34452907). The structure "reveals a novel p101–p110 binding interface" and shows that full activation needs Gβγ bound to both p101 and p110γ |

---

## 7. Anatomical Structures Affected

| Level | Structures | Ontology IDs |
|---|---|---|
| Primary organ | Cerebellum, including the cerebellar folia and vermis | UBERON:0002037 cerebellum; UBERON:0004720 cerebellar vermis |
| Secondary organ | Peripheral nervous system: sensory > motor axonal neuropathy, lower limbs before upper limbs | UBERON:0000010 peripheral nervous system; UBERON:0015488 sural nerve (suggested, as the usual site where absent sensory nerve action potentials are recorded; the nerve tested was not specified in sources); UBERON:0000044 dorsal root ganglion (inferred only) |
| Body systems | Nervous system (central and peripheral), oculomotor system, neuromuscular (distal amyotrophy) | — |
| Cell types | Hypothesized: Purkinje cell CL:0000121 and sensory neuron CL:0000101. Expression-based: microglial cell CL:0000129 and neutrophil CL:0000775 (normal p101 expression; disease involvement unknown) | — |
| Subcellular (UniProt GO CC) | Class IB PI3K complex GO:0005944; PI3K complex GO:0005942; plasma membrane GO:0005886; cytosol GO:0005829; nucleus GO:0005634; centriolar satellite GO:0034451 | — |

UniProt notes that p101 is "predominantly nuclear" without PIK3CG and moves to the plasma membrane in a Gβγ-dependent manner.

**Lateralization:** bilateral and symmetric, implied by the cerebellar and length-dependent neuropathic pattern. Lateralization is not explicitly described in sources.

---

## 8. Temporal Development

- **Onset:** second decade of life (juvenile onset in 2/4; early young adult onset in 2/4). Onset is insidious, with gait instability and falls (HPO API; Arizona HOD).
- **Progression:**
  - The course is chronic and progressive. Eye-movement signs, dysarthria and distal wasting appear alongside the gait disorder.
  - Upper-limb sensory involvement comes later.
  - Independent mobility is lost by the third decade.
  - There is no formal staging, no natural-history study and no measured progression rate.
- **Duration:** lifelong.
- **Remission:** none reported.
- **Critical periods:** unknown. The authors' hypothesis of a developmental role in the cerebellum and vermis would imply an early window, but this is speculative.

---

## 9. Inheritance and Population

- **Prevalence and incidence:** unknown. One family (4 patients) has been reported worldwide; PhenoDis/Orphanet record "No data available" ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12068)).
- **Inheritance:** autosomal recessive, HP:0000007 (GenCC; HPO).
- **Penetrance:** unknown. Population data are inconsistent with complete penetrance of rs61761068: 30 homozygotes in gnomAD and African allele frequency around 2.7%.
- **Expressivity:** some variation within the family. Oculomotor apraxia was present in 3/4, areflexia in 3/4 and hyporeflexia in 1/4.
- **Anticipation:** not applicable; this is not a repeat disorder.
- **Germline mosaicism:** not reported.
- **Founder effect or consanguinity:** the index family is consanguineous and Saudi Arabian (PMID 22065524). No founder haplotype has been described. The variant's frequency in Middle Eastern populations was not retrieved.
- **Carrier frequency:** for rs61761068, about 5.4% of African-ancestry individuals are heterozygous (2pq, my calculation from gnomAD AF 0.0278). This is not a meaningful disease carrier frequency, because the variant's pathogenicity is doubtful.
- **Sex ratio and age distribution:** not reported in retrieved sources (the family included both sexes, according to the MeSH indexing *Female* and *Male*).
- **Geographic distribution:** one Saudi family. Negative cohort: none of 52 Brazilian AOA patients carried *PIK3R5* variants (PMID 35426160).

---

## 10. Diagnostics

**Clinical and laboratory tests used in the index family** (Arizona HOD):
- Serum **AFP**, which was elevated.
- Serum **albumin**, which was normal.
- **Brain and spinal MRI**, showing cerebellar folia and vermis atrophy.
- **Nerve conduction studies**, showing absent sensory nerve action potentials in the lower limbs, consistent with axonal neuropathy.
- Clinical oculomotor examination, showing slow saccades and head–eye lag with normal pursuit.

**AFP context from related AOAs.** Mariani et al. defined thresholds of "7-15 µg/L" for AOA1, 15–65 µg/L for AOA2 and >65 µg/L for AT, but note that genetic analysis remains necessary (*Sci Rep* 2017, PMID **29127364**). Novis et al. call AFP "the principal discriminating serum biomarker" across the DNA-damage-response ataxias (PMID 42827272). No AOA3-specific AFP values were retrieved.

**Genetic testing**
- **Recommended approach:** exome or genome sequencing, or a hereditary ataxia/AOA panel, for early-onset recessive ataxia with neuropathy and high AFP.
- *PIK3R5* appears on some panels, for example the Genomics England hereditary ataxia panel (rated Red) and the 5-gene Brazilian AOA panel (PMID 35426160).
- **Interpretation caution:** finding homozygous rs61761068 should **not** be reported as diagnostic. ClinVar lists it as VUS and Benign/Likely benign, and ClinGen classes the gene–disease link as Disputed. A search for an alternative cause should continue.
- **WES and WGS** are appropriate, because the differential includes many recessive ataxia genes.
- **Not indicated** on current knowledge: CMA, karyotype, FISH, mtDNA testing, repeat-expansion testing. Repeat-expansion testing may still be used to exclude Friedreich ataxia (*FXN*) in the general differential.
- **Omics-based diagnostics** (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy): none described.

**Diagnostic criteria:** no standardized criteria exist.

**Differential diagnosis**

| Disorder | Gene | Distinguishing features | Source |
|---|---|---|---|
| AOA1 | *APTX* | Hypoalbuminemia and hypercholesterolemia; AFP normal to mildly raised; oculomotor apraxia in only 61% in the largest series | Moreira 2001, PMID 11586300; Renaud 2018, PMID 29356829; Novis 2026 |
| AOA2 / SCAN2 | *SETX* | Phenotype closest to AOA3: onset 10–22 years, axonal neuropathy, AFP raised; oculomotor apraxia in 34–51% | Moreira 2004, PMID 14770181; Le Ber 2004, PMID 14736755; Novis 2026 |
| AOA4 | *PNKP* | Mild AFP rise; hypoalbuminemia and hypercholesterolemia common; frequent in Portugal and Brazil | Bras 2015, PMID 25728773; da Costa 2022, PMID 35426160 |
| AOA5 / SCAR26 | *XRCC1* | Ultra-rare; associated with PARP1 hyperactivation | Hoch 2017, PMID 28002403 |
| Ataxia-telangiectasia; ataxia-telangiectasia-like disorder (ATLD) | *ATM*; *MRE11* (ATLD1), *PCNA* (ATLD2) | Much higher AFP in AT (above 65 µg/L); telangiectasia; immunodeficiency and cancer risk | PMID 29127364; Novis 2026 |

**Screening:** no newborn, carrier or cascade screening programme exists. Cascade testing of relatives is technically possible but of uncertain value, given the disputed variant.

---

## 11. Outcome / Prognosis

- **Survival, life expectancy and mortality:** no data.
- **Morbidity and disability:** progressive gait ataxia leading to loss of independent mobility by the third decade, plus dysarthria, oculomotor disability and distal sensorimotor deficits (Arizona HOD).
- **Quality-of-life measures:** none published.
- **Complications** (inferred, not reported): falls and injuries, and secondary contractures or foot deformity from distal weakness.
- **Recovery potential:** none reported; the course is progressive.
- **Prognostic factors and biomarkers:** none identified. In AOA2, AFP is a diagnostic marker, not a marker of progression (Paucar et al., per search summary; not independently verified).

---

## 12. Treatment

- **Disease-specific pharmacotherapy:** "No treatment has been reported" (Arizona HOD).
- **Pharmacogenomics:** none.
- **Advanced therapeutics** (gene, cell, RNA, targeted, immunotherapy): none reported. PI3Kγ-directed drugs, such as p110γ inhibitors and the p101–Gβγ-blocking nanobody from PMID 34452907, act on the wrong direction of signalling for a presumed loss-of-function disease. They have no therapeutic rationale here.
- **Surgical:** none reported.
- **Supportive and rehabilitative care:** no AOA3-specific evidence. By analogy with other recessive ataxias (not supported by AOA3 data), care would include:
  - physical therapy (NCIT:C15302) for gait and balance and fall prevention;
  - occupational therapy (NCIT:C121351);
  - speech and language therapy for dysarthria (NCIt ID not retrieved);
  - orthotics and mobility aids;
  - genetic counselling (NCIT:C15240).
- **Clinical trials:** none identified for AOA3 or *PIK3R5*. ClinicalTrials.gov was not queried directly in this session.
- **Response rates, adverse events, algorithms, combination or personalized approaches:** not applicable or no data.

---

## 13. Prevention

- **Primary prevention, immunization, behavioural and public-health measures:** not applicable.
- **Secondary prevention and screening:** no programmes exist.
- **Tertiary prevention:** fall prevention and management of neuropathy complications. This is inference, with no AOA3-specific data.
- **Genetic counselling (NCIT:C15240):** the standard autosomal recessive recurrence risk of 25% applies only if the causal variant is confirmed. Because *PIK3R5* p.Pro629Ser is of doubtful pathogenicity:
  - prenatal testing or PGT based on this variant alone is **not supported**;
  - families should be told about the ClinGen "Disputed" classification;
  - reanalysis of exome or genome data for an alternative cause is advisable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none identified. OMIA was not specifically queried, and no animal AOA3 analogue was found in any retrieved source.
- **Orthologues:**
  - Mouse *Pik3r5* (MGI:2443588; NCBI Gene 320207; chr11, 41.69 cM; synonyms *Foap2*, *p101*) ([MGI](https://www.informatics.jax.org/marker/MGI:2443588)).
  - p101 was first purified and cloned from **pig (*Sus scrofa*) neutrophils** (PMID 9094719).
  - NCBI Taxon IDs were not retrieved in this session.
- **Comparative biology:** p101's function as a Gβγ-sensitizing PI3Kγ adaptor is conserved from pig to mouse to human (PMIDs 9094719, 17041586, 34452907). No conservation of any neurological role has been shown.
- **Zoonotic or transmission aspects:** not applicable.

---

## 15. Model Organisms

| Model | Details | Phenotype recapitulation |
|---|---|---|
| ***Pik3r5* knockout mouse**, Pik3r5^tm1Lste (MGI:3840090), on 129P2/OlaHsd and on a 129P2 × C57BL/6 background | Constitutive null allele | **No neurological phenotype annotated.** MP terms: impaired neutrophil chemotaxis MP:0008720; increased neutrophil cell number MP:0000219; impaired neutrophil recruitment MP:0008719. Also reduced PIP3 and PKB activation and an aseptically inflamed peritoneum (PMIDs 17041586, 25605974) |
| Other *Pik3r5* alleles at MGI | 7 alleles in total: 4 targeted, 2 endonuclease-mediated, 1 chemically induced | Not phenotyped for nervous system |
| ***Pik3cg* knockout mouse** (catalytic partner) | — | Hippocampal NMDA-receptor LTD deficit and reduced behavioural flexibility (DOI 10.1038/nn.2937). No ataxia reported |
| Gβγ-binding-deficient p110γ mice | — | Reduced activation of p101/p110γ and p84/p110γ in neutrophils (Rynkiewicz et al., *Sci Signal* 2020, PMID **33144519**) |
| Zebrafish, *Drosophila*, *C. elegans*, yeast, iPSC/organoid models of AOA3 | — | **None reported.** ClinGen states that no non-human model studies exist for this disease |

- **Disease-model status:** the MGI disease page for OMIM:615217 lists **"Models (0)"** ([MGI disease](https://www.informatics.jax.org/disease/615217)).
- **Limitations:** no model reproduces ataxia, cerebellar atrophy, neuropathy or AFP elevation. Cerebellar histology and gait/motor testing of *Pik3r5*⁻/⁻ mice, and a P629S knock-in, would be the decisive experiments.
- **Research applications at present:** PI3Kγ–p101 biochemistry and leukocyte biology, not neurodegeneration.
- **Resources:** MGI/IMSR (47 strains or lines listed for *Pik3r5*); PDB 7MEZ (p110γ–p101 structure).

---

## Key evidence items (PMID, evidence type, quote)

| PMID | Evidence type | Quote / key finding |
|---|---|---|
| 22065524 (Al Tassan 2012, *Hum Mutat*) | Human clinical/genetic, one family | "Sequencing of all genes in the refined region identified a homozygous missense mutation in PIK3R5 that was absent in 477 normal controls." / PIK3R5 "may play a role in the development of the cerebellum and vermis." |
| 35426160 (da Costa 2022, *Mov Disord*) | Human cohort, negative | "No mutations in PIK3R5 or XRCC1 were identified." (n = 52) |
| 42827272 (Novis 2026, *Mov Disord Clin Pract*) | Expert review | "no further cases have appeared in any cohort"; "we classify PIK3R5‐related ataxia as a candidate association pending independent replication rather than a formal subtype" |
| ClinGen via GenCC (2025) | Expert curation | "no valid evidence remains to support the claim" |
| 9094719 (Stephens 1997, *Cell*) | In vitro biochemistry (pig) | "p101 amplified the effect of G beta gammas on the PI3K activity of p120 from less than 2-fold to greater than 100-fold." |
| 34452907 (Rathinaswamy 2021, *Sci Adv*) | Structural (cryo-EM) | "p101 mediates activation through its Gβγ-binding domain, recruiting the heterodimer to the membrane" |
| 17041586 (Suire 2006, *Nat Cell Biol*) | Mouse model | "Loss of p101 leads to major reductions in the accumulation of PtdIns(3,4,5)P(3)" |
| 25605974 (Deladeriere 2015, *Sci Signal*) | Mouse model | "p101(-/-) neutrophils have a similar phenotype to that of p110γ(-/-) neutrophils, except that ROS responses are normal." |
| 29127364 (Mariani 2017, *Sci Rep*) | Human clinical (differential diagnosis) | AFP thresholds: "AOA1 (7-15 µg/L)", AOA2 15–65 µg/L, AT >65 µg/L |

**Bottom line for curation.**
- AOA3 should be recorded as an **OMIM/MONDO-defined entity whose *PIK3R5* association is disputed** (ClinGen, April 2025).
- It rests on one family, and the index variant rs61761068 is too common in African-ancestry populations for a fully penetrant recessive disorder (gnomAD African AF ≈ 0.027, 30 homozygotes).
- There are no functional or animal-model data.
- Clinically, the reported phenotype looks like AOA2: second-decade onset, ataxia, slow saccades and oculomotor apraxia, axonal sensory neuropathy, cerebellar atrophy and high AFP with normal albumin.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 15 |
| On topic | 10 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 60 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 23 |
| Terms named correctly | 13 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014084` (3 mentions) - the report calls it "MONDO"; MONDO calls it **ataxia with oculomotor apraxia type 3**
- `DOID:0060557` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **ataxia-oculomotor apraxia 3**
- `HP:0001251` (1 mention) - the report calls it "Ataxia (gait instability, frequent falls)"; HP calls it **Ataxia**
- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "GenCC; HPO"; HP calls it **Autosomal recessive inheritance**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001310` (1 mention) - the report calls it "Dysmetria (limb and axial)"; HP calls it **Dysmetria**
- `HP:0001272` (1 mention) - the report calls it "Cerebellar atrophy (folia and vermis)"; HP calls it **Cerebellar atrophy**
- `HP:0006254` (1 mention) - the report calls it "Elevated circulating alpha-fetoprotein"; HP calls it **Elevated circulating alpha-fetoprotein concentration**
- `HP:0003676` (1 mention) - the report calls it "Progressive course"; HP calls it **Progressive**, and lists "Progressive disorder" among its other names
- `CHEBI:16618` (2 mentions) - the report calls it "Reduced PIP3"; CHEBI calls it **1-phosphatidyl-1D-myo-inositol 3,4,5-trisphosphate**, and lists "PIP3" among its other names
- `NCIT:C15240` (2 mentions) - the report calls it "genetic counselling", "Genetic counselling"; NCIT calls it **Genetic Counseling**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:30035` - called "HGNC", "PIK3R5"
- `HP:0000007` - called "Autosomal recessive inheritance", "GenCC; HPO"
- `NCIT:C15240` - called "genetic counselling", "Genetic counselling"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.