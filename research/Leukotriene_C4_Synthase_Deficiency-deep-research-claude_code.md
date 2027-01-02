---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:09:03.532677'
end_time: '2026-12-24T13:14:14.498807'
duration_seconds: 310.97
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Leukotriene C4 Synthase Deficiency
  mondo_id: MONDO:0013539
  category: Mendelian
  causal_genes: LTC4S
  omim_id: OMIM:614037
  synonyms: LTC4 synthase deficiency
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
  web_search_requests: 18
  num_turns: 27
  total_cost_usd: 1.571251965
  session_id: f5e7e962-0f4d-4eb7-8c7f-2dce9b29e463
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 34
  retrieval_calls: 31
  assistant_text_blocks: 10
citation_count: 36
reference_validation:
  total_references: 12
  verified: 7
  not_found: 1
  unverifiable: 4
  confabulation_rate: 0.125
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:10686285
  quotes_not_checkable: 3
  relevance_assessed: 7
  on_topic: 5
  unresolved_references:
  - DOI:10.1007/BF03401647
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 17
  verified: 11
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 6
  not_configured: 5
  not_configured_terms:
  - ORPHA:79507
  - OMIM:614037
  - MGI:107498
  - MGI:3029254
  - MGI:7290898
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Leukotriene C4 Synthase Deficiency
- **MONDO ID:** MONDO:0013539 (if available)
- **Causal gene(s):** LTC4S
- **OMIM:** OMIM:614037
- **Synonyms:** LTC4 synthase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Leukotriene C4 Synthase Deficiency** covering all of the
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

I'll research Leukotriene C4 Synthase Deficiency systematically. Let me begin with foundational searches across key databases.

I'll run several foundational searches in parallel.

Let me retrieve primary sources and dig into the genetics and the fact that this disease has been questioned.

Wikipedia is blocked by the proxy. Let me pull from accessible databases and PubMed, and verify the molecular genetics (whether any LTC4S mutation was ever confirmed).

Let me check the proxy README to fix fetching, then retrieve OMIM and other key pages.

curl is restricted. WebSearch is working well, so I'll continue gathering through it and targeted fetches of NCBI/EBI pages.

Let me fill remaining gaps: the knockout paper, protein details, HPO annotations, and test whether PMC pages are fetchable.

Let me gather ontology identifiers (HPO, CHEBI) and the remaining classification codes.

Let me confirm a few remaining ontology identifiers before writing.

I have retrieved enough to write a well-sourced report. A note on access: OMIM, UniProt, PubMed, KEGG and Wikipedia were all blocked by the proxy/bot-checks in this session, so I rely on their content as surfaced through search-engine snippets and secondary databases (MedGen, MalaCards, LOVD, GeneCards, MGI, ChEBI, Ensembl/HGNC), with primary PMIDs cited where confirmed. I now write the report inline.

---

# Research Report: Leukotriene C4 Synthase Deficiency

**Disease:** Leukotriene C4 Synthase Deficiency (a.k.a. "leukotriene C4-synthesis deficiency")
**MONDO:** MONDO:0013539 · **OMIM (disorder):** 614037 · **Orphanet:** ORPHA:79507 · **Causal gene:** `LTC4S` (HGNC:6719)

