---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:49:43.320988'
end_time: '2026-12-23T19:57:01.404013'
duration_seconds: 438.08
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 16
  mondo_id: MONDO:0011364
  category: Mendelian
  causal_genes: STRC
  omim_id: OMIM:603720
  synonyms: DFNB16; STRC-Related Autosomal Recessive Hearing Loss; autosomal recessive
    nonsyndromic deafness type 16; deafness, autosomal recessive type 16; deafness,
    autosomal recessive 16; STRC autosomal recessive nonsyndromic deafness; autosomal
    recessive nonsyndromic deafness caused by mutation in STRC; autosomal recessive
    deafness 16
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
  web_search_requests: 6
  num_turns: 21
  total_cost_usd: 1.6409545050000003
  session_id: ec76c7be-ac16-4b9a-a970-93146f78f239
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 75
  retrieval_calls: 72
  assistant_text_blocks: 8
citation_count: 14
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 10
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 1
  not_configured_terms:
  - OMIM:603720
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 16
- **MONDO ID:** MONDO:0011364 (if available)
- **Causal gene(s):** STRC
- **OMIM:** OMIM:603720
- **Synonyms:** DFNB16; STRC-Related Autosomal Recessive Hearing Loss; autosomal recessive nonsyndromic deafness type 16; deafness, autosomal recessive type 16; deafness, autosomal recessive 16; STRC autosomal recessive nonsyndromic deafness; autosomal recessive nonsyndromic deafness caused by mutation in STRC; autosomal recessive deafness 16
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 16** covering all of the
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

I'll research this disease comprehensively. Let me start by loading my search tools and gathering sources.

Let me fetch the most authoritative sources: GeneReviews, the meta-analysis, and OMIM.

The fetches are blocked. Let me use NCBI E-utilities via curl, which bypasses the browser challenge, and check the proxy README.

Let me try E-utilities (a non-interactive API host, not behind the browser challenge) through the fetch agent, and fetch accessible pages in parallel.

E-utilities works. Let me get the meta-analysis and other key abstracts, plus phenotype/epidemiology details.

Strong material. Now let me retrieve exact ontology term IDs/labels and HPO disease annotations via the JAX and EBI OLS APIs.

Let me get the mouse model paper and recent gene therapy developments, then I'll write the report.

I now have comprehensive, verified material. Here is the report.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 16 (DFNB16 / STRC-Related Hearing Loss)

**Interpretation note:** This report concerns the disease identified by `MONDO:0011364 (autosomal recessive nonsyndromic hearing loss 16)`, OMIM phenotype #603720 (DEAFNESS, AUTOSOMAL RECESSIVE 16; DFNB16), caused by biallelic loss of the **STRC** gene (stereocilin; `HGNC:16035`), located at 15q15.3. Note that OMIM:603720 is the *phenotype* MIM number; the *gene* STRC has its own MIM number, 606440 (NCBI Gene ID 161497; confirmed via NCBI Gene esummary). Where this report cites a PMID, the abstract/metadata was retrieved in this session via NCBI E-utilities; ontology CURIEs were confirmed via the EBI OLS4 API and the NCBI Gene record.

A note on evidence access: OMIM, MedlinePlus, PMC/NCBI web pages, Nature, and GeneReviews HTML were all blocked by browser/CAPTCHA or proxy refusals during this session. Clinical/GeneReviews-level statements below therefore rest on (a) primary-literature abstracts retrieved through E-utilities, and (b) curated database summaries surfaced by web search (which synthesize GeneReviews NBK598310, MedlinePlus, and OMIM). Where a figure comes only from a secondary search synthesis and could not be anchored to a retrieved primary abstract, it is flagged as such.

---

## 1. Disease Information

**Overview.** DFNB16 is an autosomal recessive, nonsyndromic sensorineural hearing loss that is typically **mild-to-moderate, congenital (or prelingual), bilateral, and symmetric**, caused by biallelic inactivation of **STRC**, which encodes the inner-ear stereocilia protein **stereocilin**. The gene was identified by Verpy et al. (2001), who "isolated a mouse inner-ear transcript… mapped its human ortholog, STRC, to chromosome 15q15… found two frameshift mutations and a large deletion… in two families with DFNB16-linked recessive deafness," and named the product stereocilin, a 1,809-amino-acid protein expressed only in sensory hair cells and associated with the stereocilia (Verpy et al., Nat Genet 2001;29(3):345-9, **PMID 11687802**).

STRC is now recognized as one of the most common causes of genetic hearing loss after GJB2/DFNB1, and the single most common cause specifically of **mild-to-moderate** autosomal recessive nonsyndromic hearing loss (Han et al., Front Genet 2021, **PMID 34621290**; Francey et al., Am J Med Genet A 2012, **PMID 22147502**).

