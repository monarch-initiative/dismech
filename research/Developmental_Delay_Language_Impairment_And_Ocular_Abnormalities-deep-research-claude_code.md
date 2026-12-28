---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:50.880069'
end_time: '2026-12-24T08:41:41.079576'
duration_seconds: 470.2
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Developmental Delay, Language Impairment, and Ocular Abnormalities
  mondo_id: MONDO:0859324
  category: Mendelian
  causal_genes: ARPC4
  omim_id: OMIM:620141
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
  - claude-opus-4-8
  web_search_requests: 6
  num_turns: 17
  total_cost_usd: 1.5095088250000004
  session_id: ecf42533-5e41-410a-b8e6-2d1cd3994b33
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Read
  tool_calls: 54
  retrieval_calls: 52
  assistant_text_blocks: 8
citation_count: 14
reference_validation:
  total_references: 5
  verified: 4
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.2
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 1
  relevance_assessed: 4
  on_topic: 2
  unresolved_references:
  - DOI:10.1002/ajmg.a.63082
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 33
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 26
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: CL:0000540
    reported_labels:
    - neurons
    - "Tissue/cell level:** nervous tissue \u2014 **neurons"
    - neuron
    ontology_label: neuron
  labels_variant: 2
  not_configured: 3
  not_configured_terms:
  - OMIM:620141
  - MGI:1915339
  - EXT_ID:35047857
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Developmental Delay, Language Impairment, and Ocular Abnormalities
- **MONDO ID:** MONDO:0859324 (if available)
- **Causal gene(s):** ARPC4
- **OMIM:** OMIM:620141
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Developmental Delay, Language Impairment, and Ocular Abnormalities** covering all of the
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

I'll research this disease. Let me start by loading the search tools and running initial queries.

OMIM is blocked. Let me fetch the primary papers directly from PMC.

Both PMC and PubMed are blocked via fetch. Let me check the proxy README and try the NCBI E-utilities API instead.

Good — I have the core abstract and citations. Now let me get the full text for patient-level detail (the ocular findings especially) via the Europe PMC full-text XML API.

Excellent — I now have rich patient-level detail. Let me gather the remaining pieces: ClinVar classification, gene identifiers, ontology IDs, and model organism data.

I have strong clinical, genetic, and model data. Let me look up the key ontology term IDs precisely via the EBI Ontology Lookup Service so I don't guess them.

Let me confirm taxon and a few treatment (NCIT) term IDs, then I'll write the report.

I now have sufficient retrieved evidence to write the report. Note: OMIM's entry itself was inaccessible through the proxy, but I retrieved the full text of the primary paper and corroborating database records. Writing the report inline below.

---

# Research Report: Developmental Delay, Language Impairment, and Ocular Abnormalities (DEVLO)

**MONDO:0859324 (developmental delay, language impairment, and ocular abnormalities) · OMIM:620141 · causal gene ARPC4 (HGNC:707)**

