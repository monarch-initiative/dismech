---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-23T16:25:56.825109'
end_time: '2026-12-23T16:35:04.798590'
duration_seconds: 547.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: BNAR Syndrome
  mondo_id: MONDO:0012165
  category: Mendelian
  causal_genes: FREM1
  omim_id: OMIM:608980
  synonyms: bifid nose with or without anorectal and renal anomalies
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
  web_search_requests: 3
  num_turns: 17
  total_cost_usd: 1.6285742600000002
  session_id: 1d9ae52f-c4ef-4d53-9168-2b885aab60e1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 212
  retrieval_calls: 210
  assistant_text_blocks: 2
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
citation_count: 33
reference_validation:
  total_references: 45
  verified: 43
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.044
  quotes_checked: 8
  quotes_valid: 8
  relevance_assessed: 43
  on_topic: 27
  off_topic: 4
  off_topic_references:
  - PMID:38719265
  - PMID:22613833
  - PMID:33828019
  - PMC:PMC2771395
  unresolved_references:
  - DOI:10.1111/cge.13821
  - DOI:10.1371/journal.pgen.1002278
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 67
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 52
  labels_matching: 52
  not_configured: 1
  not_configured_terms:
  - OMIM:608980
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** BNAR Syndrome
- **MONDO ID:** MONDO:0012165 (if available)
- **Causal gene(s):** FREM1
- **OMIM:** OMIM:608980
- **Synonyms:** bifid nose with or without anorectal and renal anomalies
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **BNAR Syndrome** covering all of the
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

## Access problems

- **PubMed pages:** All ten `pubmed.ncbi.nlm.nih.gov/<PMID>/` fetches returned HTTP 203 with a browser-check page, so no PubMed content was read. I used the Europe PMC search endpoint you listed for every PMID. I did not retry.
- **Alazami 2009 full text:** `pmc.ncbi.nlm.nih.gov/articles/PMC2771395/` returned a reCAPTCHA page. PMC2771395 is not the Alazami article. Europe PMC gives the PMCID as **PMC2771533**. Its `fullTextXML` returned **HTTP 500**. That status is not one I retry, so this is a permanent failure and sending the URL again would fail the same way. I have no full text for Alazami 2009, so no patient-level data.
- **Chen 2023 and Gu 2021 full texts:** Both were retrieved through Europe PMC `fullTextXML`. The Chen text was truncated, so I read it in two windows. The last ~27,000 characters (reference list and back matter) were summarized by the tool, not read verbatim. They contained nothing I needed beyond the ClinVar IDs, which appear in the verbatim text.
- Five of the ten PMIDs (11822703, 32926405, 28111185, 33038106, 37470964) have no PMC full text. Europe PMC lists them as closed access.

All quotes below are at or under 125 characters, and prose is paraphrased. The Europe PMC pages are marked as non-preapproved, so I kept verbatim quotes to a minimum.

## Abstracts (Europe PMC search JSON, one record per PMID)

**1. PMID 11822703**
- Citation: Al-Gazali LI, Bakir M, Hamud OA, Gerami S. An autosomal recessive syndrome of nasal anomalies associated with renal and anorectal malformations. Clin Dysmorphol. 2002 Jan;11(1):33-38. doi:10.1097/00019605-200201000-00007.
- Summary: A consanguineous Arab family with four affected children. Features are bifid nose, renal agenesis, and variable anorectal malformation. The authors propose a new autosomal recessive syndrome. The paper predates FREM1 and has no molecular data, variants, zygosity, or functional work.
- Quotes: "We report a consanguineous Arab family with four children affected with bifid nose"; "a previously undescribed autosomal recessive syndrome"

**2. PMID 19732862**
- Citation: Alazami AM, Shaheen R, Alzahrani F, Snape K, Saggar A, Brinkmann B, Bavi P, Al-Gazali LI, Alkuraya FS. FREM1 mutations cause bifid nose, renal agenesis, and anorectal malformations syndrome. Am J Hum Genet. 2009 Sep;85(3):414-418. doi:10.1016/j.ajhg.2009.08.010. PMCID PMC2771533. Erratum: Am J Hum Genet 2009 Nov;85(5):756.
- Summary: Linkage analysis in the 2002 Egyptian family and two other families with a similar phenotype found a shared homozygous region at 9p22.2-p23. Candidate-gene analysis found homozygous frameshift and missense FREM1 mutations. The abstract gives no cDNA or protein notation, family sizes, or allele frequencies. In situ hybridization showed Frem1 expression in the midline of E11.5 mouse embryos. The authors suggest BNAR may be a variant of Fraser syndrome.
- Quotes: "Candidate-gene analysis revealed homozygous frameshift and missense mutations in FREM1"; "In situ hybridization experiments demonstrated gene expression of Frem1 in the midline of E11.5 mouse embryos"

**3. PMID 32926405**
- Citation: Brischoux-Boucher E, Dahlen E, Gronier C, Nobili F, Marcoux E, Alkuraya FS, Van Maldergem L. Bifid nose as the sole manifestation of BNAR syndrome, a FREM1-related condition. Clin Genet. 2020 Nov;98(5):515-516. doi:10.1111/cge.13821. Letter (case report).
- Summary: The letter describes nine BNAR cases in three unrelated families since 2002. Biallelic FREM1 missense or nonsense mutations were first found in the Egyptian family, then in families from Afghanistan and Pakistan. The authors add a fourth family from Turkey whose signs challenge the earlier diagnostic criteria. The abstract gives no variant notation for the new family and no functional data.
- Quotes: "We describe a fourth family originating from Turkey with signs challenging the diagnostic criteria"; "nine cases belonging to three unrelated families were reported since its first description in 2002"

**4. PMID 21507892**
- Citation: Slavotinek AM, Baranzini SE, Schanze D, Labelle-Dumais C, Short KM, Chao R, Yahyavi M, Bijlsma EK, Chu C, Musone S, Wheatley A, Kwok PY, Marles S, Fryns JP, Maga AM, Hassan MG, Gould DB, Madireddy L, Li C, Cox TC, Smyth I, Chudley AE, Zenker M. Manitoba-oculo-tricho-anal (MOTA) syndrome is caused by mutations in FREM1. J Med Genet. 2011 Jun;48(6):375-382. doi:10.1136/jmg.2011.089631. PMCID PMC4294942 (NIHMS641980).
- Summary: The study links MOTA syndrome to FREM1, previously linked to BNAR. MOTA was previously assumed to be autosomal recessive because of consanguinity in the Manitoba Oji-Cre population. The abstract does not report patient variants, family counts, or zygosity. Re-examination of Frem1(bat/bat) mice showed anal prolapse, eyelid colobomas, telecanthus, a shortened snout, and reduced philtral height. The authors group Fraser, BNAR, and MOTA as overlapping FRAS-FREM complex diseases. I did not read the full text.
- Quotes: "This study shows that MOTA syndrome is caused by mutations in FREM1"; "anal prolapse, eyelid colobomas, telecanthus, a shortened snout and reduced philtral height"