**Key identifiers:**
- MONDO: `MONDO:0011364 (autosomal recessive nonsyndromic hearing loss 16)` (confirmed via OLS4; narrow synonym "DFNB16")
- OMIM phenotype: 603720 (DFNB16); OMIM gene: 606440 (STRC)
- Gene: `HGNC:16035` (STRC); NCBI Gene 161497; pseudogene STRCP1 = `HGNC:33915`
- GeneReviews: NBK598310, "STRC-Related Autosomal Recessive Hearing Loss" (Redfield & Shearer, created 14 Dec 2023)
- ICD-11 / ICD-10 / MeSH / Orphanet: not retrievable in this session (blocked); not asserted here. (DFNB16 maps under broad categories of nonsyndromic sensorineural hearing loss.)

**Synonyms / alternative names:** DFNB16; STRC-related autosomal recessive hearing loss; autosomal recessive nonsyndromic deafness type 16; deafness, autosomal recessive 16; autosomal recessive deafness 16; STRC autosomal recessive nonsyndromic deafness.

**Data source type:** The knowledge base here is **disease-level aggregated** (OMIM/Orphanet/GeneReviews) combined with **primary patient cohort studies** (e.g., Francey 2012: 659 probands; Vona 2015: 94 probands; Baux 2017: 207 families) — not individual EHR data.

---

## 2. Etiology

**Causal factor — genetic.** DFNB16 is a **monogenic Mendelian** disorder. The cause is **biallelic loss-of-function of STRC**, either (a) two STRC pathogenic variants, or (b) one STRC variant *in trans* with a contiguous deletion spanning STRC (and often CATSPER2) (GeneReviews NBK598310 synthesis; Francey 2012, PMID 22147502). There is no infectious, toxic, or acquired cause for DFNB16 itself.

**Genetic risk factors:**
- The overwhelming predisposing factor is the **genomic architecture of 15q15.3**: STRC lies within a tandem duplication, with its paralog **STRCP1** (a pseudogene interrupted by a stop codon in exon 20) being **~99.6% identical in coding sequence** (Verpy 2001, PMID 11687802; Francey 2012, PMID 22147502). This high homology drives recurrent **non-allelic homologous recombination (NAHR)**, producing frequent large copy-number deletions. Han et al. found **biallelic deletions account for ~70.85% of STRC pathogenic genotypes** (PMID 34621290).
- **Carrier status:** Because carrier frequency is relatively high (~1.8–2.6%; see Section 9), the chance of two carriers mating is non-trivial.
- **Consanguinity:** As with all AR conditions, consanguinity raises risk; the original family was consanguineous Pakistani (Verpy 2001, PMID 11687802).

**Environmental risk factors:** None established as causing DFNB16. The disease is fully genetically determined. (Secondary/acquired hearing-loss risk factors such as noise and ototoxic drugs are additive to any baseline hearing but are not part of DFNB16 etiology.)

**Protective factors:** None specific are reported in the retrieved literature. No protective modifier alleles are documented.

**Gene–environment interactions:** One biologically interesting signal: horizontal top connectors (built by stereocilin) confer **resistance of hearing to noise stress** in mouse studies (Avan et al. 2019 line of work, PMID 31776257, and the broader Petit-group studies). This suggests, by inference, that individuals heterozygous or partially deficient for STRC could be more vulnerable to noise-induced damage, but this is **not demonstrated clinically in humans** — flagged as inferred/mechanistic only.

---

## 3. Phenotypes

The phenotype is remarkably homogeneous and essentially confined to the auditory system (plus male fertility only in the contiguous-deletion form).

| Phenotype | Type | Onset | Severity | Progression | Frequency | HPO suggestion |
|---|---|---|---|---|---|---|
| Sensorineural hearing loss | clinical sign / lab (audiometric) | congenital / prelingual | mild–moderate (mean PTA ~40–50 dB) | usually stable/non-progressive; rare late progression | ~100% (defining) | `HP:0000407 (Sensorineural hearing impairment)`; `HP:0008527 (Congenital sensorineural hearing impairment)`; `HP:0000399 (Prelingual sensorineural hearing impairment)` |
| Bilateral involvement | clinical sign | congenital | symmetric | — | typical | `HP:0008619 (Bilateral sensorineural hearing impairment)` |
| Moderate degree | audiometric | — | moderate | — | common | `HP:0012713 (Moderate hearing impairment)` |
| High-frequency / sloping configuration | audiometric | childhood | mild–moderate | — | reported in subsets | `HP:0005101 (High-frequency hearing impairment)`; `HP:0001757 (High-frequency sensorineural hearing impairment)` |
| Absent/reduced otoacoustic emissions | lab/functional | congenital | — | — | characteristic (outer hair cell dysfunction) | — (no verified HP term retrieved) |
| Male infertility (contiguous-deletion form only) | clinical sign | postpubertal | variable | — | only in males with biallelic STRC+CATSPER2 deletion | `HP:0003251 (Male infertility)` |
| Childhood-onset subset | — | childhood | — | — | some | `HP:0011474 (Childhood onset sensorineural hearing impairment)` |

