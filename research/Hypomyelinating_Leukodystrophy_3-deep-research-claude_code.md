---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:49:08.211789'
end_time: '2026-12-05T01:53:35.229311'
duration_seconds: 267.02
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 3
  mondo_id: MONDO:0009843
  category: Mendelian
  causal_genes: AIMP1
  omim_id: OMIM:260600
  synonyms: hypomyelinating leukodystrophy type 3; leukodystrophy, hypomyelinating,
    type 3; AIMP1 leukodystrophy; HLD3; Pelizaeus-Merzbacher-like disease due to AIMP1
    mutation; leukodystrophy caused by mutation in AIMP1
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
  web_search_requests: 6
  num_turns: 14
  total_cost_usd: 0.8689989750000001
  session_id: a337cf4b-e849-4fea-b70d-725fbed2b2dc
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 48
  retrieval_calls: 46
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 23
  verified: 23
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:26173967
  - PMID:24958424
  quotes_not_checkable: 2
  relevance_assessed: 23
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0009843
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 3
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 3
- **MONDO ID:** MONDO:0009843 (if available)
- **Causal gene(s):** AIMP1
- **OMIM:** OMIM:260600
- **Synonyms:** hypomyelinating leukodystrophy type 3; leukodystrophy, hypomyelinating, type 3; AIMP1 leukodystrophy; HLD3; Pelizaeus-Merzbacher-like disease due to AIMP1 mutation; leukodystrophy caused by mutation in AIMP1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 3** covering all of the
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

Still gathering sources. PubMed article pages block automated fetches, so I'm getting the abstracts through the NCBI E-utilities API instead.

# Hypomyelinating Leukodystrophy 3 (HLD3; MONDO:0009843; OMIM 260600): research report on the AIMP1-related disorder

**How this report was built.** It covers the disorder with MONDO:0009843 and OMIM 260600, which is caused by biallelic variants in **AIMP1** (4q24). AIMP1 encodes "aminoacyl tRNA synthetase complex-interacting multifunctional protein 1", also called p43 or EMAP-II precursor. HLD3 is not the AIMP2- or EPRS1-related leukodystrophies.

**What this report could not access:**
- PubMed article pages and PMC full texts returned bot-check pages. OMIM returned HTTP 403.
- Evidence therefore comes from abstracts retrieved through the NCBI E-utilities and Europe PMC REST APIs, plus NCBI MedGen, GeneBe and secondary web snippets.
- The full text of the index paper (Feinstein et al., 2010) could not be retrieved. Its patient count, age at onset, MRI details and the HGVS name of the founder variant are therefore not verified here.
- Ontology terms (HPO, GO, CL, UBERON, NCIT) are given **as labels only**. Their numeric IDs were not retrieved in this session and should be resolved against the ontologies before loading.

---

## 1. Disease information