> **Interpretation / scope note.** This report concerns the autosomal dominant neurodevelopmental disorder designated **DEVLO** (OMIM #620141, MONDO:0859324), caused by a recurrent heterozygous variant in **ARPC4** (actin related protein 2/3 complex subunit 4). The disease name emphasizes "ocular abnormalities," but the primary literature frames the core phenotype as **microcephaly + speech delay + motor delay**, with eye findings as a common accessory feature; I preserve that emphasis below. The entire disease concept rests on a very small evidence base: essentially one multi-family report plus one subsequent single-patient letter. **Retrieval limitation:** the OMIM entry and PubMed/PMC HTML pages were blocked by the environment's fetch proxy; I reconstructed content from the open-access full text of the defining paper via the Europe PMC full-text API, from Europe PMC/NCBI/MGI/IMPC/GeneCards database records, and from web search result summaries. Where a fact could not be independently retrieved, I say so.

**Primary sources retrieved:**
- Laboy Cintrón D, Muir AM, Scott A, McDonald M, Monaghan KG, Santiago-Sim T, Wentzensen IM, De Luca C, Italian Undiagnosed Diseases Network, Brancati F, Harris DJ, Goueli C, Stottmann R, Prada CE, Biderman Waberski M, Mefford HC. "A recurrent, de novo pathogenic variant in ARPC4 disrupts actin filament formation and causes microcephaly and speech delay." *HGG Advances* 2022 Jan 13;3(1):100072. **PMID 35047857**; PMCID PMC8756495; DOI 10.1016/j.xhgg.2021.100072. (Full text retrieved.) https://pmc.ncbi.nlm.nih.gov/articles/PMC8756495
- Kuroda Y, Kumaki T, Saito Y, Enomoto Y, Suzuki H, Takenouchi T, Kosaki K, Kurosawa K. "A novel variant of ARPC4-related neurodevelopmental disorder." *Am J Med Genet A* 2023 Mar;191(3):893–895. **PMID 36513617**; DOI 10.1002/ajmg.a.63082. (Citation + search-summary only; full text not retrievable in this session.) https://www.pubmed.gov/36513617/

---

## 1. Disease Information

**Overview.** DEVLO is a rare, autosomal dominant Mendelian neurodevelopmental disorder caused by a recurrent *de novo* missense variant in **ARPC4**, a core structural subunit of the Arp2/3 actin-nucleating complex. Its core features are **microcephaly, significant speech/language impairment, and mild motor delay**, frequently accompanied by **ocular abnormalities** (strabismus, cortical/cerebral visual impairment, cataract, refractive error) and variable intellectual disability and behavioral problems (Laboy Cintrón et al. 2022, PMID 35047857). The abstract states: *"We report seven affected individuals from six families with a recurrent, de novo variant in the ARPC4 gene"* and *"Core features in affected individuals include microcephaly, mild motor delays, and significant speech impairment."*

**Key identifiers.**
- **OMIM (phenotype):** 620141 (DEVELOPMENTAL DELAY, LANGUAGE IMPAIRMENT, AND OCULAR ABNORMALITIES; DEVLO) — autosomal dominant, mapped to 3p25 (OMIM entry not directly retrievable; corroborated by OMIM gene *604226* ARPC4 and by Radboudumc/Genomics England panel listings in search results).
- **OMIM (gene):** 604226 (ARPC4).
- **MONDO:** MONDO:0859324 (developmental delay, language impairment, and ocular abnormalities) — label confirmed via OLS4.
- **Orphanet:** No specific Orpha code was retrieved for this entity in this session (not confirmed).
- **ICD-10/ICD-11:** No disease-specific code; it would be captured under generic categories for developmental/intellectual disability (not independently retrieved — treat as not available).
- **MeSH:** No specific MeSH descriptor retrieved for DEVLO (not available).

**Synonyms / alternative names.** "DEVLO"; "ARPC4-related neurodevelopmental disorder" (used by Kuroda et al. 2023, PMID 36513617); descriptively, "ARPC4-related microcephaly and speech delay." The template records "not recorded" for synonyms; the above are usage-based.

**Information source type.** Aggregated from **individual patient data** reported in the primary literature (deep phenotyping of 7 individuals from 6 families via clinical exome sequencing and GeneMatcher-based cohort assembly), supplemented by **disease/gene-level database resources** (OMIM, GeneCards, MGI/IMPC, Europe PMC). It is not derived from a large registry or EHR cohort — the evidence base is small.

---

## 2. Etiology

**Disease causal factor — genetic (single recurrent variant).** DEVLO is caused by a **heterozygous, recurrent, *de novo* missense variant in ARPC4**: **c.472C>T (p.Arg158Cys), NM_005718.4** (hg19 chr3:g.9845668C>T) (PMID 35047857). All seven individuals in the defining cohort carried this identical variant and it arose *de novo* in each (with one exception explained by parental mosaicism — see §9). A second disease-causing allele at the same codon, **c.473G>A (p.Arg158His)**, was subsequently reported in a single patient (Kuroda et al. 2023, PMID 36513617, per search-summary; full text not retrieved), suggesting codon 158 is a mutational hotspot for this phenotype.

**Risk factors.**
- *Genetic:* The only established genetic cause is the codon-158 ARPC4 variant(s). No susceptibility loci or modifier genes are established. The variant is **absent from gnomAD v2.1.1 controls** (PMID 35047857), so it is not a population polymorphism.
- *Environmental / lifestyle / occupational:* None identified. As a *de novo* dominant disorder, there are no established environmental, dietary, occupational, or infectious contributors. The only identified non-genetic factor relevant to recurrence is **parental gonadal mosaicism** (see §9).
- *Advanced parental age:* A recognized general correlate of *de novo* variants, but **not specifically demonstrated** for ARPC4 (not available).

**Protective factors.** None identified (no protective alleles, dietary, or lifestyle factors described). Not applicable to a monogenic *de novo* disorder.

**Gene–environment interactions.** None reported (not available/not applicable).

---

## 3. Phenotypes

All phenotype frequencies below are from the 7-individual, 6-family cohort in **PMID 35047857** (Table 1 and main text). Given the tiny denominator, fractions are indicative, not epidemiological rates. Age of onset is **congenital/infantile** for the core features; the disorder is **static/non-progressive** (a developmental, not neurodegenerative, condition — no progression statement to the contrary was found).

| Phenotype | Type | Frequency (cohort) | Severity / notes | Suggested HPO term |
|---|---|---|---|---|
| Speech/language impairment | Clinical sign / developmental | **7/7 (all)** | Severe; many limited to 3-word phrases at 7–11 y; 2 nonverbal; ≥2 use AAC devices. *"Speech is significantly impacted in all affected individuals."* | HP:0000750 (Delayed speech and language development) |
| Motor delay | Clinical sign / developmental | **7/7 (all)**, noted by age 1 y | Mild–moderate; 5/7 walk independently; 2 non-ambulatory at report | HP:0001270 (Motor delay) |
| Microcephaly | Physical / growth | **6/7** | −2.1 to −5.0 SD; described as "primary microcephaly" in sib 1a; postnatal worsening in some | HP:0000252 (Microcephaly) |
| Intellectual disability / cognitive impairment | Clinical | Variable; only 1 formal IQ (52, individual 6); 3/4 school-aged need special education | Mild–moderate, variable | HP:0001249 (Intellectual disability); global delay HP:0001263 (Global developmental delay) |
| Strabismus (incl. accommodative esotropia, intermittent exotropia) | Clinical sign (ocular) | **5/7** | One required 2 strabismus surgeries | HP:0000486 (Strabismus); HP:0000565 (Esotropia); HP:0000577 (Exotropia) |
| Cerebral/cortical visual impairment (CVI) | Clinical sign (ocular/neuro) | **2/7** | Individuals 3 and 4 | HP:0100704 (Cerebral visual impairment) |
| Congenital cataract | Clinical sign (ocular) | **1/7** | Individual 3 | HP:0000519 (Developmental cataract; "congenital cataract" is an exact synonym) |
| Myopic astigmatism | Clinical sign (ocular) | **1/7** | Individual 4 | HP:0000483 (Astigmatism) |
| ADHD / hyperactivity / impulsivity / aggression | Behavioral | ≥3/7 (1a, 1b, 5) | Severe in individual 5; tantrums; stereotypies in individual 6 | HP:0007018 (Attention deficit hyperactivity disorder) |
| Thumb/hand anomalies (thumb-in-palm, clasped thumb, camptodactyly) | Physical | 4/7 (1a,1b,3,6) | Some splinted | (no term looked up) |
| Dysmorphism (thin upper lip, long/upslanting palpebral fissures, mild micrognathia; facial telangiectasias in sibs) | Physical | "some affected individuals" | Subtle | (no term looked up) |
| Brain MRI abnormality | Imaging | 1 documented (individual 4) | Prominent ventricles/sulci/subarachnoid spaces; incomplete hippocampal inversion | (no term looked up) |
| Other (scoliosis; myelomeningocele + tethered cord; pulmonic stenosis; inguinal hernia; hydronephrosis; short stature; low RBC plasmalogens) | Various | isolated single patients | Likely incidental/variable; significance uncertain | (no terms looked up) |

**Quality-of-life impact.** Not formally measured (no EQ-5D/SF-36/PROMIS data). Functionally inferred from the primary data: profound effects on **communication** (nonverbal or severely limited speech, AAC dependence), **education** (special-education placement in 3/4 school-aged), **vision** (strabismus surgery, CVI), and **behavior** (ADHD, aggression). No mortality signal (see §11). Formal QoL instruments: **not available**.

---

## 4. Genetic / Molecular Information

**Causal gene.** **ARPC4** — actin related protein 2/3 complex subunit 4. Identifiers: **HGNC:707**, **NCBI Gene 10093**, **Ensembl ENSG00000241553**, OMIM gene **604226**. Cytogenetic location **3p25.3** (NCBI/GeneCards; GeneCards gives GRCh38 chr3:9,834,179–9,849,410, plus strand — note a coordinate discrepancy across databases, so verify against the current build). ARPC4 encodes one of seven subunits of the human Arp2/3 complex (NCBI Gene 10093).

**Pathogenic variant(s).**
- **c.472C>T; p.Arg158Cys (R158C), NM_005718.4** — the recurrent, defining allele (7/7 individuals; PMID 35047857).
- **c.473G>A; p.Arg158His (R158H)** — second allele at the same codon in one later patient (PMID 36513617, per search-summary; not fully retrieved).
- **Variant type/class:** missense (single-nucleotide substitution).
- **Classification:** The paper's title calls it a "pathogenic variant"; the originating clinical labs initially reported it as a **VUS**, later upgraded with functional/segregation data; a conference case report called it "likely pathogenic." A dedicated ClinVar record for ARPC4 p.Arg158Cys was **not confirmed** in this session (search returned PEX5 records for the same protein-change string — do not conflate). *(ACMG criteria met in principle: PS2 de novo recurrent, PS3 functional, PM2 absent from gnomAD, PP3 in-silico — my synthesis, not a quoted classification.)*
- **Allele frequency:** **Absent from gnomAD v2.1.1.** Gene-level constraint: ARPC4 has **no LoF variants in gnomAD** and a **missense Z = 2.21** (i.e., "overall tolerant to missense variants"), per PMID 35047857.
- **Origin:** **Germline, de novo** (constitutional). Not somatic/cancer-related. One instance traceable to **maternal gonadal mosaicism**.
- **Functional consequence:** Best supported as **loss of ARPC4 function** (43% reduction in cellular F-actin, see §6). Authors state: *"these results … suggest that the p.Arg158Cys variant causes a loss of ARPC4 function"* and add *"We cannot rule out a dominant negative effect, though this may be less likely, as complete lack of ARPC4 is embryonic lethal in mice."* Residue R158 sits at the **ARPC2–ARPC4 interface** that contacts the side of F-actin via a predicted **salt bridge**; substitution replaces positively charged arginine with uncharged cysteine. ARPC4 has "no recognizable functional domains."

**Modifier genes.** None identified (not available).

**Epigenetic information.** None reported for this disorder (not available). *(No DNA-methylation episignature study retrieved.)*

**Chromosomal abnormalities.** None — this is a single-nucleotide disorder, not a CNV/structural syndrome. No contiguous-gene deletion of 3p25 reported as causal here.

Suggested gene/complex GO annotations: **GO:0005885 (Arp2/3 protein complex)**, **GO:0034314 (Arp2/3 complex-mediated actin nucleation)**, **GO:0045010 (actin nucleation)**.

---

## 5. Environmental Information

**Environmental factors / toxins / radiation / pollution / occupational exposure:** none identified. **Lifestyle factors:** none identified. **Infectious agents:** none — DEVLO is not infectious and has no reported infectious trigger. This section is **not applicable** to a monogenic *de novo* dominant disorder; no gene–environment data exist.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo single-base substitution** c.472C>T occurs in *ARPC4* (germline, or in a parental germ cell as mosaicism) → **results in** the missense protein change **p.Arg158Cys**. *(Demonstrated.)*
2. R158, located at the **ARPC2–ARPC4 interface** that binds the side of an actin filament, loses a predicted **salt bridge** with F-actin when arginine is replaced by cysteine → **leads to** impaired engagement of the Arp2/3 complex with F-actin. *(Inferred from structural reasoning in PMID 35047857; based on the Goley et al. 2010 actin-filament-binding interface, cited therein — not directly assayed with binding experiments.)*
3. Impaired Arp2/3–F-actin interaction → **results in** reduced **Arp2/3-complex-mediated nucleation of branched actin filaments** (GO:0034314) → **leads to** a measured **~43% decrease in F-actin abundance** in patient dermal fibroblasts vs controls. *(Demonstrated in vitro: "We observed a 43% decrease in F-actin abundance in the cells from affected individuals compared to control individuals," p<0.0001.)*
4. Reduced branched-actin assembly → **impairs** actin-cytoskeleton–dependent cellular processes. Because the Arp2/3 complex is *"the only nucleator of branched actin filaments,"* this plausibly disrupts **neuronal migration, neurite/dendrite growth, and dendritic-spine formation/synaptic plasticity** (GO:0060996, dendritic spine development). *(Inferred/mechanistic; supported by cited mouse data that loss of Arp2/3 from postnatal excitatory neurons reduces spine number and causes behavioral abnormalities — not demonstrated in patient neurons.)*
5. Disrupted cortical neurodevelopment and synaptic connectivity → **leads to** the clinical phenotype: **microcephaly** (reduced brain growth), **speech/language and motor delay**, **intellectual disability**, and **behavioral abnormalities**. *(Inferred link from cell biology to clinical features.)*
6. **Branch point — ocular:** Actin-cytoskeleton dysfunction in the developing visual pathway and anterior-segment structures → **contributes to** strabismus, cortical visual impairment (a brain-based visual deficit, consistent with the cortical phenotype), congenital cataract (lens: UBERON:0000965), and refractive error. *(Inferred; mechanism of individual eye findings not experimentally dissected.)*

### Supporting detail (checklist categories)

- **Molecular pathways / cellular processes:** Actin cytoskeleton remodeling via Arp2/3-dependent **branched actin nucleation** (GO:0045010, GO:0034314). Upstream: ARPC4 binds ARPC2 to form the structural core of the 7-subunit complex (ARP2, ARP3, ARPC1B, ARPC2–5). Downstream: F-actin network assembly for cell motility, membrane dynamics, and in neurons, dendritic spine morphogenesis (GO:0060996) and synaptic plasticity. No canonical signaling cascade (Wnt/MAPK/mTOR/PI3K) is implicated as the proximate cause here, though a separate 2025 preprint links Arp2/3 to PTEN/mTORC-driven neuropathology (general context only, not DEVLO-specific).
- **Protein dysfunction:** Partial **loss of function** of a structural/scaffolding subunit; dominant-negative not excluded. UniProt ARPC4 is subunit of Arp2/3; no small-molecule active site (not an enzyme deficiency).
- **Metabolic / immune / biochemical:** Not a metabolic or immune disorder. (Contrast with other Arp2/3 "actinopathies": ARPC1B and ARPC5 defects cause immunodeficiency/inflammation — DEVLO does not share this.) One patient had low RBC plasmalogens — isolated, significance uncertain.
- **Tissue damage mechanism:** Developmental (impaired neuro/ocular morphogenesis), not degenerative/ischemic/fibrotic.
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics/single-cell/spatial/CRISPR screens):** None performed specifically for DEVLO beyond the F-actin imaging assay. **Not available.**

