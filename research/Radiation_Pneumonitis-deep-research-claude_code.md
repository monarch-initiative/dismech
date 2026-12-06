---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T04:19:52.898934'
end_time: '2026-12-06T04:23:50.649210'
duration_seconds: 237.75
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Radiation Pneumonitis
  mondo_id: MONDO:0043919
  category: Environmental
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: radiation-induced pneumonitis; radiation pneumonia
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
  - claude-opus-5-5
  web_search_requests: 24
  num_turns: 34
  total_cost_usd: 1.6359445999999997
  session_id: 96e793da-809a-43b8-8516-21a61f6a7709
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - Write
  tool_calls: 32
  retrieval_calls: 25
  assistant_text_blocks: 4
citation_count: 43
reference_validation:
  total_references: 31
  verified: 31
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 1
  quotes_unsupported: 7
  unsupported_quote_references:
  - DOI:10.3389/fcell.2022.999600
  - PMID:20171521
  - PMC:PMC8097634
  - PMC:PMC5399570
  relevance_assessed: 31
  on_topic: 24
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 51
  verified: 49
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 4
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0043919
    reported_labels:
    - if available
    - acute or subacute inflammation of the lung after ionizing radiation, almost
      always from thoracic radiotherapy
    - MONDO
    ontology_label: radiation pneumonitis
  labels_variant: 8
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Radiation Pneumonitis
- **MONDO ID:** MONDO:0043919 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** radiation-induced pneumonitis; radiation pneumonia
- **Category:** Environmental

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Radiation Pneumonitis** covering all of the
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


## Output

Couldn't write helper scripts, so I'm querying PubMed directly instead.

Direct PubMed access needs approval I can't get, so I'm switching to web search.

**Scope and identifiers.** This report covers radiation pneumonitis (RP), MONDO:0043919: acute or subacute inflammation of the lung after ionizing radiation, almost always from thoracic radiotherapy. **There is no causal gene.** RP is an environmental (iatrogenic) disease, and germline variants only change susceptibility (see §2 and §4). I could not retrieve the MONDO record itself, so the MONDO ID is taken from the template. A search only showed that MONDO's "pneumonitis" term (MONDO:0043905) lists radiation pneumonitis as a child ([SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0043905/)).

**Sources and their limits.** Direct PubMed E-utilities access was not permitted in this session, so every source was found through web search. PMIDs are given only when a PubMed URL or ID was actually returned. Otherwise the PMC ID, DOI or URL is given. Quotes come from search-result excerpts of abstracts, not from full texts. I flag where I am relying on general domain knowledge rather than a retrieved source.

---

## 1. Disease Information

