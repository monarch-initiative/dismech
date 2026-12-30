---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T16:55:04.201981'
end_time: '2026-12-30T17:03:41.204104'
duration_seconds: 517.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Severe Congenital Neutropenia 12, Autosomal Recessive
  mondo_id: MONDO:0980936
  category: Mendelian
  causal_genes: COPZ1
  omim_id: OMIM:621439
  synonyms: SCN12; COPZ1 deficiency; COPZ1-related severe congenital neutropenia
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
  - claude-opus-5-6
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 1.5758874649999997
  session_id: 9c33558a-1ede-4fe2-aa47-75b9e2bacd4c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 233
  retrieval_calls: 231
  assistant_text_blocks: 1
citation_count: 28
reference_validation:
  total_references: 19
  verified: 17
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.105
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:21595885
  - PMID:40242664
  quotes_not_checkable: 1
  relevance_assessed: 17
  on_topic: 10
  unresolved_references:
  - PMID:28951131
  - PMC:PMC10428277
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 80
  not_found: 0
  obsolete: 0
  unverifiable: 10
  confabulation_rate: 0.0
  labels_checked: 80
  labels_matching: 80
  not_configured: 3
  not_configured_terms:
  - DOID:0061352
  - Orphanet:42738
  - MGI:1929063
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Severe Congenital Neutropenia 12, Autosomal Recessive
- **MONDO ID:** MONDO:0980936 (if available)
- **Causal gene(s):** COPZ1
- **OMIM:** OMIM:621439
- **Synonyms:** SCN12; COPZ1 deficiency; COPZ1-related severe congenital neutropenia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Severe Congenital Neutropenia 12, Autosomal Recessive** covering all of the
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

# Severe Congenital Neutropenia 12, Autosomal Recessive (SCN12): Disease Characteristics Report

