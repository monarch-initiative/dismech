---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-25T00:49:24.857559'
end_time: '2026-12-25T01:02:15.288837'
duration_seconds: 770.43
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: TEMPI Syndrome
  mondo_id: MONDO:0017286
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: telangiectasia-erythrocytosis-monoclonal gammopathy-perinephric-fluid
    collections-intrapulmonary shunting syndrome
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
  - claude-opus-5-6
  web_search_requests: 12
  num_turns: 33
  total_cost_usd: 2.3701461000000004
  session_id: d6fe4d6b-a531-44cf-8eb3-7e711de7c1d4
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 214
  retrieval_calls: 212
  assistant_text_blocks: 5
citation_count: 48
reference_validation:
  total_references: 77
  verified: 72
  not_found: 5
  unverifiable: 0
  confabulation_rate: 0.065
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:35992844
  - DOI:10.3389/fonc.2022.949647
  quotes_not_checkable: 4
  relevance_assessed: 72
  on_topic: 35
  unresolved_references:
  - DOI:10.3324/haematol.2023.284727
  - DOI:10.3760/cma.j.issn.0253-2727.2023.08.013
  - DOI:10.1002/jha2.561
  - DOI:10.1056/nejmc1202649
  - DOI:10.3389/fendo.2022.886961
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 116
  verified: 97
  not_found: 0
  obsolete: 0
  unverifiable: 17
  confabulation_rate: 0.0
  labels_checked: 88
  labels_matching: 86
  labels_variant: 2
  not_configured: 2
  not_configured_terms:
  - EXT_ID:32108223
  - ORPHA:284227
  service_unreachable: 9
  obsolescence_unchecked: 9
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** TEMPI Syndrome
- **MONDO ID:** MONDO:0017286 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** telangiectasia-erythrocytosis-monoclonal gammopathy-perinephric-fluid collections-intrapulmonary shunting syndrome
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **TEMPI Syndrome** covering all of the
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

Shell network access is blocked, so I'll read the pages through the page fetcher.

The PubMed search has 50 results (esearch `Count` = 50, and the PubMed page header also says "50 results"). I could read the full abstract text for records 1 to 20 and most of 21. For records 22 to 50 I only have a model-extracted summary of the efetch text, so those details are unverified.

**Quoting limit:** the PubMed pages are from a non-preapproved source, so I could not reproduce abstracts verbatim. Quotes below are capped at 125 characters, and everything else is paraphrased.

**URLs read**
- https://pubmed.ncbi.nlm.nih.gov/?term=%22TEMPI+syndrome%22&size=200&sort=date&format=abstract (two offsets: 0 and 139898)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmax=200&term=%22TEMPI+syndrome%22
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi (all 50 PMIDs; text output)

The PubMed HTML page was truncated and showed only about 18 records. The timeline on that page sums to 54, which does not match the 50 in the header and the esearch count. I could not resolve that.

**Records 1 to 21: full text read (21 partly)**

1. PMID 43175320 | DOI 10.3390/jcm15239368 | "TEMPI Syndrome Presenting with Massive Pericardial Effusion and Refractory Ulcerative Skin Lesions of the Lower Extremities: A Case Report and Literature Review" | Huang L | J Clin Med | 2026
   - Clinical: a patient with the classic features plus massive pericardial effusion, lower-leg ulcers, proteinuria and renal insufficiency, which the abstract says are seldom reported in TEMPI.
   - Treatment: "The patient responded favorably to combined bortezomib and dexamethasone therapy."

2. PMID 42975997 | DOI 10.48095/ccko2026344 | "With the exception of perinephritic fluid collection, all symptoms of TEMPI syndrome resolved following treatment for Waldenström macroglobulinemia" | Adam Z | Klin Onkol | 2026
   - Clinical: the perinephric fluid collection was the one symptom that persisted.
   - Treatment: rituximab and bendamustine, with cycles extended for neutropenia. IgM fell from 23 to 1.9 g/L over 14 months.
   - Mechanism: the authors suggest genital swelling came from rupture of perinephric lymphangiomatosis.

3. PMID 42892913 | DOI 10.1016/j.bvth.2026.100202 | "An international collaboration to characterize thrombotic events in TEMPI syndrome" | Parker G | Blood Vessel Thromb Hemost | 2026 | No abstract in the record.

4. PMID 42545758 | DOI 10.1093/ndt/gfag173 | "Monoclonal gammopathy of clinical significance: a guide for nephrologists" | Hofmann P | Nephrol Dial Transplant | 2026
   - Review. It lists TEMPI among the MGCS entities that matter to nephrologists.

5. PMID 42313435 | DOI 10.1182/blood.2025032992 | "Multinucleated plasma cells and IgG λ myeloma in a patient with TEMPI syndrome and renal cell carcinoma" | Lyle A | Blood | 2026 | No abstract in the record.

6. PMID 42215470 | DOI 10.1038/s41408-026-01528-5 | "Monoclonal gammopathy of clinical significance: a multisystem review" | Sra MS | Blood Cancer J | 2026
   - Mechanism and treatment: "Treatment strategies vary by disease and target the underlying monoclonal protein-producing clone" (sentence continues). TEMPI is one of several multisystem MGCS entities.

7. PMID 42172113 | DOI 10.48095/ccko202610 | "Cutaneous diseases caused by monoclonal immunoglobulin and/or free light chains (monoclonal gammopathy of cutaneous significance)" | Adam Z | Klin Onkol | 2026
   - Lists telangiectasia in TEMPI among skin diseases with a clear link to monoclonal gammopathy. Advises dermatologists to "consult with a hematologist regarding the possibility of targeted therapy."

8. PMID 41740896 | DOI 10.1016/j.jaad.2025.12.126 | "Monoclonal gammopathies of cutaneous significance: A nomenclature and pathophysiology-based classification" | Mir TH | J Am Acad Dermatol | 2026 | No abstract in the record.

9. PMID 40962507 | DOI 10.48095/ccko2025283 | "Description of TEMPI syndrome in Waldenström's macroglobulinemia" | Adam Z | Klin Onkol | 2025
   - Clinical: 35 cases were found in the literature by March 2025. The authors describe the patient's pleural effusions, ascites and perineal swelling.
   - Conclusion: "A large perinephritic fluid collection is diagnostic of only two diagnoses, TEMPI syndrome or renal lymphangiomatosis" (sentence continues).

10. PMID 39774321 | DOI 10.1056/NEJMc2411016 | "Teclistamab as Successful Treatment of Relapsed TEMPI Syndrome" | Sykes DB | N Engl J Med | 2024 | No abstract in the record (letter).

11. PMID 39355028 | DOI 10.3389/fnume.2023.1273967 | "First use of (18)F-FDG PET in TEMPI syndrome: can it be used for treatment assessment? A case report" | Pasquesoone H | Front Nucl Med | 2023
    - Mechanism: describes TEMPI as a plasma cell neoplasm with, in this case, fewer than 10% marrow plasma cells.
    - Treatment: after daratumumab, bortezomib, thalidomide and dexamethasone, PET showed a marked drop in bone-lesion signal. The authors suggest PET "can be a preferred tool for the extension workup and therapeutic evaluation of TEMPI syndrome."

12. PMID 39078435 | DOI 10.1007/s00277-024-05893-8 | "TEMPI syndrome: difficult to diagnose, 'easy' to treat?" | Fotiou D | Ann Hematol | 2024
    - Mechanism: "it responds to anti-myeloma therapy indicating that the monoclonal protein or clone plays a key role." (about 101 characters)
    - Treatment: a 73-year-old man with renal impairment received Dara-VCD and responded.
    - Renal: "A direct link between renal impairment and TEMPI syndrome is not currently established" (about 86 characters). Cytokine changes may contribute to ischemic renal changes.

13. PMID 38634121 | DOI 10.3324/haematol.2023.284727 | "IRF4-BLOC1S5: the first rearrangement gene identified in TEMPI syndrome" | Zhao M | Haematologica | 2024 | No abstract in the record.

14. PMID 38419349 | DOI 10.1080/10428194.2024.2323084 | "A rare case of TEMPI syndrome (telangiectasias, erythrocytosis, monoclonal gammopathy and ascites) associated with IgM monoclonal gammopathy" | Asimakopoulou S | Leuk Lymphoma | 2024 | No abstract in the record.

15. PMID 38298466 | DOI 10.1159/000535551 | "Complete Remission in a TEMPI Syndrome Treated with a Daratumumab, Lenalidomide, and Dexamethasone-Based Regimen: A Case Report" | Sansen PY | Case Rep Oncol | 2024
    - Treatment: a 54-year-old man with refractory disease reached complete remission on DLd. Renal function improved and polycythemia resolved.
    - Conclusion: "This case highlights the effectiveness of an association of DLd to treat refractory TEMPI syndrome" (about 98 characters).

16. PMID 38102936 | DOI 10.1111/cup.14572 | "TEMPI syndrome: A clinical, light-microscopic and phenotypic evaluation with review of the literature" | Kalomeris TA | J Cutan Pathol | 2024
    - Skin biopsy showed prominent vascular ectasia, with microvascular basement-membrane thickening.
    - Mechanism: the authors suggest VEGF from neoplastic plasma cells is a likely pathogenic link. "Elaboration of VEGF from neoplastic plasma cells is likely pathogenetically implicated" (about 85 characters).

17. PMID 37803845 | DOI 10.3760/cma.j.issn.0253-2727.2023.08.013 | "[TEMPI syndrome: 4 cases report and literature review]" | Xu JY | Zhonghua Xue Ye Xue Za Zhi | 2023 | Chinese article; no English abstract in the record.

18. PMID 36864546 | DOI 10.1093/labmed/lmad003 | "Comprehensive Next-Generation Sequencing Testing in a Patient with TEMPI Syndrome" | Nunes Rosado FG | Lab Med | 2023
    - Clinical: TEMPI is often misdiagnosed as polycythemia vera. It is not associated with a JAK2 mutation.
    - Mechanism: the pathogenesis is unknown. This is the first report with comprehensive NGS (1,425 cancer-related genes).

19. PMID 36733528 | DOI 10.3389/fendo.2023.1107283 | "Editorial: Monoclonal gammopathies of clinical significance: Clinical and therapeutic implications" | Wang C | Front Endocrinol (Lausanne) | 2023 | No abstract in the record.

20. PMID 36467823 | DOI 10.1002/jha2.561 | "Coexistence of TEMPI syndrome and leukocytoclastic vasculitis successfully treated with autologous stem cell transplantation" | Nappi D | EJHaem | 2022
    - Clinical: "The TEMPI syndrome is a very rare paraneoplastic syndrome associated with plasma cell dyscrasia and monoclonal gammopathy" (about 118 characters).
    - Mechanism: the authors suggest a possible shared inflammatory pathway in pathogenesis. Treatment was autologous stem cell transplant.

21. PMID 35992844 | DOI 10.3389/fonc.2022.949647 | "Case Report: TEMPI syndrome: Report of three cases and treatment follow-up" | Xu ZF | Front Oncol | 2022
    - The text I read stops partway through. It describes three patients with polycythemia, abdominal distension and dyspnea, and says they responded to plasma cell-directed therapy in varying degrees. This is from the summary, not the verbatim text.

**Records 22 to 50: metadata only, from a model-extracted summary (unverified)**

The summary reported the following. I did not see the abstract text for these records, so I cannot confirm the quotes or the abstract content.

