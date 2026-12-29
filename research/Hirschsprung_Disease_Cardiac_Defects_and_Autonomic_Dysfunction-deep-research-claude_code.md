---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:26:05.422197'
end_time: '2026-12-23T16:35:05.243132'
duration_seconds: 539.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hirschsprung Disease, Cardiac Defects, and Autonomic Dysfunction
  mondo_id: MONDO:0013473
  category: Mendelian
  causal_genes: ECE1
  omim_id: OMIM:613870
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
  - claude-haiku-5-5
  - claude-opus-5-6
  web_search_requests: 9
  num_turns: 28
  total_cost_usd: 1.9693857699999997
  session_id: e8ba2afc-a743-48ff-85a5-9d367beb49a0
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 273
  retrieval_calls: 269
  assistant_text_blocks: 4
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 59
reference_validation:
  total_references: 42
  verified: 42
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 8
  quotes_not_checkable: 4
  relevance_assessed: 42
  on_topic: 20
  off_topic: 1
  off_topic_references:
  - PMID:8062389
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 94
  verified: 83
  not_found: 0
  obsolete: 0
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 68
  labels_matching: 68
  not_configured: 3
  not_configured_terms:
  - OMIM:613870
  - MGI:2158947
  - MGI:1101357
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hirschsprung Disease, Cardiac Defects, and Autonomic Dysfunction
- **MONDO ID:** MONDO:0013473 (if available)
- **Causal gene(s):** ECE1
- **OMIM:** OMIM:613870
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hirschsprung Disease, Cardiac Defects, and Autonomic Dysfunction** covering all of the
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

Shell access isn't approved, so I'll use web search and the page-fetch tool instead.

The Hofstra PDF was saved locally, and the harness explicitly allows opening it.

Hofstra is on journal pages 304–308, which are PDF pages 15–19.

# Hirschsprung Disease, Cardiac Defects, and Autonomic Dysfunction (HCAD): Disease Characteristics Report

## Summary

HCAD (MONDO:0013473; OMIM 613870) is an ultra-rare congenital disorder attributed to heterozygous loss-of-function variation in ***ECE1***, HGNC:3146 (ECE1), which encodes endothelin-converting enzyme 1. The syndrome as defined rests on **one patient**, reported in 1999 with the variant p.Arg742Cys ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)).

**The gene–disease link is unproven:**
- **For:** the mutant enzyme kept only 4.7% of wild-type activity, and *Ece1*-null mice lack distal enteric neurons and have heart defects.
- **Against:** parental DNA was unavailable, and no *ECE1* mutation was found in 110 further Hirschsprung patients. ClinVar now classifies the variant as of uncertain significance, and it is present in gnomAD at about 1 in 2,800 alleles.
- **Curators:** PanelApp Australia submits the association to GenCC as "Limited" ([GenCC](https://thegencc.org/genes/HGNC:3146)).

**Scope and source notes**
- **Evidence tags:** [HCAD] = the index patient. [HSCR] = general Hirschsprung disease, used as a proxy. [Mouse], [In vitro] and [Database] are self-explanatory.
- **Quotes:** the 1999 paper is a letter with no abstract, so its quotes come from the full text, which I read. Other paper quotes come from PubMed abstracts unless noted.
- **Not accessible:** the OMIM, LOVD, GTR and GeneReviews pages could not be opened. Any detail from them comes from search extracts and is flagged.

---

## 1. Disease Information

**Overview.** The defining patient had "skip-lesions HSCR, cardiac defects", craniofacial and digital anomalies, micropenis, and "autonomic dysfunction (episodes of severe agitation in association with significant tachycardia, hypertension, and core temperatures as high as 40.5°C; and status epilepticus)" ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013473 (Hirschsprung disease, cardiac defects, and autonomic dysfunction) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013473) |
| OMIM phenotype / gene | 613870 / 600423 | [UniProt P42892](https://rest.uniprot.org/uniprotkb/P42892.txt) |
| MeSH | C563939 | Mondo xref |
| UMLS / MedGen | C3151237 / 462587 | [MedGen](https://ncbi.nlm.nih.gov/medgen/462587) |
| Orphanet | None specific in Mondo. UniProt links the gene to Orphanet 388 (Hirschsprung disease) | UniProt |
| ICD-10/ICD-11 | No specific code found | – |

- **Synonym:** HCAD.
- **Parent concept:** MONDO:0018309 (Hirschsprung disease).
- **Origin of the information:** a single case report, repeated by aggregated databases. HPO lists every feature at 1/1 from the same paper ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:613870)).

## 2. Etiology

**Causal factor.** The proposed cause is germline heterozygous *ECE1* loss of function. The authors claimed only that the variant "caused or at least contributed to the phenotype of our patient by producing reduced levels of ET1 and ET3" ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)).