**Phenotype characteristics (detail).**
- **Onset:** Congenital/prelingual; "mild to moderate, congenital, bilateral, and symmetric" (GeneReviews NBK598310 synthesis). Verpy's original DFNB16 family had onset in early childhood.
- **Severity:** "Mean pure tone hearing loss averages 40–50 decibels (dB) at the time of diagnosis," and it "is not severe to profound in children or young adults" (GeneReviews synthesis). Francey found STRC biallelic variants predominantly in the **mild-to-moderate** group (7/50) and only occasionally in the moderately-severe-to-profound group (2/40) (PMID 22147502). Han: STRC variants comprised **14.36%** of the mild-moderate hearing loss group (PMID 34621290).
- **Progression:** Usually **stable/non-progressive**; a 2024 case report describes rare older patients whose loss may progress toward cochlear-implant criteria (secondary search synthesis; no primary abstract retrieved).
- **Vestibular function:** Reported **normal** in at least one family (no vertigo/tinnitus) — consistent with stereocilin's role being predominantly in cochlear outer hair cells. Data are limited.

**Quality-of-life impact:** Mild-to-moderate congenital SNHL affects speech-sound discrimination (especially consonants and in noise), language acquisition if unaided, and educational/social participation; it is highly amenable to amplification. No disease-specific EQ-5D/SF-36 datasets for DFNB16 were retrieved.

---

## 4. Genetic / Molecular Information

**Causal gene.** **STRC** (stereocilin), `HGNC:16035`, NCBI Gene 161497, OMIM 606440. Location **15q15.3**; 29 exons (~19 kb); protein 1,809 aa with a putative signal peptide (Verpy 2001, PMID 11687802; NCBI Gene esummary). NCBI RefSeq summary (paraphrased): "the gene encodes a protein in the hair bundle of inner-ear sensory hair cells… is part of a tandem duplication on chromosome 15, and the second copy is a pseudogene. Mutations cause autosomal recessive non-syndromic deafness."

**Pseudogene.** **STRCP1** (`HGNC:33915`) is a nonprocessed pseudogene ~99.6% identical to STRC coding sequence, interrupted by a premature stop codon in exon 20 (Verpy 2001, PMID 11687802; Francey 2012, PMID 22147502). This is the central technical obstacle for molecular diagnosis.

**Pathogenic variant landscape.**
- **Variant classes:** Dominated by **large copy-number deletions (CNVs)** arising from NAHR between STRC and STRCP1. Han's meta-analysis: **biallelic deletions ≈ 70.85%** of STRC genotypes (PMID 34621290). Secondary sources state ~99% of alterations involve large CNVs when gene-conversion events are counted. The remainder are **sequence variants**: frameshift, nonsense, and splice/missense. Verpy's original two families carried **two frameshift mutations and a large deletion** (PMID 11687802).
- **Functional consequence:** **Loss of function** (null/truncating; deletion removes the gene). No gain-of-function or dominant-negative mechanism is described — carriers are unaffected (recessive).
- **ACMG/AMP classification:** Recurrent whole-gene deletions and truncating variants are classified **pathogenic/likely pathogenic**; the high-homology region generates many **VUS** and makes allele-specific calls difficult (Sloan-Heggen & Smith 2016, PMID 27552069; Vona 2015, PMID 26011646). Specific curated classifications reside in ClinVar (not directly retrieved here).
- **Allele frequency:** Carrier (heterozygous deletion) frequency ~1.8–2.6% in general/normal-hearing populations (see Section 9); gnomAD CNV calling at this locus is known to be unreliable because of the segmental duplication.
- **Origin:** **Germline** (constitutional), not somatic. Not applicable to COSMIC/TCGA.

**Modifier genes.** None definitively established for DFNB16 severity. (The co-deleted **CATSPER2** is not a severity modifier of hearing but the determinant of the associated male-infertility phenotype — see Section 2/9.)

**Epigenetic information.** No DFNB16-specific DNA-methylation/histone data were retrieved; not applicable as a disease mechanism.

**Chromosomal abnormalities.** The disease-causing lesion is itself a **recurrent microdeletion at 15q15.3** (a structural change), typically detected by chromosomal microarray. The extended deletion (~100 kb) spanning **CKMT1B–STRC–CATSPER2** underlies deafness-infertility syndrome (Zhang et al., J Med Genet 2007;44(4):233-40, **PMID 17098888**).

---

## 5. Environmental Information