**Upstream vs downstream:** mutation (upstream) → protein-interface defect → reduced actin nucleation → reduced F-actin → neuronal cytoskeletal/synaptic deficits → clinical phenotype (downstream). **Cell types/processes involved:** fibroblasts (demonstrated), neurons (CL:0000540, neuron) in cerebral cortex (inferred). Suggested GO/CL terms: GO:0034314, GO:0045010, GO:0060996, GO:0005885; CL:0000540.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** **Brain** (cerebral cortex; reduced growth → microcephaly; MRI prominence of ventricles/sulci, incomplete hippocampal inversion in 1 case) → UBERON:0000956 (cerebral cortex). **Eyes** (strabismus, cataract, refractive error) and the **central visual pathway** (cortical/cerebral visual impairment) → UBERON:0000970 (eye); lens → UBERON:0000965 (lens of camera-type eye).
- **Organ level — secondary / variable (isolated patients):** skeletal (scoliosis, thumb/hand anomalies), neural tube (myelomeningocele + tethered cord), cardiac (pulmonic stenosis), renal (hydronephrosis), abdominal wall (inguinal hernia). These were single-patient findings of uncertain causal relationship.
- **Body systems:** predominantly **nervous system** (CNS neurodevelopment) and **visual/ophthalmic system**; musculoskeletal and others variably.
- **Tissue/cell level:** nervous tissue — **neurons** (CL:0000540), with inferred effects on dendritic spines/synapses; actin-cytoskeleton dysfunction demonstrated in **dermal fibroblasts**. Lens epithelium (cataract) implicated but not studied.
- **Subcellular level:** the **actin cytoskeleton** and the **Arp2/3 protein complex** (GO:0005885); cytoplasmic branched-actin networks. ARPC4 is a cytoplasmic cytoskeletal protein (not mitochondrial/nuclear in this mechanism).
- **Localization / lateralization:** CNS involvement is **bilateral/diffuse** (global microcephaly, cortical visual impairment); strabismus and refractive errors can be unilateral or bilateral. Specific lateralization not systematically reported.