**5. PMID 28111185**
- Citation: Chacon-Camacho OF, Zenker M, Schanze D, Ledesma-Gil J, Zenteno JC. Novel FREM1 mutations in a patient with MOTA syndrome: Clinical findings, mutation update and review of FREM1-related disorders literature. Eur J Med Genet. 2017 Mar;60(3):190-194. doi:10.1016/j.ejmg.2017.01.005.
- Summary: One patient with aberrant anterior hairline, hypertelorism, unilateral anophthalmia, and a bifid, broad nasal tip. Two novel FREM1 variants were found in compound heterozygous state: c.305 A > G (p.Asp102Gly) and c.2626delG (p.Val876Tyrfs*16). The paper adds a literature review of FREM1 carriers. The abstract has no allele frequency, in silico, or functional data.
- Quotes: "were identified in the compound heterozygous state"; "unilateral anophthalmia, and bifid and broad nasal tip"

**6. PMID 21931569**
- Citation: Vissers LE, Cox TC, Maga AM, Short KM, Wiradjaja F, Janssen IM, Jehee F, Bertola D, Liu J, Yagnik G, Sekiguchi K, Kiyozumi D, van Bokhoven H, Marcelis C, Cunningham ML, Anderson PJ, Boyadjiev SA, Passos-Bueno MR, Veltman JA, Smyth I, Buckley MF, Roscioli T. Heterozygous mutations of FREM1 are associated with an increased risk of isolated metopic craniosynostosis in humans and mice. PLoS Genet. 2011 Sep;7(9):e1002278. doi:10.1371/journal.pgen.1002278. PMCID PMC3169541.
- Summary: In 109 patients with metopic craniosynostosis, arrays and MLPA found five FREM1-involving CNVs, all de novo. The remaining 104 patients were resequenced, revealing three further mutant alleles, one de novo. The abstract gives no cDNA or protein notation. Mouse Frem1 mRNA and protein were found in the metopic suture, pericranium, and dura mater. Micro-CT of the posterior frontal suture showed advanced fusion in all mice homozygous for either of two Frem1 alleles. Heterozygotes had variably penetrant suture anomalies. Midfacial hypoplasia penetrance tracked gene dosage.
- Quotes: "Five CNVs involving FREM1, all of which were de novo variants, were identified by array-based analyses"; "advanced fusion in all mice homozygous for either of two different Frem1 mutant alleles"

**7. PMID 38097983 (Chen 2023, abstract)**
- Citation: Chen X, Yu B, Wang Z, Li Q, Dai C, Wei J. Two novel mutations within FREM1 gene in patients with bifid nose. BMC Pediatr. 2023 Dec 14;23(1):631. doi:10.1186/s12887-023-04453-9. PMCID PMC10720098. Open access (CC BY 4.0).
- Summary: 23 consecutive patients with mild bifid nose had Z-plasty from 2009 to 2021. Three underage patients (a twin pair and a girl) from two families underwent whole-exome and Sanger sequencing. Follow-up was 2 to 3 years (2.4 ± 1.2). About 96.2% of parents were satisfied. The novel FREM1 variants are c.870_876del and c.2 T > C. The abstract gives no zygosity, frequency, or in silico data. Those are in the full text below.
- Quotes: "Most patients were satisfied with the outcome (96.2%)."; "FREM1 c.870_876del and c.2 T > C were detected with Whole exome sequencing, which have not been reported before."

**8. PMID 33038106**
- Citation: Dawson AJ, Hovanes K, Liu J, Marles S, Greenberg C, Mhanni A, Chudley A, Frosk P, Sahoo T, Schanze D, Zenker M. Heterozygous intragenic deletions of FREM1 are not associated with trigonocephaly. Clin Dysmorphol. 2021 Apr;30(2):83-88. doi:10.1097/mcd.0000000000000351.
- Summary: 20 patients were assessed for developmental delay, all with normal metopic sutures. Microarray found heterozygous FREM1 deletions in 18 patients and in 4 phenotypically normal parents. Two patients had MOTA with homozygous FREM1 deletions. The abstract does not say whether the two homozygous patients are among the 20, but 18 + 2 = 20 suggests so. Deletion sizes and coordinates are not given.
- Quotes: "we report no association between heterozygous FREM1 deletions and trigonocephaly in this cohort"; "Two patients were diagnosed with MOTA and had homozygous FREM1 deletions"

**9. PMID 37470964**
- Citation: Siddiqi S, Ain NU, Kauser M, Mukhtar Z, Ansar M, Umair M. Variants in FREM1 and trisomy 18 identified in a neonatal progeria patient. Mol Biol Rep. 2023 Sep;50(9):7935-7939. doi:10.1007/s11033-023-08595-y.
- Summary: One proband (II-1) with neonatal progeria features. Array CGH showed trisomy 18. Exome sequencing found novel compound heterozygous FREM1 variants: c.247 C > T (p.H83Y) and "c.14769868InsA" as printed. The second variant's position looks implausible for a coding sequence. I have not checked it against a transcript, so treat it as possibly a typo. The proband also had atrial septal defects. The authors speculate the phenotype is due to FREM1. No parental segregation or functional data are reported in the abstract.
- Quotes: "Array combined genome hybridization data revealed trisomy 18 in the proband (II-1)"; "we speculate it to be caused by the FREM1 variants"

**10. PMID 20301721 (GeneReviews)**
- Citation: Li C, Slavotinek A. FREM1 Autosomal Recessive Disorders. In: GeneReviews [Internet]. University of Washington, Seattle; NBK1728.
- Summary: Review of MOTA, BNAR, and FREM1-related CAKUT, with biallelic FREM1 variants as the cause. CAKUT was reported in two boys from Macedonia with the same homozygous variants. Growth and psychomotor development are normal. Management covers ocular, nasal, anal, omphalocele, and renal care. Genetic counseling: when both parents are carriers, each sibling has a 25% chance of being affected and a 50% chance of being a carrier. The Europe PMC record shows pubYear 1993 but a revision date of 2025-05-01, so the date is inconsistent. The abstract has no variant notations.
- Quotes: "FREM1-related CAKUT has been reported in two boys from Macedonia with isolated CAKUT"; "The diagnosis of a FREM1 autosomal recessive disorder is established in a proband with biallelic pathogenic variants in FREM1"

