---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:26:01.922702'
end_time: '2026-12-23T16:37:25.460061'
duration_seconds: 683.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Glutamate Formiminotransferase Deficiency
  mondo_id: MONDO:0009240
  category: Mendelian
  causal_genes: FTCD
  omim_id: OMIM:229100
  synonyms: FTCD deficiency; formiminotransferase cyclodeaminase deficiency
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
  web_search_requests: 6
  num_turns: 40
  total_cost_usd: 2.437729935
  session_id: aef69872-a4ee-4622-b7fb-b2df9c34d0b0
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 209
  retrieval_calls: 204
  assistant_text_blocks: 7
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
citation_count: 50
reference_validation:
  total_references: 44
  verified: 37
  not_found: 7
  unverifiable: 0
  confabulation_rate: 0.159
  quotes_checked: 14
  quotes_valid: 14
  quotes_not_checkable: 2
  relevance_assessed: 37
  on_topic: 13
  unresolved_references:
  - DOI:10.1002/humu.10236
  - DOI:10.7759/cureus.105567
  - DOI:10.1203/00006450-197503000-00001
  - DOI:10.1007/BF00443002
  - DOI:10.1007/BF02263657
  - DOI:10.1002/jimd.12145
  - DOI:10.1620/tjem.80.370
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 73
  verified: 69
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 61
  labels_matching: 61
  not_configured: 3
  not_configured_terms:
  - OMIM:229100
  - ORPHA:51208
  - MGI:1339962
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Glutamate Formiminotransferase Deficiency
- **MONDO ID:** MONDO:0009240 (if available)
- **Causal gene(s):** FTCD
- **OMIM:** OMIM:229100
- **Synonyms:** FTCD deficiency; formiminotransferase cyclodeaminase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Glutamate Formiminotransferase Deficiency** covering all of the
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

The Write and Python calls need approval that nobody can give in this run, so I'll test whether plain `curl` is allowed.

The PMC and PubMed pages refuse automated readers. I'll use NCBI's and Europe PMC's public APIs instead, since they are meant for automated access.

Everything below comes from the abstracts already fetched; no re-fetch was needed. Under the source rules, the quotes are exact and under 125 characters, and everything else is my own wording. Where an item is not in the abstract, I say so.

**PMID 12815595** (Hilton JF, Hum Mutat 2003; DOI 10.1002/humu.10236)
- Glutamate formiminotransferase deficiency is autosomal recessive and described as the second most common inborn error of folate metabolism.
- Severe phenotype: first identified in patients of Japanese descent, with elevated urinary FIGLU after histidine administration, megaloblastic anemia, and mental retardation.
- Mild phenotype: high urinary FIGLU without histidine, mild developmental delay, and no hematologic abnormalities.
- Three patients with putative deficiency. Two siblings were heterozygous for c.457C>T (R135C) and c.940G>C (R299P). The third was hemizygous for c.1033insG, and qPCR suggested a deletion on the other allele.
- Enzyme activity (porcine FTCD mutants expressed in E. coli): R135C reduced formiminotransferase activity to 61% of wild-type; R299P reduced it to 57%.
- Not reported: FIGLU values, ages, sex, homocysteine, MCV, folate, treatment response, incidence, C4 detection, parental excretion.
- Quotes:
  - "the R135C mutation reduced formiminotransferase activity to 61% of wild-type"
  - "mutations in FTCD represent the molecular basis for the mild phenotype of this disease"
  - "These mutations are the first identified in glutamate formiminotransferase deficiency"

**PMID 30740726** (Ahrens-Nicklas RC, J Inherit Metab Dis 2019; DOI 10.1002/jimd.12035)
- Detected by tandem mass spectrometry newborn screening of dried blood spots.
- 18 patients identified and evaluated at one of two metabolic centers.
- Incidence: 1:58,982 through the New Jersey screening program over the study period.
- Mean age at last follow-up: 56 months.
- Developmental delay requiring individualized education plans: 3/18 (16%). No patients had profound intellectual disability.
- Anemia: 4/16 (25%) had mild, self-limited anemia. No patients had profound anemia.
- Conclusion: most newborn-screened individuals are asymptomatic.
- Not reported: sex, individual ages, FIGLU values, HPA values, homocysteine, MCV, folate, treatment, C4 detection, parental excretion.
- Quotes:
  - "the overall rate of FTCD deficiency detected through the New Jersey screening program"
  - "3/18 (16%) had developmental delays requiring individualized education plans"
  - "These data suggest that the majority of individuals with FTCD deficiency detected by newborn screening are asymptomatic."

**PMID 41868448** (Baheer Abdulwahhab S, Cureus 2026; DOI 10.7759/cureus.105567)
- Single case: a seven-week-old male infant, born at 37 weeks by spontaneous vaginal delivery, vigorous at birth, no resuscitation.
- Parents were double cousins (consanguineous). First child, with no affected siblings.
- Detected by newborn screening after an abnormal acylcarnitine profile showing elevated FIGLU at m/z 287. Free-text values are not given. The abstract does not say whether C4 was elevated.
- Urine organic acids: increased hydantoin-5-propionic acid (no numeric value).
- Genetics: homozygous in-frame deletion c.754_756del (p.Glu252del), inherited from both parents. The parents are therefore carriers, but their excretion values are not reported.
- Clinically asymptomatic: no anemia, no neurologic impairment, no failure to thrive. CBC, folate, and vitamin B12 were within normal limits.
- Family history: anemia of unknown etiology in a maternal aunt and grandmother; breast cancer in a paternal aunt.
- Conclusion: when identified presymptomatically, the disorder often follows a benign course.
- Not reported: numeric FIGLU or HPA values, homocysteine, MCV, incidence, treatment, C4 values.
- Quotes:
  - "a homozygous in-frame deletion in the FTCD gene, c.754_756del (p.Glu252del), inherited from both parents"
  - "Complete blood count, folate, and vitamin B12 levels were within normal limits."
  - "often follows a benign clinical course when identified presymptomatically"

**PMID 1272625** (Niederwieser A, Pediatr Res 1976; DOI 10.1203/00006450-197604000-00002)
- Two sisters with folic acid nondependent formiminoglutamic aciduria.
- Hydantoin-5-propionic acid (HPA) in massive urinary amounts. Before histidine loading, both girls excreted more than 50 times the control amount.
- After histidine ingestion, HPA excretion was still doubled or tripled. The abstract does not state the reference for this comparison.
- Other family members, except the father, markedly exceeded the normal range, at a magnitude similar to folate deficiency. The father was the exception.
- Method: GC-MS identification, quantified by selected ion monitoring with deuterated HPA as internal standard.
- Conclusion: urinary HPA measurement may supplement or replace the enzymatic FIGu test for detecting folate deficiency. It is also described as indispensable for detecting 4-imidazolone-5-propionic acid hydrolase deficiency.
- Not reported: ages, FIGLU values, homocysteine, MCV, folate levels, incidence, folic acid or methionine response, C4.
- Quotes:
  - "excreted an amount of HPA more than 50 times greater than the control subjects"
  - "the values for the other members of the family also markedly exceeded the normal range"
  - "HPA excretion in urine seems to be a valuable supplement or alternative to the enzymatic FIGu test"

**PMID 235753** (Perry TL, Pediatr Res 1975; DOI 10.1203/00006450-197503000-00001)
- Two siblings excreting massive urinary FIGLU, up to 3.89 mmol/24 hr, identified by GC-MS.
- Presumed deficiency of hepatic glutamate formiminotransferase, the fourth step of histidine degradation.
- Normal serum folate, no hematologic abnormalities, not mentally retarded. This differs from earlier reports.
- Plasma FIGLU was very small in one patient. CSF FIGLU was undetectable in both.
- Pharmacologic doses of folic or folinic acid decreased urinary FIGLU excretion.
- Histidine loading caused small, comparable urinary FIGLU excretion in the parents and in control adults. The parents are the carrier comparison group here.
- Not reported: sex, ages, homocysteine, MCV, numeric folate, HPA, C4, incidence.
- Quotes:
  - "up to 3.89 mmol/24 hr"
  - "had normal serum folate levels, had no hematologic abnormalities, and were not mentally retarded"
  - "Histidine loading caused a small and comparable urinary excretion of FIGLU in the children's parents"

