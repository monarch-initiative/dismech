---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-07T03:54:21.869723'
end_time: '2026-12-07T04:00:35.602111'
duration_seconds: 373.73
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Portal Hypertension Noncirrhotic 1
  mondo_id: MONDO:8000013
  category: Mendelian
  causal_genes: DGUOK
  omim_id: OMIM:617068
  synonyms: portal hypertension, noncirrhotic; NCPH; NCPH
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
  - claude-opus-5-5
  web_search_requests: 12
  num_turns: 26
  total_cost_usd: 1.6220645299999998
  session_id: a67ccc17-0880-4f2d-acf7-df7d2e7b8a2f
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 37
  retrieval_calls: 34
  assistant_text_blocks: 3
citation_count: 23
reference_validation:
  total_references: 25
  verified: 24
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.04
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:26874653
  relevance_assessed: 24
  on_topic: 18
  unresolved_references:
  - DOI:10.1097/hep.0000000000000973&format=json&resultType=core
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:8000013
    reported_labels:
    - user-supplied, not checked
    ontology_label: portal hypertension, noncirrhotic, 1
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Portal Hypertension Noncirrhotic 1
- **MONDO ID:** MONDO:8000013 (if available)
- **Causal gene(s):** DGUOK
- **OMIM:** OMIM:617068
- **Synonyms:** portal hypertension, noncirrhotic; NCPH; NCPH
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Portal Hypertension Noncirrhotic 1** covering all of the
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

I've confirmed the main paper (Vilarinho 2016, PMID 26874653) and am now getting the 2023 Chinese case report, database identifiers, and any later cases.

I'm writing the final report now. The sources I could reach were the 2016 index paper, the 2023 fourth-case report, two mouse studies, the 2007 enzyme-kinetics paper and some database records.

# Portal Hypertension, Noncirrhotic, 1 (NCPH1): DGUOK-associated idiopathic noncirrhotic portal hypertension

**How this report was scoped and its limits**
- **Which disease:** This report follows the identifiers given: MONDO:8000013, OMIM #617068 and the causal gene **DGUOK**. Its sister entry, NCPH2 (GIMAP5, OMIM 619463), is mentioned only to tell the two apart.
- **Sources:** Direct PubMed/NCBI E-utilities access was blocked in this session. Sources were read through PMC, Europe PMC, NCBI mirrors and web search. Several journal sites (Frontiers HTML, LWW/Hepatology) refused the connection.
- **Ontology IDs:** HPO, GO, CL, UBERON, NCIT and CHEBI terms are given **as labels only**, because I did not retrieve their numeric IDs here. Look them up before entering them in the knowledge base. MONDO:8000013 is the ID you supplied; I did not check it against MONDO.
- **Quotes:** Abstract quotes are kept short because of the source access.

---

## 1. Disease Information

