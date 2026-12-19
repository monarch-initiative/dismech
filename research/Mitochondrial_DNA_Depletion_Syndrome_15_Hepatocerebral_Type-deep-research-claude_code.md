---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T01:05:02.037456'
end_time: '2026-12-04T01:08:09.240154'
duration_seconds: 187.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial DNA Depletion Syndrome 15 (Hepatocerebral Type)
  mondo_id: MONDO:0014943
  category: Mendelian
  causal_genes: TFAM
  omim_id: OMIM:617156
  synonyms: TFAM mitochondrial DNA depletion syndrome; mitochondrial DNA depletion
    syndrome caused by mutation in TFAM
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
  web_search_requests: 17
  num_turns: 22
  total_cost_usd: 1.01094695
  session_id: 62f92be7-6627-47f6-afa8-970e711114ee
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 24
  retrieval_calls: 22
  assistant_text_blocks: 2
citation_count: 19
reference_validation:
  total_references: 10
  verified: 6
  not_found: 0
  unverifiable: 4
  confabulation_rate: 0.0
  relevance_assessed: 6
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 0
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0014943
    reported_labels:
    - MONDO
    ontology_label: mitochondrial DNA depletion syndrome 15 (hepatocerebral type)
  - term_id: DOID:0080337
    reported_labels:
    - Disease Ontology
    ontology_label: mitochondrial DNA depletion syndrome 15
  - term_id: MONDO:0018158
    reported_labels:
    - search result; verify
    ontology_label: mitochondrial DNA depletion syndrome
  unresolvable_prefixes:
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial DNA Depletion Syndrome 15 (Hepatocerebral Type)
- **MONDO ID:** MONDO:0014943 (if available)
- **Causal gene(s):** TFAM
- **OMIM:** OMIM:617156
- **Synonyms:** TFAM mitochondrial DNA depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in TFAM
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial DNA Depletion Syndrome 15 (Hepatocerebral Type)** covering all of the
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

I'm pulling the full texts of the key TFAM papers: the 2016 index family, the 2024 liver-transplant case and the OMIM entry. Then I'll write the report.

# Mitochondrial DNA Depletion Syndrome 15 (Hepatocerebral Type, MTDPS15): research report

**Scope and how this was researched:**
- **Disease scope.** This report covers the disease identified as MONDO:0014943 / OMIM:617156. Its causal gene is **TFAM**, which encodes mitochondrial transcription factor A (UniProt Q00059), at 10q21.1. The disease is autosomal recessive.
- **Full texts could not be read.** The fetch proxy blocked the full-text pages (PMC, OMIM, Springer). Everything below comes from abstracts, database snippets and secondary summaries returned by web search.
- **Unverified data are flagged.** Where only a database mirror was available, that is stated.
- **Ontology terms are given as labels only.** I did not retrieve HPO, GO, CL, UBERON, CHEBI or NCIT accession numbers in this session. Map the labels to IDs during curation. I did not supply IDs from memory.

---

## 1. Disease information