## Full texts

### Alazami 2009
Not retrieved (see access notes). Abstract-level data are in item 2 above.

### Chen 2023, BMC Pediatr, PMID 38097983 / PMC10720098
Citation: Chen X, Yu B, Wang Z, Li Q, Dai C, Wei J. Two novel mutations within FREM1 gene in patients with bifid nose. BMC Pediatr. 2023;23:631. Published 14 Dec 2023.

Patient-by-patient:
- **Patients 1 and 2 (twin girls, elder and younger sisters):** Non-consanguineous parents, no family history, no antenatal abnormalities. Exam showed a faintly grooved nasal tip, short wide columella, and separated alar cartilages. CT showed bifid nose. No cleft lip, ankyloglossia, hearing loss, GI, eye, eyelid, hairline, hypertelorism, ear, skull, or genitourinary anomalies. Cognition normal.
  - Variant A: NM_144966.7 exon 7, c.870_876del, p.P291Rfs*20 (source prints "P2 91Rfs*20"). hg19 chr9:14851562_14851568. Not in gnomAD per the text, no rsID. Heterozygous in both twins and the father (normal phenotype). Mother wild type.
  - Variant B: exon 3, c.2 T>C, p.M1?, a start-loss variant. hg19 chr9:14,868,974, rs1464587064. gnomAD East Asian frequency 0. Heterozygous in both twins and the mother (normal phenotype). Father wild type.
  - Table 3 is the source for the segregation details above. Figure 1 legend agrees.
- **Patient 3 (4-year-old girl):** Broad nasal dorsum, split nasal tip, weak tip projection, no other abnormalities. The family declined genetic testing, so no genotype is available. Corrected with two Z-plasty incisions in one stage.
- **Series (23 operated patients, ages 2 to 12, mean 4.8):** Follow-up 2 to 3 years. Satisfaction was 94.3% for aesthetics, 97.1% for scar, and 97.1% for tip continuity, with an overall 96.2%. Table 2 counts: very satisfied 21/20/20, mostly satisfied 1/2/1, unsatisfied 1/1/2. One patient had mild infection treated with iodophor and three days of oral antibiotics. No flap necrosis, ischemia, or poor healing. Scars were invisible at 3 to 6 months.

Treatment: Open Z-shaped incision over the nasal dorsum under general anaesthesia, with bilateral alar splits and suturing of the cartilago alaris major (5–0 PDS). Closure used 5–0 absorbable and 6–0 PDS sutures. Follow-up was monthly for three months, then every 3 to 6 months, with CT and photos at 1 and 6 months.

Genetics, expression, and mouse data: No allele frequencies beyond gnomAD, no in silico predictions, and no functional assays. The authors infer a premature stop from c.870_876del and speculate about nonsense-mediated decay. Expression and mouse data are background citations only. The ClinVar submission IDs are SUB13938237 and SUB13938365.

Literature Table 4, compiled by the authors (not their patients):
- Ref 29: c.4629delC + c.3971 T>G; incomplete cryptophthalmos, hypertelorism, wide nasal tip, syndactyly.
- Ref 8: ~86 kb deletion + c.5334+1G>A; diaphragmatic hernia.
- Ref 30: c.2721delG (bifid nose, anorectal malformation, renal agenesis); c.1945C>T (renal agenesis); c.4318G>A (bifid nose, renal agenesis).
- Ref 22: c.2148G>T + c.3820G>T; c.6139delG homozygous; c.6139delG heterozygous; c.5648C>G (with renal agenesis).
- Ref 25: c.3939A>C + c.580G>A (wedge hairline, hypertelorism, colobomas, bifid nose).
- Ref 7: homozygous 9p22.3 microdeletion, 30–52 kb, in siblings (bifid nose, unilateral renal agenesis, congenital heart disease).
- Ref 31: c.(?_1)(1393+1_1394-1)del (isolated midline craniosynostosis).
- Refs 32–34: c.4023C>G + c.4564G>A + c.4789G>T; c.916_936dup; c.4705C>T; c.1157A>C + c.5057C>T.
- Ref 27: trigonocephaly deletions and duplications, plus c.4499A>T and c.1493G>A.

Quotes from the text:
- "We prefer the patients being operated at the age of between 3 and 6 years old."
- "No serious surgical complications have been found so far except mild infection or edema."
- "The genetic test included only one set of twins and their parents"

### Gu 2021, BMC Pediatr, PMC7818766 (PMID 33478401)
Citation: Gu S, Khoong Y, Huang X, Zan T. Facial cleft? The first case of manitoba-oculo-tricho-anal syndrome with novel mutations in China: a case report. BMC Pediatr. 2021;21:46. doi:10.1186/s12887-021-02506-5. Published 21 Jan 2021.

Patient-by-patient (one patient):
- **Patient:** 12-year-old Chinese girl with facial cleft-like deformities since birth. No remarkable family history. Phenotype: aberrant unilateral wedge-shaped anterior hairline with ipsilateral eyebrow loss, hypertelorism, ipsilateral medial eyelid coloboma, and broad bifid nose. Left eye nearly normal apart from slight symblepharon, with vision reduced to light perception. Right eye normal. No GI anomalies. The authors report no abnormal internal organs.
- **Variants:**
  - Heterozygous c.3939 A > C (p.Y1313X), exon 23. Also found in the healthy father.
  - Heterozygous c.580G > A (p.R194X), exon 5. Absent in the father. Mother's testing is not described.
  - Both are described as novel stop-gain variants. Testing was WES plus Sanger on blood DNA from the patient and father.
  - No allele frequency or in silico data are reported. Functional work: none, only the premature-stop inference. Expression or mouse data: none.
- **Authors' conclusion:** The father's shared variant alone is probably insufficient, so the c.580G > A variant is the likely cause.
- **Treatment and surgery:** Not described.
- **Literature context:** The text states 27 reported cases worldwide and none in East Asia, but the discussion also says 28 cases. Ref 7 is Chacon-Camacho 2017.

Quotes:
- "heterozygous c.580G > A (p.R194X) variant at exon5"
- "This finding indicated that this mutation alone may not be sufficient to cause changes in phenotype."
- "The disease phenotype might be caused by the c.580G > A variant at exon 5."

# BNAR Syndrome (MONDO:0012165; OMIM 608980): Disease Characteristics Report

## Scope, sources and limits