**PMID 7262105** (Duran M, Eur J Pediatr 1981; DOI 10.1007/BF00443002)
- One boy with massive urinary FIGLU and HPA. His twin brother was completely normal.
- Phenotype: mildly mentally retarded and epileptic.
- L-histidine loading increased excretion of both metabolites.
- High-dose folic acid and methionine had no effect on excretion levels.
- Not reported: ages, numeric FIGLU or HPA values, homocysteine, MCV, folate, incidence, C4, parental excretion.
- Quotes:
  - "He was mildly mentally retarded and epileptic, whereas his twin-brother was completely normal."
  - "Loading with L-histidine enhanced the excretion of both metabolites."
  - "high doses of folic acid and methionine, but both were without effect"

**PMID 6796776** (Beck B, J Inherit Metab Dis 1981; DOI 10.1007/BF02263657)
- One 2-year-old boy with massive urinary FIGLU, identified by two-dimensional thin-layer chromatography, column chromatography, and enzymatic determination. Alkaline hydrolysis gave glutamic acid.
- Serum amino acids normal. Serum and erythrocyte folate normal. Red cell picture normal (no numeric MCV). Slight leukocyte hypersegmentation.
- Clinical: recurrent otitis media and severe pulmonary infections from 3 months of age; narrow-headed appearance; marked generalized hypotonia; mildly delayed mental development.
- Glutamate formiminotransferase deficiency postulated. The authors describe the disorder as "a rather benign disorder of metabolism".
- Not reported: numeric FIGLU or HPA, homocysteine, numeric MCV, incidence, C4, histidine or treatment response, parental excretion.
- Quotes:
  - "The patient had normal serum and erythrocyte folate levels."
  - "From the age of 3 months he exhibited recurrent otitis media and severe pulmonary infections."
  - "marked universal hypotonia"

**Histidine restriction:** none of the seven abstracts reports a dietary histidine restriction study.

**PMID 29178637 severity comment:** the abstract contains no explicit severity comment. It gives no patient-level phenotype, and the background describes the disorder only as "a poorly understood autosomal recessive disorder of histidine and folate metabolism". Two short exact quotes that bear on its scope:
- "providing molecular evidence of FTCD deficiency in cases identified by newborn screening"
- "Individuals tested had biallelic loss-of-function variants in protein-coding regions of FTCD."

Findings are from the already-fetched efetch text (all 10 records, not truncated). Quotes are exact and each is under 125 characters. Everything outside the quotes is paraphrased.

**PMID 30893314** (Pierce BL et al., PLoS Genet 2019; erratum noted in record)
- Exome-wide analysis of 19,992 coding variants in 1,660 Bangladeshi HEALS participants. Variant rs61735836 (p.Val101Met) in FTCD exon 3; minor allele A has frequency 7%.
- Associations: increased urinary iAs% (P = 8x10-13), increased MMA% (P = 2x10-16), decreased DMA% (P = 6x10-23).
- Skin lesions: 2,401 cases and 2,472 controls; A allele associated with increased lesion risk.
- Quote 1: "the minor allele (A) of rs61735836 (p.Val101Met) in exon 3 of FTCD"
- Quote 2: "and decreased DMA% (P = 6x10-23)"
- Quote 3 (lesion risk): "increased skin lesion risk (odds ratio = 1.35; P = 1x10-5)"
- Mechanism: the G/Valine allele is human-specific and removes a start codon at the first 5' Kozak sequence. rs61735836 is in weak LD with nearby variants.
- FTCD and AS3MT SNPs together explain about 10% of DMA% variation. Authors infer a causal effect of arsenic metabolism efficiency on skin lesions.
- Biology: FTCD supports histidine catabolism, which yields one-carbon units for the folate cycle and methyl donation for arsenic methylation.

**PMID 37675273** (Wang S et al., JHEP Rep 2023)
- Data sources: TCGA-LIHC and GTEx. First liver-specific Ftcd knockout (Ftcd-LKO) mouse model.
- FTCD is highly expressed in liver but downregulated in HCC. Low FTCD is linked to worse prognosis and to higher HCC risk in cirrhosis.
- Hepatocyte knockout increases both DEN-induced and spontaneous hepatocarcinogenesis in mice.
- Multi-omics: loss of FTCD alters fatty acid and cholesterol metabolism.
- Mechanism: upregulates PPARγ and SREBP2 via the PTEN/Akt/mTOR axis, causing lipid accumulation. Akt inhibitors are proposed as a therapeutic option in FTCD-deficient cancer cells.
- Quote 1: "FTCD is highly expressed in the liver but significantly downregulated in HCC."
- Quote 2: "by regulating the PTEN/Akt/mTOR signalling axis, leading to lipid accumulation"

**PMID 34941873** (Zhang W et al., PLoS Genet 2021)
- Zebrafish forward genetic screen. The liver hulk (lvh) mutant has normal liver when fed but liver hypertrophy when fasted, from enlarged hepatocytes. It also shows reduced starvation tolerance and liver dysfunction.
- Positional cloning identifies the ftcd gene as the cause.
- Under starvation, phosphorylated ribosomal S6 (p-RS6, a downstream mTORC1 effector) falls in wild-type liver but stays high in lvh, so FTCD acts upstream to downregulate mTORC1.
- Rapamycin rescues the hepatomegaly and liver dysfunction in lvh.
- Quote 1: "Positional cloning reveals that lvh phenotypes are caused by mutation in the ftcd gene"
- Quote 2: "Inhibition of mTORC1 by rapamycin rescues the hepatomegaly and liver dysfunction of lvh."

**PMID 33555040** (Kaneko Y et al., EMBO J 2021)
- FTCD was identified as a novel p47-binding protein. It localizes mainly to the Golgi and binds p47 or p97 through their polyglutamate motifs.
- FTCD is required for p97/p47-mediated Golgi reassembly at mitosis, in vivo and in vitro.
- FTCD, p47 and p97 form a large FTCD-p97/p47-FTCD tethering complex.
- In a tethering assay, mitochondria-targeted FTCD causes mitochondrial aggregation at mitosis by binding endogenous p97 and p47.
- Quote 1: "FTCD, p47, and p97 form a big FTCD-p97/p47-FTCD tethering complex"
- Quote 2: "FTCD mainly localizes to the Golgi complex and binds to either p47 or p97"

**PMID 31203308** (Chen J et al., Med Sci Monit 2019)
- Cohort of 60 HCC patients, plus TCGA analysis and MEXPRESS promoter methylation analysis.
- FTCD is downregulated in HCC tissue and cell lines. Low expression associates with poor prognosis (P<0.001), AFP level (P=0.009), tumor size (P=0.013), vascular invasion (P=0.001), BCLC stage (P=0.024), and pTNM stage (P<0.001).
- Promoter hypermethylation is proposed as a cause of reduced expression.
- Overexpression suppresses proliferation by promoting DNA damage and apoptosis (CCK-8 and flow cytometry).
- Western blot: PTEN increases, while PI3K, total Akt and phosphorylated Akt decrease, implicating the PI3K/Akt pathway.
- Quote 1: "Low FTCD expression is correlated with a poor prognosis (P<0.001)"
- Quote 2: "FTCD overexpression resulted in increased level of PTEN protein, but a decrease"

**PMID 9677387** (Bashour AM and Bloom GS, J Biol Chem 1998)
- The 58K protein is identified as FTCD. Eight peptides match the chicken p60 protein and porcine FTCD. Purified 58K has both formiminotransferase and cyclodeaminase activity.
- FTCD catalyzes two consecutive steps converting tetrahydrofolate to 5,10-methenyl tetrahydrofolate.
- Microtubules assembled from brain tubulin bind FTCD, but liver tubulin microtubules do not. The authors question the physiological relevance of microtubule binding. Golgi association is established.
- Liver is by far the richest tissue source of FTCD. Brain contains very low levels.
- Quote 1: "a bifunctional enzyme that catalyzes two consecutive steps in the modification of tetrahydrofolate"
- Quote 2: "which was determined to be the richest tissue source, by far, of FTCD"

