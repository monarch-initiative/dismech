---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T01:57:40.771030'
end_time: '2026-12-26T02:01:32.103924'
duration_seconds: 231.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Cataract 14 Multiple Types
  mondo_id: MONDO:0011162
  category: Mendelian
  causal_genes: GJA3
  omim_id: OMIM:601885
  synonyms: CTRCT14; GJA3 early-onset non-syndromic cataract; early-onset non-syndromic
    cataract caused by mutation in GJA3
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
  num_turns: 1
  total_cost_usd: 1.3121347650000001
  session_id: f07690ed-1441-4e94-8887-24ecd3ec3111
  stop_reason: end_turn
  tool_calls: 134
  retrieval_calls: 134
  assistant_text_blocks: 13
citation_count: 42
reference_validation:
  total_references: 53
  verified: 53
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 30
  quotes_valid: 24
  quotes_unsupported: 6
  unsupported_quote_references:
  - PMC:PMC7288463
  - PMC:PMC12460658
  - PMC:PMC3625720
  - PMC:PMC6534014
  - PMC:PMC2810875
  - PMC:PMC6401332
  relevance_assessed: 53
  on_topic: 46
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 74
  verified: 71
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 64
  labels_matching: 58
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011162
    reported_labels:
    - label
    - cataract 14 multiple types
    ontology_label: cataract 14 multiple types
  labels_variant: 5
  not_configured: 2
  not_configured_terms:
  - ORPHA:91492
  - MGI:2136656
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Cataract 14 Multiple Types
- **MONDO ID:** MONDO:0011162 (if available)
- **Causal gene(s):** GJA3
- **OMIM:** OMIM:601885
- **Synonyms:** CTRCT14; GJA3 early-onset non-syndromic cataract; early-onset non-syndromic cataract caused by mutation in GJA3
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Cataract 14 Multiple Types** covering all of the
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

I'll start with the HP guess ID and a first batch of HP labels, then work through the other ontologies.

The guess HP:0000519 resolves to "Developmental cataract", with "Congenital cataract" as an exact synonym. Continuing with the remaining HP labels.

I've started two lookups that run alongside me: one checks ontology term IDs and the other pulls key PubMed abstracts. While they run, I'm searching for the remaining topics.

HP is mostly resolved. Three HP labels had no exact hit ("total cataract", "aphakic glaucoma", "embryonal nuclear cataract"), so I'll rerun those without `exact` alongside a "glaucoma" fallback, and start the GO batch.

GO is fully resolved. Moving on to CL and UBERON, including the guess IDs.

CL and UBERON are resolved except "anterior lens epithelium" (no exact hit), which I'll retry without `exact`. Next are CHEBI, NCIT, and MONDO.

Most NCIT and MONDO labels are resolved. Several need non-exact retries (NCIT cataract extraction, phacoemulsification, occlusion/patching, gene panel; CHEBI calcium; MONDO early-onset and congenital cataract). I'm also running the HGNC and NCBITaxon checks in this batch.

Nearly everything is resolved. Last, I'll run non-exact retries for two NCIT labels that still have no exact hit ("Amblyopia therapy" and "Multigene panel").

I'm waiting on the two background lookups (ontology IDs and PubMed abstracts) to finish before I write the report.

All requested labels were queried against OLS4. Most resolved to an exact label, but several came back with no exact hit, and the HP guess HP:0000519 is labelled differently than the caller expected.

**Guess-ID checks**
- HP:0000519 resolves to "Developmental cataract", not "congenital cataract". "Congenital cataract" is an exact synonym of that term.
- CL:0011004 = "lens fiber cell" (confirmed). CL:0002224 = "lens epithelial cell" (confirmed).
- UBERON:0000965 = "lens of camera-type eye" (confirmed).
- MONDO:0011162 = "cataract 14 multiple types" (its exact synonym is "GJA3 early-onset non-syndromic cataract").
- HGNC:4277 = "GJA3" (OLS CURIE is lowercase "hgnc:4277").

**Results** (exact match unless noted)

| Concept (as requested) | CURIE | Exact label |
|---|---|---|
| **HP** | | |
| congenital cataract (guess HP:0000519) | HP:0000519 | Developmental cataract |
| cataract | HP:0000518 | Cataract |
| zonular cataract | HP:0010920 | Zonular cataract |
| pulverulent cataract | HP:0010693 | Pulverulent cataract |
| nuclear cataract | HP:0100018 | Nuclear cataract |
| posterior polar cataract | HP:0001115 | Posterior polar cataract |
| cortical cataract | HP:0100019 | Cortical cataract |
| coralliform cataract | HP:0010921 | Coralliform cataract |
| total cataract | NOT FOUND | (no HP hit, exact or non-exact) |
| nystagmus | HP:0000639 | Nystagmus |
| strabismus | HP:0000486 | Strabismus |
| amblyopia | HP:0000646 | Amblyopia |
| reduced visual acuity | HP:0007663 | Reduced visual acuity |
| posterior subcapsular cataract | HP:0007787 | Posterior subcapsular cataract |
| anterior subcapsular cataract | HP:0010923 | Anterior subcapsular cataract |
| autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| high myopia | HP:0011003 | High myopia |
| microcornea | HP:0000482 | Microcornea |
| juvenile cataract | HP:0001118 | Juvenile cataract |
| incomplete penetrance | HP:0003829 | Typified by incomplete penetrance (exact synonym "Incomplete penetrance") |
| variable expressivity | HP:0003828 | Variable expressivity |
| aphakic glaucoma | NOT FOUND | (no HP hit, exact or non-exact) |
| glaucoma (fallback) | HP:0000501 | Glaucoma |
| punctate cataract | HP:0007648 | Punctate cataract |
| lamellar cataract | HP:0007971 | Lamellar cataract |
| embryonal nuclear cataract | NOT FOUND (exact) | Closest non-exact hit: HP:0010698 "Nuclear pulverulent cataract" (not a match, do not use without review) |
| sutural cataract | HP:0010695 | Sutural cataract |
| **GO** | | |
| gap junction | GO:0005921 | gap junction |
| gap junction channel activity | GO:0005243 | gap junction channel activity |
| connexin complex | GO:0005922 | connexin complex |
| lens development in camera-type eye | GO:0002088 | lens development in camera-type eye |
| lens fiber cell differentiation (requested as "lens fiber cell differentiation") | GO:0070306 | lens fiber cell differentiation |
| cell-cell signaling | GO:0007267 | cell-cell signaling |
| plasma membrane | GO:0005886 | plasma membrane |
| gap junction-mediated intercellular transport | GO:1990349 | gap junction-mediated intercellular transport |
| calcium ion transport | GO:0006816 | calcium ion transport |
| protein homooligomerization | GO:0051260 | protein homooligomerization |
| endoplasmic reticulum | GO:0005783 | endoplasmic reticulum |
| Golgi apparatus | GO:0005794 | Golgi apparatus |
| gap junction hemi-channel activity | GO:0055077 | gap junction hemi-channel activity |
| visual perception | GO:0007601 | visual perception |
| **CL** | | |
| lens fiber cell (guess CL:0011004) | CL:0011004 | lens fiber cell |
| lens epithelial cell (guess CL:0002224) | CL:0002224 | lens epithelial cell |
| secondary lens fiber | CL:0002225 | secondary lens fiber |
| primary lens fiber | CL:0002228 | primary lens fiber |
| **UBERON** | | |
| lens of camera-type eye (guess UBERON:0000965) | UBERON:0000965 | lens of camera-type eye |
| eye | UBERON:0000970 | eye |
| lens nucleus | UBERON:0000390 | lens nucleus |
| lens cortex | UBERON:0000389 | lens cortex |
| lens fiber | UBERON:0002444 | lens fiber |
| anterior lens epithelium | NOT FOUND (exact) | Closest non-exact hit: UBERON:0005614 "lens anterior epithelium" (not an exact match) |
| camera-type eye | UBERON:0000019 | camera-type eye |
| **CHEBI** | | |
| calcium(2+) | CHEBI:29108 | calcium(2+) (found only by non-exact search; exact search returned nothing) |
| glutathione | CHEBI:16856 | glutathione |
| **NCIT** | | |
| Cataract Extraction | NOT FOUND | (no hit, exact or non-exact) |
| Intraocular Lens Implantation | NOT FOUND | (no exact hit) |
| intraocular lens (fallback) | NCIT:C49999 | Intraocular Lens Implant Device (exact synonym "Intraocular Lens") |
| Phacoemulsification | NOT FOUND | (no hit, exact or non-exact) |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |
| Eyeglasses | NCIT:C87148 | Glasses (exact synonym "Eyeglasses") |
| Contact Lens | NCIT:C50031 | Contact Lens |
| Occlusion therapy (patching) | NOT FOUND | (non-exact search returned only unrelated terms, e.g. NCIT:C204726 "Vision Therapy Optometrist") |
| Amblyopia therapy | NOT FOUND | (no hit, exact or non-exact) |
| Whole Exome Sequencing | NCIT:C101295 | Whole Exome Sequencing |
| Gene panel / Multigene panel | NOT FOUND | (no exact hit; non-exact "Multigene panel" top hit NCIT:C210244 "Multiplex Gene Expression Panel Assay" is not a match) |
| Slit lamp examination | NCIT:C75583 | Slit-lamp Examination (exact synonym "Slit Lamp Examination") |
| **MONDO** | | |
| MONDO:0011162 (label) | MONDO:0011162 | cataract 14 multiple types |
| cataract (general) | MONDO:0005129 | cataract |
| early-onset cataract | NOT FOUND (exact) | Non-exact top hit MONDO:0014673 "cataract 44" is a specific subtype, not a match |
| congenital cataract | NOT FOUND (exact) | Non-exact top hit MONDO:0013116 is a syndrome, not a match |
| **HGNC** | | |
| GJA3 (expected HGNC:4277) | hgnc:4277 | GJA3 |
| GJA8 | hgnc:4281 | GJA8 |
| **NCBITaxon** | | |
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |
| Bos taurus | NCBITaxon:9913 | Bos taurus |
| Ovis aries | NCBITaxon:9940 | Ovis aries |

