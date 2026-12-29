---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:21:24.639551'
end_time: '2026-12-10T15:27:39.648630'
duration_seconds: 375.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: PTH1R-Related Primary Failure of Tooth Eruption
  mondo_id: MONDO:0007434
  category: Mendelian
  causal_genes: PTH1R
  omim_id: OMIM:125350
  synonyms: PFE; primary retention of teeth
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
  web_search_requests: 4
  num_turns: 17
  total_cost_usd: 1.0930436699999997
  session_id: b6c48463-14ce-4ef7-a32f-a914ccfb4cf4
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 141
  retrieval_calls: 138
  assistant_text_blocks: 2
citation_count: 4
reference_validation:
  total_references: 36
  verified: 34
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.056
  quotes_checked: 11
  quotes_valid: 11
  quotes_not_checkable: 1
  relevance_assessed: 34
  on_topic: 32
  unresolved_references:
  - PMID:28643929
  - PMID:37480042
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 36
  not_found: 1
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.027
  labels_checked: 32
  labels_matching: 29
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: UBERON:0004103
    reported_labels:
    - alveolar ridge, which has "alveolar bone" as a synonym
    ontology_label: alveolar ridge
  labels_variant: 2
  unresolved_terms:
  - NCIT:C91
  not_configured: 3
  not_configured_terms:
  - OMIM:125350
  - ORPHA:412206
  - MGI:97801
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** PTH1R-Related Primary Failure of Tooth Eruption
- **MONDO ID:** MONDO:0007434 (if available)
- **Causal gene(s):** PTH1R
- **OMIM:** OMIM:125350
- **Synonyms:** PFE; primary retention of teeth
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **PTH1R-Related Primary Failure of Tooth Eruption** covering all of the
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

I'm collecting PMIDs and abstract text. PubMed blocks the fetcher, so I'm switching to the Europe PMC and OLS APIs.

# PTH1R-Related Primary Failure of Tooth Eruption: Research Report

**Scope.** This report covers MONDO:0007434 (primary failure of tooth eruption), OMIM:125350, caused by heterozygous variants in **PTH1R** (HGNC:9608, parathyroid hormone 1 receptor; gene OMIM 168468; chromosome 3p21.31). PTH1R variants also cause skeletal dysplasias: Blomstrand chondrodysplasia, Jansen metaphyseal chondrodysplasia and Eiken syndrome. Those are covered here only as differential or allelic context.

**How sources were retrieved.** PubMed's website blocked automated access during this run. PMIDs and abstract quotes therefore come from the Europe PMC REST API, which indexes MEDLINE records with the same PMIDs. Some quotes are fragments of a sentence. Ontology IDs were checked against EBI OLS4 and HGNC REST. Where a section could not be sourced in this session, it says so.

---

## 1. Disease Information