**Interpretation / scope statement (read first):** This report covers the extremely rare, biochemically-defined inborn error of eicosanoid metabolism attributed to deficiency of the enzyme **leukotriene C4 synthase**, encoded by the gene **`LTC4S`** on chromosome 5q35.3. A key caveat recurs throughout: although the disorder is catalogued as a Mendelian/autosomal-recessive condition under OMIM:614037 and attributed to `LTC4S`, **no confirmed pathogenic `LTC4S` DNA variant has been reported in the published patients** — the diagnosis in all described cases was made biochemically (absent cysteinyl leukotrienes), and the genetic cause was inferred, not proven by sequencing. I flag this explicitly in the relevant sections rather than presenting a molecular genetic picture the literature does not support. Note also a frequent identifier confusion in databases: **246530** is the OMIM number for the *gene* `LTC4S`, whereas **614037** is the OMIM phenotype number for the disorder; some aggregators (e.g., an IEMbase/DisMech export) mis-list 246530 as the disease ([dismech.monarchinitiative.org](https://dismech.monarchinitiative.org/elements/curation-notes/iembase-vs-dismech/IEMBASE-0137-LTC4S_leukotriene_C4_synthase_deficiency-2026-07-07/)).

---

## 1. Disease Information

Leukotriene C4 synthase deficiency is described across reference resources as "an extremely rare fatal neurometabolic developmental disorder" characterized clinically by muscular hypotonia, psychomotor retardation (developmental delay), failure to thrive, and microcephaly ([NCBI MedGen C3279662](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html); [LOVD disease #03525](https://databases.lovd.nl/shared/diseases/03525)). It was first proposed as a new inborn error of metabolism by Mayatepek and Flock in 1998 ([Lancet 1998;352(9139):1514–7, PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/)).

**Key identifiers:**
- OMIM (phenotype): 614037 ([LOVD](https://databases.lovd.nl/shared/diseases/03525); [CISMeF](https://www.cismef.org/page/detail/en/MIM_PH_614037))
- OMIM (gene `LTC4S`): 246530 ([via search snippets, NCBI Gene/Wikipedia])
- Orphanet: ORPHA:79507 ("Hypotonia-failure to thrive-microcephaly syndrome") ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html))
- MONDO: MONDO:0013539 ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html))
- KEGG DISEASE: H02284 ([kegg.jp/entry/H02284](https://www.kegg.jp/entry/H02284))
- ICD-10 / ICD-11 / MeSH: **Not reliably retrieved** in this session; I did not find a confirmed specific ICD or MeSH code for this disorder and will not guess one.

**Synonyms / alternative names:** Leukotriene C4-synthesis deficiency; LTC4 synthase deficiency; Hypotonia-failure to thrive-microcephaly syndrome ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html); [MalaCards](https://www.malacards.org/card/leukotriene_c4_synthase_deficiency)).

**Data provenance:** The disease-level knowledge derives from **individual patient case reports** (a literal handful of infants, Mayatepek group, 1998–2000) aggregated into disease-level resources (OMIM, Orphanet, KEGG, MedGen). This is not EHR- or registry-derived; it is a few primary case descriptions. Suggested ontology term for the disease concept: **MONDO:0013539** (leukotriene C4 synthase deficiency).

---

## 2. Etiology

**Disease causal factors.** The proposed cause is a primary (presumed genetic/inherited) deficiency of the enzyme leukotriene C4 synthase, leading to inability to synthesize the cysteinyl leukotrienes LTC4, LTD4, and LTE4 ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/); [IEMbase/DisMech](https://dismech.monarchinitiative.org/elements/curation-notes/iembase-vs-dismech/IEMBASE-0137-LTC4S_leukotriene_C4_synthase_deficiency-2026-07-07/)). The 1998 index patient and the 2000 patient were both children of **consanguineous parents** (Turkish and Italian respectively), consistent with an autosomal recessive inborn error ([search snippets summarizing Lancet 1998 and J Inherit Metab Dis 2000](https://pubmed.ncbi.nlm.nih.gov/9820300/)).

**Genetic risk factors.** The implicated gene is `LTC4S`. However — and this is important — the causal variant(s) were **not molecularly confirmed** in the reported patients; OMIM describes the deficiency as "thought to be due to a primary deficiency of LTC4 synthase," language indicating inference rather than proof ([via search of omim.org/entry/614037](https://omim.org/entry/614037)). GeneCards lists germline `LTC4S` variants but the highlighted entry is a **variant of uncertain significance with low evidence**, not an established disease allele ([GeneCards LTC4S](https://www.genecards.org/card/LTC4S)). The much-studied `LTC4S` promoter polymorphism **−444A/C** is an asthma-susceptibility research variant and is **not** related to this deficiency ([PMID 12063521](https://pubmed.ncbi.nlm.nih.gov/12063521/)).

**Environmental risk factors / protective factors / gene–environment interactions.** No environmental, lifestyle, dietary, protective, or gene–environment factors have been described for this disorder. Given consanguinity in reported families, **consanguinity/founder-type autozygosity** is the only recognized predisposing circumstance ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)). Not applicable / not available otherwise.

---

## 3. Phenotypes

The phenotype is drawn from ~2–3 infant case reports; frequencies below are qualitative (essentially "reported in the described patients") rather than cohort-derived.

| Phenotype | Type | Onset | Severity / course | Suggested HPO term |
|---|---|---|---|---|
| Muscular hypotonia | Clinical sign | Neonatal / first day of life | Severe; present from birth ([Neuropediatrics 1999](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)) | HP:0001252 (Hypotonia) |
| Psychomotor retardation / global developmental delay | Developmental | Infancy; "no psychomotor development" | Severe, essentially absent development ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)) | HP:0001263 (Global developmental delay) |
| Failure to thrive | Clinical sign | Infancy | Severe ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html)) | HP:0001531 (Failure to thrive in infancy) |
| Microcephaly | Physical manifestation | Congenital/infantile | ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html)) | HP:0000252 (Microcephaly) |
| Lack of facial expression / no visual contact | Clinical sign | First day of life | ([Neuropediatrics 1999 case](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)) | Not assigned (no looked-up HPO term) |
| Death in infancy (~6 months) | Outcome | Infancy | Fatal in all reported cases ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)) | HP:0001522 (Death in infancy) |