**Not found in OLS4 (do not use as-is):** HP "total cataract", HP "aphakic glaucoma", HP "embryonal nuclear cataract", UBERON "anterior lens epithelium" (closest UBERON:0005614), NCIT "Cataract Extraction", NCIT "Intraocular Lens Implantation", NCIT "Phacoemulsification", NCIT "Occlusion therapy", NCIT "Amblyopia therapy", NCIT "Gene panel"/"Multigene panel", MONDO "early-onset cataract", MONDO "congenital cataract".

**Notable mismatch:** the HP guess HP:0000519 is labelled "Developmental cataract", so the label "congenital cataract" should not be paired with it as its primary label.

All queries were made against https://www.ebi.ac.uk/ols4/api/search with the `q` and `ontology` parameters as specified, using `exact=true` where requested and falling back to non-exact for labels without an exact hit. Some lookups used a non-exact search as the fallback (noted above).

The ontology check is done. The PubMed abstract lookup is still running.

## Part 1: Eight requested PMIDs (efetch)

1. **PMID 10205266**: Mackay D, 1999, Am J Hum Genet. "Connexin46 mutations in autosomal dominant congenital cataract."
   - "identify underlying mutations in the gene for gap-junction protein alpha-3 (GJA3), or connexin 46 (Cx46)"
   - "Mutation analysis of GJA3 in two families with CZP3 detected distinct sequence changes"
   - Mutations are N63S (family B) and 1137insC, causing a frameshift at codon 380 (family E). Autosomal dominant.

2. **PMID 9413992**: Gong X, **1997** (Cell, Dec 12), not 1998 as in your request. "Disruption of alpha3 connexin gene leads to proteolysis and cataractogenesis in mice."
   - "mice homozygous for the disrupted alpha3 gene developed nuclear cataracts"
   - "the absence of alpha3 connexin had no obvious influence on the early stages of lens formation"

3. **PMID 17615540**: Guleria K, 2007, Mol Vis. "A novel 'pearl box' cataract associated with a mutation in the connexin 46 (GJA3) gene."
   - "resulted in substitution of highly conserved threonine at position 87 by methionine (T87M)"
   - "not in unaffected members of this family or in 100 unrelated control subjects"

4. **PMID 22876138**: Zhang L, 2012, Mol Vis. "A novel mutation in GJA3 associated with congenital Coppock-like cataract in a large Chinese family."
   - "resulted in the substitution of a highly conserved glycine by arginine (G143R)"
   - Cytoplasmic-loop domain variant; co-segregates in a five-generation family.

5. **PMID 23734083**: Ponnam SP, 2013, Mol Vis. "Mutational screening of Indian families with hereditary congenital cataract."
   - "in two separate families with autosomal dominant cataract" (Pro197Ser in GJA3/Cx46)
   - "mutations occur in approximately 10% (4/40 families) of families with congenital hereditary cataracts"

6. **PMID 28877251**: Yao Y, 2017, PLoS One. "Identification of a novel GJA3 mutation in a large Chinese family with congenital cataract using targeted exome sequencing."
   - "A novel heterozygous missense mutation c.443C>T (p. T148I) in GJA3 was identified."
   - "the mutation was deleterious to the structure and hemichannel function of Cx46"

7. **PMID 32384692**: Berry V, 2020, Genes (Basel). "Whole Exome Sequencing Reveals Novel and Recurrent Disease-Causing Variants in Lens Specific Gap Junctional Protein Encoding Genes Causing Congenital Cataract."
   - "a novel variant in GJA3 (c.771dupC, p.Ser258GlnfsTer68) causing a lamellar phenotype"
   - "Individual D had a novel variant in GJA3 (c.82G>T, p.Val28Leu) associated with congenital cataract."

8. **PMID 35008666**: Hassan AY, 2021 (Epub Dec 27, 2021), Int J Mol Sci. "Novel Homozygous Missense Variant in GJA3 Connexin Domain Causing Congenital Nuclear and Cortical Cataracts."
   - "Exome sequencing revealed a novel homozygous variant (c.563A > G; p.(Asn188Ser)) in GJA3"
   - "Our study represents the second case of recessive GJA3 allele, and the first report in African Americans."

## Part 2: Count for GJA3[tiab] AND cataract[tiab]

**Total count: 85.** The top hits include several of the PMIDs above.

## Part 3: Targeted esearches (counts and top hits)

**1) Cx46/Cx50 knock-in or Gja3 mouse lens. Count: 8.**
- **PMID 20844585**: Li L, 2010, PLoS One. "Connexin mediated cataract prevention in mice." This uses Cx46 knock-in alleles in Gja8 mice.
  - "Remarkably, homozygous knock-in α8(Kiα3/Kiα3) mice fully prevented nuclear cataracts"
- **PMID 21091421**: Jiang JX, 2010, Curr Mol Med (review). "Gap junctions or hemichannel-dependent and independent roles of connexins in cataractogenesis and lens development."
  - "Genetic deletion of either of these two genes leads to the development of cataracts"
- **PMID 35223995**: Shi Y, 2022, Front Mol Biosci (review). "Mutations of CX46/CX50 and Cataract Development."
  - "Disrupted expression of the two connexin proteins Cx46 and Cx50"
- **PMID 36880430**: Zhou Y, 2023, FASEB J. "Charged multivesicular body protein 4b forms complexes with gap junction proteins during lens fiber cell differentiation."
  - "In Cx46-knockout (Cx46-KO) lenses, CHMP4B-membrane distribution was similar to that of wild-type"
