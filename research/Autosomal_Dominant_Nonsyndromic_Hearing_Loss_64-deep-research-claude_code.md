---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T06:28:50.054983'
end_time: '2026-12-28T06:32:59.745177'
duration_seconds: 249.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Dominant Nonsyndromic Hearing Loss 64
  mondo_id: MONDO:0013593
  category: Mendelian
  causal_genes: DIABLO
  omim_id: OMIM:614152
  synonyms: DFNA64; deafness, autosomal dominant 64; autosomal dominant nonsyndromic
    deafness 64; DIABLO autosomal dominant nonsyndromic deafness; autosomal dominant
    nonsyndromic deafness caused by mutation in DIABLO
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 0.8991862750000001
  session_id: c0225167-e569-4a4e-9aa2-dacaf129312d
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 69
  retrieval_calls: 67
  assistant_text_blocks: 3
citation_count: 10
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:10929711
  relevance_assessed: 7
  on_topic: 5
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 5
  not_configured_terms:
  - OMIM:614152
  - DOID:0110585
  - ORPHA:90635
  - CCID:004645
  - MGI:2183277
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Dominant Nonsyndromic Hearing Loss 64
- **MONDO ID:** MONDO:0013593 (if available)
- **Causal gene(s):** DIABLO
- **OMIM:** OMIM:614152
- **Synonyms:** DFNA64; deafness, autosomal dominant 64; autosomal dominant nonsyndromic deafness 64; DIABLO autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in DIABLO
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Dominant Nonsyndromic Hearing Loss 64** covering all of the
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

Still researching: I've confirmed the founding DFNA64 paper and the mouse knockout data. Next I'm checking ClinGen, OMIM and the ontology identifiers.

**Scope:** This report covers MONDO:0013593 (autosomal dominant nonsyndromic hearing loss 64), OMIM:614152, which is caused by heterozygous variants in **DIABLO** (SMAC/DIABLO; HGNC:21528 (DIABLO); chromosome 12q24.31). Nearly all of the evidence comes from one six-generation Chinese family (HN-W078) and one missense variant, c.377C>T (p.Ser126Leu). Many template sections therefore have no disease-specific data, and I say so in each case.

**Retrieval limits.** I could not open PubMed, OMIM, ClinVar or PreventionGenetics pages directly; they returned cookie, bot-check or 404 pages. The primary-paper content comes from the PMC full text of PMID 21722859, of which only about the first half was read word for word. Other sources were ClinGen, UniProt/Expasy, EBI OLS4, the PMC copy of PMID 11971981, and web-search snippets. Quotes are short because of source copyright limits.

---

## 1. Disease Information

