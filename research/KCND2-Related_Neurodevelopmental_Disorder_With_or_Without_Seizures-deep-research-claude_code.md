---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T23:59:00.687217'
end_time: '2026-12-24T00:04:40.775666'
duration_seconds: 340.09
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: KCND2-Related Neurodevelopmental Disorder With or Without Seizures
  mondo_id: MONDO:1040003
  category: Mendelian
  causal_genes: KCND2
  omim_id: not recorded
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
  num_turns: 21
  total_cost_usd: 1.3826318
  session_id: 11e3ca10-a285-4353-8fb6-accd51b63289
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  tool_calls: 54
  retrieval_calls: 48
  assistant_text_blocks: 10
citation_count: 14
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  relevance_assessed: 9
  on_topic: 6
  unresolved_references:
  - DOI:10.1093/hmg/ddab192
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 27
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 11
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:1040003
    reported_labels:
    - KCND2-related neurodevelopmental disorder with or without seizures
    - Aggregated ontology
    ontology_label: KCND2-related neurodevelopmental disorder with or without seizures
  - term_id: UBERON:0000955
    reported_labels:
    - Organ level:** Primarily the **brain
    ontology_label: brain
  - term_id: NCBITaxon:10090
    reported_labels:
    - Model-relevant ortholog taxonomy:** Mouse, **_Mus musculus
    - Mouse
    ontology_label: Mus musculus
  not_configured: 1
  not_configured_terms:
  - MGI:102663
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** KCND2-Related Neurodevelopmental Disorder With or Without Seizures
- **MONDO ID:** MONDO:1040003 (if available)
- **Causal gene(s):** KCND2
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **KCND2-Related Neurodevelopmental Disorder With or Without Seizures** covering all of the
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

I'll research this disease now. Let me start by gathering sources from authoritative databases.

I'll research this disease now. Let me gather sources in parallel.

Let me retrieve the key primary sources.

PMC is blocking automated fetches. Let me use the NCBI E-utilities and Europe PMC APIs directly, which serve abstracts as structured data.

I'll run these separately.

Let me use the web-fetch agent for the Europe PMC API URLs, which aren't behind a bot-check.

I have solid metadata. Let me get the full verbatim abstracts via the API directly for exact quotes.

I have strong primary-literature material. Let me fill remaining gaps: gene identifiers, the mouse model, and key ontology terms.

Let me verify the key ontology term labels before citing them.

I have enough well-sourced material to write the report. A few primary-source notes: PMC itself blocks automated fetches, so abstract text was retrieved via the Europe PMC API (metadata exact; long abstracts came back summarized with short verbatim phrases only). I'll mark quotes vs. paraphrase accordingly. Here is the report.

---

# Research Report: KCND2-Related Neurodevelopmental Disorder With or Without Seizures

**MONDO:1040003 · Causal gene: _KCND2_ (Kv4.2) · HGNC:6238 · Autosomal dominant**

> **Interpretation note:** This report covers the neurodevelopmental disorder caused by heterozygous variants in **_KCND2_** (potassium voltage-gated channel, Shal-related subfamily, member 2; encoding the Kv4.2 channel α-subunit), per the identifiers supplied (MONDO:1040003). This is distinct from the closely named **KCND1-related** X-linked neurodevelopmental disorder (Kv4.1), which appears in some of the same literature and is flagged where cited to avoid conflation. Because _KCND2_ disease is very rare and recently delineated, several template sections (epidemiology rates, survival/prognosis, treatment response, prevention) have little or no disease-specific published data; these are marked explicitly rather than filled from general knowledge.

---

## 1. Disease Information

**Overview.** KCND2-related neurodevelopmental disorder with or without seizures is a rare, autosomal dominant Mendelian condition caused by heterozygous (usually de novo) missense variants in _KCND2_, which encodes the voltage-gated potassium channel Kv4.2. The disorder is characterized by **early-onset global developmental delay** affecting motor, speech, and cognitive development, commonly with muscle hypotonia, and—less consistently—seizures/developmental epileptic encephalopathy, autism, visual impairment, and dysmorphic features. The Concept Library/MONDO record describes it as "A neurodevelopmental disorder caused by variation in the KCND2 gene" and states patients present with "early-onset global developmental delay with impaired motor, speech and cognitive development... Patients often present muscle hypotonia, and less frequently, developmental epileptic encephalopathy, visual impairment and physical dysmorphisms" (Concept Library record for MONDO:1040003, https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:1040003/).