---

## 8. Temporal Development

- **Onset:** **Congenital / early infantile.** Microcephaly is congenital/primary in at least one sib and postnatally progressive in others; motor delays "noted by 1 year"; speech delay apparent in toddlerhood (PMID 35047857).
- **Onset pattern:** **insidious/developmental** — recognized as failure to meet milestones, not as an acute event.
- **Progression:** **Static/non-progressive neurodevelopmental disorder** (developmental, not neurodegenerative). Head circumference may **worsen in relative terms** postnatally in some (e.g., individual 1a from −3.2 SD at 7 mo to −5 SD at 9 y; individual 5 from 42nd to 15th percentile) — reflecting slowed brain growth rather than loss of acquired skills. No regression reported.
- **Stages / course / duration:** No formal staging. Course is **chronic/lifelong**; skills are slowly gained (e.g., 3-word phrases by 7–11 y). Disease duration = lifelong.
- **Remission:** None (not applicable — it is a structural developmental disorder, though therapy can improve function).
- **Critical periods:** Prenatal and early-postnatal **brain development** is the window of vulnerability; early-childhood is the key window for **habilitative intervention** (speech/OT/PT, AAC) — inferred from the developmental nature of the condition.

---

## 9. Inheritance and Population

- **Epidemiology:** **Ultra-rare.** Only **7 individuals from 6 families** (Laboy Cintrón et al. 2022) plus **1 additional patient** (Kuroda et al. 2023) are described in the retrieved literature. No prevalence or incidence estimates exist (**not available**; effectively "unknown, <1/1,000,000").
- **Inheritance pattern:** **Autosomal dominant** (HP:0000006, Autosomal dominant inheritance), essentially always **de novo**. OMIM classifies #620141 as autosomal dominant.
- **Penetrance:** Appears **complete** in heterozygous carriers of the codon-158 variant within reported families (all identified carriers affected), though the sample is too small to quantify.
- **Expressivity:** **Variable**, especially for intellectual disability (IQ 52 in one, others milder), ocular findings, and the assorted single-patient malformations.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline/gonadal mosaicism:** **Demonstrated.** Siblings 1a and 1b both carried the variant; targeted deep sequencing confirmed *"low-level mosaicism (0.7% variant allele frequency) in their mother"* — explaining sib recurrence from a clinically unaffected parent. **This is the key recurrence-risk consideration for genetic counseling.**
- **Founder effects / consanguinity:** None — recurrence is due to a **mutational hotspot at codon 158** (independent de novo events), not a founder haplotype; consanguinity not relevant to a dominant de novo disorder.
- **Carrier frequency:** Not applicable (de novo dominant; variant absent from gnomAD).
- **Population demographics:** Families were ascertained internationally (including a US/UW-coordinated cohort and an Italian Undiagnosed Diseases Network contributor; the later patient was reported from Japan). **No ethnic predilection** established. **Sex ratio:** cohort was 5 female : 2 male (7 individuals) — not meaningful at this sample size; the disorder is autosomal and expected to affect both sexes equally. **Age distribution:** pediatric at ascertainment (14 months to 14 years).

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis is established by detecting the heterozygous **ARPC4 c.472C>T (p.Arg158Cys)** (or c.473G>A, p.Arg158His) variant. In the cohort, it was found by **clinical/trio exome sequencing (WES)**, with the cohort assembled via **GeneMatcher**; the later case used **trio exome sequencing** (PMIDs 35047857, 36513617). Recommended approaches:
  - **WES or WGS (trio preferred)** — highest yield for an unsuspected single-nucleotide NDD variant; confirms *de novo* status.
  - **Multigene NDD/ID panels** — ARPC4 is now included on intellectual-disability/developmental-delay panels (e.g., Radboudumc ID/DD panel; Genomics England PanelApp lists ARPC4, including a "severe microcephaly"/microcephaly context).
  - **Targeted single-variant / single-gene testing** — appropriate for confirmation, family segregation, and **parental deep sequencing to detect gonadal mosaicism** (as done at 0.7% VAF).
  - **Chromosomal microarray / karyotype / FISH / mtDNA / repeat-expansion testing:** not diagnostic for this SNV disorder (would be part of a broader NDD workup but will not detect this variant).