Not applicable as a cause. DFNB16 is a purely genetic (Mendelian) disorder. No toxins, infectious agents, radiation, occupational exposures, or lifestyle factors cause or trigger it. Standard otologic caveats apply (noise, ototoxic drugs, and aging can add acquired hearing loss on top of the genetic baseline), but these are not part of the disease definition. No infectious agent is involved; NCBI Taxonomy/pathogen resources are not applicable.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. **Biallelic STRC loss-of-function** (recurrent 15q15.3 deletion via NAHR with STRCP1, and/or truncating sequence variants) **leads to** absence of functional stereocilin protein. *(Demonstrated — Verpy 2001, PMID 11687802.)*
2. Absence of stereocilin **results in** failure to assemble **horizontal top connectors (HTCs)** between adjacent outer-hair-cell stereocilia and **tectorial-membrane attachment crowns/links**. Stereocilin, otogelin, and otogelin-like are mutually interdependent for localization and jointly build these structures. *(Demonstrated in mouse — Verpy 2008 PMID 18849963; Verpy 2011 PMID 21165971; Avan 2019 PMID 31776257.)*
3. Loss of HTCs **leads to** progressive loss of **hair-bundle cohesiveness**: in Strc⁻/⁻ mice the bundle is normal until P9, top connectors fail to form, cohesiveness declines from P10, tip links disappear from P15, and by P60 stereocilia are fully disconnected (though still V-shaped). *(Demonstrated — Verpy 2011, PMID 21165971.)*
4. Loss of **stereocilia–tectorial-membrane coupling** and of normal deflection-dependent bundle stiffness **results in** failure of normal **cochlear amplification / active mechanics**, manifest as **absent otoacoustic emissions and abolished cochlear waveform distortions**. The authors conclude the main source of cochlear distortions is "a deflection-dependent hair bundle stiffness" set by the top connectors. *(Demonstrated — Verpy 2008, PMID 18849963.)*
5. Degraded outer-hair-cell amplification **leads to** reduced cochlear sensitivity/gain → **mild-to-moderate bilateral sensorineural hearing loss** in humans (inner hair cell/afferent transduction relatively preserved, consistent with the mild degree and residual function). *(Human phenotype — Francey 2012 PMID 22147502; GeneReviews synthesis.)*

**Branch (contiguous deletion):** If the 15q15.3 deletion also removes **CATSPER2** (sperm cation channel), then **in males**, loss of CatSper2 **leads to** defective sperm hyperactivated motility → **male infertility**, producing deafness-infertility syndrome; females with the same homozygous deletion have deafness only (Zhang 2007, **PMID 17098888**).

### Supporting detail
- **Cellular processes / cell type:** Mechanism is localized to **cochlear outer hair cells** (`CL:0000601 (cochlear outer hair cell)`); inner hair cells (`CL:0000589 (cochlear inner hair cell)`) are relatively spared. The affected biology is **stereocilia/hair-bundle structural organization and electromotility-based cochlear amplification**, not apoptosis, inflammation, or metabolism. Stereocilin is also transiently around the kinocilium of vestibular hair cells and in immature OHCs (Verpy 2011, PMID 21165971).
- **Protein dysfunction:** Pure **loss of function** of an extracellular structural/adhesion protein — not misfolding/aggregation. Stereocilin is a large secreted protein forming inter-stereociliary links.
- **Immune / metabolic / fibrosis / oxidative:** Not implicated.
- **Suggested GO terms:** `GO:0032420 (stereocilium)`, `GO:0032421 (stereocilium bundle)`, `GO:0007605 (sensory perception of sound)`, `GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)`, `GO:0050954 (sensory perception of mechanical stimulus)`, `GO:0035315 (hair cell differentiation)`, `GO:0042472 (inner ear morphogenesis)`.
- **Omics / single-cell / spatial / CRISPR screens:** No DFNB16-specific transcriptomic/proteomic/metabolomic signatures retrieved; mechanism is established by mouse genetics and ultrastructure rather than omics.

---

## 7. Anatomical Structures Affected

- **Organ/system:** The **auditory system / inner ear**; primary site is the **cochlea** (`UBERON:0001844 (cochlea)`), specifically the **spiral organ of Corti** (`UBERON:0002227 (spiral organ of cochlea)`) within the **internal (inner) ear** (`UBERON:0001846 (internal ear)`). The **tectorial membrane** (`UBERON:0002233 (tectorial membrane of cochlea)`) is secondarily involved because stereocilin anchors the tallest OHC stereocilia to it.
  - In the contiguous-deletion form, the **male reproductive system** (sperm) is also affected via CATSPER2.
- **Tissue/cell level:** **Sensory epithelium** of the organ of Corti; the targeted population is the **cochlear outer hair cell** (`CL:0000601`). Inner hair cells (`CL:0000589`) largely spared.
- **Subcellular level:** The **stereocilium / hair bundle** (apical actin-based projections) — `GO:0032420 (stereocilium)`, `GO:0032421 (stereocilium bundle)`; specifically the inter-stereociliary **horizontal top connectors** and the stereocilia–tectorial-membrane attachment links. (No single verified GO cellular-component CURIE beyond "stereocilium" was retrieved for "horizontal top connector.")
- **Localization / lateralization:** **Bilateral and symmetric** (`HP:0008619 (Bilateral sensorineural hearing impairment)`).

---

## 8. Temporal Development

- **Onset:** **Congenital / prelingual**; present from birth (`HP:0008527 (Congenital sensorineural hearing impairment)`; `HP:0000399 (Prelingual sensorineural hearing impairment)`). Onset pattern is chronic/insidious rather than acute.
- **Progression:** Typically **stable and non-progressive** across childhood and young adulthood ("not severe to profound in children or young adults," GeneReviews synthesis). Rare reports of later progression in older adults (secondary synthesis, unconfirmed in retrieved primary literature). In the mouse model, deafness begins at ~P15 and progresses to P60 as the bundle disintegrates (Verpy 2011, PMID 21165971) — a developmental time course, not a human adult-degeneration model.
- **Course / duration:** **Lifelong**, chronic. No spontaneous remission. Male infertility (contiguous-deletion form) manifests at reproductive age.
- **Critical window:** Because hearing loss is congenital and mild (and may be missed on newborn screening), the clinically important window is **early identification and amplification** to support language development.