**Target.** BNAR syndrome is the autosomal recessive disorder caused by biallelic variants in **FREM1** (HGNC:23399), at 9p22.3. The identifiers and gene supplied agree with each other in MONDO, OMIM and UniProt. FREM1 is also linked to two other named conditions. These are Manitoba oculotrichoanal (MOTA) syndrome, listed as MONDO:0009560 (oculotrichoanal syndrome), and MONDO:0013774 (trigonocephaly 2). They are kept separate from BNAR below.

**How the evidence was read**
- Most papers were read as abstracts through Europe PMC.
- Two papers were read largely in full text: Yan 2026 (PMID 41923049) and Chen 2023 (PMID 38097983). Later parts of both were seen only as extracted summaries.
- Alazami 2009 (PMID 19732862), the gene-discovery paper, was read as an abstract only. Its patient-level details come from OMIM, GeneReviews and later tables.
- OMIM and GeneReviews (NBK1728) were read through a third-party mirror. The GeneReviews snapshot is the 2019 version. Its PubMed-type record carries a 2025 date, so the live chapter may differ.
- Live Orphanet and gnomAD pages could not be read.
- Page contents were retrieved through a fetch tool. Check quotes against the source before curating them as exact strings.

**Overall evidence quality.** About a dozen patients carry a BNAR label. All frequencies below rest on very small, partly inconsistent denominators.

---

## 1. Disease information