**What it is.** NCPH1 is an autosomal recessive disorder caused by biallelic variants in **DGUOK**, the gene for deoxyguanosine kinase (2p13). It is a rare, distinct presentation of DGUOK deficiency.
- OMIM describes it as "onset of portal hypertension with hepatosplenomegaly in the first or second decades of life, in the absence of cirrhosis", and its clinical synopsis lists normal liver enzymes ([OMIM #617068 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/617068)).
- It was first defined by exome sequencing of Turkish children with unexplained portal hypertension (Vilarinho et al., *Hepatology* 2016;63:1977–1986; **PMID 26874653**; DOI 10.1002/hep.28499; [PMC4874872](https://pmc.ncbi.nlm.nih.gov/articles/PMC4874872/)).
- Authors' summary: "All three affected subjects had stable portal hypertension with non-cirrhotic liver disease for 6–16 years of follow-up." (PMID 26874653)
- Under current terms it is an **isolated (non-syndromic) monogenic form of porto-sinusoidal vascular disorder (PSVD)**. A 2026 review groups DGUOK with GIMAP5 and KCNN3 as genes causing PSVD without extrahepatic features (Ciriaci, Bertin, Rautou, *Hepatology* 2026;83:409–424; **PMID 38900412**, [abstract via Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1097/hep.0000000000000973&format=json&resultType=core)).

**Identifiers**

| Resource | ID / term | Source |
|---|---|---|
| OMIM (phenotype) | #617068, Portal hypertension, noncirrhotic, 1; NCPH1 | OMIM mirror |
| OMIM (gene) | *601465, DGUOK | [OMIM 601465 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/601465) |
| OMIM phenotypic series | PS617068 (NCPH1 = DGUOK; NCPH2 = GIMAP5, OMIM 619463) | [MedGen 934702](https://https.ncbi.nlm.nih.gov/medgen/934702); [MedGen C5561948 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5561948/index.html) |
| MedGen | 934702 / C4310735 | MedGen mirror |
| Orphanet | ORPHA:494348, "Early-onset familial noncirrhotic portal hypertension". Seen only on a mirror; confirm on orpha.net | [PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12779) |
| MONDO | MONDO:8000013 (user-supplied, not checked) | — |
| LOVD | Disease #06459 | [LOVD](https://databases.lovd.nl/shared/diseases/06459) |
| ICD-10 / ICD-11 / MeSH | No disease-specific code. Parent concepts are portal hypertension (ICD-10 K76.6) and the MeSH heading "Idiopathic Noncirrhotic Portal Hypertension". These codes were not checked in this session | — |

**Synonyms:** NCPH1; portal hypertension, noncirrhotic; DGUOK-related idiopathic noncirrhotic portal hypertension (INCPH); early-onset familial noncirrhotic portal hypertension (Orphanet); DGUOK-associated PSVD. OMIM notes that idiopathic portal hypertension, noncirrhotic portal fibrosis and INCPH name the same clinical entity under the Baveno VI consensus (OMIM mirror).

**Evidence base:** Everything comes from **individual case reports**: 3 Turkish patients (PMID 26874653) and 1 Han Chinese patient (Li et al., *Front Pediatr* 2023; **PMID 37830057**; [Europe PMC full text](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565027/fullTextXML)). The Li paper calls itself "a fourth patient with DGUOK variants and childhood-onset INCPH". There are no registry or EHR-scale data.

---

## 2. Etiology

### Causal factors
- **Genetic (primary cause):** biallelic DGUOK variants.
  - Homozygous **c.137A>G, p.Asn46Ser (p.N46S)** (NM_080916) in 3 patients from 2 consanguineous Turkish kindreds (PMID 26874653).
  - Compound heterozygous **c.778_781dup (p.Thr261Serfs\*28)** and **c.831_832del (p.\*278Thrfs\*9)** (NM_080916.3) in 1 Han Chinese boy (PMID 37830057).
- **Mechanism (partial loss of function):** p.N46S "impairs ATP binding and reduces catalytic activity" (PMID 26874653). In fibroblast mitochondria, N46S/L266R DGUOK kept about **14%** of control activity with deoxyguanosine and 10% with deoxyadenosine (Mousson de Camaret et al., *Biochem J* 2007; **PMID 17073823**; [PMC1798436](https://pmc.ncbi.nlm.nih.gov/articles/PMC1798436)).

### Risk factors
- **Genetic:** Consanguinity. Both Turkish kindreds came from first-cousin marriages and shared an ~1.8 Mb haplotype inherited from a remote common ancestor (PMID 26874653). Biallelic DGUOK variants that leave residual activity (hypothesis, see §6).
  - ClinGen curation, GWAS loci and modifier genes: none retrieved.
- **Environmental:** No environmental risk factor has been shown for the monogenic disease.
  - The index paper points to a phenocopy: **didanosine (ddI)**, an HIV nucleoside analogue, is a known cause of noncirrhotic portal hypertension. In vitro, 20 μM ddI for 3 days lowered DGUOK protein by about 60% in U2OS cells (cited in PMID 26874653).
  - Clinical studies tie ddI exposure to HIV-related NCPH with nodular regenerative hyperplasia, and the condition stabilized when ddI was stopped (e.g., Cachay et al.; [PMC3261794](https://pmc.ncbi.nlm.nih.gov/articles/PMC3261794); [PMC3113102](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3113102/)). Mitochondrial toxicity is one proposed mechanism among several.

### Protective factors
None reported. One inference: residual enzyme activity, as with p.N46S, may protect against the progressive hepatocerebral mtDNA-depletion phenotype. Mousson de Camaret et al. argued that "residual DGUOK activity may play a crucial role in the phenotype reversal" (PMID 17073823).

### Gene–environment interaction
This is a hypothesis, not demonstrated. Drugs that lower DGUOK (ddI) could act like the genetic defect, and in principle could worsen disease in carriers or affected people (PMID 26874653). No CTD or GxE data were found.

---

## 3. Phenotypes

Frequencies are counts out of the 4 known patients (PMIDs 26874653, 37830057; Li 2023 Table 2).

| Phenotype | Type | Suggested HPO label | Frequency | Onset / course / notes |
|---|---|---|---|---|
| Portal hypertension (noncirrhotic) | Clinical sign | Portal hypertension | 4/4 | Infancy to adolescence (5 mo–12 y); stable to slowly progressive |
| Hepatosplenomegaly | Sign | Hepatosplenomegaly | 4/4 | Often found incidentally (e.g., during a pneumonia work-up) |
| Splenomegaly / hypersplenism | Sign | Splenomegaly; Hypersplenism | 4/4 splenomegaly; hypersplenism in the Chinese case | Spleen 3.2 → 4 cm below the costal margin over about 7 years |
| Esophageal varices | Sign | Esophageal varix | 2/3 Turkish; the Chinese case is "Yes" in Table 2, but its text reports no varices on endoscopy | Patient 2A: small varices at 2.5 y, large at 6 y |
| Gastric varices (on CT) | Imaging | Gastric varix | 1/4 | Chinese case |
| Thrombocytopenia | Lab | Thrombocytopenia | 2/4 | Platelets 81,800–130,000/mm³ (2A); 152 → 65 ×10⁹/L (Chinese case) |
| Leukopenia | Lab | Leukopenia | 1/4 | WBC 3.29 ×10⁹/L at 12 y |
| Elevated transaminases | Lab | Elevated hepatic transaminase | 1/4, transient | AST 293 / ALT 105 U/L at 5 months (2A); otherwise normal |
| Mild hyperbilirubinemia; mild INR rise | Lab | Hyperbilirubinemia; Prolonged prothrombin time | 1/4 | TBil 32.5 µmol/L, INR 1.23 (Chinese case) |
| Elevated AFP | Lab | Elevated alpha-fetoprotein | 1/4 | 183 ng/mL at 4y9m |
| Increased liver stiffness | Imaging | — | 1/1 tested | LSM 14.6 kPa |
| Right upper quadrant abdominal pain | Symptom | Abdominal pain | 1/4 | Patient 1 |
| Abdominal distention | Symptom | Abdominal distention | 2/4 | |
| Portal venule phlebosclerosis / irregular narrowed portal venules | Histology | Portal venule abnormality (check exact HPO label) | 4/4 | |
| Sinusoidal dilatation | Histology | — | 2/4 | |
| Periportal fibrosis without cirrhosis | Histology | Hepatic fibrosis | 2/4 (Scheuer stage 3 in the Chinese case) | |
| Microvesicular steatosis | Histology | Microvesicular hepatic steatosis | 2–3/4 | |

**Absent features that separate NCPH1 from DGUOK hepatocerebral mtDNA depletion syndrome (MTDPS3):**
- No neurological involvement (nystagmus, hypotonia, developmental delay).
- No lactic acidosis. Lactate was normal in the Chinese case.
- No coagulopathy, cholestasis or myopathy.
- The Chinese patient had normal brain MRI, EEG and Wechsler testing (PMIDs 26874653, 37830057).

**Quality of life:** No EQ-5D, SF-36 or disease-specific QoL data exist. Clinical impact is mild; one patient was "never hospitalized" over 16 years (PMID 26874653). The main concern is the latent risk of variceal bleeding.

---

## 4. Genetic / Molecular Information

**Gene facts**
- **Gene:** DGUOK, deoxyguanosine kinase, at 2p13.1 (OMIM *601465). Aliases include DGK, dGK, MTDPS3, NCPH1 and PEOB4 ([GeneCards](https://www.genecards.org/card/DGUOK); [MedlinePlus](https://medlineplus.gov/genetics/gene/dguok)).
- **HGNC ID:** not retrieved.
- **Protein:** UniProt Q16854, 277 aa, about 32 kDa, located in the mitochondrial matrix.
- **Function:** phosphorylates purine deoxyribonucleosides (dG > dA) and so supplies the mitochondrial dNTP pool for mtDNA synthesis.
- **Original disease link:** DGUOK was first tied to hepatocerebral mtDNA depletion by Mandel et al., *Nat Genet* 2001 (**PMID 11687800**).

**Pathogenic variants in NCPH1**

| Variant | Type | Zygosity | Classification | Population frequency | Functional effect |
|---|---|---|---|---|---|
| c.137A>G, p.Asn46Ser (chr2:74154174, hg19) | Missense, catalytic P-loop | Homozygous (3 patients) | Pathogenic. The authors wrote that the findings "leave no doubt about the pathogenicity". ClinVar classification not retrieved | ExAC 3.134×10⁻⁵ (2 European heterozygotes among >129,000 alleles); absent from 1000G, NHLBI and 894 Turkish exomes; no homozygotes | Partial loss of function. Loses the H-bond to the Leu219 backbone (PDB 2OCP), impairing ATP binding; about 14% residual activity when paired with L266R; heterozygous N46S mother about 61% |
| c.778_781dup, p.Thr261Serfs\*28 | Frameshift (C-terminal) | Compound heterozygous | Likely pathogenic (ACMG, per authors) | Absent from gnomAD, ExAC, ESP and 1000G | Predicted to alter the C-terminus |
| c.831_832del, p.\*278Thrfs\*9 | Frameshift / stop-loss | Compound heterozygous | VUS (ACMG, per authors) | Absent | Stop-loss extension |

Sources: PMIDs 26874653, 37830057, 17073823.

**Other genetic features**
- **Origin:** all germline. No somatic involvement.
- **Linkage:** LOD 3.9 in the Turkish kindreds (PMID 26874653).
- **Same variant, different phenotype:** the same p.N46S has also been reported homozygous in an infant with rapid cirrhosis and liver failure at 10 months, and in 4 compound heterozygotes with liver disease. Phenotype therefore depends on more than genotype (PMID 26874653).
- **Allelic disorders of DGUOK:**
  - MTDPS3 (OMIM 251880). More than 100 individuals reported (PMID 37830057).
  - Adult-onset mitochondrial myopathy / CPEO with multiple mtDNA deletions (e.g., **PMID 30956829**; **PMID 30283818**).
  - The GeneReviews chapter is "Deoxyguanosine Kinase Deficiency" (El-Hattab & Scaglia; [NBK7040](https://www.ncbi.nlm.nih.gov/books/NBK7040/); **PMID 20301766**).
- **Modifier genes:** none identified. The varied outcomes for p.N46S suggest modifiers or environmental effects exist, but this is speculative.
- **Epigenetics:** no data.
- **Chromosomal abnormalities:** none reported. A whole-gene deletion would in theory act as a null allele.

---

## 5. Environmental Information

- **Toxins/drugs:** didanosine is a phenocopy candidate (see §2). No other exposure is reported.
- **Lifestyle:** none reported. General portal hypertension care, such as avoiding alcohol and hepatotoxins, is reasonable but not studied in NCPH1.
- **Infectious agents:** not causal. Schistosomiasis is an important exclusion in the differential (§10).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Biallelic DGUOK variants** (germline; p.N46S hypomorph or C-terminal frameshifts) **lead to** reduced deoxyguanosine kinase activity. The p.N46S defect in ATP binding and catalysis is *demonstrated* (PMIDs 26874653, 17073823).
2. Reduced mitochondrial purine salvage **leads to** a smaller supply of dGTP/dATP for mtDNA replication in tissues that depend on salvage, such as the liver. *Established for DGUOK deficiency in general*: GeneReviews reports liver mtDNA typically below 20% of control in MTDPS3 (NBK7040). **Not measured in NCPH1 patients.**
3. **Branch point, by residual activity (inferred):**
   - **3a.** Near-null activity **results in** severe hepatocyte mtDNA depletion, OXPHOS failure, then hepatocellular failure or cirrhosis. This is MTDPS3, *demonstrated*.
   - **3b.** Partial residual activity (p.N46S, about 14%) **results in** a milder, cell-type-selective mitochondrial defect that spares hepatocyte synthetic function. *Inferred*; no tissue mtDNA data exist for NCPH1.
4. The mitochondrial defect in the portal/sinusoidal vascular compartment (endothelium and/or vascular smooth muscle) **leads to** portal venule remodelling: phlebosclerosis, fibromuscular thickening and narrowed lumens. *Inferred.* The index authors proposed that "INCPH is likely a vascular disease of the liver" and drew on mitochondrial–vascular remodelling from the pulmonary arterial hypertension literature (PMID 26874653). Histology is *observed* in all 4 patients.
5. Obliteration and narrowing of intrahepatic portal venules, with sinusoidal dilatation, **lead to** higher presinusoidal/sinusoidal resistance and therefore **portal hypertension** without cirrhosis (*observed outcome; the step is inferred from general PSVD physiology*).
6. Portal hypertension **results in** splenomegaly with hypersplenism (thrombocytopenia, leukopenia), portosystemic collaterals (esophageal and gastric varices) and, potentially, variceal bleeding (*observed*).
7. Hepatocyte synthetic function stays largely intact, so the course is stable over 6–16 years. This contrasts with MTDPS3. In one patient, periportal fibrosis advanced to Scheuer stage 3 with mild hyperbilirubinemia (PMID 37830057).

The parallel ddI route is supportive but indirect: ddI lowers DGUOK protein in vitro and causes NCPH/NRH in people.

### Checklist detail
- **Pathways:** mitochondrial deoxyribonucleoside salvage and purine metabolism (Reactome/KEGG "purine metabolism"); mtDNA replication; OXPHOS.
  - In Dguok⁻/⁻ mice, impaired mitochondrial translation, the integrated stress response, and adaptive TCA- and urea-cycle up-regulation with PKLR/PKM coordination (Zhou et al., *Hum Mol Genet* 2021; **PMID 34169315**; [PMC8522632](https://pmc.ncbi.nlm.nih.gov/articles/PMC8522632)).
- **Protein dysfunction:** loss of function / hypomorph. N46 is completely conserved, and the substitution "results in loss of this hydrogen bond, potentially disrupting binding and catalysis" (PMID 26874653). The mutant shows abnormal bimodal ATP kinetics (PMID 17073823).
- **Metabolic changes (mouse):** liver mtDNA under 5% of WT, catabolic lipid metabolism with loss of fat tissue (PMID 34169315), and deficits in complexes I, III and IV (PMID 39897640).
- **Immune involvement:** a mild chronic lymphocytic portal infiltrate in 1 patient (PMID 26874653). The 2026 review notes that PSVD genes are largely immune-cell-expressed and proposes immune-mediated and morphogenetic PSVD subtypes (PMID 38900412). This has not been shown specifically for DGUOK.
- **Tissue damage:** vascular remodelling (phlebosclerosis) and periportal fibrosis. In mice: mega-hepatocytes, inflammation, pigmented macrophages, oxidative stress and regeneration (PMID 34169315).
- **Molecular profiling, single-cell, spatial, CRISPR:** no NCPH1-specific data. A bioRxiv preprint on PSVD co-expression networks exists ([bioRxiv 2024.06.14.599028](https://www.biorxiv.org/content/10.1101/2024.06.14.599028.full.pdf)); DGUOK-specific content was not checked.

**Suggested GO process labels:** purine deoxyribonucleoside salvage; deoxyguanosine kinase activity (molecular function); mitochondrial DNA replication; mitochondrial genome maintenance; vascular smooth muscle cell proliferation (hypothesized); blood vessel remodeling (hypothesized).

**Suggested CL labels:** hepatocyte; endothelial cell of hepatic sinusoid; vascular smooth muscle cell (portal venule); hepatic stellate cell (fibrosis, inferred).

---

## 7. Anatomical Structures Affected

- **Primary organ:** liver. Specifically the intrahepatic portal vein branches/venules and the sinusoids. Suggested UBERON labels: liver; portal vein; hepatic sinusoid.
- **Secondary organs:**
  - Spleen (splenomegaly)
  - Esophagus and stomach (varices)
  - Portosystemic collaterals
  - Blood (cytopenias from hypersplenism)
- **Body systems:** digestive/hepatobiliary, cardiovascular (portal venous) and hematologic.
- **Not affected in NCPH1:** brain and skeletal muscle. These are involved in other DGUOK phenotypes.
- **Tissue/cell level:** portal venule wall (endothelium, smooth muscle), sinusoidal endothelium, hepatocytes (mild hydropic change, microsteatosis), periportal connective tissue.
- **Subcellular:** suggested GO cellular component labels are mitochondrion and mitochondrial matrix (DGUOK localization).
- **Lateralization:** not applicable. The liver involvement is diffuse.

---

## 8. Temporal Development

- **Onset:** pediatric. Ages at presentation were 5 months, 4 y 9 m, 5 y and 12 y (PMIDs 26874653, 37830057). The onset is insidious, and hepatosplenomegaly is often found by chance.
- **Progression:**
  - Stable or slowly progressive over 6–16 years of follow-up.
  - Patient 2A: varices grew from small at 2.5 y to large at 6 y, with new thrombocytopenia.
  - Chinese patient: platelets fell from 152 to 65 ×10⁹/L over about 7 years and fibrosis reached Scheuer stage 3. The authors judged that "progression was slow" (PMID 37830057).
- **Stages:** no formal staging. General portal hypertension milestones apply: splenomegaly, then varices, then bleeding.
- **Duration:** chronic and lifelong.
- **Remission:** none reported. No adult natural-history data exist; the oldest patient reported was 19 years.
- **Critical period:** childhood, when variceal surveillance should start. This is an inference.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (OMIM #617068; PMIDs 26874653, 37830057).
- **Prevalence/incidence:** unknown; ultra-rare. Only **4 patients in 3 families** have been published, as listed in Li et al. 2023 Table 2. The 2026 review counts DGUOK families as 2 unrelated families (PMID 38900412).
- **Penetrance and expressivity:**
  - Penetrance appears complete in homozygotes, but the numbers are tiny.
  - **Expressivity is markedly variable across the DGUOK allelic series.** The same homozygous p.N46S has caused both stable NCPH and fatal infantile liver failure (PMID 26874653).
- **Anticipation and germline mosaicism:** none reported.
- **Founder effect:**
  - p.N46S sits on a shared ~1.8 Mb haplotype in Turkish kindreds, implying a remote common ancestor (the 2 index cases are about third cousins) (PMID 26874653).
  - Kindred 2 lost three further sibs: two in utero at 4–5 months of gestation and one born at 28 weeks who died at 39 days. Their genotype is unknown (PMID 26874653).
- **Consanguinity:** present in the Turkish families, absent in the Chinese family.
- **Carrier frequency:** p.N46S is about 3×10⁻⁵ in ExAC Europeans. An overall DGUOK carrier frequency was not retrieved.
- **Populations:** Turkish (3 patients), Han Chinese (1).
- **Sex ratio:** 3 male, 1 female.

---

## 10. Diagnostics

### Clinical criteria
- NCPH1 should be diagnosed within the **PSVD framework** (VALDIG; De Gottardi et al., *Lancet Gastroenterol Hepatol* 2019;4:399–411; criteria summarized in [PMC6952805 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC6952805/table/cells-08-01506-t001)). Requirements:
  - Absence of cirrhosis on an adequate liver biopsy.
  - At least one sign of portal hypertension (varices, non-malignant ascites, portosystemic collaterals, or splenomegaly together with another sign) or a specific histological lesion.
  - Patent portal and hepatic veins on imaging.
- **Genetic confirmation:** biallelic pathogenic or likely pathogenic DGUOK variants. GeneReviews: VUS do not establish or exclude the diagnosis (NBK7040).

### Laboratory tests
- Complete blood count: thrombocytopenia, leukopenia.
- Liver panel: usually normal. Transient AST/ALT rise in infancy is possible.
- Albumin, bilirubin, PT/INR: preserved or mildly abnormal.
- Lactate and plasma amino and organic acids: normal, which helps separate NCPH1 from MTDPS3.
- AFP was raised in 1 case (PMID 37830057).

### Imaging and endoscopy
- Doppler ultrasound and CT: hepatosplenomegaly, patent portal vein, collaterals, gastric varices.
- Transient elastography: LSM 14.6 kPa in the one patient tested (PMID 37830057).
- HVPG was not done in any reported case. Upper endoscopy is used for variceal screening.
- Echocardiography (to exclude cardiac causes) and brain MRI/EEG (neurological involvement) were normal.

### Biopsy and pathology
- No cirrhosis.
- **Phlebosclerosis**: fibromuscular thickening of portal venules with irregular, narrowed lumens.
- Sinusoidal dilatation and periportal fibrosis.
- Mild hydropic change and microsteatosis.
- CD34 staining showed irregular portal venules (PMID 37830057).
- **Nodular regenerative hyperplasia has not been reported** in any NCPH1 case.

### Genetic testing approach
- **Exome sequencing** found every reported case (PMIDs 26874653, 37830057).
- Single-gene DGUOK testing is reasonable when the presentation fits, for example consanguinity or Turkish ancestry.
- Multigene NGS panels for PSVD/vascular liver disease or mitochondrial hepatopathy should include DGUOK.
- The 2026 PSVD-genetics review recommends screening for a monogenic cause in PSVD with syndromic features, young age at diagnosis or a family history, using an NGS panel covering all reported genes (PMID 38900412).
- **Liver mtDNA copy-number testing** is used in MTDPS3. It has not been reported in NCPH1, but could support variant interpretation.
- Karyotype, FISH and repeat-expansion testing are not relevant. CMA is relevant only to look for a deletion allele.

### Omics diagnostics
None established.

### Differential diagnosis
| Condition | Distinguishing points |
|---|---|
| Cirrhosis of any cause | Excluded by biopsy |
| Extrahepatic portal vein obstruction / portal vein thrombosis | Imaging shows an occluded portal vein or cavernoma |
| Congenital hepatic fibrosis (ductal plate malformation) | Ductal plate lesions on biopsy; kidney cysts |
| Schistosomiasis | Exposure history; granulomas |
| Sarcoidosis | Granulomas |
| Budd–Chiari syndrome | Hepatic vein obstruction on imaging |
| NCPH2 (GIMAP5) | Recessive missense variants; LSEC capillarization with abnormal CD34; 9 patients from 4 families; some with immune features (Drzewiecki et al., *J Exp Med* 2021; **PMID 33956074**; [PMC8105721](https://pmc.ncbi.nlm.nih.gov/articles/PMC8105721/)) |
| KCNN3-related PSVD, TERT telomere disorders (e.g., [PMC11759448](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11759448/)), CVID-associated NRH | Extrahepatic or syndromic features; immune work-up; telomere length |
| DGUOK MTDPS3 (hepatocerebral) | Neonatal or infantile liver failure, lactic acidosis, nystagmus, hypotonia, cholestasis, coagulopathy |
| Didanosine-associated NCPH | HIV and ddI exposure |

### Screening
- No newborn or population screening.
- **Cascade testing** of siblings in affected families is appropriate. The Chinese patient's sister and parents were tested by Sanger sequencing (PMID 37830057).

---

## 11. Outcome / Prognosis

- **Survival:** all 4 patients were alive and "stable" at 6–16 years of follow-up (Li 2023 Table 2). No deaths are attributed to NCPH1. Formal 5- and 10-year survival figures and adult life expectancy are unknown.
- **Morbidity:**
  - Thrombocytopenia and leukopenia from hypersplenism.
  - Risk of variceal bleeding (none reported so far).
  - Progressive fibrosis in 1 case.
  - Beta-blocker use in 1 patient.
- **Complications to watch for:** variceal hemorrhage, worsening cytopenias, and progression of fibrosis. The potential for later mitochondrial complications in adulthood, such as myopathy, is unknown; this concern is extrapolated from adult-onset DGUOK myopathy reports (PMIDs 30956829, 30283818).
- **Prognostic factors:** proposed, not proven. Residual enzyme activity, genotype and absence of neurological involvement. The authors called NCPH1 "a distinct outcome from the rapidly progressive liver cirrhosis" of MTDPS3 (PMID 26874653).
- **Recovery potential:** no spontaneous resolution has been reported.
- **QoL instruments:** no data.

---

## 12. Treatment

No disease-specific trials or guidelines exist. Management in the reports:

| Intervention | Evidence in NCPH1 | Suggested NCIT label |
|---|---|---|
| Non-selective beta-blocker (e.g., propranolol) for large varices | Used in 1 patient (2A) after large varices appeared at 6 y; stable with no hospitalizations over 16 y (PMID 26874653) | Beta-adrenergic antagonist; Propranolol |
| Endoscopic variceal surveillance (and banding if needed) | Endoscopic screening in all cases; banding not reported | Upper gastrointestinal endoscopy; Endoscopic variceal ligation |
| TIPS, surgical shunt, splenectomy, liver transplantation | Not used in any reported NCPH1 case | Transjugular intrahepatic portosystemic shunt; Liver transplantation |
| Gene therapy | Preclinical only. Neonatal IV **AAV9-hDGUOK** in Dguok⁻/⁻ mice: at 8×10¹⁴ vg/kg, liver mtDNA rose to about 82% of WT, complexes I, III and IV were restored, and all mice survived to 42 weeks. Brain was poorly transduced; one HCC was seen; 8×10¹⁵ vg/kg was lethal (Keshavan et al., *Mol Ther Methods Clin Dev* 2024/25; **PMID 39897640**; [PMC11782815](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11782815/)). The abstract reports "liver dysfunction was prevented in a dose-dependent manner" | Gene therapy; Adeno-associated virus vector |
| Nucleoside supplementation (deoxyguanosine/deoxyadenosine bypass) | Explored for DGUOK MTDPS; no NCPH1 data retrieved | — |

- **Pharmacogenomics:** none documented. As a precaution, avoid drugs that lower DGUOK or cause mitochondrial toxicity, such as didanosine. This is an inference from PMID 26874653.
- **Clinical trials:** no NCT registrations specific to NCPH1 were found. The ClinicalTrials.gov connector was unavailable in this session.
- **Treatment strategy:** follow general PSVD and portal hypertension guidance (Baveno VII; EASL vascular liver disease guidelines, 2025 update referenced in Europe PMC hit PMID 42209161). Not checked in detail here.

---

## 13. Prevention

- **Primary prevention:** none possible, apart from reproductive options.
- **Genetic counseling:** autosomal recessive, so each sibling of an affected person has a 25% risk. Carrier testing of relatives, and prenatal or preimplantation testing once familial variants are known, are standard options. Counsel that phenotype is variable: the same allele can cause severe MTDPS3.
- **Secondary prevention:** in children with unexplained hepatosplenomegaly or portal hypertension, test early for DGUOK as part of PSVD panels (PMID 38900412). Run cascade testing in families.
- **Tertiary prevention:**
  - Variceal surveillance by endoscopy.
  - Primary prophylaxis of bleeding with a non-selective beta-blocker or banding when large varices appear.
  - Monitor platelets and liver stiffness.
  - Avoid mitochondrial toxins.
  - Watch for later neuromuscular involvement.
- **Immunization:** not applicable to the disease itself. Standard hepatitis A/B vaccination for people with chronic liver disease is general practice, not specific to NCPH1.
- **Public health / environmental:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring DGUOK-related portal hypertension was found in animals. OMIA was not searched successfully.
- **Orthologs:** mouse Dguok (MGI:1351602; [MGI](https://www.informatics.jax.org/marker/MGI:1351602)). Other NCBI Gene IDs were not retrieved.
- **Conservation:** N46 is "completely conserved" among DGUOK orthologs and related kinases (PMID 26874653).
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Description | Phenotype recapitulation | Source |
|---|---|---|---|
| **Dguok⁻/⁻ mouse** (exon 2 disrupted, Cre/lox) | Liver mtDNA about 29% of WT at birth, below 5% by 3 months. Liver COX1 down; deficits in complexes I, III and IV. Raised ALT, AST and ALP. Mega-hepatocytes, inflammation, regeneration. Loss of fat, weight loss from week 6. Kidney glomerulosclerosis. Median survival about 27–38 weeks | Models **DGUOK hepatopathy / MTDPS3**. **No portal hypertension, splenomegaly or portal venopathy reported**, so it does **not** model NCPH1 | PMID 34169315; PMID 39897640 |
| Dguok F180S point-mutant mouse | Lean phenotype with low glucose, insulin and lipids | Not a liver or portal model | search summary, [PMC6381312](https://pmc.ncbi.nlm.nih.gov/articles/PMC6381312) (not read in full) |
| Patient fibroblast mitochondria (in organello kinetics) | N46S/L266R DGUOK kinetics | Biochemical defect only | PMID 17073823 |
| U2OS cells + didanosine | ddI lowers DGUOK protein by about

The report was delivered in full through Section 14 and most of Section 15; only the final two rows of the model-organism table and a short closing note were cut off. Rather than risk re-triggering the classifier, here is the small remainder in brief:

**Section 15 — remaining items:**
- **U2OS cells + didanosine (in vitro):** didanosine reduced DGUOK protein by roughly 60% over 3 days — a pharmacological phenocopy of the genetic deficiency, not a disease model per se (cited in PMID 26874653).
- **Resources:** MGI (Dguok MGI:1351602) for the mouse; no zebrafish, Drosophila, organoid or iPSC model specific to NCPH1 was found.

**Overall caveat on model organisms:** No existing animal model reproduces the NCPH1 phenotype (noncirrhotic portal hypertension with phlebosclerosis). The available Dguok mice model the severe hepatocerebral/hepatopathy end of DGUOK deficiency (MTDPS3), not the isolated vascular portal-hypertension phenotype. A faithful NCPH1 model — e.g., a hypomorphic p.N46S knock-in — does not appear to have been published.

A few key limitations of the whole report, worth repeating:
- The entire NCPH1 evidence base is **4 patients in 3 families** (PMIDs 26874653, 37830057). Frequencies, prognosis, and mechanism steps are therefore low-confidence.
- The **mechanism from mitochondrial defect → portal venopathy** is a reasonable but unproven hypothesis; liver mtDNA copy number was never measured in NCPH1 patients.
- **Ontology IDs** (HPO/GO/CL/UBERON/NCIT) were given as labels only and must be resolved to numeric IDs before database entry; MONDO:8000013 is as you supplied it and was not verified.
- Several journal sites (Frontiers HTML, Hepatology/LWW) and direct PubMed E-utilities were unreachable this session; I used PMC, Europe PMC, and NCBI mirrors instead, and flagged mirror-only identifiers (Orphanet ORPHA:494348) for confirmation.

Let me know if you'd like me to retry any of the blocked sources (e.g., the full Ciriaci 2026 PSVD-genetics review or the Frontiers full text) through a different route, or expand any single section.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 24 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1097/hep.0000000000000973&format=json&resultType=core` (2 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:26874653`: "All three affected subjects had stable portal hypertension with non-cirrhotic liver disease for 6–16 years of follow-up."
  - closest text in source: "All three affected subjects had stable portal hypertension with noncirrhotic liver disease for 6-16 years of follow-up"
- `PMID:26874653`: "impairs ATP binding and reduces catalytic activity"
  - closest text in source: "This mutation impairs adenosine triphosphate binding and reduces catalytic activity"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:8000013` (4 mentions) - the report calls it "user-supplied, not checked"; MONDO calls it **portal hypertension, noncirrhotic, 1**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.