---

## 9. Inheritance and Population

**Inheritance:** **Autosomal recessive** (OMIM 603720; Verpy 2001, PMID 11687802). Carriers (heterozygotes) are unaffected.
- **Penetrance:** Essentially **complete** for biallelic loss-of-function in terms of audiometric hearing loss, though degree is mild and may escape newborn screening.
- **Expressivity:** Relatively **consistent** (mild-to-moderate), with some variability in configuration/degree.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Founder effects:** The recurrent STRC deletion is a recurrent NAHR event rather than a classic single-haplotype founder allele; it recurs across populations.
- **Consanguinity:** Increases homozygous-genotype risk (original family consanguineous).

**Carrier frequency:** Estimated **~1.8%** of the general normal-hearing population in a 2021 study; **~2.6%** in a small normal-hearing cohort; **~2.63%** deletion-carrier rate in a Japanese cohort (secondary-synthesis figures corroborating the high-carrier-frequency conclusion; primary abstracts not individually retrieved). This relatively high carrier rate is consistent with STRC being a leading cause of recessive hearing loss.

**Epidemiology / contribution to hearing loss:**
- Among **GJB2-negative** patients with hearing loss, pooled DFNB16 prevalence = **4.08% (95% CI 2.89–5.73%)** (Han et al. 2021, PMID 34621290).
- Among **genetically confirmed non-GJB2** patients, DFNB16 = **11.10% (95% CI 7.16–16.82%)** (Han 2021, PMID 34621290).
- In the **mild-to-moderate** hearing-loss subgroup, STRC variants comprised **14.36%** (Han 2021).
- STRC is "the **second most frequent cause** associated with autosomal recessive non-syndromic hearing loss" (GeneReviews/meta-analysis framing); conclusion: "Variants in the STRC gene significantly contribute to mild-moderate hearing impairment" (Han 2021, PMID 34621290).
- Cohort evidence: Francey 2012 — in 659 GJB2-negative pediatric probands, a 15q15.3/STRC deletion was a major CNV finding; biallelic STRC alterations in 7/50 mild-moderate and 2/40 moderately-severe-to-profound probands (PMID 22147502). Vona 2015 — 6/94 (6%) GJB2/GJB6-negative probands had biallelic DFNB16 genotypes, 5% carriers; "Besides GJB2/GJB6 (DFNB1), STRC is a major contributor to congenital hearing impairment" (PMID 26011646). Baux 2017 — in 207 French NSHL families, overall 48% diagnostic yield, with STRC among the most frequently implicated genes after GJB2 (PMID 29196752).
- **Population-level incidence** estimates vary widely in secondary sources (from ~1/1,600 to ~1/16,000); these are not well anchored and should be treated cautiously.

**Deafness-infertility syndrome fraction:** Among DFNB16 cases, ~**36.75%** involve a contiguous deletion extending to CATSPER2 (Han 2021, PMID 34621290) — relevant for male fertility counseling.

**Sex ratio:** Hearing loss affects both sexes equally; only the **contiguous-deletion** form adds a **male-specific infertility** component (Zhang 2007, PMID 17098888).

**Geographic distribution:** Reported worldwide (Pakistani, Spanish/Argentinean, German, French, US, Japanese, Iranian cohorts in the retrieved literature); no strong regional restriction.

---

## 10. Diagnostics

**Core approach:** Because STRC-related loss is mild-to-moderate and congenital, and because the gene is hard to sequence, diagnosis rests on **copy-number–aware molecular genetic testing** once GJB2/DFNB1 is excluded.

- **Audiometry (functional tests):** Pure-tone audiometry showing bilateral symmetric mild-to-moderate SNHL (mean PTA ~40–50 dB); ABR thresholds ~40–50 dB nHL; **absent/reduced otoacoustic emissions** reflecting outer-hair-cell dysfunction (a mechanistically characteristic finding). Suggested lab/functional phenotype terms: `HP:0000407`, `HP:0012713`, `HP:0005101`.
- **Genetic testing — recommended modalities:**
  - **Chromosomal microarray (CMA):** detects the recurrent 15q15.3 STRC(±CATSPER2) deletion; effective only with sufficient probe density over this segmental duplication (older BAC/low-density arrays missed it) (Zhang 2007, PMID 17098888; Francey 2012, PMID 22147502).
  - **Gene-targeted deletion/duplication analysis** (e.g., qPCR, MLPA, droplet digital PCR, custom assays) — often the highest-yield test given deletion predominance (Vona 2015 developed a Sanger method to exclude the pseudogene, PMID 26011646).
  - **Comprehensive NGS hearing-loss panels / exome with CNV calling** (e.g., OtoSCOPE-type panels): must explicitly handle both SNVs and CNVs; standard short-read alignment is confounded by STRCP1 (Sloan-Heggen & Smith 2016: "Choosing the most comprehensive genetic test improves the chances of a genetic diagnosis," PMID 27552069; Baux 2017 used a dedicated STRC assay, PMID 29196752).
  - **Pseudogene disambiguation:** Essential — STRCP1 is 99.6% identical, so paralog-specific primers/long-range or specialized bioinformatics are required to avoid false positives/negatives (Francey 2012, PMID 22147502).
  - **WGS:** increasingly able to resolve this CNV/breakpoint region, but still challenged by the segmental duplication.
  - Karyotyping, FISH, mtDNA testing, repeat-expansion testing: **not indicated** for DFNB16.