- **Supporting clinical/laboratory tests:** No specific biomarker exists. **Research-level functional assay:** quantitative **F-actin imaging in patient dermal fibroblasts** (shows ~43% reduction) supports pathogenicity but is not a clinical diagnostic test. **Imaging:** **brain MRI** and **ophthalmologic examination** (visual acuity/CVI assessment, cycloplegic refraction, ocular alignment, lens exam) characterize the phenotype; OFC measurement for microcephaly. **Biopsy/pathology/electrophysiology:** no disease-specific findings.
- **Omics-based diagnostics (RNA-seq, proteomics, metabolomics, epigenomics, liquid biopsy):** none established (**not available**).
- **Clinical criteria:** No formal consensus diagnostic criteria (DSM/ICD/society guideline) — diagnosis is **molecular** plus a compatible phenotype (microcephaly + speech delay ± ocular findings).
- **Differential diagnosis:** Other genetic microcephaly-with-speech-delay syndromes and actin-cytoskeleton ("actinopathy") disorders — e.g., other Arp2/3-related and actin-regulator conditions discussed in the paper (**FLNA, CAPZA2, FMN2, SHANK3, CYFIP2, ACTB/ACTG1**), and other ID/microcephaly genes. Distinguishing feature: the specific ARPC4 codon-158 variant. Immune/platelet actinopathies (ARPC1B, ARPC5) differ clinically (immunodeficiency/inflammation), which DEVLO lacks.
- **Screening:** No population or newborn screening. Relevant screening is **cascade/targeted testing** of future pregnancies given demonstrated gonadal mosaicism; **prenatal/preimplantation testing** is technically possible once a familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** **No deaths reported**; no evidence that DEVLO shortens life expectancy. Life expectancy presumed normal (**not formally studied**).
- **Morbidity/function:** Principal burden is **neurodevelopmental disability** — severe communication impairment (nonverbal/limited speech, AAC dependence in some), intellectual disability (variable; IQ 52 in one), special-education need (3/4 school-aged), motor limitation (2/7 non-ambulatory at report), visual impairment (CVI, strabismus requiring surgery), and behavioral challenges (ADHD, aggression). No validated disability/QoL metrics (EQ-5D/SF-36/PROMIS/ICF) reported (**not available**).
- **Disease course / complications:** Static developmental course; complications are functional (communication, vision, behavior) and, in isolated patients, structural (e.g., tethered cord, pulmonic stenosis) of uncertain attributability. **Recovery:** the underlying condition is not reversible, but function can improve with early habilitation (speech/OT/PT, AAC, strabismus surgery, refractive correction).
- **Prognostic factors:** Too few patients for validated predictors. Clinically plausible modifiers: degree of microcephaly, presence of CVI, and formal cognitive level. **Prognostic biomarkers:** none (**not available**).

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** Management is **entirely supportive/symptomatic and multidisciplinary** (NCIT:C15747, Supportive Care), targeting the individual manifestations. (No pharmacotherapy, gene/cell/RNA therapy, targeted therapy, immunotherapy, or surgical cure is reported for the underlying disorder; the following are standard-of-care inferences for the phenotype, as the primary paper does not prescribe a treatment protocol.)

