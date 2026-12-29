---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:17:35.265487'
end_time: '2026-12-18T20:22:07.599766'
duration_seconds: 272.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Arthrogryposis, Perthes Disease, and Upward Gaze Palsy
  mondo_id: MONDO:0013660
  category: Mendelian
  causal_genes: NEK9
  omim_id: OMIM:614262
  synonyms: APUG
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
  web_search_requests: 2
  num_turns: 12
  total_cost_usd: 0.9075635350000001
  session_id: 43e07510-7dbd-4538-86a8-3fd8808d2241
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 99
  retrieval_calls: 95
  assistant_text_blocks: 3
citation_count: 11
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:21271645
  relevance_assessed: 17
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 50
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 39
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0000007
    reported_labels:
    - Autosomal recessive inheritance
    - PMID 21271645; Arizona
    ontology_label: Autosomal recessive inheritance
  - term_id: CL:0000057
    reported_labels:
    - fibroblast, the patient cell model
    ontology_label: fibroblast
  - term_id: NCBITaxon:10090
    reported_labels:
    - PMIDs 34078910, 23159858
    ontology_label: Mus musculus
  not_configured: 1
  not_configured_terms:
  - MGI:1918992
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Arthrogryposis, Perthes Disease, and Upward Gaze Palsy
- **MONDO ID:** MONDO:0013660 (if available)
- **Causal gene(s):** NEK9
- **OMIM:** OMIM:614262
- **Synonyms:** APUG
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Arthrogryposis, Perthes Disease, and Upward Gaze Palsy** covering all of the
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

I'm now gathering primary sources on APUG and NEK9 through web search.

The coordinator's requests are covered below. Two of them failed: the MGI record is for a different gene, and the Orphanet page did not load.

**Fragments from PMIDs already read (each 125 characters or fewer)**

- **21271645:** "the unusual combination of arthrogryposis, upward gaze palsy, and Perthes disease in two sisters and their cousin"
  "Lack of previous reports suggests this represents a novel syndromic form of arthrogryposis."
- **26633546** (the abstract does not mention APUG or upward gaze palsy): "10 of these genes are published here for the first time as novel candidates (CDK9, NEK9, ZNF668"
- **26908619:** "a novel homozygous stop-gain mutation in NEK9 (c.1489C>T; p.Arg497*)"
  "NEK9 encodes a never in mitosis gene A-related kinase involved in regulating spindle organization"
- **36712877:** "Patient 1 carried compound heterozygous variations of c.717C > A (p. C239*741)"
  "This is the first report about NEK9-related arthrogryposis in neonatal patients."
- **27153399:** "WES identified somatic NEK9 mutations, each affecting highly conserved residues within its kinase or RCC1 domains"
  "All mutations are gain of function, resulting in increased phosphorylation at Thr210"

**Newly retrieved records (Europe PMC, resultType=core)**

- **34078910** (Yamamoto Y et al., Nat Commun 2021;12:3292; 2021). Title: "NEK9 regulates primary cilia formation by acting as a selective autophagy adaptor for MYH9/myosin IIA."
  - Summary: NEK9 binds GABARAPs through an LC3-interacting region (LIR). Mutating that LIR impairs cilia formation in vivo in mouse kidneys and in cultured cells. NEK9 works by controlling MYH9 (myosin IIA) degradation.
  - Model: mice (an LIR-mutant model, per the abstract) plus cultured cells. The abstract does not name the cell line; the MeSH terms list fibroblasts and cell lines.
  - Fragment: "Mutation in the LIR of NEK9 in mice also impairs in vivo cilia formation in the kidneys."