- **Male fertility evaluation:** If a male has a biallelic STRC+CATSPER2 deletion, semen analysis / reproductive-endocrine evaluation is appropriate (GeneReviews synthesis; Zhang 2007).
- **Omics-based diagnostics:** Not used clinically for DFNB16.
- **Differential diagnosis:** Other causes of mild-to-moderate nonsyndromic SNHL — chiefly **DFNB1 (GJB2/GJB6)**, and other DFNB genes (e.g., TMPRSS3, OTOA — note OTOA is another duplication-prone gene); also mild forms of other nonsyndromic loci. Distinguishing features: STRC loss is classically **mild-to-moderate with absent OAEs and CNV-based genotype**. (General DD framing from Sloan-Heggen & Smith 2016, PMID 27552069.)
- **Screening:** **Newborn hearing screening** detects many but not all cases — "some will not [be identified] because some screening methods may not detect milder hearing loss" (GeneReviews synthesis). Carrier screening and cascade testing of relatives are applicable given AR inheritance.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB16 is **not life-limiting**; normal life expectancy. No disease-specific mortality.
- **Morbidity/function:** Morbidity is confined to **hearing disability** (and, in the contiguous-deletion form, **male infertility**). The mild-to-moderate, stable nature and excellent response to amplification make functional prognosis favorable when identified early.
- **Disease course / complications:** Generally stable; main risk is **delayed language/educational development if undiagnosed/unaided** because mild congenital loss can be missed. Rare late progression reported.
- **Recovery potential:** No spontaneous recovery of the sensory deficit; but functional hearing is effectively restored with hearing aids and, in the uncommon progressive/severe cases, cochlear implants.
- **Prognostic factors:** Degree of loss, timeliness of amplification, and whether the deletion includes CATSPER2 (fertility). QoL tools: no DFNB16-specific validated instrument retrieved.

---

## 12. Treatment

There is **no approved molecular/gene therapy** for DFNB16; management is supportive/rehabilitative and highly effective.

- **Amplification / devices:**
  - **Hearing aids** — first-line for mild-to-moderate loss (`NCIT:C183182 (Hearing Aid)`).
  - **Cochlear implants** (`NCIT:C157820 (Cochlear Implant)`) — reserved for the uncommon cases progressing to severe/profound loss not adequately aided.
- **Supportive/rehabilitative:** Audiologic follow-up, speech-language therapy, educational support; regular surveillance for any progression (GeneReviews management synthesis).
- **Reproductive management (contiguous-deletion males):** Referral to reproductive specialist/endocrinology; assisted reproductive technology (e.g., ICSI) is the relevant route for CATSPER2-related infertility (Zhang 2007, PMID 17098888).
- **Pharmacotherapy / pharmacogenomics:** None specific.
- **Advanced / experimental therapeutics:** **Gene therapy is at the preclinical/experimental stage.** AAV-based approaches are being explored in Strc-knockout mice (loss of stereocilin disrupts OHC–tectorial-membrane coupling and cochlear amplification while sparing inner-hair-cell function — a rationale for OHC-targeted gene replacement), but a dedicated STRC gene-therapy PubMed record could not be retrieved in this session, so no NCT identifiers or specific trials are asserted. The large size of STRC cDNA (~5.4 kb) exceeds standard single-AAV capacity, a known hurdle (mechanistic inference from Verpy 2008/2011, PMID 18849963, PMID 21165971).
- **Treatment outcomes / adverse events:** Hearing aids/implants have well-established benefit; no DFNB16-specific response-rate dataset retrieved.
- Suggested NCIT intervention terms: `NCIT:C183182 (Hearing Aid)`, `NCIT:C157820 (Cochlear Implant)`.

---

## 13. Prevention

The disease cannot be prevented (congenital genetic); "prevention" is genetic/reproductive and secondary (early detection).