- **Developmental/rehabilitative therapies:** **Speech-language therapy** and **augmentative and alternative communication (AAC)** devices (used by ≥2 patients) — NCIT:C159273 (Speech Language Therapy); **physical therapy** NCIT:C15302 (Physical Therapy); **occupational therapy** NCIT:C121351 (Occupational Therapy), including hand splinting for thumb anomalies.
- **Ophthalmologic management:** **strabismus surgery** (performed, incl. twice in one patient), refractive correction for myopic astigmatism, and **CVI-oriented visual rehabilitation**.
- **Behavioral/psychiatric:** management of **ADHD/hyperactivity/aggression** (behavioral interventions ± standard ADHD pharmacotherapy — not specified in the paper; general practice).
- **Educational support:** special-education placement.
- **Pharmacogenomics / personalized / combination / experimental therapies / clinical trials (NCT):** none identified for DEVLO (**not available**). No entries retrieved on ClinicalTrials.gov in this session.
- **Treatment outcomes / adverse events:** not systematically reported.
- **Genetic counseling** (NCIT:C15240) is a key management component — see §9/§13.

---

## 13. Prevention

- **Primary prevention:** None possible for the disease itself (sporadic *de novo* origin). No vaccine, risk-factor modification, or prophylaxis applies.
- **Secondary prevention / early detection:** **Early developmental surveillance** (microcephaly, speech/motor delay) prompting exome testing enables earlier habilitation; early **ophthalmologic screening** for strabismus/CVI/cataract enables timely intervention (surgery, visual rehab). No population screening program.
- **Genetic prevention / reproductive options:** Given **demonstrated maternal gonadal mosaicism (0.7% VAF)**, families with an affected child have a **non-negligible recurrence risk** despite apparently negative standard parental testing. **Genetic counseling** (NCIT:C15240) should convey this; **prenatal diagnosis** and **preimplantation genetic testing** for the known familial variant are options.
- **Behavioral/public-health/environmental/immunization interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human disorder — *Homo sapiens*, **NCBITaxon:9606**. The principal experimental species is the laboratory mouse, *Mus musculus*, **NCBITaxon:10090**.
- **Orthologous genes:** Mouse **Arpc4** — **MGI:1915339**, **NCBI Gene 68089**. ARPC4 and the Arp2/3 complex are **highly evolutionarily conserved** across eukaryotes (the complex is the universal nucleator of branched actin), implying conserved disease-relevant mechanisms. (Breed/VBO data: not applicable.)
- **Natural disease in other species / veterinary relevance / zoonosis:** **None reported.** No naturally occurring ARPC4 neurodevelopmental disorder is described in companion animals or wildlife (e.g., no OMIA entry retrieved). Not a transmissible or zoonotic condition. **Not applicable.**
- **Comparative biology:** Human disease modeling relies on engineered mouse alleles (below) rather than spontaneous animal disease.