**Overview.** MTDPS15 is an autosomal recessive mtDNA depletion syndrome caused by biallelic variants in **TFAM**. MONDO defines it as *"Any mitochondrial DNA depletion syndrome in which the cause of the disease is a mutation in the TFAM gene"* ([MedGen 934657](https://ncbi.nlm.nih.gov/medgen/934657); [PomBase MONDO:0014943](https://www.pombase.org/term/MONDO:0014943)).

The index report described *"neonatal onset of rapidly progressive liver failure, resulting in death in infancy"* in two siblings carrying homozygous TFAM p.Pro178Leu (Stiles et al. 2016, *Mol Genet Metab* 119:91–99, **PMID 27448789**, [PubMed](https://pubmed.ncbi.nlm.nih.gov/27448789/)).

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| OMIM (phenotype) | 617156 (MTDPS15) | Autosomal recessive, 10q21.1 ([MedGen](https://ncbi.nlm.nih.gov/medgen/934657)) |
| OMIM (gene) | *600438 TFAM | [OMIM](https://omim.org/entry/600438) |
| MONDO | MONDO:0014943 | Confirmed ([PomBase](https://www.pombase.org/term/MONDO:0014943)) |
| MedGen | 934657 | |
| LOVD disease | #06079 "?Mi DNA depletion syndrome 15 (hepatocerebral type)" | [LOVD](https://databases.lovd.nl/shared/diseases/06079) |
| Disease Ontology | DOID:0080337 | Returned by a search for this disease; the mapping was not verified |
| Orphanet | **No disease-specific ORPHA code found** | The parent concept "Depletion of mitochondrial DNA" is ORPHA35698 / MONDO:0018158 (search result; verify) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Probably falls under the generic mitochondrial-disorder codes; not verified |

**Synonyms:** MTDPS15; TFAM mitochondrial DNA depletion syndrome; mitochondrial DNA depletion syndrome caused by mutation in TFAM. The OMIM title carries a "?" prefix, as shown in LOVD ("?Mi DNA depletion syndrome 15"), which reflects limited evidence for the gene–disease link.

**Source of the information:** All of it is aggregated from individual case reports. There is no registry or EHR-based cohort.

---

## 2. Etiology

- **Cause.** The disease is caused by germline biallelic loss-of-function or hypomorphic variants in TFAM. These reduce TFAM protein, which leads to mtDNA depletion and failure of oxidative phosphorylation (PMID 27448789).
- **Genetic risk factors:**
  - Homozygosity for TFAM c.533C>T (p.Pro178Leu). It has been found in a consanguineous Colombian–Basque family (PMID 27448789) and in a Chinese boy (Zhao et al. 2024, *Orphanet J Rare Dis* 19:486, [PMC11668023](https://pmc.ncbi.nlm.nih.gov/articles/PMC11668023)).
  - A novel homozygous TFAM VUS in an 11-year-old boy with cirrhosis (Yu et al. 2026, *Pediatrics*, **PMID 42082186**).
  - Parental consanguinity is the main risk factor that has been documented.
- **Possible modifier genes.** In the 2026 case, compound-heterozygous **TJP2** variants were found alongside the TFAM variant. The authors state that *"whether the combined deficiencies directly and synergistically accelerate liver disease progression and hepatocarcinogenesis warrants further validation"* (PMID 42082186).
- **Environmental risk factors, protective factors and gene–environment interactions:** none have been reported.
  - Inferred, by analogy with other mitochondrial hepatopathies: catabolic stress, fasting and hepatotoxic drugs could worsen decompensation. Not documented for TFAM.

---

## 3. Phenotypes

Fewer than five patients with liver disease have been published, so frequencies are given as counts.

| Phenotype (suggested HPO label) | Type | Onset | Frequency / evidence |
|---|---|---|---|
| Intrauterine growth retardation | Clinical sign | Prenatal | 2/2 siblings (PMID 27448789) |
| Neonatal hypoglycemia | Laboratory finding | Neonatal | 2/2 siblings (PMID 27448789) |
| Acute/progressive liver failure | Clinical sign | Neonatal | 2/2 siblings, fatal in infancy (PMID 27448789); progressive in the Zhao 2024 case (PELD score 21 at listing, [PMC11668023](https://pmc.ncbi.nlm.nih.gov/articles/PMC11668023)) |
| Neonatal cholestasis / conjugated hyperbilirubinemia | Clinical sign / laboratory | Neonatal | Zhao 2024 ("progressive neonatal cholestasis") |
| Cirrhosis / hepatic fibrosis | Clinical sign / pathology | Neonatal to childhood | Listed in aggregator summaries ([MetaGene](https://metagene.de/diseases/MITOCHONDRIALDNADEPLETIONSYNDROME15(HEPATOCEREBRALTYPE)MTDPS15.html)); cirrhosis found incidentally at about 11 years (PMID 42082186) |
| Hepatocellular carcinoma | Clinical sign | Childhood | 1 case: progressed from cirrhosis to HCC within 15 months (PMID 42082186) |
| Growth retardation / failure to thrive | Clinical sign | Infancy to childhood | PMID 42082186 |
| Pruritus | Symptom | Childhood | 1 case, severe (PMID 42082186) |
| Reduced mtDNA content in liver and skeletal muscle | Laboratory finding | — | Liver 11% and muscle 21% of control (PMID 27448789); muscle reduced in Zhao 2024 |
| Abnormal mitochondrial ultrastructure | Pathology | — | PMID 42082186 |
| Death in infancy | Outcome | Infancy | 2/2 untransplanted index siblings |
| Neurological involvement ("cerebral") | — | — | **Not documented in the abstracts I retrieved.** The Zhao 2024 patient developed normally after transplant "without any detectable neurological disorders" |

**Broader TFAM phenotype.** Ullah et al. 2021 (**PMID 34647195**, *Hum Genet* 140:1733–1751) reported homozygous p.Arg232Cys in three members of a consanguineous Pakistani family. They had primary ovarian insufficiency, variable seizures, intellectual disability and hearing loss, with mtDNA depletion in fibroblasts ([Springer](https://link.springer.com/10.1007/s00439-021-02380-2)). Whether OMIM files this under 617156 or as a separate phenotype was not verified. It should be recorded as a TFAM allelic or phenotypic expansion.

- **Suggested HPO labels:** intrauterine growth retardation; neonatal hypoglycemia; acute hepatic failure; cholestasis; cirrhosis; hepatic fibrosis; hepatocellular carcinoma; failure to thrive; pruritus; decreased mitochondrial DNA content (or "mitochondrial DNA depletion"); death in infancy. For the Ullah family also: primary ovarian insufficiency, seizure, intellectual disability, hearing impairment.
- **Quality of life:** No QoL data exist. Infantile liver failure is fatal without transplant. After transplant, one child was *"doing well … with no clinical concerns"* at 3 years 3 months.

---

## 4. Genetic and molecular information

- **Gene:** TFAM (mitochondrial transcription factor A; OMIM *600438; UniProt Q00059; 10q21.1). The protein binds, packages and compacts mtDNA into nucleoids, activates transcription from the mitochondrial promoters, and is required for mtDNA replication and copy-number maintenance.
- **Pathogenic variants:**

| Variant (NM_003201.3) | Type | Zygosity / ancestry | Classification | Evidence |
|---|---|---|---|---|
| c.533C>T, p.Pro178Leu | Missense, HMG box B | Homozygous; Colombian–Basque (consanguineous) and Chinese | ClinVar VariationID 221285 / RCV000256433, "Likely pathogenic," single submitter, 1 star (via [GeneBe mirror](https://genebe.net/variant/hg38/rs757075712); [ClinVar RCV](https://www.ncbi.nlm.nih.gov/clinvar/RCV000256433/)); UniProt VAR_077842 ([ExPASy](https://web.expasy.org/variant_pages/VAR_077842.html)) | PMID 27448789; PMC11668023 |
| c.694C>T, p.Arg232Cys | Missense | Homozygous; Pakistani (consanguineous) | Co-segregates; functional data available | PMID 34647195; [LOVD](https://databases.lovd.nl/shared/variants/0001070576) |
| Novel homozygous variant (exact change not retrieved) | Not stated | Homozygous; Chinese | VUS | PMID 42082186 |

- **Allele frequency for p.Pro178Leu.** About 6.2×10⁻⁶ across roughly 1.6 million chromosomes, with no homozygotes (GeneBe aggregation). The per-dataset figures on that page were inconsistent, so check gnomAD directly.
  - The finding of the same allele in Colombian–Basque and Chinese patients suggests either independent recurrence or a widely distributed ancient allele. Not studied.
- **Origin:** germline.
- **Functional consequence:** loss of function or hypomorphism (detailed in Section 6).
- **Modifier genes:** TJP2 is a possible modifier (PMID 42082186; speculative).
- **Epigenetic information:** none disease-specific.
- **Chromosomal abnormalities:** none reported.

---

## 5. Environmental information

- **Environmental and lifestyle factors:** none documented.
- **Infectious agents:** not causal.
- **Experimental note.** Herpesviruses can induce mtDNA stress through TFAM depletion (West et al. 2015, *Nature* 520:553–557, [PMC4409480](https://pmc.ncbi.nlm.nih.gov/articles/PMC4409480/)). This has not been studied in patients.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic TFAM missense variants such as p.Pro178Leu in HMG box B **result in** reduced steady-state TFAM protein despite **increased** TFAM mRNA. Fibroblast data: *"Tfam mRNA expression was upregulated… while Tfam protein level was significantly reduced"* (PMID 27448789). Likely protein instability; inferred.
2. Separately, P178L **impairs** transcription initiation at the mitochondrial heavy-strand (HSP) and light-strand (LSP) promoters while sparing DNA binding. The variant *"severely impairs mtDNA transcription initiation"* with *"no effects on DNA binding"* (PMID 35716868, *in vitro*).
   - Modelling suggests the defect lies in promoter recognition and in the TFAM–POLRMT tether-helix interaction. This is computational, not measured.
3. The loss of TFAM packaging and transcription-primed replication **leads to** mtDNA depletion and reduced nucleoids. Patient data: *"decreased mtDNA copy number and markedly reduced nucleoids"*; liver 11% and muscle 21% of controls (PMID 27448789). LSP transcription primes heavy-strand replication, so the transcription defect plausibly feeds into the replication defect (inferred).
4. mtDNA depletion **results in** too few mtDNA-encoded subunits of complexes I, III, IV and V, which causes combined OXPHOS deficiency. Patient fibroblasts showed *"reduced basal respiration and spare respiratory capacity"* (PMID 27448789).
5. The OXPHOS defect, in the tissues with the most severe depletion (liver more than muscle), **leads to** hepatocellular energy failure. That in turn causes:
   - **5a.** impaired gluconeogenesis, giving hypoglycemia (inferred);
   - **5b.** impaired synthetic and excretory function, giving cholestasis, coagulopathy and liver failure;
   - **5c.** chronic injury, giving fibrosis and cirrhosis, and in one case HCC (possibly with the TJP2 variants contributing; PMID 42082186);
   - **5d.** fetal energy deficit, giving IUGR (inferred).
6. Untreated, this **results in** death in infancy. Liver transplant can rescue the liver-limited course (PMC11668023).
7. **Branch:** with p.Arg232Cys, mtDNA depletion in the brain and gonads (mechanism inferred) **leads to** seizures, intellectual disability, hearing loss and ovarian dysgenesis. The zebrafish tfam model recapitulates the ovarian phenotype (PMID 34647195).
8. **Possible additional branch (mouse only, inferred for humans).** Partial TFAM loss in *Tfam*+/− cells causes enlarged nucleoids and release of mtDNA into the cytosol. This activates cGAS–STING–TBK1–IRF3 and type I interferon-stimulated genes (West 2015, PMC4409480). Its role in MTDPS15 has not been tested.

**Checklist coverage**
- **Pathways:** mitochondrial transcription initiation; mtDNA replication; OXPHOS; cGAS–STING signalling (model only).
- **Suggested GO terms (labels):** mitochondrial transcription; transcription initiation at mitochondrial promoter; mitochondrial DNA replication; mitochondrial genome maintenance; mitochondrial nucleoid organization; mitochondrial respiratory chain complex assembly; oxidative phosphorylation; cGAS/STING signaling pathway.
- **Protein dysfunction:** reduced abundance plus a selective defect in transcription activation; DNA compaction only mildly affected (PMID 35716868).
- **Metabolic changes:** combined respiratory-chain deficiency; hypoglycemia. Lactic acidosis is expected but was not confirmed in the retrieved abstracts.
- **Immune involvement:** none shown in patients.
- **Tissue damage:** hepatocellular failure, cholestasis, fibrosis, cirrhosis and HCC.
- **Omics, single-cell and CRISPR-screen data:** none disease-specific.
- **Suggested CL labels:** hepatocyte; cholangiocyte (inferred); skeletal muscle fiber; fibroblast (diagnostic cell model); oocyte / ovarian granulosa cell (Ullah branch).

---

## 7. Anatomical structures affected

- **Primary organ:** liver.
- **Secondary involvement:** skeletal muscle (mtDNA depletion, without reported clinical myopathy); prenatal growth.
- **Brain:** the "cerebral" component is implied by the name but is undocumented in the retrieved TFAM reports.
- **Ovary, brain and inner ear:** affected in the p.Arg232Cys family.
- **Systems:** digestive/hepatobiliary, endocrine-metabolic (glucose homeostasis), reproductive and nervous (allelic branch).
- **Subcellular compartments (GO cellular component labels):** mitochondrial nucleoid; mitochondrial matrix; mitochondrial inner membrane / respiratory chain complexes.
- **Suggested UBERON labels:** liver; skeletal muscle tissue; ovary; brain; inner ear.
- **Lateralization:** not applicable (systemic disease).

---

## 8. Temporal development

- **Onset:** prenatal (IUGR), then neonatal (hypoglycemia, cholestasis, liver failure). Childhood presentation as cirrhosis is possible (about 11 years; PMID 42082186), which suggests a milder hypomorphic spectrum.
- **Progression:**
  - Rapidly progressive and fatal in infancy in the index siblings.
  - Progressive in the first 6 months in Zhao 2024.
  - Cirrhosis progressed to HCC within 15 months in the 2026 case.
- **Remission:** none spontaneous. Transplant brought liver tests and amino-acid profile back to normal within about 3 weeks (search summary of PMC11668023).
- **Critical period:** neonatal to early infancy, when transplant decisions are made.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM/MedGen).
- **Penetrance:** apparently complete in homozygotes.
- **Expressivity:** variable across alleles, ranging from fatal neonatal liver failure to childhood cirrhosis, and the gonadal/neurological phenotype with p.Arg232Cys.
- **Anticipation and germline mosaicism:** none reported.
- **Consanguinity:** present in the Colombian–Basque and Pakistani families.
- **Founder effect:** none established.
- **Prevalence and incidence:** unknown. Ultra-rare: about four families with liver-predominant disease, plus one Pakistani family with the allelic phenotype.
- **Evidence strength:** Genomics England PanelApp rated TFAM amber when only one family was known, later upgraded to green ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/533/gene/TFAM)).
- **Other cases:** LOVD lists one more individual, an Egyptian male (details not retrieved).
- **Other causes are more common.** In a Japanese cohort of hepatocerebral MTDPS, *"MPV17 was the most common genetic cause"* ([OJRD 2020](https://doaj.org/article/e45f0df00481472298ff7a0e4c4c93cf)).
- **Sex ratio and carrier frequency:** too few cases to estimate. The cases with known sex are 2 males (Zhao; Yu); the sex of the index siblings was not retrieved.

---

## 10. Diagnostics

- **Laboratory:**
  - liver panel (bilirubin, transaminases, GGT, coagulation);
  - glucose, lactate and plasma amino acids;
  - AFP, which also serves for HCC surveillance (recommended with serial imaging in PMID 42082186).
- **Tissue:**
  - mtDNA copy number by qPCR in liver or muscle. Muscle can substitute when the liver sample is too small, as in Zhao 2024.
  - respiratory-chain enzyme assays;
  - electron microscopy (abnormal mitochondria);
  - TFAM immunohistochemistry (reduced, PMID 42082186).
- **Fibroblast studies:** TFAM protein by western blot, mtDNA copy number, nucleoid imaging, Seahorse oxygen-consumption assay (PMID 27448789).
- **Genetic testing:**
  - Exome sequencing is the method that has identified every reported case (PMID 27448789, 34647195, 42082186).
  - Multigene mtDNA-maintenance / mitochondrial liver-failure panels include TFAM (PanelApp panels 533 and 539).
  - Genome sequencing is useful for non-coding or structural variants.
  - mtDNA sequencing helps exclude primary mtDNA disease.
  - Chromosomal microarray, karyotyping, FISH and repeat-expansion testing are not relevant.
- **Differential diagnosis:** other hepatocerebral MTDPS (MPV17, DGUOK, POLG, TWNK, SUCLG1); TRMU and other mitochondrial translation defects; GRACILE (BCS1L); neonatal hemochromatosis/GALD; galactosemia; tyrosinemia type 1; progressive familial intrahepatic cholestasis (including TJP2-related); citrin deficiency.
- **Screening:** no newborn screening. Cascade carrier testing and prenatal or preimplantation testing are possible in families with known variants.

---

## 11. Outcome and prognosis

- **Untreated neonatal form:** death in infancy (2/2; PMID 27448789).
- **After liver transplant (6 months of age):** alive and developing normally at 3 years 3 months (PMC11668023).
- **Childhood cirrhosis form:** HCC developed. The child had tumor resection and then transplant at 13 years, with normal graft function at 8 months (PMID 42082186).
- **Other transplants:** a five-year-old with MTDPS received a living-donor transplant with severe post-reperfusion syndrome lasting 30 minutes despite prophylaxis, and was discharged on day 28 (Che et al. 2024, **PMID 38432165**). **The causal gene was not confirmed in what I retrieved.** The authors attribute the surgical risk to impaired energy generation in high-energy organs.
- **Prognostic factors (inferred from the general MTDPS literature):** whether disease is confined to the liver or affects several organs. Children with isolated hepatic disease have *"excellent 10 year survival rates"* after transplant (as cited in PMC11668023).
- **Quality-of-life measures:** none.

---

## 12. Treatment

- **No disease-specific pharmacotherapy.** Nucleoside bypass therapy targets dNTP-pool disorders (TK2, and possibly DGUOK) and has no clear rationale for TFAM (inferred).
- **Liver transplantation** is the only liver-directed treatment that has worked. Two TFAM patients have been transplanted successfully (PMC11668023; PMID 42082186). In MTDPS generally, transplant is *"the only treatment option for liver failure… [but] controversial"* because of multi-organ involvement ([GeneReviews MPV17, NBK92947](https://ncbi.nlm.nih.gov/books/NBK92947)).
- **Tumor surgery:** laparoscopic resection of HCC (PMID 42082186).
- **Supportive care (general mitochondrial hepatopathy practice):**
  - frequent feeds and dextrose to prevent hypoglycemia;
  - fat-soluble vitamins and medium-chain triglyceride formula for cholestasis;
  - vitamin K for coagulopathy;
  - avoiding mitochondrial toxins such as valproate (inferred; not TFAM-specific evidence);
  - anesthetic planning for reperfusion syndrome (PMID 38432165).
- **Gene, cell and RNA therapy:** none in clinical use. TFAM gene-editing approaches are discussed only conceptually in reviews.
- **Clinical trials:** no NCT trials specific to TFAM were found.
- **Pharmacogenomics:** none.
- **Suggested NCIT labels:** liver transplantation; living donor liver transplantation; hepatectomy / tumor resection; nutritional support; genetic counseling.

---

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous or carrier couples; carrier testing of relatives; prenatal diagnosis and PGT-M once both familial variants are known. With autosomal recessive inheritance, each child of two carriers has a 25% recurrence risk.
- **Secondary prevention:** early exome sequencing in neonatal cholestasis or liver failure, so that transplant can be considered before decompensation.
- **Tertiary prevention:**
  - serial imaging plus AFP to catch HCC in cirrhotic patients (recommendation of PMID 42082186);
  - avoiding fasting;
  - anesthetic precautions.
- **Vaccination, public-health measures and prophylactic drugs:** not applicable or not established.

---

## 14. Other species and natural disease

- **Naturally occurring disease in animals:** none found (OMIA was not searched successfully).
- **Orthologs used in research:** mouse *Tfam* and zebrafish *tfam*. NCBI Gene IDs were not retrieved.
- **Conservation:** the TFAM HMG-box architecture and its role in mtDNA copy-number control are conserved in mammals and zebrafish (PMID 9500544; PMID 34647195).
- **Zoonotic potential:** none.

---

## 15. Model organisms

| Model | Phenotype | Relevance | Source |
|---|---|---|---|
| Mouse, whole-body *Tfam*−/− | *"severe mtDNA depletion with abolished oxidative phosphorylation"*; embryos *"die prior to embryonic day (E)10.5"* | Shows TFAM is essential; null alleles are incompatible with life, so patient alleles must be hypomorphic | Larsson et al. 1998, *Nat Genet* 18:231–236, **PMID 9500544** |
| Mouse, *Tfam*+/− | *"reduced mtDNA copy number and respiratory chain deficiency in heart"* (PMID 9500544); mtDNA released into the cytosol, cGAS–STING interferon priming | Partial-loss model | PMID 9500544; West 2015, [PMC4409480](https://pmc.ncbi.nlm.nih.gov/articles/PMC4409480/) |
| Mouse, heart/muscle conditional (Ckmm-Cre, Myh6-Cre) | Dilated cardiomyopathy, AV conduction block, death | Tissue-specific OXPHOS failure | [PMC16263](https://pmc.ncbi.nlm.nih.gov/articles/PMC16263); [PMC8285632](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285632) |
| Mouse, β-cell conditional | Diabetes around 5 weeks; islet mtDNA depletion | Mitochondrial diabetes | Silva et al. 2000, *Nat Genet* ([ng1100_336](https://www.nature.com/articles/ng1100_336)) |
| Mouse, skeletal muscle conditional | Ragged-red fibers, compensatory increase in mitochondrial mass, reduced force | Myopathy | Secondary abstract listing; primary paper not verified |
| Zebrafish *tfam* c.141_149del (in-frame), homozygous | *"recapitulate the mtDNA depletion and ovarian dysgenesis phenotypes observed in affected humans"* | Allelic (p.Arg232Cys) phenotype | PMID 34647195 |
| Patient fibroblasts (P178L, R232C) | Low TFAM protein, mtDNA depletion, fewer nucleoids, reduced respiration | Cellular disease model | PMID 27448789; 34647195 |
| In vitro reconstituted transcription with recombinant P178L | Defective initiation at HSP and LSP; DNA binding preserved | Mechanism | PMID 35716868 |

**Limitations of the models:**
- No hepatocyte-specific *Tfam* knockout or patient-allele knock-in (P178L) mouse modelling neonatal liver failure was found.
- No iPSC-derived hepatocyte or organoid model was found.

These are major gaps. Resources for further curation: MGI (*Tfam* alleles), ZFIN (ZDB-PUB-211015-18 records the Ullah zebrafish publication), IMSR.

---

### Key citations
- Stiles AR et al. 2016. *Mol Genet Metab* 119:91–99. **PMID 27448789**. Index family, P178L.
- Ullah F et al. 2021. *Hum Genet* 140:1733–1751. **PMID 34647195**. R232C; POI, seizures, ID, hearing loss; zebrafish.
- P178L impairs transcription initiation, 2022. **PMID 35716868**.
- Zhao et al. 2024. *Orphanet J Rare Dis* 19:486. PMC11668023 (PMID not retrieved). Liver transplant.
- Yu J et al. 2026. *Pediatrics* 157(6):e2025071481. **PMID 42082186**. TFAM + TJP2; cirrhosis and HCC.
- Che et al. 2024. *Front Surg*. **PMID 38432165**. Anesthesia for liver transplant in MTDPS; gene not confirmed.
- Larsson NG et al. 1998. *Nat Genet* 18:231–236. **PMID 9500544**. Tfam knockout mouse.
- West AP et al. 2015. *Nature* 520:553–557. PMC4409480 (PMID not retrieved). mtDNA stress and cGAS–STING.

**Gaps to close during curation:**
- verbatim abstract quotes from the full texts beyond the excerpts above;
- the patients' neurological findings;
- lactate values and liver histology;
- the Orphanet code;
- HPO, GO, CL, UBERON and NCIT IDs;
- gnomAD frequencies taken directly from gnomAD.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 6 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 4 |
| References weighed for topical relevance | 6 |
| On topic | 6 |
| Off topic | 0 |

6 of 10 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 3 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014943` (6 mentions) - the report calls it "MONDO"; MONDO calls it **mitochondrial DNA depletion syndrome 15 (hepatocerebral type)**
- `DOID:0080337` (1 mention) - the report calls it "Disease Ontology"; DOID calls it **mitochondrial DNA depletion syndrome 15**
- `MONDO:0018158` (1 mention) - the report calls it "search result; verify"; MONDO calls it **mitochondrial DNA depletion syndrome**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.