**Genetic risk factors**
- [HCAD] The paper does not report whether other Hirschsprung genes were tested in this patient. A second genetic contributor therefore cannot be excluded.
- [HSCR] Among 190 patients, rare coding variants in 24 genes were found in 34.7% versus 5.0% of controls (OR 10.02), and large copy number variants in 11.4% versus 0.2% ([PMID 30970187](https://pubmed.ncbi.nlm.nih.gov/30970187/)).
- [HSCR] In 1,470 patients and 1,473 controls from southern China, intronic *ECE1* SNP rs169884 showed no overall association. It was nominally associated with long-segment disease (OR 1.23, 95% CI 1.02–1.45, adjusted P=0.024) ([PMID 36619519](https://pubmed.ncbi.nlm.nih.gov/36619519/)).

**Sex.** [HSCR] Short-segment disease has a male-to-female ratio of 4:1, while long-segment disease affects the sexes equally ([GeNotes, reviewed April 2026](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/hirschsprung-disease/)). [Mouse] Male embryos have lower *Ece1* and *Edn3* mRNA in the bowel when enteric precursors enter the colon, a possible contributor to male bias ([PMID 17131407](https://pubmed.ncbi.nlm.nih.gov/17131407/)).

**Environmental risk, protective factors and gene–environment interaction.** I found none for HCAD. In *Ece1*-null mouse embryos, 20 mg/kg dietary folic acid did not rescue mortality, craniofacial defects or cardiac defects ([PMID 25863042](https://pubmed.ncbi.nlm.nih.gov/25863042/)).

## 3. Phenotypes

All human features come from one patient ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)), so "1/1" is a count and not a population frequency. HPO annotates onset as HP:0003577 (Congenital onset). The paper does not state when the autonomic episodes began.

| Feature | HPO term | Type | Course |
|---|---|---|---|
| Skip-lesion aganglionosis | HP:0002251 (Aganglionic megacolon) | Structural | Congenital |
| Ductus arteriosus | HP:0001643 (Patent ductus arteriosus) | Structural | Congenital |
| Small subaortic VSD | HP:0001629 (Ventricular septal defect) | Structural | Congenital; "small" |
| Small ASD | HP:0001631 (Atrial septal defect) | Structural | Congenital; "small" |
| Autonomic dysfunction | HP:0012332 (Abnormal autonomic nervous system physiology) | Clinical sign | Episodic; severe |
| Severe agitation | HP:0000713 (Agitation) | Behavioral | Episodic |
| Tachycardia | HP:0001649 (Tachycardia) | Sign | Episodic |
| Hypertension | HP:0000822 (Hypertension) | Sign | Episodic |
| Core temperature up to 40.5°C | HP:0001945 (Fever), nearest term; my suggestion | Sign | Episodic |
| Status epilepticus | HP:0002133 (Status epilepticus) | Neurological | Severe |
| Cupped ears | HP:0000378 (Cupped ear) | Dysmorphism | Static |
| Posteriorly rotated ears | HP:0000358 (Posteriorly rotated ears) | Dysmorphism | Static |
| Small nose | HP:0003196 (Short nose) | Dysmorphism | Static |
| High nasal bridge | HP:0000426 (Prominent nasal bridge) | Dysmorphism | Static |
| Bulbous nasal tip | HP:0000414 (Bulbous nose) | Dysmorphism | Static |
| Tapered fingers | HP:0001182 (Tapered finger) | Dysmorphism | Static |
| Hyperconvex nails | HP:0001795 (Hyperconvex nail) | Dysmorphism | Static |
| Thumb contractures | HP:0009626 (Interphalangeal thumb joint contracture) | Musculoskeletal | Not stated |
| Bilateral finger PIP contractures | HP:0001371 (Flexion contracture) | Musculoskeletal | Not stated |
| Micropenis | HP:0000054 (Micropenis) | Genital | Congenital |
| Single left palmar crease | No looked-up term; absent from HPO's list | Dysmorphism | Static |

**General Hirschsprung features to look for** (not described in the patient): HP:0002019 (Constipation), HP:0003270 (Abdominal distention), HP:0005214 (Intestinal obstruction), HP:0004387 (Enterocolitis).

**Quality of life.** No HCAD data exist. [HSCR] A meta-analysis of patients over 10 years old (12 studies, 625 patients) pooled fecal incontinence at 20% and constipation at 14%. It concluded there was "an overall high prevalence of fecal incontinence and a low quality of life" ([PMID 32164539](https://pubmed.ncbi.nlm.nih.gov/32164539/)).

## 4. Genetic/Molecular Information

**Gene.** *ECE1* is at 1p36.12 (NCBI Gene 1889; Ensembl ENSG00000117298). ClinGen's gene page shows gnomAD v4.0 pLI 0.99 and LOEUF 0.48, but ClinGen "has not yet published curations for ECE1" ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:3146)).

### The index variant

- **Nomenclature:** R742C in the paper is NM_001113347.2:c.2224C>T (p.Arg742Cys). On the MANE Select transcript it is **NM_001397.3:c.2260C>T (p.Arg754Cys)**. Both names refer to rs3026906, GRCh38 chr1:21220008 G>A ([Ensembl](https://rest.ensembl.org/variation/human/rs3026906?content-type=application/json;pops=1)).
- **Type and origin:** heterozygous missense, presumed germline. De novo status is unknown because "the patient's parents were not available for testing."
- **Controls:** the paper states "In 100 control individuals, this mutation was never found. Furthermore, no ECE-1 mutations were found in a further 110 HSCR patients screened. None of them, however, had the phenotype of the described patient" ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)).
- **Population frequency:** 0.00036 in gnomAD exomes (526 alleles) and 0.00038 in genomes (58 alleles). In exomes it is highest in admixed American (0.00047) and non-Finnish European (0.00042) groups ([Ensembl](https://rest.ensembl.org/variation/human/rs3026906?content-type=application/json;pops=1)).
- **Classification:** ClinVar lists **uncertain significance** (April 2025, single submitter; VCV000009133). Ensembl still shows "pathogenic" and UniProt annotates it as HCAD-associated, so databases conflict.

**My interpretation.** An allele frequency of about 0.00036 implies roughly 1 in 1,400 people carry this variant. That is more common than all Hirschsprung disease combined (about 1 in 5,000 births). If the variant contributes at all, its penetrance must be low, or it acts with other factors.

### Other *ECE1* variants in ClinVar

Retrieved from [ClinVar esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=1172769,599419,599418,9133). Names use NM_001397.3.

| Variant | Class | Condition | Review status |
|---|---|---|---|
| c.1966G>A (p.Gly656Arg) | Likely pathogenic (2021) | HCAD | Single submitter |
| c.1879C>T (p.Arg627Trp) | Likely pathogenic | Aganglionic megacolon | No assertion criteria |
| c.1067T>G (p.Phe356Cys) | Likely pathogenic | Aganglionic megacolon | No assertion criteria |
| c.965A>G (p.Glu322Gly); c.1709C>A (p.Ser570Ter); c.1849+4C>T | Uncertain | HCAD; essential hypertension | Single submitter |
| c.877G>A (p.Gly293Ser) | Uncertain | HCAD | Single submitter |
| c.935C>T (p.Thr312Met) | Uncertain | HCAD; not specified | Multiple submitters |
| 1p36.12 copy number loss, GRCh37 chr1:21616227–21617357 | Uncertain | HCAD | No assertion criteria |

These records did not include clinical descriptions, so they do not establish further HCAD patients.

### Other human reports

- **Fetus with increased nuchal translucency:** a "dominant de novo" *ECE1* variant was reported among cases with associated cardiac defects ([PMID 32036363](https://pubmed.ncbi.nlm.nih.gov/32036363/)). The abstract gives no nucleotide change.
- **Indonesian exome study** (39 non-syndromic patients, 16 controls): "We identified several candidate novel variants in HSCR-related genes, including UBR4, GDNF, and ECE1." No genotype–phenotype associations were seen ([PMID 36586783](https://pubmed.ncbi.nlm.nih.gov/36586783/)).
- **Pediatric intensive care exome study:** included a novel *ECE1* variant, without detail in the abstract ([PMID 34298581](https://pubmed.ncbi.nlm.nih.gov/34298581/)).

**Functional class.** Loss of function. Dominant-negative action has not been tested. ECE-1 is a disulfide-linked homodimer (UniProt), so it is a reasonable hypothesis only.

**Modifiers.** None shown in humans. [Mouse] *Ece2* loss worsens *Ece1*-null heart defects ([PMID 10811845](https://pubmed.ncbi.nlm.nih.gov/10811845/)). *Ece1* was tested as a modifier in *Sox10*-mutant mice, but the abstract reports an effect only for *Ednrb* ([PMID 15294878](https://pubmed.ncbi.nlm.nih.gov/15294878/)).

**Epigenetics.** No disease-specific data. Chromatin data suggest rs169884 may regulate *ECE1* through an enhancer ([PMID 36619519](https://pubmed.ncbi.nlm.nih.gov/36619519/)).

**Chromosomal abnormalities.** The patient had "a normal karyotype without a 22q11 deletion." *ECE1* is one of several genes proposed to contribute to 1p36 deletion phenotypes ([PMID 26345236](https://pubmed.ncbi.nlm.nih.gov/26345236/)).

## 5. Environmental Information

I found no environmental, lifestyle or infectious cause for HCAD. Searches returned only the negative mouse folic acid study noted in Section 2.

## 6. Mechanism / Pathophysiology

### Causal chain

1. **Heterozygous *ECE1* p.Arg742Cys** alters a residue "in the vicinity of the active site", which leads to loss of catalytic function. *Demonstrated in vitro.*
2. **Enzyme activity falls to 4.7% of wild-type** (14.7 ± 9.8 vs 314 ± 44), which results in less cleavage of big endothelins. *Demonstrated in CHO-K1 cells for the mutant protein. Net activity in the heterozygous patient was not reported.*
3. **Less mature ET-1 and ET-3 is produced**, which leads to weaker endothelin receptor signaling to neural crest cells. *Inferred in the patient; ET-1 reduction is shown in null mice.* The mechanism then branches:
   - **3a. Reduced ET-3/EDNRB signaling** → impairs development of enteric neural crest cells → results in absent distal enteric neurons. *Demonstrated in null mice.*
     - → leads to functional obstruction and megacolon. *Established for Hirschsprung disease.*
     - Skip lesions are not explained by simple failure of migration. *Unexplained.*
   - **3b. Reduced ET-1/EDNRA signaling** → disrupts cardiac and cranial neural crest development → results in outflow tract, septal and craniofacial defects. *Demonstrated in null mice; inferred in the patient.*
   - **3c. Reduced endothelin signaling in autonomic or cardiovascular control** → leads to episodic tachycardia, hypertension and hyperthermia. ***Speculative.** The 1999 authors proposed no specific mechanism.*
   - **3d. Digital contractures, micropenis and status epilepticus:** no mechanism established.

**A key weakness.** The 1999 paper states that *Ece1*⁺/⁻ mice "are normal", whereas the patient was heterozygous. Mouse data therefore support a role for the *gene* in these tissues but do not show that losing one copy causes this disease.

### Supporting detail

**Protein dysfunction**
- ECE-1 is a zinc metalloprotease that cleaves the Trp21–Val22 bond of big endothelin. It uses CHEBI:29105 (zinc(2+)) and is inhibited by CHEBI:45353 (phosphoramidon) ([UniProt](https://rest.uniprot.org/uniprotkb/P42892.txt)).
- It was first characterized as a membrane-bound protease that activates big ET-1 ([PMID 8062389](https://pubmed.ncbi.nlm.nih.gov/8062389/)). The extracellular domain structure is solved at 2.38 Å ([PMID 18992253](https://pubmed.ncbi.nlm.nih.gov/18992253/)).
- [In vitro] The R742C protein was still expressed. An R742A mutant was similarly inactive (12.4 ± 0.3), "demonstrating that the position of the mutation is more important than its specific nature" ([PMID 9915973](https://pubmed.ncbi.nlm.nih.gov/9915973/)).

**Pathway evidence [Mouse]**
- *Ece1* knockout established ECE-1 as an activating protease for both big ET-1 and big ET-3 in vivo. The authors predicted: "Mutations in ECE-1 may cause developmental defects in humans, such as Hirschsprung disease" ([PMID 9449665](https://pubmed.ncbi.nlm.nih.gov/9449665/)).
- The *lethal spotting* mutation in *Edn3* independently confirms the enteric branch: "This mutation prevents the proteolytic activation of big EDN3 by ECE-1" ([PMID 8001160](https://pubmed.ncbi.nlm.nih.gov/8001160/)).
- Loss of the ET-A receptor causes cranial and cardiac neural crest defects ([PMID 9449664](https://pubmed.ncbi.nlm.nih.gov/9449664/)).
- Residual ET-1 persists even without both ECE-1 and ECE-2, so "proteases distinct from ECE-1 and ECE-2 can carry out ET-1 activation in vivo" ([PMID 10811845](https://pubmed.ncbi.nlm.nih.gov/10811845/)).

**Clues to the autonomic branch**
- [Mouse] Mice with reduced or absent ET-1 have elevated blood pressure ([PMID 8152482](https://pubmed.ncbi.nlm.nih.gov/8152482/)).
- [Mouse] Newborn *Ece1*⁺/⁻ mice have a blunted ventilatory response to hypoxia (1 ± 25% vs 33 ± 29% increase; P=0.010), absent in adults ([PMID 11328956](https://pubmed.ncbi.nlm.nih.gov/11328956/)). This is the best evidence retrieved for a heterozygous effect, although it differs from the patient's episodes.
- [HSCR] Autonomic dysfunction was found in 7 of 17 children with Hirschsprung disease ([PMID 10235604](https://pubmed.ncbi.nlm.nih.gov/10235604/)). It is therefore not specific to *ECE1*.

**Immune, metabolic and omics data.** None exist for HCAD. In mouse colitis, "Inflammation was associated with β-arrestin2 upregulation and ECE-1 downregulation" in enteric neurons, a separate post-developmental role ([PMID 26138465](https://pubmed.ncbi.nlm.nih.gov/26138465/)). I found no single-cell or spatial study of *ECE1* in this disease.

### Suggested ontology terms

- **Biological process:** GO:0034959 (endothelin maturation); GO:0086100 (endothelin receptor signaling pathway); GO:0001755 (neural crest cell migration); GO:0048484 (enteric nervous system development); GO:0061308 (cardiac neural crest cell development involved in heart development); GO:0003151 (outflow tract morphogenesis); GO:0003281 (ventricular septum development); GO:0048701 (embryonic cranial skeleton morphogenesis); GO:0003100 (regulation of systemic arterial blood pressure by endothelin)
- **Molecular function:** GO:0004222 (metalloendopeptidase activity)
- **Cell types:** CL:0002607 (migratory enteric neural crest cell); CL:0007011 (enteric neuron); CL:2000073 (migratory cardiac neural crest cell); CL:0000008 (migratory cranial neural crest cell); CL:0000115 (endothelial cell); CL:0000148 (melanocyte), mouse only
- **Chemical:** CHEBI:748149 (endothelin)
- **Pathway genes:** HGNC:3176 (EDN1); HGNC:3178 (EDN3); HGNC:3179 (EDNRA); HGNC:3180 (EDNRB); HGNC:13275 (ECE2)

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Digestive | UBERON:0001155 (colon); UBERON:0001052 (rectum) | Human Hirschsprung disease; mouse rectum. Exact bowel segments in the patient were not reported |
| Enteric plexuses | UBERON:0002005 (enteric nervous system); UBERON:0002439 (myenteric nerve plexus); UBERON:0005304 (submucous nerve plexus) | Hirschsprung disease |
| Heart and great vessels | UBERON:0005440 (ductus arteriosus); UBERON:0002094 (interventricular septum); UBERON:0002085 (interatrial septum); UBERON:0004145 (outflow tract) | First three in the patient; outflow tract in mouse |
| Autonomic | UBERON:0002410 (autonomic nervous system) | Patient; functional finding, no pathology |
| Other | UBERON:0001691 (external ear); UBERON:0000989 (penis); nose; fingers | Patient |
| Embryonic origin | UBERON:0002342 (neural crest) | Mouse and inferred |

- **Subcellular:** GO:0005886 (plasma membrane), GO:0005768 (endosome) and GO:0033093 (Weibel-Palade body) ([UniProt](https://rest.uniprot.org/uniprotkb/P42892.txt)).
- **Lateralization:** finger contractures were bilateral, and the single palmar crease was on the left.

## 8. Temporal Development

- **Onset:** congenital. The lesion arises during embryonic neural crest development.
- **Course:** structural defects are static, while the autonomic features were episodic. No long-term follow-up was published.
- **Staging and remission:** not defined.
- **Critical period:** embryonic. [Mouse] Adding EDN3 peptide to E11.5 gut explants from male *Ret* dominant-negative mice increased enteric precursor migration, which suggests a narrow developmental window ([PMID 17131407](https://pubmed.ncbi.nlm.nih.gov/17131407/)).

## 9. Inheritance and Population

**Epidemiology**
- **HCAD:** prevalence and incidence are unknown. One published patient defines the disorder. A search extract of [LOVD](https://databases.lovd.nl/shared/diseases/03475) lists seven individuals, but I could not verify their phenotypes.
- **[HSCR]** About 1 in 5,000 live births ([PMID 17965226](https://pubmed.ncbi.nlm.nih.gov/17965226/)). About 80% is short-segment and 20% long-segment; 20–30% is syndromic ([GeNotes](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/hirschsprung-disease/)).
- **[HSCR]** Congenital heart disease accompanies 5–8% of cases: 3% of non-syndromic infants versus 51% of syndromic infants ([PMID 26156879](https://pubmed.ncbi.nlm.nih.gov/26156879/)).
- **[HSCR]** Skip-segment disease is very rare. A 2010 review found 24 reported cases, 75% male, and noted that it "occurs predominantly in patients with TCA" (total colonic aganglionosis) ([PMID 20714729](https://pubmed.ncbi.nlm.nih.gov/20714729/)).

**Genetic features**

| Feature | Status |
|---|---|
| Inheritance | Annotated as HP:0000006 (Autosomal dominant inheritance), based on one heterozygote; no segregation data |
| Penetrance | Unknown. Genomics England lists "Complete", but the population frequency argues against this |
| Expressivity | Cannot be assessed |
| Anticipation, mosaicism, founder effect, consanguinity | No evidence found |
| Sex ratio, ancestry | Cannot be assessed; micropenis implies a male patient |

## 10. Diagnostics

No HCAD-specific diagnostic criteria exist. A reasonable approach combines standard Hirschsprung work-up, cardiac evaluation, autonomic assessment and broad genetic testing.

**Clinical tests [HSCR]**
- **Rectal suction biopsy:** sensitivity 96.84%, specificity 99.42% and complication rate 0.65% across 14,053 biopsies ([PMID 26156878](https://pubmed.ncbi.nlm.nih.gov/26156878/)).
- **Contrast enema:** less accurate, with sensitivity 70% and specificity 83%. "RSB and ARM are the most accurate tests" (rectal suction biopsy and anorectal manometry) ([PMID 16707970](https://pubmed.ncbi.nlm.nih.gov/16707970/)).
- **Cardiac:** NCIT:C16525 (Echocardiography Test) is a logical step given the cardiac phenotype.
- **Autonomic episodes:** monitoring of heart rhythm, blood pressure and temperature, with EEG if seizures are suspected. This is my inference, not a published HCAD protocol.
- **Biomarkers:** none validated. The 1999 paper does not report patient endothelin levels.

**Genetic testing**
- **Preferred approach:** NCIT:C101295 (Whole Exome Sequencing) or genome sequencing, with parental samples. *ECE1* alone should not be tested, since more common causes must be excluded first.
- **Panels:** Genomics England rates *ECE1* Amber (moderate evidence), noting "Not yet 3 reported cases to meet diagnostic grade criteria" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/63/gene/ECE1/)). PanelApp Australia rates it Red (low evidence), per a search extract of its [page](https://panelapp-aus.org/panels/110/gene/ECE1/).
- **Copy number analysis:** useful because large copy number variants are enriched in Hirschsprung disease ([PMID 30970187](https://pubmed.ncbi.nlm.nih.gov/30970187/)).
- **Mitochondrial or repeat-expansion testing:** no HCAD-specific indication found.
- **Interpretation:** an *ECE1* variant should rarely be reported as the sole explanation without de novo status, functional data and exclusion of other causes.

**Differential diagnosis**

| Condition | Gene | Distinguishing features |
|---|---|---|
| MONDO:0020493 (Haddad syndrome) | HGNC:9143 (PHOX2B) | Central hypoventilation with Hirschsprung disease ([PMID 32958024](https://pubmed.ncbi.nlm.nih.gov/32958024/)). The most important autonomic mimic; test if hypoventilation is present |
| MONDO:0009341 (Mowat-Wilson syndrome) | HGNC:14881 (ZEB2) | Hirschsprung disease, congenital heart disease and hypospadias ([PMID 12746390](https://pubmed.ncbi.nlm.nih.gov/12746390/)) |
| MONDO:0008608 (Down syndrome) | Trisomy 21 | Heart defects were associated with Hirschsprung disease in this group ([PMID 29341296](https://pubmed.ncbi.nlm.nih.gov/29341296/)) |
| MONDO:0010192 (Waardenburg syndrome type 4A), MONDO:0013201 (Waardenburg syndrome type 4B), MONDO:0013202 (Waardenburg syndrome type 4C) | Includes EDN3 and SOX10 | Pigment anomalies with Hirschsprung disease; pigment anomalies were not described in the HCAD patient |
| 22q11 deletion (DiGeorge) | 22q11 | Outflow tract and craniofacial overlap; excluded in the patient |

**Screening.** There is no newborn or carrier screening for HCAD.

## 11. Outcome/Prognosis

- **HCAD:** the paper reports no survival, age at last follow-up, treatment or outcome. Prognosis is unknown.
- **Likely threats (inferred):** intestinal obstruction, enterocolitis, status epilepticus and severe autonomic episodes. The heart lesions were described as small.
- **Enterocolitis [HSCR]:** it "remains a frequent cause of pre-operative and post-operative morbidity and mortality" ([PMID 26783087](https://pubmed.ncbi.nlm.nih.gov/26783087/)). One meta-analysis included 2,310 enterocolitis cases among 10,012 patients (about 23% by my calculation) ([PMID 37288551](https://pubmed.ncbi.nlm.nih.gov/37288551/)).
- **Long-term bowel function [HSCR]:** a 2025 meta-analysis found higher odds than controls of constipation (OR 9.27, 95% CI 4.78–18.06) and soiling (OR 2.76). Longer-segment disease and redo surgery predicted worse function ([PMID 41189484](https://pubmed.ncbi.nlm.nih.gov/41189484/)).
- **Prognostic biomarkers:** none.

## 12. Treatment

No HCAD-specific treatment has been reported. Care follows each component.

| Component | Management | NCIT term | Evidence |
|---|---|---|---|
| Aganglionosis | Resection with pull-through | NCIT:C51652 (Intestine Resection), nearest | [ERNICA guideline, PMID 32586397](https://pubmed.ncbi.nlm.nih.gov/32586397/); mostly expert opinion |
| Bowel diversion where needed | Stoma | NCIT:C15211 (Colostomy) | General practice; not sourced for HCAD |
| Skip lesions | Expert-center referral | – | "skip lesion aganglionosis should be referred to highly experienced referral centers" ([PMID 41740786](https://pubmed.ncbi.nlm.nih.gov/41740786/)) |
| Enterocolitis | Standardized diagnosis and management | NCIT:C15620 (Antibiotic Therapy) | [PMID 28154902](https://pubmed.ncbi.nlm.nih.gov/28154902/); specific regimen not retrieved |
| Heart defects | Cardiology follow-up; repair if significant | NCIT:C157806 (Cardiac Surgery) | Inferred |
| Autonomic episodes and seizures | Supportive | NCIT:C15747 (Supportive Care) | No treatment data for HCAD |
| Family support | Counseling | NCIT:C15240 (Genetic Counseling) | Inferred |

- **2026 guideline update:** ERNICA revised ten topics and "Routine preventive anal dilatations were no longer recommended" ([PMID 42057764](https://pubmed.ncbi.nlm.nih.gov/42057764/)).
- **Postoperative soiling:** a stepwise consensus algorithm is available ([PMID 31201486](https://pubmed.ncbi.nlm.nih.gov/31201486/)).
- **Surgical planning:** skip lesions matter because a single biopsy may misjudge the extent of disease. This is my inference.
- **Pharmacogenomics, gene, RNA and immune therapies:** none found for *ECE1*.

**Experimental (preclinical, not specific to *ECE1*)**
- **Cell therapy:** NCIT:C165194 (Stem Cell Therapy). Enteric progenitors from human pluripotent stem cells colonized adult mouse colon. EDNRB-null precursors modeled migration defects, and pepstatin A emerged as a candidate compound ([PMID 26863197](https://pubmed.ncbi.nlm.nih.gov/26863197/)). A 2024 study reported improved function after transplantation into explants of human Hirschsprung tissue ([PMC11347211](https://pmc.ncbi.nlm.nih.gov/articles/PMC11347211)).
- **GDNF enemas:** NCIT:C20446 (Glial Cell Line-Derived Neurotrophic Factor). Treatment on postnatal days 4–8 prolonged survival in three mouse models, including an *Ednrb* mutant ([PMID 32687927](https://pubmed.ncbi.nlm.nih.gov/32687927/)).
- **Trials:** ClinicalTrials.gov returned no *ECE1* studies. Fourteen studies matching Hirschsprung disease were recruiting, including NCT06590142 (work towards autologous tissue therapies) and NCT00478712 (genetic study) ([search](https://clinicaltrials.gov/api/v2/studies?query.cond=Hirschsprung&filter.overallStatus=RECRUITING&countTotal=true)).

## 13. Prevention

- **Primary:** none known. Folic acid did not rescue *Ece1*-null embryos in mice ([PMID 25863042](https://pubmed.ncbi.nlm.nih.gov/25863042/)). This does not bear on standard folic acid advice in pregnancy.
- **Secondary:** early recognition of neonatal obstruction, plus cardiac and autonomic assessment when features are syndromic.
- **Tertiary:** prompt recognition of enterocolitis and planned bowel follow-up.
- **Genetic counseling:** recurrence risk for HCAD cannot be stated reliably.
  - If a variant were truly causal and dominant, transmission would be 50%, but penetrance is unknown.
  - [HSCR] The empiric sibling risk for sporadic disease is around 4%, higher with long-segment disease or a family history ([GeNotes](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/hirschsprung-disease/)).
- **Prenatal or preimplantation testing:** I would not recommend relying on an *ECE1* variant of uncertain significance.
- **Immunization, behavioral and public health measures:** no HCAD-specific measures found.

## 14. Other Species / Natural Disease

- **Natural disease:** OMIA returned "No phene records found" for *ECE1* ([OMIA](https://omia.org/results?search_type=advanced&gene_symbol=ECE1)). No affected breeds are known, and zoonotic transmission does not apply.
- **Related natural mutant:** the mouse *lethal spotting* allele affects *Edn3*, the ECE-1 substrate ([PMID 8001160](https://pubmed.ncbi.nlm.nih.gov/8001160/)).

| Species | Ortholog | NCBI Gene |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | *ECE1* | 1889 |
| NCBITaxon:10090 (Mus musculus) | *Ece1* | 230857 |
| NCBITaxon:10116 (Rattus norvegicus) | *Ece1* | 94204 |
| NCBITaxon:7955 (Danio rerio) | *ece1* | 777750 |

**Conservation.** Mouse *Ece1* has 23 exons over about 100 kb and is structurally conserved with the human gene ([PMID 16540265](https://pubmed.ncbi.nlm.nih.gov/16540265/)). A *Caenorhabditis elegans* mutant for the homologue of mammalian *ECE1* has also been studied ([PMID 22897442](https://pubmed.ncbi.nlm.nih.gov/22897442/)).

## 15. Model Organisms

**Main model: *Ece1*<sup>tm1Reh</sup> knockout mouse** (MGI:2158947), from [PMID 9449665](https://pubmed.ncbi.nlm.nih.gov/9449665/), with phenotypes from [MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:2158947).

| Feature | *Ece1*⁻/⁻ mouse | HCAD patient (heterozygous) |
|---|---|---|
| Enteric neurons | "missing from the rectum of mutants at birth" | Skip-lesion aganglionosis |
| Ventricular septal defect | 100% (10/10) | Present, small |
| Other cardiac | Interrupted aortic arch, overriding aorta, double outlet right ventricle; rarely persistent truncus arteriosus | Ductus arteriosus, small atrial septal defect |
| Craniofacial | Severe; hypoplastic external ears and mandible | Mild; cupped ears, nasal features |
| Melanocytes | Absent from dorsal skin | No pigment anomaly described |
| Survival | Fully lethal in utero on a pure 129S background; 75% lethal in utero on a hybrid background, with survivors dying within 30 minutes of birth | Survived birth; later outcome unreported |
| Autonomic storms, seizures | Not assessable because of early death | Present |

**Other models**
- ***Ece1*/*Ece2* double knockout:** more severe outflow defects plus abnormal atrioventricular valves. Near-term survival was 4.9% (8/162) versus 7.1% (16/225) for *Ece1* singles, which was not significantly different. "ECE-2 null mice develop normally" ([PMID 10811845](https://pubmed.ncbi.nlm.nih.gov/10811845/); [full text](https://www.jci.org/articles/view/7447)).
- ***Ece1*⁺/⁻ mouse:** genetically closest to the patient. It is described as normal apart from the newborn hypoxic ventilatory defect ([PMID 11328956](https://pubmed.ncbi.nlm.nih.gov/11328956/)).
- ***Edn3*, *Ednra* and *Edn1* mutants:** separate the enteric and cardiac/craniofacial branches ([PMID 8001160](https://pubmed.ncbi.nlm.nih.gov/8001160/); [PMID 9449664](https://pubmed.ncbi.nlm.nih.gov/9449664/); [PMID 8152482](https://pubmed.ncbi.nlm.nih.gov/8152482/)).
- **Cellular:** CHO-K1 expression of R742C is the only functional assay found for the variant.

**Limitations.** Homozygous null mice model complete loss, not a heterozygous missense variant. I found no R742C knock-in, no neural crest-specific *Ece1* knockout, and no *ECE1* patient-derived stem cell model. MGI lists 93 *Ece1* alleles, but IMPC shows no phenotyping data ([IMPC](https://www.mousephenotype.org/data/genes/MGI:1101357)).

---

## Knowledge Gaps and Curation Recommendations

1. **Mark the gene–disease association as limited or provisional.** Do not record complete penetrance.
2. **Record phenotype frequencies as 1/1**, all from PMID 9915973.
3. **Store both variant names:** p.Arg742Cys (NM_001113347.2) and p.Arg754Cys (NM_001397.3).
4. **Label the autonomic mechanism as hypothetical.** The enteric and cardiac branches have mouse support only for complete gene loss.
5. **Most useful next evidence:** a second patient with a de novo *ECE1* loss-of-function variant and overlapping features, exome or genome reanalysis of the original patient if a sample exists, and an R742C knock-in mouse.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 42 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 42 |
| On topic | 20 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:8062389` (3 mentions) - ECE-1: a membrane-bound metalloprotease that catalyzes the proteolytic activation of big endothelin-1.
  - shared terms: none

Weighed against this report's own most characteristic terms: `patient`, `disease`, `ece1`, `hcad`, `mouse`, `autonomic`, `found`, `defect`, `cardiac`, `hirschsprung`, `gene`, `enteric`, `hscr`, `variant`, `phenotype`, `feature`, `heart`, `status`, `mice`, `mutant`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:9915973`: "autonomic dysfunction (episodes of severe agitation in association with significant tachycardia, hypertension, and core temperatures as high as 40.5°C; and status epilepticus)"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:9915973`: "caused or at least contributed to the phenotype of our patient by producing reduced levels of ET1 and ET3"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:9915973`: "In 100 control individuals, this mutation was never found. Furthermore, no ECE-1 mutations were found in a further 110 HSCR patients screened. None of them, however, had the phenotype of the described patient"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:9915973`: "demonstrating that the position of the mutation is more important than its specific nature"
  - Reference resolved but exposes no abstract or full text to search

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 94 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 8 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 68 |
| Terms named correctly | 68 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:613870` (2 mentions)
- `MGI:2158947` (3 mentions)
- `MGI:1101357` (2 mentions)

83 of 94 terms resolved to a current term; the rest could not be looked up either way.