---

## 15. Model Organisms

- **Mouse (*Mus musculus*, NCBITaxon:10090; Arpc4, MGI:1915339):**
  - **Knockout-first allele** *Arpc4^tm1a(EUCOMM)Wtsi* — IMPC reports **preweaning lethality with complete penetrance in homozygotes** (consistent with the paper's statement that complete loss of ARPC4 is **embryonic lethal** in mice), while **heterozygotes** show only mild phenotypes (e.g., abnormal hair texture, increased MCV and leukocyte count) (IMPC/MGI records). This homozygous lethality is a major reason a **complete-null** cannot model the viable human heterozygous missense disorder, and it supports a **partial loss-of-function (hypomorphic)** rather than full-null mechanism in patients.
  - **Conditional (floxed) allele** *Arpc4^tm1c* — annotated "no abnormal phenotype detected" as a non-deleted conditional; enables **tissue-/cell-type-specific (e.g., neuron-specific, Cre/loxP) knockout** to study CNS roles. The authors cite neuron-specific Arp2/3 loss causing reduced dendritic spine number and behavioral abnormalities (contextual).
  - **Model type:** mammalian in vivo; induced genetic models (knockout-first, conditional-ready).
- **Patient-derived in vitro model:** **primary dermal fibroblasts** from two affected individuals — the key functional model, showing ~43% reduced F-actin vs controls (PMID 35047857). No patient iPSC/organoid/neuronal models reported.
- **Other organisms:** The Arp2/3 complex is a classic actin-biology model system across **yeast, *Dictyostelium*, *Drosophila*, and *C. elegans*** generally, but **no DEVLO-specific (R158C) model** in these organisms was retrieved.
- **Phenotype recapitulation / limitations:** No published model reproduces the **specific R158C human phenotype**; full knockouts are embryonic-lethal (do not recapitulate the viable heterozygous human disorder), so a **knock-in of the patient missense allele** would be needed to model DEVLO faithfully — **not yet reported** (a clear research gap).
- **Databases/resources:** MGI (MGI:1915339), IMPC (mousephenotype.org Arpc4 page), EUCOMM/EuMMCR allele repositories.

---

## Evidence Summary & Key Quotations

- *"We report seven affected individuals from six families with a recurrent, de novo variant in the ARPC4 gene."* (PMID 35047857)
- *"Core features in affected individuals include microcephaly, mild motor delays, and significant speech impairment."* (PMID 35047857)
- *"Nearly all (6/7) individuals have microcephaly, with head size ranging from 2.1 to 5 standard deviations below the mean."* (PMID 35047857)
- *"Speech is significantly impacted in all affected individuals."* / *"strabismus (5/7)"* / *"central visual impairment (2/7)."* (PMID 35047857)
- *"We observed a 43% decrease in F-actin abundance in the cells from affected individuals compared to control individuals."* (PMID 35047857)
- *"we confirmed low-level mosaicism (0.7% variant allele frequency) in their mother."* (PMID 35047857)
- *"these results … suggest that the p.Arg158Cys variant causes a loss of ARPC4 function."* (PMID 35047857)

**Evidence source types:** human clinical (7+1 patients; deep phenotyping) · in vitro (patient fibroblast F-actin assay) · computational/structural (predicted ARPC2–ARPC4/F-actin salt bridge; in-silico pathogenicity) · model organism (mouse Arpc4 knockout lethality, IMPC/MGI — gene-level, not allele-specific to R158C).

**Consolidated ontology term suggestions:**
- **Disease:** MONDO:0859324 (developmental delay, language impairment, and ocular abnormalities)
- **Gene:** HGNC:707 (ARPC4)
- **Phenotypes (HPO):** HP:0000252 (Microcephaly); HP:0000750 (Delayed speech and language development); HP:0001270 (Motor delay); HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay); HP:0000486 (Strabismus); HP:0000565 (Esotropia); HP:0000577 (Exotropia); HP:0100704 (Cerebral visual impairment); HP:0000519 (Developmental cataract [syn. congenital cataract]); HP:0000483 (Astigmatism); HP:0007018 (Attention deficit hyperactivity disorder); HP:0000006 (Autosomal dominant inheritance)
- **Processes/complex (GO):** GO:0005885 (Arp2/3 protein complex); GO:0034314 (Arp2/3 complex-mediated actin nucleation); GO:0045010 (actin nucleation); GO:0060996 (dendritic spine development)
- **Anatomy (UBERON):** UBERON:0000956 (cerebral cortex); UBERON:0000970 (eye); UBERON:0000965 (lens of camera-type eye)
- **Cell type (CL):** CL:0000540 (neuron)
- **Taxa (NCBITaxon):** NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus)
- **Interventions (NCIT):** NCIT:C159273 (Speech Language Therapy); NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy); NCIT:C15747 (Supportive Care); NCIT:C15240 (Genetic Counseling)
- *No CHEBI chemical entity is central to this disorder; none suggested.*