- **21642957** (Bertran MT et al., EMBO J 2011;30:2634-2647; 2011). Title: "Nek9 is a Plk1-activated kinase that controls early centrosome separation through Nek6/7 and Eg5."
  - Summary: Plk1 directly activates Nek9 through a two-step CDK1 and Plk1 phosphorylation mechanism. Plk1 then controls prophase centrosome separation through Nek9, which phosphorylates Eg5 at Ser1033.
  - Model: human cultured cells. The abstract does not name the cell line; the MeSH terms list HeLa cells.
  - Fragments: "we identify Plk1 as Nek9 direct activator and propose a two-step activation mechanism"; "Plk1 controls prophase centrosome separation through the activation of Nek9"
- **42504201** (Zhao Y et al., Front Genet 2026;17:1883963; 2026). Title: "NIMA-related kinase family at the nexus of skeletal development and congenital arthrogryposis: coordinated regulation of cell cycle and ciliary dynamics."
  - Summary: A review of NEK family kinases, mainly NEK1 and NEK9, in skeletal and joint development. Loss of function disrupts both cell-cycle progression and primary cilia, which affects chondrocyte proliferation and causes joint contractures.
  - Fragments: "NEK9 mutations underlie lethal congenital contracture syndrome"; "NEK-associated skeletal disorders arise from a combination of cell cycle defects and ciliary abnormalities"
- **25217585** (Smith SC et al., Nucleic Acids Res 2014;42:11517-11527; 2014). Title: "A gemcitabine sensitivity screen identifies a role for NEK9 in the replication stress response."
  - Summary: An RNAi synthetic-lethal screen in human triple-negative breast cancer cells identified NEK9 as part of the replication stress response. NEK9 depletion causes replication-stress hypersensitivity and DNA damage. NEK9 complexes with CHK1 and promotes its activity.
  - Model: human triple-negative breast cancer cells, as stated in the abstract.
  - Fragments: "NEK9 is a critical component of the RSR that promotes CHK1 activity"; "NEK9 complexes with CHK1"
- **26522158** (Haq T et al., Nat Commun 2015;6:8771; 2015). Title: "Mechanistic basis of Nek7 activation through Nek9 binding and induced dimerization."
  - Summary: A crystal structure of Nek7 bound to a Nek9 C-terminal fragment (residues 810-828) shows how Nek9 activates Nek7. The authors propose that Nek9 promotes back-to-back dimerization of Nek7, which releases its autoinhibitory tyrosine.
  - Model: structural and biochemical work, with HeLa cells in the MeSH terms; the abstract itself names no cell model.
  - Fragment: "A crystal structure of Nek7(Y97F) bound to Nek9(810-828) reveals a binding site on the C-lobe"

**Searches**

- **NEK9 AND (Arg681His OR p.R681H OR APUG):** one hit, 36712877. The lite result carries no abstract, so I cannot confirm which term matched. The abstract of 36712877 does not contain R681H, and no record in these results contains "Arg681His".
- **Nek9 AND (mouse OR zebrafish OR knockout):** 542 hits. Most are unrelated, because "mouse" and "knockout" match broadly. Relevant ones from the first 25:
  - 34078910 (mouse LIR model, above)
  - 36266340, Müller M et al., Nat Commun 2022, "NIMA-related kinase 9 regulates the phosphorylation of the essential myosin light chain in the heart." The title suggests a heart study, but I did not read the abstract, so I cannot confirm the organism.
  - No zebrafish-specific record appeared on this page.

**MGI**

- The MGI link you gave, MGI:1918992, is **Ulk3** (unc-51-like kinase 3), not Nek9. I did not fetch another ID for Nek9.
- The MGI search for "Nek9" returned the site homepage with no gene results. I could not get the Nek9 MGI ID or its alleles from it. Retrying would likely return the same page.

**Orphanet**

- The Orphanet search returned a bot-verification page ("Vérification de la connexion..."), not results. This is a permanent block for that URL, so I did not retry it or the Orphadata API. I could not find an ORPHA number for APUG. I have not supplied one from memory.