**Overview.** DFNA64 is a dominantly inherited, postlingual, progressive, bilateral, symmetric sensorineural hearing loss with no other features. Cheng et al. 2011 named it after finding "a heterozygous SMAC/DIABLO mutation" in "a six-generation Chinese kindred" with dominant progressive nonsyndromic hearing loss ([PMID 21722859; PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).

**MONDO definition (OLS4):** "Any autosomal dominant nonsyndromic deafness in which the cause of the disease is a mutation in the DIABLO gene."

| Identifier type | Value |
|---|---|
| MONDO | MONDO:0013593 (autosomal dominant nonsyndromic hearing loss 64) |
| Parent concept (ClinGen curation) | MONDO:0019497 (nonsyndromic genetic hearing loss) |
| OMIM | 614152 (disease); 605219 (DIABLO gene); allelic variant 605219.0001 (S126L) |
| UMLS / MedGen | C3279948 / 481578 ([MedGen](https://ncbi.nlm.nih.gov/medgen/481578)) |
| DOID | DOID:0110585 |
| GARD | 0018134 |
| Orphanet | No DFNA64-specific ORPHA code found. The parent "Autosomal dominant nonsyndromic hearing loss", ORPHA:90635, lists DIABLO among its genes ([MedGen 1843285](https://ncbi.nlm.nih.gov/medgen/1843285)) |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes. Generic sensorineural hearing loss codes would apply; I did not look up specific codes |

**Synonyms (MONDO):** DFNA64; deafness, autosomal dominant 64; autosomal dominant deafness 64; autosomal dominant nonsyndromic deafness 64 / type 64; DIABLO autosomal dominant nonsyndromic deafness; autosomal dominant nonsyndromic deafness caused by mutation in DIABLO.

**Data source type:** The data are individual patients from a single family studied by linkage, sequencing and audiometry. Disease-level resources (OMIM, MONDO, ClinGen, GTR) summarise that same family.

## 2. Etiology

- **Causal factor:** The cause is a germline heterozygous missense variant in DIABLO, NM_001371333.1:c.377C>T, p.(Ser126Leu). In the mature protein, after the 55-residue mitochondrial targeting sequence is removed, it is called p.Ser71Leu.
  - The variant "completely cosegregated with hearing loss in family HN-W078 and was absent in 1000 unrelated Chinese control chromosomes" ([PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).
  - The ClinGen curation reports a LOD score of 5.66 for the family.
- **Gene–disease validity:** ClinGen's Hearing Loss expert panel rates the evidence as **Limited**. It was first approved on 2017-12-19 and re-evaluated on 2021-09-21 under SOP v8 with no change. Genetic evidence scored 2.1 of 12 points and experimental evidence 1.5 of 6, and the panel found no replication over time ([ClinGen CCID:004645](https://search.clinicalgenome.org/kb/gene-validity/CGGV:assertion_f5903c3b-b2d7-4c14-b196-37533187d807-2021-09-21T160000.000Z)).
- **Other genetic risk factors:** Cheng et al. screened 223 other Chinese families or sporadic cases with late-onset hearing loss and found no DIABLO variants ([PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)). This suggests DIABLO is a very rare cause.
  - A large clinical cohort (Sloan-Heggen et al. 2016, 1,119 patients; PMID 26969326) reported one DIABLO variant, NC_000012.12:g.122208460T>A (ClinGen Allele Registry CA387041034). ClinGen scored it only 0.1 point, with no functional data (ClinGen, above).
  - No modifier genes, susceptibility loci or GWAS associations have been reported.
- **Environmental risk factors, protective factors and gene–environment interactions:** None have been reported. One hypothesis is that noise or ototoxic stress acts on the mitochondrial calcium-stress sensitivity shown in cells, but this is untested.

## 3. Phenotypes

All phenotype data come from family HN-W078 (18 affected, 15 unaffected relatives examined; [PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).

| Phenotype | HPO term | Characteristics (frequency in HN-W078) |
|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | 18/18. Bone conduction equalled air conduction ("suggesting a sensorineural hearing impairment"), and immittance was normal |
| Progressive course | HP:0000408 (Progressive sensorineural hearing impairment); HP:0003676 (Progressive) | Severity "appears to be correlated with the individual's age" |
| Bilateral, symmetric loss | HP:0008619 (Bilateral sensorineural hearing impairment) | "In 18 affected subjects, hearing impairment was symmetric" |
| Postlingual onset | HP:0008596 (Postlingual sensorineural hearing impairment) | Onset at 12–30 years, mean 22 years |
| Onset-age terms | HP:0003621 (Juvenile onset); HP:0011462 (Young adult onset); HP:0003581 (Adult onset) | Depends on the individual |
| Severity range | HP:0012712 (Mild hearing impairment); HP:0012713 (Moderate hearing impairment); HP:0012714 (Severe hearing impairment) | Ranged "from severe to moderate to mild" |
| Audiogram shape | No HPO term found for "flat audiogram" | Flat in 14 of 16 tabulated patients, sloping in 2 |
| Tinnitus | HP:0000360 (Tinnitus) | "High-frequency tinnitus was reported in 73% of affected members at the onset of hearing loss" |
| Vestibular involvement | none assigned | Vertigo absent in all 16 tabulated affected members |
| Inner-ear malformation | none assigned | Excluded; temporal-bone CT was normal in the proband |

- **Inheritance term:** HP:0000006 (Autosomal dominant inheritance).
- **Quality of life:** No disease-specific quality-of-life data exist. The expected impact is that of acquired progressive bilateral hearing loss in young adults, affecting communication, work and social life; this is inferred, not measured.

## 4. Genetic/Molecular Information

**Gene:** DIABLO, HGNC:21528 (DIABLO). It encodes the "Diablo IAP-binding mitochondrial protein" (UniProt Q9NR28), 239 amino acids long; OMIM gene entry 605219.

**Variant p.Ser126Leu** ([UniProt VAR_066487](https://web.expasy.org/variant_pages/VAR_066487.html)):
- **Variant details:** rs387906893; c.377C>T in exon 5 (OMIM, via search snippet); ClinVar VariationID 30449 / RCV000023402.
- **Biochemical change:** serine (small, polar) to leucine (hydrophobic), at a highly conserved residue; BLOSUM62 score −2. The residue starts a helix at positions 126–173.
- **Classification:**
  - UniProt labels it LP/P.
  - A search snippet of ClinVar said the record had no classifications from unflagged submitters, last evaluated April 2024. I could not open the ClinVar page to verify this, and it needs checking.
  - No ACMG/AMP re-curation by ClinGen at the variant level was found.
- **Allele frequency:** Absent in 1,000 Chinese control chromosomes. I did not retrieve gnomAD data.
- **Origin:** Germline.
- **Functional consequence** (UniProt summary of Cheng 2011): it "does not increase apoptotic activity compared to wild-type; enhances the degradation of mutant and wild-type protein via heterodimerization". Cells expressing the mutant protein are more prone to calcium-induced loss of mitochondrial membrane potential.
  - The proposed mechanism is **dominant-negative**: loss of the protein through destabilisation of the mutant–wild-type heterodimer. This is supported by in vitro data only.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** None reported.

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported for DFNA64. Infectious agents are not applicable.

## 6. Mechanism / Pathophysiology

**Causal chain:**

1. A germline heterozygous DIABLO c.377C>T (p.Ser126Leu; mature-protein p.Ser71Leu) variant is present. This is demonstrated by cosegregation, LOD 5.66 ([PMID 21722859](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).
2. The mutant protein forms heterodimers with wild-type SMAC, which **leads to** faster degradation of both the mutant and the wild-type protein. This was shown in HeLa cells and recombinant systems, not in ear tissue.
3. Loss of SMAC from mitochondria **results in** mitochondria that are more sensitive to calcium-induced loss of membrane potential. This was shown in HeLa cells; how it happens is not explained.
   - **Branch:** the mutant keeps its normal pro-apoptotic, IAP-antagonising activity and does not increase apoptosis. A simple gain of apoptotic activity is therefore not supported.
4. In cochlear hair cells, which strongly express Diablo during development (upregulated E18.5–P0 in mouse), mitochondrial dysfunction is proposed to **lead to** gradual hair-cell stress and loss. This step is **inferred**: no inner-ear tissue or animal model has tested it.
5. Gradual loss of cochlear function **results in** postlingual, progressive, bilateral sensorineural hearing loss with tinnitus. This is the observed clinical picture.

**Supporting details:**
- **Molecular pathway:** SMAC is "a mitochondrial proapoptotic protein that is released from mitochondria during apoptosis and counters the inhibitory activities of inhibitor of apoptosis proteins, IAPs" ([PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809); biochemical function per Du et al. 2000, PMID 10929711, which ClinGen cites). This is the intrinsic (mitochondrial) apoptosis pathway: cytochrome c and SMAC release, IAP antagonism, then caspase activation.
- **Suggested GO terms:**
  - GO:0006915 (apoptotic process)
  - GO:0043065 (positive regulation of apoptotic process)
  - GO:0001836 (release of cytochrome c from mitochondria)
  - GO:0051881 (regulation of mitochondrial membrane potential)
  - GO:0008656 (cysteine-type endopeptidase activator activity involved in apoptotic process), a molecular-function term
  - GO:0007605 (sensory perception of sound), the disrupted process
- **Cell types:** CL:4023120 (cochlea auditory hair cell); CL:0000855 (sensory hair cell). Hair cells are where Diablo is enriched; whether inner or outer hair cells are more affected is unknown.
- **Chemical:** CHEBI:29108 (calcium(2+)), the stressor in the membrane-potential assays.
- **Context:** The cochlear sensory epithelium is post-mitotic and so vulnerable to mitochondrial damage (review, [Front Cell Neurosci 2015](https://www.frontiersin.org/journals/cellular-neuroscience/articles/10.3389/fncel.2015.00231/pdf)).
- **No data exist** for immune involvement, metabolomics, lipidomics, transcriptomics of patient tissue, single-cell, spatial or CRISPR-screen studies.

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0001690 (ear) → UBERON:0001846 (internal ear) → UBERON:0001844 (cochlea) → UBERON:0002227 (spiral organ of cochlea). Involvement of the organ of Corti is inferred from the hair-cell expression data.
- **Other organs:** None; the disease is nonsyndromic. DIABLO is also highly expressed in human embryonic testis and adrenal gland, but no phenotype is reported there.
- **Cells:** CL:4023120 (cochlea auditory hair cell); CL:0000589 (cochlear inner hair cell) and CL:0000601 (cochlear outer hair cell) are candidates but not specifically shown.
- **Subcellular:** GO:0005739 (mitochondrion); GO:0005758 (mitochondrial intermembrane space), SMAC's resting location; GO:0005829 (cytosol), where it goes when released.
- **Laterality:** Bilateral and symmetric.
- **Vestibular system:** No clinical evidence of involvement.

## 8. Temporal Development

- **Onset:** Adolescence to young adulthood (12–30 years, mean 22 years), insidious, often first noticed as high-frequency tinnitus.
- **Progression:** Slowly progressive with age, from mild to severe. No formal stages or rates in dB per year have been published from the material I read. The disease is lifelong and nothing is known to cause remission.
- **Critical window:** The decade before onset (adolescence) is the window for early audiological monitoring of at-risk relatives. This is inferred.

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant (HP:0000006 (Autosomal dominant inheritance)).
- **Penetrance:** "100% on the basis of the data from investigated individuals." The linkage model assumed 0.90 penetrance.
- **Expressivity:** Variable severity, mostly explained by age.
- **Not observed:** anticipation, mosaicism or a role for consanguinity.
- **Epidemiology:** Prevalence is unknown; only one confirmed family exists, which places it at "<1/1,000,000" scale.
  - That family (127 members over six generations) comes from Henan province, China.
  - No founder effect or carrier frequency has been established.
  - Both sexes are affected. Ages of affected people range from adolescence to old age.

## 10. Diagnostics

- **Audiology** (NCIT:C38036 (Audiometric Test)): pure-tone audiometry shows bilateral symmetric sensorineural loss, usually with a flat audiogram. Immittance is normal. Temporal-bone CT is normal.
- **Genetic testing:** DIABLO is on multigene hearing-loss NGS panels and exome sequencing, as used in the Sloan-Heggen cohort (PMID 26969326). Single-gene testing is listed in the NIH Genetic Testing Registry ([GTR gene 56616](https://www.ncbi.nlm.nih.gov/gtr/genes/56616/)).
  - Because the gene–disease link is only **Limited**, a DIABLO variant found alone should be interpreted cautiously, and other DFNA genes should be ruled out.
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.
- **Biomarkers and omics diagnostics:** None.
- **Differential diagnosis:**
  - other postlingual progressive DFNA forms with flat or mid-frequency audiograms (e.g., TECTA, COCH; the latter has vestibular involvement)
  - mitochondrial (mtDNA) hearing loss, which follows maternal inheritance
  - noise-induced or ototoxic hearing loss, which is environmental and shows a notch or high-frequency pattern
  - Usher syndrome and other syndromic forms, which have extra-auditory features

## 11. Outcome/Prognosis

- **Survival:** No effect on survival or life expectancy is expected; there is no mortality data.
- **Morbidity:** Progressive communication disability that can become severe. There are no quality-of-life (EQ-5D, SF-36) data and no prognostic biomarkers.

## 12. Treatment

- **Disease-specific or gene-targeted therapy:** None exists. There is no pharmacotherapy or pharmacogenomic data.
- **Supportive care:**
  - hearing aids, NCIT:C183182 (Hearing Aid)
  - cochlear implantation for severe loss; I found no NCIT term for this
  - audiological rehabilitation
- **Clinical trials:** I found no trials for DFNA64.
- **Theoretical, untested idea:** Because the proposed mechanism is dominant-negative, allele-specific silencing (ASO or siRNA) is a conceivable future strategy.

## 13. Prevention

- **Primary prevention:** None.
- **Secondary prevention:** Audiometric monitoring of at-risk relatives, starting in adolescence.
- **Tertiary prevention:** Avoiding noise and ototoxic drugs is sensible general advice for anyone with sensorineural hearing loss. It is not proven for DFNA64.
- **Genetic counselling** (NCIT:C15240 (Genetic Counseling)): each child of an affected person has a 50% risk. Prenatal or preimplantation testing is technically possible once the familial variant is known.

## 14. Other Species / Natural Disease

- No naturally occurring DIABLO-related deafness in animals was found.
- The DIABLO ortholog (Diablo) exists in mouse, NCBITaxon:10090 (Mus musculus); the human is NCBITaxon:9606 (Homo sapiens). I did not retrieve the mouse NCBI Gene ID.
- Ser126 is described as highly conserved.

## 15. Model Organisms

- **Smac/Diablo knockout mouse** (Okada et al. 2002, PMID 11971981, [PMC133802](https://pmc.ncbi.nlm.nih.gov/articles/PMC133802); MGI allele [MGI:2183277](https://www.informatics.jax.org/allele/MGI:2183277)):
  - "Smac−/− mice were viable, grew, and matured normally and did not show any histological abnormalities". The cells "responded normally to all apoptotic stimuli"
  - The authors proposed "a redundant molecule or molecules capable of compensating for a loss of Smac function."
  - **Hearing was not examined.**
  - Combined loss of Diablo and caspase-3 causes perinatal lethality ([Cell Death Differ 2011](https://www.nature.com/articles/cdd201150)).
- **Limitation:** A null allele does not reproduce the proposed dominant-negative, heterozygous missense mechanism. No knock-in model of p.Ser126Leu or p.Ser71Leu, and no auditory testing of the knockout, has been reported.
- **Cell models:** HeLa cells expressing the variant (

My last reply was stopped by a safety classifier partway through Section 15 (Model Organisms), and I can't regenerate the part that was withheld. Sections 1–14 above went through in full, along with the start of Section 15 on the knockout mouse.

For the model-organism section, use the sources it was drawing on directly: the knockout mouse paper (Okada et al. 2002, PMID 11971981, [PMC133802](https://pmc.ncbi.nlm.nih.gov/articles/PMC133802)), the mouse allele record [MGI:2183277](https://www.informatics.jax.org/allele/MGI:2183277), and the original DFNA64 paper (PMID 21722859, [PMC3135809](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135809)).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:10929711` *(abstract only)*: "a mitochondrial proapoptotic protein that is released from mitochondria during apoptosis and counters the inhibitory activities of inhibitor of apoptosis proteins, IAPs"
  - closest text in source: "Smac promotes caspase-9 activation by binding to inhibitor of apoptosis proteins, IAPs, and removing their inhibitory activity"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:614152` (1 mention)
- `DOID:0110585` (1 mention), reported as "DOID"
- `ORPHA:90635` (1 mention)
- `CCID:004645` (1 mention)
- `MGI:2183277` (5 mentions)

38 of 44 terms resolved to a current term; the rest could not be looked up either way.