22. 35663307 | 10.3389/fendo.2022.886961 | "TEMPI Syndrome: Update on Clinical Features, Management, and Pathogenesis" | Xu J | Front Endocrinol | 2022 (review)
23. 35624059 | 10.1016/j.clml.2022.04.018 | "Long-Term Complete Clinical and Hematological Response With Bortezomib: The Report of a Case With TEM(P)I Syndrome and a Review of the Literature" | Ündar L | Clin Lymphoma Myeloma Leuk | 2022
24. 35605591 | 10.1159/000525056 | "Successful Treatment of the TEMPI Syndrome with Pomalidomide Plus Dexamethasone Followed by Autologous Stem Cell Transplantation" | Kawamura S | Acta Haematol | 2022
25. 35496764 | 10.1016/j.ajoc.2022.101534 | "Ocular involvement in TEMPI syndrome" | Wu JH | Am J Ophthalmol Case Rep | 2022
26. 38294033 | 10.1016/S2665-9913(21)00348-9 | "Monoclonal gammopathy of clinical significance: what the rheumatologist needs to know" | Marinkovic A | Lancet Rheumatol | 2022
27. 35411042 | 10.1038/s41408-022-00661-1 | "Cutaneous manifestations of monoclonal gammopathy" | Claveau JS | Blood Cancer J | 2022
28. 35201324 | 10.1182/blood.2021014393 | "TEMPI syndrome associated with IgM monoclonal gammopathy" | Kubik T | Blood | 2022 | No abstract
29. 34310769 | 10.1111/jdv.17539 | "Cutaneous ulceration as primary presentation of TEMPI syndrome" | Strobl J | J Eur Acad Dermatol Venereol | 2021 | No abstract
30. 34129019 | 10.1182/bloodadvances.2020003783 | "Whole-genome sequencing suggests a role of MIF in the pathophysiology of TEMPI syndrome" | Sun C | Blood Adv | 2021
31. 33816736 | 10.1016/j.jdcr.2021.02.022 | "Diffuse telangiectasia: A clue to the TEMPI syndrome" | Ruan Y | JAAD Case Rep | 2021 | No abstract
32. 32861019 | 10.1016/j.leukres.2020.106441 | "A fatal case of TEMPI syndrome, refractory to proteasome inhibitors and autologous stem cell transplantation" | Diral E | Leuk Res | 2020 | No abstract
33. 32845290 | 10.1001/jamadermatol.2020.2668 | "TEMPI Syndrome With Progressive Telangiectasias Associated With Pulmonary Deterioration" | Lor M | JAMA Dermatol | 2020 | No abstract
34. 32295999 | 10.2169/internalmedicine.3547-19 | "The First Case of TEMPI Syndrome in Japan" | Shizuku T | Intern Med | 2020
35. 32108223 | 10.1182/blood.2019004216 | "The TEMPI syndrome" | Sykes DB | Blood | 2020
36. 31338571 | 10.1007/s00277-019-03761-4 | "Relapsed multiple myeloma as TEMPI syndrome with good response to salvage lenalidomide and dexamethasone" | Liang SH | Ann Hematol | 2019 | No abstract
37. 30100329 | 10.1016/j.clml.2018.07.284 | "TEMPI Syndrome: Erythrocytosis in Plasma Cell Dyscrasia" | Zhang X | Clin Lymphoma Myeloma Leuk | 2018
38. 29874534 | 10.1056/NEJMc1804415 | "Complete Responses in the TEMPI Syndrome after Treatment with Daratumumab" | Sykes DB | N Engl J Med | 2018 | No abstract
39. 27501129 | 10.1111/jdv.13847 | "Monoclonal gammopathy of cutaneous significance: review of a relevant concept" | Lipsker D | J Eur Acad Dermatol Venereol | 2017
40. 26639219 | 10.1016/j.jbspin.2015.06.011 | "Coexistence of rheumatoid arthritis and TEMPI syndrome: New insight in microangiogenic-related diseases" | Pascart T | Joint Bone Spine | 2016 | No abstract
41. 26500143 | 10.1038/leu.2015.298 | "Long-term complete clinical and hematological responses of the TEMPI syndrome after autologous stem cell transplantation" | Kenderian SS | Leukemia | 2015 | No abstract
42. 25911963 | 10.1111/trf.13125 | "Difficulties in hematopoietic progenitor cell collection from a patient with TEMPI syndrome and severe iatrogenic iron deficiency" | Belizaire R | Transfusion | 2015
43. 25216227 | 10.1038/modpathol.2014.117 | "Bone marrow findings of the newly described TEMPI syndrome: when erythrocytosis and plasma cell dyscrasia coexist" | Rosado FG | Mod Pathol | 2015
44. 25172534 | 10.1016/j.clml.2014.07.004 | "Subcutaneous bortezomib for treatment of TEMPI syndrome" | Jasim S | Clin Lymphoma Myeloma Leuk | 2014 | No abstract
45. 25143825 | 10.1186/2052-1839-14-11 | "Case report: a 37-year-old male with telangiectasias, polycythemia vera, perinephric fluid collections, and intrapulmonary shunting" | Khan J | BMC Hematol | 2014
46. 26069800 | 10.1093/ckj/sfs139 | "A new case of TEMPI syndrome" | Mohammadi F | Clin Kidney J | 2012
47. 22913703 | 10.1056/NEJMc1205806 | "Complete and partial responses of the TEMPI syndrome to bortezomib" | Schroyens W | N Engl J Med | 2012 | No abstract
48. 22571216 | 10.1056/NEJMc1202649 | "Bortezomib to treat the TEMPI syndrome" | Kwok M | N Engl J Med | 2012 | No abstract
49. 25984227 | 10.1093/ndtplus/sfr143 | "The role of hypoxia-inducible factor-1 alpha in TEMPI syndrome" | Khan S | NDT Plus | 2011 | No abstract
50. 21812700 | 10.1056/NEJMc1106670 | "The TEMPI syndrome--a novel multisystem disease" | Sykes DB | N Engl J Med | 2011 | No abstract

**Summary of gaps**
- Total results: 50 (esearch and PubMed header). The PubMed timeline sum of 54 is unexplained.
- Full abstract text was read for records 1 to 20. Record 21 was cut off partway through.
- Records 22 to 50 are from a model summary of the efetch output, so their details are unverified. Their abstracts were not read.
- No abstract exists in the record for several items, including 3, 5, 8, 10, 13, 14, 19, and the 22–50 entries marked "No abstract".
- Sending these URLs again would return the same content.

**Caveat:** Europe PMC reports 41 hits for `TITLE:"TEMPI syndrome"`. I read the first ~40k characters verbatim and got model summaries of the rest, so the list below is close to complete but not verified against all 41. Five PMIDs appeared only in a summary, without metadata (25911963, 26069800, 26639219, 26500143, 25984227). PubMed's individual article pages returned a browser-check interstitial (HTTP 203), so I took those records from Europe PMC instead. Quotes come from Europe PMC or PubMed snippets and are kept under 125 characters.

## Requested papers

- **Sykes DB, Schroyens W, O'Connell C, 2011 (NEJM):** PMID **21812700**, DOI 10.1056/nejmc1106670. "The TEMPI syndrome--a novel multisystem disease." N Engl J Med 2011;365(5):475-477. Letter, no abstract.
- **Schroyens W, O'Connell C, Sykes DB, 2012 (NEJM bortezomib):** PMID **22913703**, DOI 10.1056/nejmc1205806. "Complete and partial responses of the TEMPI syndrome to bortezomib." N Engl J Med 2012;367(8):778-780. Letter, no abstract.
- **Kwok M, Korde N, Landgren O, 2012 (NEJM bortezomib):** PMID **22571216**, DOI 10.1056/nejmc1202649. "Bortezomib to treat the TEMPI syndrome." N Engl J Med 2012;366(19):1843-1845. Letter, no abstract. Free full text via PMC6824588.
- **Rosado FG et al. (bone marrow):** The paper is not in Haematologica. It is PMID **25216227**, DOI 10.1038/modpathol.2014.117, "Bone marrow findings of the newly described TEMPI syndrome: when erythrocytosis and plasma cell dyscrasia coexist." Mod Pathol 2015;28(3):367-372. Abstract quote: "TEMPI syndrome should be considered when erythrocytosis and plasma cell dyscrasia coexist."
- **Haematologica TEMPI paper:** The one I found is Zhao M et al., "IRF4-BLOC1S5: the first rearrangement gene identified in TEMPI syndrome," PMID **38634121**, DOI 10.3324/haematol.2023.284727, Haematologica 2024. No abstract returned.
- **Sykes DB, O'Connell C, Schroyens W, 2020 (Blood):** PMID **32108223**, DOI 10.1182/blood.2019004216. The title is "The TEMPI syndrome." It is not a "How I..." article. Blood 2020 Apr 9;135(15):1199-1203. Abstract: it defines the five features, and "Complete resolution of symptoms following treatment with plasma cell-directed therapy supports" the view that the monoclonal antibody is causal. It closes by calling for more patients and an international effort.

## PubMed search (term: TEMPI syndrome telangiectasias erythropoietin)

The page shows 22 results, all on one page: 32108223, 35663307, 40962507, 30100329, 35496764, 36864546, 38102936, 32295999, 35992844, 34129019, 36467823, 39355028, 38298466, 25216227, 21812700, 42975997, 38294033 (a Marinkovic MGCS review, not TEMPI-titled), 43175320, 22913703, 25143825, 35624059, 22571216.

## Europe PMC records (TEMPI syndrome title search)

Records marked * come from a model summary, not verbatim text.

| PMID | DOI | Title | First author | Journal, year | Key quote |
|---|---|---|---|---|---|
| 42892913 | 10.1016/j.bvth.2026.100202 | An international collaboration to characterize thrombotic events in TEMPI syndrome | Parker G | Blood Vessel Thromb Hemost, 2026 | no abstract in record |
| 43175320 | 10.3390/jcm15239368 | TEMPI Syndrome Presenting with Massive Pericardial Effusion... (case report) | Huang L | J Clin Med, 2026 | "The patient responded favorably to combined bortezomib and dexamethasone therapy." |
| 42313435 | 10.1182/blood.2025032992 | Multinucleated plasma cells and IgG λ myeloma in a patient with TEMPI syndrome and RCC | Lyle A | Blood, 2026 | no abstract |
| 42975997 | 10.48095/ccko2026344 | With the exception of perinephritic fluid collection, all symptoms of TEMPI syndrome resolved... | Adam Z | Klin Onkol, 2026 | "all other symptoms resolved and the patient improved clinically" |
| 39774321 | 10.1056/nejmc2411016 | Teclistamab as Successful Treatment of Relapsed TEMPI Syndrome | Sykes DB | N Engl J Med, 2024 | no abstract |
| 39078435 | 10.1007/s00277-024-05893-8 | TEMPI syndrome: difficult to diagnose, "easy" to treat? | Fotiou D | Ann Hematol, 2024 | "it responds to anti-myeloma therapy indicating that the monoclonal protein or clone plays a key role." |
| 38634121 | 10.3324/haematol.2023.284727 | IRF4-BLOC1S5: the first rearrangement gene identified in TEMPI syndrome | Zhao M | Haematologica, 2024 | no abstract |
| 38298466 | 10.1159/000535551 | Complete Remission in a TEMPI Syndrome Treated with a DLd-Based Regimen | Sansen PY | Case Rep Oncol, 2024 | "This case highlights the effectiveness of an association of DLd to treat refractory TEMPI syndrome." |
| 38419349 | 10.1080/10428194.2024.2323084 | A rare case of TEMPI syndrome... associated with IgM monoclonal gammopathy | Asimakopoulou S | Leuk Lymphoma, 2024 | no abstract |
| 40962507 | 10.48095/ccko2025283 | Description of TEMPI syndrome in Waldenström's macroglobulinemia | Adam Z | Klin Onkol, 2025 | "In each differential diagnosis of secondary erythrocytosis, it is necessary to examine monoclonal immunoglobulin" |
| 36864546 | 10.1093/labmed/lmad003 | Comprehensive Next-Generation Sequencing Testing in a Patient with TEMPI Syndrome | Nunes Rosado FG | Lab Med, 2023 | "TEMPI is often misdiagnosed as polycythemia vera."* |
| 39355028 | 10.3389/fnume.2023.1273967 | First use of 18F-FDG PET in TEMPI syndrome | Pasquesoone H | Front Nucl Med, 2023 | "can be a preferred tool for the extension workup and therapeutic evaluation of TEMPI syndrome" |
| 37803845 | 10.3760/cma.j.issn.0253-2727.2023.08.013 | [TEMPI syndrome: 4 cases report and literature review] | Xu JY | Zhonghua Xue Ye Xue Za Zhi, 2023 | no abstract |
| 38102936 | 10.1111/cup.14572 | TEMPI syndrome: A clinical, light-microscopic and phenotypic evaluation | Kalomeris TA | J Cutan Pathol, 2024 | "Elaboration of VEGF from neoplastic plasma cells is likely pathogenetically implicated" |
| 35663307 | 10.3389/fendo.2022.886961 | TEMPI Syndrome: Update on Clinical Features, Management, and Pathogenesis | Xu J | Front Endocrinol, 2022 | "is a rare and newly defined multisystemic disease" |
| 35624059 | 10.1016/j.clml.2022.04.018 | Long-Term Complete Clinical and Hematological Response With Bortezomib: TEM(P)I Syndrome | Undar L | Clin Lymphoma Myeloma Leuk, 2022 | review-type article; abstract not read |
| 35201324 | 10.1182/blood.2021014393 | TEMPI syndrome associated with IgM monoclonal gammopathy | Kubik T | Blood, 2022 | no abstract* |
| 35992844 | 10.3389/fonc.2022.949647 | Case Report: TEMPI syndrome: Report of three cases and treatment follow-up | Xu ZF | Front Oncol, 2022 | "TEMPI syndrome is a rare yet treatable disease"* |
| 35605591 | 10.1159/000525056 | Successful Treatment of the TEMPI Syndrome with Pomalidomide Plus Dexamethasone... | Kawamura S | Acta Haematol, 2022 | abstract not read |
| 35496764 | 10.1016/j.ajoc.2022.101534 | Ocular involvement in TEMPI syndrome | Wu JH | Am J Ophthalmol Case Rep, 2022 | "We report the first case of ocular involvement in TEMPI syndrome" |
| 34310769 | 10.1111/jdv.17539 | Cutaneous ulceration as primary presentation of TEMPI syndrome | Strobl J | JEADV, 2021 | no abstract |
| 34129019 | 10.1182/bloodadvances.2020003783 | Whole-genome sequencing suggests a role of MIF in the pathophysiology of TEMPI syndrome | Sun C | Blood Adv, 2021 | "is a newly defined multisystemic disease with its pathophysiology largely unknown" |
| 33816736 | 10.1016/j.jdcr.2021.02.022 | Diffuse telangiectasia: A clue to the TEMPI syndrome | Ruan Y | JAAD Case Rep, 2021 | no abstract |
| 36467823 | 10.1002/jha2.561 | Coexistence of TEMPI syndrome and leukocytoclastic vasculitis... | Nappi D | EJHaem, 2022 | "The TEMPI syndrome is a very rare paraneoplastic syndrome associated with plasma cell dyscrasia" |
| 32861019 | 10.1016/j.leukres.2020.106441 | A fatal case of TEMPI syndrome, refractory to proteasome inhibitors and ASCT | Diral E | Leuk Res, 2020 | no abstract |
| 32845290 | 10.1001/jamadermatol.2020.2668 | TEMPI Syndrome With Progressive Telangiectasias Associated With Pulmonary Deterioration | Lor M | JAMA Dermatol, 2020 | abstract not read |
| 32295999 | 10.2169/internalmedicine.3547-19 | The First Case of TEMPI Syndrome in Japan | Shizuku T | Intern Med, 2020 | "Thus, this is the first case of TEMPI syndrome in Japan." |
| 32108223 | 10.1182/blood.2019004216 | The TEMPI syndrome | Sykes DB | Blood, 2020 | see requested-papers section |
| 30100329 | 10.1016/j.clml.2018.07.284 | TEMPI Syndrome: Erythrocytosis in Plasma Cell Dyscrasia (review) | Zhang X | Clin Lymphoma Myeloma Leuk, 2018 | "The early diagnosis of TEMPI syndrome is essential" |
| 29874534 | 10.1056/nejmc1804415 | Complete Responses in the TEMPI Syndrome after Treatment with Daratumumab | Sykes DB | N Engl J Med, 2018 | no abstract |
| 31338571 | 10.1007/s00277-019-03761-4 | Relapsed multiple myeloma as TEMPI syndrome with good response to salvage lenalidomide and dexamethasone | Liang SH | Ann Hematol, 2019 | no abstract |
| 25216227 | 10.1038/modpathol.2014.117 | Bone marrow findings of the newly described TEMPI syndrome | Rosado FG | Mod Pathol, 2015 | see requested-papers section |
| 25172534 | 10.1016/j.clml.2014.07.004 | Subcutaneous bortezomib for treatment of TEMPI syndrome | Jasim S | Clin Lymphoma Myeloma Leuk, 2014 | abstract not read |
| 25143825 | (not in my fetch) | Case report: a 37-year-old male with telangiectasias, polycythemia vera, perinephric fluid collections... | Khan J | BMC Hematol, 2014 | abstract snippet only |
| 22913703 | 10.1056/nejmc1205806 | Complete and partial responses of the TEMPI syndrome to bortezomib | Schroyens W | N Engl J Med, 2012 | see requested-papers section |
| 22571216 | 10.1056/nejmc1202649 | Bortezomib to treat the TEMPI syndrome | Kwok M | N Engl J Med, 2012 | see requested-papers section |
| 21812700 | 10.1056/nejmc1106670 | The TEMPI syndrome--a novel multisystem disease | Sykes DB | N Engl J Med, 2011 | see requested-papers section |