- **PMID 37048143**: Siddam AD, 2023, Cells. Celf1 conditional knockout lens transcriptomics. Gja3 appears only as one of many differentially expressed genes, so this is peripheral.
- Not found: Baldo 2001, Gerido 2003, Gao 2004. A targeted author search returned no matching articles for those names.

**2) Cx46 hemichannel, cataract, mutant. Count: 19.**
- **PMID 40175916**: Zhu Y, 2025, BMC Ophthalmol. "A novel GJA3 mutation causing autosomal dominant congenital perinuclear cataracts." Variant p.H224R.
  - "the H224R missense mutation of Cx46 may cause alterations in the activity of the hemichannel"
  - "exhibited a much higher Propidium Iodide (PI) loading speed than the wtCx46 cells"
- **PMID 35806258**: Fernández-Olivares A, 2022, Int J Mol Sci. "Extracellular Cysteines Are Critical to Form Functional Cx46 Hemichannels."
  - "hemichannels formed by the Cys mutants did not open either in response to membrane depolarization"
  - Replacement of extracellular Cys gave "permanently closed hemichannels."
- **PMID 34762867**: Tong JJ, 2021, Biophys J. "Molecular mechanisms underlying enhanced hemichannel function of a cataract-associated Cx50 mutant." This is a Cx50 mutant, tested with Cx46.
  - "T39R acts as a dominant gain-of-function mutation that produces leaky hemichannels"
- **PMID 33147690**: Hu Z, 2020, Int J Mol Sci (review). "Regulation of Connexin Gap Junctions and Hemichannels by Calcium and Calcium Binding Protein Calmodulin."
  - "Cx46 mutations are associated with impairment of channel function"
- **PMID 32244060**: Retamal MA, 2020, Biochim Biophys Acta Mol Cell Biol Lipids. "4-Hydroxynonenal induces Cx46 hemichannel inhibition through its carbonylation."
  - "This work demonstrates for the first time that Cx46 is post-translationally modified by a lipid peroxide"

**3) GJA3 cataract with cohort, panel, or exome. Count: 28.**
- **PMID 42586484**: Bansal H, 2026, Indian J Med Microbiol. Dual CMV and rubella IgM positivity in a child with familial cataract.
  - "Whole-exome sequencing identified an 11p13 duplication and GJA3 variants, confirming a hereditary etiology."
- **PMID 41669784**: Sharma A, 2026, Indian J Ophthalmol. "Whole-exome sequencing for identification of genetic changes in adult-onset posterior polar cataract."
  - "CRYBG3 and GJA3 variations were common among the PCR cases."
  - Variant listed as "GJA3- (c.895C>A; p.L299M)".
- **PMID 41608432**: Zhou C, 2026, Front Med (Lausanne). "Identification of co-segregating GJA3 and CRYBA1 missense variants in a Chinese family with congenital cataract: a possible digenic etiology."
  - "Two heterozygous missense variants were identified in known CC-associated genes: GJA3 c.776C > A (p.Ser259Tyr)"
- **PMID 40449652**: Guo D, 2025, Prog Retin Eye Res. "Genetic architecture of congenital cataracts: correlation of pathogenic variants with morphology and clinical outcomes."
  - "GJA3 variants were often associated with high myopia"
  - "The in-house genetic diagnostic yield was 63.3% (95/150)"
- **PMID 40229141**: Jones JL, 2025, Clin Genet. "Identification of Genetic Variants Causing Paediatric Cataract in Myanmar."
  - "Pathogenic or likely pathogenic variants were identified in 45% (9/20) of probands"
- **PMID 39994538**: Sun HS, 2025, BMC Ophthalmol. "Identification of mutations associated with congenital cataracts in nineteen Chinese families."
  - "Likely pathogenic variants were detected in 8 families, with a positivity rate of 42.1%."
- Not searched: Gillespie 2014, Ma 2016, Javadiyan 2017, and Patel 2017 were not in these top hits, and I did not run targeted searches for them.

**4) Connexin46 with calpain, or Cx46 with lens and microcirculation. Count: 8.** The query was translated as (connexin46 AND calpain) OR (Cx46 AND lens AND microcirculation).
- **PMID 38145302**: Wong RS, 2024, Am J Physiol Cell Physiol. "Human Cx50 Isoleucine177 prevents heterotypic docking and formation of functional gap junction channels with Cx43."
  - "its transparency is dependent on gap junction (GJ)-mediated microcirculation"
  - "human Cx46 can dock and form functional heterotypic GJs with Cx50 and Cx43"
- **PMID 34226295**: Gong XD, 2021, Aging (Albany NY). "Aging-dependent loss of GAP junction proteins Cx46 and Cx50 in the fiber cells of human and mouse lenses accounts for the diminished coupling conductance."
  - "over 90% of Cx46 and Cx50 are lost in the fiber cells of normal human lenses aged 50 and above"
  - "the aging-dependent loss of Cx46 and Cx50 promotes senile cataractogenesis"
- Calpain is not present in these abstracts, so the calpain arm did not add anything specific.

**5) GJA3 cataract with recessive. Count: 10.**
- **PMID 38178039**: Goyal S, 2024, BMC Genomics. "Novel and known variants in GJA3 and LIM2 in congenital cataract families from North India."
  - "a novel frameshift deletion (c.764delT;p.L255R46fs) in GJA3 was detected" (in an autosomal recessive family, CC-3005)
- **PMID 37367076**: Khidiyatova I, 2023, Curr Issues Mol Biol. "Study of The Molecular Nature of Congenital Cataracts in Patients from The Volga-Ural Region."
  - "a previously undescribed deletion, c.del1126_1139 (p.D376Qfs*69), was identified in the GJA3 gene in one family"
  - The recessive case in this paper was a GJA8 compound heterozygote, not GJA3.
- **PMID 39747279**: Hussain A, 2025, Sci Rep. "Genome sequencing reveals novel variants in a diverse population with congenital anterior segment anomalies."
  - "The observed inheritance patterns were predominantly dominant, with a few recessive cases"
  - Includes GJA3 c.176C>T. This is about anterior segment anomalies, not recessive GJA3 specifically.

**6) Congenital cataract surgery outcomes with IoLunder2 or IATS. Count: 52.** The term "IoLunder2" is not a recognised PubMed term, so the hits are IATS papers, not IOLunder2 papers.
- **PMID 42977246**: Jafry S, 2026, J AAPOS. "Keratometric variability after infant cataract surgery: 10-year outcomes from the Infant Aphakia Treatment Study."
  - "cataractous eyes demonstrated significantly greater keratometric variability than fellow eyes"
- **PMID 41962549**: Drews-Botsch C, 2026, J Cataract Refract Surg. "Incidence of secondary intraocular lens implantation in school-aged children left aphakic to age 4.5 years in the Infant Aphakia Treatment Study."
  - "22 (43%, 95% CI, 29%-58%) of the 51 participants left aphakic to age 4.5 years"
  - "Many children with unilateral congenital cataract who are initially left aphakic remain aphakic"
- **PMID 41419074**: Wong C, 2026, Am J Ophthalmol. "Predicting 10 Year Glaucoma Using Anterior Segment Biometry for Infants with Unilateral Congenital Cataract."
  - "ACD has a significant association with glaucoma following congenital cataract surgery."

## Read URLs
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10205266,9413992,17615540,22876138,23734083,28877251,32384692,35008666&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=GJA3[tiab]+AND+cataract[tiab]&retmax=300
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Gja3[tiab]+AND+mice[tiab]+AND+cataract&retmax=5
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Cx46+AND+hemichannel+AND+cataract+AND+mutant&retmax=5
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=GJA3+AND+cataract+AND+(cohort+OR+panel+OR+exome)&retmax=6
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=connexin46+AND+calpain+OR+Cx46+AND+lens+AND+microcirculation&retmax=3
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=GJA3+AND+cataract+AND+recessive&retmax=3
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=congenital+cataract+AND+surgery+AND+outcomes+AND+(IoLunder2+OR+"Infant+Aphakia+Treatment+Study")&retmax=3
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37048143,36880430,35223995,21091421,20844585,38145302,34226295&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40175916,35806258,34762867,33147690,32244060&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42586484,41669784,41608432,40449652,40229141,39994538&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39747279,38178039,37367076&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42977246,41962549,41419074&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=(Baldo[au]+OR+Gerido[au]+OR+Gao[au])+AND+(Gja3[tiab]+OR+Cx46[tiab]+OR+alpha3+connexin[tiab])&retmax=10