**Overview.** HLD3 is an "autosomal recessive severe neurologic disorder characterized by early infantile onset of global developmental delay, lack of development, lack of speech acquisition, and peripheral spasticity" (OMIM text via NCBI MedGen, https://www.ncbi.nlm.nih.gov/medgen/342403).

It was first described in a consanguineous Israeli Bedouin kindred "with clinical and radiological findings compatible with PMLD" (Pelizaeus-Merzbacher-like disease). In that family, "a homozygous frameshift mutation that fully abrogates the main active domain of AIMP1" was found (Feinstein et al., *Am J Hum Genet* 2010;87:820–828, **PMID 21092922**, DOI 10.1016/j.ajhg.2010.10.016).

**Nosology is disputed.** Two letters to the journal argued that AIMP1 disease is not a true PMLD:
- Biancheri et al., 2011, **PMID 21397066**.
- Boespflug-Tanguy et al., 2011, **PMID 21397067**, titled "Neurodegenerative disorder related to AIMP1/p43 mutation is not a PMLD".

Secondary summaries of these letters say they proposed "a primitive severe axonal disease" and features "consistent with a cortical disease rather than a primary hypomyelinating disorder" (search snippets of PMC3059435 and PMC3059415). Later case series describe the condition as primarily neurodegenerative or neuronal:
- Armstrong et al., 2014, **PMID 24958424**: "AIMP1 deficiency presents as a cortical neurodegenerative disease with infantile onset".
- Accogli et al., 2019, **PMID 30486714**: "Biallelic Loss-of-Function Variants in AIMP1 Cause a Rare Neurodegenerative Disease".

**Identifiers** (MedGen 342403):

| Resource | ID |
|---|---|
| MONDO | MONDO:0009843 |
| OMIM | 260600 (phenotype); gene AIMP1 at 4q24 |
| Orphanet | ORPHA:280293, "Pelizaeus-Merzbacher-like disease due to AIMP1 mutation" (mirrored at https://iegext02.helmholtz-munich.de/phenodis/disease/show/3716) |
| UMLS CUI | C1850053 |
| KEGG DISEASE | H00679, hypomyelinating leukodystrophy group (https://www.kegg.jp/entry/H00679) |
| ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific MeSH descriptor was found; it is likely indexed under leukodystrophy or hereditary CNS demyelinating diseases (unverified). |

**Synonyms.** From the template and MedGen: HLD3; leukodystrophy, hypomyelinating, 3; AIMP1 leukodystrophy; Pelizaeus-Merzbacher-like disease due to AIMP1 mutation; "Pelizaeus-Merzbacher-like disease, autosomal recessive, 2"; "Perinatal Sudanophilic leukodystrophy" (a historical OMIM synonym).

**Source of evidence.** All evidence is aggregated from case reports and families. Fewer than about 25 patients are published. There are no EHR or registry data.

---

## 2. Etiology

**Causal factors.** HLD3 is genetic: homozygous or biallelic loss-of-function variants in AIMP1 (PMIDs 21092922, 24958424, 30486714, 33402283, 36652953). No environmental, infectious or other non-genetic cause has been reported.

**Genetic risk factors.**
- ClinGen classifies the AIMP1–HLD3 relationship as **Definitive**. Its curation includes "seven variants (3 frameshift, 2 nonsense, 1 missense, 1 splice-site) reported in 18 probands" (secondary search snippet of the ClinGen curation; not opened directly).
- Parental consanguinity is the main risk factor. Most reported families are consanguineous (Bedouin, Saudi, Pakistani, Iranian, and others: PMIDs 21092922, 30477741, 26173967).

**Protective factors and gene–environment interactions.** None are known. Not applicable.

---

## 3. Phenotypes

The core phenotype has onset in early infancy. It is severe and progressive (neurodegenerative), with microcephaly, developmental arrest, epilepsy, spasticity, and hypomyelination with cerebral atrophy.

- Quental et al. 2023 summarise the defining features as "microcephaly, axial hypotonia, epilepsy, spasticity and developmental delay" (**PMID 36652953**).
- Hori et al. 2021 summarise them as "hypomyelination, microcephaly, seizures and decreased life expectancy" (**PMID 33402283**).

| Phenotype (suggested HPO label) | Type | Onset / course | Evidence | Approximate frequency* |
|---|---|---|---|---|
| Global developmental delay; absent speech | Sign | Early infancy; developmental arrest | MedGen; PMIDs 24958424, 33402283, 36652953 | Nearly all |
| Microcephaly (often progressive; "Progressive microcephaly") | Physical | Congenital or acquired in infancy | PMIDs 24958424, 30477741, 30828585, 36652953 | Most |
| Seizure; epileptic spasms; refractory epilepsy | Sign | Often from about 3 months ("refractory epilepsy from age 3 months", PMID 33402283) | PMIDs 24958424 ("intractable epileptic spasms"), 30828585, 33402283, 36652953 | Most |
| Appendicular spasticity; spastic paraparesis or quadriparesis; pyramidal signs | Sign | Infancy; progressive | MedGen; PMID 33402283 | Most |
| Axial hypotonia | Sign | Infancy | MedGen; PMID 36652953 | Frequent |
| Hypomyelination / leukodystrophy (CNS hypomyelination) | Imaging | Seen on infant MRI | PMIDs 21092922, 33402283 ("profound myelination delay"), 36652953 | Most, but deep white matter is preserved in one family (PMID 30477741) |
| Cerebral atrophy (global brain atrophy); corpus callosum atrophy | Imaging | Progressive on serial MRI | PMIDs 24958424, 33402283, 30477741, 36652953 | Most |
| Pontocerebellar hypoplasia; simplified gyral pattern | Imaging | Congenital | PMID 30924036 | 1 patient |
| Opisthotonus (congenital) | Sign | Neonatal | PMID 30828585 (twins) | Rare |
| Failure to thrive | Sign | Infancy | MedGen; PMIDs 30477741, 33402283 | Frequent |
| Nystagmus; exotropia; visual impairment; slow pupillary light response | Sign | Infancy | MedGen (HPO annotations) | Unknown |
| Peripheral neuropathy (abnormal nerve conduction) | Sign / electrophysiology | Childhood | PMID 33402283 | 1 report, rarely tested |
| Joint contractures; kyphoscoliosis; lower-limb amyotrophy | Sign (secondary) | Progressive | MedGen | Unknown |
| Coarse facial features; projectile vomiting; premature delivery | Sign | — | MedGen | Unknown |
| Flaccid paralysis | Sign | — | PMID 36652953 | 1 patient |
| Reduced NAA on MR spectroscopy | Laboratory / imaging | — | PMID 30828585 (proposed biomarker); NAA was preserved in PMID 30477741 | Variable |

\*Frequencies are qualitative and inferred from case reports. No cohort percentages exist.

**Allelic spectrum beyond HLD3:**
- Homozygous missense AIMP1 variants p.(Gly299Arg) and p.(Val176Gly) cause "autosomal recessive intellectual disability without neurodegeneration" (Iqbal et al. 2016, **PMID 26173967**).
- A homozygous c.223G>A variant that disrupts splicing causes autosomal recessive hereditary spastic paraplegia (linkage LOD 4.6; Morais et al. 2025, **PMID 39726207**).
- A milder imaging phenotype with "preservation of the deep white matter" was seen with homozygous p.(Asp306Gly) in 6 relatives (BoAli et al. 2019, **PMID 30477741**).

**Quality of life.** No formal QoL instrument data (EQ-5D, SF-36) exist. Patients are profoundly dependent: non-verbal, non-ambulatory, with refractory seizures.

---

## 4. Genetic and molecular information

**Gene.** AIMP1 (aliases p43, SCYE1, EMAP2) at 4q24 (MedGen). The MANE Select transcript is NM_001142416.2 / NP_001135888.2 (GeneBe). Older reports use NM_004757.3 (PMID 33402283). The HGNC ID, NCBI Gene ID and UniProt accession were not retrieved in this session.

**Reported pathogenic variants (all germline, biallelic):**

| Variant | Type | Phenotype | Reference |
|---|---|---|---|
| Homozygous frameshift "fully abrogates the main active domain" (Bedouin founder; HGVS not retrieved) | Frameshift | PMLD-like HLD3 | PMID 21092922 |
| c.292_293del, p.(Gln98ValfsTer30), rs387906865 | Frameshift, predicted NMD | HLD3. ClinVar: Pathogenic (one submission, no stars). gnomAD exomes AF 1.37×10⁻⁶ (2/1,461,318), 0 homozygotes | GeneBe https://genebe.net/variant/hg38/rs387906865 |
| c.115C>T, p.(Gln39*) | Nonsense | HLD3 with peripheral neuropathy (Filipino boy); also monozygotic twins | PMIDs 33402283, 30828585 |
| Homozygous truncating, g.107248613C>T | Nonsense | Cortical neurodegeneration, premature death | PMID 24958424 |
| c.191_192delAA, p.(Gln64Argfs*25) | Frameshift | Severe neurodegeneration (French-Canadian) | PMID 30486714 |
| c.160delA, p.(Lys54Asnfs) | Frameshift | Pontocerebellar hypoplasia | PMID 30924036 |
| c.603+1G>A → in-frame p.(Val194_Gln201del) in the tRNA-binding domain | Splice site | HLD3 (2-year-old girl) | PMID 36652953 |
| c.917A>G, p.(Asp306Gly) | Missense | Milder HLD3 with preserved deep white matter | PMID 30477741 |
| p.(Gly299Arg), p.(Val176Gly) | Missense | Intellectual disability without neurodegeneration | PMID 26173967 |
| c.223G>A (exon 3 donor site lost → premature stop) | Missense acting on splicing | Hereditary spastic paraplegia | PMID 39726207 |

On the "292CA" frameshift:
- The HLD3-associated mutant studied in cells by Takeuchi et al. (PMID 32384815) is described as the "292CA frameshift".
- It most likely corresponds to c.292_293del (rs387906865). Whether it is the Bedouin founder allele was **inferred, not verified**.

**Functional consequence.**
- Truncating variants cause loss of function.
- Frameshift and nonsense alleles predict loss of the protein's main active domain (PMID 21092922).
- In cells, mutant proteins also form lysosomal aggregates. The frameshift-specific peptide "specifically interacts with actin to block actin fiber formation" (PMID 32384815). This raises a possible additional toxic gain of function (in vitro only).
- Genotype–phenotype trend: truncating alleles give severe neurodegenerative HLD3, while some missense alleles give milder ID, HSP, or preserved white matter (PMIDs 26173967, 30477741, 39726207).

**Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities (no CNV or deletion cases found), somatic variants.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. Not applicable.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Initiating lesion.** Biallelic truncating, splice or (less often) missense AIMP1 variants (germline). **Leads to:**
2. **Loss of functional AIMP1/p43 protein.** Truncation removes the main active domain (PMID 21092922). The splice variant deletes residues 194–201 in the tRNA-binding domain (PMID 36652953). **Results in branch A and/or branch B:**
   - **2A. Translation-machinery branch.** AIMP1 is a scaffold of the multi-tRNA synthetase complex (MSC). Its N-terminal helix forms a coiled coil with ArgRS, and the ArgRS–GlnRS subcomplex is "further anchored to AIMP2/p38 through interaction with AIMP1". Mutating AIMP1 "destabilized the N-terminal helix of ArgRS and abrogated its catalytic activity" (Fu et al. 2014, **PMID 25288775**; structural/in vitro). **Inferred to lead to** impaired arginyl-tRNA charging and protein synthesis in highly demanding neurons and/or oligodendrocytes. This has *not* been demonstrated in patient cells. It is supported by analogy with other aminoacyl-tRNA synthetase leukodystrophies such as RARS1 and AIMP2 disease (PMIDs 29215095, 35140751).
   - **2B. Neurofilament / cytoskeleton branch.** AIMP1 (MSC p43) binds neurofilament light chain (NF-L) and "is essential for neurofilament (NF) assembly and axon maintenance". Loss of AIMP1 disorganizes the axonal neurofilament network and alters NF phosphorylation (Zhu et al. 2009, **PMID 19717447**; mouse). **Leads to:**
3. **Axonal degeneration and neuronal dysfunction.** In knockout mice: motor-neuron axon degeneration, neuromuscular junction defects, muscle atrophy and motor dysfunction (PMID 19717447). In human cells, mutant AIMP1 aggregates in lysosomes and inhibits neuronal differentiation (N1E-115 cells, **PMID 32384815**; in vitro). **Leads to:**
4. **Cortical neuronal loss with secondary failure of myelination.** In patients: progressive cerebral atrophy and profound myelination delay (PMIDs 24958424, 33402283). Whether hypomyelination is primary (oligodendrocyte) or secondary to axonal or neuronal loss is **unresolved**. Several authors favour a primary neuronal or axonal process (PMIDs 21397067, 24958424, 32384815). Peripheral-nerve involvement (PMID 33402283) supports an axonal component. **Results in:**
5. **Clinical manifestations.** Microcephaly, developmental arrest, refractory epilepsy (cortical dysfunction), spasticity (corticospinal tract involvement), neuropathy, failure to thrive, and early death (PMIDs 24958424, 33402283, 36652953).

**AIMP1's other roles (relevance unproven).** Secreted AIMP1/EMAP-II acts as a cytokine:
- In TLR4–JNK signalling, it is phosphorylated at Ser140, releasing gp96 (PMID 20510162).
- It is needed for TH1 polarization in dendritic cells (PMID 29379495).
- It promotes inflammatory osteoclastogenesis (PMID 25617125).

No immune mechanism has been shown in HLD3.

**Suggested ontology terms (labels only):**
- GO: tRNA aminoacylation for protein translation; arginyl-tRNA aminoacylation; neurofilament cytoskeleton organization; axon development; myelination; negative regulation of neuron differentiation (mutant effect); lysosome (CC); aminoacyl-tRNA synthetase multienzyme complex (CC).
- CL: neuron; motor neuron; cerebral cortex neuron; oligodendrocyte.

**Molecular profiling.** No transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data specific to HLD3 were found.

---

## 7. Anatomical structures affected

**Organ and system level.**
- Primary: the central nervous system, including cerebral cortex, cerebral white matter, corpus callosum, and, in one case, pons and cerebellum (PMIDs 24958424, 30477741, 30924036).
- Secondary: peripheral nerves (PMID 33402283), skeletal muscle (amyotrophy), and the musculoskeletal system (contractures, kyphoscoliosis), plus visual pathways (MedGen).

**Tissue and cell level.** Neurons (cortical; motor neurons in the mouse model) and their axons. Oligodendrocyte and myelin involvement is suggested by imaging, but no primary oligodendrocyte defect has been demonstrated.

**Subcellular level.**
- Cytoplasmic MSC complex (PMID 25288775).
- Neurofilament / axonal cytoskeleton (PMID 19717447).
- Lysosome, where mutant protein aggregates (PMID 32384815).

**Suggested UBERON labels:** brain; cerebral cortex; white matter of cerebrum; corpus callosum; pons; cerebellum; peripheral nerve; spinal cord.

**Lateralization.** Bilateral and symmetric (imaging reports).

---

## 8. Temporal development

- **Onset.** Neonatal to early infantile, and insidious. Congenital opisthotonus is reported in twins (PMID 30828585); epilepsy starts around 3 months (PMID 33402283).
- **Progression.** Rapid, progressive neurodegeneration. Armstrong et al. describe "rapid decline leading to premature death" (abstract paraphrase, PMID 24958424). Serial MRI shows progressive atrophy (PMID 33402283).
- **Course and duration.** Chronic and lifelong. No remissions are reported.
- **Formal staging.** None exists.
- **Critical period.** The first months of life, during peak myelination and neuronal development. This is inferred.

---

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive (Orphanet via PhenoDis; MedGen). Parents are heterozygous carriers (PMID 33402283).
- **Penetrance and expressivity.** Penetrance appears complete for truncating alleles. Expressivity is allele-dependent, ranging from a severe HLD3/PCH spectrum to ID without neurodegeneration and HSP (PMIDs 26173967, 30924036, 39726207).
- **Not reported:** anticipation, germline mosaicism.
- **Prevalence and incidence.** Unknown, ultra-rare. Roughly 18 probands appear in the ClinGen curation (secondary snippet).
- **Founder effect.** The Bedouin frameshift was absent from 250 Bedouin controls (PMID 21092922), so no population frequency is established.
- **Ancestry of reported families:** Israeli Bedouin, Saudi, Pakistani, Iranian, French-Canadian, Filipino, Portuguese/European (PMIDs as in §4).
- **Carrier frequency.** No figure has been established. The gnomAD AF for rs387906865 is about 1.4×10⁻⁶ (GeneBe).
- **Sex ratio.** Both sexes are affected, consistent with recessive inheritance.

---

## 10. Diagnostics

**MRI.** Hypomyelination (profound myelination delay), progressive cortical and cerebral atrophy, and thin or atrophic corpus callosum (PMIDs 33402283, 30477741, 36652953). Pontocerebellar hypoplasia and simplified gyri are possible (PMID 30924036). Deep white matter may be preserved with a missense allele (PMID 30477741).

**MR spectroscopy.** Reduced N-acetylaspartate (NAA) is proposed as a biomarker (PMID 30828585) but is not universal (PMID 30477741).

**Electrophysiology.** EEG is abnormal, with epileptic spasms (MedGen; PMID 24958424). Nerve conduction studies are abnormal, indicating peripheral involvement (PMID 33402283).

**Genetic testing.**
- Exome sequencing is the main diagnostic route (PMIDs 36652953, 39726207). Homozygosity mapping was used in the index family (PMID 21092922).
- A leukodystrophy or hypomyelination gene panel including AIMP1, AIMP2, PLP1, GJC2, POLR3A/B and others is appropriate.
- AIMP1 should be added to pontocerebellar hypoplasia (PCH) panels (PMID 30924036).
- cDNA studies or minigene assays can confirm splice effects (PMIDs 36652953, 39726207).
- Not relevant: CMA, karyotype, FISH, mtDNA testing, repeat-expansion testing.

**Differential diagnosis (suggested):**
- Pelizaeus-Merzbacher disease (PLP1, X-linked).
- PMLD1 (GJC2).
- AIMP2-related leukodystrophy. Shukla et al. report an AIMP2 phenotype with "marked similarity with that of hypomyelinating leukodystrophy-3" (J Hum Genet 2018; https://www.nature.com/articles/s10038-017-0363-1).
- Other aminoacyl-tRNA synthetase leukodystrophies (RARS1, EPRS1).
- POLR3-related HLD (PMID 21855841).
- Pontocerebellar hypoplasias.
- Early infantile epileptic encephalopathies with microcephaly.

**Screening.** There is no newborn screening. Carrier and cascade testing are possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival.** Life expectancy is reduced ("decreased life expectancy", PMID 33402283; "premature death", PMID 24958424). No survival statistics or median age at death were retrievable.
- **Disability.** Severe and lifelong: absent speech, absent motor milestones, spastic quadriparesis, refractory epilepsy, contractures and scoliosis (MedGen; PMIDs 30828585, 33402283).
- **Likely complications.** Failure to thrive and feeding difficulty; contractures and scoliosis. Aspiration risk is inferred.
- **Prognosis by genotype.** Missense alleles may carry a better prognosis (PMIDs 26173967, 30477741, 39726207).
- **Prognostic biomarkers.** None are validated.

---

## 12. Treatment

**Disease-modifying therapy.** None. No clinical trials were found.

**Preclinical.** Ibuprofen reversed mutant-induced inhibition of neuronal differentiation and the lysosomal localization of mutant AIMP1 in N1E-115 cells (PMID 32384815). The authors call it "the first chemical that restores such cells in vitro". This is an **in vitro finding only**, with no clinical data.

**Supportive care (standard for severe HLD; no AIMP1-specific guideline):**
- Antiseizure medication. Epilepsy is often refractory (PMIDs 33402283, 36652953).
- Antispasticity treatment.
- Nutritional support and gastrostomy as needed.
- Physiotherapy and orthopaedic management of contractures and scoliosis.
- Vision support.
- Palliative care.

**Suggested NCIT labels:** Anticonvulsant; Physical Therapy; Enteral Nutrition; Gastrostomy; Palliative Care; Genetic Counseling.

**Not available:** gene, cell or RNA therapy; pharmacogenomic data.

---

## 13. Prevention

- **Primary prevention:** genetic counseling of carrier couples, especially in consanguineous communities; prenatal diagnosis or preimplantation genetic testing for known familial variants.
- **Secondary prevention:** early exome sequencing in infants with microcephaly, epilepsy and hypomyelination.
- **Tertiary prevention:** seizure control, nutrition, and orthopaedic and respiratory care.
- No vaccines, prophylaxis or public-health interventions are applicable.

---

## 14. Other species and natural disease

- No naturally occurring AIMP1 disease in animals was found. An OMIA search was not performed successfully.
- AIMP1 is conserved in vertebrates. The mouse ortholog Aimp1 (MSC p43) is the basis of the knockout model (PMID 19717447).
- Ortholog NCBI Gene and Taxon IDs were not retrieved. There is no zoonotic relevance.

---

## 15. Model organisms

**Mouse knockout (Zhu et al. 2009, PNAS 106:15944–15949, PMID 19717447, PMC2747223)** (MGI listing for OMIM:260600: https://www.informatics.jax.org/disease/OMIM:260600):
- **Phenotypes:** motor-neuron axon degeneration, neuromuscular junction defects, muscle atrophy and motor dysfunction. At 2 months, axonal neurofilaments are disorganized, with fewer and shorter fibrils, and NF phosphorylation is altered.
- **Recapitulation:** reproduces the axonal and motor components (spasticity, amyotrophy, neuropathy).
- **Limitations:** CNS hypomyelination, microcephaly and epilepsy were not reported in the abstract.

**Cellular model.** N1E-115 neuroblastoma cells expressing HLD3 mutants (292CA frameshift, Q39X) show lysosomal aggregation and impaired differentiation, reversed by ibuprofen (PMID 32384815).

**Other.** AIMP1 knockout or knockdown also appears in MPTP Parkinson's disease mouse models, in a neuroinflammation context (search snippet; not specific to HLD3).

**Not found:** zebrafish, Drosophila, iPSC or organoid models of HLD3.

---

## Key sources

- Feinstein M et al. 2010, Am J Hum Genet, PMID 21092922 (index family)
- Biancheri R et al. 2011, PMID 21397066; Boespflug-Tanguy O et al. 2011, PMID 21397067 (nosology letters)
- Armstrong L et al. 2014, Neurogenetics, PMID 24958424
- Iqbal Z et al. 2016, Eur J Hum Genet, PMID 26173967
- BoAli A et al. 2019, Pediatr Neurol, PMID 30477741
- Accogli A et al. 2019, J Child Neurol, PMID 30486714; Accogli A et al. 2019, Neurogenetics, PMID 30924036
- Khan et al. 2019, Child Neurol Open, PMID 30828585
- Hori I et al. 2021, Brain Dev, PMID 33402283
- Quental R et al. 2023, Neuropediatrics, PMID 36652953
- Morais S et al. 2025, Clin Genet, PMID 39726207
- Zhu X et al. 2009, PNAS, PMID 19717447
- Fu Y et al. 2014, PNAS, PMID 25288775
- Takeuchi Y et al. 2020, Medicines, PMID 32384815
- Databases and web sources:
  - [MedGen 342403](https://www.ncbi.nlm.nih.gov/medgen/342403)
  - [PhenoDis/Orphanet 280293](https://iegext02.helmholtz-munich.de/phenodis/disease/show/3716)
  - [GeneBe rs387906865](https://genebe.net/variant/hg38/rs387906865)
  - [KEGG H00679](https://www.kegg.jp/entry/H00679)
  - [MGI OMIM:260600](https://www.informatics.jax.org/disease/OMIM:260600)
  - [Shukla et al., J Hum Genet 2018 (AIMP2)](https://www.nature.com/articles/s10038-017-0363-1)
  - [Alzforum summary of Zhu 2009](https://alzforum.org/node/39126)
- Europe PMC REST API abstract records for each of the PMIDs above

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 23 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 23 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26173967` *(abstract only)*: "autosomal recessive intellectual disability without neurodegeneration"
  - closest text in source: "Here, we present two consanguineous families from Pakistan and Iran, presenting with moderate to severe intellectual disability, global developmental delay, and speech impairment without neurodegeneration"
- `PMID:24958424` *(abstract only)*: "rapid decline leading to premature death"
  - closest text in source: "This female showed early-onset developmental arrest, intractable epileptic spasms, microcephaly, and a rapid clinical course leading to premature death, associated with cerebral atrophy and myelin deficiency on brain MRI"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC3059435`: "consistent with a cortical disease rather than a primary hypomyelinating disorder"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC3059415`: "consistent with a cortical disease rather than a primary hypomyelinating disorder"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0009843` (3 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 3**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`.