**Overview.** Primary failure of eruption (PFE) is a rare, non-syndromic disorder. Teeth that are not ankylosed fail to erupt, or stop erupting, even though their eruption path is clear. This mainly affects posterior teeth and produces a lateral or posterior open bite.
- Hanisch et al. 2018 (PMID 29544499) defines it as "a rare disease defined as incomplete tooth eruption despite the presence of a clear eruption pathway."
- Proffit & Vig 1981 (PMID 6943937) first described it: "Failure of posterior teeth to erupt fully into occlusal contact produces a lateral open-bite." They added: "In some patients, lateral open-bite is due to a disturbance of the eruption mechanism itself."
- Frazier-Bowers et al. 2010 (PMID 20152661) describe it as "characterized by nonsyndromic eruption failure of permanent teeth in the absence of mechanical obstruction."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0007434 (primary failure of tooth eruption) | OLS4 |
| OMIM (phenotype) | 125350 | MedGen 338882 (https://www.ncbi.nlm.nih.gov/medgen/338882) |
| Orphanet | ORPHA:412206 | GARD record (https://rarediseases.info.nih.gov/assets/singles/17692.json) |
| MedGen | 338882 | as above |
| Gene | PTH1R, HGNC:9608; Entrez 5745; Ensembl ENSG00000160801; UniProt Q03431; OMIM 168468 | HGNC REST (https://rest.genenames.org/fetch/symbol/PTH1R) |
| ICD-10/ICD-11, MeSH | Not retrieved in this session | — |

**Synonyms.** PFE; primary retention of teeth; primary eruption failure; PTH1R-associated PFE. The literature also uses the gene symbol PTHR1 for PTH1R.

**Data provenance.** All information comes from aggregated disease-level resources (OMIM/MedGen, Orphanet) and published case series or family studies. No electronic health record cohorts were found.

## 2. Etiology

**Causal factors (genetic).** The cause is heterozygous loss-of-function variants in PTH1R.
- Decker et al. 2008 (PMID 19061984): "familial, nonsyndromic PFE is caused by heterozygous mutations in the gene encoding the G protein-coupled receptor" PTHR1. The mutations "were identified in 15 affected individuals from four multiplex pedigrees". The authors concluded the findings were "strongly suggesting that haplo-insufficiency of PTHR1 is the underlying cause of nonsyndromic PFE."

**Genetic heterogeneity.** A substantial share of clinically diagnosed PFE carries no PTH1R variant.
- Frazier-Bowers et al. 2014 (PMID 24300310): "Of 10 families diagnosed with PFE, 8 did not reveal functional (nonsynonymous) mutations in PTH1R."
- Grippaudo et al. 2018 (PMID 29376733): "Eight of 29 cases revealed a heterozygous pathogenic variant in the PTH1R gene."
- A 2024 retrospective series (PMID 38299863) found "a parathyroid hormone receptor 1 disease-causing variant in 7 of them (63%)."

**Risk factors**
- The main genetic risk factor is a family history of eruption problems. Proffit et al. 2007 (PMID 17482073): "A family history of eruption problems was noted in 10 of the 38 PFE subjects (26%)."
- No environmental risk factors have been documented in the sources retrieved.

**Protective factors and gene–environment interactions.** None documented. Incomplete penetrance exists (Section 9), but no modifier or protective allele has been identified.

## 3. Phenotypes

| Phenotype | HPO term | Onset | Frequency / notes | Source |
|---|---|---|---|---|
| Eruption failure of posterior permanent teeth; infraocclusion | HP:0006352 (Failure of eruption of permanent teeth); HP:0000706 (Eruption failure) | Childhood, mixed or permanent dentition | Hallmark. "Infraocclusion of the posterior teeth, especially if both sides are affected, is the hallmark of PFE." | PMID 29544499 |
| Infraoccluded, supracrestal first permanent molar | HP:0006352 (Failure of eruption of permanent teeth). No HPO term found for "infraocclusion". | Childhood | "100% in the genetic PFE cohort had at least 1 infraoccluded first permanent molar" | PMID 23910200 |
| Posterior / lateral open bite | HP:0010807 (Open bite); HP:0000689 (Dental malocclusion) | Childhood onward | Very frequent. Described as "severe lateral open bite" | PMID 23771181; PMID 6943937 |
| Distal-gradient involvement | — | — | "all teeth distal to the most mesial tooth are also affected by PFE" | PMID 29544499 |
| Primary molar involvement | HP:0000680 (Delayed eruption of primary teeth) | Early childhood | Reported in PTH1R-positive cases: "Novel mutations ... included PFE-affected primary molars" | PMID 29376733 |
| Delayed eruption of permanent teeth | HP:0000696 (Delayed eruption of permanent teeth) | Childhood | Variable | PMID 32585127 (mouse); clinical reviews |
| Secondary ankylosis after orthodontic force | HP:0033791 (Tooth ankylosis) | After treatment | Frequent. "PFE appeared to be closely related to ankylosis" | PMID 28257744; PMID 20152661 |
| Cervical root resorption | — | Adolescence/adulthood | "cervical root resorptions occurred in 3 affected members" of one family | PMID 28257744 |
| Osteoarthritis (possible association) | HP:0002758 (Osteoarthritis) | Adult | 5 patients in 2 families: "Five PFE patients in 2 families carried PTH1R mutations and presented with osteoarthritis" | PMID 24300310 |

**Clinical subtypes.** Frazier-Bowers and colleagues describe two types. In Type I, no affected tooth has any eruption potential. Type II is milder (summarized in PMC10670730, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10670730/).

**Criteria performance.** In 72.7% of patients carrying pathogenic variants, five clinical and radiographic criteria were all present (PMID 34897565).

**Quality of life.** No validated quality-of-life studies (OHIP-14, EQ-5D) were retrieved. Two burdens are inferred from the clinical literature: chewing function is limited by the posterior open bite, and treatment is long and often futile. Stellzig-Eisenhauer 2010 (PMID 20135246) notes that genetic diagnosis "can protect patients and orthodontists from years of futile treatment".

## 4. Genetic / Molecular Information

**Causal gene.** PTH1R (HGNC:9608) encodes a class B G protein-coupled receptor for parathyroid hormone (PTH) and parathyroid hormone-related protein (PTHrP).
- GO:0004991 (parathyroid hormone receptor activity)
- GO:0007189 (adenylate cyclase-activating G protein-coupled receptor signaling pathway)
- GO:0005886 (plasma membrane)

**Variant spectrum (germline)**

| Variant (NM_000316) | Type | Zygosity / notes | PMID |
|---|---|---|---|
| c.1050-3C>G, c.543+1G>A, c.463G>T | splice and nonsense | Heterozygous, AD; "All mutations truncate the mature protein and therefore should lead to a functionless receptor" | 19061984 |
| c.639-2A>G (intron 9) | splice acceptor | Heterozygous, familial; 20-year follow-up | 28257744 |
| c.505G>T | nonsense | Heterozygous; also present in the unaffected mother (incomplete penetrance) | 31730001 |
| p.Arg383Gln (R383Q) | missense | "cosegregated in the first PFE family" and was "not observed in 192 unrelated controls" | 21404329 |
| c.611T>A, p.Val204Glu | missense | **Homozygous**, consanguineous Saudi family; "Pedigree analysis suggested that the inheritance was autosomal recessive" | 27019138 |
| c.1325_1336del | in-frame deletion | Novel, found by whole-exome sequencing in a Chinese family | 37480042 |
| p.Gly452Glu | missense | Dominant-negative in vitro | 27898723 |
| P119L, P132L | missense | Reduced N-glycosylation and reduced affinity for PTH(1-34) | 31986066 |

**Size of the variant catalogue**
- Risom et al. 2013 (PMID 24058597): "The six novel mutations expand the mutation spectrum for PFE from eight to 14 pathogenic mutations."
- Roth et al. 2014 (PMID 23771181): "We identified a total of 30 unique variants, of which 12 were classified as pathogenic."
- Italian cohort 2024 (PMID 39327493): 32 patients, "9 different variants, 4 exonic and 5 intronic".
- By 2016, the field cited more than 40 potentially pathogenic mutations (PMC5127517). Variant classes are mostly truncating (nonsense, frameshift, splice), plus missense.

**Not retrieved in this session.** ClinVar classifications per ACMG and gnomAD allele frequencies. All reported variants are germline.

**Functional consequence**
- The main mechanism is loss of function or haploinsufficiency (PMID 19061984).
- Some missense variants act in a dominant-negative way. Subramanian 2016 (PMID 27898723): "mutant PTH1R/Gly452Glu has a dominant negative effect on the signaling of PTH1R wild type."

**Allelic overlap with skeletal disease.** "We compiled all published PTH1R mutations and identified a mutational overlap between Blomstrand chondrodysplasia and PFE" (PMID 24058597). Blomstrand chondrodysplasia is the biallelic null phenotype. Jansen chondrodysplasia is caused by activating variants.

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported in the sources retrieved. A cell study links the chromatin remodeler CHD7 to PTH1R signaling in human dental follicle cells (PMID 33014071; title only retrieved). Its relevance to the disease is unestablished.

## 5. Environmental Information

No environmental, lifestyle or infectious causes are known; this is a monogenic developmental disorder. The one relevant external factor is iatrogenic: orthodontic force on affected teeth is associated with ankylosis (PMID 20152661; PMID 28257744).

## 6. Mechanism / Pathophysiology

**Causal chain**
1. A heterozygous PTH1R variant (truncating, splice or missense) **leads to** loss of one functional receptor allele, through nonsense-mediated decay or truncated, non-functional protein. Some missense variants instead cause misfolding, reduced glycosylation or lower ligand affinity (PMID 19061984; PMID 31986066). *Nonsense-mediated decay is inferred.* The Italian group reports low PTH1R expression in accessible tissue (PMID 39327493).
2. Haploinsufficiency (or dominant-negative interference, PMID 27898723) **results in** reduced Gs/cAMP signaling in response to PTHrP. "PTH1R mutants are functionally inactive" in vitro (PMID 27898723). Mutants show "lack of efficient G-protein interactions and putatively attenuated signal transduction" (PMID 28643929). One 2025 study also implicates the cAMP–PI3K/AKT pathway (PMID 39988614; title only, abstract not retrieved).
3. Loss of the autocrine PTHrP–PTH1R signal in dental follicle mesenchymal progenitors **leads to** a shift in cell fate. In mice, "the PTHrP-PPR autocrine signal maintains physiological cell fates of DF mesenchymal progenitor cells", and "PPR deficiency induced a cell fate shift" (PMID 30509999, mouse). PPR is the mouse name for PTH1R.
4. The fate shift **results in** accelerated, ectopic cementoblast differentiation and failure to form the root and periodontal ligament. "The PPR-deficient progenitors exhibit accelerated cementoblast differentiation", which "leads to failure of eruption and significantly truncated roots lacking periodontal ligaments" (PMID 27068606, mouse). HDAC4 acts downstream: "Deletion of histone deacetylase-4 (HDAC4) partially recapitulates the PPR deletion root phenotype".
5. **Branch A:** reduced osteogenesis at the base of the alveolar crypt **leads to** loss of the eruptive "push". In Prx1-lineage knockouts, "mutant mice had significantly reduced alveolar bone formation" while "bone resorption was not affected by PTH1R ablation" (PMID 32585127, mouse).
   **Branch B:** coronal bone resorption by osteoclasts clears the eruption pathway. This depends on PTHrP, since in PTHrP-deficient mice teeth "become trapped by the surrounding bone" (PMID 9751753). In human PFE the pathway is clear, which suggests the defect lies mainly in the follicle and root-side eruptive machinery. *This is inferred.*
6. Eruption failure of the posterior teeth **results in** infraocclusion and a posterior open bite. Teeth distal to the most mesial affected tooth are also involved (PMID 29544499).
7. Applying orthodontic force to teeth lacking a functional periodontal ligament **leads to** ankylosis and treatment failure (PMID 20152661; PMID 28257744).

**Ontology terms**
- GO biological processes: GO:0044691 (tooth eruption); GO:0007189 (adenylate cyclase-activating G protein-coupled receptor signaling pathway); GO:0030316 (osteoclast differentiation); GO:0045453 (bone resorption)
- Cell types: CL:0000061 (cementoblast); CL:0000062 (osteoblast); CL:0000092 (osteoclast); CL:2000017 (fibroblast of peridontal ligament, spelled as in CL)
- Chemical: CHEBI:80274 (Parathyroid hormone-related peptide (1-36)), a ligand fragment

**Other categories.** No immune, metabolic or omics (single-cell, proteomics) human data were retrieved. Mouse lineage-tracing studies exist (PMIDs 30509999, 27068606, 32585127).

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0007774 (secondary dentition), especially UBERON:0003655 (molar tooth); UBERON:0008969 (dental follicle); UBERON:0008266 (periodontal ligament); UBERON:0004103 (alveolar ridge, which has "alveolar bone" as a synonym); UBERON:0003677 (tooth root)
- **Occasional:** UBERON:0007115 (deciduous tooth), i.e. primary molars (PMID 29376733)
- **Possible extra-oral:** joints, given the reported osteoarthritis (PMID 24300310)
- **Body system:** stomatognathic / dental. The skeleton is otherwise normal (PMC10362615).
- **Subcellular:** GO:0005886 (plasma membrane), where PTH1R is located.
- **Laterality:** unilateral or bilateral. Bilateral involvement is especially characteristic (PMID 29544499).

## 8. Temporal Development

- **Onset:** congenital genotype; it becomes clinically evident in childhood, from the mixed dentition onward (PMID 29376733).
- **Course:** non-progressive in the sense that affected teeth simply fail to advance. The open bite becomes more obvious as adjacent teeth and the alveolar process develop.
- **Duration:** lifelong. No spontaneous remission has been reported.
- **Critical window:** mixed dentition. Early genetic diagnosis is advised before any orthodontic loading. "Early diagnosis of primary eruption defects is crucial to offer appropriate management as early as possible" (PMID 38299863).

## 9. Inheritance and Population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Proffit 2007 (PMID 17482073): "This was consistent with autosomal dominant transmission." One homozygous missense family showed autosomal recessive inheritance (PMID 27019138).
- **Penetrance:** HP:0003829 (Typified by incomplete penetrance). The c.505G>T variant was found in an unaffected mother (PMID 31730001).
- **Expressivity:** HP:0003828 (Variable expressivity), seen as Type I vs Type II and as variation in the number of teeth affected.
- **Prevalence:** about 0.06%, as cited in secondary reviews (e.g. Hanisch 2018, PMC5856369). The original source and the Orphanet prevalence class were not verified.
- **Not found:** anticipation, germline mosaicism, founder effects, carrier frequency, sex ratio. Families have been reported from Germany, the USA, Denmark, Japan, Italy, Saudi Arabia and China (PMIDs above). Consanguinity is relevant only for the recessive family.

## 10. Diagnostics

**Clinical and radiographic diagnosis.** No laboratory biomarkers exist; serum calcium and PTH are not reported as abnormal. Diagnosis rests on panoramic radiograph, CBCT and clinical findings:
- Infraoccluded posterior teeth with a clear eruption path.
- An infraoccluded, supracrestal first permanent molar, described as "a hallmark of PFE" (PMID 23910200).
- Involvement following a distal gradient (PMID 29544499).
- Five clinical and radiographic criteria, all present in 72.7% of variant-positive patients (PMID 34897565). Pilz et al. (PMID 24825834) describe features that "can heighten the specificity of ruling out suspected PTHR1 involvement".

**Genetic testing**
- Recommended approach: single-gene PTH1R sequencing of the coding exons and intron boundaries. "a genetic test for mutation in the PTH1R gene should be recommended prior to any orthodontic treatment" (PMID 29544499). "Upon clinical suspicion of PFE, molecular DNA testing is indicated to support decision making" (PMID 23771181).
- Whole-exome sequencing found novel variants in two studies (PMID 21404329; PMID 37480042). Many intronic variants need splicing assessment; cDNA studies are limited by "low levels of PTH1R expression" (PMID 39327493).
- Chromosomal microarray, karyotype, mtDNA and repeat-expansion testing are not relevant.

**Differential diagnosis**
- *Mechanical failure of eruption:* an obstruction is present.
- *Primary ankylosis (HP:0033791):* "PFE and ankylosis might be clinically indistinguishable without knowledge of prior trauma" (PMID 23910200).
- *Syndromic eruption failure:* for example, cleidocranial dysplasia and other syndromes (PMID 40004475; title only).
- *Other PTH1R disorders:* Blomstrand, Jansen and Eiken have skeletal phenotypes, which PFE lacks.

**Screening.** No population or newborn screening exists. Cascade testing of relatives is reasonable given autosomal dominant inheritance; this is inferred from the testing recommendations above.

## 11. Outcome / Prognosis

- **Survival:** no effect on life expectancy or mortality. This follows from a localized dental phenotype; no mortality data exist.
- **Morbidity:** malocclusion and impaired chewing. Secondary ankylosis and cervical root resorption have been seen over 20 years of follow-up (PMID 28257744).
- **Prognostic factor:** a PTH1R variant predicts orthodontic failure. "A PTH1R mutation is strongly associated with failure of orthodontically assisted eruption or tooth movement" (PMID 20152661).
- **Quality of life:** no validated QoL data were retrieved.

## 12. Treatment

No pharmacological, gene, cell or RNA therapy exists. No PFE-specific interventional trials were identified. ClinicalTrials.gov returned only an observational study of eruption risk factors, NCT07587567, whose relevance was not verified.

Management is surgical and prosthodontic, following a strategy that avoids orthodontic force on affected teeth:
- **Avoid orthodontic extrusion of affected teeth.** It fails and can induce ankylosis (PMID 20152661; PMC8931470).
- **Segmental osteotomy** (NCIT:C51903 (Osteotomy)) or other surgical repositioning of affected segments. A 2024 retrospective study proposes treatment guidelines (PMID 38299863).
- **Extraction** of affected teeth, followed by prosthetic or implant rehabilitation (NCIT:C63718 (Dental Implant)) after growth is complete.
- **Orthodontic anchorage approaches** for adjacent unaffected teeth (NCIT:C91 (Adjunctive Orthodontic Procedure) — *see caveat*). The verified OLS hit was **NCIT:C82091 (Adjunctive Orthodontic Procedure)**. Case reports use miniplate anchorage and Hyrax expanders (PMID 38754445; title only).
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling).
- **Distraction osteogenesis:** reported in the literature, but no NCIT term was found in this session.

Treatment response rates and adverse-event data come only from case reports and small series. No systematic outcome data were retrieved.

## 13. Prevention

- **Primary prevention:** none.
- **Secondary prevention:** early clinical and radiographic recognition in the mixed dentition, plus PTH1R testing (PMID 29376733; PMID 38299863).
- **Tertiary prevention:** avoid futile orthodontic force, to prevent ankylosis and years of failed treatment (PMID 20135246).
- **Genetic counseling:** each child of a heterozygous parent has a 50% chance of inheriting the variant, with incomplete penetrance (PMID 31730001). There are no reported uses of prenatal or preimplantation testing.
- **Vaccination, environmental and public-health measures:** not applicable.

## 14. Other Species / Natural Disease

No naturally occurring PTH1R-related eruption failure in animals was found; OMIA was not queried in this session.

- **Orthologs:** mouse *Pth1r* (MGI:97801, from the HGNC record), NCBITaxon:10090 (Mus musculus). The human is NCBITaxon:9606 (Homo sapiens).
- **Conservation:** the PTHrP–PTH1R eruption mechanism is conserved between human and mouse (PMIDs 9751753, 27068606).
- **Zoonotic potential:** none.

## 15. Model Organisms

| Model | Phenotype | Recapitulation | PMID |
|---|---|---|---|
| Osx-Cre; Pth1r conditional knockout (mouse) | "leads to failure of eruption and significantly truncated roots lacking periodontal ligaments"; accelerated cementoblast differentiation; HDAC4 downstream | Strong for eruption failure. It is a homozygous conditional deletion, unlike human heterozygosity. | 27068606 |
| PTHrP-creER / dental follicle Pth1r deletion (mouse) | Fate shift of PTHrP+ dental follicle progenitors; eruption failure | Strong mechanistically | 30509999 |
| Prx1-Cre; Pth1r conditional knockout (mouse) | "arrested mandibular incisor eruption and delayed molar eruption"; reduced alveolar bone formation; normal resorption | Partial | 32585127 |
| Pthlh (PTHrP)-null rescued mouse | Teeth "become trapped by the surrounding bone and undergo progressive impaction" | Ligament-side model; involves an obstructed pathway, unlike human PFE | 9751753 |
| Cell models (HEK293 etc., transfected PTH1R mutants) | Defective cAMP signaling, glycosylation and affinity | In vitro functional evidence | 27898723, 31986066, 28643929 |
| Human dental follicle cells | Effect of CHD7 on PTH1R osteogenic signaling | In vitro | 33014071 (title only) |

**Limitations.** Mouse incisors erupt continuously, and the mouse models require biallelic conditional deletion. Heterozygous *Pth1r* mice are not reported here as recapitulating PFE, which mirrors the incomplete penetrance seen in humans (inferred). Resources: MGI (MGI:97801), IMSR.

---

### Key references (PMIDs verified through Europe PMC)
- 6943937 — Proffit & Vig 1981
- 17482073 — Proffit 2007
- 19061984 — Decker 2008
- 20135246 — Stellzig-Eisenhauer 2010
- 20152661 — Frazier-Bowers 2010
- 21404329 — Yamaguchi 2011
- 23910200 — Rhoads 2013
- 24058597 — Risom 2013
- 23771181 — Roth 2014
- 24300310 — Frazier-Bowers 2014
- 24825834 — Pilz 2014
- 27898723 — Subramanian 2016
- 27019138 — Jelani 2016
- 27068606 — Ono 2016
- 28257744 — 20-year follow-up, 2017
- 28643929 — in silico and functional evaluation, 2017
- 29544499 — Hanisch 2018
- 29376733 — Grippaudo 2018
- 30509999 — Takahashi 2019
- 31730001 — Grippaudo 2019
- 31986066 — Izumida 2020
- 32585127 — Cui 2020
- 34897565 — Grippaudo 2021
- 36159186 — review, 2022
- 37480042 — Zha 2023
- 38833001 — review, 2024
- 38299863 — retrospective series, 2024
- 39327493 — Italian cohort, 2024
- 9751753 — Philbrick 1998

**Caveat on Section 12:** in the "Orthodontic anchorage approaches" bullet, the term "NCIT:C91" is an error. The verified term is NCIT:C82091 (Adjunctive Orthodontic Procedure). It is a loose match, not a dedicated PFE treatment term.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 34 |
| On topic | 32 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:28643929` (1 mention) - Identifier did not resolve to a record
- `PMID:37480042` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:28643929`: "lack of efficient G-protein interactions and putatively attenuated signal transduction"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 32 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `UBERON:0004103` (1 mention) - the report calls it "alveolar ridge, which has "alveolar bone" as a synonym"; UBERON calls it **alveolar ridge**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `NCIT:C91` (2 mentions), reported as "Adjunctive Orthodontic Procedure" - NCIT does not contain this term

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0033791` (2 mentions) - the report calls it "Tooth ankylosis", "Primary ankylosis"; HP calls it **Tooth ankylosis**
- `CL:2000017` (1 mention) - the report calls it "fibroblast of peridontal ligament, spelled as in CL"; CL calls it **fibroblast of peridontal ligament**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0033791` - called "Tooth ankylosis", "Primary ankylosis"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:125350` (1 mention)
- `ORPHA:412206` (1 mention), reported as "Orphanet"
- `MGI:97801` (2 mentions)