# Cataract 14, Multiple Types (CTRCT14; GJA3-related early-onset non-syndromic cataract): Research Report

**How I scoped this:** This report covers MONDO:0011162 (cataract 14 multiple types), OMIM #601885. The causal gene is **GJA3**, hgnc:4277, which encodes connexin 46 (Cx46), a gap-junction protein of the lens. Most sources describe it as autosomal dominant congenital or early-onset cataract; I treat the rare recessive GJA3 families as part of the same entity. Some evidence below is general to congenital cataract rather than specific to GJA3, and I label it that way where it appears.

**Sources and limits:** I collected sources through web search, NCBI E-utilities (efetch/esearch) via a fetch agent, and EBI OLS4 for ontology IDs. Direct quotes come from PubMed abstracts retrieved in this session. Where I give a PMID that came only from a secondary record and not from a PubMed page, I mark it "(PMID per secondary index; verify)". Where I could not retrieve something, the section says so.

---

## 1. Disease information

**Overview.**
- CTRCT14 is a non-syndromic cataract, usually congenital or early-onset, caused by heterozygous (rarely homozygous) pathogenic variants in GJA3 on 13q12.11.
- OMIM's table lists it as "13q12.11 Cataract 14, multiple types AD … 601885 GJA3 121015" ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/116200)).
- The Disease Ontology/MONDO definition is "A cataract that has_material_basis_in heterozygous mutation in the gene encoding gap junction protein alpha-3 (GJA3) on chromosome 13q12." MONDO also describes it as "any early-onset non-syndromic cataract in which the cause of the disease is a mutation in the GJA3 gene" ([NORD/MONDO page](https://rarediseases.org/mondo-disease/cataract-14-multiple-types)).
- MedGen notes that GJA3 variants cause several lens morphologies: zonular pulverulent, posterior polar, nuclear coralliform, embryonal nuclear and Coppock-like ([MedGen C1866078 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C1866078/index.html)).

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0011162 (cataract 14 multiple types) | Verified in OLS4; exact synonym "GJA3 early-onset non-syndromic cataract" |
| Parent concept | MONDO:0005129 (cataract) | Verified in OLS4 |
| OMIM (phenotype) | 601885 | Former title "Cataract, Zonular Pulverulent 3; CZP3" |
| OMIM (gene) | 121015 (GJA3) | |
| MedGen | C1866078 | |
| HGNC | hgnc:4277 (GJA3) | |
| Orphanet | Not confirmed for CTRCT14 itself | The parent group "Early-onset non-syndromic cataract" is ORPHA:91492 per [NIH GARD](https://rarediseases.info.nih.gov/assets/singles/16801.json). PhenoDis lists a different number (217052) ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/2211)). Check the Orphanet portal before using either. |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Q12.0 (congenital cataract) is the usual ICD-10 home, but I did not confirm it this session |

**Synonyms.** CTRCT14; CZP3; zonular pulverulent cataract 3; CAE3; GJA3 early-onset non-syndromic cataract ([MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C1866078/index.html)).

**Type of evidence.** The knowledge comes from disease-level resources (OMIM, MONDO, MedGen) plus pedigree reports and case series. No EHR-based cohort exists for this condition.

---

## 2. Etiology

**Causal factor.** Germline pathogenic variants in GJA3 (Cx46).
- The founding study was Mackay et al. 1999 (PMID 10205266). They refined the CZP3 locus on 13q and set out to "identify underlying mutations in the gene for gap-junction protein alpha-3 (GJA3), or connexin 46 (Cx46)".
- In that study, "Mutation analysis of GJA3 in two families with CZP3 detected distinct sequence changes". The two variants were N63S and 1137insC, which causes a frameshift at codon 380.
- GJA3 has been called "one of the most frequently mutated genes that underlie autosomal dominant cataract in humans" ([PMC3164684](https://pmc.ncbi.nlm.nih.gov/articles/PMC3164684)).

**Genetic risk factors.**
- Mostly heterozygous missense variants. The 2023 review cited below counted "fifty-six heterozygous variants and one homozygous variant" in GJA3 ([PMC7288463](https://pmc.ncbi.nlm.nih.gov/articles/PMC7288463)).
- In mice, the severity of Cx46-null cataract depends strongly on modifier loci in the genetic background (see §4).

**Environmental risk factors.**
- No environmental cause of CTRCT14 is established.
- One 2026 case had dual CMV and rubella IgM positivity alongside a hereditary cause: "Whole-exome sequencing identified an 11p13 duplication and GJA3 variants, confirming a hereditary etiology" (PMID 42586484). This shows that congenital infection is a differential diagnosis, not a cause.

**Protective factors.**
- No human protective variants have been reported.
- In mice, the C57BL/6 background strongly suppresses Cx46-null cataract (Gong et al. 1999, PMID 10079508 per secondary index; verify): "alpha 3 nulls on the C57B16 background had far milder cataracts with no detectable gamma crystallin cleavage."
- Also in mice, knocking Cx46 into the Gja8 locus prevents cataract: "homozygous knock-in α8(Kiα3/Kiα3) mice fully prevented nuclear cataracts" (Li 2010, PMID 20844585).

**Gene–environment interactions.** No human data. Separately from disease variants, Cx46 hemichannels are post-translationally modified by oxidative lipid products: "Cx46 is post-translationally modified by a lipid peroxide" (4-hydroxynonenal; Retamal 2020, PMID 32244060). This points to a possible oxidative-stress interaction, but it has not been studied in CTRCT14 patients.

---

## 3. Phenotypes

All HPO IDs below were verified in OLS4.

| Phenotype | HPO term | Onset | Severity / progression | Frequency / evidence |
|---|---|---|---|---|
| Congenital/developmental cataract (core) | HP:0000519 (Developmental cataract) — "congenital cataract" is an exact synonym; HP:0000518 (Cataract) | Congenital/infantile; occasionally juvenile | Variable, from visually insignificant to dense; often bilateral | Nearly all carriers (§9) |
| Zonular pulverulent opacity (the original CZP3 phenotype) | HP:0010920 (Zonular cataract); HP:0010693 (Pulverulent cataract) | Congenital | Usually stable or slowly progressive | Mackay 1999, PMID 10205266 |
| Nuclear cataract | HP:0100018 (Nuclear cataract) | Congenital | Variable | Hassan 2021, PMID 35008666 |
| Cortical cataract | HP:0100019 (Cortical cataract) | Congenital | — | PMID 35008666 |
| Coppock-like cataract (nuclear disc) | HP:0100018 (Nuclear cataract); no specific HPO term found | Congenital | — | G143R family (Zhang 2012, PMID 22876138) |
| Coralliform cataract | HP:0010921 (Coralliform cataract) | Congenital | — | MedGen; 1361insC family ([PMC3626289](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626289)) |
| Posterior polar cataract | HP:0001115 (Posterior polar cataract) | Congenital to adult | — | MedGen. Also reported in adult-onset posterior polar cataract, "CRYBG3 and GJA3 variations were common among the PCR cases" (PMID 41669784) |
| Lamellar cataract | HP:0007971 (Lamellar cataract) | Congenital | — | "a novel variant in GJA3 (c.771dupC, p.Ser258GlnfsTer68) causing a lamellar phenotype" (Berry 2020, PMID 32384692) |
| Punctate / "pearl box" cataract | HP:0007648 (Punctate cataract) | Congenital | — | T87M family (Guleria 2007, PMID 17615540) |
| Subcapsular opacities | HP:0007787 (Posterior subcapsular cataract); HP:0010923 (Anterior subcapsular cataract) | — | — | ClinVar submitter summary for p.Asn188Ser ([ClinVar](https://https.ncbi.nlm.nih.gov/clinvar/RCV001837018.2)) |
| High myopia | HP:0011003 (High myopia) | Childhood | — | "GJA3 variants were often associated with high myopia" (Guo 2025, PMID 40449652) |
| Nystagmus, strabismus, amblyopia, reduced acuity (secondary, from visual deprivation) | HP:0000639 (Nystagmus); HP:0000486 (Strabismus); HP:0000646 (Amblyopia); HP:0007663 (Reduced visual acuity) | Infancy | Depend on density and timing of surgery | Known consequences of congenital cataract in general; I retrieved no GJA3-specific frequencies |
| Post-surgical glaucoma (complication) | HP:0000501 (Glaucoma) | After infant surgery | Lifelong risk | Infant Aphakia Treatment Study (IATS), unilateral congenital cataract (§11) |

**Expressivity.** Expressivity is variable: HP:0003828 (Variable expressivity). The same residue can give different morphologies. For example, a North Indian study suggests "R130 may be a mutation hotspot, with different phenotypes across families of different ethnicities" ([PMC7288463](https://pmc.ncbi.nlm.nih.gov/articles/PMC7288463)).

**Quality of life.** I retrieved no disease-specific EQ-5D or SF-36 data. The impact comes mainly from childhood visual impairment, amblyopia, lifelong follow-up and repeated surgery.

---

## 4. Genetic and molecular information

**Gene.**
- GJA3 (hgnc:4277) encodes gap junction protein alpha-3, connexin 46, on 13q12.11.
- The protein has 4 transmembrane domains, 2 extracellular loops, a cytoplasmic loop, and N- and C-termini.
- It co-assembles with Cx50 (GJA8, hgnc:4281) into lens fiber gap junctions.
- Cryo-EM of native Cx46/50 channels reached 3.4–3.5 Å (PDB 6MHQ for Cx46). The authors reported that "'Hot spots' of genetic mutations linked to hereditary cataract formation map to the core structural–functional elements identified in Cx46/50" (Myers 2018, Nature 564:372; PMID 30542154 per secondary index; verify; [PMC6309215](https://pmc.ncbi.nlm.nih.gov/articles/PMC6309215)).

**Variant spectrum.**
- A 2023 Expert Review of Ophthalmology review collated "210 literature reported findings across 143 unique variants" in GJA3 and GJA8 ([doi:10.1080/17469899.2023.2160320](https://informahealthcare.com/doi/full/10.1080/17469899.2023.2160320)).
- It found that "nearly half the gap junction gene variants observed in cataract patients lack sufficient evidence of pathogenicity". It also found that pathogenic variants are enriched "in the N-terminal, first two transmembrane domains, and two extracellular loops."

Representative variants:

| Variant (as reported) | Type | Inheritance / phenotype | Source |
|---|---|---|---|
| p.N63S | Missense, first extracellular loop (E1) | AD; zonular pulverulent | PMID 10205266 |
| c.1137insC (now c.1137dup, p.Ser380Glnfs*88) | Frameshift, C-terminus | AD; zonular pulverulent | PMID 10205266; HGVS name per the 2023 review |
| p.T87M | Missense | AD; "pearl box" — the change "resulted in substitution of highly conserved threonine at position 87 by methionine (T87M)" | PMID 17615540 |
| p.G143R | Missense, cytoplasmic loop | AD; Coppock-like (5-generation family) | PMID 22876138 |
| p.T148I (c.443C>T) | Missense | AD; "the mutation was deleterious to the structure and hemichannel function of Cx46" | Yao 2017, PMID 28877251 |
| p.P197S | Missense | AD; Indian families | Ponnam 2013, PMID 23734083 |
| p.H224R | Missense | AD; perinuclear | Zhu 2025, PMID 40175916 |
| p.V28L (c.82G>T); c.771dupC | Missense; frameshift | Congenital; lamellar | PMID 32384692 |
| p.Ser259Tyr (c.776C>A) together with a CRYBA1 variant | Missense | Possible digenic | Zhou 2026, PMID 41608432 |
| p.Asn188Ser (c.563A>G), homozygous | Missense | **AR**; nuclear and cortical. "Our study represents the second case of recessive GJA3 allele, and the first report in African Americans." | Hassan 2021, PMID 35008666 |
| c.764delT (p.L255Rfs) | Frameshift | Reported in an AR family (CC-3005) | Goyal 2024, PMID 38178039 |
| c.1126_1139del (p.D376Qfs*69) | Frameshift | Russian (Volga-Ural) family | Khidiyatova 2023, PMID 37367076 |
| 1361insC (p.A397Gfs) | Frameshift, C-terminus | AD; coralliform | [PMC3626289](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626289) |

**Classification, frequency and origin.**
- ClinVar lists multiple GJA3 variants for this condition (e.g. [RCV001837018](https://https.ncbi.nlm.nih.gov/clinvar/RCV001837018.2)). I did not retrieve a systematic tally by ACMG class.
- Variants reported as causal are typically absent from controls; for T87M, it was "not in unaffected members of this family or in 100 unrelated control subjects" (PMID 17615540). I did not retrieve gnomAD frequencies this session.
- All reported variants are germline. No somatic role is known.

**Functional consequences.** Depending on the variant, these include loss of gap-junction function, dominant-negative inhibition of wild-type connexins, and gain of hemichannel function (§6).

**Modifier genes.**
- Mouse data (Gong 1999, PMID 10079508 per secondary index): "a genetic modifier exists that influences gamma crystallin stability."
- A 2025 study (PMC12460658) maps this to Periaxin (*Prx*): "expression of 129-PRX is significantly higher than B6-PRX in the lens". It also reports that "Calpain 3 is not a genetic modifier influencing cataract severity in Cx46KO lenses" ([PMC12460658](https://pmc.ncbi.nlm.nih.gov/articles/PMC12460658)).
- No human modifiers have been established.

**Epigenetics and chromosomal abnormalities.** No CTRCT14-specific data. I found no recurrent CNVs or structural variants for this entity.

---

## 5. Environmental information

- **Environmental factors, lifestyle, infectious agents:** none are causal for CTRCT14. Congenital rubella and CMV are differential diagnoses (PMID 42586484).
- **Ageing:** relevant only by analogy. Normal human lenses lose Cx46: "over 90% of Cx46 and Cx50 are lost in the fiber cells of normal human lenses aged 50 and above" (Gong 2021, PMID 34226295).

---

## 6. Mechanism and pathophysiology

### Causal chain

1. **A germline GJA3 variant** (missense in a transmembrane or extracellular-loop domain, or a C-terminal frameshift) **leads to** an abnormal Cx46 protein (PMID 10205266; review [doi:10.1080/17469899.2023.2160320](https://informahealthcare.com/doi/full/10.1080/17469899.2023.2160320)).
2. **The abnormal Cx46 results in** one or more of the following, depending on the variant:
   - **2a. Defective trafficking** to the plasma membrane. For T19M, the mutant was "largely localized within the cytoplasm, with drastically reduced formation of gap junction plaques" ([PMC3625720 / T19M study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3625720)).
   - **2b. Loss of gap-junction channel function, with dominant-negative effects on wild-type Cx46/Cx50.** G143R "decreased Cx46 gap junctional coupling in a dominant negative manner" ([PMC3760834](https://pmc.ncbi.nlm.nih.gov/articles/PMC3760834)). A review notes that "most (but not all) of the cataract-associated connexin mutants characterized to date do not form functional gap junction channels in exogenous expression systems" (Berthoud & Ngezahayo, [BMC Cell Biol](https://bmccellbiol.biomedcentral.com/counter/pdf/10.1186/s12860-016-0116-6.pdf)).
   - **2c. Gain of hemichannel function, or "leaky" hemichannels.** For G143R, "increased hemichannel activity" ([PMC3760834](https://pmc.ncbi.nlm.nih.gov/articles/PMC3760834)). H224R cells "exhibited a much higher Propidium Iodide (PI) loading speed than the wtCx46 cells" (PMID 40175916). For G143R, hemichannel activity is calmodulin-dependent (Hu 2020, PMID 33147690). These are in vitro findings.
3. **Reduced coupling between fibers leads to** failure of the lens microcirculation, the gap-junction-dependent outflow of ions and water from the avascular lens core. The lens's "transparency is dependent on gap junction (GJ)-mediated microcirculation" (Wong 2024, PMID 38145302).
4. **Microcirculation failure results in** higher intracellular hydrostatic pressure and accumulation of free Ca²⁺ in central fibers. In Cx46 knockouts, "the coupling conductance was zero, hence the efflux path was knocked out and calcium accumulated to ∼2 μM in central fibers" ([Mathias 2004, J Gen Physiol](https://rupress.org/jgp/article/124/4/289/34098/Connections-Between-Connexins-Calcium-and)). Hydrostatic pressure is also raised "in lenses from heterozygous Cx46 knockout mice and lenses from mice expressing Cx46 or Cx50 dominant mutants" ([PMC6534014](https://pmc.ncbi.nlm.nih.gov/articles/PMC6534014)). This is demonstrated in mice and inferred for human missense variants.
5. **Raised Ca²⁺ leads to** calpain activation and proteolysis of crystallins, especially γ-crystallin. Knockout mice "developed nuclear cataracts that were associated with the proteolysis of crystallins" (Gong 1997, PMID 9413992). A suppressor locus acts "upstream of calpain proteases" ([PMC2810875](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2810875/)). In a related Cx50 mutant model, Ca²⁺ "accumulated, precipitated, and formed cataracts" (PMC6534014).
   - **Branch: hemichannel gain-of-function (2c) results in** loss of ions and metabolites, Ca²⁺ influx and fiber-cell death ([PMC3760834](https://pmc.ncbi.nlm.nih.gov/articles/PMC3760834)). This is shown in cell lines; it is inferred in lens.
   - **Branch: in mice, membrane and F-actin aggregation,** which a gain-of-function Prx allele aggravates (PMC12460658).
6. **Protein aggregation and precipitation result in** light scattering in the inner (nuclear/perinuclear) fibers, where dependence on Cx46 is greatest. "Absence of alpha3 (Cx46) and alpha8 (Cx50) connexins leads to cataracts by affecting lens inner fiber cells" (PMID 16696970). This produces the zonular, pulverulent or nuclear opacity.
7. **The opacity leads to** visual deprivation in infancy. **This results in** amblyopia, nystagmus and strabismus, and **leads to** surgery, which carries its own risks (glaucoma, aphakia).

**Upstream vs downstream.** Steps 1–2 (protein defect) are upstream. Steps 3–4 (physiological failure) are in the middle. Steps 5–6 (proteolysis and aggregation) are the downstream tissue-level injury.

**Suggested terms**
- **GO:** GO:0005921 (gap junction); GO:0005922 (connexin complex); GO:0005243 (gap junction channel activity); GO:0055077 (gap junction hemi-channel activity); GO:1990349 (gap junction-mediated intercellular transport); GO:0007267 (cell-cell signaling); GO:0006816 (calcium ion transport); GO:0051260 (protein homooligomerization); GO:0002088 (lens development in camera-type eye); GO:0070306 (lens fiber cell differentiation); GO:0007601 (visual perception).
- **CL:** CL:0011004 (lens fiber cell); CL:0002225 (secondary lens fiber); CL:0002228 (primary lens fiber); CL:0002224 (lens epithelial cell).
- **CHEBI:** CHEBI:29108 (calcium(2+)); CHEBI:16856 (glutathione). Glutathione is listed only as a lens antioxidant relevant to microcirculation; its role in CTRCT14 has not been shown.

**Molecular profiling.**
- Lens transcriptomes of different mouse strains and of the Cx46 knockout exist ([PMC2810875](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2810875/)).
- CHMP4B forms complexes with Cx46 during fiber differentiation (PMID 36880430).
- No human omics, single-cell, spatial or CRISPR-screen data specific to CTRCT14 were retrieved.

**Immune and metabolic involvement.** No immune involvement is known. Metabolic changes are limited to the ion and Ca²⁺ homeostasis described above.

---

## 7. Anatomical structures affected

- **Organ:** UBERON:0000965 (lens of camera-type eye), within UBERON:0000970 (eye) / UBERON:0000019 (camera-type eye). The visual system is the only body system involved; the disease is non-syndromic.
- **Tissue sublocalization:** UBERON:0000390 (lens nucleus) and UBERON:0000389 (lens cortex), both depending on morphology; UBERON:0002444 (lens fiber).
- **Cells:** CL:0011004 (lens fiber cell), with the inner and mature secondary fibers most affected (PMID 16696970).
- **Subcellular:** GO:0005886 (plasma membrane) and GO:0005921 (gap junction) plaques. Mutants are retained in intracellular compartments, GO:0005783 (endoplasmic reticulum) and GO:0005794 (Golgi apparatus); this is inferred from cytoplasmic retention in vitro (T19M).
- **Secondary involvement:** after surgery, raised intraocular pressure and glaucoma involving the anterior segment and optic nerve (IATS, §11).
- **Laterality:** typically bilateral, as expected for a germline dominant lens disorder. I retrieved no quantitative data on laterality.

---

## 8. Temporal development

- **Onset:** congenital or infantile in most families. Some present in childhood, HP:0001118 (Juvenile cataract). Adult presentation is reported for posterior polar cataract (PMID 41669784).
- **Pattern:** insidious and non-acute.
- **Course:**
  - The opacity is often stationary.
  - Some morphologies progress slowly. In mice, the Cx46-null lens shows age-related worsening of nuclear cataract (PMC12460658: "severe age-related cataracts").
  - I found no formal staging system or human natural-history registry data.
  - The condition is lifelong. Spontaneous remission does not occur.
- **Critical period:** the visual developmental window in infancy. For dense bilateral congenital cataract, surgery and optical correction in early infancy prevent irreversible deprivation amblyopia. This principle is general to congenital cataract; I did not retrieve a specific timing guideline this session.

---

## 9. Inheritance and population

**Epidemiology.** No CTRCT14-specific prevalence is available. For congenital cataract overall:
- A meta-analysis gave a pooled prevalence of 4.24 per 10,000 (PMID 27334676).
- Reported ranges are 1–15 per 10,000 live births, higher in developing countries ([PMC5465711](https://pmc.ncbi.nlm.nih.gov/articles/PMC5465711)).
- An Australian cohort found 2.2 per 10,000 births (PMID 12084750).
- A secondary statement estimates that inherited cataract genes are about 50% crystallins and about 25% connexins (cited in a GJA3 paper; not primary-verified).
- GJA3/GJA8 together accounted for about 10% of families in one Indian series: "mutations occur in approximately 10% (4/40 families)" (PMID 23734083). That figure refers to connexin genes collectively.

**Inheritance.**
- Predominantly HP:0000006 (Autosomal dominant inheritance).
- Rarely HP:0000007 (Autosomal recessive inheritance): homozygous p.Asn188Ser (PMID 35008666) and an AR frameshift family (PMID 38178039).

**Penetrance and expressivity.** Dominant congenital cataract is generally described as having complete penetrance: "the majority of the inherited cataracts are autosomal dominant with complete penetrance" ([PMC6401332](https://pmc.ncbi.nlm.nih.gov/articles/PMC6401332)). Expressivity (morphology and density) varies within and between families.

**Other features.**
- Anticipation: none; there is no repeat mechanism.
- Germline mosaicism: no reports retrieved.
- Consanguinity: relevant to the recessive families.
- Founder effects: none established. R130 is a possible recurrent site.

**Populations.**
- Reported worldwide: British (Mackay 1999), Chinese (PMIDs 22876138, 28877251, 39994538), Indian (PMIDs 17615540, 23734083, 38178039), African American (PMID 35008666), Russian (PMID 37367076) and Myanmar (PMID 40229141).
- No sex bias is expected for an autosomal trait. I retrieved no data on sex ratio.

---

## 10. Diagnostics

**Clinical assessment.**
- Slit-lamp biomicroscopy, NCIT:C75583 (Slit-lamp Examination), is used to classify morphology (pulverulent, nuclear, lamellar, etc.).
- Other components: red reflex, visual acuity for age, IOP, and biometry. Some cohort data link morphology to genotype (Guo 2025, PMID 40449652).
- Laboratory testing (TORCH serology, galactosaemia screen, metabolic work-up) is used to exclude non-genetic and syndromic causes. This is general practice; the only directly relevant source retrieved is the TORCH confounder case, PMID 42586484.

**Genetic testing.**
- The preferred approach is a multigene congenital-cataract panel or exome, NCIT:C101295 (Whole Exome Sequencing), with GJA3 included in panels (e.g. [Genomics England PanelApp, GJA3](https://panelapp.genomicsengland.co.uk/panels/509/gene/GJA3/)).
- Reported diagnostic yields:
  - Gillespie 2014, Ophthalmology (PMID 25148791 per secondary index; verify): about 75% in 36 cases using NGS ([Manchester press release](https://www.manchester.ac.uk/discover/news/genetic-test-speeds-up-diagnosis-for-children-with-cataracts/)).
  - Guo 2025: "The in-house genetic diagnostic yield was 63.3% (95/150)" (PMID 40449652).
  - Myanmar: "Pathogenic or likely pathogenic variants were identified in 45% (9/20) of probands" (PMID 40229141).
  - Chinese families: "a positivity rate of 42.1%" (PMID 39994538).
- Targeted exome sequencing (PMID 28877251) and genome sequencing (PMID 39747279) have both identified GJA3 variants.
- Chromosomal microarray, karyotyping or FISH are useful only if syndromic features suggest a CNV. Mitochondrial DNA and repeat-expansion testing are not applicable.
- Variant interpretation is a known weak point: about half of reported gap-junction variants lack sufficient evidence (2023 review). Segregation analysis and functional data help.

**Omics diagnostics.** Not applicable clinically.

**Differential diagnosis.**
- Other non-syndromic cataract genes, particularly GJA8 (CTRCT1), crystallins, MIP and LIM2 (PMID 38178039).
- Syndromic or metabolic cataract, such as galactosaemia and Lowe syndrome.
- Congenital infections (rubella, CMV).
- Traumatic or steroid-induced cataract.

**Screening.**
- Newborn red-reflex examination.
- Cascade slit-lamp examination of relatives and targeted variant testing in families with a known variant.

---

## 11. Outcome and prognosis

- **Survival:** normal. The condition is non-syndromic and confined to the lens. I found no data suggesting excess mortality.
- **Morbidity:** visual impairment, amblyopia, nystagmus and strabismus, which depend on cataract density and timing of treatment.
- **Post-operative complications** (evidence from unilateral congenital cataract in IATS, not GJA3-specific; Freedman 2021, JAMA Ophthalmol; PMID 33331850):
  - The glaucoma risk was "9% at 1 year to 17% at 5 years and 22% at 10 years".
  - Glaucoma plus glaucoma suspect reached 40% at 10 years.
  - The risk was "not significantly different between the primary IOL and contact lens groups".
  - Glaucoma "was not associated with worse visual acuity outcomes at 10 years" ([PMC7747044](https://pmc.ncbi.nlm.nih.gov/articles/PMC7747044)).
  - Secondary IOL: "22 (43%…) of the 51 participants left aphakic to age 4.5 years" received one (PMID 41962549).
  - Anterior chamber depth "has a significant association with glaucoma following congenital cataract surgery" (PMID 41419074).
- **Prognostic factors:** density and location of the opacity, whether it is unilateral or bilateral, age at surgery, and adherence to amblyopia treatment. High myopia is associated with GJA3 variants (PMID 40449652).
- **Prognostic biomarkers:** none.
- **QoL instruments:** no CTRCT14-specific data.

---

## 12. Treatment

**Pharmacotherapy and pharmacogenomics.** There is no disease-modifying drug, and pharmacogenomics is not applicable.

**Surgery.**
- Lens extraction (lensectomy or aspiration, typically with posterior capsulotomy and anterior vitrectomy in infants) for visually significant opacity.
- Optical rehabilitation by primary or secondary IOL, NCIT:C49999 (Intraocular Lens Implant Device); NCIT:C50031 (Contact Lens); NCIT:C87148 (Glasses).
- Evidence on outcomes comes from IATS (above).
- In OLS4 I found no NCIT term for "cataract extraction", "phacoemulsification" or "occlusion therapy", so none are given.

**Rehabilitation.** Amblyopia treatment (occlusion/patching) and refractive correction; long-term IOP monitoring. The IATS lead investigator advised that any child who has had a cataract removed "needs to be seen by an eye care provider once a year at a minimum" ([NEI](https://www.nei.nih.gov/about/news-and-events/news/cataract-surgery-infancy-increases-glaucoma-risk)).

**Advanced therapeutics.**
- No gene, cell, RNA or targeted therapy is in clinical use or in trials for GJA3 that I could find.
- Preclinical rationale: replacing connexin function can rescue the lens in mice (Cx46 knock-in into Gja8, PMID 20844585).
- Hemichannel blockers or calmodulin modulation are a possible approach for gain-of-function variants (PMID 33147690); this is speculative.

**Experimental / trials.** No CTRCT14-specific NCT entries were found. IATS was NCT00212134 ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT00212134)).

**Personalized approach.** A molecular diagnosis confirms the cause is non-syndromic, which avoids unnecessary systemic work-up, and allows cascade testing (Gillespie 2014).

**Other relevant NCIT term:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary:** none for de novo cases. Reproductive options include prenatal diagnosis or PGT when a familial variant is known. This is standard practice; I retrieved no GJA3-specific guideline.
- **Secondary:** newborn red-reflex screening and early examination of infants with an affected parent, so that surgery and optical correction can happen within the visual critical period.
- **Tertiary:** amblyopia therapy, and lifelong glaucoma surveillance after surgery (IATS).
- **Counseling:** NCIT:C15240 (Genetic Counseling). Recurrence risk is 50% per pregnancy for AD, and 25% for AR families. Morphology and severity cannot be predicted from genotype because expressivity varies.
- **Not applicable:** vaccination, public-health measures and prophylaxis, apart from maternal rubella immunization, which reduces the infectious differential.

---

## 14. Other species and natural disease

- **Orthologs:**
  - Mouse *Gja3*; the knockout allele is Gja3^tm1Scr ([MGI:2136656](https://www.informatics.jax.org/allele/MGI:2136656)).
  - Zebrafish *cx48.5*, the Cx46 ortholog, which sits next to *cx30.3* on chromosome 9 ([ZFIN ZDB-PUB-040625-11](https://zfin.org/ZDB-PUB-040625-11)).
  - I did not retrieve NCBI Gene IDs for the orthologs.
- **Taxa:** NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus); NCBITaxon:7955 (Danio rerio).
- **Natural disease:** I found no OMIA entry or naturally occurring GJA3 cataract in domestic animals, and did not confirm one. Breed (VBO) data are not applicable.
- **Conservation:** the role of Cx46 in lens homeostasis is conserved from fish to mammals. Native Cx46/50 channel structures come from sheep lens (PDB 6MHQ).
- **Zoonotic potential:** none.

---

## 15. Model organisms

| Model | Type | Phenotype and how well it matches human disease | Source |
|---|---|---|---|
| *Gja3* knockout mouse (Gja3^tm1Scr) | Knockout, NCBITaxon:10090 | Homozygotes develop nuclear cataract with crystallin proteolysis; early lens development is normal ("the absence of alpha3 connexin had no obvious influence on the early stages of lens formation"). Heterozygotes are clear but show raised hydrostatic pressure. **Limitation:** humans have dominant missense variants, while the mouse phenotype needs homozygous loss. | Gong 1997, PMID 9413992; PMC6534014 |
| Strain-background variants (129 vs C57BL/6) | Modifier model | Severe cataract on 129, mild on B6; maps to *Prx* | PMID 10079508 (per secondary index); PMC12460658 |
| Cx46/Cx50 double knockout | Knockout | Cataract affecting inner fiber cells | PMID 16696970 |
| α8(Kiα3) knock-in (Cx46 replacing Cx50) | Knock-in | Prevents nuclear cataract, showing connexin isoforms can partly substitute for each other | PMID 20844585 |
| "Incongruous mixing" model of wild-type lens connexins | Knock-in | Dominant cataract caused by mixing wild-type lens connexins | PMID 12782682 |
| Zebrafish cx48.5 morphants | Morpholino knockdown, NCBITaxon:7955 | "Cx48.5 has an essential role in the maintenance of lens homeostasis"; also small eyes and cardiovascular defects. **Limitation:** morpholino only; I found no stable mutant. | Cheng 2004, J Biol Chem ([ZFIN](https://zfin.org/ZDB-PUB-040625-11)) |
| Cell systems (HeLa, N2a, *Xenopus* oocytes) | In vitro | Trafficking, coupling (dye transfer, dual patch clamp) and hemichannel assays for patient variants (G143R, T19M, H224R, T148I, cysteine mutants) | PMC3760834; PMID 40175916; PMID 28877251; PMID 35806258 |

**Resources:** MGI, ZFIN and PDB (6MHQ/6MHY).

**What the models leave out:** no mouse knock-in of a human dominant GJA3 missense variant was retrieved this session, and human iPSC-derived lentoid or organoid models of GJA3 were not found.

---

## Key evidence summary (PMIDs from PubMed records retrieved this session)
10205266; 9413992; 17615540; 22876138; 23734083; 28877251; 32384692; 35008666; 38178039; 37367076; 40175916; 35806258; 33147690; 32244060; 20844585; 36880430; 34226295; 38145302; 40449652; 40229141; 39994538; 41669784; 41608432; 42586484; 41962549; 41419074; 35223995 (review).

**PMIDs to verify (seen only in secondary indexes):** 10079508; 25148791; 30542154; 16696970; 12782682; 33331850; 27334676; 12084750.

**Gaps:** I could not retrieve ICD-10/ICD-11/MeSH codes, the Orphanet ID for CTRCT14 itself, gnomAD allele frequencies, ClinVar ACMG-class tallies, CTRCT14-specific prevalence, quality-of-life data, or GJA3-specific frequencies for the secondary phenotypes (nystagmus, strabismus, amblyopia).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 53 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 30 |
| Quoted claims found in source | 24 |
| Quoted claims **not** found in source | 6 |
| References weighed for topical relevance | 53 |
| On topic | 46 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

5 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC7288463` *(abstract only)*: "R130 may be a mutation hotspot, with different phenotypes across families of different ethnicities"
  - closest text in source: "We identified four different heterozygous variants, three in the large families and one in the isolated case"
- `PMC:PMC12460658` *(abstract only)*: "Calpain 3 is not a genetic modifier influencing cataract severity in Cx46KO lenses"
  - closest text in source: "Genetic predisposition affects cataract severity and progression, but no specific genetic modifier has been identified to date"
- `PMC:PMC3625720` *(abstract only)*: "largely localized within the cytoplasm, with drastically reduced formation of gap junction plaques"
  - closest text in source: "Many of the mutants reduce or modify intercellular communication due to channel alterations (including loss of function or altered gating) or due to impaired cellular trafficking which reduces the number of gap junction channels within the plasma membrane"
- `PMC:PMC6534014`: "in lenses from heterozygous Cx46 knockout mice and lenses from mice expressing Cx46 or Cx50 dominant mutants"
  - closest text in source: "It is also zero in Cx46fs380 lenses, heterozygous AQP0-null lenses, heterozygous Cx46-null lenses, glutathione peroxidase 1-null lenses, and Cx46KI lenses (in which Cx50 is replaced by Cx46), but it is positive in lenses from mice with deletion of PTEN.10,22–24 Our studies show that gap junctional coupling is more severely decreased in Cx50D47A lenses than in Cx50-null lenses.30 As shown in Table 1, both GDF and GMF were lower in heterozygous and homozygous Cx50D47A lenses (as compared to wild-type values) than in Cx50+/− or Cx50−/− lenses"
- `PMC:PMC2810875` *(abstract only)*: "upstream of calpain proteases"
  - Text part not found as substring: 'upstream of calpain proteases' (note: only abstract available for PMID:20104256, full text may contain this excerpt)
- `PMC:PMC6401332` *(abstract only)*: "the majority of the inherited cataracts are autosomal dominant with complete penetrance"
  - closest text in source: "For some genes, dominant and recessive alleles represent distinct types of mutations, but for many, especially missense variants, there are no clear patterns to distinguish between dominant and recessive alleles"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 74 |
| Resolved | 71 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 64 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011162` (5 mentions) - the report calls it "label", "cataract 14 multiple types"; MONDO calls it **cataract 14 multiple types**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003829` (1 mention) - the report calls it "incomplete penetrance"; HP calls it **Typified by incomplete penetrance**, and lists "Incomplete penetrance" among its other names
- `HP:0000501` (2 mentions) - the report calls it "glaucoma (fallback)", "Glaucoma"; HP calls it **Glaucoma**
- `GO:0070306` (2 mentions) - the report calls it "lens fiber cell differentiation (requested as "lens fiber cell differentiation")", "lens fiber cell differentiation"; GO calls it **lens fiber cell differentiation**
- `NCIT:C49999` (2 mentions) - the report calls it "intraocular lens (fallback)", "Intraocular Lens Implant Device"; NCIT calls it **Intraocular Lens Implant Device**, and lists "Intraocular Lens" among its other names
- `MONDO:0005129` (2 mentions) - the report calls it "cataract (general)", "cataract"; MONDO calls it **cataract**, and lists "cataract (disease)" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011162` - called "label", "cataract 14 multiple types"
- `HP:0100018` - called "nuclear cataract", "Nuclear cataract"
- `HP:0001115` - called "posterior polar cataract", "Posterior polar cataract"
- `HP:0100019` - called "cortical cataract", "Cortical cataract"
- `HP:0010921` - called "coralliform cataract", "Coralliform cataract"
- `HP:0000006` - called "autosomal dominant inheritance", "Autosomal dominant inheritance"
- `HP:0000007` - called "autosomal recessive inheritance", "Autosomal recessive inheritance"
- `HP:0011003` - called "high myopia", "High myopia"
- `HP:0001118` - called "juvenile cataract", "Juvenile cataract"
- `HP:0003828` - called "variable expressivity", "Variable expressivity"
- `HP:0000501` - called "glaucoma (fallback)", "Glaucoma"
- `HP:0007648` - called "punctate cataract", "Punctate cataract"
- `HP:0007971` - called "lamellar cataract", "Lamellar cataract"
- `GO:0070306` - called "lens fiber cell differentiation (requested as "lens fiber cell differentiation")", "lens fiber cell differentiation"
- `NCIT:C49999` - called "intraocular lens (fallback)", "Intraocular Lens Implant Device"
- `NCIT:C87148` - called "Eyeglasses", "Glasses"
- `NCIT:C75583` - called "Slit lamp examination", "Slit-lamp Examination"
- `MONDO:0005129` - called "cataract (general)", "cataract"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:91492` (1 mention)
- `MGI:2136656` (3 mentions)