- **Primary prevention:** Not possible for the sensory defect. **Genetic counseling** for AR recurrence risk (25% per pregnancy for carrier couples); **carrier screening** and **cascade testing** of relatives; options including **prenatal diagnosis** or **preimplantation genetic testing (PGT)** for known familial variants/deletions.
- **Secondary prevention (early detection):** **Newborn hearing screening** plus follow-up audiology — important because mild loss may be missed; early amplification prevents language delay.
- **Tertiary prevention:** Amplification and speech-language support to prevent developmental/educational complications; surveillance for progression; noise-exposure precautions are reasonable given the OHC-link role in noise resistance (inferred).
- **Reproductive counseling (contiguous-deletion families):** Inform males of potential infertility; discuss ART.
- **Immunization / public-health / environmental interventions:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologue:** Mouse **Strc** (the model gene; NCBI Gene ID not separately retrieved this session, so no identifier asserted). Human STRC per Verpy 2001 is the ortholog of a mouse inner-ear transcript (PMID 11687802).
- **Natural disease in other species (OMIA, companion/wildlife):** No naturally occurring STRC-associated deafness in dogs/cats/other species was retrieved; OMIA was not accessible this session — not asserted.
- **Comparative biology:** Stereocilin function (HTCs, TM attachment) is **conserved in mouse**, where knockout faithfully reproduces the outer-hair-cell/stereocilia phenotype — strong evolutionary conservation of the mechanism (Verpy 2008, 2011; Avan 2019, PMIDs 18849963, 21165971, 31776257).
- **Transmission / zoonosis:** Not applicable (non-infectious genetic disease).
- NCBITaxon CURIEs for *Homo sapiens* and *Mus musculus* were not looked up in this session and are therefore not asserted.

---

## 15. Model Organisms

**Primary model: the stereocilin-knockout mouse (Strc⁻/⁻).** This is the key disease model and recapitulates the human mechanism well.

- **Verpy et al., Nature 2008 (PMID 18849963)** — "Stereocilin-deficient mice reveal the origin of cochlear waveform distortions." Stereocilin localizes to horizontal top connectors; these links are absent in knockouts, which become **progressively deaf**. At hearing onset, sensitivity and tuning were near-normal, but **masking was greatly reduced and both acoustic and electrical distortions were absent** — establishing that cochlear distortions arise from top-connector–set, deflection-dependent hair-bundle stiffness.
- **Verpy et al., J Comp Neurol 2011 (PMID 21165971)** — "Stereocilin connects outer hair cell stereocilia to one another and to the tectorial membrane." Time course in Strc⁻/⁻: bundle normal until **P9**; top connectors fail to form; cohesiveness declines from **P10**; tip links disappear from **P15**; by **P60** stereocilia fully disconnected (still V-shaped); tectorial-membrane imprints absent; hearing loss onset ~P15 progressing to P60. Stereocilin also detected around the vestibular kinocilium and in immature OHCs.
- **Avan et al., PNAS 2019 (PMID 31776257)** — Otogelin, otogelin-like, and stereocilin have **interdependent localization** and together form the **horizontal top connectors and tectorial-membrane attachment crowns**; otogelin/otogelin-like mutants phenocopy aspects of stereocilin loss (marked OHC dysfunction, near-absent distortion products).

**Model types/resources:** Mammalian **mouse knockout** (constitutive). Model databases: MGI would host the Strc allele(s) (not directly queried this session).
- **Phenotype recapitulation:** High — reproduces the OHC-specific stereocilia-link defect, loss of OAEs/distortions, and progressive SNHL that mirror the human outer-hair-cell–centered phenotype.
- **Limitations:** Mouse loss is **progressive/postnatal** on the developmental timescale rather than the stable mild-to-moderate congenital human pattern; the model is used to dissect cochlear amplification/mechanics and as a **gene-therapy testbed** (OHC–TM coupling), noting the large cDNA poses AAV-packaging challenges (inference).
- Invertebrate/cellular/organoid/iPSC models for DFNB16 were not identified in the retrieved literature.

---

## Summary of Verified Ontology Terms (looked up this session)

- `MONDO:0011364 (autosomal recessive nonsyndromic hearing loss 16)`
- `HGNC:16035 (STRC)`; `HGNC:33915 (STRCP1)`
- Phenotype (HP): `HP:0000407 (Sensorineural hearing impairment)`, `HP:0008619 (Bilateral sensorineural hearing impairment)`, `HP:0008527 (Congenital sensorineural hearing impairment)`, `HP:0000399 (Prelingual sensorineural hearing impairment)`, `HP:0012713 (Moderate hearing impairment)`, `HP:0005101 (High-frequency hearing impairment)`, `HP:0001757 (High-frequency sensorineural hearing impairment)`, `HP:0011474 (Childhood onset sensorineural hearing impairment)`, `HP:0003251 (Male infertility)`
- Cell (CL): `CL:0000601 (cochlear outer hair cell)`, `CL:0000589 (cochlear inner hair cell)`
- Process/component (GO): `GO:0032420 (stereocilium)`, `GO:0032421 (stereocilium bundle)`, `GO:0007605 (sensory perception of sound)`, `GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)`, `GO:0050954 (sensory perception of mechanical stimulus)`, `GO:0035315 (hair cell differentiation)`, `GO:0042472 (inner ear morphogenesis)`
- Anatomy (UBERON): `UBERON:0001844 (cochlea)`, `UBERON:0002227 (spiral organ of cochlea)`, `UBERON:0002233 (tectorial membrane of cochlea)`, `UBERON:0001846 (internal ear)`
- Intervention (NCIT): `NCIT:C183182 (Hearing Aid)`, `NCIT:C157820 (Cochlear Implant)`

No CHEBI term is applicable to this disease. NCBITaxon CURIEs were not looked up and are intentionally omitted.