**Key identifiers:**
- **MONDO:** MONDO:1040003 (KCND2-related neurodevelopmental disorder with or without seizures); parent term MONDO:0700092 (neurodevelopmental disorder) is used by some gene panels (PanelApp Australia, https://panelapp-aus.org/panels/250/gene/KCND2/).
- **Gene OMIM:** *605410 (KCND2 gene entry) (https://www.ncbi.nlm.nih.gov/gene/3751). **A dedicated OMIM phenotype MIM number does not appear to have been assigned** to the KCND2 neurodevelopmental phenotype as of retrieval — not recorded; OMIM instead carries the clinical association under the gene's allelic variant (see §4).
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No KCND2-specific Orphanet, ICD, or MeSH code was retrieved. Not available / likely not separately coded (the disorder is too new and rare for dedicated codes).
- **ClinGen gene–disease validity:** Classified **MODERATE**, autosomal dominant, "approved by the ClinGen Intellectual Disability and Autism Gene Curation Expert Panel on February 4, 2026 (SOP Version 12)" (via Concept Library aggregation, https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:1040003/). GenCC lists G2P as a submitter under the same MONDO ID.

**Synonyms / alternative names:** "KCND2-related neurodevelopmental disorder"; "KCND2-related global developmental delay"; gene-based descriptors "Kv4.2-related encephalopathy." Formal synonym list — not recorded in retrieved sources.

**Source basis.** Information is derived from **aggregated disease-level resources** (MONDO, ClinGen, OMIM, PanelApp) layered on a small set of **individual-patient reports** from the primary literature (two key cohorts totaling ~8 individuals; see §3–§4). This is not EHR-derived population data.

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by **heterozygous missense variants in _KCND2_** (Kv4.2). It is monogenic and, in reported cases, predominantly **de novo**.

**Genetic risk/causal factors.**
- The founding report identified a **de novo** variant **p.Val404Met (V404M)** by whole-exome sequencing in monozygotic twin boys with autism and severe intractable epilepsy (Lee et al., 2014, _Hum Mol Genet_ 23(13), PMID 24501278, DOI 10.1093/hmg/ddu056).
- A six-patient cohort reported heterozygous missense variants **p.Glu323Lys (E323K), p.Pro403Ala (P403A), p.Val404Leu (V404L), and p.Val404Met (V404M)** in individuals with early-onset global developmental delay (Zhang et al., 2021, _Hum Mol Genet_ 30(23):2300-2314, PMID 34245260, PMC8600029, DOI 10.1093/hmg/ddab192).
- Variants cluster at residues critical for Kv4.2 channel gating (the S6 pore-lining region around V404; the S4–S5 linker/S5 region for E323) — i.e., the specific **residue/domain hit is the main determinant of risk and of functional direction** (Zhang et al., 2021).

**Environmental risk factors / lifestyle / infectious agents:** **Not applicable / none identified.** This is a monogenic channelopathy; no environmental, occupational, dietary, or infectious contributors have been reported. Sex and family history: cases are sporadic (de novo); no sex predilection established (small numbers).

**Protective factors (genetic or environmental):** **No data retrieved.** No protective alleles, modifier-based rescue, or population-level protective exposures have been described for this disorder.

**Gene–environment interactions:** **No data retrieved / not applicable** given monogenic de novo etiology.

---

## 3. Phenotypes

Phenotype data come from the two primary cohorts (Lee et al., 2014, n=2; Zhang et al., 2021, n=6) and the MONDO/Concept Library summary. Frequencies are qualitative given the small total N; precise percentages are generally **not available**.

| Phenotype | Type | Onset | Frequency (qualitative) | Suggested HPO term |
|---|---|---|---|---|
| Global developmental delay (motor, speech, cognitive) | Clinical sign / developmental | Early / infantile | Core feature — essentially all reported individuals | HP:0001263 (Global developmental delay) |
| Muscle hypotonia | Clinical sign | Infancy | Common ("often present") | HP:0001252 (Hypotonia) |
| Seizures / epilepsy (incl. intractable, developmental epileptic encephalopathy) | Clinical sign | Infantile onset in severe cases | Subset — "less frequently"; 3/6 in Zhang cohort had seizures per search summary; severe intractable in the 2014 twins | HP:0001250 (Seizure); generalized seizures HP:0002197 (Generalized-onset seizure); epileptic spasms HP:0011097 (Epileptic spasm) where applicable |
| Intellectual disability | Clinical sign | Childhood (evolves from GDD) | Expected in those surviving infancy | HP:0001249 (Intellectual disability) |
| Autism / atypical behavior | Behavioral | Childhood | Subset (prominent in 2014 twins) | HP:0000717 (Autism); HP:0000708 (Atypical behavior) |
| Absent/impaired speech | Clinical sign | Childhood | Reported in severe cases | HP:0001344 (Absent speech) |
| Visual impairment | Clinical sign | Variable | "Less frequently" | HP:0000505 (Visual impairment) |
| Dysmorphic features | Physical | Congenital | "Less frequently" | (no single specific term looked up) |

- **Severity:** **Variable**, from global developmental delay with hypotonia to severe refractory epileptic encephalopathy with autism (the most severe phenotype tied to V404 substitutions).
- **Progression:** Developmental delay is generally **static-to-progressive** (evolving into intellectual disability); epilepsy in severe cases is **intractable/refractory**. Natural-history/longitudinal data — **not available**.
- **Quality-of-life impact:** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) retrieved — **not available**. Qualitatively, severe cases carry substantial disability from refractory seizures, absent speech, and cognitive impairment.

**Overall phenotype term for the condition:** MONDO:1040003.

---

## 4. Genetic / Molecular Information

**Causal gene.** _KCND2_ — **HGNC:6238**, **NCBI Gene 3751**, **Ensembl ENSG00000184408**, **UniProt Q9NZV8** (KCND2_HUMAN), gene **OMIM *605410**; cytogenetic location **7q31.31** (OMIM notes earlier FISH mapping to 7q31–q32). Aliases: Kv4.2, RK5, KIAA1044 (NCBI Gene 3751, https://www.ncbi.nlm.nih.gov/gene/3751; Human Protein Atlas, https://www.proteinatlas.org/ENSG00000184408-KCND2). The protein forms functional homotetrameric channels and heterotetramers with KCND3 (Kv4.3), and assembles with auxiliary subunits KChIP and DPP6/DPP10.

**Pathogenic variants reported:**

| Variant (protein) | Type | Origin | Functional effect | Source |
|---|---|---|---|---|
| p.Val404Met (V404M) | Missense, S6 pore-lining helix | De novo | Slowed/incomplete inactivation; interpreted gain-of-function; strong gating impairment in heteromeric channels | Lee 2014 (PMID 24501278); Zhang 2021 (PMID 34245260) |
| p.Val404Leu (V404L) | Missense, S6 | (reported heterozygous) | Strong gating impairment in heteromeric (ternary) channels | Zhang 2021 |
| p.Pro403Ala (P403A) | Missense, S6 | (reported heterozygous) | Slowed activation + slowed/incomplete inactivation; strong gating impairment | Zhang 2021 |
| p.Glu323Lys (E323K) | Missense (S4–S5/S5 region) | (reported heterozygous) | Only marginal effects in heteromeric channels (milder) | Zhang 2021 |

- **Variant classification (ACMG/ClinVar):** OMIM lists the V404M allelic variant (*605410.0001) as a **variant of uncertain significance**, because its contribution to severe epilepsy and autism had not been confirmed at the time (OMIM entry 605410). The gene–disease relationship is ClinGen **MODERATE** (see §1). ClinVar aggregates KCND2 variants under "Neurodevelopmental disorder" (ClinVar Miner, https://clinvarminer.genetics.utah.edu/variants-by-condition/Neurodevelopmental%20disorder/gene/KCND2). Variant-level classifications are mixed/evolving.
- **Variant type/class:** All reported disease variants to date are **missense** (no frameshift/nonsense/splice/structural variants reported as causal). Chromosomal abnormalities — **none reported**.
- **Allele frequency:** These are rare/de novo variants, essentially **absent from population databases** (gnomAD); specific frequencies — not retrieved.
- **Somatic vs germline:** **Germline** (de novo germline in reported cases). No somatic/cancer involvement (COSMIC) — not applicable.
- **Functional consequence / mechanism direction:** **Mixed.** Zhang et al. (2021) concluded the missense changes cause **both partial loss-of-function (LOF) and gain-of-function (GOF)** depending on variant, and that "gain-of-function mechanisms associated with a substitution of V404 increase epileptic seizure susceptibility" (paraphrased from Zhang 2021 abstract; short verbatim phrase available: "etiological involvement of Kv4.2 channel gating impairment"). Lee et al. (2014) interpreted V404M specifically as **gain-of-function** (slowed inactivation → more sustained K⁺ current). The direction is therefore **variant-specific**, not uniform across the gene.

**Modifier genes:** None established. Auxiliary subunits **KChIP2** and **DPP6** modulate the mutant channels' gating differently than wild type in vitro (Zhang 2021), which is mechanistically relevant but not a classical disease modifier gene per se.

**Epigenetics / methylation signature:** **No data** (no episignature reported for KCND2).

Relevant GO molecular-function terms for the gene product: **GO:0005249 (voltage-gated potassium channel activity)**, **GO:0005251 (delayed rectifier potassium channel activity)**; process **GO:0042391 (regulation of membrane potential)**; complex **GO:0008076 (voltage-gated potassium channel complex)**; assembly **GO:0051260 (protein homooligomerization)**.

---

## 5. Environmental Information

**Not applicable.** No environmental, lifestyle, toxic/occupational, or infectious factors are implicated in this monogenic de novo channelopathy. No CTD/TOXNET/EPA associations retrieved.

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A **heterozygous missense variant in _KCND2_** arises de novo (e.g., V404M in the S6 pore-lining helix, or E323K/P403A/V404L) → **leads to** a structurally altered Kv4.2 α-subunit. (Demonstrated: Lee 2014; Zhang 2021.)
2. The mutant α-subunit co-assembles with wild-type Kv4.2 (and with Kv4.3/KChIP/DPP6) into tetrameric channels → **results in** altered A-type (I_A) potassium channel gating; because one mutant subunit affects the heteromeric channel, the effect is **dominant** (demonstrated for V404M co-expressed with WT; Lee 2014).
3. Altered gating → **for V404 substitutions, slowed and incomplete channel inactivation** (channel stays open/conducts longer than normal), interpreted as **gain-of-function**; for other variants (e.g., P403A) slowed activation and partial loss-of-function features; E323K causes only marginal change → (demonstrated in Xenopus oocyte two-electrode voltage clamp; Zhang 2021).
4. Abnormal Kv4.2-mediated A-type K⁺ current in the **somatodendritic membrane of neurons** → **alters dendritic excitability**: normally Kv4.2 limits the amplitude and back-propagation of dendritic action potentials and shapes firing/synaptic integration; its dysfunction → **changes neuronal firing, dendritic Ca²⁺ influx, and synaptic plasticity thresholds** (inferred for the disease from Kv4.2 physiology in hippocampal CA1 neurons; demonstrated physiology in knockout/overexpression studies, e.g., PMC1464206).
5. Network-level consequence → **altered cortical/hippocampal excitability** → **leads to** seizure susceptibility (demonstrated in the V404M knock-in mouse: 4–5 Hz spike–wave discharges) and to disrupted neurodevelopment.
6. Disrupted neuronal signaling and plasticity during development → **results in** the clinical phenotype of **global developmental delay, intellectual disability, hypotonia, autism, and epilepsy** (inferred causal link between channel dysfunction and clinical features; supported by mouse behavioral/EEG phenotypes).

**Branch point:** at step 3 the mechanism branches by variant — GOF (V404, slowed inactivation, seizure-prone) vs. partial LOF (other residues). Both converge on abnormal A-type current and neurodevelopmental dysfunction (steps 4–6).

### Supporting detail
- **Molecular pathway / cellular process:** Voltage-gated K⁺ channel gating and **regulation of membrane potential (GO:0042391)**; A-type (transient outward, I_A) current. Kv4.2 trafficking/gating is regulated by activity-dependent **PKA phosphorylation**, and the channel's gating depends on auxiliary subunits (KChIP2, DPP6) (Zhang 2021; Kv4.2 physiology literature). No canonical Wnt/MAPK/mTOR pathway involvement reported.
- **Protein dysfunction:** Missense substitutions at pore-lining/gating residues (S6: P403, V404) impair the **concerted closing/inactivation of the channel pore** → the 2014 work found V404M "dramatically slows the rate of pore closure" (paraphrase). This is a **gating defect**, not misfolding/aggregation.
- **Cell types / localization:** Neurons (**CL:0000540**), especially **pyramidal neurons (CL:0000598)** of the hippocampus and cortex; inhibitory **GABAergic neurons (CL:0000617)** also express Kv4.2. Subcellular: somatodendritic membrane / **dendrite (GO:0030425)**; channel in the plasma membrane as a **voltage-gated potassium channel complex (GO:0008076)**.
- **Metabolic / immune / fibrotic mechanisms:** **Not applicable** (no metabolic, autoimmune, or tissue-fibrosis component).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/CRISPR screens):** No disease-specific omics datasets retrieved — **not available**.

---

## 7. Anatomical Structures Affected

- **Organ level:** Primarily the **brain (UBERON:0000955)** — central nervous system. Affected systems: **nervous system**; neuromuscular manifestation (hypotonia) is secondary to CNS involvement. No primary involvement of non-neural organs reported.
- **Regional:** Cortical and hippocampal circuits implicated by Kv4.2 physiology; the hippocampal **Ammon's horn / CA1 (UBERON:0001954)** is where Kv4.2's dendritic A-current role is best characterized. Kv4.2 is also expressed in **cerebellum (UBERON:0002037)**. (Human disease localization is inferred from expression/physiology, not lesion imaging.)
- **Tissue/cell level:** Nervous tissue; neurons (CL:0000540), pyramidal neurons (CL:0000598), GABAergic interneurons (CL:0000617).
- **Subcellular:** Somatodendritic plasma membrane; dendrite (GO:0030425); channel complex (GO:0008076).
- **Lateralization:** Bilateral/diffuse (generalized CNS channelopathy); EEG spike–wave discharges in the mouse model are generalized. No lateralization reported.

---

## 8. Temporal Development

- **Onset:** **Early/infantile.** Global developmental delay is "early-onset"; in severe cases, intractable epilepsy begins in infancy (2014 twins) (Lee 2014; Concept Library/MONDO summary).
- **Onset pattern:** Developmental features are **insidious/congenital-to-early**; seizures in severe cases are **acute/infantile-onset and refractory**.
- **Progression:** Developmental delay evolves into **intellectual disability**; epilepsy in severe cases is chronic and drug-resistant. Rate is **variable**. No formal staging exists.
- **Disease course / duration:** **Chronic, lifelong.** Relapsing-remitting pattern not described.
- **Remission / critical periods:** No defined remission pattern or validated intervention window retrieved — **not available**. (The V404M mouse shows early-developmental mortality, suggesting infancy is a vulnerable period — see §15.)

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (ClinGen; MONDO). Reported cases are predominantly **de novo**.
- **Epidemiology (prevalence/incidence):** **No data available.** The disorder is **ultra-rare**, with only a handful of published individuals (≈8 across the two key cohorts). No prevalence/incidence figures retrieved from Orphanet/CDC/WHO/GBD.
- **Penetrance / expressivity:** Expressivity is **variable** (developmental delay with hypotonia → severe epileptic encephalopathy with autism), driven largely by the specific variant/residue. Formal penetrance estimates — not available (small N, de novo).
- **Genetic anticipation / repeat expansion:** **Not applicable** (missense disorder, no repeats).
- **Germline mosaicism:** The 2014 report of **monozygotic twins** both carrying a de novo variant is consistent with a very early post-zygotic/germline event, but parental germline mosaicism was not specifically quantified — **not established**.
- **Founder effects / consanguinity / carrier frequency:** **Not applicable** (de novo, dominant); no founder population or carrier screening relevance.
- **Population demographics / geographic distribution / sex ratio / age distribution:** No ethnic predilection or geographic clustering reported; **not available**. Reported severe cases happen to be male (the 2014 twins) but no sex bias is established.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying a (typically de novo) pathogenic/likely-pathogenic **_KCND2_ missense variant**. Reported cases were ascertained by **whole-exome sequencing** / trio sequencing with gene-matching (GeneMatcher-type) approaches (Lee 2014; Zhang 2021). _KCND2_ is included on **intellectual disability / epilepsy / neurodevelopmental gene panels** (PanelApp Australia rates KCND2 **Green**/high-evidence for the neurodevelopmental phenotype, https://panelapp-aus.org/panels/250/gene/KCND2/; VCGS panel entry https://panelapp-test.vcgs.org.au/panels/137/gene/KCND2/).
  - WGS/WES: high utility (the discovery method). Single-gene testing: appropriate once suspected. Gene panels: epilepsy/ID/NDD panels. Chromosomal microarray/karyotype/FISH/mtDNA/repeat-expansion testing: **not indicated** (no CNV, mitochondrial, or repeat mechanism).
- **Supporting clinical tests:**
  - **EEG** in seizure cases (clinically used; the mouse model shows 4–5 Hz spike–wave discharges). Brain MRI, metabolic labs — used to exclude mimics; no disease-specific finding reported.
  - Biomarkers (blood/CSF/metabolite/imaging): **none established** — no specific biomarker for KCND2 disease.
  - Functional electrophysiology of the channel (voltage clamp) is a **research tool** for variant interpretation (Zhang 2021), not a clinical diagnostic.
- **Omics-based diagnostics (RNA-seq, proteomics, metabolomics, episignature, liquid biopsy):** **Not available / not applicable.**
- **Clinical/standardized criteria:** No disease-specific diagnostic criteria (no DSM/ICD entry). Diagnosis is molecular + compatible phenotype.
- **Differential diagnosis:** Other genetic developmental/epileptic encephalopathies and neurodevelopmental channelopathies — notably **KCND3 (Kv4.3)** and **KCND1 (Kv4.1) X-linked NDD** (Kalm et al., 2024, _Am J Hum Genet_, PMID 38772379, PMC11179411), and other early-onset GDD/epilepsy genes. Distinguished by gene identified on sequencing.
- **Screening (newborn/carrier/cascade):** **Not applicable** (de novo, no carrier state).

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** **No human data available.** No survival statistics published. (In the V404M knock-in **mouse**, >50% early-developmental mortality is seen — see §15 — but this does not translate directly to human prognosis.)
- **Morbidity / disability:** Substantial in reported cases — global developmental delay progressing to intellectual disability, hypotonia, and in severe cases refractory epilepsy, absent speech, and autism. Formal disability/QoL measures — **not available**.
- **Disease course / complications:** Chronic; complications relate to refractory seizures and severe neurodevelopmental impairment. Recovery potential — not characterized.
- **Prognostic factors:** The **specific variant/residue** appears to be the main prognostic determinant — **V404 substitutions** (GOF, slowed inactivation) are associated with the most severe, seizure-prone phenotype, whereas **E323K** (marginal functional effect) may be milder (Zhang 2021; Lee 2014). No validated prognostic biomarker.

---

## 12. Treatment

- **No disease-specific, evidence-based treatment or treatment algorithm was retrieved** for KCND2-related neurodevelopmental disorder. Searches did not surface clinical-trial data, approved targeted therapies, or standardized management guidelines.
- **Management is inferred to be symptomatic/supportive** (as for other developmental and epileptic encephalopathies): **antiseizure medications** for epilepsy, and **developmental/rehabilitative therapies** (physical, occupational, speech therapy) for developmental delay. Specific drug choices and response rates for this disorder — **not available** (no data on which antiseizure medications are effective).
- **Mechanistic treatment rationale (not clinically validated):** Because V404-type variants act via gain-of-function (slowed inactivation → excess sustained K⁺ current), the pharmacology differs in principle from loss-of-function variants — a consideration for any future **genotype/mechanism-guided (precision) therapy**, but no such therapy is established.
- **Gene/cell/RNA therapy, targeted therapy, immunotherapy, surgery, pharmacogenomics:** **None reported / not applicable.**
- **Experimental treatments (ClinicalTrials.gov NCT):** **None identified** for this specific disorder.

*(NCIT clinical-intervention terms not asserted, as no verified NCIT lookups were performed for the symptomatic interventions above.)*

---

## 13. Prevention

- **Primary/secondary/tertiary prevention, immunization, population screening, public-health/environmental interventions:** **Not applicable** — a de novo monogenic disorder with no modifiable environmental risk and no population screening program.
- **Genetic counseling:** Relevant after diagnosis. Because reported cases are **de novo autosomal dominant**, recurrence risk to future siblings is generally low but not zero (parental germline mosaicism cannot be fully excluded, especially given the reported monozygotic-twin concordance). Prenatal/preimplantation testing is theoretically possible once a familial variant is known. (General principle; no KCND2-specific counseling guideline retrieved.)
- **Risk stratification / prophylaxis / behavioral interventions:** **Not applicable / no data.**

---

## 14. Other Species / Natural Disease

- **Model-relevant ortholog taxonomy:** Mouse, **_Mus musculus_ (NCBITaxon:10090)**; mouse ortholog **_Kcnd2_**, **MGI:102663** (https://www.informatics.jax.org/marker/MGI:102663).
- **Orthologous gene:** Kv4.2/_Kcnd2_ is evolutionarily conserved across vertebrates; the disease-relevant residues (e.g., V404 in the S6 helix) are described as conserved (Lee 2014).
- **Naturally occurring disease in other species / veterinary relevance / zoonotic potential:** **None reported / not applicable.** No OMIA entry for a naturally occurring _KCND2_ disorder was retrieved.
- **Comparative biology:** Disease modeling relies on engineered (knock-in/knockout) rodents rather than naturally occurring animal disease (see §15).

---

## 15. Model Organisms

- **Mouse (NCBITaxon:10090):**
  - **Kv4.2 V404M knock-in (patient-variant) model.** Heterozygous **Kv4.2(V404M/+) mice show >50% mortality during early development** and **4–5 Hz spike–wave epileptiform discharges**, predominantly during inactivity, with **>80% occurring during non-REM sleep**; they also show altered exploratory behavior, social interaction, fear conditioning, and spatial memory (Baylor College of Medicine thesis/report, https://digitalcommons.library.tmc.edu/baylor_docs/8951; abstract-level source — full methods/sample sizes not independently verified). This model **recapitulates key human features** (epileptiform activity, behavioral/cognitive abnormalities, early mortality) and supports a GOF mechanism for V404M.
  - **Kv4.2 knockout mice.** Used to establish Kv4.2's physiological role: knockout **nearly eliminates A-type K⁺ current from CA1 apical dendrites** and increases back-propagating action-potential amplitude and dendritic Ca²⁺ influx, lowering the threshold for LTP induction (PMC1464206). Knockout seizure phenotypes are **less consistent** across studies — one study reported no spontaneous epilepsy phenotype, another reported increased mortality after kainate (AES abstract, https://aesnet.org/abstractslisting/kv4-2-knockout-increases-seizure-susceptibility). This divergence (KO = loss-of-function vs. V404M knock-in = gain-of-function) illustrates that the **human disease mechanism is variant-specific**, which the knock-in model captures better than the knockout.
- **In vitro / cellular models:** **Xenopus oocyte** two-electrode voltage-clamp heterologous expression of mutant vs. wild-type Kv4.2 (± KChIP2, DPP6) is the principal functional-characterization system for variant interpretation (Zhang 2021; Lee 2014).
- **Model limitations:** Mouse EEG/behavioral phenotypes approximate but do not fully reproduce human cognitive/autistic features; the knockout does not model the dominant GOF human variants; in vitro oocyte systems capture channel biophysics but not neural-circuit consequences.
- **Resources:** MGI marker MGI:102663 (mouse _Kcnd2_).

---

## Evidence Summary & Source Quality

| Source | Type | Identifier | Used for |
|---|---|---|---|
| Lee, Lin, Kornblum, Papazian, Nelson. _Hum Mol Genet_ 2014;23(13):3481–3489 | Human clinical + in vitro | **PMID 24501278**, PMC4049306, DOI 10.1093/hmg/ddu056 | Founding de novo V404M in MZ twins; GOF/slowed inactivation |
| Zhang, Tachtsidis, Schob, … Bähring. _Hum Mol Genet_ 2021;30(23):2300–2314 | Human clinical + in vitro | **PMID 34245260**, PMC8600029, DOI 10.1093/hmg/ddab192 | 6-patient cohort; variants E323K/P403A/V404L/V404M; mixed LOF/GOF gating |
| Kalm, Schob, … Kindler. _Am J Hum Genet_ 2024;111(6) | Human clinical + in vitro (KCND1, related) | **PMID 38772379**, PMC11179411, DOI 10.1016/j.ajhg.2024.04.019 | Differential dx / Kv4 family context (X-linked KCND1 disorder — distinct) |
| OMIM *605410 (KCND2 gene) | Aggregated | OMIM 605410 | Gene info; V404M allelic variant = VUS |
| MONDO / Concept Library | Aggregated ontology | MONDO:1040003 | Disease definition, clinical summary, ClinGen MODERATE (approved 2026-02-04) |
| NCBI Gene / Ensembl / UniProt / HPA | Aggregated | Gene 3751, ENSG00000184408, Q9NZV8 | Gene/protein identifiers, channel assembly |
| MGI | Model organism DB | MGI:102663 | Mouse ortholog |
| Baylor thesis + Kv4.2 physiology papers (PMC1464206) | Model organism / in vitro | (as linked) | V404M mouse phenotype; dendritic A-current physiology |

**Evidence caveats:** (1) The total human cohort is very small (~8 individuals), so frequencies are qualitative and epidemiology/prognosis/treatment data are largely **absent**. (2) **PMC blocked automated full-text retrieval**, so clinical/functional details were drawn from Europe PMC API metadata/abstract summaries and from database records; long abstracts were available only as summaries with short (<125-character) verbatim phrases, so most "quotes" here are marked as paraphrase. (3) The gain- vs loss-of-function mechanism is **variant-specific and still being refined**; OMIM still flags the index V404M variant as uncertain significance while ClinGen rates the gene–disease relationship MODERATE. (4) The V404M mouse mortality/EEG figures come from an abstract/thesis-level source not independently verified against the full paper.

**Sources (URLs):**
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8600029 (Zhang 2021; via Europe PMC API)
- https://pubmed.ncbi.nlm.nih.gov/24501278/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC4049306 (Lee 2014)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11179411 (Kalm 2024, KCND1)
- https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:1040003/
- https://www.ncbi.nlm.nih.gov/gene/3751 ; https://www.proteinatlas.org/ENSG00000184408-KCND2
- https://panelapp-aus.org/panels/250/gene/KCND2/ ; https://clinvarminer.genetics.utah.edu/variants-by-condition/Neurodevelopmental%20disorder/gene/KCND2
- https://www.informatics.jax.org/marker/MGI:102663
- https://digitalcommons.library.tmc.edu/baylor_docs/8951 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC1464206

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1093/hmg/ddab192` (2 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 27 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 14 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:1040003` (10 mentions) - the report calls it "KCND2-related neurodevelopmental disorder with or without seizures", "Aggregated ontology"; MONDO calls it **KCND2-related neurodevelopmental disorder with or without seizures**
- `UBERON:0000955` (1 mention) - the report calls it "Organ level:** Primarily the **brain"; UBERON calls it **brain**
- `NCBITaxon:10090` (2 mentions) - the report calls it "Model-relevant ortholog taxonomy:** Mouse, **_Mus musculus", "Mouse"; NCBITaxon calls it **Mus musculus**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:1040003` - called "KCND2-related neurodevelopmental disorder with or without seizures", "Aggregated ontology"
- `NCBITaxon:10090` - called "Model-relevant ortholog taxonomy:** Mouse, **_Mus musculus", "Mouse"
- `MGI:102663` - called "mouse _Kcnd2", "Model organism DB"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:102663` (6 mentions), reported as "mouse _Kcnd2", "Model organism DB"