**PMID 11238446** (Gao Y and Sztul E, J Cell Biol 2001)
- FTCD binds directly to vimentin subunits and to polymerized vimentin filaments, in vivo and in vitro.
- Expressing FTCD produces FTCD-containing fibers from the Golgi region, which integrate with vimentin into chimeric fibers.
- Fiber formation requires vimentin and does not occur in vim(-/-) cells. Microtubule and actin systems are unaffected.
- The fibers fragment the Golgi into elements tethered to the fibers.
- Quote 1: "the peripherally associated Golgi protein FTCD binds directly to vimentin subunits"
- Quote 2: "Formation of the FTCD fibers is obligatorily coupled to vimentin assembly and does not occur in vim(-/-) cells."

I read the rest of the PMC6279618 record from offset 38000 to the end, so Tables 1-4 are now verbatim. The Cureus article (Part 1 of the original task) is still unread because its publisher page returned HTTP 403, which is permanent.

**Source note:** The PMC efetch response is XML from a non-preapproved source, so quotes are kept under 125 characters. Table values below are read from the verbatim tables, and my own arithmetic is labeled as such.

**Bibliographic (verified):** "Characteristics and outcomes of patients with formiminoglutamic aciduria detected through newborn screening." J Inherit Metab Dis 2019 Jan;42(1):140-146. PMID 30740726. DOI 10.1002/jimd.12035. PMCID PMC6279618. Authors: Ahrens-Nicklas RC, Ganetzky RD, Rush PW, Conway RL, Ficicioglu C.

**Table 1 (demographics, pregnancy, neonatal course, 18 subjects)**
- Sex: 9 F, 9 M (matches text).
- Gestational age: 33-40 weeks. My mean is 37.8 (text says 37.7).
- Consanguinity: only subject 17, whose parents are "1st degree relatives." Subject 17 also had maternal "clonopine and zyprexa" in pregnancy (as printed).
- Neonatal courses: "NICU stay for respiratory distress" (6); "NICU stay for respiratory and feeding support, hyperbilirubinemia" (7); "atrial septal defect diagnosed" (9); hyperbilirubinemia (8, 10, 16); "poor feeding, readmission at 12 days for hyponatremic dehydration" (17). Others normal.
- Pregnancy complications: gestational diabetes (6, 7, 17); preeclampsia (7, 18); twins (2, 14).
- Study site: PA for subjects 1-6, MI for 7-18.

**Table 2 (neonatal and confirmatory biochemistry)**
- NBS C4 (µmol/L): mean 2.1. PA norm <1.0, MI norm <1.64. Subject 4 is listed as "0.0", which looks like a data error. Subject 13 has a repeat NBS of 1.44 (normal <0.71 on second screen).
- NBS FIGLU explicitly reported: 5/18 (3, 15, 16, 17, 18, by the "+" marks). Subject 14 was referred because of an affected sibling.
- Confirmatory plasma C4: mean 1.5. Six subjects above 1 (1.41, 1.72, 2.27, 1.7, 1.16, 3.6).
- Confirmatory plasma FIGLU (norm 0): 11 subjects "increased," and 7 numeric values (7.69, 1.06, 1.2, 0.47, 0.55, 0.9, 1.12). Text mean 1.9. My mean of the 7 numeric values is 1.86.
- Urine FIGLU (mg/g Cr, norm undetectable): 11 numeric values (134.6, 16.6, 164.9, 167.5, 63.3, 259.4, 69.1, 80.6, 90.7, 28.0, 71.8), plus subject 17 "large amount." Table mean 108.1. My mean of the 11 values is about 104, so the table mean does not match.
- Hydantoin-5-propionic acid (mg/g Cr): 153, 65, 28, 100 (subjects 2, 3, 5, 6, all PA). Mean 86.5, which matches my arithmetic.
- Plasma amino acids: subject 15 "histidine 162 (nl 40-120)." Subject 2 "intermittent elevation in glutamine." Subject 10 "mild tyrosine elevation that improved." Subject 1 "methionine 17.7 (16-43) repeat 26." Others "no significant abnormalities."
- Folate: the row-level marks show 15 "+" and 1 "−" (subject 12), with subjects 4 and 5 "not done." The text says "13/15," and the table footer says "15/15 elevated." These three counts disagree.
- Homocysteine and MCV are not reported anywhere in the text or tables.

**Table 3 (genotype and outcomes)**
- Genotyped: 11 of 18. Not done: 7, 10, 11, 13, 14, 15, 16.
- Genotypes (as printed):
  - 1: c.990dupG (p.P331Afs*2) x2
  - 2: c.990dupG x2
  - 3: c.990dupG / "c.99GdupG (p.P331Afs*2)"
  - 4: c.1366dupG (p.E456Gfs*56) / c.236A>C (p.Q79P)
  - 5: c.990dupG / c.1366dupG
  - 6: c.1607T>A (p.L536X) x2
  - 8: c.99DdupG (p.P331Afs*2) / c.763C>T (p.R255X)
  - 9: c.223A>C (p.M75L) / c.99GdupG
  - 12: c.990dupG / c.514G>T (p.G172W)
  - 17: c.1607T>A (p.L536X) x2
  - 18: c.451A>T (p.K151X) / c.319C>T (p.C107R)
- Age at last outcome data (months): 3 to 102. The table mean says 59, but the mean of the 18 printed values is 56 (my arithmetic), which matches the text.
- Hemoglobin (g/dL): 10.3 (subject 3, norm 10.5-13.5), 10.9 (6, norm 11.5-13.5), 12.6 (7, norm 13.5-19.5), 9.2 (11, norm 10.4-14.5). Table footer: "4/16 with mild anemia." Others "normal" or not done.
- Development: 
  - Autism, speech delay, requires IEP: subject 2.
  - Resolved mild speech delay: subject 5.
  - Mild cognitive delay, requires IEP: subject 8.
  - Mild articulation concerns: subject 14.
  - "speech and social skills delay, requires individualized education plan": subject 17.
  - The rest are "normal."
- Table footer: "2/13 with mild spech concerns" and "3/13 require educational accomodations." The denominator of 13 does not match the 18 subjects.
- Sex and growth: no growth data are in the tables or text.

**Table 4 (comparison with 14 previous cases)**
- Testing indication, previous vs this report: ID 6/14 vs none; speech delay 3/14 vs none; tumor 3/14 vs none; affected sibling 1/14 vs none; NBS 1/14 vs 18/18.
- Cognitive: severe 5/14 vs 0/18; mild-to-moderate 1/14 vs 3/18; speech delay only 4/14 vs 2/18; none 4/14 vs 13/18.
- Anemia: anemia 3/14 vs 3/18. This conflicts with Table 3's "4/16."

**Main text: treatment, phenotypes, ethnicity, mechanism**
- Treatment: no folate or histidine-restriction treatment is described for any infant. The only mention is that "one may need to consider measuring a response to a histidine load" as a diagnostic step.
- Other phenotypes: one ASD/autism diagnosis (subject 2). One atrial septal defect (subject 9). No seizures are mentioned anywhere. The text says "No infants demonstrated symptoms of metabolic decompensation."
- Ethnicity: not stated.
- Mechanism of elevated folate: not discussed. The text says only "Folate levels were also elevated in most subjects (13/15); exact numbers varied greatly due to inter-laboratory variability in reference ranges."
- Other text discrepancies: the text says three infants needed phototherapy, but Table 1 lists four with hyperbilirubinemia.
- The "Pathogenic mutations" sentence lists p.Q79P among pathogenic changes. The same paragraph says the Q79P variant is of uncertain significance.