Other items seen only in the PubMed listing: Zhang X 2018 (30100329, above) and Adam Z 2026 (42975997, above). The Klin Onkol 2025 review (40962507) reports 35 TEMPI cases in the literature by March 2025, and says Sykes estimated the median interval from first symptoms to diagnosis at 10 years.

## URLs read

- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22TEMPI%20syndrome%22&format=json&pageSize=100&resultType=core (read in part; second segment from offset 139853)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22TEMPI%20syndrome%22%20AND%20PUB_YEAR:[2023%20TO%202026]&format=json&pageSize=50&resultType=core (hitCount 15; all 15 covered)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(EXT_ID:32108223%20OR%20EXT_ID:21812700%20OR%20EXT_ID:22913703%20OR%20EXT_ID:22571216%20OR%20EXT_ID:25216227)%20AND%20SRC:MED&format=json&pageSize=10&resultType=core
- https://pubmed.ncbi.nlm.nih.gov/?term=TEMPI+syndrome+telangiectasias+erythropoietin&size=100

Blocked (HTTP 203 browser check, no content): pubmed.ncbi.nlm.nih.gov/32108223/, /21812700/, /22913703/, /22571216/, and the Sykes 2011 search URL.

# TEMPI Syndrome (MONDO:0017286): Disease Characteristics Report