**Explicitly not available / not retrievable in this session:** direct OMIM #620141 text; ClinVar accession for ARPC4 p.Arg158Cys; full text of Kuroda et al. 2023 (R158H details beyond citation); Orphanet/ICD/MeSH codes; prevalence/incidence; validated QoL/prognostic data; clinical-trial entries; omics profiling; any disease-specific pharmacotherapy.

## Sources
- OMIM #620141 entry page (not directly retrievable): https://omim.org/entry/620141
- OMIM *604226 (ARPC4 gene): https://omim.org/entry/604226
- Laboy Cintrón et al. 2022, *HGG Adv*, PMID 35047857 / PMC8756495: https://pmc.ncbi.nlm.nih.gov/articles/PMC8756495 (full text via https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8756495/fullTextXML)
- Kuroda et al. 2023, *Am J Med Genet A*, PMID 36513617: https://www.pubmed.gov/36513617/
- NCBI Gene ARPC4 (10093): https://www.ncbi.nlm.nih.gov/gene/10093
- GeneCards ARPC4: https://www.genecards.org/card/ARPC4
- Genomics England PanelApp ARPC4: https://panelapp.genomicsengland.co.uk/panels/162/gene/ARPC4/
- Radboudumc ID/DD panel (lists DEVLO/ARPC4): https://order.radboudumc.nl/en/labproduct/pdf/10817820
- MGI mouse Arpc4 (MGI:1915339): https://www.informatics.jax.org/marker/MGI:1915339
- IMPC Arpc4 phenotypes: https://mousephenotype.org/data/genes/MGI:1915339
- NCBI mouse Arpc4 gene (68089): https://ncbi.nlm.nih.gov/gene/68089
- EBI OLS4 (ontology IDs/labels, all CURIEs above): https://www.ebi.ac.uk/ols4/
- Europe PMC REST records (citations/abstract): https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35047857&resultType=core&format=json

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 4 |
| On topic | 2 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.63082` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:36513617`: "ARPC4-related neurodevelopmental disorder"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 33 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 29 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `CL:0000540` (4 mentions) - the report calls it "neurons", "Tissue/cell level:** nervous tissue — **neurons", "neuron"; CL calls it **neuron**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000519` (2 mentions) - the report calls it "Developmental cataract; "congenital cataract" is an exact synonym"; HP calls it **Developmental cataract**
- `GO:0034314` (5 mentions) - the report calls it "Arp2/3 complex-mediated actin nucleation", "Arp2/3-complex-mediated nucleation of branched actin filaments"; GO calls it **Arp2/3 complex-mediated actin nucleation**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0034314` - called "Arp2/3 complex-mediated actin nucleation", "Arp2/3-complex-mediated nucleation of branched actin filaments"
- `CL:0000540` - called "neurons", "Tissue/cell level:** nervous tissue — **neurons", "neuron"
- `NCIT:C15240` - called "Genetic counseling", "Genetic Counseling"
- `MGI:1915339` - called "Databases/resources:** MGI", "MGI mouse Arpc4"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620141` (1 mention)
- `MGI:1915339` (8 mentions), reported as "Databases/resources:** MGI", "MGI mouse Arpc4"
- `EXT_ID:35047857` (2 mentions)