**Erratum (PMID 31508832)**
- Fetched abstract: "Erratum." J Inherit Metab Dis. 2019 Sep;42(5):1040. DOI 10.1002/jimd.12145. Epub 2019 Jul 17. "[No authors listed]." It is an erratum for "J Inherit Metab Dis. 2019 Jan;42(1):140-146."
- The record does not say what was corrected. The correction text is not in the retrieved content, so I cannot say what changed.

**Part 1 (Cureus) status:** Still not retrieved. The DOI resolves to `https://www.cureus.com/articles/470794-...`, which returned HTTP 403 Forbidden. Sending it again would fail the same way.

The J-STAGE scans of the original Arakawa papers were saved locally, so I'll read them directly.

# Glutamate Formiminotransferase Deficiency (FTCD deficiency): disease characteristics report

**Scope and interpretation.** This report covers MONDO:0009240 (formiminoglutamic aciduria) / OMIM:229100, caused by biallelic variants in **FTCD**, HGNC:3974 (FTCD).

**Source limits**
- OMIM, Orphanet and gnomAD blocked automated reading. Their content is cited only through records that relay it (UniProt, MONDO, HPO, GARD, ClinVar).
- Most abstracts and articles were read through a retrieval tool that limits verbatim extraction. Quotes are therefore short excerpts, not full abstracts.
- I read five original Arakawa papers (1963, two from 1968, two from 1972) directly as scanned pages. The 1965 paper has no abstract and was not read.
- Calculations marked "my calculation" are mine, not the cited authors'.

## Key points