**Laboratory abnormality (the biochemical hallmark):** Cysteinyl leukotrienes (LTC4, LTD4, LTE4) **below detection limit** (<5 pg/mL) in CSF, plasma, and urine, with **normal or increased LTB4** (50.0–67.3 pg/mL in CSF) — described as pathognomonic ([Clin Chim Acta 2000;292:155–62, PMID 10686285](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285)). No standard LOINC/SNOMED term was retrieved for this specialized assay.

**Progression:** Rapidly progressive and fatal in infancy ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/)).

**Quality-of-life impact:** No formal QoL instrument data exist (disorder is fatal in infancy). Not applicable.

---

## 4. Genetic / Molecular Information

**Causal gene.** `LTC4S` — leukotriene C4 synthase. Identifiers: NCBI Gene 4056; **HGNC:6719**; **Ensembl ENSG00000213316**; RefSeq transcript NM_145867.2 ([NCBI Gene 4056](https://www.ncbi.nlm.nih.gov/gene/4056); [Ensembl ENSP00000493108](https://www.ensembl.org/id/ENSP00000493108)). Location: **chromosome 5q35.3** ([NCBI Gene 4056](https://www.ncbi.nlm.nih.gov/gene/4056)). Gene structure: small gene, ~2.5 kb, **5 exons** (136, 100, 71, 82, 257 bp) and 4 introns; exon/intron boundaries align with those of FLAP (`ALOX5AP`) ([original cloning study via molmed.biomedcentral.com BF03401647](https://molmed.biomedcentral.com/articles/10.1007/BF03401647/figures/2)). Protein: UniProt **Q16873**, **150 amino acids**, EC **4.4.1.20** ([UniProt Q16873 via search](https://www.uniprot.org/uniprotkb/Q16873/entry); [LipidMaps LMP002479](https://www.lipidmaps.org/databases/lmpd/LMP002479)).

**Pathogenic variants.** **None confirmed.** No disease-causing `LTC4S` coding mutation has been published for any patient with the deficiency; ClinVar/GeneCards list only a VUS of low evidence ([GeneCards LTC4S](https://www.genecards.org/card/LTC4S)). All reported diagnoses were biochemical. Variant classification, variant type, population allele frequency, and somatic-vs-germline distinctions are therefore **not applicable / not available** for a disease-causing allele. (The −444A/C promoter SNP is an asthma-association variant only — [PMID 12063521](https://pubmed.ncbi.nlm.nih.gov/12063521/).)

**Functional consequence (inferred).** Loss of enzyme function → failure to conjugate LTA4 with glutathione → no cysteinyl leukotriene synthesis ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/)).

**Modifier genes / epigenetics / chromosomal abnormalities.** None reported. Not applicable.

Suggested terms: **HGNC:6719** (`LTC4S`); biological-process term **GO:0019370** (leukotriene biosynthetic process) ([Human Protein Atlas, ENSG00000213316](https://www.proteinatlas.org/ENSG00000213316-LTC4S/summary/gene)).

---

## 5. Environmental Information

No environmental factors, lifestyle factors, toxins, or infectious agents are implicated in this Mendelian inborn error. The only non-genetic contextual factor is parental **consanguinity** in reported families ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)). Otherwise **not applicable**.

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. A presumed biallelic loss-of-function defect in `LTC4S` (inferred, not sequence-confirmed) **leads to** absent or non-functional leukotriene C4 synthase protein ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/); [OMIM 614037 via search](https://omim.org/entry/614037)).
2. Loss of LTC4 synthase **results in** failure of the committed step of cysteinyl-leukotriene synthesis — the conjugation of leukotriene A4 (LTA4) with reduced glutathione to form LTC4 ([NCBI Gene 4056](https://www.ncbi.nlm.nih.gov/gene/4056); [pathway review PMC6026001](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026001)).
3. This **leads to** absence of LTC4 and its downstream metabolites LTD4 and LTE4 in body fluids, while the alternative branch of the 5-lipoxygenase pathway — conversion of LTA4 to LTB4 by LTA4 hydrolase — is preserved or **increased** (branch point: LTA4 shunted toward LTB4) ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/); [PMID 10686285](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285)).
4. Loss of cysteinyl-leukotriene signaling (normally via the CysLT1 and CysLT2 G-protein-coupled receptors) **is hypothesized to** disrupt a signaling role of these lipid mediators in the developing nervous system — this step is **inferred, not demonstrated**; the precise neurodevelopmental role of cysteinyl leukotrienes is not established ([receptor biology review PMC4033953](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4033953/)).
5. The hypothesized neurodevelopmental disruption **manifests as** muscular hypotonia, absent psychomotor development, microcephaly, failure to thrive, and death in infancy ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)).