**Causal gene: *COPZ1***, HGNC:2243 (COPZ1), gene MIM 615472. The disease is MONDO:0980936 (neutropenia, severe congenital, 12, autosomal recessive), OMIM 621439. ([HGNC](https://rest.genenames.org/fetch/symbol/COPZ1), [OLS/MONDO](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0980936))

## Scope and evidence limits

- **One primary paper supports nearly everything here.** It is Borbaran Bravo et al., *Blood* 2025 May 15;145(20):2317-2335 (epub 8 Dec 2024), [PMID:39642330](https://pubmed.ncbi.nlm.nih.gov/39642330/), [PMC12782985](https://pmc.ncbi.nlm.nih.gov/articles/PMC12782985/). A PubMed search for "COPZ1 AND neutropenia" returned only this record.
- **The published clinical cohort is three patients from two families.** Percentages below are raw counts, not reliable frequencies.
- **Patients:** P1 and P2 are sisters with p.Gln141Ter. P3 is unrelated and has p.Gly132Arg.
- **Not read directly:** the OMIM entry, the *Blood* commentary, the ASH 2024 abstract and the paper's supplement were inaccessible or not retrieved. The main text was read through a page-extraction tool. Text in quotation marks is quoted; the rest is paraphrased.
- **General severe congenital neutropenia (SCN) data are labelled as such.** They are extrapolations, not SCN12 observations.

---

## 1. Disease Information

**Overview.** SCN12 is a very rare inherited bone marrow failure syndrome caused by homozygous *COPZ1* variants. *COPZ1* encodes the zeta-1 subunit of the COPI coatomer, which carries proteins from the Golgi back to the endoplasmic reticulum (ER). There are two reported presentations (PMID:39642330):

- **Truncating variant (syndromic):** "2 affected siblings with a stop-codon COPZ1 mutation suffered from CN that involves other hematologic lineages" and non-hematologic tissues.
- **Missense variant (blood-limited):** "the patient with a MS COPZ1 mutation had isolated neutropenia."

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0980936 (neutropenia, severe congenital, 12, autosomal recessive) |
| MONDO parent | MONDO:0018542 (severe congenital neutropenia) |
| OMIM phenotype / gene | 621439 / 615472 |
| UMLS / MedGen | C6065938 / 1896167 |
| Disease Ontology | DOID:0061352 ([ZFIN](https://zfin.org/ZDB-GENE-000406-6)) |
| Orphanet | No SCN12-specific code found; the MONDO parent maps to Orphanet:42738 |
| ICD-10/ICD-11, MeSH | No disease-specific code retrieved |

**Synonyms.** SCN12; neutropenia, severe congenital, 12, autosomal recessive; COPZ1 deficiency; COPZ1-related severe congenital neutropenia. MONDO lists no synonyms.

**Source of information.** Individual patient reports plus laboratory models. OMIM, UniProt, MONDO and ClinVar entries derive largely from the same paper.

---

## 2. Etiology

- **Primary cause:** germline biallelic *COPZ1* variants (human clinical and functional evidence, PMID:39642330).
- **Genetic risk factor:** inheriting two pathogenic alleles. No susceptibility loci or modifiers have been established in patients.
- **Consanguinity:** both families were reported as nonconsanguineous, although all three patients were homozygous.
- **Environmental risk factors:** none reported as causes.
- **Protective factors:** none shown in humans. *COPZ2*, the paralog, rescues mutant cells experimentally, which makes it a candidate modifier (inference).
- **Gene-environment interaction:** no formal studies. P3 had cold-associated perniosis, which suggests a cold-triggered skin feature in one patient.

---

## 3. Phenotypes

All data are from PMID:39642330 unless noted. Onset is neonatal or in infancy. All three patients are female.

### Hematologic and immunologic

| Phenotype | HPO term | P1 | P2 | P3 | Count |
|---|---|---|---|---|---|
| Severe neutropenia (ANC before G-CSF, per µL) | HP:0001875 (Decreased total neutrophil count) | 440 | 196 | 400 | 3/3 |
| Lymphopenia | HP:0001888 (Decreased total lymphocyte count) | Yes | Yes | No | 2/3 |
| Anemia | HP:0001903 (Anemia) | Yes (Hb 86 g/L) | Yes (Hb 61 g/L) | No (Hb 115 g/L) | 2/3 |
| Autoimmune hemolytic anemia | HP:0001890 (Autoimmune hemolytic anemia) | Two episodes | Not reported | Not reported | 1/3 |
| Thrombocytopenia | HP:0001873 (Thrombocytopenia) | Yes | Episodic | No | 2/3 |
| Raised IgG | HP:0003237 (Increased circulating IgG concentration) | 40.7 g/L | 24.8 g/L | No (8.39 g/L) | 2/3 |
| Low MCV | HP:0025066 (Decreased mean corpuscular volume) | – | – | 73.3 fL | 1/3 |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | Yes | Not reported | Not reported | 1/3 |

A separate Russian series independently describes hypergammaglobulinemia and lymphoproliferation in the two siblings ([Deordieva et al. 2025, DOI 10.24287/j.1043](https://hemoncim.com/jour/article/view/1043)). P1 also had an IgE of 4500 in the diagnostic table, HP:0003212 (Increased circulating IgE concentration).

### Infections

| Phenotype | HPO term | Patients |
|---|---|---|
| Recurrent bacterial infections | HP:0002718 (Recurrent bacterial infections) | 3/3 |
| Sepsis | HP:0100806 (Sepsis) | P1, P2 |
| Bacteremia | HP:0031864 (Bacteremia) | P3 |
| Recurrent pneumonia | HP:0006532 (Recurrent pneumonia) | P1; P2 had pneumonia |
| Recurrent bronchitis | HP:0002837 (Recurrent bronchitis) | P1 |
| Otitis | HP:0000403 (Recurrent otitis media), closest term | P1 (purulent), P3 |
| Splenic microabscesses | HP:0025059 (Splenic abscess) | P1 |
| Furuncle | HP:0020083 (Furuncle) | P1 |
| Mucosal candidiasis | No suitable general term found | P1 |
| Meningitis | HP:0001287 (Meningitis) | P2 |
| Osteomyelitis (right iliac bone) | HP:0002754 (Osteomyelitis) | P2 |
| Enterocolitis | HP:0004387 (Enterocolitis) | P2 |
| *S. aureus* facial cellulitis | HP:0100658 (Cellulitis) | P3 |
| Stomatitis | HP:0010280 (Stomatitis) | 3/3 |
| Gingivitis | HP:0000230 (Gingivitis) | 3/3 (gingivostomatitis in P3) |

Viral infections included HSV in P2 and EBV in P3.

### Neurologic, skeletal, skin and sensory

| Phenotype | HPO term | Patients |
|---|---|---|
| Atypical autism | HP:0000717 (Autism) | P1, P2 |
| Intellectual disability | HP:0001249 (Intellectual disability) | P1, P2 |
| Right sensorineural hearing loss (chronic) | HP:0000407 (Sensorineural hearing impairment) | P2 |
| Myopia | HP:0000545 (Myopia) | P2 |
| S-shaped scoliosis, grade III–IV | HP:0002650 (Scoliosis) | P1 |
| Foot deformity | HP:0001762 (Talipes equinovarus) for P2 "clubfoot" | P1 (bilateral varus feet), P2 |
| Connective tissue dysplasia | HP:0003549 (Abnormality of connective tissue) | P2 |
| Atopic dermatitis | HP:0001047 (Atopic dermatitis) | P1, P2 |
| Perniosis of the thighs | HP:0009710 (Chilblains) | P3 |
| Cold panniculitis | HP:0012490 (Panniculitis) | P3 (table wording) |

Chronic fibrous pulpitis was recorded in P1 and P2.

**Severity and progression.** Neutropenia is severe at baseline but corrected with G-CSF in all three. In P2, the non-blood features were still listed 11 years after a successful transplant.

**Quality of life.** No EQ-5D, SF-36 or similar data exist. Likely burdens are recurrent infection, daily injections and, in the truncating form, lifelong neurodevelopmental, hearing and orthopedic disability (inference).

**Source inconsistencies to note when curating**
- P2's feet are "clubfoot" in the text but planovalgus in Table 1.
- ANC values differ between tables. P1 is 440/µL in Table 1 but 0.99 × 10⁹/L in Table 2.
- Ages differ between text (21, 13, 11 years) and Table 1 "last follow-up" (17, 11, 9 years).
- P3's age at diagnosis is 34 months in Table 1 and 3 years in the text.

---

## 4. Genetic/Molecular Information

**Gene.** *COPZ1* is at 12q13.13. Identifiers are NCBI Gene 22818, Ensembl ENSG00000111481, UniProt P61923 and MANE Select transcript NM_016057.3 ([HGNC](https://rest.genenames.org/fetch/symbol/COPZ1)). The protein has 177 amino acids ([UniProt](https://rest.uniprot.org/uniprotkb/P61923.txt)).

**Variants reported**

| Variant (NM_016057) | Type | Evidence | Classification |
|---|---|---|---|
| c.421C>T, p.Gln141Ter | Nonsense | Homozygous in P1 and P2 | ClinVar [4537445](https://www.ncbi.nlm.nih.gov/clinvar/variation/4537445/): Pathogenic, no assertion criteria. UniProt: likely pathogenic |
| c.394G>C, p.Gly132Arg (rs1229660782) | Missense | Homozygous in P3 | ClinVar [4537446](https://www.ncbi.nlm.nih.gov/clinvar/variation/4537446/): Pathogenic, no assertion criteria. UniProt: likely pathogenic |
| c.418dup, p.Gln140fs | Frameshift | One affected individual tested by exome (3billion); zygosity and phenotype not retrieved | ClinVar [4854343](https://www.ncbi.nlm.nih.gov/clinvar/variation/4854343/): conflicting. 3billion Pathogenic (2025); Blueprint Genetics uncertain significance (2018) |

- **Possible fourth patient.** The c.418dup submission lists SCN12 with affected status "yes". It is a database entry, not a published case.
- **Nomenclature error.** The paper's Figure 1 legend gives c.445C>T for p.Gln141Ter. The text, Table 1 and the Russian series all give c.421C>T, which matches codon 141.
- **Population frequency.** For c.394G>C, dbSNP lists 8/1,400,254 alleles in gnomAD v4 exomes and 1/149,204 in genomes ([rs1229660782](https://www.ncbi.nlm.nih.gov/snp/rs1229660782)). No frequency was retrieved for c.421C>T.
- **ClinVar total.** There are 50 *COPZ1* records, of which 3 match neutropenia.
- **Origin.** The variants are treated as germline with recessive inheritance. No somatic role in SCN12 is described.

**Functional consequence**
- *p.Gln141Ter:* a truncated protein is still made. It "was predicted to display diminished interaction with its COPI complex partner, COPG1". This fits partial loss of function.
- *p.Gly132Arg:* modelling found no difference in COPG1 binding, although most prediction algorithms called the variant damaging. The effect appears hypomorphic (inference).

**Modifier genes.** None proven. *COPZ2*, HGNC:19356 (COPZ2), is a candidate.

**Epigenetic information and chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none known to cause or modify the disease. Cold exposure was associated with skin lesions in P3.
- **Infectious agents:** these are complications, not causes. Named agents are *Staphylococcus aureus*, HSV and EBV, plus mucosal candidiasis.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *COPZ1* variants** lead to a truncated (p.Gln141Ter) or substituted (p.Gly132Arg) zeta-1 COPI subunit. *Demonstrated in patients.*
2. **Truncation removes the last C-terminal helix**, which results in weaker binding to COPG1. *Predicted by structural modelling; not shown for the missense protein.*
3. **Impaired COPI function** causes a "block in retrograde protein transport from the Golgi apparatus to the endoplasmic reticulum (ER)". *Demonstrated in truncated-COPZ1 fibroblasts using cholera toxin B. Missense fibroblasts were not available.*
4. **The trafficking block then branches:**
   - **4a. STING/interferon branch.** Failed retrieval is proposed to trap STING in the Golgi, which leads to interferon-stimulated gene (ISG) expression. *ISG induction is demonstrated. STING trapping is inferred:* "COPZ1-mutant cells may also accumulate STING in the Golgi and activate ISGs, ultimately leading to reduced granulopoiesis."
   - **4b. G-CSF receptor branch.** Mutant progenitors show reduced JAK/STAT signaling, *CEBPE* expression and G-CSFR signaling. *Demonstrated; the link to step 3 is inferred.*
   - **4c. Hypoxia/metabolic branch.** Hypoxia-responsive pathways fall while oxidative phosphorylation and reactive oxygen species (ROS) rise. *Demonstrated in cell models.*
5. **4b may feed 4c.** The authors suggest "disruption of the G-CSFR signaling by COPZ1 mutations may attenuate the HIF1α pathway." *Inferred.* They also suggest STAT suppression may follow STING activation. *Inferred.*
6. **These changes result in impaired granulocytic differentiation** of CD34+ progenitors. *Demonstrated in human CD34+ cells, iPSCs and zebrafish.*
7. **Impaired differentiation leads to severe neutropenia**, which causes recurrent bacterial infection. *Demonstrated clinically.*
8. **Parallel branch for the truncating variant:** COPI dysfunction in other tissues is presumed to cause cytopenias, neurodevelopmental, skeletal, skin and hearing features. *Inferred. Persistence of non-blood features after transplant supports a non-hematopoietic origin.*

**Rescue evidence for causality.** "treatment with the small molecule HIF1α stabilizer IOX2 or transduction of cells with COPZ2" restored defective granulopoiesis in *COPZ1*-mutated CD34+ cells. This places HIF1α loss and COPZ dosage upstream of the differentiation defect.

### Supporting detail

| Topic | Finding | Evidence type |
|---|---|---|
| Differentiation | "Human CD34+ cells with TR or MS COPZ1 had significantly impaired granulocytic differentiation" | In vitro, human |
| Colony assays | CFU-G reduced in truncated and missense CD34+ cells; CFU-G and CFU-GM reduced and CFU-M increased in truncated iPSCs | In vitro, human |
| Signaling | "TR COPZ1 downregulated JAK/STAT/CEBPE/G-CSFR signaling and hypoxia-responsive pathways" | In vitro |
| Receptor | Surface G-CSFR reduced with truncated but not missense COPZ1 | In vitro |
| Interferon | *ISG15*, *IFIT1*, *IFNB1*, *MX1*, *USP18* and *TNF* raised | RNA-seq |
| Dose effect | "MS COPZ1 deregulated interferon and JAK/STAT signaling but less than the TR protein." | In vitro |
| ROS | "markedly elevated ROS levels in NB4 and HL-60 cell lines expressing COPZ1-TR" | In vitro |
| ER stress | "we examined the UPR in COPZ1-TR cells, but the UPR was not activated." | In vitro (data not shown) |
| Phosphoproteomics (DigiWest) | G-CSF-triggered JAK2, pSTAT3 and pAkt reduced with both variants; STAT5 and C/EBPα/β also reduced with truncation | In vitro, two donors |
| Transcriptomics | 1,397 differentially expressed genes with truncation. The missense set was much smaller, and 26 of its 35 genes were shared | In vitro |

**Support from related COPI disorders**
- In COPA disease, "mutant COPA was associated with an accumulation of ER-resident STING at the Golgi" ([PMID:32725128](https://pubmed.ncbi.nlm.nih.gov/32725128/)).
- With disease-causing α-COP variants, "STING cannot be retrieved back to the ER from the Golgi" ([PMID:33397928](https://pubmed.ncbi.nlm.nih.gov/33397928/)).

**A contrast with cancer cells.** *COPZ1* knockdown in thyroid tumor cells "causes abortive autophagy, endoplasmic reticulum stress, unfolded protein response and apoptosis" ([PMID:28951131](https://pubmed.ncbi.nlm.nih.gov/28951131/)). In lung adenocarcinoma cells it raised ROS, Fe²⁺ and lipid peroxidation through NCOA4-mediated ferritinophagy ([PMID:39181476](https://pubmed.ncbi.nlm.nih.gov/39181476/)). These are acute depletion models. They should not be read as SCN12 mechanisms, particularly because the UPR was not activated in patient-variant cells.

**Not available:** disease-specific metabolomics, lipidomics, epigenomics, single-cell or spatial data. No patient-blood interferon signature was found in the text read.

### Ontology terms

- **Processes:** GO:0006890 (retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum); GO:0030223 (neutrophil differentiation); GO:0030851 (granulocyte differentiation); GO:0038158 (granulocyte colony-stimulating factor signaling pathway); GO:0007259 (cell surface receptor signaling pathway via JAK-STAT); GO:0140896 (cGAS/STING signaling pathway); GO:0060337 (type I interferon-mediated signaling pathway); GO:0001666 (response to hypoxia); GO:0006119 (oxidative phosphorylation); GO:0072593 (reactive oxygen species metabolic process)
- **Cells:** CL:0000775 (neutrophil); CL:0000557 (granulocyte monocyte progenitor cell); CL:0000037 (hematopoietic stem cell); CL:0000235 (macrophage)
- **Chemical:** CHEBI:26523 (reactive oxygen species). No CHEBI entry was found for IOX2.
- **Genes:** HGNC:2236 (COPG1); HGNC:19356 (COPZ2); HGNC:2439 (CSF3R); HGNC:1836 (CEBPE); HGNC:27962 (STING1); HGNC:4910 (HIF1A)

---

## 7. Anatomical Structures Affected

| Level | Structure | Basis |
|---|---|---|
| Primary organ | UBERON:0002371 (bone marrow) | All patients |
| Primary tissue | UBERON:0000178 (blood) | All patients |
| Secondary | UBERON:0002106 (spleen) | P1: splenomegaly, microabscesses |
| Secondary | UBERON:0002097 (skin of body) | Dermatitis, infections, perniosis |
| Secondary | UBERON:0000167 (oral cavity) | Stomatitis, gingivitis |
| Secondary | UBERON:0000955 (brain) | Autism, intellectual disability (truncating) |
| Secondary | UBERON:0001846 (internal ear) | P2: right-sided hearing loss |
| Secondary | UBERON:0001130 (vertebral column) | P1: scoliosis |

- **Cell types:** CL:0000775 (neutrophil) is the main target. CL:0000084 (T cell), CL:0000236 (B cell) and CL:0000623 (natural killer cell) were counted. T-cell numbers were below range in P1 and P2.
- **Subcellular sites:** GO:0000139 (Golgi membrane); GO:0030126 (COPI vesicle coat); GO:0030663 (COPI-coated vesicle membrane). UniProt places the protein in the cytoplasm and on Golgi and COPI-vesicle membranes.
- **Lateralization:** hearing loss was unilateral (right) in P2. P1's varus feet were bilateral.

---

## 8. Temporal Development

| | P1 | P2 | P3 |
|---|---|---|---|
| First manifestation | Severe infections from 1 month | Cytopenias from day 2 | Infections from 4 months; neutropenia from 8 months |
| Diagnosis | 1 month | 9 days | 34 months |
| G-CSF start | 7 months | 4 months | Not clearly stated |

- **Onset:** congenital to infantile, earlier in the truncating form.
- **Course:** chronic and lifelong unless hematopoiesis is replaced. No formal staging exists.
- **Remission:** treatment-induced only. No spontaneous remission is reported.
- **Critical period:** early infancy, when severe infections began (inference).

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** unknown. A paper published in January 2026 states that only 3 patients are known worldwide, 2 of them followed at its Russian center ([DOI 10.24287/j.1043](https://hemoncim.com/jour/article/view/1043)).
- **Share of congenital neutropenia:** 2 of 178 children (about 1%) in that cohort, and both are siblings. *SBDS* (38%) and *ELANE* (28%) dominated.
- **Context for all congenital neutropenia:** "the minimal prevalence of congenital neutropenia appears to be 6 cases per million inhabitants" (Donadieu 2011, [PMID:21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/)).
- **Penetrance:** all three published homozygotes are affected. Formal estimates are impossible.
- **Expressivity:** differs by genotype. The truncating form is syndromic and the missense form is mostly limited to neutropenia.
- **Carrier status:** the parents are described as healthy. For c.394G>C alone, gnomAD counts imply roughly 1 carrier in 86,000 people (my calculation).
- **Geography:** families from Russia (p.Gln141Ter) and Portugal (p.Gly132Arg), both described as White.
- **Founder effect:** not established.
- **Sex ratio:** 3 of 3 are female. The sample is too small to interpret, and an autosomal gene gives no reason to expect bias.
- **Anticipation and germline mosaicism:** not reported.

---

## 10. Diagnostics

**Laboratory tests**
- Serial full blood counts with differential. Look for ANC below 500/µL, with or without anemia, thrombocytopenia and lymphopenia.
- Immunoglobulins and lymphocyte subsets. Raised IgG with low T cells was seen in the truncating form.
- Hemolysis work-up if anemia is present, given P1's autoimmune hemolytic anemia.

**Bone marrow** (NCIT:C15644 (Bone Marrow Aspiration))
- Table 1 records no maturation arrest in any of the three patients. **Its absence therefore should not exclude SCN12.**
- P3's marrow showed "low cellularity with trilinear hematopoietic representation, no excess blasts, and no fibrosis".

**Genetic testing**
- *Exome sequencing* (NCIT:C101295 (Whole Exome Sequencing)) identified both published families.
- *Gene panels:* older neutropenia panels may omit *COPZ1*, since the disease was described only in 2024–2025. The Russian series notes it was absent from the 2023 classification. Reanalysis of earlier negative exomes is reasonable (inference).
- *Genome sequencing:* could detect non-coding or structural variants, but no such SCN12 case exists.
- *Single-gene testing:* suited to known familial variants.
- *Microarray, karyotype, FISH, mitochondrial and repeat testing:* no role in confirming SCN12 is described. Marrow cytogenetics are relevant to surveillance for myelodysplasia.

**Functional tests (research only).** Golgi-to-ER transport assay in fibroblasts, CFU-G assay and ISG expression. No validated clinical biomarker exists.

**Diagnostic criteria.** None specific to SCN12. General European diagnostic guidance is available ([PMID:37008163](https://pubmed.ncbi.nlm.nih.gov/37008163/)).

**Differential diagnosis**

| Condition | Gene | Distinguishing point |
|---|---|---|
| Common congenital neutropenias | *ELANE*, *SBDS*, *GATA2*, *CXCR4* | Most frequent causes in the Russian cohort; separated by sequencing |
| MONDO:0012548 (Kostmann syndrome) | HGNC:16915 (HAX1) | Another recessive form; sequencing needed |
| JAGN1-related neutropenia | HGNC:26926 (JAGN1) | Another recessive trafficking-related form; JAGN1 did not co-precipitate with COPZ1 |
| COPG1 deficiency | HGNC:2236 (COPG1) | "Five siblings with persistent bacterial and viral infections and defective humoral and cellular immunity" ([PMID:33529166](https://pubmed.ncbi.nlm.nih.gov/33529166/)) |
| COPB1 deficiency | *COPB1* | Early cataracts and developmental delay; neutropenia and lymphopenia also reported ([PMID:41676145](https://pubmed.ncbi.nlm.nih.gov/41676145/), [PMID:33632302](https://pubmed.ncbi.nlm.nih.gov/33632302/)) |
| MONDO:0014629 (autoimmune interstitial lung disease-arthritis syndrome) | HGNC:2230 (COPA) | Heterozygous missense variants with interferon signaling (PMID:32725128) |
| ARCN1 syndrome | *ARCN1* | Heterozygous; craniofacial syndrome ([PMID:27476655](https://pubmed.ncbi.nlm.nih.gov/27476655/)) |

**Screening.** No newborn screening program was identified. Cascade testing of siblings is appropriate once familial variants are known.

---

## 11. Outcome/Prognosis

**SCN12-specific**
- All three published patients were alive at last follow-up, aged 9 to 17 years in Table 1.
- No myelodysplastic syndrome (MDS) or acute myeloid leukemia (AML) was described in the text read. Three patients cannot establish that the risk is low.
- P2 had "full donor chimerism, complete immune reconstitution, and resolution of cytopenias" 11 years after transplant.
- Non-blood features persisted in P2 after transplant.
- Survival rates, life expectancy and mortality are unknown.

**General SCN data (extrapolation)**

| Outcome | Figure | Source |
|---|---|---|
| Sepsis mortality on G-CSF | "stable at 0.9% per year" | [PMID:16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/), 374 patients |
| 10-year cumulative incidence | 21% MDS/AML; 8% sepsis death | PMID:16497969 |
| 10-year incidence, less G-CSF-responsive | 40% MDS/AML; 14% sepsis death | PMID:16497969 |
| 10-year incidence, more responsive | 11% MDS/AML; 4% sepsis death | PMID:16497969 |
| Long-term annual MDS/AML risk | Plateau at 2.3% per year after 10 years | [PMID:20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/) |

**Prognostic factors.** Genotype is the clearest signal in SCN12: truncating disease is more severe than missense disease. G-CSF responsiveness matters across SCN generally. No SCN12 prognostic biomarker exists.

---

## 12. Treatment

### Given to SCN12 patients

| Treatment | NCIT term | Detail |
|---|---|---|
| Recombinant G-CSF | NCIT:C1474 (Filgrastim), if that product is used; the paper says "rhG-CSF" | P1: 10 µg/kg/day, ANC 440→2,620/µL. P2: 30 µg/kg/day, ANC 196→1,320/µL. P3: about 4–5 µg/kg/day, ANC 400→1,700/µL |
| Allogeneic transplant | NCIT:C46089 (Allogeneic Hematopoietic Stem Cell Transplantation) | P2 at 12 months, unrelated HLA-compatible donor, TCRαβ/CD19 depletion, done "Due to her severe condition" |
| Immunoglobulin replacement | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | P2 |
| Transfusions | No exact general term found | P1, multiple |

**Response.** G-CSF raised the ANC above 1,000/µL in 3 of 3 patients. P2 needed a high dose.

### General SCN guidance (extrapolation)

- **G-CSF:** the 2025 European consensus "recommends the use of G‐CSF in severe CN and in CyN" ([PMID:40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/)). A search summary of the guideline gives a standard starting dose of 5 µg/kg/day.
- **Transplant:** the same guideline calls it "the only current curative procedure for specific CN patients". Registry authors state "In less-responsive SCN patients, early hematopoietic stem cell transplantation may be a rational option." Dose thresholds vary between sources, from above 5 to above 20 µg/kg/day.
- **Transplant outcomes:** in 136 European patients, "The 3-year overall survival (OS) was 82%, and transplant-related mortality (TRM) was 17%." Graft failure was 10% and grade 2–4 acute GVHD was 21% ([PMID:26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/)).

### Experimental

- **IOX2 (HIF1α stabilizer):** partly restored neutrophils and restored CFU-G in edited cells. In marrow CD34+ cells from a missense-variant patient, the authors "detected a doubling of CFU-G numbers compared with DMSO-treated control". This is preclinical only. No evidence was found of any HIF stabilizer being given to an SCN12 patient.
- **COPZ2 induction or gene transfer:** "we found an increase in mature neutrophil numbers upon transgene expression of COPZ1 or COPZ2". Gene therapy, NCIT:C15238 (Gene Therapy), remains conceptual.
- **STING or JAK inhibition:** no SCN12 data. JAK inhibition could be counterproductive because JAK/STAT signaling is already reduced (inference).
- **Clinical trials:** ClinicalTrials.gov was not queried directly, and general searches surfaced no SCN12 trial.

### Supportive care

Prompt treatment of infection, dental care, hearing support (NCIT:C183182 (Hearing Aid)), orthopedic review and developmental therapies follow from the phenotype. None has been studied in SCN12. No pharmacogenomic data exist.

### Suggested strategy (inference from the three cases and general SCN practice)

1. Start G-CSF and titrate to clinical and ANC response.
2. For missense disease with a low-dose response, continue G-CSF with surveillance.
3. For truncating disease with multilineage cytopenia or a high G-CSF need, consider early transplant assessment.
4. Counsel families that transplant corrected blood and immune disease in P2 but did not resolve her neurodevelopmental, hearing or skeletal features.

---

## 13. Prevention

- **Primary:** no way to prevent the disease in an affected genotype. Reproductive options after variant identification include prenatal and preimplantation testing.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Carrier parents have a 25% recurrence risk per pregnancy under standard recessive inheritance.
- **Secondary:** early blood counts and targeted testing in newborn siblings.
- **Tertiary:** G-CSF to reduce infection, oral care, and surveillance for MDS/AML. No SCN12-specific surveillance interval was found.
- **Antibiotic prophylaxis:** NCIT:C51993 (Antibiotic Prophylaxis). A summary of the 2025 European guideline indicates it advises against routine prophylaxis in neutropenia. I could not verify the exact wording.
- **Immunization:** NCIT:C15346 (Vaccination). No SCN12 data. Lymphopenia in truncating disease warrants immunology review before live vaccines (inference consistent with the guideline summary).
- **Public health, behavioral and environmental measures:** not applicable as causes are genetic. Avoiding cold may help patients with perniosis (inference).

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring *COPZ1* neutropenia in animals was found. OMIA was not queried directly.
- **Breed, zoonotic potential and transmission:** not applicable.

| Species | Gene ID | Source |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | *COPZ1*, 22818 | HGNC |
| NCBITaxon:10090 (Mus musculus) | *Copz1*, 56447 (MGI:1929063) | [MGI](https://www.informatics.jax.org/marker/MGI:1929063) |
| NCBITaxon:7955 (Danio rerio) | *copz1*, 57970 | [ZFIN](https://zfin.org/ZDB-GENE-000406-6) |

**Conservation.** Both disease variants lie in a region highly conserved among vertebrates. Structural modelling used the bovine COPZ1:COPG1 crystal structure (99% and 97% identity).

---

## 15. Model Organisms

### Zebrafish *copz1* truncation (CRISPR/Cas9), PMID:39642330

- **Design:** fish "endogenously expressed Copz1-TR at a similar position as patients' specific mutation".
- **Neutrophils:** "neutrophil numbers were significantly reduced at 2 dpf in Copz1-TR zebrafish embryos compared with wild-type littermates".
- **Other lineages:** macrophages were reduced. Stem cell, early myeloid and erythroid markers were unchanged.
- **Skeleton:** "malformation in the vertebral column in 3 of 3 adult (30 dpf) larvae examined". Craniofacial cartilage was normal.
- **Drug response:** IOX2 at 10 µM restored neutrophils.
- **Recapitulates:** neutropenia and possibly the spinal phenotype seen in P1.
- **Not captured or not reported:** neurodevelopmental features, autoimmunity, lymphopenia and infection susceptibility. Reduced macrophages have no reported patient counterpart.

### Human cell models (same study)

| Model | Use | Limitation |
|---|---|---|
| Edited cord-blood CD34+ cells | Differentiation, signaling, rescue | Mixed edits, few donors |
| Edited iPSCs | Staged myeloid differentiation; neutrophils reduced | In vitro only |
| Patient fibroblasts (truncating) | Golgi-to-ER transport | No missense line |
| Patient marrow CD34+ cells (missense) | IOX2 response | One sample |
| NB4 and HL-60 cells expressing the truncated protein | ROS | Leukemic background, overexpression |

An earlier conference abstract from the same group reports the same direction of effect in cord-blood cells, iPSCs and zebrafish ([PMC10428277](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428277/)).

### Mouse

MGI lists 23 *Copz1* alleles, 22 gene-trapped and 1 endonuclease-mediated. Phenotypes are recorded for one allele, but I could not retrieve the specific calls. No SCN12 knock-in or hematopoietic conditional mouse was found, which is a clear gap.

### Related COPI zebrafish mutants

The "sneezy, happy, and dopey loci encode the alpha, beta, and beta' subunits of the coatomer complex". The authors concluded that "differential requirements for coatomer activity among embryonic tissues lead to tissue-specific developmental defects" ([PMID:15469843](https://pubmed.ncbi.nlm.nih.gov/15469843/)). This offers a general precedent for tissue-selective disease from a ubiquitous complex.

---

## Key gaps for curation

1. **Small evidence base.** One paper, three patients and two variants. Genotype–phenotype claims rest on one family per variant.
2. **Mechanism only partly shown.** STING retention in the Golgi was proposed, not directly demonstrated in *COPZ1*-mutant cells in the text I read.
3. **Leukemia risk unknown.** General SCN figures may not apply.
4. **Classification strength.** The two published variants have no assertion criteria in ClinVar, and c.418dup is conflicting.
5. **No in vivo mammalian model and no clinical trial evidence** for HIF1α stabilization was found.

## Principal references

| Source | Identifier | Evidence type |
|---|---|---|
| Borbaran Bravo et al., *Blood* 2025 | [PMID:39642330](https://pubmed.ncbi.nlm.nih.gov/39642330/) | Human clinical, in vitro, zebrafish, computational |
| Borbaran Bravo et al., *HemaSphere* 2023 (abstract S178) | [PMC10428277](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428277/) | Conference abstract |
| Deordieva et al., *Pediatr Hematol Oncol Immunopathol* 2025;24(4):42–54 | [DOI 10.24287/j.1043](https://hemoncim.com/jour/article/view/1043) | Human cohort |
| Rosenberg et al., *Blood* 2006 | [PMID:16497969](https://pubmed.ncbi.nlm.nih.gov/16497969/) | SCN registry |
| Rosenberg et al., *Br J Haematol* 2010 | [PMID:20456363](https://pubmed.ncbi.nlm.nih.gov/20456363/) | SCN registry |
| Fioredda et al., *Blood* 2015 | [PMID:26185129](https://pubmed.ncbi.nlm.nih.gov/26185129/) | SCN transplant registry |
| Fioredda et al., *HemaSphere* 2023 and 2025 | [PMID:37008163](https://pubmed.ncbi.nlm.nih.gov/37008163/), [PMID:40242664](https://pubmed.ncbi.nlm.nih.gov/40242664/) | Guidelines |
| Donadieu et al., *Orphanet J Rare Dis* 2011 | [PMID:21595885](https://pubmed.ncbi.nlm.nih.gov/21595885/) | Review |
| Lepelley et al., *J Exp Med* 2020 | [PMID:32725128](https://pubmed.ncbi.nlm.nih.gov/32725128/) | COPA/STING mechanism |
| Mukai et al., *Nat Commun* 2021 | [PMID:33397928](https://pubmed.ncbi.nlm.nih.gov/33397928/) | COPA/STING mechanism |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 17 |
| On topic | 10 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:28951131` (3 mentions) - Identifier did not resolve to a record
- `PMC:PMC10428277` (5 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:21595885`: "the minimal prevalence of congenital neutropenia appears to be 6 cases per million inhabitants"
  - closest text in source: "There are probably no major differences across coun- tries, and the minimal prevalence of congenital neutro- penia appears to be 6 cases per million inhabitants, if we take into consideration the results from the French survey - the highest rate so far described"
- `PMID:40242664` *(abstract only)*: "recommends the use of G‐CSF in severe CN and in CyN"
  - Text part not found as substring: 'recommends the use of G‐CSF in severe CN and in CyN' (note: only abstract available for PMID:40242664, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:28951131`: "causes abortive autophagy, endoplasmic reticulum stress, unfolded protein response and apoptosis"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 80 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 10 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 80 |
| Terms named correctly | 80 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0061352` (1 mention)
- `Orphanet:42738` (1 mention)
- `MGI:1929063` (3 mentions), reported as "Copz1*, 56447"

80 of 93 terms resolved to a current term; the rest could not be looked up either way.