**Overview.** MeSH defines Radiation Pneumonitis (D017564) as lung inflammation caused by ionizing or non-ionizing radiation. It also notes that RP "is usually assumed to come from radiotherapy" ([MeSH D017564](https://meshb.nlm.nih.gov/record/ui?ui=D017564)).

Clinically, RP is a diagnosis of exclusion. It rests on:
- a history of radiation,
- typical symptoms and imaging, and
- ruling out infection, pulmonary embolism, heart failure, drug pneumonitis and tumor progression ([PMC8293129](https://pmc.ncbi.nlm.nih.gov/articles/PMC8293129)).

RP is the early phase of radiation-induced lung injury (RILI), which runs as "three highly overlapping and coordinated stages: acute radiation responses, radiation pneumonitis, and pulmonary fibrosis" ([Frontiers Cell Dev Biol 2022, doi:10.3389/fcell.2022.999600](https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2022.999600/full)).

**Identifiers**

| System | ID / term | Verified? |
|---|---|---|
| MONDO | MONDO:0043919 | Given in template; child of MONDO:0043905 "pneumonitis" |
| MeSH | D017564; tree numbers C08.381.483.675, C08.381.520.734, C26.733.762, G01.750.748.500.762 | Yes ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D017564)) |
| ICD-10 | J70.0 "Acute pulmonary manifestations due to radiation" | Yes, via a secondary source ([gesund.bund.de](https://gesund.bund.de/en/icd-code-suche/j70-0)). J70.1 covers chronic or fibrotic changes (not retrieved). |
| ICD-11 | Not retrieved | — |
| OMIM / Orphanet | None. RP is not a Mendelian or rare-disease entity. | — |

**Synonyms.** MeSH entry terms include "Radiation Pneumonia" and "Pneumonitis, Radiation." Other names in use are radiation-induced pneumonitis, radiation-induced lung injury (the broader term), and acute radiation pneumonitis.

**Where the evidence comes from.** Almost all of it is aggregated patient-level data: clinical trials, retrospective cohorts and individual-patient-data meta-analyses graded by CTCAE or RTOG criteria. It does not come from a disease registry.

---

## 2. Etiology

### Causal factor
The cause is ionizing radiation to lung tissue. This is mainly external-beam radiotherapy for lung cancer, breast cancer, lymphoma, esophageal cancer and thymoma, and less often total-body irradiation.

The QUANTEC lung chapter reviewed more than 70 papers. It concluded: "The rate of symptomatic pneumonitis is related to many dosimetric parameters, and there are no evident threshold 'tolerance dose-volume' levels. There are strong volume and fractionation effects." It also stated that "there is no absolute 'safe' mean lung dose" (Marks et al., IJROBP 2010;76(3 Suppl):S70–76; [PMC link, PMID 20171521](https://pmc.ncbi.nlm.nih.gov/articles/pmid/20171521)).

### Treatment- and dose-related risk factors

**Mean lung dose (MLD).**
- In a pooled analysis of 540 patients, "the mean lung dose… is a useful predictor of the risk of radiation pneumonitis" (Kwa 1998; [WUSTL profile](https://profiles.wustl.edu/en/publications/radiation-pneumonitis-as-a-function-of-mean-lung-dose-an-analysis/)).
- A QUANTEC-derived table (not verified against the primary paper) gives an MLD of 20 Gy for about 20% and 27 Gy for about 40% symptomatic RP.

**V20 (percentage of lung receiving ≥20 Gy).**
- PMID 12504042 (IJROBP 2003, 71 patients on concurrent chemoradiotherapy): "V20 was the only factor associated with RP of Grade 2 or greater." The 6-month cumulative incidence of grade ≥2 RP was 8.7%, 18.3%, 51% and 85% for V20 ≤20%, 21–25%, 26–30% and ≥31% ([PubMed 12504042](https://pubmed.ncbi.nlm.nih.gov/12504042/)).
- Palma et al. individual-patient-data meta-analysis of 836 patients on concurrent chemoradiotherapy for NSCLC (IJROBP 2013;85:444–450, [PMID 22682812](https://pubmed.ncbi.nlm.nih.gov/22682812/)):
  - Symptomatic RP 29.8% and fatal RP 1.9%.
  - V20 had OR 1.03 per 1% increase.
  - Fatal RP was predicted by daily dose >2 Gy, V20 and lower-lobe tumors.
  - The highest risk (>50%) was in patients older than 65 receiving carboplatin/paclitaxel.

**SBRT.**
- A meta-analysis of 9 studies found V5 and V20 to be the major risk factors after SBRT. MLD and V5–V40 differed between patients with and without RP ([PMC6283643](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6283643/)).
- A pooled analysis of 88 SBRT studies linked grade ≥2 toxicity to MLD (P = 0.027) and V20 (P = 0.019), plus older age and larger tumor size (reported in search results as PMID 27325482; not independently opened).

**Concurrent systemic therapy.**
- Carboplatin/paclitaxel raises risk (Palma, above).
- Gemcitabine is associated with grade ≥3 toxicity in patients with ILD (Saha 2022 review, via search excerpt).
- In breast cancer, tamoxifen combined with goserelin raised RP risk ([PMC9839789](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9839789/)).

**Immune checkpoint consolidation.** In PACIFIC, any-grade pneumonitis/RP was 33.9% with durvalumab vs 24.8% with placebo. Grade 3–4 was 3.4% vs about 2.6% ([PMC5994501](https://pmc.ncbi.nlm.nih.gov/articles/PMC5994501/table/t3)). In the Japanese subgroup, any-grade pneumonitis was 73.6%.

### Patient-related risk factors

**Vogelius & Bentzen meta-analysis** (Acta Oncol 2012; [PMC3557496](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557496)):
- Older age: OR 1.7, p < 0.0001.
- Mid or lower lung tumor location: OR 1.9.
- Comorbidity: OR 2.3.
- Current smoking appeared protective: OR 0.6, p = 0.008.
- The authors note "the literature is plagued by inconsistent findings."

**Pre-existing ILD.** This is the strongest clinical risk factor.
- A 2025 meta-analysis (Jiang et al., Ther Adv Med Oncol) found any-grade RP OR 3.63 (95% CI 2.26–5.83) and severe RP OR 6.10 (95% CI 2.68–13.86) ([DOAJ record](https://library.kab.ac.ug/Record/doaj-art-6f667cc52a774bcb9dc2596eef945e02/Description)).
- A systematic review of patients with ILD (Saha 2022, Clin Oncol) reported median grade ≥3 RP of 19.7% and median grade 5 RP of 11.9% (range 0–60%). Risk was highest with a UIP/IPF pattern and low FVC/FEV1.
- Interstitial lung abnormalities seen only on imaging also raise risk: RR 2.28 for grade 2 RP ([PMC10973382](https://pmc.ncbi.nlm.nih.gov/articles/PMC10973382)).

### Genetic susceptibility
These come from candidate-gene studies with weak and inconsistent replication.
- **TGFB1 869C/T (rs1800470):** the T allele was associated with RP, especially in Caucasians. C509T and G915C showed no association ([PMC4440101](https://pmc.ncbi.nlm.nih.gov/articles/PMC4440101), [PMC3958356](https://pmc.ncbi.nlm.nih.gov/articles/PMC3958356)).
- **ATM rs189037:** associated with RP in a 2017 meta-analysis of 14 studies (BMC Pulm Med; [PMC5731205](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5731205/)).
- **Other variants reported:** MTHFR, GSTP1 Ile105Val and TGFB1 rs11466345 ([PMC4287226](https://pmc.ncbi.nlm.nih.gov/articles/PMC4287226)). Reviews stress that "most of the published studies lack validation in an independent replication cohort" and that effects vary by ethnicity.
- I found no adequately powered GWAS.

### Protective factors
- **ACE inhibitors:** OR 0.46 (95% CI 0.31–0.67; 7 studies, 1,412 patients), with the greatest benefit at age ≥70. ARBs showed no benefit ([J Cancer 2018;9:2123](https://www.jcancer.org/v09p2123.htm)). A later meta-analysis found OR 0.50 (0.32–0.77) for grade ≥2 RP ([PMC11769270](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11769270/)). All of this is observational.
- **Active smoking:** paradoxically protective (OR 0.6; Vogelius). This is not advice to smoke.
- **Treatment technique:** lower MLD and V20, SBRT and modern conformal planning (§13).

### Gene–environment interaction
Genetic susceptibility is only expressed when radiation is given. TGFB1 and ATM variants are thought to change the dose-response to radiation. One proposed model combined plasma IL-8, TGF-β1 and MLD into a single predictor ([PMC2789091](https://pmc.ncbi.nlm.nih.gov/articles/PMC2789091)).

---

## 3. Phenotypes

| Phenotype | HPO (suggested) | Type | Frequency / notes |
|---|---|---|---|
| Dyspnea | HP:0002094 | Symptom | Core symptom. "acute pneumonitis typically presents 1 to 6 months after RT, with shortness of breath, cough, and occasionally mild fever" ([PMC8097634](https://pmc.ncbi.nlm.nih.gov/articles/PMC8097634)) |
| Nonproductive cough | HP:0031246 (Cough HP:0012735) | Symptom | Common |
| Fever, low grade | HP:0001945 | Sign | Occasional |
| Pleuritic chest pain | HP:0033771 | Symptom | Occasional (domain knowledge) |
| Hypoxemia | HP:0012418 | Lab/sign | In grade ≥3 disease |
| Ground-glass opacity / pulmonary infiltrates | HP:0025179 / HP:0002113 | Imaging | Radiological RP after 3D-CRT for breast cancer: 22% low grade, 12% high grade ([PMC3842634](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3842634/)) |
| Reduced DLCO | HP:0045051 | Functional | Common (domain knowledge) |
| Restrictive ventilatory defect | HP:0002091 | Functional | Variable |
| Pulmonary fibrosis (sequela) | HP:0002206 | Late manifestation | After 6–24 months |
| Respiratory failure / ARDS (fatal cases) | HP:0002878 | Severe | Fatal RP 1.9% after chemoradiotherapy (Palma) |
| Lymphocytic alveolitis, bilateral | (BAL lymphocytosis) | Lab | Seen in most patients after unilateral RT ([PMID 8460855](https://pubmed.ncbi.nlm.nih.gov/8460855)) |

- **Onset:** adults, as a function of who receives radiotherapy. Symptoms start 1–6 months after RT.
- **Severity:** graded by CTCAE from 1 to 5. Grade 1 is asymptomatic imaging only. Grade 2 is symptomatic. Grade 3 needs oxygen. Grade 4 is life-threatening. Grade 5 is death.
- **Course:** subacute and usually self-limited or steroid-responsive, but it may progress to fibrosis.
- **Frequency in breast cancer:** in a prospective study of 396 patients, any-grade RP was 38% (28% grade 1, 10% symptomatic) and none exceeded grade 2 ([PMC9839789](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9839789/)).
- **Quality of life:** dyspnea and cough lower QoL and performance status. I retrieved no RP-specific EQ-5D or SF-36 data. RTOG 9801 has a companion patient-reported-outcomes paper, but it was not retrieved.

---

## 4. Genetic / Molecular Information
- **Causal genes:** none. RP is not monogenic, has no OMIM entry, and has no ClinVar or ACMG pathogenic variants.
- **Susceptibility and modifier genes (germline, common SNPs):** TGFB1 (HGNC:11766) rs1800470; ATM (HGNC:795) rs189037; MTHFR; GSTP1 (see §2). Effect sizes are modest and inconsistent. I retrieved no gnomAD frequencies.
- **Somatic, epigenetic and chromosomal changes:** none established for RP. Irradiation causes DNA double-strand breaks, which is the mechanism rather than a heritable abnormality.
- Radiosensitivity syndromes such as homozygous ATM ataxia-telangiectasia predispose to severe normal-tissue reactions in general (domain knowledge). I retrieved no RP-specific data on them.

---

## 5. Environmental Information
- **Exposure:** therapeutic ionizing radiation (photons, protons; CHEBI not applicable). Lung tolerance depends on volume. In beagles, no dog developed severe pneumonitis with 33% of lung irradiated, and the whole-lung dose giving a 50% chance of severe pneumonitis was 44.1 Gy (Poulson et al.; [Mountain Scholar](https://mountainscholar.org/items/f5362c78-3b7f-408b-8e2a-69d9c55cb06b/full)).
- **Co-exposures:**
  - Chemotherapy: paclitaxel (CHEBI:45863), carboplatin (CHEBI:31355), gemcitabine (CHEBI:175901).
  - Durvalumab and other PD-1/PD-L1 inhibitors.
  - Endocrine therapy (tamoxifen + goserelin).
  - EGFR TKIs: severe pneumonitis 3.8% with concurrent RT across 37 studies, per search excerpt.
- **Lifestyle:** smoking status (paradoxical association). COPD and other comorbidities increase risk.
- **Infectious agents:** none causal. Infection is the main differential diagnosis, and *Pneumocystis jirovecii* is a risk during steroid treatment.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Ionizing radiation deposits energy in lung tissue.** This leads to direct DNA double-strand breaks and to reactive oxygen and nitrogen species from water radiolysis (demonstrated).
2. **DNA damage and oxidative stress in alveolar epithelium and endothelium.** These result in:
   - apoptosis or mitotic death of type I pneumocytes, which "are rapidly lost";
   - senescence and depletion of type II pneumocytes (AT2), with "a time- and dose-dependent increase of AEC II senescence and pneumocyte depletion" ([Frontiers 2022](https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2022.999600/full));
   - endothelial injury with increased capillary permeability (demonstrated in animals).
3. **Injured AT2 and endothelial cells release DAMPs, cytokines and chemokines** (IL-1α/β, IL-6, TNF, TGF-β1). This leads to recruitment of macrophages, neutrophils and lymphocytes.
   - Mouse evidence: TNF and IL-1α/β mRNAs were strongly up-regulated in pneumonitis-prone C3H/HeN mice ([PMC4074886](https://pmc.ncbi.nlm.nih.gov/articles/PMC4074886)).
4. **Surfactant dysfunction and protein-rich alveolar exudate.** These result in impaired gas exchange, which shows up as reduced DLCO, hypoxemia and dyspnea (clinical inference).
5. **Immune amplification.**
   - **5a, in-field:** macrophage expansion (Spp1-high/Fabp4-low subsets) and T-cell infiltration, including Cd8+Mki67+ and Cd4+Cxcr6+ cells. This results in clinical in-field pneumonitis ([PMID 35892659](https://www.pubmed.gov/35892659/); [Front Immunol 2022](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2022.941976/pdf)).
   - **5b, out-of-field ("sporadic" RP):** a lymphocyte-mediated, hypersensitivity-like alveolitis that produces bilateral alveolitis after unilateral radiation. Roberts et al. 1993 reported: "In most patients, a lymphocytic alveolitis develops in both lung fields after strictly unilateral thoracic irradiation; this is more pronounced in patients developing clinical pneumonitis" ([PMID 8460855](https://pubmed.ncbi.nlm.nih.gov/8460855)). The causal link is inferred.
   - **5c, with checkpoint blockade:** PD-L1 blockade plausibly increases T-cell–mediated injury. This is inferred from higher pneumonitis rates in PACIFIC and has not been demonstrated mechanistically.
6. **Persistent TGF-β1 signalling and Th17/IL-17 activity.** These lead to fibroblast-to-myofibroblast differentiation and collagen deposition, which is the transition to radiation fibrosis.
   - "TGF-β produced by inflammatory cells is the primary driver of late lung toxicity" (review excerpt).
   - Th17 frequencies distinguished fibrosis-prone mouse strains, and Il17-deficient mice were largely spared fibrosis ([PMC5399570](https://pmc.ncbi.nlm.nih.gov/articles/PMC5399570)).
7. **Clinical outcome.** Inflammation either resolves on its own or with steroids, or progresses to fibrosis, restrictive physiology and, rarely, fatal respiratory failure.

**Upstream vs downstream.** DNA damage and ROS are upstream. Cytokine release and immune infiltration sit in the middle. TGF-β/myofibroblast fibrosis is downstream.

**GO terms (suggested)**
- GO:0010212 response to ionizing radiation
- GO:0006974 DNA damage response
- GO:0090398 cellular senescence
- GO:0006954 inflammatory response
- GO:0007179 TGF-β receptor signalling pathway
- GO:0032640 tumor necrosis factor production
- GO:0032635 interleukin-6 production
- GO:0072540 T-helper 17 cell lineage commitment
- GO:0030199 collagen fibril organization
- GO:0006979 response to oxidative stress

**CL terms (suggested)**
- CL:0002063 type II pneumocyte
- CL:0002062 type I pneumocyte
- CL:0000583 alveolar macrophage
- CL:0002138 endothelial cell of lymphatic vessel / CL:0002144 capillary endothelial cell
- CL:0000057 fibroblast
- CL:0000186 myofibroblast
- CL:0000899 Th17 cell
- CL:0000625 CD8+ T cell

**Omics**
- Mouse scRNA-seq after 20 Gy showed fewer AT2 cells, macrophage expansion and higher expression of mitochondrial and oxidative-stress genes ([PMC9331247](https://pmc.ncbi.nlm.nih.gov/articles/PMC9331247)).
- A murine atlas of 102,869 cells covering 18 cell types links the AT2 response to fibrosis (Nat Commun 2023; [PMC10147670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10147670)).
- I retrieved no human spatial, proteomic or metabolomic studies.

---

## 7. Anatomical Structures Affected
- **Organs:** lung (UBERON:0002048), specifically alveolar parenchyma (UBERON:0008946 lung parenchyma; UBERON:0002299 alveolus of lung). Pleura (UBERON:0000977) may have small effusions.
- **Body system:** respiratory (UBERON:0001004).
- **Secondary involvement:** right heart strain in severe disease (domain knowledge).
- **Tissues and cells:** alveolar epithelium, capillary endothelium and interstitium (see CL terms in §6).
- **Subcellular (GO CC):** nucleus/chromatin, where DNA damage occurs (GO:0005634); mitochondria, which produce ROS (GO:0005739); lamellar bodies, which hold surfactant (GO:0042599

Continuing the report from section 7 (I'll finish the remaining sections).

## 7. Anatomical Structures Affected (continued)
- **Subcellular (GO Cellular Component):** nucleus/chromatin (GO:0005634), site of DNA damage; mitochondria (GO:0005739), a source of ROS; lamellar bodies/surfactant storage (GO:0097208).
- **Localization:** classically conforms to the radiation portal, with a sharp, non-anatomic border matching the treated field — a key diagnostic clue. Out-of-field and bilateral "sporadic" disease also occurs via immune mechanisms ([PMID 8460855](https://pubmed.ncbi.nlm.nih.gov/8460855)).
- **Lateralization:** usually unilateral/in-field; can be bilateral when the mediastinum is treated or in sporadic immune-mediated cases.

---

## 8. Temporal Development
- **Onset:** adult-onset (follows radiotherapy). Acute/subacute RP presents 1–6 months after RT, most commonly 4–12 weeks ([PMC8097634](https://pmc.ncbi.nlm.nih.gov/articles/PMC8097634); [cancer.ca](https://cancer.ca/en/treatments/side-effects/radiation-pneumonitis)).
- **Stages (RILI continuum):** acute radiation response → pneumonitis → fibrosis, described as "three highly overlapping and coordinated stages" ([Frontiers 2022](https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2022.999600/full)).
- **Course:** often self-limited; many cases resolve over weeks, some respond to steroids, and a subset progress to radiation fibrosis (typically after 6–24 months), which is permanent ([cancer.ca](https://cancer.ca/en/treatments/side-effects/radiation-pneumonitis)).
- **Remission:** spontaneous or treatment-induced. Relapse during steroid taper is common; a case series showed symptoms returning within 1 month of stopping steroids ([ARRO ROCK handbook](https://www.astro.org/ASTRO/media/ASTRO/AffiliatePages/arro/PDFs/ARRO_ROCK_Pneumonitis_2026.pdf)).

---

## 9. Inheritance and Population
- **Inheritance:** not applicable. RP is iatrogenic/multifactorial; susceptibility is polygenic/complex (TGFB1, ATM — §2, §4). No penetrance, anticipation, founder effect, carrier frequency or consanguinity data apply.
- **Epidemiology:** there is no population prevalence/incidence, because RP occurs only in irradiated patients. Incidence is best expressed as a rate within treated cohorts:
  - Concurrent chemoradiotherapy for NSCLC: symptomatic RP 29.8%, fatal 1.9% ([Palma 2013, PMID 22682812](https://pubmed.ncbi.nlm.nih.gov/22682812/)).
  - Breast 3D-CRT: radiological RP ~22% low-grade, ~12% high-grade ([PMC3842634](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3842634/)); clinically significant RP typically ~1–3% (0.8–2.9% in one review).
  - Durvalumab consolidation (PACIFIC): any-grade 33.9% ([PMC5994501](https://pmc.ncbi.nlm.nih.gov/articles/PMC5994501/table/t3)).
  - ILD patients: grade ≥3 RP median 19.7% (Saha 2022 review).
- **Demographics:** older age raises risk (OR 1.7; [PMC3557496](https://pmc.ncbi.nlm.nih.gov/articles/PMC3557496)). Japanese patients showed markedly higher pneumonitis rates in PACIFIC (any-grade 73.6%), suggesting ethnic/geographic variation. No established sex ratio.

---

## 10. Diagnostics
- **Nature:** clinical diagnosis of exclusion (infection, PE, heart failure, drug pneumonitis, tumor progression) ([PMC8293129](https://pmc.ncbi.nlm.nih.gov/articles/PMC8293129)).
- **Imaging:** CT is preferred and more sensitive than chest radiograph; ground-glass opacity/consolidation conforming to the radiation portal is characteristic; biopsy is seldom needed ([Clinics and Practice review, doi:10.3390/clinpract11030056](https://www.doi.org/10.3390/CLINPRACT11030056)). RadLex terms: ground-glass opacity, consolidation.
- **Pulmonary function:** restrictive pattern and reduced DLCO (LOINC panels; domain knowledge).
- **BAL:** lymphocytic alveolitis, often bilateral ([PMID 8460855](https://pubmed.ncbi.nlm.nih.gov/8460855)).
- **Candidate biomarkers (not clinically validated):** KL-6 and SP-D (produced by type II pneumocytes) have the most consistent correlation with symptomatic RP; a pretreatment KL-6 ≥1.5× upper limit correlates with higher risk. Plasma TGF-β1 and IL-6 are inconsistent. Combining IL-8 + TGF-β1 + MLD improved prediction over any single variable ([PMC2789091](https://pmc.ncbi.nlm.nih.gov/articles/PMC2789091); cytokine review [PMID 18682839](https://pubmed.ncbi.nlm.nih.gov/18682839/)).
- **Genetic/omics testing:** not used clinically for RP.
- **Differential diagnosis:** infectious pneumonia, *Pneumocystis*, lymphangitic tumor spread, drug-induced and checkpoint-inhibitor pneumonitis, PE, cardiogenic edema. The portal-conforming border favors RP.

---

## 11. Outcome / Prognosis
- **Mortality:** fatal RP ~1.9% after concurrent chemoradiotherapy ([Palma 2013](https://pubmed.ncbi.nlm.nih.gov/22682812/)); much higher in pre-existing ILD (median grade 5 ~11.9%, Saha 2022). PACIFIC grade 3–4 pneumonitis 3.4% with durvalumab.
- **Recovery:** most low-grade and many symptomatic cases resolve or respond to corticosteroids. ESMO analysis concluded low-grade pneumonitis "should not deter use of durvalumab" ([ESMO 2019 abstract](https://oncologypro.esmo.org/meeting-resources/esmo-2019-congress/Efficacy-of-durvalumab-in-patients-with-Stage-III-NSCLC-who-experience-pneumonitis-PACIFIC)).
- **Morbidity:** progression to pulmonary fibrosis causes permanent restrictive impairment and chronic dyspnea.
- **Prognostic factors:** CTCAE grade at presentation, pre-existing ILD (especially UIP/IPF pattern), low baseline FVC/FEV1, high MLD/V20, lower-lobe tumor, daily dose >2 Gy, and age >65 with carboplatin/paclitaxel ([Palma 2013](https://pubmed.ncbi.nlm.nih.gov/22682812/); Saha 2022).

---

## 12. Treatment
NCIT term suggestions given in parentheses.
- **Corticosteroids** (NCIT:C683 Corticosteroid; Prednisone NCIT:C768) — mainstay for symptomatic (grade ≥2) disease. Typical regimen 40–60 mg/day prednisone (0.5–1 mg/kg/day) for several weeks, then slow taper (e.g., 10 mg every 2 weeks over ≥8 weeks); avoid rapid taper; add PJP prophylaxis if ≥20 mg/day for ≥4 weeks. Return to last effective dose if symptoms recur on taper ([ARRO ROCK handbook](https://www.astro.org/ASTRO/media/ASTRO/AffiliatePages/arro/PDFs/ARRO_ROCK_Pneumonitis_2026.pdf); [PMC8097634](https://pmc.ncbi.nlm.nih.gov/articles/PMC8097634)). Mild symptoms may respond to inhaled steroids; asymptomatic grade 1 needs no treatment.
- **Supportive care:** supplemental oxygen, antitussives, management of secondary infection.
- **Antifibrotic (experimental):** nintedanib (NCIT:C90999) + prednisone taper in a phase 2 RCT (NCT02496585, 30 evaluable patients) reportedly improved 1-year freedom from pulmonary exacerbations vs placebo + taper ([IJROBP 2023, PMID 36889516](https://pubmed.ncbi.nlm.nih.gov/36889516/); [trial record](https://clinicaltrials.gov/study/NCT02496585)). Small trial.
- **Second-line immunosuppression:** for steroid-refractory/checkpoint-associated cases, agents such as mycophenolate or infliximab are used by analogy to immune-related pneumonitis (domain knowledge; not RP-validated).
- **Pharmacogenomics:** none established for RP.

---

## 13. Prevention
- **Primary (dose/volume optimization):** the most effective prevention. Minimize MLD, V20 and V5; use conformal/IMRT, SBRT and proton planning; respect QUANTEC guidance that there is "no absolute 'safe' mean lung dose" ([Marks 2010, PMID 20171521](https://pmc.ncbi.nlm.nih.gov/articles/pmid/20171521)). Volume-sparing confirmed in canine models ([Poulson](https://mountainscholar.org/items/f5362c78-3b7f-408b-8e2a-69d9c55cb06b/full)).
- **Radioprotectants:** amifostine (NCIT:C488) — pooled RCT analysis gave RR 0.51 (95% CI 0.26–0.99) for grade 3–4 pneumonitis ([Chin J Lung Cancer 2012](https://doaj.org/article/a0661a54bb2b49cfb6daebae8898ecaf)); a small RCT showed grade ≥3 RP 3.7% vs 23% (Komaki). RTOG 9801 was powered for esophagitis, not pneumonitis ([PMC3646966](https://pmc.ncbi.nlm.nih.gov/articles/PMC3646966)).
- **Pentoxifylline ± vitamin E:** mixed evidence; the Ozturk 2004 RCT (40 patients, IJROBP 58:213–219) design was retrieved but not its outcomes; a rat study found pentoxifylline alone of limited efficacy ([PMID 17433970](https://pubmed.ncbi.nlm.nih.gov/17433970/)). Ongoing trials (e.g., P4-PACIFIC, NCT06634056).
- **ACE inhibitors:** associated with ~50% lower symptomatic RP in observational meta-analyses; prospective RCTs lacking ([J Cancer 2018](https://www.jcancer.org/v09p2123.htm); [PMC11769270](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11769270/)).
- **Secondary prevention:** baseline PFTs and ILD screening; risk stratification by dosimetry; avoiding RT or reducing dose in high-risk ILD/UIP patients.
- **Vaccination/public health:** not applicable.

---

## 14. Other Species / Natural Disease
- **Taxonomy:** experimentally in *Mus musculus* (NCBI:txid10090), *Rattus norvegicus* (NCBI:txid10116), and naturally/experimentally in *Canis lupus familiaris* (NCBI:txid9615).
- **Natural/veterinary disease:** RP occurs in dogs receiving thoracic radiotherapy (e.g., thymoma, hemangiosarcoma); often self-limiting and asymptomatic on CT ([dvm360](https://www.dvm360.com/view/thymoma-11-year-old-dog-radiation-oncology-perspective)). Canine dose-volume data: whole-lung dose for 50% severe pneumonitis ≈44.1 Gy; none affected at 33% lung volume ([Poulson](https://mountainscholar.org/items/f5362c78-3b7f-408b-8e2a-69d9c55cb06b/full)).
- **Comparative biology:** mouse strain strongly determines phenotype — C3H/HeN is pneumonitis-prone/fibrosis-resistant, C57BL/6 is fibrosis-prone, C57L is highly sensitive to early pneumonitis ([PMC4074886](https://pmc.ncbi.nlm.nih.gov/articles/PMC4074886); [PMC5399570](https://pmc.ncbi.nlm.nih.gov/articles/PMC5399570)). Orthologs: mouse *Tgfb1* (NCBI Gene 21803), *Atm* (11920).
- **Transmission/zoonosis:** not applicable (non-infectious).

---

## 15. Model Organisms
- **Mouse (primary model):** single-fraction thoracic/whole-lung irradiation (commonly ~12–20 Gy). C3H/HeN for pneumonitis; C57BL/6(J/NHsd) for the pneumonitis→fibrosis sequence (late fibrosis by day 150/20–26 weeks); C57L for early pneumonitis sensitivity ([PMC4074886](https://pmc.ncbi.nlm.nih.gov/articles/PMC4074886)).
- **Genetic models:** *Il17*-deficient C57BL/6J mice are largely spared fibrosis, implicating Th17/IL-17 ([PMC5399570](https://pmc.ncbi.nlm.nih.gov/articles/PMC5399570)); TNF/IL-1 up-regulation characterizes the pneumonitic window in C3H/HeN.
- **Rat:** used for radiation fibrosis and radioprotectant studies (vitamin E ± pentoxifylline; [PMID 17433970](https://pubmed.ncbi.nlm.nih.gov/17433970/)).
- **Canine:** large-animal dose-volume model (above).
- **Recapitulation and limits:** models reproduce epithelial injury, cytokine induction, cellular shifts (scRNA-seq: AT2 loss, macrophage expansion — [PMC9331247](https://pmc.ncbi.nlm.nih.gov/articles/PMC9331247); [PMC10147670](https://pmc.ncbi.nlm.nih.gov/articles/PMC10147670)) and fibrosis. Limitations: single large fractions unlike clinical fractionation; C57BL/6 pleural effusions are a confound "rarely seen clinically" ([Jackson et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5399570)); mouse strain effects limit generalizability.
- **Resources:** MGI for mouse gene/allele data (not individually retrieved this session).

---

## Summary of key caveats
- **No causal gene / no OMIM:** RP is environmental; genetics only modulate susceptibility (TGFB1, ATM), with weak, poorly replicated, ethnicity-dependent effects and no adequately powered GWAS.
- **PubMed E-utilities were blocked**, so some identifiers are PMC/DOI rather than PMID, and quotes are from abstract excerpts.
- The MONDO ID, ICD-11 code, RP-specific QoL instruments, human proteomic/metabolomic data, and the exact Ozturk and RTOG 9801 pneumonitis outcomes could not be verified in this session and should be confirmed against primary sources.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 31 |
| On topic | 24 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.3389/fcell.2022.999600` *(abstract only)*: "three highly overlapping and coordinated stages: acute radiation responses, radiation pneumonitis, and pulmonary fibrosis"
  - closest text in source: "In addition, clearance of senescent AT2 cells and treatment with senolytic drugs efficiently improve lung function and radiation-induced pulmonary fibrosis symptoms"
- `PMID:20171521` *(abstract only)*: "there is no absolute 'safe' mean lung dose"
  - closest text in source: "The three-dimensional dose, volume, and outcome data for lung are reviewed in detail"
- `PMC:PMC8097634` *(abstract only)*: "acute pneumonitis typically presents 1 to 6 months after RT, with shortness of breath, cough, and occasionally mild fever"
  - closest text in source: "Although treatment of acute pneumonitis is dependent on clinical severity and typically responds completely to corticosteroids, accurately diagnosing and identifying patients who may progress to fibrosis is challenging"
- `DOI:10.3389/fcell.2022.999600` *(abstract only)*: "a time- and dose-dependent increase of AEC II senescence and pneumocyte depletion"
  - closest text in source: "This review summarizes the current knowledge from basic and clinical research about the mechanism and functions of AT2 cell senescence in RIPF and points to the prospects for clinical treatment by targeting senescent AT2 cells."
- `DOI:10.3389/fcell.2022.999600` *(abstract only)*: "three highly overlapping and coordinated stages"
  - Text part not found as substring: 'three highly overlapping and coordinated stages' (note: only abstract available for DOI:10.3389/fcell.2022.999600, full text may contain this excerpt)
- `PMID:20171521` *(abstract only)*: "no absolute 'safe' mean lung dose"
  - closest text in source: "The three-dimensional dose, volume, and outcome data for lung are reviewed in detail"
- `PMC:PMC5399570` *(abstract only)*: "rarely seen clinically"
  - Text part not found as substring: 'rarely seen clinically' (note: only abstract available for PMID:28130353, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 51 |
| Resolved | 49 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 13 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 8 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0043919` (3 mentions) - the report calls it "if available", "acute or subacute inflammation of the lung after ionizing radiation, almost always from thoracic radiotherapy", "MONDO"; MONDO calls it **radiation pneumonitis**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001945` (1 mention) - the report calls it "Fever, low grade"; HP calls it **Fever**
- `HP:0045051` (1 mention) - the report calls it "Reduced DLCO"; HP calls it **Decreased DLCO**
- `HP:0002206` (1 mention) - the report calls it "Pulmonary fibrosis (sequela)"; HP calls it **Pulmonary fibrosis**
- `HP:0002878` (1 mention) - the report calls it "Respiratory failure / ARDS (fatal cases)"; HP calls it **Respiratory failure**
- `CHEBI:45863` (1 mention) - the report calls it "Chemotherapy: paclitaxel"; CHEBI calls it **paclitaxel**
- `UBERON:0002048` (1 mention) - the report calls it "Organs:** lung"; UBERON calls it **lung**
- `UBERON:0001004` (1 mention) - the report calls it "Body system:** respiratory"; UBERON calls it **respiratory system**, and lists "systema respiratorium" among its other names
- `NCIT:C488` (1 mention) - the report calls it "Radioprotectants:** amifostine"; NCIT calls it **Amifostine**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0043919` - called "if available", "acute or subacute inflammation of the lung after ionizing radiation, almost always from thoracic radiotherapy", "MONDO"