**Sources read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{34078910,21642957,42504201,25217585,26522158}%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=NEK9%20AND%20(Arg681His%20OR%20p.R681H%20OR%20APUG)&format=json&resultType=lite&pageSize=25
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=Nek9%20AND%20(mouse%20OR%20zebrafish%20OR%20knockout)&format=json&resultType=lite&pageSize=25
- https://www.informatics.jax.org/marker/MGI:1918992 (Ulk3)
- https://www.informatics.jax.org/searchtool/Search.do?query=Nek9 (no results rendered)
- https://www.orpha.net/en/disease/search?search=arthrogryposis%20perthes (verification page)

**Scope:** This report covers **arthrogryposis, Perthes disease, and upward gaze palsy (APUG)**, MONDO:0013660, OMIM #614262. Its causal gene is **NEK9** (NIMA-related kinase 9, HGNC:18591, 14q24.3).

**Evidence base and method:** APUG is an ultra-rare disorder known from one well-described Saudi family and a few later genotyped cases. Most sections below therefore state that no data exist. PubMed and Orphanet pages blocked automated access, so abstracts were retrieved through the Europe PMC REST API. Under the retrieval tool's limits, verbatim quotes are short (≤125 characters). Ontology IDs were checked in EBI OLS4 and HGNC REST.

---

## 1. Disease information

**Overview:** APUG is an autosomal recessive syndromic arthrogryposis. It combines three things:
- congenital or early-childhood multiple joint contractures;
- avascular necrosis of the capital femoral epiphysis (Perthes-type);
- supranuclear-type upgaze palsy.

The original report described "the unusual combination of arthrogryposis, upward gaze palsy, and Perthes disease in two sisters and their cousin". It concluded: "Lack of previous reports suggests this represents a novel syndromic form of arthrogryposis." (Alkuraya FS, *Am J Med Genet A* 2011;155A:297-300, **PMID 21271645**.)