**Overview.** BNAR is a congenital malformation syndrome. It combines a bifid nose or bulbous nasal tip with variable renal agenesis or dysplasia and variable anorectal malformation. It was first described in 2002: "We report a consanguineous Arab family with four children affected with bifid nose" ([PMID 11822703](https://pubmed.ncbi.nlm.nih.gov/11822703/)). FREM1 was identified as the cause in 2009: "Candidate-gene analysis revealed homozygous frameshift and missense mutations in FREM1" ([PMID 19732862](https://pubmed.ncbi.nlm.nih.gov/19732862/)).

GeneReviews treats BNAR as one of three overlapping FREM1 autosomal recessive disorders, alongside MOTA and FREM1-related CAKUT (congenital anomalies of the kidney and urinary tract). The eye findings of MOTA are typically absent in BNAR ([NBK1728](https://www.ncbi.nlm.nih.gov/books/NBK1728/), PMID 20301721).

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0012165 (BNAR syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012165) |
| OMIM phenotype / gene | 608980 / 608944 | [UniProt Q5H8C1](https://rest.uniprot.org/uniprotkb/Q5H8C1.txt) |
| Orphanet | 217266 | MONDO, GARD |
| MeSH | C567672 | MONDO |
| UMLS / MedGen | C2750433 / 413305 | MONDO |
| GARD | 0010595 | MONDO |
| SNOMED CT | 717940006 | MONDO |
| ICD-11 | LD2F.1Y | [KEGG H00685](https://www.kegg.jp/entry/H00685) |
| ICD-10 | None found (field empty in GARD) | [GARD](https://rarediseases.info.nih.gov/assets/singles/10595.json) |

**Synonyms:** BNAR; bifid nose with or without anorectal and renal anomalies; bifid nose, anorectal anomaly, renal anomaly syndrome (MONDO, GARD).

**Data origin.** Knowledge comes from published case and family reports, which OMIM, GeneReviews, HPO and Orphanet then aggregate. No registry or EHR-derived cohort was found.

---

## 2. Etiology

- **Cause:** germline biallelic FREM1 variants ([PMID 19732862](https://pubmed.ncbi.nlm.nih.gov/19732862/)).
- **Main risk factor:** both parents being carriers. Consanguinity was present in the Egyptian, Afghan, Pakistani and Turkish families. The 2026 Chinese family was non-consanguineous ([PMID 41923049](https://pubmed.ncbi.nlm.nih.gov/41923049/)).
- **Modifier genes in humans:** none established. In mice, Frem1 interacts genetically with Slit3 (renal agenesis) and Gata4 (lung lobulation) ([PMID 23536828](https://pubmed.ncbi.nlm.nih.gov/23536828/)).
- **Environmental risk factors, protective factors and gene-environment interactions:** none retrieved for BNAR. Mouse work shows that blocking Sonic hedgehog (SHH) signaling reduces Frem1 in midfacial hypoplasia ([PMID 36495293](https://pubmed.ncbi.nlm.nih.gov/36495293/)). This is experimental and does not show a human environmental risk.

---

## 3. Phenotypes

All structural features are congenital. No source described them as progressive.

### Core and recurrent features

| Phenotype | Frequency | Severity / notes | Source |
|---|---|---|---|
| HP:0011803 (Bifid nose) | 11/11 (HPO); 100% (GeneReviews) | Ranges from a faint tip groove to a marked cleft | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:608980), NBK1728 |
| HP:0000414 (Bulbous nose) | Not quantified | Mild end of the nasal spectrum | HPO, citing PMID 19732862 |
| HP:0000104 (Renal agenesis) | 6/9 | Bilateral disease is the most severe outcome | HPO; NBK1728 |
| HP:0000122 (Unilateral renal agenesis) | 3 of 4 Egyptian sibs; 1/2 Turkish sibs | May be clinically silent | OMIM 608980; PMID 32926405 |
| HP:0010958 (Bilateral renal agenesis) | 1 of 4 Egyptian sibs | With severe oligohydramnios | OMIM 608980; PMID 41923049 |
| HP:0001545 (Anteriorly placed anus) | "Very frequent" (GARD), but see conflicts below | Variable | GARD; HPO |
| HP:0002025 (Anal stenosis) | "Very frequent" (GARD), but see conflicts below | Variable | GARD |
| HP:0025023 (Rectal atresia), HP:0000143 (Rectovaginal fistula) | Not quantified | Need surgical assessment | OMIM 608980 |
| HP:0002019 (Constipation) | Not quantified | Chronic | OMIM 608980 |
| HP:0000200 (Short lingual frenulum) | 11/12 (HPO), but see conflicts below | Short, thick frenulum | HPO |
| HP:0001615 (Hoarse cry) | Not quantified | Airway malformation in 2/8 evaluated | OMIM 608980; NBK1728 |
| HP:0001845 (Overlapping toe) | Not quantified | Fifth-toe and toenail anomalies also listed | OMIM 608980 |

### Features reported in single families or cases

| Phenotype | Context | Source |
|---|---|---|
| HP:0010316 (Ebstein anomaly of the tricuspid valve) | 1/2 Turkish sibs | [PMID 32926405](https://pubmed.ncbi.nlm.nih.gov/32926405/); HPO |
| HP:0001256 (Mild intellectual disability) | 1/2 Turkish sibs; causality uncertain | HPO |
| HP:0000826 (Precocious puberty) | 1/2 Turkish sibs; causality uncertain | HPO |
| HP:0000126 (Hydronephrosis), with intracranial hemorrhage and hydrocephalus | One fetus | [PMID 41923049](https://pubmed.ncbi.nlm.nih.gov/41923049/) |
| Urogenital sinus, hydrometrocolpos and cloacal malformation, with unilateral renal agenesis but **no** bifid nose | One fetus, as tabulated in Yan 2026 | PMID 41923049, citing Koenigbauer |

The Turkish sibs also had minor craniofacial findings, each 1/2 in HPO:
- HP:0000369 (Low-set ears)
- HP:0000396 (Overfolded helix)
- HP:0000358 (Posteriorly rotated ears)
- HP:0000574 (Thick eyebrow)
- HP:0000248 (Brachycephaly)
- HP:0001566 (Widely-spaced maxillary central incisors)

### Conflicts to resolve before curating frequencies

- **Anorectal malformation.** GeneReviews gives 2/9. OMIM and the Yan 2026 table give 3/4 in the Egyptian family and 0/5 in the Afghan and Pakistani families, which is 3/9. The Turkish sibs add 0/2. GARD's "very frequent (80–99%)" fits none of these counts. I recommend recording the feature as variable, at roughly 20–30%.
- **Short frenulum.** HPO gives 11/12. Yan 2026 tabulates only 3/4 in the Egyptian family and 1/2 in the Turkish family, with no data for the other two families.
- **Airway anomalies.** GeneReviews gives 2/8. Yan 2026 tabulates 0/9 for the original families and 2/2 for the Turkish sibs.
- **Yan 2026 index fetus.** The table records renal agenesis 1/1, but the text describes left hydronephrosis. The table also says female, while the text says male.

### Broader FREM1 spectrum (not typical BNAR)

- **MOTA:** eyelid colobomas, HP:0001126 (Cryptophthalmos), aberrant hairline, HP:0000316 (Hypertelorism), bifid or broad nose, anal stenosis, and omphalocele or umbilical hernia in about one third (NBK1728).
- **Overlap cases:** three MOTA-like probands included one with vaginal atresia and renal dysplasia, and one with unilateral renal agenesis. The authors conclude that FREM1 disruption "can produce a spectrum of clinical manifestations" ([PMID 23401257](https://pubmed.ncbi.nlm.nih.gov/23401257/)).
- **Airway:** a neonate with a FREM1-associated disorder had an anterior glottic web and HP:0001607 (Subglottic stenosis) ([PMID 38719265](https://pubmed.ncbi.nlm.nih.gov/38719265/)).

### Quality of life

No EQ-5D, SF-36 or disease-specific data were found. The likely burdens, by inference, are facial appearance, bowel function and reduced renal reserve. GeneReviews lists psychosocial support as part of care.

---

## 4. Genetic and molecular information

**Gene.** FREM1 encodes FRAS1-related extracellular matrix protein 1, also called QBRICK. UniProt lists 2,179 amino acids, a signal peptide, 12 CSPG repeats, a Calx-beta domain and a C-type lectin domain ([Q5H8C1](https://rest.uniprot.org/uniprotkb/Q5H8C1.txt)). The MANE Select transcript is NM_001379081.2.

### Variants reported in BNAR

| Variant | Class | Genotype / origin | Evidence |
|---|---|---|---|
| c.2721delG (p.V908SfsX17) | Frameshift | Homozygous; Egyptian | [PMID 19732862](https://pubmed.ncbi.nlm.nih.gov/19732862/); notation from PMID 41923049 |
| c.1945C>T (p.R649W; rs121912609) | Missense | Homozygous; Afghan. Absent from 121 Afghan and 97 Indian controls | OMIM 608944.0002; UniProt |
| c.4318G>A (p.G1440S; rs121912610) | Missense | Homozygous; Pakistani. Absent from the same controls | OMIM 608944.0003; UniProt |
| 9p22.3 deletion, ~30–52 kb, exons 19–30 | In-frame intragenic deletion | Homozygous; Turkish | PMID 32926405; OMIM 608980 |
| c.3274+4A>G (p.Gly1030_Ile1091del) | Non-canonical splice; exon 18 skipping | Homozygous; Chinese fetus. Heterozygous in both parents | [PMID 41923049](https://pubmed.ncbi.nlm.nih.gov/41923049/) |
| c.2078+1G>T with c.3274+4A>G | Splice / splice | Compound heterozygous; German fetus | Tabulated in PMID 41923049 |

### Closely related biallelic cases

- **Fetal bilateral renal agenesis:** c.5622G>A (p.Trp1874*) with c.3274+4A>G ([PMID 40605465](https://pubmed.ncbi.nlm.nih.gov/40605465/)). The same non-canonical splice variant has therefore appeared in three separate reports.
- **Isolated bifid nose in twin girls:** c.870_876del (p.P291Rfs*20), inherited from the father, with c.2T>C (p.M1?), inherited from the mother. They had no renal or anorectal findings ([PMID 38097983](https://pubmed.ncbi.nlm.nih.gov/38097983/)). No ACMG class was found in the text read.

### Classification and frequency

- c.3274+4A>G was upgraded from uncertain significance to **likely pathogenic** after splicing studies. Its gnomAD v4.1.0 East Asian allele frequency is 0.00004539 (PMID 41923049).
- ClinVar returned 135 FREM1 records with a pathogenic property out of 1,703 total on the search date ([query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmax=0&term=FREM1%5Bgene%5D+AND+%22clinsig+pathogenic%22%5BProperties%5D)). This count is not specific to BNAR and may include large multigene deletions.
- gnomAD constraint metrics could not be retrieved.

**Functional consequence.** Loss of function is the working model. It is demonstrated for splicing in c.3274+4A>G, but only inferred for the two missense variants, for which I retrieved no functional assay.

**Genotype-phenotype correlation.** None is established. GeneReviews says correlations "have not been possible to date given the rarity of the condition."

**Origin.** All variants described are germline. No BNAR-specific epigenetic data were found.

**Chromosomal and copy-number findings**
- One study found five de novo FREM1 copy-number variants among 109 patients with metopic craniosynostosis ([PMID 21931569](https://pubmed.ncbi.nlm.nih.gov/21931569/)).
- A later study disagrees: "we report no association between heterozygous FREM1 deletions and trigonocephaly in this cohort" ([PMID 33038106](https://pubmed.ncbi.nlm.nih.gov/33038106/)).
- A carrier of a FREM1 deletion should therefore not be assumed to be at high risk of trigonocephaly.

---

## 5. Environmental information

No toxin, lifestyle factor or infectious agent has been linked to BNAR in the sources retrieved. This section is not applicable to a monogenic malformation syndrome on current evidence.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **Biallelic FREM1 variants** lead to absent, truncated or internally deleted FREM1. *Demonstrated at RNA level for c.3274+4A>G; inferred for missense variants.*
2. **Loss of FREM1** results in reduced FRAS1 and FREM2 at the epidermal basement membrane, because the three proteins stabilize each other. *Demonstrated in mouse ([PMID 16880404](https://pubmed.ncbi.nlm.nih.gov/16880404/)).*
3. **Loss of the FRAS1/FREM complex** leads to weakened epithelial-mesenchymal adhesion during embryogenesis. *Demonstrated in mouse skin; inferred for human nose and hindgut.*
4. The mechanism then branches:
   - **4a. Kidney.** Loss of FREM1 leads to reduced nephronectin and impaired integrin α8β1 binding at basement membranes. *Demonstrated in mouse ([PMID 22613833](https://pubmed.ncbi.nlm.nih.gov/22613833/)).* This is inferred to disrupt ureteric bud–mesenchyme signaling, which results in renal agenesis or dysplasia.
   - **4b. Nose.** Loss of FREM1 in midline facial mesenchyme is inferred to reduce cranial neural crest proliferation and nasal process fusion, which results in a bifid nose. *Supported by mouse expression and cell data ([PMID 36495293](https://pubmed.ncbi.nlm.nih.gov/36495293/), PMID 19732862).*
   - **4c. Anorectum.** Defective epithelial-mesenchymal cohesion is inferred to disturb hindgut and perineal development, which results in anal stenosis or displacement. *Supported only by anal prolapse in mutant mice ([PMID 21507892](https://pubmed.ncbi.nlm.nih.gov/21507892/)).*
5. **Bilateral renal agenesis** results in severe oligohydramnios, as documented in one sib.

### Evidence in detail

**Complex stability.** "Targeted disruption of Qbrick/Frem1 also resulted in diminished expression of Fras1 and Frem2" (PMID 16880404, mouse). An earlier mouse study reported something different: Fras1 deposition was normal in Frem1 mutants, and Frem1 acted independently of Fras1 and Grip1 ([PMID 15345741](https://pubmed.ncbi.nlm.nih.gov/15345741/)). Step 2 should therefore be recorded as supported but not uncontested.

**Adhesion.** "Frem1 appears to act as a dermal mediator of basement membrane adhesion" (PMID 15345741). Blisters form below the lamina densa.

**Integrin link.** The protein carries an RGD motif and binds αv- and α8-containing integrins ([PMID 15878328](https://pubmed.ncbi.nlm.nih.gov/15878328/)). However, mice with a mutated FREM1 integrin-binding site developed normally. "Instead, the loss of QBRICK significantly diminished the expression of nephronectin" (PMID 22613833). This favors an indirect effect through nephronectin over loss of FREM1's own integrin binding.

**Hedgehog link.** "Frem1 expression is induced by SHH ligand stimulation or downstream pathway activation in cNCCs" (PMID 36495293). FREM1 was also sufficient to drive neural crest proliferation in a concentration-dependent way.

**Protein structure.** The c.3274+4A>G product loses 62 amino acids in the sixth CSPG repeat. AlphaFold3 modeling suggests a disrupted β-sheet, which is computational evidence only (PMID 41923049).

**Proposed vascular or inflammatory effects.** Yan 2026 suggests that weak vascular basement membranes or the TILRR isoform could explain fetal brain hemorrhage. This is a hypothesis from one case.

**Metabolic, immune and omics data.** No BNAR-specific metabolic, immune, proteomic, single-cell or spatial data were found. A 2026 paper on Frem1 and lung fibrosis (PMID 41833105) is marked retracted and should not be used.

### Suggested ontology terms

- **Biological process:**
  - GO:0007160 (cell-matrix adhesion)
  - GO:0071711 (basement membrane organization)
  - GO:0007229 (integrin-mediated signaling pathway)
  - GO:0001657 (ureteric bud development)
  - GO:0072092 (ureteric bud invasion)
  - GO:0001656 (metanephros development)
  - GO:0043585 (nose morphogenesis)
  - GO:0060325 (face morphogenesis)
  - GO:0007224 (smoothened signaling pathway)
  - GO:0048557 (embryonic digestive tract morphogenesis)
- **Cell types:**
  - CL:0011012 (neural crest cell)
  - CL:0008019 (mesenchymal cell)
  - CL:0000057 (fibroblast)
  - CL:0002187 (basal cell of epidermis)
  - CL:4030066 (ureteric bud cell)
- **Interacting genes:**
  - HGNC:19185 (FRAS1)
  - HGNC:25396 (FREM2)
  - HGNC:18708 (GRIP1)
  - HGNC:27405 (NPNT)
  - HGNC:6144 (ITGA8)

---

## 7. Anatomical structures affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0007827 (external nose); UBERON:0002113 (kidney); UBERON:0001245 (anus); UBERON:0001052 (rectum) |
| Variable | UBERON:0006689 (frenulum of tongue); larynx and airway; toes; heart (one patient) |
| Embryonic sites | UBERON:0004066 (frontonasal prominence); UBERON:0000084 (ureteric bud); UBERON:0003220 (metanephric mesenchyme) |
| Tissue interface | UBERON:0008877 (epidermal-dermal junction); UBERON:0002067 (dermis) |
| Subcellular | GO:0005604 (basement membrane); GO:0031012 (extracellular matrix) |

**Lateralization.** The nasal defect is midline. Renal agenesis may be unilateral or bilateral, even within one family (OMIM 608980).

---

## 8. Temporal development

- **Onset:** antenatal or neonatal (GARD, citing Orphanet). Malformations arise during organogenesis.
- **Course:** structurally stable after birth. No staging system, remission pattern or progression rate has been described.
- **Late recognition:** possible in mild cases. The Turkish sister was 22 years old with an isolated bifid nose (OMIM 608980).
- **Critical period:** in mouse, *Frem1* is expressed in the midline at E11.5 (PMID 19732862). The equivalent human window was not stated in the sources read.

---

## 9. Inheritance and population

**Inheritance.** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance). When both parents are carriers, each sib has a 25% chance of being affected and a 50% chance of being a carrier (NBK1728).

**Penetrance and expressivity.** Formal penetrance is unknown. Expressivity is clearly variable within families. A 2020 report describes bifid nose as the sole manifestation in one sib (PMID 32926405).

**Prevalence.** GeneReviews states that prevalence is unknown. GARD shows a US estimate of 1,000 and a world estimate of 1 to 8,000, without a source. These figures are far above the published case count and should not be curated as measured prevalence.

**Published case count.** Nine cases in three families had been reported before the fourth, Turkish family (PMID 32926405). Yan 2026 counts roughly 13–14 patients, with inconsistent totals within the paper.

**Populations.** Egyptian, Afghan, Pakistani, Turkish, Chinese and German cases are documented. This probably reflects ascertainment more than true distribution.

**Founder effect.** None is shown for BNAR. The Oji-Cree founder population relates to **MOTA**, with an estimated incidence of 2:1,000–6:1,000 births in that community (NBK1728). The recurrence of c.3274+4A>G has not been shown to reflect a founder allele.

**Sex ratio.** The Egyptian family had two affected girls and two affected boys. The data are too few for a ratio.

**Not available or not applicable.** No BNAR carrier frequency or report of germline mosaicism was found. Anticipation is not expected, because this is not a repeat-expansion disorder.

---

## 10. Diagnostics

**Clinical suspicion.** Consider BNAR with a median nasal cleft, notch or wide bulbous tip, plus renal or anorectal anomalies, or a similarly affected sib. No validated diagnostic criteria exist, and the 2020 family challenged earlier proposals (PMID 32926405).

**Confirmation.** GeneReviews requires "biallelic pathogenic (or likely pathogenic) variants in FREM1 on molecular genetic testing." Biallelic variants of uncertain significance do not establish the diagnosis.

| Test | Role | Source |
|---|---|---|
| Multigene panel **with** deletion/duplication analysis | Recommended approach when the phenotype is suggestive | NBK1728 |
| NCIT:C101295 (Whole Exome Sequencing) | Atypical or prenatal presentations | NBK1728; PMID 41923049 |
| Genome sequencing | Possible alternative | NBK1728 |
| Exon-level deletion analysis or microarray | Exonic deletions cause both BNAR and MOTA | PMID 32926405; PMID 33038106 |
| RNA or minigene studies | Resolve non-canonical splice variants | PMID 40605465; PMID 41923049 |

Karyotype, FISH, mitochondrial and repeat-expansion testing have no specific role in confirming BNAR.

**Diagnostic yield in related settings.** Prenatal exome sequencing found a pathogenic variant in 15 of 63 fetuses (23.8%) with kidney or urinary tract anomalies. The yield was 10/19 with extra-renal findings and 5/44 in isolated cases ([PMID 37535131](https://pubmed.ncbi.nlm.nih.gov/37535131/)). This is an all-gene yield, not a FREM1 yield.

**Imaging and examination.** The following are reasonable based on the known organ involvement. The GeneReviews evaluation table was not read verbatim.
- NCIT:C159885 (Renal Ultrasound)
- Perineal and anorectal examination
- Eye examination, to separate BNAR from MOTA
- Airway assessment if the cry is hoarse
- Echocardiography, given one reported heart defect

**Laboratory biomarkers and biopsy.** No specific biomarker or diagnostic histology was found. Renal function tests assess consequences only.

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| MONDO:0009560 (oculotrichoanal syndrome), FREM1 | Eyelid coloboma or cryptophthalmos, and aberrant hairline |
| MONDO:0009046 (Fraser syndrome), FRAS1/FREM2/GRIP1 | Cryptophthalmos and syndactyly |
| MONDO:0016643 (frontonasal dysplasia), ALX genes | Gene list from GeneReviews summary text, not read verbatim |
| Isolated CAKUT, including FREM1-related | No nasal finding |

GeneReviews also appears to list craniofrontonasal dysplasia, Townes-Brocks, Donnai-Barrow and FG syndromes and VACTERL. That list was seen only in summary form.

**Screening.** No newborn screening program was identified. Family testing is possible once the variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no survival rate, life expectancy or mortality statistic exists. Severity depends mainly on the kidneys. Bilateral renal agenesis is the principal life-threatening finding.
- **Unilateral or absent renal involvement:** patients are documented alive at 12 and 22 years (OMIM 608980).
- **Development:** growth and psychomotor development are described as normal in FREM1 disorders (PMID 20301721). One Turkish sib had mild intellectual disability.
- **Bowel outcome:** GeneReviews reports no refractory constipation, fecal incontinence or procedure-related stenosis or fistula. That statement concerns MOTA, not BNAR.
- **Prognostic factors:** renal status and severity of anorectal or airway malformation. This is inferred from the organ pattern, not from a prognostic study.

---

## 12. Treatment

There is no disease-modifying therapy. A ClinicalTrials.gov query for "FREM1" returned no studies ([query](https://clinicaltrials.gov/api/v2/studies?query.term=FREM1&pageSize=5&fields=NCTId,BriefTitle)). No gene, cell or RNA-based therapy was found, and pharmacogenomic guidance is not applicable.

| Problem | Management | NCIT term | Source |
|---|---|---|---|
| Bifid nose | Rhinoplasty | NCIT:C15329 (Surgical Procedure); no specific rhinoplasty term found | NBK1728 |
| Anal stenosis | Dilation | No suitable term found | NBK1728 |
| Severe anorectal malformation | Surgical repair | NCIT:C15329 (Surgical Procedure) | Inferred; no BNAR outcome data |
| Renal disease | Preserve function and electrolyte balance; dialysis and transplant if indicated | NCIT:C15221 (Dialysis); NCIT:C15265 (Kidney Transplantation) | NBK1728 |
| Family planning | Counseling | NCIT:C15240 (Genetic Counseling) | NBK1728 |
| Psychosocial | Support | None assigned | NBK1728 |

**Surgical evidence for mild bifid nose.** One series reports 23 patients treated with open Z-plasty at a mean age of 4.8 years. Overall satisfaction was 96.2%, and there was one mild infection. The authors prefer surgery between ages 3 and 6 (PMID 38097983). Only the twins had confirmed FREM1 variants, so this is evidence for the nasal deformity and not specifically for BNAR.

---

## 13. Prevention

- **Primary prevention:** no behavioral, vaccine, drug or environmental measure is known.
- **Reproductive options:** "Once the FREM1 pathogenic variants have been identified in an affected family member," prenatal and preimplantation genetic testing are possible (NBK1728).
- **Documented success:** one couple used preimplantation testing for c.3274+4A>G. A heterozygous embryo was transferred, amniocentesis confirmed carrier status, and a healthy girl was born at term and was well at 6 months (PMID 41923049).
- **Regulatory listing:** the UK HFEA has a preimplantation-testing condition page for this disorder ([HFEA](https://www.hfea.gov.uk/pgt-m-conditions/bifid-nose-with-or-without-anorectal-and-renal-anomalies)). It was seen in search results only.
- **Secondary prevention:** renal imaging and targeted genotyping of sibs are reasonable, because renal agenesis can be silent.
- **Tertiary prevention:** protect renal function and treat anorectal obstruction early.

---

## 14. Other species and natural disease

- **Orthologs:** mouse *Frem1* (NCBI Gene 329872; NCBITaxon:10090 (Mus musculus)). Zebrafish *frem1a* (100216326) and *frem1b* (557221; NCBITaxon:7955 (Danio rerio)).
- **Natural disease:** no naturally occurring companion-animal or wildlife disease was retrieved. OMIA was not searched directly, so this is not evidence of absence.
- **Conservation:** in sea urchin embryos, QBRICK knockdown fragmented basal extracellular matrix fibers and affected mesenchymal cell migration ([PMID 33828019](https://pubmed.ncbi.nlm.nih.gov/33828019/)). This suggests an ancient matrix role.
- **Transmission:** not applicable.

---

## 15. Model organisms

| Model | Lesion | Relevant phenotype | Source |
|---|---|---|---|
| Mouse *heb* (head blebs) and *bat* | Truncating alleles | Embryonic blisters, cryptophthalmos and renal agenesis (unilateral in ~20% of *bat* homozygotes) | [PMID 15345741](https://pubmed.ncbi.nlm.nih.gov/15345741/); OMIM 608944 |
| Mouse *bat*, re-examined | As above | "anal prolapse, eyelid colobomas, telecanthus, a shortened snout and reduced philtral height" | [PMID 21507892](https://pubmed.ncbi.nlm.nih.gov/21507892/) |
| Mouse *Qbrick* knockout | Targeted disruption | Loss of the FRAS1/FREM complex and nephronectin at basement membranes | PMID 16880404; PMID 22613833 |
| Mouse *eyes2* | ENU-derived, p.Lys826* | Eye defects, renal agenesis, retrosternal diaphragmatic hernia | [PMID 23221805](https://pubmed.ncbi.nlm.nih.gov/23221805/) |
| Mouse *crf11* | ENU-derived, p.Ile563Phe | Lung lobulation defects; reduced anogenital distance in males | [PMID 23536828](https://pubmed.ncbi.nlm.nih.gov/23536828/) |
| *Frem1* mutants, two alleles | Homozygous / heterozygous | Early posterior frontal suture fusion; dosage-dependent midfacial hypoplasia | [PMID 21931569](https://pubmed.ncbi.nlm.nih.gov/21931569/) |
| *Frem2* knockout (related complex member) | Constitutive | Neonatal lethality, mainly from bilateral renal agenesis | [PMID 41006360](https://pubmed.ncbi.nlm.nih.gov/41006360/) |
| Zebrafish *fras1* (related gene) | Mutant | Pharyngeal pouch and facial skeletal defects | [PMID 22782724](https://pubmed.ncbi.nlm.nih.gov/22782724/) |

**What the mice reproduce well:** renal agenesis, midfacial shortening and some anorectal abnormality.

**What they do not reproduce:** I found no report of a true bifid nose in *Frem1* mice. They also show blistering and frequent eye defects, which are not features of BNAR. Overall they model the wider FRAS1/FREM spectrum better than BNAR alone.

**Best uses:** studying basement membrane assembly, ureteric bud signaling, midfacial growth and genetic modifiers.

---

## Recent developments (2023–2026)

- **2023:** Frem1 was placed downstream of SHH in facial neural crest (PMID 36495293). Isolated bifid nose was linked to two novel FREM1 variants in twins (PMID 38097983).
- **2024:** congenital glottic stenosis was added to the FREM1 spectrum (PMID 38719265).
- **2025:** an Egyptian kidney-disease cohort of 26 patients linked FREM1 variants, two of them novel, to syndromic kidney disease ([PMID 41288877](https://pubmed.ncbi.nlm.nih.gov/41288877/)).
- **2025–2026:** c.3274+4A>G was shown to disrupt splicing in two independent studies. The first birth after preimplantation testing that I found for BNAR was reported (PMID 40605465; PMID 41923049).

**Related finding from a larger cohort.** Recessive variants in six Fraser-related genes, including FREM1, were found in 15 of 590 families (2.5%) with isolated CAKUT ([PMID 24700879](https://pubmed.ncbi.nlm.nih.gov/24700879/)). The authors propose that biallelic missense variants cause isolated CAKUT, while truncating variants cause multi-organ disease. BNAR does not fit this neatly, since two of its original variants are missense.

---

## Curation priorities

1. **High confidence:** FREM1 as the causal gene, autosomal recessive inheritance, bifid nose as the defining feature, and renal agenesis as common but not constant.
2. **Moderate confidence:** loss of the FRAS1/FREM complex as the mechanism, and the nephronectin–integrin α8β1 pathway for kidney defects. Both rest on mouse data.
3. **Low confidence:** all exact phenotype percentages, the GARD prevalence estimate, and intracranial hemorrhage, Ebstein anomaly, intellectual disability and precocious puberty as true BNAR features.
4. **Check at source:** the Alazami 2009 full text (PMC2771533) and the live GeneReviews chapter, to settle the anorectal, frenulum and airway counts.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 45 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 43 |
| On topic | 27 |
| Off topic | 4 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1111/cge.13821` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1371/journal.pgen.1002278` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:38719265` (4 mentions) - Congenital glottic stenosis as a clinical manifestation of FREM1-associated disorders in a neonate with respiratory distress and aphonia.
  - shared terms: patient
- `PMID:22613833` (5 mentions) - Basement membrane assembly of the integrin α8β1 ligand nephronectin requires Fraser syndrome-associated proteins.
  - shared terms: renal
- `PMID:33828019` (3 mentions) - Human disease-associated extracellular matrix orthologs ECM3 and QBRICK regulate primary mesenchymal cell migration in sea urchin embryos.
  - shared terms: gene
- `PMC:PMC2771395` (2 mentions) - Chemical validation of molecular mimicry: interaction of cholera toxin with Campylobacter lipooligosaccharides.
  - shared terms: found

Weighed against this report's own most characteristic terms: `frem1`, `renal`, `nose`, `bnar`, `variant`, `bifid`, `agenesis`, `found`, `family`, `gene`, `patient`, `anorectal`, `mouse`, `phenotype`, `malformation`, `nbk1728`, `nasal`, `disease`, `unilateral`, `turkish`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 67 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 52 |
| Terms named correctly | 52 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:608980` (2 mentions)

67 of 74 terms resolved to a current term; the rest could not be looked up either way.