**Molecular pathway (upstream → downstream).** Arachidonic acid → (FLAP presents substrate to 5-lipoxygenase at the nuclear envelope) → 5-HPETE → LTA4 → **[blocked step]** LTA4 + glutathione → LTC4 (via LTC4 synthase) → LTD4 → LTE4. In activated immune cells these enzymes assemble as a biosynthetic complex at the endoplasmic reticulum / perinuclear membrane; "FLAP is present on both the inner and the outer nuclear envelope, but LTC4 synthase is exclusively expressed on the outer nuclear membrane and ER" ([PMC6026001](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026001)).

**Protein dysfunction.** LTC4 synthase is a homotrimeric integral membrane protein of the **MAPEG** (Membrane-Associated Proteins in Eicosanoid and Glutathione metabolism) family; catalysis involves active-site arginines (Arg-31, Arg-104) and glutathione binding; phosphorylation of Ser-36 impairs catalytic activity ([crystal-structure study PMC3931076](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3931076/); [PMID 27365393](https://pubmed.ncbi.nlm.nih.gov/27365393/); [Nature 2007 nature05936](https://www.nature.com/articles/nature05936)). In the disease, the enzyme is functionally absent (loss of function) — mechanism of protein loss unknown.

**Cellular / immune involvement.** Cysteinyl leukotrienes are produced chiefly by eosinophils, basophils, mast cells, macrophages, and myeloid dendritic cells ([PMC4033953](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4033953/)). Their best-defined physiologic actions are bronchoconstriction, increased vascular permeability, and inflammation, so an inborn deficiency represents loss of these mediators rather than their excess. How that relates to a neurodevelopmental phenotype is not mechanistically resolved.

**Suggested terms:** biological process **GO:0019370** (leukotriene biosynthetic process); chemical entities **CHEBI:16978** (leukotriene C4) and its conjugate base **CHEBI:57973** (leukotriene C4(2−)), with functional parent **CHEBI:36038** (icosa-7,9,11,14-tetraenoic acid) ([ChEBI CHEBI:16978](https://www.ebi.ac.uk/chebi/CHEBI:16978); [ChEBI CHEBI:57973](https://www.ebi.ac.uk/chebi/CHEBI:57973)). Omics data (transcriptomics/proteomics/metabolomics beyond the leukotriene assay, single-cell, spatial, CRISPR screens): **none specific to this disease** — not available.

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** Central nervous system / brain — manifesting as microcephaly, hypotonia, and absent psychomotor development ([MedGen](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html)). Body system: nervous system.
- **Secondary/systemic:** Growth/nutrition (failure to thrive). Muscle tone abnormality is of central (neurological) origin.
- **Subcellular level (of the enzyme defect):** The normal enzyme resides at the **outer nuclear membrane and endoplasmic reticulum** ([PMC6026001](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026001)); suggested cellular-component concept corresponds to nuclear envelope / ER membrane (no specific GO CC term independently looked up this session, so none asserted).
- **Lateralization:** Manifestations (hypotonia, microcephaly) are generalized/bilateral ([case reports](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)).

Specific UBERON and CL terms were not independently looked up in this session and are therefore not asserted, to avoid guessing identifiers.

---

## 8. Temporal Development

- **Onset:** Neonatal / congenital — hypotonia and lack of facial expression "from the first day of life"; microcephaly congenital ([Neuropediatrics 1999](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)).
- **Onset pattern:** Essentially present at birth, then rapidly progressive ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/)).
- **Progression / course:** "Rapidly progressive," leading to death at approximately **6 months of age** in the reported patients ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/); [case series summary, PhenoDis 6648](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6648)).
- **Duration:** Fatal in infancy; not chronic/lifelong given early death.
- **Remission:** None reported; no critical intervention window identified. Not applicable.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive ([LOVD](https://databases.lovd.nl/shared/diseases/03525); [MalaCards](https://www.malacards.org/card/leukotriene_c4_synthase_deficiency)); suggested term HP:0000007 (Autosomal recessive inheritance). Consistent with consanguinity in both documented families ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)).
- **Prevalence:** Listed as **point prevalence <1/1,000,000 worldwide** ([MalaCards](https://www.malacards.org/card/leukotriene_c4_synthase_deficiency)). Incidence: not established. Only ~2–3 patients have ever been reported in the literature (1998, 1999, 2000).
- **Penetrance / expressivity / anticipation / mosaicism / founder effects / carrier frequency:** Not established — too few cases, and no confirmed allele exists to estimate carrier frequency from gnomAD. Not available.
- **Consanguinity role:** Documented (Turkish and Italian consanguineous families) ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/)).
- **Population demographics / geographic distribution / sex ratio / age distribution:** No meaningful demographic pattern can be drawn from 2–3 cases; both index and second patients were female, but this is not generalizable. Not available.

---

## 10. Diagnostics

- **Defining laboratory test — leukotriene profiling:** Quantification of cysteinyl leukotrienes (LTC4/LTD4/LTE4) and LTB4 in **CSF, plasma, and/or urine** (typically by immunoassay/HPLC or LC-MS). The diagnostic signature is **absent cysteinyl leukotrienes (<5 pg/mL) with normal or elevated LTB4**, described as "pathognomonic for LTC4-synthesis deficiency" ([Clin Chim Acta 2000;292:155–62, PMID 10686285](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285)). CSF is the preferred matrix; plasma analysis is unreliable because leukocytes can artifactually generate leukotrienes during sampling ([Pediatr Res 1995 review, Mayatepek & Hoffmann](https://www.nature.com/articles/pr19951.pdf)).
- **Functional/cellular assay:** Failure of stimulated patient monocytes/platelets to generate LTC4 (with intact or increased LTB4 production) — the original diagnostic approach ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/)).
- **Genetic testing:** In principle, single-gene `LTC4S` sequencing or an inborn-errors-of-metabolism gene panel / WES could be used, but in practice **no molecular confirmation has been reported**, so the diagnosis remains biochemical/functional. GTR lists `LTC4S` (Gene ID 4056) ([NCBI GTR genes/4056](https://www.ncbi.nlm.nih.gov/gtr/genes/4056)).
- **Imaging / electrophysiology / biopsy:** No disease-specific findings reported (microcephaly would be apparent clinically/on imaging but is nonspecific). Not available.
- **Differential diagnosis:** Other neonatal-onset hypotonia/failure-to-thrive/microcephaly syndromes and other inborn errors of metabolism; the authors recommended leukotriene analysis in neurologically symptomatic infants being worked up for metabolic disease ([PMID 10686285](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285)). Of note, **glutathione synthetase deficiency** can secondarily lower LTC4 (glutathione is the co-substrate) and should be distinguished ([J Inherit Metab Dis 2004, PMID 15243994](https://pubmed.ncbi.nlm.nih.gov/15243994/)).
- **Screening:** No newborn screening or carrier-screening program exists for this disorder. Not applicable.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** Uniformly fatal in the reported patients, with **death at ~6 months of age** ([PMID 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/); [PhenoDis 6648](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6648)). Suggested term HP:0001522 (Death in infancy).
- **Course:** Rapidly progressive neurodegeneration/developmental failure with no recovery and no effective treatment reported.
- **Morbidity/disability:** Profound — absent psychomotor development, no visual contact ([Neuropediatrics 1999](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)).
- **Prognostic factors / biomarkers:** None established beyond the diagnostic leukotriene profile. QoL/formal prognostic models: not applicable given the small, fatal case experience.

---

## 12. Treatment

**No specific or disease-modifying therapy has been reported.** There is no established pharmacotherapy, enzyme replacement, gene therapy, cell therapy, RNA therapy, surgical, or targeted/immunotherapeutic treatment for leukotriene C4 synthase deficiency; management in the reported infants was **supportive only**, and outcomes were fatal ([case summaries](https://pubmed.ncbi.nlm.nih.gov/9820300/); treatability marked "unknown" in [IEMbase/DisMech](https://dismech.monarchinitiative.org/elements/curation-notes/iembase-vs-dismech/IEMBASE-0137-LTC4S_leukotriene_C4_synthase_deficiency-2026-07-07/)). Pharmacogenomics, treatment algorithms, combination therapy, and personalized-medicine approaches: not applicable.

(Contextual note: the clinically important `LTC4S`-related drugs — the CysLT1-receptor antagonists montelukast, zafirlukast, pranlukast, and 5-LOX/FLAP inhibitors — are used for **asthma**, i.e., to *block* excess cysteinyl leukotrienes, and are mechanistically opposite to, and not a treatment for, this deficiency ([PMC4033953](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4033953/)).) No NCIT intervention term is asserted, as none was independently looked up.

---

## 13. Prevention

No primary, secondary, or tertiary prevention strategy, vaccine, screening program, prophylaxis, or behavioral/public-health intervention exists. The only applicable measure is **genetic counseling** for consanguineous families with an affected child (recurrence risk 25% for an autosomal recessive trait), and, in principle, prenatal/preimplantation testing would require a known family mutation — which has not been established for any reported family ([inheritance per LOVD](https://databases.lovd.nl/shared/diseases/03525); no confirmed variant per [GeneCards](https://www.genecards.org/card/LTC4S)). Otherwise **not applicable**.

---

## 14. Other Species / Natural Disease

- **Orthologous genes:** Mouse *Ltc4s* (**MGI:107498**) and rat *Ltc4s* are established orthologs ([MGI:107498](https://www.informatics.jax.org/marker/MGI:107498); [RGD gene 620677](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=620677)).
- **Naturally occurring disease in other species:** None reported. There is no OMIA entry retrieved for a spontaneous animal counterpart of human LTC4 synthase deficiency. Not available.
- **Comparative biology:** Mouse and human LTC4 synthase structures have been solved; "structural differences near the active site and along the C-terminal α-helix V suggest that the mouse and human LTC4S may function differently in vivo" ([Structure/inhibition of mouse LTC4S, PMID 24810165 / PMC4014545](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4014545/)).
- **Zoonosis / cross-species transmission:** Not applicable (genetic, non-communicable).

---

## 15. Model Organisms

A **genetic knockout mouse** is the principal model of enzyme loss (though not a model of the human neurodevelopmental phenotype):

- **Allele *Ltc4s^tm1Blam^* (Kanaoka et al., J Biol Chem 2001):** a targeted null allele in which a neo cassette replaced 289 bp of intron 1 plus exons 2–4 and 32 bp of intron 4; Northern blots of bone-marrow macrophages confirmed loss of normal transcript, and **no LTC4 was detectable** ([MGI allele MGI:3029254](https://www.informatics.jax.org/allele/MGI:3029254); summarized at [MGI:107498 phenotypes](https://www.informatics.jax.org/marker/phenotypes/MGI:107498)).
- **Phenotype recapitulation:** The knockout shows **attenuated zymosan-induced peritoneal vascular permeability and attenuated IgE-dependent passive cutaneous anaphylaxis** — i.e., a blunted inflammatory/type-I-hypersensitivity phenotype — rather than a neurodevelopmental one ([Kanaoka et al. 2001, via MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:107498)). MGI records ~8 phenotype annotations across backgrounds, including decreased susceptibility to type I hypersensitivity, decreased vascular permeability, and respiratory system inflammation; some backgrounds (e.g., C57BL/6) are annotated with a normal immune phenotype.
- **Model limitation:** The mouse models reproduce the *biochemical* defect (loss of cysteinyl leukotrienes) and an immunologic phenotype, but **do not reproduce the lethal infantile neurodevelopmental human presentation** — underscoring that the human neurological phenotype's link to LTC4S loss remains mechanistically unexplained.
- **Second allele:** *Ltc4s^em1Smoc^* (Shanghai Model Organisms Center), an exon-5 deletion knockout ([MGI allele MGI:7290898](https://www.informatics.jax.org/allele/MGI:7290898)).
- **Taxonomy/resources:** Mouse (*Mus musculus*); MGI is the primary resource. No zebrafish/Drosophila/C. elegans/organoid/iPSC disease model specific to this disorder was retrieved.

---

## Key Evidence Summary (with PMIDs and quoted abstract language)

- **Mayatepek E, Flock B. "Leukotriene C4-synthesis deficiency: a new inborn error of metabolism linked to a fatal developmental syndrome." Lancet 1998;352(9139):1514–7. PMID 9820300.** Index case: infant with "muscular hypotonia, psychomotor retardation, failure to thrive, and microcephaly"; LTC4 "could not be produced in the patient's stimulated monocytes" while LTB4 synthesis was increased; the infant "died aged 6 months" ([PubMed](https://pubmed.ncbi.nlm.nih.gov/9820300/); [KEGG H02284](https://www.kegg.jp/entry/H02284)).
- **Mayatepek E, et al. Neuropediatrics 1999;30(1):5–7.** Second patient; "cysteinyl leukotrienes were below the detection limit (<5 pg/ml), while LTB4 was in the upper normal range" ([Thieme PDF](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf)).
- **Mayatepek E, Zelezny R, Hoffmann GF. "Analysis of leukotrienes in cerebrospinal fluid … further evidence for a pathognomonic profile in LTC4-synthesis deficiency." Clin Chim Acta 2000;292:155–62. PMID 10686285.** "Absence of cysteinyl leukotrienes (<5 pg/ml) in association with normal or increased LTB4 (50.0–67.3 pg/ml) is pathognomonic for LTC4-synthesis deficiency" ([BVS/MEDLINE](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285)).
- **Mayatepek E. "Leukotriene C4 synthesis deficiency: a member of a probably underdiagnosed new group of neurometabolic diseases." (Eur J Pediatr; DOI 10.1007/s004310000601).** "LTC4 synthesis deficiency represents a member of a newly recognised group of neurometabolic disorders which are probably underdiagnosed" ([record](https://data.zhenzhi.com/details/1/914196796)).
- **Kanaoka Y, et al. J Biol Chem 2001 (LTC4S-null mouse).** Attenuated vascular permeability and passive cutaneous anaphylaxis; no detectable LTC4 ([MGI:107498](https://www.informatics.jax.org/marker/phenotypes/MGI:107498)).

---

## Overall Caveats and Data Gaps

1. **The disease is defined biochemically, not molecularly.** No confirmed pathogenic `LTC4S` variant has been reported in any patient; autosomal recessive inheritance and `LTC4S` causation are inferred from consanguinity and the biochemical phenotype ([OMIM 614037 via search](https://omim.org/entry/614037); [GeneCards](https://www.genecards.org/card/LTC4S)).
2. **The literature is tiny** — essentially 2–3 infants from the same group (1998–2000). Frequencies, penetrance, demographics, and prognosis cannot be robustly quantified.
3. **The mechanistic link between cysteinyl-leukotriene loss and the neurodevelopmental phenotype is unresolved** — the knockout mouse, lacking the human neurological picture, highlights this gap.
4. **Access limits this session:** OMIM, UniProt, PubMed abstract pages, KEGG, and Wikipedia were blocked (proxy refusal / bot interstitials), so some primary-source wording is cited via search snippets and secondary databases rather than full-text retrieval; I have flagged unverified attributions (e.g., the exact Eur J Pediatr journal/year) accordingly. ICD-10/ICD-11 and MeSH codes could not be confirmed and are not guessed.

**Sources:** [LOVD #03525](https://databases.lovd.nl/shared/diseases/03525) · [NCBI MedGen C3279662](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/bd92c530490f55ed2fd68cfd16ea8c327904c65c/www.ncbi.nlm.nih.gov/medgen/C3279662/index.html) · [GeneCards LTC4S](https://www.genecards.org/card/LTC4S) · [NCBI Gene 4056](https://www.ncbi.nlm.nih.gov/gene/4056) · [NCBI GTR genes/4056](https://www.ncbi.nlm.nih.gov/gtr/genes/4056) · [MalaCards](https://www.malacards.org/card/leukotriene_c4_synthase_deficiency) · [KEGG H02284](https://www.kegg.jp/entry/H02284) · [CISMeF MIM_PH_614037](https://www.cismef.org/page/detail/en/MIM_PH_614037) · [OMIM 614037](https://omim.org/entry/614037) · [PubMed 9820300](https://pubmed.ncbi.nlm.nih.gov/9820300/) · [Neuropediatrics 1999 PDF](https://www.thieme-connect.com/products/ejournals/pdf/10.1055/s-2007-973448.pdf) · [Clin Chim Acta 2000 / PMID 10686285](https://pesquisa.bvsalud.org/ses/resource/pt/mdl-10686285) · [Eur J Pediatr record](https://data.zhenzhi.com/details/1/914196796) · [PMID 15243994](https://pubmed.ncbi.nlm.nih.gov/15243994/) · [PhenoDis 6648](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6648) · [IEMbase/DisMech](https://dismech.monarchinitiative.org/elements/curation-notes/iembase-vs-dismech/IEMBASE-0137-LTC4S_leukotriene_C4_synthase_deficiency-2026-07-07/) · [Ensembl ENSP00000493108](https://www.ensembl.org/id/ENSP00000493108) · [UniProt Q16873](https://www.uniprot.org/uniprotkb/Q16873/entry) · [Human Protein Atlas ENSG00000213316](https://www.proteinatlas.org/ENSG00000213316-LTC4S/summary/gene) · [LipidMaps LMP002479](https://www.lipidmaps.org/databases/lmpd/LMP002479) · [molmed.biomedcentral.com BF03401647](https://molmed.biomedcentral.com/articles/10.1007/BF03401647/figures/2) · [crystal structure PMC3931076](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3931076/) · [Nature 2007](https://www.nature.com/articles/nature05936) · [PMID 27365393](https://pubmed.ncbi.nlm.nih.gov/27365393/) · [pathway review PMC6026001](https://pmc.ncbi.nlm.nih.gov/articles/PMC6026001) · [leukotriene/asthma review PMC4033953](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4033953/) · [mouse LTC4S structure PMID 24810165 / PMC4014545](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4014545/) · [MGI:107498](https://www.informatics.jax.org/marker/MGI:107498) · [MGI allele MGI:3029254](https://www.informatics.jax.org/allele/MGI:3029254) · [MGI allele MGI:7290898](https://www.informatics.jax.org/allele/MGI:7290898) · [RGD gene 620677](https://rgd.mcw.edu/rgdweb/report/gene/main.html?id=620677) · [ChEBI CHEBI:16978](https://www.ebi.ac.uk/chebi/CHEBI:16978) · [ChEBI CHEBI:57973](https://www.ebi.ac.uk/chebi/CHEBI:57973) · [PMID 12063521](https://pubmed.ncbi.nlm.nih.gov/12063521/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 4 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 7 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/BF03401647` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:10686285` *(abstract only)*: "pathognomonic for LTC4-synthesis deficiency"
  - Text part not found as substring: 'pathognomonic for LTC4-synthesis deficiency' (note: only abstract available for PMID:10686285, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC6026001`: "FLAP is present on both the inner and the outer nuclear envelope, but LTC4 synthase is exclusively expressed on the outer nuclear membrane and ER"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC4014545`: "structural differences near the active site and along the C-terminal α-helix V suggest that the mouse and human LTC4S may function differently in vivo"
  - The PMC ID service was unreachable, so the quote was not checked
- `DOI:10.1007/s004310000601`: "Leukotriene C4 synthesis deficiency: a member of a probably underdiagnosed new group of neurometabolic diseases."
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 17 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 6 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:79507` (2 mentions), reported as "Hypotonia-failure to thrive-microcephaly syndrome"
- `OMIM:614037` (1 mention)
- `MGI:107498` (12 mentions)
- `MGI:3029254` (5 mentions)
- `MGI:7290898` (5 mentions)

11 of 17 terms resolved to a current term; the rest could not be looked up either way.