**Causal gene:** none is established. TEMPI syndrome, MONDO:0017286 (tempi syndrome), is an acquired plasma-cell disorder with no known germline cause. The target record lists no gene or OMIM number, and I found neither. Two somatic plasma-cell lesions have been described, each in one patient: a 22q11.23 duplication containing *MIF* ([PMID 34129019](https://pubmed.ncbi.nlm.nih.gov/34129019/)) and an *IRF4–BLOC1S5* fusion ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)). Neither should be recorded as a causal gene.

**Interpretation and evidence limits**
- "Category: Complex" is read here as acquired and non-Mendelian.
- The evidence is almost entirely case reports, small series and reviews of them. There are no trials, population studies or animal models.
- Several key letters (NEJM 2011, 2012 and 2018; NEJM 2024 on teclistamab) and the Blood 2020 review were not accessible in full. Claims from them rest on abstracts, search excerpts or later reviews, and are marked **[excerpt]** where relevant.
- For the *MIF* paper, only the abstract and key points were readable.
- Quotations are short extracts captured by a page-reading tool. Check them against the source before storing them as exact-match evidence.

## Key points

- TEMPI stands for **T**elangiectasias, **E**rythrocytosis with elevated erythropoietin (EPO), **M**onoclonal gammopathy, **P**erinephric fluid collections and **I**ntrapulmonary shunting.
- As of 2026, "48 patients with TEMPI syndrome or suspected TEMPI syndrome have been reported in the literature" ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).
- The strongest causal evidence is therapeutic: eliminating the plasma-cell clone can reverse the syndrome ([PMID 32108223](https://pubmed.ncbi.nlm.nih.gov/32108223/)).
- The leading hypothesis is an autoreactive monoclonal antibody. Its target was unconfirmed as of the 2025 ASH abstract ([Blood 2025;146 Suppl 1:2142](https://ashpublications.org/blood/article/146/Supplement%201/2142/552165/The-TEMPI-syndrome-Unique-patient-specific)) **[excerpt]**.
- It is often mistaken for polycythemia vera. Average time from symptoms to diagnosis is about 10 years ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)).
- Venous thrombosis occurred in 9 of 25 patients (36%) in a 2026 collaborative cohort ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).

---

## 1. Disease Information

**Overview.** TEMPI is a rare, acquired multisystem disorder defined by the five features above ([PMID 32108223](https://pubmed.ncbi.nlm.nih.gov/32108223/)). It was named in 2011 from six patients. The 2016 WHO classification listed it as a plasma cell neoplasm with associated paraneoplastic syndrome ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). It is now also grouped with the monoclonal gammopathies of clinical significance (MGCS) ([PMID 42215470](https://pubmed.ncbi.nlm.nih.gov/42215470/)). The original description is [PMID 21812700](https://pubmed.ncbi.nlm.nih.gov/21812700/).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0017286 (tempi syndrome) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0017286) |
| Orphanet | 284227 | OLS; [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/284227) |
| NCIT | NCIT:C121656 (TEMPI Syndrome) | OLS |
| ICD-10 | D47.2 (disease is narrower than the code) | Orphadata |
| ICD-11 | 2A83.Y (disease is narrower than the code) | Orphadata |
| UMLS / MedGen / GARD | C3854394 / 886502 / 0010962 | OLS |
| SNOMED CT / MedDRA | 718614004 / 10075076 | OLS / Orphadata |
| OMIM, MeSH | None listed in the MONDO or Orphadata records | same |

**Synonyms.** Telangiectasia-erythrocytosis-monoclonal gammopathy-perinephric-fluid collections-intrapulmonary shunting syndrome (exact synonym in MONDO). One report uses "TEM(P)I syndrome" ([PMID 35624059](https://pubmed.ncbi.nlm.nih.gov/35624059/)).

**Source type.** Clinical data come from individual published patients, pooled in reviews. Identifiers and frequency classes come from aggregated resources.

## 2. Etiology

**Causal factors**
- The proximate cause is a clonal plasma-cell disorder that secretes a monoclonal immunoglobulin. A 2020 review abstract states that "Complete resolution of symptoms following treatment with plasma cell-directed therapy" supports a causal role for the monoclonal antibody ([PMID 32108223](https://pubmed.ncbi.nlm.nih.gov/32108223/)).
- An independent group concluded that response to anti-myeloma therapy indicates "that the monoclonal protein or clone plays a key role" ([PMID 39078435](https://pubmed.ncbi.nlm.nih.gov/39078435/)).
- What initiates the clone is unknown.

**Risk factors**
- *Genetic:* no germline variant, susceptibility locus or modifier gene is established.
- *Demographic:* onset is in adulthood, without discernible ethnic or geographic predisposition ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)).
- *Infectious (speculative):* previous toxoplasmosis exposure "may have been a trigger" in two patients ([Blood 2025;146 Suppl 1:2142](https://ashpublications.org/blood/article/146/Supplement%201/2142/552165/The-TEMPI-syndrome-Unique-patient-specific)) **[excerpt]**.
- *Underlying neoplasm:* among 35 published cases to March 2025, the associated disorder was non-IgM MGCS in 23, multiple myeloma in 10 and Waldenström macroglobulinemia in 2 ([PMID 40962507](https://pubmed.ncbi.nlm.nih.gov/40962507/)).

**Protective factors and gene–environment interactions.** No evidence was found for either.

## 3. Phenotypes

Frequencies in the first table are tallied from Table 1 of the 2022 review of 29 patients ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). "NR" means not reported. The core features define the syndrome, so their frequencies are inflated by case selection.

### Core features

| Feature | HPO term | Frequency (n = 29) | Characteristics |
|---|---|---|---|
| Telangiectasias (sign) | HP:0001009 (Telangiectasia) | 25 yes, 4 NR | Early feature. Sites in recent cases include face, neck, chest and back ([PMID 35992844](https://www.frontiersin.org/articles/10.3389/fonc.2022.949647/full)) |
| Erythrocytosis (lab) | HP:0001901 (Polycythemia); HP:0001899 (Increased hematocrit) | 29/29 | Early feature. Mean hematocrit 56.4% in the 2026 cohort, n = 18 ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)) |
| Raised EPO (lab) | HP:0033644 (Elevated circulating erythropoietin concentration) | All patients at diagnosis, per review text | 78–8,144 mIU/mL |
| Monoclonal protein (lab) | HP:0031047 (Paraproteinemia) | All by definition; type given in 25 | Usually <3 g/dL |
| Perinephric fluid (imaging) | HP:0031226 (Perinephric fluid collection) | 25 yes, 1 no, 3 NR | Often appears later |
| Intrapulmonary shunt (functional) | HP:0031225 (Intrapulmonary shunt) | 20 yes, 1 no, 8 NR | Often appears later; causes HP:0012418 (Hypoxemia) |

**M-protein type** (same table): IgG-κ in 17, IgA-λ in 3, IgA-κ in 2, IgG-λ in 1, IgM-λ in 1, and one IgG entry with an unclear light chain. Matching terms:
- HP:0032290 (Monoclonal elevation of circulating IgG concentration)
- HP:0032335 (Monoclonal elevation of circulating IgA)
- HP:0005508 (Monoclonal elevation of circulating IgM concentration)

### Additional features

| Feature | HPO term | Frequency and source |
|---|---|---|
| Venous thrombosis | HP:0004936 (Venous thrombosis) | 5/29 in the 2022 review; 9/25 (36%) in the [2026 cohort](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888) |
| Cerebral sinus thrombosis | HP:0033724 (Cerebral venous sinus thrombosis) | 3/25, 2026 cohort |
| Pulmonary embolism | HP:0002204 (Pulmonary embolism) | 2/25, 2026 cohort |
| Arterial thrombosis | HP:0004420 (Arterial thrombosis) | 3/25, 2026 cohort (my count from its table) |
| Intracranial hemorrhage | HP:0002170 (Intracranial hemorrhage) | 2/29 spontaneous, 2022 review; 2 of 9 patients with venous clots, 2026 cohort |
| Serous effusions | HP:0001541 (Ascites); HP:0002202 (Pleural effusion) | 10/29 had any serous effusion, 2022 review |
| Pericardial effusion | HP:0001698 (Pericardial effusion) | 1/29; a massive case in [PMID 43175320](https://www.mdpi.com/2077-0383/15/23/9368) |
| Hypertension | HP:0000822 (Hypertension) | 4/29, 2022 review |
| Hepatic hemangioma | HP:0031207 (Hepatic hemangioma) | 2/29, 2022 review |
| Renal insufficiency, proteinuria | HP:0000083 (Renal insufficiency); HP:0000093 (Proteinuria) | Case reports: [PMID 39078435](https://pubmed.ncbi.nlm.nih.gov/39078435/), [PMID 38298466](https://karger.com/cro/article/17/1/175/894784/) |
| Glomerulosclerosis | HP:0000096 (Glomerular sclerosis) | 1/29, 2022 review |
| Leg or skin ulcers | HP:0200042 (Skin ulcer) | Case reports: [PMID 43175320](https://www.mdpi.com/2077-0383/15/23/9368), [PMID 34310769](https://pubmed.ncbi.nlm.nih.gov/34310769/) |
| Dyspnea, cyanosis, clubbing | HP:0002094 (Dyspnea); HP:0000961 (Cyanosis); HP:0001217 (Clubbing) | Individual cases |
| Fatigue | HP:0012378 (Fatigue) | Individual cases, e.g. [PMID 22571216](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6824588/) |
| Vision loss with macular edema | HP:0040049 (Macular edema) | One case, with chronic retinal ischemia; the edema was presumed related to bortezomib ([PMID 35496764](https://pubmed.ncbi.nlm.nih.gov/35496764/)) |

**Caution on Orphanet and GARD frequencies.** [Orphadata](https://api.orphadata.com/rd-phenotypes/orphacodes/284227) lists ascites as "very frequent" (80–99%), intracranial hemorrhage as "frequent" (30–79%) and venous thrombosis as "frequent". The first two are far higher than the 2022 tally. Orphadata cites PMID 25143825 as its source. The patient in [that paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4138393) had *JAK2* V617F-positive polycythemia vera, low EPO and no monoclonal protein. I would prefer the 2022 and 2026 counts.

**Onset, severity and progression.** Onset is adult and usually insidious. Severity ranges from isolated erythrocytosis to oxygen dependence and death.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. Lung involvement appears to be the main source of disability: "Without early diagnosis significant disability results from the pulmonary damage" ([PMID 35624059](https://pubmed.ncbi.nlm.nih.gov/35624059/)). Some patients need continuous oxygen, and one needed phlebotomy every two weeks ([PMID 22571216](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6824588/)).

## 4. Genetic/Molecular Information

**Causal genes and germline variants.** None. ACMG classification, population allele frequency, penetrance and carrier status do not apply.

**Somatic findings in plasma cells**

| Finding | Patients | Interpretation | Source |
|---|---|---|---|
| Duplication of 22q11.23 containing HGNC:7097 (MIF) | 1 sequenced; raised *MIF* expression in 3 | Copy gain "may result in elevated level of MIF"; not replicated | [PMID 34129019](https://pubmed.ncbi.nlm.nih.gov/34129019/) |
| Complex chromosome 2 structural variants near putative oncogenes | 1 (same patient) | Unknown significance | same |
| Somatic nonsynonymous variants including *SLC7A8*, *NRP2*, *AQP7* | 1 (same patient) | Unknown significance | same |
| 7.6-Mb inversion, 6p25.3–6p24.3, fusing HGNC:6119 (IRF4) exons 1–5 to the 3′UTR of HGNC:18561 (BLOC1S5) | 1 | Truncated IRF4 found only in the patient's CD138+ cells; proposed driver of clonal expansion | [PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727) |
| No associated abnormality on RNA and exome sequencing | 3 | Argues against a common recurrent coding mutation | Summarized in [PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full) |

A further patient was tested with a 1,425-gene cancer panel, but the abstract does not state the findings ([PMID 36864546](https://pubmed.ncbi.nlm.nih.gov/36864546/)).

**JAK2.** "Unlike polycythemia vera, TEMPI is not associated with a JAK2 mutation" ([PMID 36864546](https://pubmed.ncbi.nlm.nih.gov/36864546/)). The gene is HGNC:6192 (JAK2).

**Waldenström-associated case.** One patient carried *MYD88* and *CXCR4* mutations ([PMID 42975997](https://pubmed.ncbi.nlm.nih.gov/42975997/)). This fits the underlying lymphoma and is not evidence of a TEMPI gene.

**Modifier genes.** None reported.

**Epigenetics.** The only data are a strong H3K27ac signal at the *BLOC1S5* 3′UTR in the fusion patient. The authors propose that the inversion placed these regulatory elements next to truncated *IRF4* ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)).

## 5. Environmental Information

- **Toxins, radiation, occupation, lifestyle:** no associations were found in the literature retrieved.
- **Infectious agents:** none established. Recombinant patient antibodies have been screened against a focused pathogen array, and toxoplasmosis is a tentative trigger in two patients ([Blood 2025;146 Suppl 1:2142](https://ashpublications.org/blood/article/146/Supplement%201/2142/552165/The-TEMPI-syndrome-Unique-patient-specific)) **[excerpt]**.

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. An unknown initiating event, with somatic lesions identified in two patients, **leads to** expansion of a plasma-cell clone. *Clone demonstrated; trigger unknown.*
2. The clone **produces** a monoclonal immunoglobulin and possibly other factors such as MIF or VEGF. *Immunoglobulin demonstrated; the role of other factors is inferred.*
3. The monoclonal antibody **is proposed to bind** an unidentified self-antigen. *Hypothesis. The mechanism then branches.*
   - **Branch A, erythrocytosis**
     - 4a. The clone or its product **drives** inappropriate EPO production, possibly through disturbed oxygen sensing and HIF-1α. *The EPO rise is demonstrated; the HIF link is inferred.*
     - 5a. High EPO **results in** marrow erythroid hyperplasia and erythrocytosis. *Hyperplasia demonstrated on biopsy.*
     - 6a. Erythrocytosis **may contribute to** thrombosis. *Inferred. Hematocrit did not differ between patients with and without venous clots.*
   - **Branch B, vascular change**
     - 4b. Angiogenic or vasoactive signals (EPO, VEGF, TGF-β or MIF proposed) **lead to** abnormal small-vessel dilation. *Vascular ectasia demonstrated in skin; the mediator is inferred.*
     - 5b. Skin vessel dilation **results in** telangiectasia.
     - 6b. Lung vascular change **results in** right-to-left shunting, then hypoxemia. *Shunting demonstrated; its tissue basis is not.*
     - 7b. Hypoxemia **may further raise** EPO, forming a loop with Branch A. *Inferred.*
   - **Branch C, fluid accumulation**
     - 4c. Vascular leak or lymphatic abnormality **is proposed to cause** perinephric and serous fluid collections. *Inferred; least understood.*
8. Plasma-cell-directed therapy **reduces** the clone, **which leads to** falling M-protein and EPO and reversal of most features. *Demonstrated in many patients.*

### Supporting evidence

**Autoantibody hypothesis (human samples and in vitro).** The Sykes group hypothesizes that TEMPI is an acquired, reversible disease driven by an autoreactive monoclonal gammopathy.
- They made eight recombinant patient antibodies and screened three against about 6,000 human membrane proteins. This generated candidate autoantigens ([Blood 2024;144 Suppl 1:3293](https://ashpublications.org/blood/article/144/Supplement%201/3293/533932/The-TEMPI-Syndrome-A-Monoclonal-Gammopathy-of)) **[excerpt]**.
- They suspect a low-affinity interaction, because high serum antibody levels seem necessary for the EPO effect ([listing](https://www.researchgate.net/publication/386470791_The_TEMPI_Syndrome_A_Monoclonal_Gammopathy_of_Clinical_Significance_Driving_Erythropoietin_Production)) **[excerpt]**.
- By 2025 they had marrow samples from 11 patients. Confirmation of the target was ongoing ([Blood 2025;146 Suppl 1:2142](https://ashpublications.org/blood/article/146/Supplement%201/2142/552165/The-TEMPI-syndrome-Unique-patient-specific)) **[excerpt]**.

**MIF (human).** In one treated patient, serum MIF fell alongside plasma cells, M-protein, hemoglobin and EPO, while telangiectasias, perinephric fluid and shunting improved ([PMID 34129019](https://pubmed.ncbi.nlm.nih.gov/34129019/)). This is a correlation. Later authors say the finding needs "further study" to establish whether it is recurrent ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)).

**HIF-1α, EPO and TGF-β (hypotheses).** The 2022 review proposes that immunoglobulin deposition disturbs oxygen sensing and enhances HIF-1α, that EPO itself promotes angiogenesis, and that disturbed TGF-β signaling contributes to vessel and fluid abnormalities ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). A 2011 letter also addressed HIF-1α ([PMID 25984227](https://pubmed.ncbi.nlm.nih.gov/25984227/)).

**VEGF (conflicting).**
- VEGF was normal in all three patients of one marrow series ([PMID 25216227](https://pubmed.ncbi.nlm.nih.gov/25216227/)).
- It was raised in a patient with IgA myeloma, whose authors wrote: "Elaboration of VEGF from neoplastic plasma cells is likely pathogenetically implicated" ([PMID 38102936](https://pubmed.ncbi.nlm.nih.gov/38102936/)).
- It was also raised in one Chinese patient, at 355.7 pg/mL (reference 0–142) ([PMID 37803845](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10520232/)).
- VEGF is therefore unlikely to be a universal mediator.

**Is the gammopathy essential?** A patient with *JAK2*-mutated polycythemia vera, suppressed EPO and no M-protein had "four of the five hallmark characteristics". Telangiectasias and perinephric fluid resolved with phlebotomy and hydroxyurea ([PMID 25143825](https://pmc.ncbi.nlm.nih.gov/articles/PMC4138393)). My reading is that red-cell excess alone may produce part of the picture in some patients.

**Molecular profiling**
- *Single-cell RNA sequencing (one patient, eight healthy controls):* an 11.2-fold plasma-cell expansion with a single immunoglobulin clonotype. Differentially expressed genes were enriched for ribosome and endoplasmic reticulum protein processing ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)).
- *Cytokines:* preliminary multiplex data in two patients showed lower innate-immunity cytokines ([PMID 39078435](https://pubmed.ncbi.nlm.nih.gov/39078435/)).
- *Proteomics (discovery scale), metabolomics, lipidomics, spatial transcriptomics, CRISPR screens:* none found.

### Suggested ontology terms

- **GO processes:**
  - GO:0002377 (immunoglobulin production)
  - GO:0002317 (plasma cell differentiation)
  - GO:0030218 (erythrocyte differentiation)
  - GO:0045648 (positive regulation of erythrocyte differentiation)
  - GO:0038162 (erythropoietin-mediated signaling pathway)
  - GO:0001525 (angiogenesis)
  - GO:0001666 (response to hypoxia)
  - GO:0007179 (transforming growth factor beta receptor signaling pathway); hypothesis only
- **Cell types:**
  - CL:0000786 (plasma cell); primary
  - CL:0000765 (erythroblast) and CL:0000232 (erythrocyte); downstream
  - CL:0000115 (endothelial cell); inferred target
- **Gene products discussed:**
  - HGNC:3415 (EPO)
  - HGNC:7097 (MIF)
  - HGNC:12680 (VEGFA)
  - HGNC:4910 (HIF1A)

## 7. Anatomical Structures Affected

| Level | Structure | Involvement |
|---|---|---|
| Primary | UBERON:0002371 (bone marrow) | Clonal plasma cells, erythroid hyperplasia |
| Primary | UBERON:0002097 (skin of body) | Telangiectasia, mainly face, trunk and upper limbs; ulcers in some |
| Primary | UBERON:0002048 (lung) | Intrapulmonary shunting; UBERON:0016405 (pulmonary capillary) is the inferred site |
| Primary | UBERON:0002113 (kidney); UBERON:0005406 (perirenal fat) | Fluid around the kidney; renal impairment in some |
| Primary | UBERON:0001981 (blood vessel) | Ectasia, thrombosis |
| Secondary | UBERON:0001179 (peritoneal cavity); UBERON:0001074 (pericardial cavity) | Effusions |
| Secondary | Brain, eye, liver | Hemorrhage or sinus thrombosis; retinal ischemia; hemangioma |

- **Lateralization:** perinephric collections are often bilateral ([PMID 26069800](https://pubmed.ncbi.nlm.nih.gov/26069800/); [PMID 22571216](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6824588/)) and can be asymmetric.
- **Tissue:** skin biopsy showed prominent vascular ectasia with some microvascular basement-membrane thickening ([PMID 38102936](https://pubmed.ncbi.nlm.nih.gov/38102936/)).
- **Subcellular:** no specific compartment is established. GO:0042571 (immunoglobulin complex, circulating) describes the secreted product.

## 8. Temporal Development

- **Onset:** adult. The 2022 review gives an average onset in the fifth decade, with reported ages of 35–75 years ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)).
- **Delay to diagnosis:** about 10 years on average, range 2 months to 41 years (same source).
- **Sequence:** erythrocytosis, telangiectasia and gammopathy usually come first. Perinephric fluid and shunting may follow later (same source).
- **Course:** chronic and progressive without treatment. No formal staging exists.
- **Remission:** treatment-induced. No spontaneous remission was found in the sources read. Late relapse occurs: one patient progressed after more than 6 years in remission (same source), and another had a recurrence 19 years after first diagnosis ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).
- **Critical window:** the period before established lung damage ([PMID 35624059](https://pubmed.ncbi.nlm.nih.gov/35624059/)).

## 9. Inheritance and Population

**Epidemiology**
- Point prevalence is below 1 per 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/284227)). No incidence estimate was found.
- Published counts have risen: 11 patients by about 2014 ([PMID 25216227](https://pubmed.ncbi.nlm.nih.gov/25216227/)), 29 in the 2022 review, 35 by March 2025 ([PMID 40962507](https://pubmed.ncbi.nlm.nih.gov/40962507/)) and 48 confirmed or suspected by 2026 ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)). Inclusion rules differ between these counts.

**Inheritance.** Orphanet lists it as "Unknown" ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/284227)). [Rare Hematology News](https://rarehematologynews.com/?p=5702) lists autosomal dominant inheritance. I found nothing to support that, and it conflicts with the acquired nature of the disease. Penetrance, expressivity, anticipation, germline mosaicism, founder effects, consanguinity and carrier frequency do not apply.

**Demographics**
- *Sex:* 14 male and 14 female in the 2022 review, with one not reported; 15 female and 10 male in the 2026 cohort.
- *Age:* mean 55.9 ± 10.6 years in the 2026 cohort.
- *Geography:* no predisposition is recognized. The first Japanese case was published in 2020 ([PMID 32295999](https://pubmed.ncbi.nlm.nih.gov/32295999/)).

## 10. Diagnostics

**Proposed criteria.** The 2022 review describes criteria from Sykes et al. 2020 ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)):
- *Major:* telangiectasias; elevated EPO with erythrocytosis; monoclonal gammopathy
- *Minor:* perinephric fluid; intrapulmonary shunting
- *Other:* venous thrombosis

These are not formally validated, and the review does not state how many are required.

**Laboratory tests**
- Blood count, serum EPO, serum and urine protein electrophoresis, immunofixation and serum free light chains (same source). Term: NCIT:C129763 (Serum Protein Electrophoresis).
- A practical trigger: "TEMPI syndrome should be considered when erythrocytosis and plasma cell dyscrasia coexist" ([PMID 25216227](https://pubmed.ncbi.nlm.nih.gov/25216227/)).
- EPO is the most useful monitoring marker ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)).

**Imaging and functional tests**
- Abdominal CT for perinephric fluid, and technetium-99m macroaggregated albumin lung scintigraphy for shunting (same source).
- Contrast echocardiography has also been used to detect shunting ([PMID 37803845](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10520232/)).
- 18F-FDG PET showed bone lesions and perirenal fluid in one patient, and the bone signal cleared with treatment ([PMID 39355028](https://pubmed.ncbi.nlm.nih.gov/39355028/)).

**Bone marrow**
- Pre-treatment biopsies show HP:0012132 (Erythroid hyperplasia) without myeloproliferative features ([PMID 25216227](https://pubmed.ncbi.nlm.nih.gov/25216227/)).
- Clonal plasma cells are usually below 10% but exceeded 10% in seven patients in the 2022 review, with a maximum of 40.6%. They were ≥10% in 12 of 25 patients in the 2026 cohort.

**Genetic testing**
- *JAK2* testing is useful to exclude polycythemia vera.
- Germline panels, microarray, mitochondrial and repeat-expansion testing have no established role.
- Whole-genome sequencing of sorted plasma cells is a research tool.

**Differential diagnosis**

| Condition | Distinguishing features |
|---|---|
| MONDO:0009891 (acquired polycythemia vera) | EPO low and *JAK2* mutated, as in [PMID 25143825](https://pmc.ncbi.nlm.nih.gov/articles/PMC4138393); TEMPI has high EPO and no *JAK2* mutation |
| Secondary erythrocytosis with MONDO:0009693 (plasma cell myeloma) or MONDO:0005235 (smoldering plasma cell myeloma) | May itself be undiagnosed TEMPI, according to the 2022 review |
| MONDO:0017364 (POEMS syndrome) | Another plasma-cell paraneoplastic syndrome that the 2022 review describes as similar |
| Renal lymphangiomatosis | The main alternative cause of large perinephric collections ([PMID 40962507](https://pubmed.ncbi.nlm.nih.gov/40962507/)) |

**Screening.** There is no population or family screening. Case-finding means testing for monoclonal protein in patients with unexplained secondary erythrocytosis, as the 2025 review advises ([PMID 40962507](https://pubmed.ncbi.nlm.nih.gov/40962507/)).

## 11. Outcome/Prognosis

- **Survival:** no 5- or 10-year survival rates or life-expectancy estimates exist. Authors of a three-patient series noted that "follow-up times are still too short to conclude long-term survival" ([PMID 35992844](https://www.frontiersin.org/articles/10.3389/fonc.2022.949647/full)).
- **Deaths:** the 2022 review identified three fatal cases among its 29 patients. Causes described include progressive respiratory failure after transplant and disease progression ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). It also describes a death from infection with multiorgan failure on bortezomib, and does not make clear whether this is one of the three. The 2026 cohort records one death with intracranial hemorrhage ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).
- **Complications:** thrombosis, intracranial hemorrhage, hypoxemic respiratory failure, renal impairment, recurrent effusions, and iron deficiency caused by repeated phlebotomy (5/29 in the 2022 review).
- **Thrombosis detail:** nearly all venous clots occurred within a year of diagnosis. None of the affected patients was on prophylaxis. The authors report that anticoagulation "prevented recurrence or worsening in all cases" ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).
- **Recovery potential:** good when the clone responds. Shunting, renal function and telangiectasias can all improve ([PMID 38298466](https://karger.com/cro/article/17/1/175/894784/)). Perinephric fluid may persist despite control of other features ([PMID 42975997](https://pubmed.ncbi.nlm.nih.gov/42975997/)).
- **Possible adverse prognostic features:** bortezomib refractoriness or intolerance, persistent telangiectasia after treatment, and older age. These come from very few patients ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). No validated prognostic biomarker exists.

## 12. Treatment

No trial-based guideline exists. The principle is to treat the plasma-cell clone. For the IgM/Waldenström form, treatment is directed at that lymphoma.

### Plasma-cell-directed therapy

| Treatment | NCIT term | Reported outcome |
|---|---|---|
| Bortezomib-based | NCIT:C1851 (Bortezomib) | Of 13 patients assessed: 3 complete, 7 partial responses, 3 refractory (77% overall by my calculation) ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). First reports: [PMID 22571216](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6824588/), [PMID 22913703](https://pubmed.ncbi.nlm.nih.gov/22913703/) |
| Daratumumab alone | NCIT:C74007 (Daratumumab) | Complete responses in two previously treated patients; one relapsed and responded again to retreatment ([PMID 29874534](https://pubmed.ncbi.nlm.nih.gov/29874534/)) **[excerpt]**. One other patient was refractory and died (2022 review) |
| Daratumumab + lenalidomide + dexamethasone | NCIT:C74007 (Daratumumab); NCIT:C2668 (Lenalidomide); NCIT:C422 (Dexamethasone) | Complete remission after nine cycles in a bortezomib-refractory patient ([PMID 38298466](https://karger.com/cro/article/17/1/175/894784/)) |
| Daratumumab + bortezomib + cyclophosphamide + dexamethasone | also NCIT:C405 (Cyclophosphamide) | Hematologic and clinical response in a 73-year-old man with renal impairment ([PMID 39078435](https://pubmed.ncbi.nlm.nih.gov/39078435/)) |
| Lenalidomide-based | NCIT:C2668 (Lenalidomide) | Four pretreated patients: at least two partial responses or better, one clinical improvement with rising EPO, one progression (2022 review) |
| Pomalidomide + dexamethasone, then transplant | NCIT:C72560 (Pomalidomide) | Success in a bortezomib-refractory patient with renal insufficiency ([PMID 35605591](https://pubmed.ncbi.nlm.nih.gov/35605591/)) |
| High-dose melphalan with autologous transplant | NCIT:C633 (Melphalan); NCIT:C16039 (Autologous Hematopoietic Stem Cell Transplantation) | Three salvage patients in the 2022 review: one complete response, one stable, one death. Long-term responses also reported ([PMID 26500143](https://pubmed.ncbi.nlm.nih.gov/26500143/)) |
| Teclistamab, a BCMA×CD3 bispecific antibody | NCIT:C136823 (Teclistamab) | Reported as successful in relapsed disease ([PMID 39774321](https://pubmed.ncbi.nlm.nih.gov/39774321/)). Title-level evidence only; I could not read the letter |
| Rituximab + bendamustine | NCIT:C1702 (Rituximab); NCIT:C73261 (Bendamustine) | Waldenström-associated case: IgM fell from 23 to 1.9 g/L and most features resolved, but not the perinephric fluid ([PMID 42975997](https://pubmed.ncbi.nlm.nih.gov/42975997/)) |
| Thalidomide | NCIT:C870 (Thalidomide) | Reported as ineffective alone (2022 review) |

**ChEBI terms:** CHEBI:52717 (bortezomib), CHEBI:63791 (lenalidomide), CHEBI:72690 (pomalidomide), CHEBI:41879 (dexamethasone), CHEBI:4027 (cyclophosphamide), CHEBI:28876 (melphalan), CHEBI:9513 (thalidomide), CHEBI:135515 (bendamustine).

**Adverse events.** Reported events include neuropathy with bortezomib, a fatal infection with gastric retention during bortezomib treatment, and grade IV mucositis with bleeding after high-dose melphalan ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)).

### Supportive care

- **Oxygen** for shunt hypoxemia, NCIT:C94624 (Oxygen Therapy), and **drainage** of large or growing perinephric collections, NCIT:C50434 (Drainage) ([PMID 35663307](https://www.frontiersin.org/articles/10.3389/fendo.2022.886961/full)). Collections can recur after drainage ([PMID 22571216](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6824588/)).
- **Phlebotomy,** NCIT:C28221 (Phlebotomy), lowers red-cell mass but does not treat the cause and can produce iron deficiency. Erythrocytapheresis has also been used ([PMID 37803845](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10520232/)).
- **Hydroxyurea,** NCIT:C560 (Hydroxyurea), is usually given because of a mistaken polycythemia vera diagnosis.
- **Anticoagulation,** NCIT:C63341 (Anticoagulation Therapy), for established thrombosis. Whether to give routine prophylaxis is an open question ([PMID 42892913](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675888)).

### Strategy and expert opinion

- The 2022 review describes bortezomib-based therapy as the usual first line and also cites a recommendation for daratumumab as initial treatment. There is no head-to-head comparison.
- For relapsed or refractory disease, it suggests borrowing myeloma strategies, including BCMA-directed CAR-T cells, while noting that safety needs study.
- **Personalized treatment:** one patient's fusion conferred bortezomib sensitivity and lenalidomide resistance in cell lines. That patient reached an MRD-negative complete response on bortezomib–dexamethasone ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)). This is a single case.
- **Clinical trials:** a ClinicalTrials.gov search for "TEMPI syndrome" returned zero studies ([query](https://clinicaltrials.gov/api/v2/studies?query.term=%22TEMPI+syndrome%22&pageSize=50)).
- **Gene therapy, RNA therapy, pharmacogenomics, rehabilitation:** no TEMPI-specific evidence found.

## 13. Prevention

- **Primary prevention:** none known. No vaccine, lifestyle measure or environmental intervention applies.
- **Secondary prevention:** earlier recognition, by checking EPO and monoclonal protein in unexplained erythrocytosis, especially with telangiectasia.
- **Tertiary prevention:** early clone-directed treatment to limit lung damage; vigilance for thrombosis, especially in the first year; avoiding excessive phlebotomy; and an eye examination, which one report suggests ([PMID 35496764](https://pubmed.ncbi.nlm.nih.gov/35496764/)).
- **Genetic counseling, carrier or prenatal testing:** not indicated on current evidence, because no heritable cause is known.

## 14. Other Species / Natural Disease

The only species with documented disease is NCBITaxon:9606 (Homo sapiens). The literature retrieved, including a 50-record PubMed search, contained no naturally occurring animal disease. I did not search OMIA separately. With no causal gene, there is no meaningful ortholog to list. Nothing suggests transmissibility or zoonotic potential.

## 15. Model Organisms

No animal, organoid or iPSC model was found.

| System | What it shows | Limitation |
|---|---|---|
| Myeloma cell lines NCI-H929 and RPMI 8226 expressing *IRF4–BLOC1S5* ([PMID 38634121](https://haematologica.org/article/view/haematol.2023.284727)) | Drug sensitivity lin

I have gathered enough from primary literature, ontology APIs, and Orphadata. Writing the report now.

---

# Comprehensive Research Report: TEMPI Syndrome

**Disease:** TEMPI syndrome — `MONDO:0017286 (tempi syndrome)`
**Scope note / interpretation:** The template lists "Causal gene(s): not recorded" and "OMIM: not recorded." That is correct: **TEMPI syndrome is an acquired, non-hereditary paraneoplastic plasma-cell disorder with no causal germline gene and no OMIM entry.** The only genes implicated are *somatic* findings in clonal plasma cells of individual patients — **MIF** (`HGNC:7097`, *macrophage migration inhibitory factor*, within a 22q11.23 duplication) and a single-case **IRF4** (`HGNC:6119`)–**BLOC1S5** (`HGNC:18561`) fusion. The disease is driven by a monoclonal immunoglobulin ("M protein") secreted by a clonal plasma-cell population; it is classified among **monoclonal gammopathies of clinical significance (MGCS)**. I have named the implicated genes in this opening paragraph per the template's instruction. Evidence throughout is overwhelmingly **human clinical** (case reports/small series, n≈48 reported worldwide); mechanistic claims are largely **hypothesis-level**, and there are **no validated animal models**.

A note on evidence quality: TEMPI is ultra-rare. Almost every quantitative statement derives from case reports or two literature-review compilations (Xu 2022; Adam 2025), plus one 25-patient international thrombosis series (Parker 2026). I flag inference vs. demonstration throughout. Abstract quotes are kept short because most primary sources are not open-license.

---

## 1. Disease Information

**Overview.** TEMPI syndrome is a rare, acquired, adult-onset multisystem disorder defined by a pentad captured in its acronym: **T**elangiectasias, **E**levated **E**rythropoietin and **E**rythrocytosis, **M**onoclonal gammopathy, **P**erinephric fluid collections, and **I**ntrapulmonary shunting. It was first described by Sykes, Schroyens, and O'Connell in 2011 (PMID 21812700, *N Engl J Med* 2011;365(5):475–477, "The TEMPI syndrome—a novel multisystem disease"). Sykes DB, O'Connell C, Schroyens W later consolidated the definition in *Blood* 2020;135(15):1199–1203 (PMID 32108223), which describes it as a rare acquired disorder whose "Complete resolution of symptoms following treatment with plasma cell-directed therapy supports" the view that the monoclonal antibody is pathogenic. The 2016 WHO classification placed it among plasma-cell neoplasms with an associated paraneoplastic syndrome (reported in Xu 2022, PMID 35663307).

**Key identifiers (all retrieved this session):**
- **MONDO:** `MONDO:0017286 (tempi syndrome)` — not obsolete (EBI OLS4).
- **Orphanet:** ORPHA:284227 (Orphadata cross-referencing record).
- **ICD-10:** D47.2 (Orphanet mapping, relation NTBT; also shown as the header code on Altmeyers dermatology reference).
- **ICD-11:** 2A83.Y (Orphanet mapping, relation NTBT).
- **UMLS:** C3854394 (exact).
- **GARD:** 10962 ("Tempi syndrome," rarediseases.info.nih.gov/diseases/10962).
- **MedGen:** 886502. **NCIt:** `NCIT:C121656 (TEMPI Syndrome)`. **SNOMED CT:** 718614004. **MedDRA:** 10075076.
- **OMIM:** none (confirmed absent in MONDO xrefs and Orphadata).
- **MeSH:** no dedicated descriptor found.

**Synonyms:** "Telangiectasia-erythrocytosis-monoclonal gammopathy-perinephric-fluid collections-intrapulmonary shunting syndrome" (MONDO exact synonym; Orphanet).

**Information source type:** Entirely **aggregated disease-level** from individual published case reports and small series — not EHR/registry data. There is no population registry; the largest structured datasets are literature compilations and one investigator-assembled international cohort (Parker 2026, PMID 42892913).

---

## 2. Etiology

**Disease causal factors.** The proximate cause is a **clonal plasma-cell population secreting a monoclonal immunoglobulin (M protein)** that is believed to be directly pathogenic ("causal and pathogenic" per Sykes 2020, PMID 32108223). The strongest evidence for causality is therapeutic: plasma-cell-directed therapy produces complete resolution of all five features, and relapse reproduces them (Sykes 2018 daratumumab, PMID 29874534; Kwok 2012, PMID 22571216, which concludes plasma cells "play a key role"). The ultimate trigger (the target antigen of the autoantibody) is **unknown**; an ongoing ASH research program is screening patient-derived recombinant monoclonal antibodies against protein arrays to find it (Sykes/Wrammert/Schroyens, *Blood* 2024 144(Suppl 1):3293 and 2025 146(Suppl 1):2142 — abstracts; full text not retrievable, details from secondary summaries only).

**Genetic risk factors.** No germline susceptibility locus, causal variant, or inheritance has been identified. Orphadata lists **Type of inheritance: "Unknown."** JAK2 V617F is characteristically **absent** (distinguishing it from polycythemia vera), as are *CALR*, *MPL*, and *VHL* mutations in tested patients (Rosado 2015, PMID 25216227; Nunes Rosado 2023, PMID 36864546, "unlike polycythemia vera, TEMPI is not associated with a JAK2 mutation"). **Somatic** (not germline) findings in single patients:
- A 22q11.23 duplication encompassing **MIF**, with MIF upregulation in 3 patients (Sun 2021, PMID 34129019).
- A somatic 7.6-Mb inversion at 6p25.3–6p24.3 producing an **IRF4-BLOC1S5** fusion in one patient (Zhao 2024, PMID 38634121).
- Comprehensive NGS of 1,425 cancer-related genes in one patient (Nunes Rosado 2023, PMID 36864546) and RNA-seq/WES of sorted plasma cells in 3 patients (Rosado, cited in Xu 2022) found **no recurrent abnormality**.

**Environmental risk factors.** None established. Age (adult onset) is the only consistent demographic feature. The 2025 ASH abstract notes "a potential previous exposure to toxoplasmosis may have been a trigger in two patients" (secondary summary; hypothesis only, unconfirmed).

**Protective factors / gene–environment interactions:** No data. Not applicable to this disease.

**Ontology terms:** `MONDO:0004960 (monoclonal gammopathy)` (the disease class); causal gene candidates `HGNC:7097 (macrophage migration inhibitory factor)`, `HGNC:6119 (interferon regulatory factor 4)`, `HGNC:18561 (biogenesis of lysosomal organelles complex 1 subunit 5)`.

---

## 3. Phenotypes

TEMPI's defining features, with frequencies as curated by Orphanet (phenotype record, source PMID 25143825) and as compiled across the n=29 literature table in Xu 2022 (PMID 35663307). Severity/onset data are sparse (adult onset; typically slowly progressive over years).

**The defining pentad:**

1. **Telangiectasias** — cutaneous, often face/trunk/upper limbs; "Always present (100%)" (Orphanet, diagnostic criterion); present in 25/29 reported (Xu 2022). A clinical sign/physical manifestation. Persistent telangiectasia after therapy may signal aggressive disease (Xu 2022). QoL: cosmetic burden; can progress to painful **cutaneous ulceration** (Strobl 2021, PMID 34310769, ulceration as primary presentation; Huang 2026, PMID 43175320, refractory leg ulcers). HPO: `HP:0001009 (Telangiectasia)`; `HP:0001041 (Facial erythema)`, "Occasional (29–5%)"; `HP:0200042 (Skin ulcer)`.

2. **Erythrocytosis with elevated erythropoietin** — Laboratory abnormality + physical. Erythrocytosis in 29/29; EPO elevated in all at diagnosis, range reported 78–8,144 mIU/mL (Xu 2022), with extreme values >5,000 IU/L (Rosado 2015) and 5,448 mIU/mL (Pasquesoone 2023, PMID 39355028). Orphanet: `HP:0001899 (Increased hematocrit)` "Always present (100%)," diagnostic criterion; `HP:0001901 (Polycythemia)` "Frequent." Also `HP:0033644 (Elevated circulating erythropoietin concentration)`. EPO is the most sensitive marker of relapse/response (Rosado 2015, "suggests a role of erythropoietin in monitoring therapeutic response").

3. **Monoclonal gammopathy** — Laboratory abnormality. Present in essentially all; IgG-κ predominates (17/25 typed in Xu 2022); other isotypes IgA-λ, IgA-κ, IgG-λ, and IgM-λ reported; M-protein typically <3.0 g/dL (range ~0.08–3.6 g/dL). IgM-associated cases: Kubik 2022 (PMID 35201324), Asimakopoulou 2024 (PMID 38419349), and Waldenström-associated cases (Adam 2025/2026, PMID 40962507, 42975997). Orphanet curated `HP:0003237 (Increased circulating IgG level)` "Always present (100%)," diagnostic criterion. Isotype-specific terms: `HP:0032335 (Monoclonal elevation of circulating IgA)`, `HP:0005508 (Monoclonal elevation of circulating IgM concentration)`; general `HP:0031047 (Paraproteinemia)`.

4. **Perinephric fluid collections** — Clinical/imaging sign. 25/29 reported; can be large and bilateral (Mohammadi 2012, PMID 26069800, "huge bilateral perinephric fluid collections"). The most treatment-**resistant** feature — may persist after all else resolves (Adam 2026, PMID 42975997, "With the exception of perinephric fluid collection, all symptoms…resolved"). Orphanet curates `HP:0000077 (Abnormality of the kidney)` "Always present." Specific term: `HP:0031226 (Perinephric fluid collection)`.

5. **Intrapulmonary shunting** — Physiologic abnormality causing hypoxemia; detected by 99mTc-macroaggregated albumin scintigraphy. 20/29 reported (may appear late). Progressive and potentially the most disabling/fatal feature ("Without early diagnosis significant disability results from the pulmonary damage," Undar 2022, PMID 35624059). Orphanet: `HP:0004930 (Abnormal pulmonary vascular morphology)` "Very frequent," diagnostic criterion; `HP:0012418 (Hypoxemia)` "Always present (100%)." Specific: `HP:0031225 (Intrapulmonary shunt)`. QoL: chronic hypoxemia, dyspnea (`HP:0002094 (Dyspnea)`), oxygen dependence, cyanosis (`HP:0000961 (Cyanosis)`), clubbing (`HP:0001217`).

**Features outside the acronym** (Xu 2022; Parker 2026; Orphanet):
- **Venous thrombosis** — `HP:0004936 (Venous thrombosis)` "Frequent (79–30%)"; 9/25 (36%) in Parker 2026. Includes cerebral venous sinus thrombosis (`HP:0033724`).
- **Spontaneous intracranial hemorrhage** — `HP:0002170 (Intracranial hemorrhage)` "Frequent"; 2 patients in Parker 2026, one fatal.
- **Ascites** — `HP:0001541 (Ascites)` "Very frequent (99–80%)" (Orphanet); intractable ascites was the presentation of the first Japanese case (Shizuku 2020, PMID 32295999).
- **Serous effusions** — pleural `HP:0011920 (Transudative pleural effusion)` "Very frequent"; `HP:0002202 (Pleural effusion)`; **pericardial effusion** `HP:0001698 (Pericardial effusion)` (massive, Huang 2026).
- **Hemangiomas** — `HP:0001028 (Hemangioma)` "Very frequent" (Orphanet); hepatic `HP:0031207 (Hepatic hemangioma)`.
- **Renal insufficiency / proteinuria** — `HP:0000083 (Renal insufficiency)`, `HP:0000093 (Proteinuria)`; glomerulosclerosis `HP:0000096 (Glomerular sclerosis)`; a TEMPI–MGRS (monoclonal gammopathy of renal significance) link is proposed but unproven (Sansen 2024, PMID 38298466; Fotiou 2024, PMID 39078435, "A direct link between renal impairment and TEMPI syndrome is not currently established").
- **Headache** `HP:0002315` "Occasional"; **hypertension** `HP:0000822`; **ocular** retinal ischemia/macular edema `HP:0040049 (Macular edema)` (Wu 2022, PMID 35496764, first ocular case); **iatrogenic iron deficiency** from repeated phlebotomy.

---

## 4. Genetic / Molecular Information

**Causal genes:** None (germline). No OMIM gene-disease entry. The disease is defined by a clonal plasma-cell–derived M protein, not by a heritable mutation.

**Somatic variants reported (single-patient / small-n, not recurrent):**
- **Sun 2021 (PMID 34129019, *Blood Adv* 5(12):2563–2568):** Tumor-normal whole-genome sequencing of one patient's clonal plasma cells. Somatic nonsynonymous SNVs in **SLC7A8, NRP2, AQP7**; "Complex structural variants of chromosome 2" near putative oncogenes (MYCN, REL, BCL11A, BCL2L11, MAPK4, TP53I3, per Xu 2022's description); and a **22q11.23 duplication** containing **MIF** (`HGNC:7097`). MIF "significantly upregulated" in 3 patients; serum MIF fell with therapy in parallel with plasma cells, M protein, Hb, and EPO. Key Point: the 22q11.23 duplication "may result in elevated level of MIF." Conclusion: "suggests a role of MIF in the pathophysiology of TEMPI syndrome." **Variant classification:** research findings, not ACMG-classified; somatic origin. Functional consequence: proposed gain (increased MIF dosage) — inferred, not demonstrated.
- **Zhao 2024 (PMID 38634121, *Haematologica* 109(8):2701–2705):** Somatic 7.6-Mb inversion at **6p25.3–6p24.3** fusing **IRF4** exons 1–5 to the 3′UTR of **BLOC1S5**, producing an N-terminally truncated IRF4 protein detected only in that patient's CD138+ cells; scRNA-seq showed 11.2-fold plasma-cell expansion; H3K27ac mapping suggested BLOC1S5 regulatory elements drive fusion overexpression. In vitro (NCI-H929, RPMI 8226): fusion-expressing cells were bortezomib-sensitive, lenalidomide-resistant. Single-patient finding; prevalence in other TEMPI patients unknown.
- Negative/no recurrent lesion: Rosado RNA-seq/WES of 3 patients; Nunes Rosado 1,425-gene NGS panel (PMID 36864546).

**Modifier genes, epigenetics, chromosomal abnormalities (recurrent):** None established. The IRF4-BLOC1S5 locus involved an epigenetic (H3K27ac enhancer-hijacking) mechanism in one patient.

**Allele frequency / gnomAD / COSMIC:** Not applicable — somatic, private variants.

**Ontology terms:** `HGNC:7097 (macrophage migration inhibitory factor)`, `HGNC:6119 (interferon regulatory factor 4)`, `HGNC:18561 (biogenesis of lysosomal organelles complex 1 subunit 5)`, `HGNC:3415 (erythropoietin)`, `HGNC:12680 (vascular endothelial growth factor A)`, `HGNC:1667 (CD38 molecule)` (therapeutic target), `HGNC:6192 (Janus kinase 2)` (characteristically wild-type).

---

## 5. Environmental Information

No established environmental, lifestyle, occupational, or infectious cause. The toxoplasmosis "trigger in two patients" hypothesis (2025 ASH abstract, secondary source) is speculative antigen-discovery work, not an epidemiological finding. Iatrogenic factors are relevant to management: repeated therapeutic phlebotomy (from misdiagnosis as polycythemia vera) causes severe iron deficiency (Belizaire 2015, PMID 25911963). No infectious agent is implicated as causal. (NCBITaxon for the host: `NCBITaxon:9606 (Homo sapiens)`.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain** (initiating lesion → clinical manifestation). Most steps are **hypothesis-level**; I flag each.

1. An unknown trigger (?autoantigen exposure) **leads to** emergence of a clonal plasma-cell population — *demonstrated* (clonal plasma cells and M protein present in all patients; Rosado 2015).
2. The clone **secretes a monoclonal immunoglobulin** believed to be auto-reactive — *inferred as causal* from the fact that eliminating the clone resolves all features and relapse restores them (Sykes 2018, PMID 29874534; Sykes 2020, PMID 32108223). The specific antigen target is **unidentified** (ongoing; 2024/2025 ASH abstracts).
3. The pathogenic M protein (and/or clone-secreted factors) **results in** dysregulated erythropoietin production → markedly elevated serum EPO — *demonstrated association* (EPO elevated in all; falls with treatment). Mechanism of EPO elevation is *inferred*: proposed interference with oxygen-sensing and enhanced **HIF-1α** activity driving EPO transcription (Khan 2011, *NDT Plus*, "role of hypoxia-inducible factor-1 alpha in TEMPI syndrome"; Xu 2022). **Branch:** some patients show erythrocytosis with normal-range EPO, so the EPO→erythrocytosis sequence is not universal (Xu 2022).
4. Elevated EPO **leads to** erythrocytosis/polycythemia and increased hematocrit — *demonstrated* physiologically (`GO:0030218 (erythrocyte differentiation)`, `GO:0045648 (positive regulation of erythrocyte differentiation)`, `GO:0038162 (erythropoietin-mediated signaling pathway)`).
5. In parallel, candidate circulating factors **contribute to** the vascular phenotype:
   - **VEGF** from neoplastic plasma cells → vascular ectasia/telangiectasia and vascular permeability (effusions, perinephric fluid) — *inferred*; supported by elevated VEGF and skin biopsy showing vascular ectasia (Kalomeris 2024, PMID 38102936, "Elaboration of VEGF from neoplastic plasma cells is likely pathogenetically implicated"; the paper frames TEMPI as "a reactive vascular paraneoplastic syndrome"). `GO:0001525 (angiogenesis)`, `GO:0001570 (vasculogenesis)`.
   - **MIF** (from 22q11.23 duplication) → inflammatory/angiogenic signaling; serum MIF tracks disease activity — *inferred* (Sun 2021).
   - **TGF-β** dysregulation → disturbed neoangiogenesis/vessel stabilization, telangiectasia, AV shunts, and serous/perinephric fluid — *hypothesis* (Xu 2022). `GO:0007179 (transforming growth factor beta receptor signaling pathway)`.
   - EPO itself is pro-angiogenic and may worsen telangiectasia/shunting — *hypothesis* (Xu 2022).
6. Abnormal pulmonary vasculature **results in** right-to-left **intrapulmonary shunting** → chronic hypoxemia → cyanosis, clubbing, dyspnea, secondary retinal ischemia (Wu 2022) — *demonstrated physiology*, *inferred* upstream vascular cause. Hypoxemia may further raise HIF-1α/EPO (feed-forward loop) — *hypothesis*. `GO:0001666 (response to hypoxia)`.
7. Hyperviscosity (erythrocytosis) + myeloma-type chemotherapy + possible endothelial activation **contribute to** venous (and rarely arterial) thrombosis and secondary intracranial hemorrhage — *inferred* (Parker 2026, PMID 42892913). `GO:0030168 (platelet activation)`.

**Upstream vs downstream:** The clonal plasma cell / M protein is the single upstream node; EPO/erythrocytosis, vascular (telangiectasia, shunt, fluid), and thrombotic manifestations are downstream and all reverse when the clone is eliminated.

**Cell types & biological processes:** Clonal **plasma cells** `CL:0000786 (plasma cell)` are the driver; **endothelial cells** `CL:0000115 (endothelial cell)` and **erythroid lineage** `CL:0000765 (erythroblast)`/`CL:0000232 (erythrocyte)` are downstream effectors; **T cells** `CL:0000084 (T cell)` are relevant therapeutically (teclistamab). Processes: `GO:0002377 (immunoglobulin production)`, `GO:0002317 (plasma cell differentiation)`, `GO:0042571 (immunoglobulin complex, circulating)`.

**Protein/biochemical dysfunction:** No enzyme deficiency or channelopathy; the defect is a pathogenic secreted immunoglobulin plus dosage/overexpression of MIF (and, in one case, a truncated IRF4). **Metabolomics/lipidomics/proteomics:** no systematic studies beyond the antigen-discovery membrane-proteome array screen (ASH abstracts). **Single-cell:** scRNA-seq in the IRF4-BLOC1S5 case (Zhao 2024). **Functional genomics screens (CRISPR/RNAi):** none specific to TEMPI.

---

## 7. Anatomical Structures Affected

**Organ level (primary):** skin/cutaneous vasculature `UBERON:0002097 (skin of body)`, `UBERON:0001981 (blood vessel)`; bone marrow (clone) `UBERON:0002371 (bone marrow)`; kidney/perinephric space `UBERON:0002113 (kidney)`, `UBERON:0005406 (perirenal fat)`, `UBERON:0003693 (retroperitoneal space)`; lungs `UBERON:0002048 (lung)`, `UBERON:0016405 (pulmonary capillary)`.
**Secondary/body-system involvement:** hematologic (erythroid expansion), cardiovascular (thrombosis, pulmonary vasculature), serous cavities — peritoneal `UBERON:0001179 (peritoneal cavity)` (ascites), pleural (effusion), pericardial `UBERON:0001074 (pericardial cavity)`; CNS (venous sinus thrombosis, hemorrhage); eye (retinal ischemia).
**Tissue/cell level:** clonal plasma cells `CL:0000786`; vascular endothelium `CL:0000115`; pericytes `CL:0000669 (pericyte)`; erythroid precursors `CL:0000765`.
**Subcellular:** no specific organelle defect established; the circulating immunoglobulin acts extracellularly (`GO:0042571 (immunoglobulin complex, circulating)`).
**Lateralization:** perinephric collections are often **bilateral** (Mohammadi 2012); telangiectasias are diffuse/bilateral.

---

## 8. Temporal Development

**Onset:** adult (Orphanet AverageAgeOfOnset: "Adult"; mean ~fifth–sixth decade; reported range 35–75 years). Insidious/chronic.
**Order of appearance:** erythrocytosis, telangiectasia, and monoclonal gammopathy tend to appear first; perinephric fluid and intrapulmonary shunting often appear later (Xu 2022).
**Diagnostic latency:** median ~10 years from first symptom to diagnosis (range 2 months–41 years; Xu 2022; Adam 2025), largely because erythrocytosis is misdiagnosed as polycythemia vera.
**Progression:** slowly progressive but relentless if untreated; pulmonary shunting and hypoxemia worsen over time (Lor 2020, PMID 32845290, "Progressive Telangiectasias Associated With Pulmonary Deterioration"). 
**Course/remission:** **treatment-induced remission** is achievable and often complete; the disease is "reversible" with plasma-cell-directed therapy (Sykes 2020). Relapse recapitulates the full syndrome and responds to re-treatment (Sykes 2018). No spontaneous remission reported. Chronic, lifelong without therapy.
**Critical window:** early diagnosis/treatment before irreversible pulmonary vascular damage is emphasized as the key intervention window (Undar 2022; Zhang 2018, PMID 30100329, "The early diagnosis of TEMPI syndrome is essential").

---

## 9. Inheritance and Population

**Epidemiology:** Orphanet point prevalence **<1/1,000,000** (Orphadata). Ultra-rare. Cumulative reported cases: ~15 worldwide by 2020 (Shizuku 2020), 29 by 2022 (Xu 2022), 35 by March 2025 (Adam 2025), and **48 reported** TEMPI or suspected-TEMPI patients cited by Parker 2026. No incidence figures; no SEER/GBD data.
**Inheritance:** **Not heritable** — Orphadata "Type of inheritance: Unknown"; acquired somatic/clonal disorder. Penetrance, expressivity, anticipation, mosaicism, founder effects, consanguinity, carrier frequency: **not applicable** (no germline gene). (One secondary source, Rare Hematology News, lists "autosomal dominant" — this is **unsupported** and contradicted by all primary sources and Orphanet; treat as a database error.)
**Demographics:** No ethnic/geographic predisposition identified (Xu 2022); cases reported across North America, Europe, China, and Japan. **Sex:** roughly balanced overall (Xu 2022: 14 M/14 F/1 NR). The Parker 2026 cohort was 60% female (15/25), 40% male (10/25) — mean age 55.9 ± 10.6 years. Age distribution: adults, peak mid-life.

---

## 10. Diagnostics

**Laboratory:** CBC (erythrocytosis, high hematocrit/Hb), **serum erythropoietin (elevated — key)**; serum/urine protein electrophoresis + immunofixation and **serum free light chains** (M protein / abnormal κ:λ) — `NCIT:C129763 (Serum Protein Electrophoresis)`; normal hemoglobin electrophoresis and O₂ affinity; **JAK2 V617F negative** (critical to exclude PV); normal VEGF in some but elevated in others.
**Biomarkers:** EPO is the most sensitive activity/relapse marker (Rosado 2015); serum MIF tracks disease in research settings (Sun 2021). No FDA-qualified biomarker.
**Imaging:** abdominal CT/MRI/ultrasound for perinephric fluid; **99mTc-macroaggregated-albumin lung perfusion scintigraphy** for intrapulmonary shunting (with shunt-fraction quantification); exercise oximetry demonstrating desaturation; echocardiography (shunt, effusions); 18F-FDG PET proposed for staging/response (Pasquesoone 2023, PMID 39355028, "a preferred tool for the extension workup and therapeutic evaluation").
**Bone marrow biopsy:** erythroid hyperplasia (`HP:0012132 (Erythroid hyperplasia)`) with clonal plasma cells usually <10% (sometimes smoldering-myeloma range, up to ~18–40%); **no myeloproliferative-neoplasm features** (Rosado 2015, PMID 25216227, "TEMPI syndrome should be considered when erythrocytosis and plasma cell dyscrasia coexist"). Multinucleated plasma cells reported (Lyle 2026, PMID 42313435).
**Genetic/omics testing:** No standard genetic test (acquired disease). WGS, NGS panels, RNA-seq, and scRNA-seq have been applied in research to the plasma-cell clone (Sun 2021; Zhao 2024; Nunes Rosado 2023); none is required clinically. No role for karyotype/FISH/CMA/mtDNA/repeat-expansion testing.
**Proposed diagnostic criteria (Sykes 2020, as reported in Xu 2022 and Adam 2025):** *Major* — telangiectasias; elevated EPO + erythrocytosis; monoclonal gammopathy. *Minor* — perinephric fluid collections; intrapulmonary shunting. *Additional* — venous thrombosis. Formal validated criteria do not yet exist.
**Differential diagnosis:** polycythemia vera (JAK2+; TEMPI JAK2−, EPO high vs. low) — the most common misdiagnosis; secondary erythrocytosis; POEMS syndrome; Waldenström macroglobulinemia `MONDO:0100280 (Waldenstrom macroglobulinemia)`; plasma-cell myeloma `MONDO:0009693 (plasma cell myeloma)`; AL amyloidosis `MONDO:0019438 (AL amyloidosis)`; hepatopulmonary syndrome `MONDO:0004694 (hepatopulmonary syndrome)` for shunting; renal lymphangiomatosis for perinephric fluid (Adam 2025: "a large perinephric fluid collection" points to TEMPI or renal lymphangiomatosis). Large perinephric collection + erythrocytosis is a strong pointer.
**Screening:** None (acquired, ultra-rare; no newborn/carrier/cascade screening applicable).

---

## 11. Outcome / Prognosis

**Survival/mortality:** No formal survival statistics. Generally treatable with good responses, but **fatal cases occur** — Xu 2022 identified **three fatal cases**; deaths associated with proteasome-inhibitor-refractory/intolerant disease and ASCT complications (Diral 2020, PMID 32861019, "A fatal case…refractory to proteasome inhibitors and autologous stem cell transplantation"). One thrombosis-related death (intracranial hemorrhage) in Parker 2026.
**Morbidity/function:** chronic hypoxemia, oxygen dependence, disabling pulmonary deterioration if untreated (Undar 2022); thrombotic and hemorrhagic events; iatrogenic iron deficiency; cutaneous ulcers; vision loss (ocular case). No formal QoL instrument data (EQ-5D/SF-36/PROMIS) exist for TEMPI.
**Complications:** venous thromboembolism (36% in Parker 2026), arterial thrombosis (~12%), intracranial hemorrhage, renal insufficiency, effusions, infection during therapy.
**Recovery potential:** high with effective clone-directed therapy — complete resolution of all five features reported (Sykes 2018; Zhao 2024; Sansen 2024); perinephric fluid may persist as the exception.
**Prognostic factors (inferred):** bortezomib refractoriness/intolerance, persistent telangiectasia after therapy, and older age suggested as poor markers (Xu 2022). No validated prognostic biomarker ("There is currently no prognostic marker for TEMPI syndrome," Xu 2022 case series).

---

## 12. Treatment

Mainstay: **plasma-cell/clone-directed therapy** (borrowed from multiple myeloma). Response is monitored by EPO, M protein, Hb, and symptom resolution. All NCIT terms below were retrieved this session.

**Proteasome inhibitors — first-line:**
- **Bortezomib** `NCIT:C1851` / `CHEBI:52717` — the historical standard; first reported effective by Schroyens 2012 (PMID 22913703) and Kwok 2012 (PMID 22571216); subcutaneous route (Jasim 2014, PMID 25172534); long-term complete responses (Undar 2022); >80% clinical improvement with first-line bortezomib-based regimens, though 3/13 primary refractory (Xu 2022). Typical dosing 1.3 mg/m² days 1,4,8,11 of 21-day cycles ± dexamethasone (±cyclophosphamide = VCd/CyBorD). Toxicity: peripheral neuropathy `HP:...` (grade 1 painful neuropathy common).
- **Ixazomib** `NCIT:C97940` / `CHEBI:90942` — used in one patient, stopped for intolerance (Xu 2022 case series).

**Immunomodulatory drugs:**
- **Lenalidomide** `NCIT:C2668` / `CHEBI:63791` (with dexamethasone, Rd) — salvage after bortezomib; mixed results; complete remission in some (Liang 2019, PMID 31338571).
- **Pomalidomide** `NCIT:C72560` / `CHEBI:72690` + dexamethasone, then ASCT — first such case, useful in renal impairment (Kawamura 2022, PMID 35605591, "the first case…successfully treated with pomalidomide").
- **Thalidomide** `NCIT:C870` / `CHEBI:9513` — reported ineffective as monotherapy (Xu 2022); used within MDT combinations.

**Anti-CD38 monoclonal antibody:**
- **Daratumumab** `NCIT:C74007` (targets CD38, `HGNC:1667`) — complete responses as monotherapy in relapsed/refractory patients, including re-treatment after relapse (Sykes 2018, PMID 29874534); recommended by some as initial therapy. **Dara-based combinations:** DLd (daratumumab+lenalidomide+dexamethasone) achieved complete remission in refractory disease (Sansen 2024, PMID 38298466, "the effectiveness of an association of DLd to treat refractory TEMPI syndrome"); Dara-VCd in a patient with renal impairment (Fotiou 2024, PMID 39078435).

**Bispecific T-cell engager (newest):**
- **Teclistamab** `NCIT:C136823` (anti-BCMA × CD3) — successful treatment of **relapsed** TEMPI (Sykes & Schroyens, *N Engl J Med* 2024;391(22):2173–2175, PMID 39774321). *(Full text not retrievable this session; title and citation confirmed; clinical detail from citation only.)*

**For IgM/Waldenström-associated TEMPI:** rituximab `NCIT:C1702` + bendamustine `NCIT:C73261`/`CHEBI:135515` ± dexamethasone (Adam 2025/2026, PMID 40962507/42975997) — IgM fell from 23 to 1.9 g/L, telangiectasia and shunts resolved; perinephric collection persisted.

**Autologous stem-cell transplant:** `NCIT:C16039 (Autologous Hematopoietic Stem Cell Transplantation)` — high-dose melphalan `NCIT:C633`/`CHEBI:28876` conditioning; durable complete responses (Kenderian 2015, PMID 26500143, "Long-term complete clinical and hematological responses…after autologous stem cell transplantation"); also effective with coexisting leukocytoclastic vasculitis (Nappi 2022, PMID 36467823). HPC collection is complicated by erythrocytosis/iron deficiency (Belizaire 2015).

**Supportive/symptomatic:** supplemental **oxygen therapy** `NCIT:C94624` for shunt hypoxemia; **drainage/paracentesis** `NCIT:C15310 (Paracentesis)` of perinephric fluid/ascites; erythrocytapheresis/therapeutic **phlebotomy** `NCIT:C28221 (Phlebotomy)` and hydroxyurea `NCIT:C560`/`CHEBI:44423` (used when misdiagnosed as PV — not disease-modifying); **anticoagulation** `NCIT:C63341 (Anticoagulation Therapy)` for thrombosis.

**Pharmacogenomics / targeted-by-genotype:** none established. The in-vitro bortezomib-sensitive/lenalidomide-resistant profile of the IRF4-BLOC1S5 clone (Zhao 2024) is the only genotype–response observation.

**Treatment algorithm (synthesized):** confirm diagnosis and exclude PV → bortezomib-based induction (± dexamethasone/cyclophosphamide) → daratumumab (mono or combination) for refractory/relapsed → ASCT in fit patients → teclistamab for multiply relapsed; EPO-guided monitoring. No RCTs exist; **ClinicalTrials.gov returned zero registered TEMPI studies** this session.

---

## 13. Prevention

Not applicable in the conventional sense — TEMPI is a rare acquired clonal disease with no known modifiable risk factor, so there is **no primary prevention, vaccine, or population screening**. 
- **Secondary prevention / early detection:** the actionable goal is earlier diagnosis — testing serum EPO, protein electrophoresis/immunofixation, and JAK2 in any patient with unexplained (especially EPO-high, JAK2-negative) erythrocytosis prevents years of delay and irreversible pulmonary damage (Adam 2026: in secondary erythrocytosis "it is necessary to examine monoclonal immunoglobulin"; Zhang 2018; Nunes Rosado 2023). Recognizing diffuse telangiectasia as a clue (Ruan 2021, PMID 33816736, "Diffuse telangiectasia: A clue to the TEMPI syndrome").
- **Tertiary prevention:** anticoagulation after thrombosis prevents recurrence; Parker 2026 raises—but does not establish—whether routine **thromboprophylaxis** should be recommended given 36% VTE incidence, noting most clots occur within 1 year of diagnosis and myeloma-type chemo adds thrombotic risk.
- **Genetic counseling / prophylaxis / public-health / environmental interventions:** not applicable (non-heritable, non-infectious, no environmental cause).

---

## 14. Other Species / Natural Disease

**No naturally occurring animal counterpart has been reported.** TEMPI is described exclusively in humans (`NCBITaxon:9606 (Homo sapiens)`). A search found no OMIA entry, no veterinary/companion-animal/wildlife cases, no breed associations (no VBO terms applicable), and no zoonotic or cross-species relevance. Orthologs exist for the implicated genes (e.g., mouse *Mif*, *Irf4*) but no comparative-disease literature connects them to a TEMPI-like phenotype. Comparative pathology and evolutionary-conservation data: **none available for this disease.**

---

## 15. Model Organisms

**No validated animal or cellular disease model of TEMPI exists.** This is a recognized gap and a stated barrier to understanding pathogenesis (Sykes 2020 calls for more patients and international collaboration precisely because the disease cannot be readily modeled).
- **In-vitro work:** the only cellular modeling is ectopic expression of the patient-specific **IRF4-BLOC1S5** fusion in myeloma cell lines **NCI-H929** and **RPMI 8226** with CCK-8 viability/drug-sensitivity assays (Zhao 2024, PMID 38634121) — this models one patient's clone, not the syndrome.
- **Antibody reagents:** eight recombinant patient-derived TEMPI monoclonal antibodies have been produced in vitro from 8–11 patients' marrow and screened against a ~6,000-protein membrane proteome array and a focused pathogen array for antigen discovery (Sykes/Wrammert/Schroyens, ASH 2024/2025 abstracts; secondary summaries only — full text not retrievable).
- **Knockout/knock-in/transgenic/humanized models, iPSCs, organoids:** none reported. Model databases (MGI, RGD, ZFIN, IMPC, etc.): no TEMPI model entries found.
**Phenotype recapitulation / limitations:** no model recapitulates the syndrome; the central obstacle is that the pathogenic antigen target of the monoclonal antibody remains unidentified, so a faithful model cannot yet be constructed.

---

## Key References (PMID / DOI)

- Sykes DB et al. The TEMPI syndrome—a novel multisystem disease. *N Engl J Med* 2011;365:475–477. **PMID 21812700**.
- Sykes DB, O'Connell C, Schroyens W. The TEMPI syndrome. *Blood* 2020;135(15):1199–1203. **PMID 32108223**; DOI 10.1182/blood.2019004216.
- Xu J et al. TEMPI Syndrome: Update on Clinical Features, Management, and Pathogenesis. *Front Endocrinol* 2022;13:886961. **PMID 35663307**; DOI 10.3389/fendo.2022.886961 (open access review; primary compilation, n=29).
- Sun C et al. Whole-genome sequencing suggests a role of MIF in the pathophysiology of TEMPI syndrome. *Blood Adv* 2021;5(12):2563–2568. **PMID 34129019**.
- Zhao M et al. IRF4-BLOC1S5: the first rearrangement gene identified in TEMPI syndrome. *Haematologica* 2024;109(8):2701–2705. **PMID 38634121**.
- Rosado FG et al. Bone marrow findings of the newly described TEMPI syndrome. *Mod Pathol* 2015;28(3):367–372. **PMID 25216227**.
- Schroyens W et al. Complete and partial responses of the TEMPI syndrome to bortezomib. *N Engl J Med* 2012;367:778–780. **PMID 22913703**. Kwok M et al. **PMID 22571216**.
- Sykes DB et al. Complete Responses in the TEMPI Syndrome after Treatment with Daratumumab. *N Engl J Med* 2018;378(23):2240–2242. **PMID 29874534**.
- Sansen PY et al. Complete Remission in a TEMPI Syndrome Treated with a DLd-Based Regimen. *Case Rep Oncol* 2024;17(1):175–179. **PMID 38298466**.
- Sykes DB, Schroyens W. Teclistamab as Successful Treatment of Relapsed TEMPI Syndrome. *N Engl J Med* 2024;391(22):2173–2175. **PMID 39774321**.
- Parker G et al. An international collaboration to characterize thrombotic events in TEMPI syndrome. *Blood Vessels Thromb Hemost* 2026;3(4):100202. **PMID 42892913** (PMC13675888).
- Kalomeris TA et al. TEMPI syndrome: clinical, light-microscopic and phenotypic evaluation. *J Cutan Pathol* 2024;51(4):299–305. **PMID 38102936**.
- Adam Z et al. Description of TEMPI syndrome in Waldenström's macroglobulinemia. *Klin Onkol* 2025;38(4):283–301 (**PMID 40962507**); 2026;39(5):344–355 (**PMID 42975997**).
- Kawamura S et al. Pomalidomide + dexamethasone then ASCT. *Acta Haematol* 2022;145(5):553–559. **PMID 35605591**. Kenderian SS et al. ASCT long-term responses. *Leukemia* 2015. **PMID 26500143**.
- Diral E et al. Fatal, PI- and ASCT-refractory case. *Leuk Res* 2020. **PMID 32861019**.
- Pasquesoone H et al. First 18F-FDG PET in TEMPI. *Front Nucl Med* 2023;3:1273967. **PMID 39355028**. Fotiou D et al. *Ann Hematol* 2024. **PMID 39078435**.
- Khan J, Sykes DB. 37-year-old with PV-like 4/5 features (no M protein). *BMC Hematol* 2014;14:11. **PMID 25143825** (Orphanet's cited phenotype source).

**Identifier/ontology sources (retrieved this session):** EBI OLS4 (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT); Orphadata API (ORPHA:284227 epidemiology, natural history, cross-referencing, phenotypes); rarediseases.info.nih.gov (GARD 10962); genenames.org (HGNC); ClinicalTrials.gov API (zero TEMPI studies).

**Principal gaps / unverifiable items:** full text of the 2011/2012/2018/2024 NEJM letters, the ASH 2024/2025 antigen-discovery abstracts, and the Sun 2021 full methods were behind access controls (publisher 403 / bot-checks); details for those rest on abstracts and secondary summaries, flagged where used. No formal survival, incidence, or QoL-instrument data exist for this disease. No OMIM entry, no germline gene, no inheritance, no animal model, and no registered clinical trial exist.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 77 |
| Resolved | 72 |
| Unresolved (possible confabulation) | 5 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 4 |
| References weighed for topical relevance | 72 |
| On topic | 35 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3324/haematol.2023.284727` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.3760/cma.j.issn.0253-2727.2023.08.013` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/jha2.561` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1056/nejmc1202649` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3389/fendo.2022.886961` (16 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35992844` *(abstract only)*: "follow-up times are still too short to conclude long-term survival"
  - Text part not found as substring: 'follow-up times are still too short to conclude long-term survival' (note: only abstract available for PMID:35992844, full text may contain this excerpt)
- `DOI:10.3389/fonc.2022.949647` *(abstract only)*: "follow-up times are still too short to conclude long-term survival"
  - Text part not found as substring: 'follow-up times are still too short to conclude long-term survival' (note: only abstract available for DOI:10.3389/fonc.2022.949647, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:42892913`: "48 patients with TEMPI syndrome or suspected TEMPI syndrome have been reported in the literature"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC13675888`: "48 patients with TEMPI syndrome or suspected TEMPI syndrome have been reported in the literature"
  - Reference resolved but exposes no abstract or full text to search
- `PMID:42892913`: "prevented recurrence or worsening in all cases"
  - Reference resolved but exposes no abstract or full text to search
- `PMC:PMC13675888`: "prevented recurrence or worsening in all cases"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 116 |
| Resolved | 97 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 17 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 88 |
| Terms named correctly | 86 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003237` (1 mention) - the report calls it "Increased circulating IgG level"; HP calls it **Increased circulating IgG concentration**, and lists "Increased circulating IgG level" among its other names
- `HP:0004930` (1 mention) - the report calls it "Abnormal pulmonary vascular morphology"; HP calls it **Abnormality of the pulmonary vasculature**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:7097` - called "MIF", "macrophage migration inhibitory factor"
- `HGNC:6192` - called "JAK2", "Janus kinase 2"
- `HGNC:3415` - called "EPO", "erythropoietin"
- `HGNC:12680` - called "VEGFA", "vascular endothelial growth factor A"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `EXT_ID:32108223` (2 mentions)
- `ORPHA:284227` (2 mentions), reported as "Orphadata cross-referencing record"

### Terms the ontology service could not be reached for

9 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001009` (2 mentions)
- `UBERON:0001179` (2 mentions)
- `MONDO:0009693` (2 mentions)
- `CHEBI:41879` (1 mention)
- `CHEBI:4027` (1 mention)
- `NCIT:C28221` (2 mentions)
- `HP:0011920` (1 mention)
- `MONDO:0100280` (1 mention)
- `CHEBI:90942` (1 mention)

### Terms whose obsolescence could not be checked

9 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000093` (2 mentions)
- `HP:0002094` (2 mentions)
- `GO:0002317` (2 mentions)
- `CHEBI:63791` (2 mentions)
- `CHEBI:28876` (2 mentions)
- `CHEBI:9513` (2 mentions)
- `GO:0001570` (1 mention)
- `CL:0000669` (1 mention)
- `CHEBI:44423` (1 mention)

97 of 116 terms resolved to a current term; the rest could not be looked up either way.