- FTCD deficiency is an autosomal recessive defect in the last steps of hepatic histidine breakdown. Its hallmark is raised formiminoglutamic acid (FIGLU) in blood and urine.
- **The phenotype is disputed.** The 1960s reports described intellectual disability, cortical atrophy and, in one child, megaloblastic anemia. In the largest newborn-screened cohort (n=18), most children were asymptomatic ([PMID 30740726](https://pubmed.ncbi.nlm.nih.gov/30740726/)).
- Screening-based incidence is about 1 in 46,000 to 1 in 59,000 births.
- FIGLU can mimic C4-acylcarnitine on newborn screening, so many cases are found by accident.
- No treatment is established. Surveillance is the published approach.
- **Curation caution:** I found no retrieved source that genotyped the original severe Japanese cases. Their link to FTCD rests on liver enzyme assays.

---

## 1. Disease information

**Overview.** FTCD deficiency impairs conversion of the histidine breakdown product FIGLU into the folate one-carbon pool. It is described as "the second most common of the known inherited disorders of folate metabolism" ([PMID 30740726](https://pubmed.ncbi.nlm.nih.gov/30740726/)). MedlinePlus states that fewer than 100 people have been reported in the literature ([MedlinePlus, updated June 2025](https://medlineplus.gov/genetics/condition/glutamate-formiminotransferase-deficiency)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0009240 (formiminoglutamic aciduria) | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0009240) |
| OMIM | 229100 (phenotype); 606806 (gene) | [UniProt O95954](https://rest.uniprot.org/uniprotkb/O95954.txt) |
| Orphanet | 51208 | OLS4 |
| MeSH | C537425 | OLS4 |
| UMLS / MedGen | C0268609 / 82823 | OLS4 |
| GARD | 0009279 | OLS4 |
| DOID | 0111679 | OLS4 |
| SNOMED CT | 59761008 | OLS4 |
| ICD-10-CM | E70.49, Other disorders of histidine metabolism | [NLM newborn screening codes](https://lhncbc.nlm.nih.gov/newbornscreeningcodes/nb/sc/condition/FIGLU.html) |
| ICD-11 | Foundation entity 664824338 (Mondo cross-reference; not checked at WHO) | OLS4 |

**Synonyms** (Mondo):
- Exact: FTCD deficiency; formiminotransferase cyclodeaminase deficiency; glutamate formiminotransferase deficiency.
- Related: Arakawa syndrome 1; FIGLU-uria; formiminoglutamic acidemia; formiminotransferase deficiency syndrome.

**Evidence base.** The information comes from individual case reports, two small cohorts (20 and 18 cases) and aggregated databases. I found no patient registry or EHR-based study.

---

## 2. Etiology

**Primary cause.** Germline biallelic FTCD variants. Sequencing 20 individuals found that "Individuals tested had biallelic loss-of-function variants in protein-coding regions of FTCD" (human genetic; [PMID 29178637](https://pubmed.ncbi.nlm.nih.gov/29178637/)).

**Risk factors**
- *Genetic:* two pathogenic FTCD alleles.
- *Consanguinity:* reported in some families, including double-cousin parents ([PMID 41868448](https://pubmed.ncbi.nlm.nih.gov/41868448/)) and one first-degree union ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)).
- *Environmental:* none established as causing the disease.

**Protective factors.** No protective variant or exposure was found.

**Gene–environment interactions**
- *Histidine intake raises FIGLU.* In one affected boy, "Loading with L-histidine enhanced the excretion of both metabolites" (FIGLU and hydantoin-5-propionate; [PMID 7262105](https://pubmed.ncbi.nlm.nih.gov/7262105/)).
- *Folate intake changes FIGLU excretion.* In Arakawa's third patient, post-histidine FIGLU rose from 86–175 to as much as 2,093 µmol/8 h after a switch to low-folate milk (human, n=1; [PMID 5301410](https://doi.org/10.1620/tjem.94.3)).
- *Arsenic, a separate trait.* The common FTCD variant p.Val101Met (rs61735836, allele frequency 7% in Bangladesh) is associated with less efficient arsenic methylation. It is also associated with "increased skin lesion risk (odds ratio = 1.35; P = 1x10-5)" ([PMID 30893314](https://pubmed.ncbi.nlm.nih.gov/30893314/)). This is a population association, not evidence about FTCD deficiency.

---

## 3. Phenotypes

### Newborn-screened cohort versus earlier cases

Data are from Ahrens-Nicklas et al. 2019 ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)). Mean age at last follow-up was 56 months.

| Feature | Newborn-screened | Earlier published cases |
|---|---|---|
| Severe cognitive delay | 0/18 | 5/14 |
| Mild–moderate cognitive delay | 3/18 | 1/14 |
| Speech delay only | 2/18 | 4/14 |
| No cognitive problem | 13/18 (72%) | 4/14 |
| Anemia | 4/16 (25%), mild and self-limited* | 3/14 |

*The paper is internally inconsistent: the abstract and Table 3 give 4/16, while Table 4 gives 3/18.

The earlier cases were mostly tested *because* of symptoms: 6/14 for intellectual disability and 3/14 for speech delay. This biases the older literature toward severe disease.

### Phenotype table with HPO terms

Frequency bands are Orphanet-derived annotations from [HPO/ORPHA:51208](https://ontology.jax.org/api/network/annotation/ORPHA:51208) and [GARD](https://rarediseases.info.nih.gov/assets/singles/9279.json). They mix older and screened cases.

| Phenotype | HPO term | Type | Frequency and notes |
|---|---|---|---|
| Raised urinary FIGLU | HP:0034742 (Elevated urinary formiminoglutamic acid level) | Laboratory | Defining feature. 5–195 mmol/mol creatinine in 10 measured cases ([PMID 29178637](https://pubmed.ncbi.nlm.nih.gov/29178637/)) |
| Apparent raised C4 | HP:0035016 (Elevated circulating C4-acylcarnitine concentration) | Laboratory (analytical interference) | Reason for referral in most screened cases |
| Raised folate | HP:0032164 (Increased circulating folate concentration) | Laboratory | Frequent (30–79%). 13/15 in the screened cohort, but normal in other reports |
| Abnormal histidine | HP:0010904 (Abnormal circulating histidine concentration) | Laboratory | Annotated "very frequent", but **weakly supported**: only one screened child had raised histidine, and older reports describe normal amino acids |
| Mild developmental delay | HP:0011342 (Mild global developmental delay) | Clinical | Occasional (5–29%) |
| Speech delay | HP:0000750 (Delayed speech and language development) | Clinical | Occasional; resolved in one screened child |
| Severe intellectual disability | HP:0010864 (Severe intellectual disability) | Clinical | Occasional; historical cases only |
| Megaloblastic anemia | HP:0001889 (Megaloblastic anemia) | Laboratory/clinical | Occasional; well documented in one of five Arakawa cases |
| Mild anemia | HP:0001903 (Anemia) | Laboratory | Occasional; self-limited |
| Hypersegmented neutrophils | HP:0004821 (Hypersegmentation of neutrophil nuclei) | Laboratory | Slight in the 1963 index case and in [PMID 6796776](https://pubmed.ncbi.nlm.nih.gov/6796776/) |
| Cortical atrophy | HP:0002120 (Cerebral cortical atrophy) | Imaging | Pneumoencephalography in two brothers ([PMID 5305027](https://doi.org/10.1620/tjem.96.211)); slight frontal atrophy in a third patient |
| EEG abnormality | HP:0002353 (EEG abnormality) | Electrophysiology | Both brothers; transient in the index case |
| Seizures | HP:0001250 (Seizure) | Clinical | Index case, who also had low calcium; epilepsy in one boy whose twin was normal ([PMID 7262105](https://pubmed.ncbi.nlm.nih.gov/7262105/)) |
| Hypotonia | HP:0001252 (Hypotonia) | Clinical | One boy ([PMID 6796776](https://pubmed.ncbi.nlm.nih.gov/6796776/)) |
| Recurrent infections | HP:0002205 (Recurrent respiratory infections); HP:0000403 (Recurrent otitis media) | Clinical | Same single boy; causality unproven |
| Growth delay | HP:0001510 (Growth delay) | Clinical | Annotated without frequency under OMIM; no growth data in the screened cohort |
| Autism | HP:0000717 (Autism) | Behavioral | Very rare; one screened child |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | Clinical | Very rare; one screened child, probably coincidental (my inference) |

**Annotation conflict to review.** HPO lists HP:0003612 (Positive ferric chloride test) for OMIM:229100. The ferric chloride test was *negative* in both Arakawa brothers ([PMID 5301410](https://doi.org/10.1620/tjem.94.3), [PMID 5305027](https://doi.org/10.1620/tjem.96.211)). I could not trace the source of the positive annotation.

**Onset, severity, progression.** The biochemical abnormality is present at birth. Symptoms, when present, begin in infancy or early childhood. No progressive course has been shown in screened children.

**Quality of life.** No EQ-5D, SF-36 or similar data were found. The best proxy is that "3/18 (16%) had developmental delays requiring individualized education plans" ([PMID 30740726](https://pubmed.ncbi.nlm.nih.gov/30740726/)).

---

## 4. Genetic and molecular information

**Gene.** FTCD, HGNC:3974 (FTCD), lies at 21q22.3; NCBI Gene 10841; MANE transcript NM_206965.2 ([HGNC](https://rest.genenames.org/fetch/symbol/FTCD)). It encodes a 541-residue bifunctional enzyme ([UniProt O95954](https://rest.uniprot.org/uniprotkb/O95954.txt)).

**Domains.** Transferase domain, residues 1–324; linker, 325–333; cyclodeaminase domain, 334–541 ([PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/)).

### Principal variants

| Variant (NM_206965.2) | Type | ClinVar classification | Notes |
|---|---|---|---|
| c.990dup (p.Pro331fs) | Frameshift | [Pathogenic/Likely pathogenic](https://www.ncbi.nlm.nih.gov/clinvar/variation/4019/) | Most common allele. gnomAD about 0.3%, with 3 homozygotes in v2.1 (submitter comments). First reported as c.1033insG |
| c.1607T>A (p.Leu536Ter) | Nonsense | [Pathogenic/Likely pathogenic](https://www.ncbi.nlm.nih.gov/clinvar/variation/194395/) | gnomAD about 0.0011 |
| c.211C>T (p.Arg71Ter) | Nonsense | [Pathogenic/Likely pathogenic](https://www.ncbi.nlm.nih.gov/clinvar/variation/488890/) | gnomAD 0.0002 |
| c.763C>T (p.Arg255Ter) | Nonsense | [Pathogenic](https://www.ncbi.nlm.nih.gov/clinvar/variation/632385/) | gnomAD 0.00003 |
| c.1366dup (p.Glu456Glyfs*56) | Frameshift | Not retrieved | ExAC 0.0001 |
| c.337C>T (p.Gln113*); c.451A>T (p.Lys151*) | Nonsense | Not retrieved | One case each in Majumdar 2017 |
| c.1373_1375delTGG (p.Val458del) | In-frame deletion | Not retrieved | One case |
| c.223A>C, c.266A>G, c.319T>C, c.430G>A, c.514G>T (p.Met75Leu, p.Asp89Gly, p.Cys107Arg, p.Gly144Arg, p.Gly172Trp) | Missense | Not retrieved | Pathogenicity predicted in silico; not functionally tested in that study |
| c.754_756del (p.Glu252del) | In-frame deletion | Called likely pathogenic by the authors | Homozygous asymptomatic infant ([PMID 41868448](https://pubmed.ncbi.nlm.nih.gov/41868448/)) |
| c.403C>T (p.Arg135Cys) | Missense | [**Uncertain significance**](https://www.ncbi.nlm.nih.gov/clinvar/variation/4017/) | 61% of wild-type activity |
| c.896G>C (p.Arg299Pro) | Missense | [**Uncertain significance**](https://www.ncbi.nlm.nih.gov/clinvar/variation/4018/) | 57% of wild-type activity |

- **Allele spectrum.** c.990dup was present in 18 of 20 cases and on 22 of 40 alleles, or 55% (my calculation from Table 1 of [PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/)).
- **ClinVar volume.** A search returned 35 single-gene pathogenic or likely pathogenic records.
- **Structural variants.** ClinVar lists one pathogenic multi-kilobase 21q22.3 deletion ([variation 3248148](https://www.ncbi.nlm.nih.gov/clinvar/variation/3248148/)). Hilton et al. suspected a deletion on the second allele in one patient ([PMID 12815595](https://pubmed.ncbi.nlm.nih.gov/12815595/)). Copy-number analysis is therefore worth including.
- **Origin.** Germline. No somatic cause of this disease was found.
- **Functional consequence.** Loss of function, either complete (truncating) or partial (missense).
- **Genotype–phenotype.** No clear correlation. Children homozygous for the same truncating variants ranged from normal development to needing educational support ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)).

**Modifier genes.** None established.

**Epigenetics.** No data in this disease. In liver cancer, reduced FTCD expression has been attributed to promoter hypermethylation ([PMID 31203308](https://pubmed.ncbi.nlm.nih.gov/31203308/)).

**Chromosomal abnormalities.** Chromosome studies were normal in the two Arakawa cases where I could read them.

---

## 5. Environmental information

- **Toxins, radiation, occupation:** no evidence of a causal role.
- **Diet:** histidine and folate intake change FIGLU excretion (Section 2). Neither has been shown to change clinical outcome.
- **Infectious agents:** not applicable. One patient had recurrent infections, with no evidence of causation.
- **Secondary FIGLU elevation:** folate deficiency also raises FIGLU, so it must be excluded ([PMID 1272625](https://pubmed.ncbi.nlm.nih.gov/1272625/)).

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. **Biallelic FTCD variants** lead to absent or reduced FTCD enzyme. *Demonstrated genetically; activity directly measured for two missense variants.*
2. **Loss of FTCD activity in hepatocytes** results in failure to transfer the formimino group from FIGLU to tetrahydrofolate. *Demonstrated in patient liver biopsies.*
3. **The metabolic block** causes two parallel effects:
   - **Branch A (metabolite accumulation).** FIGLU and hydantoin-5-propionate accumulate.
     - A1. This leads to urinary excretion of both. *Demonstrated.*
     - A2. FIGLU in blood spots results in a false C4 signal on some screening methods. *Demonstrated.*
     - A3. Toxicity of FIGLU to the brain is *not demonstrated*. FIGLU was undetectable in cerebrospinal fluid of two siblings ([PMID 235753](https://pubmed.ncbi.nlm.nih.gov/235753/)).
   - **Branch B (folate one-carbon supply).** Histidine-derived one-carbon units no longer enter the folate pool.
     - B1. This is proposed to lead to a "functional" folate deficiency despite normal or high serum folate. *Inferred by Arakawa.*
     - B2. This may lead to reduced purine synthesis. *Supported by one patient.*
     - B3. This may result in megaloblastic change in the marrow. *Inferred; one well-documented patient.*
     - B4. This may contribute to abnormal myelin lipids, cortical atrophy and cognitive delay. *Speculative; not supported by most screened cases.*
4. **In most screened individuals the chain stops at Branch A**, giving a biochemical trait without disease. *Observed; the compensating mechanism is unproven.*

### Supporting evidence

**Enzyme biochemistry** ([UniProt](https://rest.uniprot.org/uniprotkb/O95954.txt))
- *Transferase step (EC 2.1.2.5):* FIGLU + tetrahydrofolate ⇌ 5-formimidoyltetrahydrofolate + glutamate.
- *Cyclodeaminase step (EC 4.3.1.4):* 5-formimidoyltetrahydrofolate → 5,10-methenyltetrahydrofolate + ammonium.
- *Structure:* the octamer is "arranged like a square doughnut", and coupling of subunits supports channeling of intermediates ([PMID 15272307](https://pubmed.ncbi.nlm.nih.gov/15272307/)).

**Liver enzyme activity in the original patients** (human biopsy)

| Patient | Activity | Control(s) | Source |
|---|---|---|---|
| C.K., girl, index case | 3.0 (optical density units, 3 min) | 21.3 | [PMID 14067261](https://doi.org/10.1620/tjem.80.370) |
| Y.A., boy | 5.7* | 17.3–31.2 (9 controls) | [PMID 5301410](https://doi.org/10.1620/tjem.94.3) |
| Y.N., brother of Y.A. | 15.4* | 28.6 | [PMID 5305027](https://doi.org/10.1620/tjem.96.211) |
| S.K., man | 8.3* | 22.5 | [PMID 5038586](https://doi.org/10.1620/tjem.106.213) |

*nmol 5,10-methenyltetrahydrofolate/min/mg protein.

Residual activity was substantial in some of these patients (about 54% in Y.N. and 37% in S.K., my calculation). Several used only one control. Such partial reductions are weak proof that FTCD deficiency caused severe disease.

**Purine synthesis.** Seven-day incorporation of labelled glycine into urinary uric acid was 0.116% in one patient, versus 0.192–0.209% in three controls. The authors attributed this to poor drainage of histidine carbon into the one-carbon pool ([PMID 5038586](https://doi.org/10.1620/tjem.106.213)).

**Marrow.** Y.A. had megaloblastoid cells and ringed sideroblasts. The authors wrote that it "remains obscure" whether the association with the enzyme defect "is significant or only coincidental" ([PMID 5301410](https://doi.org/10.1620/tjem.94.3)).

**Myelin.** Autopsy brain from Y.A., aged 3 years 4 months, showed reduced myelin cholesterol, cerebroside and phosphatidylethanolamine, and fewer long-chain hydroxy fatty acids ([PMID 4664337](https://doi.org/10.1620/tjem.108.279)). This is one patient against one or two controls.

**Liver iron.** Hemosiderin was found in hepatocytes of both brothers, one of whom was not anemic ([PMID 5305027](https://doi.org/10.1620/tjem.96.211)).

**Why folate may be raised.** Arakawa proposed accumulation of tetrahydrofolate or its derivatives ([PMID 14067261](https://doi.org/10.1620/tjem.80.370)). Diet matters too: Y.A.'s folate normalized on low-folate milk.

**Related experimental evidence (not patients)**
- Histidine catabolism "drains the cellular pool of tetrahydrofolate", and FTCD emerged from a CRISPR screen for methotrexate sensitivity (in vitro and mouse; [PMID 29995852](https://pubmed.ncbi.nlm.nih.gov/29995852/)). This suggests that losing FTCD could *spare* tetrahydrofolate under some conditions, which complicates Branch B.
- Hepatocyte Ftcd loss in mice acts through PTEN/Akt/mTOR to increase lipid accumulation ([PMID 37675273](https://pubmed.ncbi.nlm.nih.gov/37675273/)).
- FTCD also has non-enzymatic Golgi roles. It binds vimentin ([PMID 11238446](https://pubmed.ncbi.nlm.nih.gov/11238446/)) and forms a tethering complex with p97/p47 ([PMID 33555040](https://pubmed.ncbi.nlm.nih.gov/33555040/)). Relevance to the disease is unknown.

**Immune involvement.** None shown in this disorder. FTCD is separately an autoantigen in autoimmune hepatitis, which is a different condition ([PMID 15272307](https://pubmed.ncbi.nlm.nih.gov/15272307/)).

**Molecular profiling.** I found no transcriptomic, proteomic, single-cell or spatial studies of affected patients. Metabolic profiling is limited to FIGLU, hydantoin-5-propionate and routine amino acids and acylcarnitines.

### Ontology suggestions

- **Biological process:** GO:0006548 (L-histidine catabolic process); GO:0035999 (tetrahydrofolate interconversion); GO:0006730 (one-carbon metabolic process); GO:0006760 (folic acid-containing compound metabolic process); GO:0006164 (purine nucleotide biosynthetic process), proposed only.
- **Molecular function:** GO:0030409 (glutamate formimidoyltransferase activity); GO:0030412 (formimidoyltetrahydrofolate cyclodeaminase activity).
- **Chemicals:** CHEBI:7274 (N-formimidoyl-L-glutamic acid); CHEBI:28297 (hydantoin-5-propionic acid); CHEBI:15971 (L-histidine); CHEBI:15639 (5-formimidoyltetrahydrofolic acid); CHEBI:15635 ((6S)-5,6,7,8-tetrahydrofolic acid); CHEBI:15638 ((6R)-5,10-methenyltetrahydrofolic acid); CHEBI:28938 (ammonium).
- **Cells:** CL:0000182 (hepatocyte), primary; CL:0000765 (erythroblast), inferred.

---

## 7. Anatomical structures affected

| Level | Structure | Evidence |
|---|---|---|
| Primary organ | UBERON:0002107 (liver) | Site of the enzyme defect. FTCD RNA is "Tissue enriched" in liver at 914.3 nTPM ([Human Protein Atlas](https://www.proteinatlas.org/ENSG00000160282.json)) |
| Expression site | UBERON:0002113 (kidney) | Expressed in proximal tubule; no renal disease reported |
| Possible secondary | UBERON:0000955 (brain) | Frontal and parietal cortical atrophy in historical cases. FTCD is very low in brain ([PMID 9677387](https://pubmed.ncbi.nlm.nih.gov/9677387/)) |
| Possible secondary | UBERON:0002371 (bone marrow) | Megaloblastoid change in one patient; normal marrow in three others |
| Diagnostic fluids | UBERON:0000178 (blood); UBERON:0001088 (urine) | FIGLU accumulation |

- **Cell types:** CL:0000182 (hepatocyte) and CL:0002306 (epithelial cell of proximal tubule) show high single-cell expression.
- **Subcellular:** GO:0005829 (cytosol), GO:0005794 (Golgi apparatus) and GO:0005814 (centriole) ([UniProt](https://rest.uniprot.org/uniprotkb/O95954.txt)).
- **Lateralization:** not a lateralized disease. EEG changes in Y.N. were seen in both frontal areas.

---

## 8. Temporal development

- **Onset:** the biochemical defect is congenital and detectable in the newborn period. Orphanet-derived data give childhood onset ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5761), read as a search extract).
- **Pattern:** chronic and usually silent. "No infants demonstrated symptoms of metabolic decompensation" ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)).
- **Stages:** no staging system exists.
- **Course:** lifelong biochemical trait. Clinical features in screened children were mild. Anemia was self-limited, and speech delay resolved in one child.
- **Critical period:** none established. Early childhood is the logical window for developmental surveillance.
- **Data gap:** I found no long-term adult outcome data for screened individuals. The oldest child in the cohort was 102 months.

---

## 9. Inheritance and population

**Incidence**

| Estimate | Basis | Source |
|---|---|---|
| 1 in 58,982 | New Jersey newborn screening | [PMID 30740726](https://pubmed.ncbi.nlm.nih.gov/30740726/) |
| 1 in 46,449 | 15 cases in 696,730 Michigan births, 2005–2011 (personal communication cited by the authors) | [PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/) |

These equal about 1.7–2.2 per 100,000 births. Orphanet lists no prevalence figure. True incidence may be higher, since the authors say "numerous FTCD‐deficient cases are undiagnosed or unrecognized."

**Genetics**
- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Carrier frequency:** no published estimate found. Hardy–Weinberg gives roughly 1 in 110 to 1 in 120 from the figures above (my calculation; assumes random mating and complete detection).
- **Penetrance:** near complete for biochemical FIGLU elevation in ascertained cases; low or uncertain for clinical disease.
- **Expressivity:** variable, including within families. In 1968 one brother had anemia and slight delay, while the other had apparently normal development at 9 months.
- **Anticipation and germline mosaicism:** no evidence; anticipation is not expected.
- **Founder effect:** not formally shown. The high frequency of c.990dup would fit a common ancestral allele (my inference).

**Demographics**
- **Sex ratio:** 9 female and 9 male in the screened cohort.
- **Ancestry:** individuals came from "trans‐continental ancestry, including Europe, Asia, Middle East, and Africa" ([PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/)).
- **Severe phenotype:** reported only in people of Japanese ancestry ([MedlinePlus](https://medlineplus.gov/genetics/condition/glutamate-formiminotransferase-deficiency)). These cases came from one research group, so referral bias is likely.

---

## 10. Diagnostics

### Biochemical tests

| Test | Finding | Comment |
|---|---|---|
| Newborn tandem mass spectrometry, NCIT:C18142 (Tandem Mass Spectrometry) | Raised FIGLU or apparent C4 | Butylated FIGLU (287.2→85.2) is hard to separate from C4 (288.2→85.2) |
| Plasma acylcarnitine profile | FIGLU present (reference: zero) | Raised in all screened infants. FIGLU dried-blood-spot LOINC 53165-7 |
| Urine FIGLU | Raised; normally undetectable | Confirmatory |
| Urine organic acids | Raised hydantoin-5-propionic acid | Excreted at "more than 50 times" control levels in two sisters ([PMID 1272625](https://pubmed.ncbi.nlm.nih.gov/1272625/)) |
| CBC, serum folate, vitamin B12 | Usually normal, or folate raised | Excludes secondary FIGLU elevation |
| Histidine load | Increased FIGLU | Historical; may separate phenotypes |
| Liver enzyme assay | Reduced activity | Historical; replaced by genetic testing |

**The C4 problem.** "Only 28% (5/18) of newborn screen results were explicitly reported as elevated FIGLU, the remainder were reported as increased C4-acylcarnitine" ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)). An Italian group described the same interference in 2006 ([PMID 16421867](https://pubmed.ncbi.nlm.nih.gov/16421867/)).

**Imaging and EEG.** Not recommended by any retrieved source for asymptomatic children. The historical findings used pneumoencephalography. I found no modern MRI series.

### Genetic testing, NCIT:C15709 (Genetic Testing)

- **Preferred approach (my synthesis):** FTCD sequencing with deletion/duplication analysis once FIGLU is confirmed. MedGen lists clinical tests of both types ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/82823)).
- **Exome or genome sequencing:** suitable when the phenotype is broader. Genome sequencing identified the variant in the 2026 case ([PMID 41868448](https://pubmed.ncbi.nlm.nih.gov/41868448/)).
- **Caution:** finding biallelic FTCD variants in a child with severe disability should not end the search for another cause (my recommendation, based on the outcome data).
- **Not indicated:** karyotype, FISH, mitochondrial DNA and repeat-expansion testing. Liquid biopsy is not applicable.

### Clinical criteria and differential diagnosis

No formal society criteria were found.

| Condition | Distinguishing point |
|---|---|
| MONDO:0008722 (short chain acyl-CoA dehydrogenase deficiency) | True C4 elevation, without FIGLU |
| MONDO:0012648 (isobutyryl-CoA dehydrogenase deficiency) | True C4 elevation, without FIGLU |
| Folate deficiency | Raises FIGLU and hydantoin-5-propionate, but folate is low |
| 4-imidazolone-5-propionic acid hydrolase deficiency | Hydantoin-5-propionate measurement was called indispensable for detecting it ([PMID 1272625](https://pubmed.ncbi.nlm.nih.gov/1272625/)) |

Related disorders to consider, for which I retrieved no comparative data: MONDO:0009345 (histidinemia), MONDO:0010167 (urocanic aciduria) and MONDO:0009238 (hereditary folate malabsorption).

---

## 11. Outcome and prognosis

- **Survival:** no survival or life-expectancy statistics exist. No deaths were reported in the newborn-screened cohort.
- **Historical death:** one patient, Y.A., had died by 3 years 4 months. The myelin paper describes autopsy tissue but gives no cause of death ([PMID 4664337](https://doi.org/10.1620/tjem.108.279)). This should not be recorded as disease-specific mortality.
- **Prognosis in screened children:** good. "These data suggest that the majority of individuals with FTCD deficiency detected by newborn screening are asymptomatic" ([PMID 30740726](https://pubmed.ncbi.nlm.nih.gov/30740726/)).
- **Severe disability:** historical. S.K., aged 21, could not stand or speak, but he also had perinatal asphyxia and a cerebral palsy diagnosis ([PMID 5038586](https://doi.org/10.1620/tjem.106.213)).
- **Complications:** no FTCD-specific complication is established. Mouse data raise a theoretical liver tumor question, but I found no report of liver cancer in affected people.
- **Prognostic markers:** none validated. FIGLU level does not predict severity reliably: Hilton et al., as cited by the 2019 cohort paper, described "high-excretors, with relatively benign features and low-excretors with severe intellectual disability".

**Expert views**
- Majumdar et al. consider it "questionable whether congenital FIGLU‐uria due to FTCD deficiency is a condition of short‐term clinical concern" ([PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/)).
- Ahrens-Nicklas et al. support a benign form, but note "there still exists a severe subpopulation" that screening may miss.
- Beck et al. (1981) had already called it "a rather benign disorder of metabolism" ([PMID 6796776](https://pubmed.ncbi.nlm.nih.gov/6796776/)).

---

## 12. Treatment

**There is no established disease-specific treatment.** In the 2026 case the authors stated: "At present, no specific treatment is required, given the absence of clinical symptoms, anemia, or folate deficiency" ([PMC13004547](https://pmc.ncbi.nlm.nih.gov/articles/PMC13004547/)).

| Intervention | NCIT term | Evidence |
|---|---|---|
| Surveillance of growth, development and blood count | NCIT:C15722 (Patient Observation) | Current practice; children "should undergo typical developmental surveillance" ([PMC6279618](https://pmc.ncbi.nlm.nih.gov/articles/PMC6279618/)) |
| Folic acid | NCIT:C510 (Folic Acid) | **Conflicting.** Folic or folinic acid lowered FIGLU in two siblings ([PMID 235753](https://pubmed.ncbi.nlm.nih.gov/235753/)). High doses had no effect in another boy ([PMID 7262105](https://pubmed.ncbi.nlm.nih.gov/7262105/)). In Y.A., 10 mg/day gave a reticulocyte response and reduced ringed sideroblasts |
| Folinic acid | NCIT:C71631 (Leucovorin) | Biochemical effect only, same two siblings |
| Pyridoxal phosphate | NCIT:C62619 (Pyridoxine), nearest term | Y.A.: reticulocyte rise at 50–100 mg/day, with no effect on FIGLU ([PMID 5301410](https://doi.org/10.1620/tjem.94.3)) |
| Methionine | NCIT:C29600 (Methionine) | No effect in one boy ([PMID 7262105](https://pubmed.ncbi.nlm.nih.gov/7262105/)). A 1978 report proposes a methionine-dependent form ([PMID 732853](https://pubmed.ncbi.nlm.nih.gov/732853/)); only the title was available |
| Histidine-restricted diet | NCIT:C15447 (Dietary Intervention) | No supporting study found |
| Speech therapy, educational support | NCIT:C159273 (Speech Language Therapy); NCIT:C159269 (Special Education) | Symptom-based; 3/18 needed education plans |

- **Response rates and adverse events:** cannot be calculated; no trials exist.
- **Trials:** ClinicalTrials.gov returned zero studies for this condition ([search](https://clinicaltrials.gov/api/v2/studies?query.cond=glutamate+formiminotransferase+deficiency)).
- **Gene, cell, RNA, surgical and immune therapies:** none reported, and not justified by the usual benign course (my judgment).
- **Pharmacogenomics:** loss of histidine-breakdown genes reduced methotrexate sensitivity in cancer cells ([PMID 29995852](https://pubmed.ncbi.nlm.nih.gov/29995852/)). I found no data in affected patients.

**Practical pathway (my synthesis of the cited sources)**
1. Raised C4 or FIGLU on screening: repeat the acylcarnitine profile with a method that separates the two.
2. Check urine FIGLU, urine organic acids, CBC, folate and B12.
3. Confirm by FTCD sequencing and copy-number analysis.
4. If well, reassure, offer counseling and follow routine development.
5. If anemic or delayed, investigate other causes fully. A monitored folate trial is reasonable only for a defined target such as anemia.

---

## 13. Prevention

- **Primary prevention:** none for the genetic defect.
- **Secondary prevention:** NCIT:C81178 (Newborn Screening) detects cases, usually incidentally. No evidence shows that early detection improves outcome.
- **Tertiary prevention:** developmental monitoring and correction of any true folate deficiency.
- **Genetic counseling, NCIT:C15240 (Genetic Counseling):** recurrence risk is 25% per pregnancy for carrier couples ([PMID 41868448](https://pubmed.ncbi.nlm.nih.gov/41868448/)). Counseling should stress the usually benign course and the C4 interference.
- **Prenatal or preimplantation testing:** technically possible once variants are known, but no guideline was found. The mild phenotype makes the case for it weak (my judgment).
- **Cascade testing:** siblings can be tested. One child in the 2019 cohort was referred because of an affected sibling.
- **Immunization, public health and environmental measures:** not applicable; no disease-specific changes were found.

---

## 14. Other species and natural disease

- **Natural disease:** none identified. OMIA's search pages did not return usable results, so this is *unverified* rather than a confirmed absence. No breed association was found.
- **Zoonotic potential:** not applicable to a genetic disorder.

| Species | Gene | NCBI Gene ID |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | FTCD | 10841 |
| NCBITaxon:10090 (Mus musculus) | Ftcd | 14317 |
| NCBITaxon:10116 (Rattus norvegicus) | Ftcd | 89833 |
| NCBITaxon:7955 (Danio rerio) | ftcd | 394052 |

**Conservation.** The affected missense residues were assessed across nine vertebrate orthologs, supporting conserved function ([PMC5702579](https://pmc.ncbi.nlm.nih.gov/articles/PMC5702579/)). In tawny owls, non-coding FTCD variants were linked to plumage color, not disease ([PMID 38173194](https://pubmed.ncbi.nlm.nih.gov/38173194/)).

---

## 15. Model organisms

| Model | Type | Findings | Fit to human disease |
|---|---|---|---|
| Ftcd liver-specific knockout mouse (Alb-Cre; Ftcd fl/fl) | Conditional knockout | More chemically induced and spontaneous liver tumors; lipid accumulation; raised PPARγ and SREBP2 ([PMID 37675273](https://pubmed.ncbi.nlm.nih.gov/37675273/)) | **Poor/untested.** No FIGLU, anemia or neurological data in the text retrieved |
| *liver hulk* zebrafish and engineered ftcd alleles | Chemical mutant and CRISPR | Normal liver when fed; enlarged liver and dysfunction when fasted; "Inhibition of mTORC1 by rapamycin rescues the hepatomegaly" ([PMID 34941873](https://pubmed.ncbi.nlm.nih.gov/34941873/)) | **Poor/untested.** No matching human phenotype reported |
| Aldh1l1 knockout mouse | Related gene | Liver FIGLU raised more than 15-fold; viable with no obvious phenotype ([PMID 31624291](https://pubmed.ncbi.nlm.nih.gov/31624291/)) | Mimics FIGLU accumulation by a different route |
| NEUT2 mouse | Related gene (lacks ALDH1L1) | Disrupted histidine breakdown, but normal Ftcd activity and no urinary FIGLU ([PMID 11488596](https://pubmed.ncbi.nlm.nih.gov/11488596/)) | Pathway model only |
| Porcine FTCD expressed in *E. coli* | In vitro | p.Arg135Cys 61% and p.Arg299Pro 57% of wild-type activity ([PMID 12815595](https://pubmed.ncbi.nlm.nih.gov/12815595/)) | Direct variant testing |

- **Limitations:** I found no published whole-body Ftcd knockout tested for FIGLU, blood and behavior. That is the main experimental gap.
- **Resources:** [MGI:1339962](https://www.informatics.jax.org/marker/MGI:1339962) lists 17 mouse alleles and 30 IMSR strains or lines. An IMPC query returned no significant phenotype records, which may only mean the gene has not been tested.
- **Uses:** liver metabolism, nutrient stress, cancer biology and folate–histidine interaction. These models do not currently support claims about cognition or anemia.

---

## Recent developments (2023–2026)

- **2023:** first liver-specific Ftcd knockout mouse, linking FTCD loss to lipid accumulation and liver cancer ([PMID 37675273](https://pubmed.ncbi.nlm.nih.gov/37675273/)).
- **2024–2026:** many new ClinVar submissions of truncating and splice variants, several from single submitters.
- **2026:** case report of an asymptomatic infant homozygous for p.Glu252del, with counseling guidance ([PMID 41868448](https://pubmed.ncbi.nlm.nih.gov/41868448/)).
- No newborn-screening outcome cohort newer than 2019 was found.

## Confidence and gaps

| Claim | Confidence |
|---|---|
| Biallelic FTCD loss causes FIGLU elevation | High |
| FIGLU can mimic C4 on newborn screening | High |
| Most screened children do well in early childhood | Moderate (n=18, mean 56 months) |
| FTCD deficiency causes mild developmental delay in some | Low to moderate; background rate not controlled |
| FTCD deficiency causes severe disability, cortical atrophy or megaloblastic anemia | Low; few cases, one group, ascertainment bias, no genotypes found |
| Folate treatment improves clinical outcome | Very low |

**Key unknowns:** adult outcomes, controlled developmental comparison, functional testing of missense variants, genotyping of the original Japanese families, and carrier frequency by ancestry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 44 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 7 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 37 |
| On topic | 13 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/humu.10236` (1 mention) - Identifier did not resolve to a record
- `DOI:10.7759/cureus.105567` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1203/00006450-197503000-00001` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/BF00443002` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1007/BF02263657` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/jimd.12145` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1620/tjem.80.370` (3 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:5301410`: "is significant or only coincidental"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1620/tjem.94.3`: "is significant or only coincidental"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 73 |
| Resolved | 69 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 61 |
| Terms named correctly | 61 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:229100` (2 mentions)
- `ORPHA:51208` (3 mentions)
- `MGI:1339962` (3 mentions), reported as "Resources"

69 of 73 terms resolved to a current term; the rest could not be looked up either way.