**Identifiers**
| Resource | ID |
|---|---|
| MONDO | MONDO:0013660 (arthrogryposis, Perthes disease, and upward gaze palsy) |
| OMIM | 614262; gene entry 609798 (NEK9) |
| MedGen / UMLS | 481939 / C3280309 ([MedGen](https://ncbi.nlm.nih.gov/medgen/481939)) |
| NCBI Gene | 91754 (NEK9) |
| HGNC | HGNC:18591 (NEK9; "NIMA related kinase 9") |
| Orphanet | Not retrieved (orpha.net blocked automated access) |
| ICD-10/ICD-11, MeSH | No disease-specific code found. ICD-10 Q74.3 (arthrogryposis multiplex congenita) is the usual umbrella code, but this was not verified in this session. |

**Synonyms:** APUG; "Arthrogryposis, Perthes disease, and upward gaze palsy" ([MedGen](https://ncbi.nlm.nih.gov/medgen/481939); [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/arthrogryposis-perthes-disease-and-upward-gaze-palsy)).

**Data source type:** All knowledge comes from aggregated, disease-level case reports of individual patients: one family plus a few exome-identified cases. There are no EHR or registry data.

**Related NEK9 disorders (do not conflate)**
- MONDO:0014870 (NEK9-related lethal skeletal dysplasia), which is lethal congenital contracture syndrome 10 (LCCS10), OMIM 617022. This is the severe, prenatal-lethal end of biallelic NEK9 loss of function (PMID 26908619).
- MONDO:0014873 (nevus comedonicus syndrome), OMIM 617025. This is caused by *somatic, gain-of-function* NEK9 variants (PMID 27153399).

Genomics England PanelApp notes it is unclear whether APUG "represents a distinct association or is part of a spectrum which includes the more severe phenotype described in the Irish traveller families" ([PanelApp NEK9](https://panelapp.genomicsengland.co.uk/panels/258/gene/NEK9)).

## 2. Etiology

- **Causal factor:** Biallelic germline pathogenic variants in NEK9. The original family's variant was identified by autozygome and exome analysis in Shaheen et al., *Genet Med* 2016;18:686-695 (**PMID 26633546**). Its abstract lists NEK9 among novel genes: "10 of these genes are published here for the first time as novel candidates (CDK9, NEK9, ZNF668…". Liu et al. 2022 (Table 2) records the variant as homozygous **NM_033116.4:c.2042G>A, p.(Arg681His)** (PMID 36712877).
- **Genetic risk factors:** Parental consanguinity. The index family was an extended consanguineous Saudi kindred (PMID 21271645).
- **Environmental risk factors:** None known.
- **Protective factors:** None known, genetic or environmental.
- **Gene-environment interactions:** None described.

## 3. Phenotypes

These come from the HPO annotations in [MedGen](https://ncbi.nlm.nih.gov/medgen/481939) and the [Arizona ocular database](https://disorders.eyes.arizona.edu/disorders/arthrogryposis-perthes-disease-and-upward-gaze-palsy). Frequencies are qualitative because the index family had only 3 to 4 affected individuals.

| Phenotype | HPO | Onset / course | Frequency / notes |
|---|---|---|---|
| Multiple joint contractures | HP:0002804 (Arthrogryposis multiplex congenita) | Congenital or early childhood; non-progressive | All affected |
| Perthes-type hip necrosis | HP:0005743 (Avascular necrosis of the capital femoral epiphysis) | Childhood; bilateral in at least one patient (Liu 2022, Table 1) | Most affected; causes hip pain and gait impairment |
| Upgaze palsy | HP:0025331 (Upgaze palsy) | Childhood; apparently stable | All affected. "Upward gaze is restricted and attempts to do so are associated with exotropia" (Arizona) |
| Exotropia on attempted upgaze | HP:0000577 (Exotropia) | — | Reported |
| Camptodactyly | HP:0012385 (Camptodactyly) | Congenital | Reported; affects hand function |
| Overriding toes | HP:0001845 (Overlapping toe) | Congenital | Reported in the cousin |
| ASD / VSD | HP:0001631 (Atrial septal defect); HP:0001629 (Ventricular septal defect) | Congenital | Occasional; also seen in neonatal NEK9 cases (PMID 36712877) |
| Pulmonic stenosis | HP:0001642 (Pulmonic stenosis) | Congenital | Occasional |
| Pyloric stenosis | HP:0002021 (Pyloric stenosis) | Infancy | Occasional; also in neonatal NEK9 patient 1 (PMID 36712877) |
| Asthma | HP:0002099 (Asthma) | Childhood | Reported in several sibs (Liu 2022, Table 1) |
| Atopic dermatitis | HP:0001047 (Atopic dermatitis) | — | Reported |
| Full cheeks | HP:0000293 (Full cheeks) | — | Reported |
| Short stature | HP:0004322 (Short stature) | — | Possible: one patient was 146 cm at 15 years (Liu 2022, Table 1) |

- **Cognition:** Normal or near-normal. Liu 2022 Table 1 records normal cognition at 12 years in one sib and IQ 85 in another.
- **Quality of life:** No formal measures exist. The main burdens are expected to be mobility and hand function (contractures, hip necrosis) and visual-ocular-motor limitation. This is inferred, not measured.
- **Inheritance term:** HP:0000007 (Autosomal recessive inheritance). Onset term: HP:0003577 (Congenital onset).

## 4. Genetic and molecular information

**Gene:** NEK9 (HGNC:18591), a serine/threonine kinase with an N-terminal kinase domain, an RCC1-like domain, and a C-terminal region that binds NEK6/NEK7.

**Reported biallelic NEK9 variants**

From Liu et al. 2022, Table 2 (PMID 36712877):

| Phenotype | Variant(s) (NM_033116) | Type | Source |
|---|---|---|---|
| APUG | c.2042G>A p.(Arg681His), homozygous | Missense | PMID 26633546 |
| APUG (as assigned in Liu Table 2) | c.1871A>G p.(Asn624Ser) / c.329_331delACA p.(Asn110del) | Missense / in-frame deletion | PMID 32333414 (prenatal rapid exome cohort; its abstract does not name NEK9) |
| Neonatal arthrogryposis, classed as APUG | c.717C>A (p.Cys239\*) / c.2824delA p.(Met942Cfs\*21) | Nonsense / frameshift | PMID 36712877 |
| Neonatal arthrogryposis, classed as APUG | c.61G>T (p.Glu21\*) / c.2824delA p.(Met942Cfs\*21) | Nonsense / frameshift | PMID 36712877 |
| LCCS10 | c.1489C>T p.(Arg497\*), homozygous | Nonsense | PMID 26908619 |
| LCCS10 | c.1498delG p.(Glu500fs), homozygous | Frameshift | PMID 29096039 |

- **Abstract quote (Liu 2022):** "This is the first report about NEK9-related arthrogryposis in neonatal patients." The abstract writes the stop-gains as "p. C239\*741" and "p. E21\*959"; that nonstandard notation is normalized in the table above.
- **ACMG classification:** ClinVar entries were not retrievable in this session. Liu et al. label their variants pathogenic, and the Liu table marks p.Arg497\* as pathogenic.
- **Allele frequency:** The novel Liu variants were reported as absent from gnomAD (PMID 36712877). gnomAD frequencies for p.Arg681His were not retrieved.
- **Origin:** Germline in APUG and LCCS10. Somatic gain-of-function variants cause nevus comedonicus: "All mutations are gain of function, resulting in increased phosphorylation at Thr210" (PMID 27153399).
- **Functional consequence:** Loss of function. Truncating variants abolish full-length NEK9 (PMID 26908619).
  - **Proposed genotype-phenotype pattern (inference, not proven):** homozygous truncation gives lethal LCCS10; hypomorphic missense or compound-heterozygous states give milder, survivable APUG and neonatal arthrogryposis. Liu et al. state that "different types of mutations in NEK9 lead to different phenotypes".
- **Modifier genes:** None known.
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** None reported.

## 5. Environmental information

No environmental, lifestyle, or infectious contributors are known. Not applicable for this monogenic disorder.

## 6. Mechanism and pathophysiology

**Causal chain** (steps marked [inferred] are not directly shown in APUG patients):

1. Biallelic NEK9 loss-of-function or hypomorphic variants (germline) **lead to** reduced or absent NEK9 kinase function. Shown for truncating alleles in LCCS10 fibroblasts (PMID 26908619). [Inferred] for the APUG missense p.Arg681His.
2. Loss of NEK9 **results in** two parallel defects:
   - **2a. Mitotic and cell-cycle defects.** Normally Plk1 activates NEK9, which activates NEK6/7 and phosphorylates Eg5 to drive prophase centrosome separation. Bertran 2011: "Plk1 controls prophase centrosome separation through the activation of Nek9" (PMID 21642957). Haq 2015 showed that NEK9 binding activates NEK7 through dimerization (PMID 26522158). Loss of NEK9 **leads to** delayed cell-cycle progression and reduced proliferation, shown in patient fibroblasts (PMID 26908619).
   - **2b. Ciliary defects.** NEK9 acts as an LC3/GABARAP-interacting selective autophagy adaptor that degrades MYH9 (myosin IIA) to allow ciliogenesis. "Mutation in the LIR of NEK9 in mice also impairs in vivo cilia formation in the kidneys" (Yamamoto 2021, PMID 34078910). Loss **leads to** fewer and shorter primary cilia, shown in LCCS10 fibroblasts (PMID 26908619).
   - **2c. Other roles (relevance to disease unproven).** NEK9 supports the replication stress response with CHK1: "NEK9 is a critical component of the RSR that promotes CHK1 activity" (PMID 25217585).
3. [Inferred] Impaired chondrocyte proliferation and cilia-dependent signaling (such as Hedgehog) in the growth plate and joint **result in** abnormal skeletal and joint development. A 2026 review concludes "NEK-associated skeletal disorders arise from a combination of cell cycle defects and ciliary abnormalities" (Zhao 2026, PMID 42504201).
4. [Inferred] Abnormal joint, periarticular, or neuromuscular development and reduced fetal movement **lead to** congenital contractures (arthrogryposis). The severe form is fetal akinesia and lethality (LCCS10).
5. [Inferred, mechanism unknown] Possible effects on femoral-head epiphyseal development or vascularity **lead to** Perthes-type avascular necrosis.
6. [Unknown mechanism] The defect in the brainstem or extraocular system that **results in** upgaze palsy has not been studied.
7. Branch: [inferred] cilia and cell-cycle defects in other developing organs **contribute to** septal heart defects and pyloric stenosis.

**Ontology terms**
- **GO:** GO:0004674 (protein serine/threonine kinase activity); GO:0006468 (protein phosphorylation); GO:0051299 (centrosome separation); GO:0090307 (mitotic spindle assembly); GO:0060271 (cilium assembly); GO:1902806 (regulation of cell cycle G1/S phase transition); GO:0006974 (DNA damage response).
- **CL:** CL:0000138 (chondrocyte); CL:0000057 (fibroblast, the patient cell model); CL:0000062 (osteoblast) [inferred].

**Omics:** No transcriptomic, proteomic, metabolomic, single-cell, or CRISPR-screen data are specific to APUG.

## 7. Anatomical structures affected

- **Primary:**
  - UBERON:0000982 (skeletal joint), multiple and generally bilateral
  - UBERON:0001486 (hip joint) and UBERON:0006767 (head of femur), Perthes-type necrosis
  - UBERON:0002389 (manual digit), camptodactyly
  - UBERON:0001466 (pedal digit), overriding toes
  - Ocular motor system. UBERON:0001715 (oculomotor nuclear complex) is the suggested level, but this is inferred because the site of the lesion has not been defined.
- **Secondary:** UBERON:0000948 (heart); UBERON:0001166 (pylorus); airways (asthma); UBERON:0001434 (skeletal system).
- **Subcellular:** GO:0005813 (centrosome); GO:0000922 (spindle pole); GO:0005929 (cilium); GO:0005737 (cytoplasm); GO:0005634 (nucleus).
- **Lateralization:** Contractures and hip involvement are bilateral; bilateral Perthes is recorded in Liu 2022, Table 1.

## 8. Temporal development

- **Onset:** Congenital or early childhood. The abstract describes arthrogryposis "apparent since early childhood" (PMID 21271645). The newer NEK9 cases presented as neonates (PMID 36712877).
- **Progression:** Contractures appear static. Perthes disease follows its own childhood course of necrosis, then fragmentation, then remodeling (general LCPD knowledge, not APUG-specific data).
- **Disease course:** Lifelong. Affected individuals were alive in adolescence: ages 12 and 15 years are reported in Liu 2022, Table 1.
- **Remission:** None.
- **Critical period:** Fetal development. Early childhood is a window for hip-containment and contracture management.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive, HP:0000007 (PMID 21271645; Arizona).
- **Prevalence:** Unknown; fewer than 10 reported individuals. Liu et al. noted that only about eight NEK9 cases had been fully reported before their 2023 paper.
- **Penetrance and expressivity:** Penetrance is presumed complete. Expressivity is variable, because the NEK9 spectrum ranges from lethal LCCS10 to APUG.
- **Anticipation and germline mosaicism:** None reported.
- **Consanguinity and founder effects:**
  - The index family was consanguineous Saudi.
  - p.Arg497\* is a founder-type allele in Irish Travellers, associated with LCCS10 rather than APUG (PMID 26908619).
  - Compound-heterozygous cases were reported in Chinese Han neonates (PMID 36712877).
- **Sex ratio:** All index APUG patients were female, which is probably chance. The neonatal NEK9 cases were male.
- **Carrier frequency:** Not established.

## 10. Diagnostics

- **Approach:** Clinical recognition of the triad, then exome or genome sequencing. Trio exome sequencing (NCIT:C101295, Whole Exome Sequencing) identified the reported cases (PMIDs 26633546, 36712877). NEK9 is on the arthrogryposis panels of Genomics England PanelApp (rated Green) and Australian PanelApp ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/258/gene/NEK9)). GTR lists sequence-analysis, deletion/duplication, and targeted-variant tests ([MedGen](https://ncbi.nlm.nih.gov/medgen/481939)).
- **Imaging:**
  - Hip radiographs or MRI for avascular necrosis of the femoral head
  - Echocardiography for ASD, VSD, and pulmonic stenosis
  - Ultrasound for pyloric stenosis
  - Prenatal ultrasound for contractures or akinesia; prenatal rapid exome sequencing has been used (PMID 32333414)
- **Other studies:** Ophthalmologic and ocular-motility examination; neuroimaging is reasonable to exclude a structural midbrain lesion (expert inference).
- **Laboratory biomarkers, electrophysiology, histopathology:** None specific.
- **Research functional assay:** Patient fibroblasts show loss of NEK9, reduced proliferation, and fewer and shorter cilia (PMID 26908619).
- **Differential diagnosis:**
  - Other arthrogryposis and LCCS genes (overview: PMID 32670090)
  - LCCS10 / NEK9 lethal skeletal dysplasia
  - Isolated Legg-Calvé-Perthes disease
  - Congenital fibrosis of extraocular muscles, a gaze palsy with arthrogryposis-related genes such as KIF21A (PMID 34740919)
  - Distal arthrogryposes
- **Screening:** No newborn screening exists. Carrier and cascade testing is possible once the familial variants are known.

## 11. Outcome and prognosis

- **Survival:** Not lethal in the original family; patients were alive in adolescence. Life expectancy has not been studied. The allelic LCCS10 phenotype is prenatal or perinatal lethal (PMID 26908619).
- **Morbidity:** Joint contractures, hip osteoarthritis risk after Perthes (inferred), visual-ocular-motor limitation, cardiac and gastrointestinal surgical issues, and asthma.
- **QoL instruments:** No data.
- **Prognostic factors:** Variant type, truncating versus hypomorphic, is the main proposed factor (inference from Liu 2022).

## 12. Treatment

There is no disease-specific therapy, clinical trial, or pharmacogenomic data. Management is supportive:
- **Physical therapy** (NCIT:C15302, Physical Therapy) and **occupational therapy** (NCIT:C121351, Occupational Therapy) for contractures and hand function.
- **Orthopedic surgery** (NCIT:C16186, Orthopedic Surgical Procedure; NCIT:C51903, Osteotomy). Surgery may partly relieve flexion deformities and help digital function, and pyloric stenosis and cardiac valve disease may respond to surgery ([Arizona](https://disorders.eyes.arizona.edu/disorders/arthrogryposis-perthes-disease-and-upward-gaze-palsy)). No NCIT term was found for pyloromyotomy.
- **Standard care for associated problems:** Perthes containment strategies, cardiac repair of septal defects or pulmonic stenosis, asthma management, and strabismus or ophthalmology care.
- **Gene, cell, or RNA therapy:** None.
- **ClinicalTrials.gov:** No APUG trials were found. The search was limited, so treat this as unverified absence.

## 13. Prevention

- **Primary prevention:** Not applicable.
- **Genetic counseling** (NCIT:C15240, Genetic Counseling): 25% recurrence risk for carrier couples. Carrier testing of relatives, prenatal diagnosis, and preimplantation genetic testing are possible once the variants are known. Parental exome sequencing for prenatal-onset recessive disease is one route (PMID 29096039).
- **Tertiary prevention:** Early orthopedic, cardiac, and ophthalmic surveillance.

## 14. Other species

- No naturally occurring NEK9 disease in animals was found (OMIA not searched successfully).
- NEK9 is conserved across vertebrates. Orthologous mouse Nek9 has been studied in Mus musculus, NCBITaxon:10090 (PMIDs 34078910, 23159858).
- Zoonotic potential: not applicable.

## 15. Model organisms

- **Mouse:**
  - A NEK9 LIR-mutant knock-in mouse has impaired renal ciliogenesis (PMID 34078910). No skeletal or ocular phenotype is reported in the abstract.
  - A cardiac study of Nek9 and phosphorylation of essential myosin light chain exists (Müller 2022, PMID 36266340). The abstract was not read, so model details are unverified.
  - Mouse oocyte studies show Nek9 regulates meiotic spindle organization (PMID 23159858).
- **Human patient fibroblasts:** LCCS10 fibroblasts recapitulate the cell-cycle and cilia defects (PMID 26908619).
- **Cell lines:** HeLa cells were used for the Plk1–NEK9–NEK6/7–Eg5 pathway (PMIDs 21642957, 26522158).
- **Missing resources:** No APUG-specific animal model (for example, p.Arg681His knock-in) has been reported. MGI and IMPC Nek9 allele data could not be retrieved; the MGI lookup failed.
- **Limitations:** No model reproduces arthrogryposis, Perthes disease, or upgaze palsy.

---

### Key references
- **PMID 21271645:** Alkuraya FS. *Am J Med Genet A* 2011. Original APUG description.
- **PMID 26633546:** Shaheen R et al. *Genet Med* 2016. NEK9 identified (p.Arg681His).
- **PMID 26908619:** Casey JP et al. *Hum Mol Genet* 2016. NEK9 p.Arg497\* in lethal skeletal dysplasia (LCCS10), with cell-cycle and cilia defects.
- **PMID 36712877:** Liu F et al. *Front Genet* 2022/2023. Neonatal NEK9 arthrogryposis and literature review.
- **PMID 27153399:** Levinsohn JL et al. *AJHG* 2016. Somatic gain-of-function NEK9 in nevus comedonicus.
- **PMID 21642957:** Bertran MT et al. *EMBO J* 2011. Plk1–NEK9–NEK6/7–Eg5 pathway.
- **PMID 26522158:** Haq T et al. *Nat Commun* 2015. How NEK9 activates NEK7.
- **PMID 34078910:** Yamamoto Y et al. *Nat Commun* 2021. NEK9 as an autophagy adaptor in ciliogenesis.
- **PMID 25217585:** Smith SC et al. *NAR* 2014. NEK9 in the replication stress response.
- **PMID 42504201:** Zhao Y et al. *Front Genet* 2026. Review of NEK kinases in skeletal development and arthrogryposis.
- **Web resources:**
  - [MedGen 481939](https://ncbi.nlm.nih.gov/medgen/481939)
  - [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/arthrogryposis-perthes-disease-and-upward-gaze-palsy)
  - [Genomics England PanelApp NEK9](https://panelapp.genomicsengland.co.uk/panels/258/gene/NEK9)
  - [Frontiers article](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2022.989215/full)
  - [MalaCards](https://malacards.org/card/arthrogryposis_perthes_disease_and_upward_gaze_palsy)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 17 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:21271645` *(abstract only)*: "apparent since early childhood"
  - Text part not found as substring: 'apparent since early childhood' (note: only abstract available for PMID:21271645, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 42 |
| Terms named correctly | 39 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive inheritance", "PMID 21271645; Arizona"; HP calls it **Autosomal recessive inheritance**
- `CL:0000057` (1 mention) - the report calls it "fibroblast, the patient cell model"; CL calls it **fibroblast**
- `NCBITaxon:10090` (1 mention) - the report calls it "PMIDs 34078910, 23159858"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "PMID 21271645; Arizona"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:1918992` (3 mentions), reported as "Ulk3"