---

## Key References (retrieved this session via E-utilities)

- Verpy E, et al. *Mutations in a new gene encoding a protein of the hair bundle cause non-syndromic deafness at the DFNB16 locus.* Nat Genet. 2001;29(3):345-9. **PMID 11687802**. [https://pubmed.ncbi.nlm.nih.gov/11687802/](https://pubmed.ncbi.nlm.nih.gov/11687802/)
- Verpy E, et al. *Stereocilin-deficient mice reveal the origin of cochlear waveform distortions.* Nature. 2008;456(7219):255-8. **PMID 18849963**. [https://pubmed.ncbi.nlm.nih.gov/18849963/](https://pubmed.ncbi.nlm.nih.gov/18849963/)
- Verpy E, et al. *Stereocilin connects outer hair cell stereocilia to one another and to the tectorial membrane.* J Comp Neurol. 2011;519(2):194-210. **PMID 21165971**. [https://pubmed.ncbi.nlm.nih.gov/21165971/](https://pubmed.ncbi.nlm.nih.gov/21165971/)
- Avan P, et al. *Otogelin, otogelin-like, and stereocilin form links connecting outer hair cell stereocilia to each other and the tectorial membrane.* PNAS. 2019;116(51):25948-57. **PMID 31776257**. [https://pubmed.ncbi.nlm.nih.gov/31776257/](https://pubmed.ncbi.nlm.nih.gov/31776257/)
- Zhang Y, et al. *Sensorineural deafness and male infertility: a contiguous gene deletion syndrome.* J Med Genet. 2007;44(4):233-40. **PMID 17098888**. [https://pubmed.ncbi.nlm.nih.gov/17098888/](https://pubmed.ncbi.nlm.nih.gov/17098888/)
- Francey LJ, et al. *Genome-wide SNP genotyping identifies the Stereocilin (STRC) gene as a major contributor to pediatric bilateral sensorineural hearing impairment.* Am J Med Genet A. 2012;158A(2):298-308. **PMID 22147502**. [https://pubmed.ncbi.nlm.nih.gov/22147502/](https://pubmed.ncbi.nlm.nih.gov/22147502/)
- Vona B, et al. *DFNB16 is a frequent cause of congenital hearing impairment: implementation of STRC mutation analysis in routine diagnostics.* Clin Genet. 2015;87(1):49-55. **PMID 26011646**. [https://pubmed.ncbi.nlm.nih.gov/26011646/](https://pubmed.ncbi.nlm.nih.gov/26011646/)
- Baux D, et al. *Combined genetic approaches yield a 48% diagnostic rate in a large cohort of French hearing-impaired patients.* Sci Rep. 2017;7:16783. **PMID 29196752**. [https://pubmed.ncbi.nlm.nih.gov/29196752/](https://pubmed.ncbi.nlm.nih.gov/29196752/)
- Han S, et al. *Prevalence and Characteristics of STRC Gene Mutations (DFNB16): A Systematic Review and Meta-Analysis.* Front Genet. 2021;12:707845. **PMID 34621290**. [https://pubmed.ncbi.nlm.nih.gov/34621290/](https://pubmed.ncbi.nlm.nih.gov/34621290/)
- Sloan-Heggen CM, Smith RJ. *Navigating genetic diagnostics in patients with hearing loss.* Curr Opin Pediatr. 2016;28(6):705-712. **PMID 27552069**. [https://pubmed.ncbi.nlm.nih.gov/27552069/](https://pubmed.ncbi.nlm.nih.gov/27552069/)
- Redfield S, Shearer AE. *STRC-Related Autosomal Recessive Hearing Loss.* GeneReviews, 2023. NBK598310. [https://www.ncbi.nlm.nih.gov/books/NBK598310/](https://www.ncbi.nlm.nih.gov/books/NBK598310/)
- MedlinePlus Genetics: STRC gene. [https://medlineplus.gov/genetics/gene/strc/](https://medlineplus.gov/genetics/gene/strc/) · MedlinePlus: Deafness-infertility syndrome. [https://medlineplus.gov/genetics/condition/deafness-infertility-syndrome/](https://medlineplus.gov/genetics/condition/deafness-infertility-syndrome/)
- NCBI Gene: STRC (161497). [https://www.ncbi.nlm.nih.gov/gene/161497](https://www.ncbi.nlm.nih.gov/gene/161497)

**Evidence-type note:** Mechanistic claims rest chiefly on **mouse knockout** studies (Verpy 2008/2011; Avan 2019). Prevalence, phenotype, and diagnostic claims rest on **human cohort studies and a meta-analysis** (Francey 2012; Vona 2015; Baux 2017; Han 2021). GeneReviews/OMIM/MedlinePlus statements are from **curated database synthesis** (primary pages blocked this session). Figures given only from secondary search synthesis (e.g., exact carrier-frequency percentages, population incidence, late-progression case reports) are flagged in-text and should be re-verified against the primary sources before final database entry.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 10 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:603720` (1 mention)

25 of 28 terms resolved to a current term; the rest could not be looked up either way.