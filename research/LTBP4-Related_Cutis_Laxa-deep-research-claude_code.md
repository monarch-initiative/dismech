---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T06:25:21.029097'
end_time: '2026-12-25T06:36:50.800775'
duration_seconds: 689.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: LTBP4-Related Cutis Laxa
  mondo_id: MONDO:0013170
  category: Mendelian
  causal_genes: LTBP4
  omim_id: OMIM:613177
  synonyms: ARCL1C; Urban-Rifkin-Davis syndrome; autosomal recessive cutis laxa type
    1C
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
  - claude-opus-5-6
  web_search_requests: 10
  num_turns: 34
  total_cost_usd: 2.5627133549999996
  session_id: e41b9ef1-385c-412e-93ef-1778228888ff
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 273
  retrieval_calls: 268
  assistant_text_blocks: 6
citation_count: 66
reference_validation:
  total_references: 96
  verified: 86
  not_found: 10
  unverifiable: 0
  confabulation_rate: 0.104
  quotes_checked: 5
  quotes_valid: 5
  relevance_assessed: 86
  on_topic: 48
  unresolved_references:
  - PMID:40587079
  - DOI:10.1242/dmm.026005
  - DOI:10.1101/gad.229102
  - DOI:10.1002/jcp.21643
  - DOI:10.1002/jcp.22082
  - DOI:10.1016/j.matbio.2016.06.003
  - DOI:10.1016/j.ajhg.2021.04.016
  - DOI:10.1074/jbc.273.29.18459
  - DOI:10.1186/s13148-025-01924-x
  - DOI:10.1038/srep43714
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 109
  verified: 96
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 74
  labels_matching: 74
  not_configured: 4
  not_configured_terms:
  - ORPHA:221145
  - OMIM:613177
  - MGI:1321395
  - MGI:4352296
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** LTBP4-Related Cutis Laxa
- **MONDO ID:** MONDO:0013170 (if available)
- **Causal gene(s):** LTBP4
- **OMIM:** OMIM:613177
- **Synonyms:** ARCL1C; Urban-Rifkin-Davis syndrome; autosomal recessive cutis laxa type 1C
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **LTBP4-Related Cutis Laxa** covering all of the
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

The shell is restricted, so I'll read the pages through the web-fetch tool.

## Europe PMC batch: 17 PMIDs, plus the 25882708 full text, Noda 2013, and the Dabovic papers

Source note: all Europe PMC responses were HTTP 200 JSON from a non-preapproved source, so quotes are limited to 125 characters, are in quotation marks, and the paraphrases are my own wording. The full-text XML for 25882708 failed (see section B). Only the abstracts were read for the other papers.

### A. The 17 PMIDs (in the order requested)

**1. PMID 25882708**
- Title: "Latent transforming growth factor binding protein 4 regulates transforming growth factor beta receptor stability."
- Authors: first Su CT, last Urban Z.
- Journal: Hum Mol Genet, 2015 Jul; 24(14):4024-4036. Online 2015-04-16.
- DOI: 10.1093/hmg/ddv139. PMCID: PMC4476448.
- Quotes:
  - "TGFβ receptors 1 and 2 (TGFBR1 and TGFBR2) were reduced at the protein but not at the ribonucleic acid level."
  - "Our results show that LTBP4 interacts with TGFBR2 and stabilizes TGFβ receptors by preventing their endocytosis"
  - "Treatment with a TGFBR1 kinase inhibitor, endocytosis inhibitors or a lysosome inhibitor, normalized the levels"
- Paraphrase: In LTBP4-mutant human dermal fibroblasts (cutis laxa type 1C), extracellular TGFβ activity is elevated, yet pSMAD2 and pERK are lower. TGFBR1 and TGFBR2 are reduced at the protein level but not the mRNA level. Exogenous TGFβ1 first boosts SMAD2 phosphorylation briefly, then depresses phosphorylation and receptor abundance for longer. In mutant cells TGFBR1 co-localizes with lysosomes. A TGFBR1 kinase inhibitor, endocytosis inhibitors, or a lysosome inhibitor each normalize TGFBR1 and TGFBR2 levels. Co-immunoprecipitation shows LTBP4 binds TGFBR2. Knocking down LTBP4 lowers receptor levels and signaling in normal cells, and recombinant LTBP4 raises them in mutant cells. In an Ltbp4-deficient mouse model, reduced signaling and receptor levels were normalized by TGFBR1 kinase inhibition. The authors conclude LTBP4 stabilizes TGFβ receptors by blocking endocytosis and lysosomal degradation, in a ligand- and kinase-activity-dependent way. Human and mouse data are both present; the abstract does not name the mouse tissue.

**2. PMID 27585882**
- Title: "Function of Ltbp-4L and fibulin-4 in survival and elastogenesis in mice."
- Authors: first Bultmann-Mellin I, last Sterner-Kock A.
- Journal: Dis Model Mech, 2016 Nov; 9(11):1367-1374. Online 2016-09-01.
- DOI: 10.1242/dmm.026005. PMCID: PMC5117228.
- Quotes:
  - "solely expressing Ltbp-4L, survive to adulthood"
  - "correlates with severely impaired elastogenesis resulting in defective alveolar septation"
  - "a functional link between Ltbp-4L and fibulin-4 as a crucial molecular requirement for survival and elastogenesis in mice."
- Paraphrase: Mice lacking both LTBP-4 isoforms, like humans with ARCL1C, die early with impaired elastogenesis. Mice that only express the long isoform (Ltbp-4L) survive to adulthood. The key difference is that fibulin-4 incorporates normally into the matrix in Ltbp4S-/- mice but not in Ltbp4-/- mice. The authors combined the Ltbp4S knockout with fibulin-4 deficiency (Ltbp4S-/-;Fibulin-4R/R). These double mutants had a sharply shorter lifespan than either single mutant. They showed defective alveolar septation with airspace enlargement in the lung, thicker aortic walls with fragmented elastic lamellae, and aortic aneurysm with tortuosity. The data support a functional link between Ltbp-4L and fibulin-4 for survival and elastogenesis. This is an all-mouse study.

**3. PMID 25713297**
- Title: "Modeling autosomal recessive cutis laxa type 1C in mice reveals distinct functions for Ltbp-4 isoforms."
- Authors: first Bultmann-Mellin I, last Sterner-Kock A.
- Journal: Dis Model Mech, 2015 Apr; 8(4):403-415. Online 2015-02-20.
- DOI: 10.1242/dmm.018960. PMCID: PMC4381339.
- Quotes:
  - "identified Ltbp-4L as an important factor for elastogenesis and postnatal survival"
  - "We identified fibulin-4 as a previously unknown interaction partner of both Ltbp-4 isoforms"
  - "at least Ltbp-4L expression is essential for incorporation of fibulin-4 into the extracellular matrix"
- Paraphrase: Ltbp4S-/- mice did not replicate the human ARCL1C phenotype, so the authors knocked out both LTBP-4 isoforms in the germline (Ltbp4-/-). Comparing the two knockouts, Ltbp-4L is essential for elastogenesis and for postnatal survival. The two isoforms have distinct tissue expression patterns and molecular functions. Fibulin-4 was identified as a new binding partner of both isoforms. Ltbp-4L is needed for fibulin-4 to be incorporated into the extracellular matrix. The paper offers a mouse model of ARCL1C. All-mouse study.

**4. PMID 31548410**
- Title: "Fibulin-4 exerts a dual role in LTBP-4L-mediated matrix assembly and function."
- Authors: first Kumra H, last Reinhardt DP.
- Journal: Proc Natl Acad Sci U S A, 2019 Oct; 116(41):20428-20437. Online 2019-09-23.
- DOI: 10.1073/pnas.1901048116. PMCID: PMC6789559. An erratum (PMID 31843898) is listed in the metadata.
- Quotes:
  - "LTBP-4L is not secreted in the expected extended structure based on its domain composition"
  - "This conversion was only induced by fibulin-4 multimers associated with increased avidity for LTBP-4L"
  - "These data define fibulin-4 as a molecular extracellular chaperone for LTBP-4L."
- Paraphrase: LTBP-4L is secreted in a compact shape, not the extended form its domain layout would predict. Binding to fibulin-4 switches it to an elongated conformation. Only fibulin-4 multimers with enough avidity do this; monomers are inactive. The change alters LTBP-4L's binding to fibronectin and fibrillin-1 and its assembly into matrix. A brief exposure to fibulin-4 is enough to lock in the change, so a stable complex is not needed. The elongated LTBP-4L promotes elastogenesis only when fibulin-4 is present, since fibulin-4 delivers tropoelastin onto it. The authors describe fibulin-4 as an extracellular chaperone with a dual mechanism. The abstract describes cell and biophysical work only; it reports no animal experiments.

**5. PMID 12208849**
- Title: "Disruption of the gene encoding the latent transforming growth factor-beta binding protein 4 (LTBP-4) causes abnormal lung development, cardiomyopathy, and colorectal cancer."
- Authors: first Sterner-Kock A, last von Melchner H.
- Journal: Genes Dev, 2002 Sep; 16(17):2264-2273. Published 2002-09-01.
- DOI: 10.1101/gad.229102. PMCID: PMC186672.
- Quotes:
  - "Mice homozygous for the disrupted allele develop severe pulmonary emphysema, cardiomyopathy, and colorectal cancer."
  - "These highly tissue-specific abnormalities are associated with profound defects in the elastic fiber structure"
  - "epithelial cells have reduced levels of phosphorylated Smad2 proteins, overexpress c-myc"
- Paraphrase: A gene-trap mutation in the mouse Ltbp4 gene produces emphysema, cardiomyopathy, and colorectal cancer in homozygotes. The lung and heart phenotypes come with defects in elastic fiber structure. Extracellular TGF-β deposition is reduced. Epithelial cells show less phosphorylated Smad2, higher c-myc, and uncontrolled proliferation. The authors propose LTBP-4 acts both as a matrix structural component and as a local regulator of TGF-β deposition and signaling. Mouse study.

**6. PMID 19016471**
- Title: "Dual functions for LTBP in lung development: LTBP-4 independently modulates elastogenesis and TGF-beta activity."
- Authors: first Dabovic B, last Rifkin DB.
- Journal: J Cell Physiol, 2009 Apr; 219(1):14-22. Published 2009-04-01.
- DOI: 10.1002/jcp.21643. PMCID: PMC2719250.
- Quotes:
  - "was reversed by lowering TGF-beta2 levels"
  - "Reversal of the air-sac septation defect was not associated with normalization of the elastogenesis"
  - "two separate functions of LTBP-4 as a regulator of elastic fiber assembly and TGF-beta levels in lungs."
- Paraphrase: The authors examined lung development in Ltbp4S-/- mice from embryonic day 14.5 to postnatal day 7. Elastin defects appear as early as E14.5 and persist in alveolar walls, vessel media, and airway epithelium. The air-sac septation defect tracks with excessive TGF-β signaling and is reversed by reducing TGF-β2. TGF-β1, the only isoform known to bind LTBP-4, is not the culprit. Reversing septation does not fix elastogenesis, so LTBP-4 has two separate roles. Mouse study.

**7. PMID 15466481**
- Title: "Disruption of LTBP-4 function reduces TGF-beta activation and enhances BMP-4 signaling in the lung."
- Authors: first Koli K, last Keski-Oja J.
- Journal: J Cell Biol, 2004 Oct; 167(1):123-133. Online 2004-10-04.
- DOI: 10.1083/jcb.200403067. PMCID: PMC2172518.
- Quotes:
  - "Lung fibroblasts from these mice produced decreased amounts of active TGF-beta"
  - "Transfection of LTBP-4 rescued the -/- fibroblast phenotype, while LTBP-1 was inefficient."
  - "Treatment with active TGF-beta1 rescued BMP-4 and gremlin expression to wild-type levels."
- Paraphrase: Lung fibroblasts from LTBP-4-/- mice make less active TGF-β, while more latent TGF-β is secreted. TGF-β2 and TGF-β3 expression and secretion go up. Microarrays show higher BMP-4 and lower gremlin, along with more BMP-4 target gene expression (Id1 and Id2) and more fibronectin-rich matrix. The same BMP-4 and gremlin changes appear in mouse lung tissue. Transfecting LTBP-4 rescues the knockout fibroblasts, but LTBP-1 does not. Adding active TGF-β1 restores BMP-4 and gremlin to wild-type levels. The authors conclude that losing LTBP-4-mediated targeting and TGF-β1 activation boosts BMP-4 signaling. Mouse and in vitro fibroblast data.

**8. PMID 28684544**
- Title: "Role of LTBP4 in alveolarization, angiogenesis, and fibrosis in lungs."
- Authors: first Bultmann-Mellin I, last Sterner-Kock A.
- Journal: Am J Physiol Lung Cell Mol Physiol, 2017 Oct; 313(4):L687-L698. Online 2017-07-06.
- DOI: 10.1152/ajplung.00031.2017. No PMCID; the metadata lists it as not in Europe PMC or PMC.
- Quotes:
  - "results in lack of intact elastic fibers, which leads to disturbed pulmonary development"
  - "upregulation of TGF-β activity resulting in profibrotic processes in the lung"
  - "three different, interacting mechanisms might contribute to alveolar septation defects"
- Paraphrase: LTBP4 deficiency means no intact elastic fibers, which disturbs lung development and alveolarization in both humans and mice. The authors studied the lungs of Ltbp4-/- mice in detail. They propose three interacting mechanisms behind the septation defect: missing elastic fiber network, reduced angiogenesis, and upregulated TGF-β activity that drives fibrosis. Mouse study. Full text is not in Europe PMC, so this summary rests on the abstract only.

**9. PMID 40608550**
- Title: "Impact of N-linked glycans on the dual short fibulin/LTBP-4 axes regulating elastogenesis."
- Authors: first Nelea V, last Reinhardt DP.
- Journal: FEBS J, 2025 Nov; 292(21):5676-5696. Online 2025-07-03.
- DOI: 10.1111/febs.70171. PMCID: PMC12527114.
- Quotes:
  - "Fibulin-5 strongly interacted with and robustly induced a conformational extension of LTBP-4S"
  - "Loss of N-linked glycans from fibulin-5, but not LTBP-4S, reduced their interaction by about 10-fold"
  - "boosted elastic fiber-like assembly massively when fibulin-4 and LTBP-4L were additionally present"
- Paraphrase: The paper studies two axes, LTBP-4L with fibulin-4 and LTBP-4S with fibulin-5, and the N-linked glycans on each protein. Glycoproteomics maps the glycans. Glycans on LTBP-4L are needed for fibulin-4 to extend it, but glycans on fibulin-4 inhibit its tropoelastin binding and elastic fiber formation. Fibulin-5 extends LTBP-4S, which increases fibronectin binding and LTBP-4S deposition and roughly doubles elastic fiber formation. Removing fibulin-5's glycans cuts binding about tenfold and abolishes the extension. Extended LTBP-4S alone does not aggregate tropoelastin, but with fibulin-4 and LTBP-4L it strongly boosts elastic fiber-like assembly, and fibulin-5 glycans are essential for that. The abstract describes biochemical and in vitro work only; no animal or human-tissue data are described.

**10. PMID 20175115**
- Title: "Independent regulation of short and long forms of latent TGF-beta binding protein (LTBP)-4 in cultured fibroblasts and human tissues."
- Authors: first Kantola AK, last Koli K.
- Journal: J Cell Physiol, 2010 Jun; 223(3):727-736. Published 2010-06-01.
- DOI: 10.1002/jcp.22082. No PMCID; the metadata lists it as not in Europe PMC or PMC.
- Quotes:
  - "LTBP-4S and -4L proteins were secreted and processed differently."
  - "originate from control of transcription by two independent promoters"
  - "LTBP-4S was incorporated into the ECM, while full-length LTBP-4L was not readily detectable in the ECM."
- Paraphrase: The two LTBP-4 variants (short, S, and long, L) have distinct tissue patterns. Heart and skeletal muscle express both, liver mostly L, and lung and small intestine mostly S. Two independent promoters control this pattern. During secretion, most L is bound to TGF-β1, while most S is secreted free. S is incorporated into the extracellular matrix, but full-length L is barely detectable there. The paper uses cultured fibroblasts and human tissues; the abstract mentions no mouse work.

**11. PMID 27339457**
- Title: "Functional consequence of fibulin-4 missense mutations associated with vascular and skeletal abnormalities and cutis laxa."
- Authors: first Sasaki T, last von der Mark K.
- Journal: Matrix Biol, 2016 Dec; 56:132-149. Online 2016-06-23.
- DOI: 10.1016/j.matbio.2016.06.003. No PMCID; the metadata lists it as not in Europe PMC or PMC.
- Quotes:
  - "The substitutions E126K and C267Y impaired secretion of the protein, but not mRNA synthesis."
  - "The A397T mutation introduced an extra O-glycosylation site and deleted binding to LTBP1s."
  - "fibulin-4 binds stronger than fibulin-3 and -5 to LTBP1s, 3, and 4s"
- Paraphrase: Several fibulin-4 mutants were made in HEK293 cells and purified. Mutations affect secretion, protease resistance, matrix assembly, and binding partners, causing fibulin-4 deficiency or impaired elastic fiber formation. E126K and C267Y block secretion without affecting mRNA. E126K also weakens binding to collagen IV, fibrillin-1, LTBP1s, and LTBP4s. A397T adds an O-glycosylation site and abolishes LTBP1s binding. Wild-type fibulin-4 binds LTBP1, LTBP3, and LTBP4s more tightly than fibulin-3 or fibulin-5, and also binds LOX and LOXL1. E57K weakens binding to the LOX propeptide. This is a protein-biochemistry study, not an LTBP4 disease study, though LTBP4 is one of the binding partners tested.

**12. PMID 33991472**
- Title: "Bi-allelic premature truncating variants in LTBP1 cause cutis laxa syndrome."
- Authors: first Pottie L, last Callewaert B.
- Journal: Am J Hum Genet, 2021 Jun; 108(6):1095-1114. Online 2021-05-14.
- DOI: 10.1016/j.ajhg.2021.04.016. PMCID: PMC8206382. An erratum (PMID 34861177) is listed in the metadata.
- Quotes:
  - "homozygous premature truncating LTBP1 variants in eight affected individuals from four unrelated consanguineous families"
  - "C-terminal variants lead to an altered LTBP1 loosely anchored in the microfibrillar network"
  - "N-terminal truncation results in a loss of LTBP1 that does not alter TGFβ levels or ECM assembly"
- Paraphrase: Homozygous truncating LTBP1 variants were found in eight people from four consanguineous families. Features include cutis laxa, inguinal hernia, craniofacial dysmorphology, heart defects, craniosynostosis, short stature, brachydactyly, and syndactyly. In patient dermal fibroblasts, C-terminal variants leave a loosely anchored LTBP1 that increases ECM deposition and TGF-β activation and signaling. N-terminal truncations lose LTBP1 but do not change TGF-β levels or ECM assembly. In zebrafish ltbp1 mutants, collagen fibrillogenesis is abnormal in skin and intervertebral ligaments, with ectopic vertebral bone. One line also has voluminous, hypomineralized vertebrae. Human and zebrafish study; no mouse work in the abstract.

**13. PMID 23440719**
- Title: "LTBP4 genotype predicts age of ambulatory loss in Duchenne muscular dystrophy."
- Authors: first Flanigan KM, last Weiss RB (the author list ends with the collective "United Dystrophinopathy Project").
- Journal: Ann Neurol, 2013 Apr; 73(4):481-488. Online 2013-02-20.
- DOI: 10.1002/ana.23819. PMCID: PMC4106425.
- Quotes:
  - "Individuals homozygous for the IAAM LTBP4 haplotype remained ambulatory significantly longer than those heterozygous"
  - "displayed reduced phospho-SMAD signaling compared to VTTT fibroblasts"
  - "LTBP4 haplotype influences age at loss of ambulation, and should be considered in the management of DMD patients."
- Paraphrase: In a cohort of 254 non-ambulatory boys with DMD mutations, the authors genotyped four nonsynonymous LTBP4 SNPs, which form two haplotypes, VTTT and IAAM. IAAM homozygotes stayed ambulatory significantly longer than VTTT carriers. Among glucocorticoid-treated patients, IAAM homozygotes lost ambulation at about 12.5 years versus about 10.7 years for VTTT carriers. IAAM fibroblasts showed reduced phospho-SMAD signaling under TGF-β compared with VTTT. The authors conclude the haplotype affects age at ambulation loss and should be considered in management. Human study.

**14. PMID 27645114**
- Title: "Ltbp4 regulates Pdgfrβ expression via TGFβ-dependent modulation of Nrf2 transcription factor function."
- Authors: first Tomasovic A, last von Melchner H.
- Journal: Matrix Biol, 2017 May; 59:109-120. Online 2016-09-17.
- DOI: 10.1016/j.matbio.2016.09.006. No PMCID; the metadata lists it as not in Europe PMC or PMC. The abstract's license is CC BY.
- Quotes:
  - "LTBP4 induces Pdgfrβ signaling by inhibiting the antioxidant Nrf2/Keap1 pathway in a TGFβ-dependent manner"
  - "develop centrilobular emphysema reminiscent of late stage COPD"
  - "could be partially rescued by inactivating the antioxidant protein Sestrin 2 (Sesn2)"
- Paraphrase: Ltbp4S-/- mice develop centrilobular emphysema resembling late-stage COPD. Inactivating the antioxidant Sestrin 2 partly rescues this. Sesn2 knockouts increase Pdgfrβ-driven alveolar maintenance, which protects against smoke-induced emphysema. The authors hypothesized that the Ltbp4S-/- emphysema comes from defective Pdgfrβ signaling. They found that LTBP4 boosts Pdgfrβ signaling by inhibiting the Nrf2/Keap1 antioxidant pathway, in a TGF-β-dependent manner. They conclude Ltbp4 is a major player in lung remodeling and injury repair. Mouse study.

**15. PMID 9660815**
- Title: "Identification and characterization of a new latent transforming growth factor-beta-binding protein, LTBP-4."
- Authors: first Saharinen J, last Keski-Oja J.
- Journal: J Biol Chem, 1998 Jul; 273(29):18459-18469. Published 1998-07-01.
- DOI: 10.1074/jbc.273.29.18459. No PMCID; the metadata lists it as not in Europe PMC or PMC.
- Quotes:
  - "LTBP-4 was secreted from cultured human lung fibroblasts both in a free form and in a disulfide bound complex"
  - "One of the alternative amino-terminal forms contained an RGD sequence"
  - "The major LTBP-4 mRNA form is about 5.1 kilobase pairs in size and is predominantly expressed in the heart"
- Paraphrase: The authors cloned LTBP-4 from a human heart cDNA library, using an EST that matches the third 8-Cys repeat of LTBP-1. The gene has four splice forms, one of which has an RGD motif that may allow integrin binding. The gene maps to 19q13.1-19q13.2. Its main mRNA is about 5.1 kb and is expressed mainly in heart, aorta, uterus, and small intestine. Cultured human lung fibroblasts secrete LTBP-4 both free and disulfide-bound to a TGF-β LAP-like protein. Both forms deposit in the matrix, and plasmin releases the matrix-bound form. Cell and molecular-cloning study; no mouse work in the abstract.

**16. PMID 41194282**
- Title: "Constitutional epimutations in LTBP4, a component of the TGF-β signaling, and in BRCA1, as potential drivers of early-onset colorectal cancer."
- Authors: first Terradas M, last Valle L.
- Journal: Clin Epigenetics, 2025 Nov; 17:183. Online 2025-11-05.
- DOI: 10.1186/s13148-025-01924-x. PMCID: PMC12587707.
- Quotes:
  - "One early-onset CRC patient exhibited constitutional, likely monoallelic, methylation of CpG island 102 in LTBP4"
  - "LTBP4 double knockout mice develop colorectal adenomas and carcinomas"
  - "Our findings suggest that constitutional methylation of LTBP4 CpG island 102 may be associated with increased CRC risk"
- Paraphrase: The authors screened blood DNA from 46 patients with familial or early-onset colorectal cancer using an Illumina methylation array. One early-onset patient had likely monoallelic constitutional methylation of LTBP4 CpG island 102. Somatic methylation of this island is common in CRC and tracks with LTBP4 downregulation. LTBP4 double-knockout mice develop colorectal adenomas and carcinomas. No other patients had this methylation, and deleterious LTBP4 variants were not enriched compared with controls. A second patient had mosaic BRCA1 promoter methylation with no second hit in the tumor. The authors suggest LTBP4 methylation may raise CRC risk and call for more cases. They also note a possible link to emphysema. Human study plus mouse knockout data cited.

**17. PMID 42140931**
- Title: "LTBP4 deficiency inhibits NLRP3 inflammasome activation in cardiomyocytes and attenuates heart failure in male mice."
- Authors: first Ma S, last Meng D.
- Journal: Nat Commun, 2026 May; 17:6482. Online 2026-05-15.
- DOI: 10.1038/s41467-026-73125-w. PMCID: PMC13376860.
- Quotes:
  - "Cardiomyocyte-specific Ltbp4 deficiency attenuates NLRP3 inflammasome activation, cardiac dysfunction"
  - "Angiotensin II promotes the recruitment of intracellular LTBP4 to the microtubule-organizing center (MTOC) via dynein."
  - "LTBP4 is an important regulator of the NLRP3-NEK7 interaction and NLRP3 inflammasome activation in cardiomyocytes"
- Paraphrase: LTBP4 is elevated in plasma and cardiomyocytes of heart failure patients and in a male mouse model of pressure overload (transverse aortic constriction). Cardiomyocyte-specific Ltbp4 knockout reduces NLRP3 inflammasome activation, cardiac dysfunction, and fibrosis after TAC. Pressure overload raises LTBP4 partly through SP1. Angiotensin II drives LTBP4 to the microtubule-organizing center via dynein. There LTBP4 helps move NLRP3 and promotes its interaction with NEK7, activating the inflammasome. LTBP4 also raises NLRP3 transcription, and in patients LTBP4 correlates with NLRP3 and IL-1β. The authors propose LTBP4 as a therapeutic target. Human plus male-mouse study; cell work in cardiomyocytes.

### B. PMID 25882708 full text (PMCID PMC4476448): not available

The fullTextXML request returned HTTP 500 Internal Server Error from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4476448/fullTextXML. The response body was not retrieved. A 500 is not a retryable status, so I did not retry, and sending the same URL again would most likely fail the same way.

The abstract is the only source for these points:
- **Patient fibroblasts:** LTBP4-mutant human dermal fibroblasts show lower pSMAD2 and pERK despite higher extracellular TGF-β activity.
- **TGFBR1/TGFBR2 levels:** both are reduced at the protein level but not the mRNA level.
- **Endocytosis:** TGFBR1 co-localizes with lysosomes in mutant cells. Endocytosis inhibitors and a lysosome inhibitor each normalize receptor levels.
- **Inhibitor rescue:** a TGFBR1 kinase inhibitor, endocytosis inhibitors, or a lysosome inhibitor normalize TGFBR1 and TGFBR2 levels. Concentrations, durations, and replicate counts are not in the abstract.
- **Mouse treatment:** the abstract says that in an Ltbp4-deficient mouse model, reduced signaling and receptor levels were normalized by TGFBR1 kinase inhibitor treatment. It does not say the treatment was in lung, and it gives no doses or outcome measures beyond that. Lung tissue is not confirmed by the abstract.

The HTML version of the article (https://europepmc.org/articles/PMC4476448) and the DOI page are listed in the metadata. I did not fetch them, since they were not in the scope of the request.

### C. Noda et al. 2013 PNAS (PMCID PMC3581912): found by PMCID lookup

The keyword search for Noda did not return it in the top five results, so I looked it up by PMCID.
- Title: "Latent TGF-β binding protein 4 promotes elastic fiber assembly by interacting with fibulin-5."
- Authors: first Noda K, last Nakamura T.
- Journal: Proc Natl Acad Sci U S A, 2013 Feb; 110(8):2852-2857. Online 2013-02-04.
- PMID: 23382201. DOI: 10.1073/pnas.1215779110. PMCID: PMC3581912.
- Quotes:
  - "Decreased expression of LTBP-4 in human dermal fibroblast cells by siRNA treatment abolished"
  - "This elastogenic property of LTBP-4 is independent of bound TGF-β"
  - "Without LTBP-4, fibulin-5 and tropoelastin deposition was discontinuous and punctate in vitro and in vivo."
- Paraphrase: LTBP-4 promotes elastic fiber assembly through its interaction with fibulin-5. Knocking down LTBP-4 in human dermal fibroblasts stops the linear deposition of fibulin-5 and tropoelastin on microfibrils. Adding recombinant LTBP-4 increases elastin deposition without changing the expression of elastic fiber components. This effect does not depend on bound TGF-β: TGF-β-free LTBP-4 works as well as TGF-β-bound LTBP-4. Without LTBP-4, fibulin-5 and tropoelastin deposition becomes discontinuous and punctate, in vitro and in vivo. The authors suggest LTBP-4 is a possible target for elastic fiber regeneration.

### D. Dabovic papers and the PMC5333096 correction

**PMC4436707 is a Dabovic paper.**
- PMID: 24962333. Title: "Function of latent TGFβ binding protein 4 and fibulin 5 in elastogenesis and lung development."
- Authors: first Dabovic B, last Rifkin DB.
- Journal: J Cell Physiol, 2015 Jan; 230(1):226-236. Published 2015-01-01.
- DOI: 10.1002/jcp.24704. PMCID: PMC4436707.
- Quotes:
  - "The lung septation defect is normalized by genetically decreasing TGFβ2 levels."
  - "Therefore, the change in TGFβ-level in the lungs is not directly related to Ltbp4 deficiency"
  - "improves the lung septation compared to Ltbp4S(-/-) lungs"
- Paraphrase: Ltbp4S-/- mice have defects in lung septation and elastogenesis. Lowering TGF-β2 normalizes septation, but does not improve elastic fiber assembly. Lowering TGF-β1 or TGF-β3 does not help septation, so TGF-β2 is the elevated isoform. A form of Ltbp4 that cannot bind latent TGF-β does not change the lung phenotype, so normal lung development does not need LTBP4-latent TGF-β complexes. The TGF-β change likely follows from matrix changes. Combining Ltbp4S-/- with fibulin-5 loss (Fbln5-/-;Ltbp4S-/-) improves septation and removes the large elastin aggregates. The authors conclude that TGF-β2 contributes to septation and that Ltbp4 regulates fibulin-5-dependent elastic fiber assembly. Mouse study.

**The Dabovic 2009 paper (PMID 19016471, PMCID PMC2719250) is already covered in section A, item 6.**

**PMC5333096 is not a Dabovic paper.**
- PMID: 28252045. Title: "Latent TGF-β binding protein 2 and 4 have essential overlapping functions in microfibril development."
- Authors: first Fujikawa Y, last Nakamura T. Noda K is a coauthor, but Dabovic B is not listed.
- Journal: Sci Rep, 2017 Mar; 7:43714. Online 2017-03-02.
- DOI: 10.1038/srep43714. PMCID: PMC5333096.
- Quotes:
  - "LTBP-4, another microfibril-associated protein, compensates for the loss of LTBP-2 in microfibril formation."
  - "showed increased lethality due to emphysema, which was much more severe than that found in Ltbp4S null mice"
  - "These data suggest that LTBP-2 and -4 have critical overlapping functions in forming the robust structure"
- Paraphrase: LTBP-2 is needed for stable microfibril bundles in the ciliary zonules of the eye. The authors show that LTBP-4 compensates for LTBP-2 loss in microfibril formation. Ltbp2/4S double-knockout mice die early from emphysema, more severely than Ltbp4S knockouts. Their lung elastic fibers are severely disorganized and fragmented. Microfibril networks are reduced in double-knockout embryonic fibroblasts, and recombinant LTBP-2 or LTBP-4 restores them. Whole-body LTBP-4 expression restores ciliary zonule microfibril bundles in Ltbp2-null eyes. Mouse and cell study.

### E. Notes and limits
- The Dabovic and Noda papers were requested by PMCID. PMC4436707 and PMC5333096 were located through a PMCID search, and PMC3581912 through its own PMCID lookup.
- For all papers, the "first" and "last" author are taken from the Europe PMC authorString. For 23440719 the last named individual is Weiss RB; the collective "United Dystrophinopathy Project" follows.
- Papers marked "no PMCID" are not in PMC per Europe PMC metadata. Full text was not checked elsewhere.

### F. URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:{PMID}&resultType=core&format=json for PMIDs 25882708, 27585882, 25713297, 31548410, 12208849, 19016471, 15466481, 28684544, 40608550, 20175115, 27339457, 33991472, 23440719, 27645114, 9660815, 41194282, 42140931
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Requirement%20for%20LTBP-4%22%20OR%20%22latent%20TGF-%CE%B2%20binding%20protein%204%22%20fibulin-5%20elastogenesis%20Noda&resultType=core&format=json&pageSize=5
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC4436707%20OR%20PMCID:PMC5333096&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=PMCID:PMC3581912&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4476448/fullTextXML (HTTP 500, not retried)

## Europe PMC report: four LTBP4 cutis laxa papers

Europe PMC returned full text for three of the four records. Item 2 (PMC7727130) is the case report, item 3 (PMC6625097) is the 18-month-old case, and item 4 (PMC8446450) is a structural paper with no patients. For items 1, 3 and 4, WebFetch returned only the first ~39,900 characters verbatim, and a model-extracted summary for the rest. Statements that rest on that summary are marked **[summary]**. Quotes are limited to 125 characters or fewer.

### 1. PMC7727130 / PMID 33302946 (search: ext_id:33302946)
- **Title:** Two novel compound heterozygous variants of LTBP4 in a Chinese infant with cutis laxa type IC and a review of the related literature
- **Authors:** Qiang Zhang, Zailong Qin, Shang Yi, Hao Wei, Xun Zhao Zhou, Jiasun Su
- **Journal:** BMC Medical Genomics 2020;13:183
- **Date:** Published 10 Dec 2020 (received 30 Nov 2020, accepted 1 Dec 2020)
- **DOI:** 10.1186/s12920-020-00842-6
- **Abstract quotes:**
  - "Autosomal recessive cutis laxa type IC (ARCL IC, MIM: #613177) results from a mutation in the LTBP4 gene"
  - "This is the first report of a Chinese infant with ARCL IC in China due to novel pathogenic variations of LTBP4"
- **Summary:** The abstract describes a 28-day-old Chinese infant with generalised cutis laxa and two novel frameshift LTBP4 variants found by exome sequencing and confirmed by Sanger sequencing. The authors also review published cases.

**Case details (verbatim unless marked)**
- **Patient:** 28-day-old female, Chinese, from Nanning. Third child of a non-consanguineous couple, born at 36+2 weeks by breech delivery. Birth weight 3.02 kg, length 50 cm, head circumference 34 cm.
- **Examination:** Dysmorphic features (fat midface, smooth philtrum, hypertelorism, downturned mouth corners). Dry, thin skin with poor elasticity, visible veins and small wrinkles on the limbs. Umbilical hernia.
- **Imaging:** Chest imaging showed bilateral pneumonia and emphysema. Abdominal imaging showed multiple bladder diverticula and intestinal dilatation. Liver, cranial, hip and genital ultrasound were normal. Echocardiogram showed a 2 mm patent foramen ovale.
- **Labs:** Total bilirubin 225.47 µmol/L (ref 3–22), direct bilirubin 9.59, CK 379 U/L, lactate 4.8 mmol/L, pH 7.31, abnormal coagulation (APTT 49.2 s, D-dimer 1530 ng/mL FEU). Hearing screen normal.
- **Eyes:** Subhyaloid retinal haemorrhage.
- **Family history:** The mother's baby girl, born in 2012, had vomiting and bloating and died at about 2 months, with cause unknown. The pedigree lists an elder brother and an elder sister as unaffected. **[summary]** says an elder sister died of suspected digestive disease; the verbatim text describes the 2012 infant instead, so check this.
- **Variants (compound heterozygous, both novel):**
  - c.605_606delGT (p.Ser204fs*8), inherited from the father.
  - c.1719delC (p.Arg574fs*199), inherited from the mother.
  - Neither is in 1000 Genomes, HGMD, ClinVar or LOVD. gnomAD is not mentioned.
  - ACMG/AMP 2015 criteria were applied, but no class is given in the read text.
- **Treatment:** None stated in the verbatim text. **[summary]** says the parents declined treatment.
- **Outcome:** **[summary]** says respiratory distress worsened, with no explicit death of the proband.

**Literature review (verbatim where stated)**
- Background: 24 LTBP4 variants in 20 patients. Discussion: the disorder has been confirmed in 19 families. These two totals disagree.
- Discussion frequencies: birth-onset cutis laxa and dysmorphism 21/21 (100%); emphysema 16/17 (94.12%); respiratory distress 17/19 (89.47%); pneumonia 7/11 (63.64%).
- Table 1 percentages visible in the verbatim text: joint laxity 55.00%, consanguinity 52.38%, long philtrum 80.00%, fat midface 53.85%, narrow forehead 85.71%, periorbital swelling 60.00%, hypertelorism 84.62%, depressed nasal bridge with anteverted nares 81.82%, micrognathia 57.14%.
- The table is truncated before the cardiac, gastrointestinal and genitourinary rows. **[summary]** gives further rows, including bladder diverticula 68.42%, hypotonia 61.11%, peripheral pulmonary artery stenosis 55.00%, pulmonary hypertension 40.00%, hydronephrosis 37.50% and death 60.00% (12/20). These are not verified against the page text.
- **Other LTBP4 variants** in the literature table, and deaths with ages and causes, are not in the verbatim text. **[summary]** gives variant types as frameshift 10/24, nonsense 8/24, missense 3/24 and splice 3/24.

**Structural and genotype-phenotype statements (verbatim)**
- SWISS-MODEL predicts that the variants shorten the protein. The stated lengths are 1074 aa for wild type, 542 aa for p.Arg574fs*199 and 146 aa for p.Ser204fs*8. These numbers do not obviously match the p. nomenclature, so check them against the source.
- The authors say the variants cause premature termination of the open reading frame.

**Treatment suggestions:** None in the verbatim text. **[summary]** says the authors suggest genetic screening.

### 2. PMC6625097 / PMID 31115174 (search: ext_id:31115174)
- **Title:** Clinical and molecular characterization of an 18-month-old infant with autosomal recessive cutis laxa type 1C due to a novel LTBP4 pathogenic variant, and literature review
- **Authors:** Marco Ritelli, Francisco Cammarata-Scalisi, Valeria Cinquina, Marina Colombi
- **Journal:** Molecular Genetics & Genomic Medicine 2019;7(7):e00735
- **Date:** Published online 21 May 2019
- **DOI:** 10.1002/mgg3.735
- **PMCID:** PMC6625097 (the full text was fetched from this PMCID)
- **Abstract quotes:**
  - "Molecular analysis disclosed the novel homozygous c.1450del (p.Arg484Glyfs*290) pathogenic variant in exon 12"
  - "the reported patient did not show pulmonary emphysema, which is the most common and discriminative finding"

**Case details (verbatim unless marked)**
- **Patient:** 18-month-old Venezuelan female. Born at 39 weeks to consanguineous (first cousins) unaffected parents. Birth weight 3.6 kg (1.2 SD), length 50 cm (0.6 SD).
- **History:** Perinatal respiratory distress, neonatal hypotonia, delayed anterior fontanelle closure, postnatal growth retardation.
- **Course:** Clinical diagnosis of cutis laxa at 9 months. At 10 months, heart ultrasound showed a small interatrial septal defect without haemodynamic effect. Renal ultrasound showed right pyelocalicial ectasia and hydronephrosis.
- **Examination at 13 months:** Narrow forehead, down-slanting palpebral fissures, periorbital fullness, epicanthus, hypertelorism, long philtrum, fat midface, depressed nasal bridge, anteverted nares, posteriorly rotated ears, micro-retrognathia, short neck. Skin inelastic and redundant on cheeks, neck, axillae, arms, abdomen, buttocks and limbs. Umbilical hernia. Delayed psychomotor development, hypotonia, hypermobility of small joints.
- **Imaging:** Aortic arch prominent with mild tortuosity, diaphragmatic eventration, left-lung atelectasis, dilated and tortuous bowel. Normal lung parenchyma.
- **At 18 months:** Admitted with pneumonia and significant respiratory distress, treated with antibiotics and oxygen.
- **Variant:** Homozygous c.1450del (p.(Arg484Glyfs*290)), exon 12, NM_003573.2, a frameshift creating a premature termination codon. Both parents are heterozygous. Absent from gnomAD, Bravo, ClinVar and LOVD. Submitted to LOVD (LTBP4_000036). No ACMG class in the read text.
- **Treatment and outcome:** **[summary]** says the plan includes immunisation against respiratory infections, periodic lung function tests and periodic GI and urinary imaging. Outcome is not in the text beyond planned follow-up.

**Literature review (verbatim)**
- 18 patients from 14 families, including this patient.
- Cutis laxa and dysmorphism present from birth in 18/18.
- Craniofacial frequencies: depressed nasal bridge with anteverted nares 9/10, narrow forehead 9/11, hypertelorism 7/9, periorbital swelling 6/9, long philtrum 9/12.
- Emphysema in 13/13 patients other than this one.
- Mortality 72% (13/18). Mean age at death 2.4 years, median 6 months.
- The five survivors were all female, aged 1.5 to 23 years.
- Causes of death: pulmonary emphysema most common (10/12 with a known cause). Brain abscess and gastric perforation were each reported once.
- Individual deaths cannot be reliably matched to ages, because the Table 1 column headers are inconsistent (18 sub-headers against 17 grouped columns).
- **[summary]** gives further table frequencies, including diaphragmatic eventration 10/15, bladder diverticula 10/16, hydronephrosis 5/13, peripheral pulmonary artery stenosis 11/17, pulmonary hypertension 8/17, muscular hypotonia 10/15 and joint hypermobility 10/17. Treat these as unverified.
- **[summary]** gives a 23-variant table covering 18 patients. Key rows: Urban 2009 (P2 c.3554del, P3 c.791del and c.2570_2571delGCinsAA, P4 c.820T>G, P5 c.4127dup); Callewaert 2013 (P6 c.1342C>T and c.4115dup, P7 c.2408C>A, P8 c.3661C>T and c.3886C>T, P9 c.780+2T>G, P10 c.1263del, P11 c.1851C>A, P12 c.4127dup, P13 c.4128C>T, P14 c.3556T>C); Su 2015 (P15 c.883+1G>T and c.2161C>T, P16 c.2377_2378insA and c.3856T>A, P17 c.2632G>T and c.4113dup, P18 c.341-1G>C). Verify before use.

**Structural and genotype-phenotype statements:** The authors note the variant is predicted to trigger nonsense-mediated decay, but this was not tested because fibroblasts were unavailable. They say the phenotype is severe and that more cases are needed to define genotype-phenotype links.

### 3. PMC8446450 / PMID 34539739 (search: ext_id:34539739)
- **Title:** Autosomal Recessive Cutis Laxa 1C Mutations Disrupt the Structure and Interactions of Latent TGFβ Binding Protein-4
- **Authors:** Yasmene F. Alanazi, Michael P. Lockhart-Cairns, Stuart A. Cain, Thomas A. Jowitt, Anthony S. Weiss, Clair Baldock
- **Journal:** Frontiers in Genetics 2021;12:706662
- **Date:** Published online 3 Sep 2021 (received 7 May 2021, accepted 23 Jul 2021)
- **DOI:** 10.3389/fgene.2021.706662
- **Abstract quotes (verbatim):**
  - "LTBP4 mutations are linked to autosomal recessive cutis laxa type 1C (ARCL1C), a rare congenital disease"
  - "Our results suggest that LTBP4 mutations contribute to ARCL1C by disrupting the structure and interactions of LTBP4"

**Summary:** This is a biophysical study of recombinant LTBP4 N- and C-terminal fragments carrying three ARCL1C missense variants. It contains no patient data.

- **Variants (protein level only):** p.C274G (N-terminal hybrid domain), p.C1186R (second TB domain) and p.C1286S (16th cbEGF domain). The intro reports that C1186R occurred in a homozygous patient with severe disease, and that C1286S occurred in a 14-year-old compound heterozygous with p.G793Efs*5 and milder pulmonary disease.
- **Structure (verbatim):** Both terminal regions are monomeric in solution and elongated. The N-terminal region is relatively inflexible and the C-terminal region is flexible. C1186R reduces β-sheet content (26.6%) and increases unordered structure (64%). C1286S has little effect on CD spectra.
- **Interactions:** **[summary]** reports fibrillin-1 binding is only modestly weakened (K_D 15.81 nM wild type, 40.22 nM C1186R). Tropoelastin binding is weaker for both C-terminal mutants (wild type 57 nM, C1286S 151 nM, C1186R 154 nM). C274G increases fibulin-4 binding about 7-fold. Heparan sulphate binding is unchanged. All of these are **[summary]**, not verified text.
- **Internal inconsistencies:** The discussion calls one mutant "C1186S" where the rest of the text says C1286S. Heparan sulphate K_D values are swapped between the text and the Figure 7 legend.
- **Treatment, deaths, and literature tables:** None present.

### Caveats
- Items 1 and 2 were fetched with partial verbatim text, so their tables and most of their discussion rest on the model summary. The verbatim parts are marked in each section.
- The LTBP4 variant lists for items 1 and 2 come from table layouts that are partly garbled, so they should be checked against the original articles before use in a clinical or database context.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7727130/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:33302946&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:31115174&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6625097/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:34539739&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8446450/fullTextXML

# Europe PMC report: 15 PMIDs (LTBP4 and cutis laxa literature)

All 15 search records were retrieved (HTTP 200). Five full-text XML fetches succeeded. Two returned HTTP 500 and were not retried, since 500 is not a retryable status. Three of the listed papers have no PMCID, so no full text exists to fetch for them. Quotes are kept under 125 characters and are marked; everything else is paraphrase.

**Fetch notes**
- `PMC7183407` (32341818) full text: HTTP 500, permanent. Only the record and abstract are available.
- `PMC4199921` (24844858) full text: HTTP 500, permanent. Only the record is available. The record has no abstract.
- `PMC13182162` (41076474): about 40k characters were read verbatim. The next roughly 100k were a model-extracted summary, and the final ~31.7k characters were not read. Numbers marked (S) below come from that summary and should be checked against the PDF or the full article.
- `PMC9805176` (35972031): the first ~40k characters were read verbatim, which covers the case and most of the discussion. The model summary of the remainder contradicted the verbatim text on case details, so I relied only on the verbatim portion.
- Not fetched: `PMC9353980` (35921570) and `PMC13439482` (42554033). Europe PMC flags both as not open access, though they are free to read there. I can fetch them if you want.
- Canonical URLs read: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:{PMID}&resultType=core&format=json` for all 15, plus `.../rest/{PMCID}/fullTextXML` for PMC12622950, PMC9805176, PMC13182162. The PMC7183407 and PMC4199921 full-text requests failed.

---

## 1. PMID 35445908
- **Title:** Autosomal recessive cutis laxa type 1C with a homozygous LTBP4 splicing variant: a case report and update of literature.
- **Authors:** Mazaheri M ... Vahidnezhad H
- **Journal:** Mol Biol Rep. 2022 May;49(5):4135-4140
- **Date:** e-pub 2022-04-20; print 2022-05-01
- **DOI:** 10.1007/s11033-022-07454-6
- **PMCID / OA:** none; not open access
- **Abstract quotes:**
  - "Unfortunately, the proband developed several heart problems and died at the age of seven months and seven days."
  - "The WES showed a novel homozygous mutation (c.533-1G > A) in exon six of the LTBP4 gene."
- **Details (abstract only):**
  - Proband: a 7-month-old Iranian boy with ARCL1C. Sex is male per the record's indexing.
  - Features: cutis laxa mainly on the face, chest and abdomen, plus respiratory distress and craniofacial features.
  - Prenatal finding: diaphragmatic hernia. Other reported anomalies: atrial septal defect and pyloric stenosis.
  - Variant: novel homozygous c.533-1G>A in LTBP4 exon 6, found by whole-exome sequencing.
  - Outcome: death at 7 months 7 days from heart problems.
  - Literature review: described in the abstract, with no counts given.

## 2. PMID 35972031
- **Title:** First report of a short in-frame biallelic deletion removing part of the EGF-like domain calcium-binding motif in LTBP4 and causing autosomal recessive cutis laxa type 1C.
- **Authors:** Ravel JM ... Bonnet C
- **Journal:** Am J Med Genet A. 2022 Nov;188(11):3343-3349
- **Date:** e-pub 2022-08-16; print 2022-11
- **DOI:** 10.1002/ajmg.a.62954
- **PMCID / OA:** PMC9805176; open access (CC BY)
- **Abstract quotes:**
  - "The present report describes the case of a 17-months-old girl with cutis laxa"
  - "showed a new nine base-pairs homozygous in-frame deletion in LTBP4 gene"
- **Details (abstract and full text):**
  - Patient: a 17-month-old girl at last exam. Parents are a related couple of Algerian origin (their mothers are half-sisters). She is the third child; the parents and unaffected siblings are heterozygous carriers.
  - Birth: 38 weeks, 2820 g (31st centile), with intrauterine growth restriction.
  - Growth at 17 months: weight 9.7 kg, height 78 cm, both described as normal for age.
  - Skin: loose, elastic, flabby skin from birth, with an aged appearance.
  - Face: periorbital swelling, hypertelorism, long philtrum, depressed nasal bridge, microretrognathia, relatively large ears, prominent cheeks.
  - Chest: mild pectus excavatum. No hernia was noted, including umbilical.
  - Lungs: emphysema in both lower lobes, first seen at 10 months and enlarging by 17 months. A possible bronchogenic cyst was noted. Pulmonary arteries were hypoplastic.
  - Heart: minimal aortic arch hypoplasia, minimal aortic insufficiency, no valve disease. Left ventricular ejection fraction 70% at birth.
  - Variant: NM_003573.2:c.3774_3782del, p.(Asp1259_Asp1261del), in exon 30. ACMG class 4, likely pathogenic. Not in gnomAD.
  - RNA: no exon 30 skipping was detected by RT-PCR. Protein-level effect predicted with AlphaFold.
  - Literature review: 21 other LTBP4-related cases in 20 families. Her features match the reported frequencies: periorbital swelling 7/11, hypertelorism 12/14, long philtrum 13/16, depressed nasal bridge 12/14, microretrognathia 9/15.
  - Outcome: alive at last exam; no death reported in the verbatim text.

## 3. PMID 32341818
- **Title:** Identification of a Novel 19-bp Deletion Mutation in LTBP4 Using Exome Sequencing in Two Siblings with Autosomal Recessive Cutis Laxa Type 1C.
- **Authors:** Gupta N ... Kabra M
- **Journal:** J Pediatr Genet. 2020 Jun;9(2):125-131
- **Date:** e-pub 2019-10-22; print 2020-06
- **DOI:** 10.1055/s-0039-1698806
- **PMCID / OA:** PMC7183407; free in Europe PMC, not flagged open access (embargo date 2021-06-01)
- **Abstract quotes:**
  - "we describe the first Indian family with cutis laxa as a result of a novel 19 base pair homozygous deletion"
  - "leading to premature termination of short isoform LTBP-4S"
- **Details:**
  - Two siblings from one Indian family, both affected.
  - Variant: novel homozygous 19-bp deletion in LTBP4, identified by exome sequencing. It causes premature termination of the short isoform LTBP-4S.
  - Ages, sex, phenotype and outcome are not in the abstract. The full-text fetch failed (HTTP 500), so these remain unknown.

## 4. PMID 40709863
- **Title:** Autosomal Recessive Cutis Laxa Type 1C with LTBP4 Mutation: Unmasking an Exceptional Case in the Indian Subcontinent.
- **Authors:** Senapati D ... Symoens S
- **Journal:** Indian Dermatol Online J. 2025 Nov;16(6):969-972 (letter)
- **Date:** e-pub 2025-07-02; print 2025-11-01
- **DOI:** 10.4103/idoj.idoj_1028_24
- **PMCID / OA:** PMC12622950; open access (CC BY-NC-SA)
- **Abstract:** none; this is a letter.
- **Details (full text, verbatim):**
  - Patient: a 2.5-year-old girl, the first child of second-degree consanguineous parents. Indian.
  - Skin laxity since about 15 days after birth, with an aged appearance. Bilateral inguinal hernias since about 8 months.
  - Growth: severe stunting, weight-for-age more than 3 SD below average. Development normal.
  - Dysmorphic features: down-slanting palpebral fissures, periorbital laxity, broad flat nose, sagging cheeks, low-set ears, high-arched palate.
  - Lungs: reduced air entry on the left. Chest X-ray: bowel loops herniating through a diaphragmatic defect.
  - CT of chest and abdomen: large anterior diaphragmatic hernia containing omentum, small and large bowel, and part of the superior mesenteric artery.
  - ECG, echocardiogram and skeletal survey: normal. Eyes: lax conjunctiva, no corneal clouding, normal fundus.
  - Skin biopsy: H&E showed reduced dermal elastic fibres. Verhoeff-van Gieson showed decreased and fragmented elastic fibres.
  - Variant: homozygous frameshift NM_001042545.2:c.7_13dup, p.(Val5GlyfsTer98). Heterozygous in both parents.
  - Management: bilateral herniotomy and diaphragmatic hernia repair were recommended. Outcome is not stated.
  - Literature (paraphrased from the text): over 200 cases documented worldwide. Before this report, two cases had been published from India, so this is the third. The largest LTBP4 series covered 12 families, with mortality above 80% and a mean age at death of about 4 years.
  - Management advice: no specific medical treatment; multisystem follow-up; surgical repair of hernias; plastic surgery not recommended because of the risk of lung failure with positive-pressure ventilation; skin laxity often relapses.
  - Genetic counselling: with both parents heterozygous, each sibling has a 25% chance of being affected. Prenatal and preimplantation testing can be offered.

## 5. PMID 40189904
- **Title:** Autosomal recessive cutis laxa type 1C with a compound heterozygous frame shift and nonsense LTBP4 variants.
- **Authors:** Shoburu K ... Hataya H
- **Journal:** Pediatr Int. 2025;67(1):e15893
- **Date:** e-pub 2025-01-01; print 2025-01
- **DOI:** 10.1111/ped.15893
- **PMCID / OA:** none; not open access
- **Abstract:** none in the record.
- **Details:** Only the title and metadata are available. The title reports compound heterozygous frameshift and nonsense LTBP4 variants. Keywords include emphysema, cutis laxa, elastic fibers and whole-exome sequencing. No patient details are available.

## 6. PMID 42298861
- **Title (English, as bracketed in the record):** Two cases of lethal neonatal-type cutis laxa syndrome with sublingual outgrowths by homozygous variation of LTBP4 gene.
- **Authors:** Zhang YQ ... Li L
- **Journal:** Zhonghua Er Ke Za Zhi (Chinese Journal of Pediatrics). 2026 Jul;64(7):828-830
- **Date:** e-pub 2026-07-01
- **DOI:** 10.3760/cma.j.cn112140-20260325-00239
- **PMCID / OA:** none; not open access
- **Language:** Chinese
- **Abstract:** none in the record.
- **Details:** Title and MeSH terms only. Two infants with a lethal neonatal form of cutis laxa and sublingual outgrowths, both with a homozygous LTBP4 variant. The MeSH term "Fatal Outcome" is indexed. Ages, sex, variant nomenclature and survival details are not available.

## 7. PMID 42554033
- **Title:** A Case Report of a Novel LTBP4 Variant in Urban-Rifkin-Davis Syndrome Presenting With Lobar Overinflation in an Adolescent Girl.
- **Authors:** Suvarna KC ... Goyal JP
- **Journal:** Pediatr Pulmonol. 2026 Aug;61(8):e71769 (indexed as a letter)
- **Date:** e-pub 2026-08-01; print 2026-08
- **DOI:** 10.1002/ppul.71769
- **PMCID / OA:** PMC13439482; free in Europe PMC, not flagged open access. Full text not fetched.
- **Abstract:** none in the record.
- **Details:** Title only. An adolescent girl with a novel LTBP4 variant and lobar overinflation. The full text could be fetched on request.

## 8. PMID 35921570
- **Title:** Overview of the Pulmonary Manifestations in Patients with Autosomal Recessive Cutis Laxa Type IC.
- **Authors:** Mutlu-Albayrak H ... Damar Ç
- **Journal:** Pediatr Allergy Immunol Pulmonol. 2020 Dec;33(4):207-212
- **Date:** e-pub 2020-09-30; print 2020-12
- **DOI:** 10.1089/ped.2020.1156
- **PMCID / OA:** PMC9353980; free in Europe PMC, not flagged open access. Full text not fetched.
- **Abstract quotes:**
  - "The overall prognosis is poor, and most patients die in infancy because of severe pulmonary emphysema (PE)."
  - "The variable severity of pulmonary findings was shown in these patients."
- **Details (abstract):** Three patients from two unrelated families, all molecularly confirmed.
  - Family 1, variant c.3740A>G: a 5-year-old boy with pulmonary artery stenosis, persistent cough, and mild restriction on lung function tests.
  - Family 2, variant c.2T>G: a 7-year-old girl with emphysema on imaging. She had a diaphragmatic hernia repaired surgically, recurrent bronchiolitis and pulmonary infections, and mixed obstructive and restrictive function.
  - Family 2 cousin: neonatal respiratory distress, then death from bilateral pneumothorax in early infancy.
  - Two of the three patients are alive and in childhood.
  - Ancestry: Turkey (affiliations).

## 9. PMID 40043299
- **Title:** Ocular Manifestations in Congenital Cutis Laxa: A Case Series.
- **Authors:** Van Slycken A ... Kreps EO
- **Journal:** Cornea. 2025 Mar;44(9):1107-1112
- **Date:** e-pub 2025-03-05; print 2025-03-01
- **DOI:** 10.1097/ico.0000000000003845
- **PMCID / OA:** none; not open access
- **Abstract quotes:**
  - "A high rate of corneal geometry change was detected in this heterogeneous cohort of patients with CL"
  - "Reduced corrected visual acuity was detected solely in patients with the ATP6V0A2 subtype."
- **Details (abstract):**
  - Design: prospective cross-sectional study at Ghent University Hospital, Belgium.
  - Cohort: 13 genetically confirmed patients (26 eyes). Abstract reports 4 males (30%) and 9 females (69%).
  - Genotypes: 5 ELN, 1 FBLN5, 2 LTBP4, 4 ATP6V0A2, 1 PYCR1.
  - Refraction: 6 emmetropic (46%), 5 myopic (38%), 2 hyperopic (15%).
  - Corneal findings: 3 keratoconus (23.1%). All 4 ATP6V0A2 patients had marked corneal tomographic abnormalities, either high astigmatism or pronounced flattening and thinning.
  - Visual acuity: reduced corrected acuity only in the ATP6V0A2 group.
  - Ages and ancestry: not in the abstract.

## 10. PMID 24844858
- **Title:** Biomechanical properties of the skin in cutis laxa.
- **Authors:** Kozel BA ... Urban Z
- **Journal:** J Invest Dermatol. 2014 Nov;134(11):2836-2838 (letter)
- **Date:** e-pub 2014-05-20; print 2014-11
- **DOI:** 10.1038/jid.2014.224
- **PMCID / OA:** PMC4199921; open access (NIH manuscript NIHMS595968). Full-text fetch failed with HTTP 500.
- **Abstract:** none in the record.
- **Details:** Title and MeSH indexing only. The indexing lists cutis laxa (physiopathology), elastin, ATP6V0A2, LTBP4, elasticity and viscosity, ROC curves, and case-control and cohort design. No numbers, ages, sex or outcomes are available.

## 11. PMID 39121531
- **Title:** Effect of decreased expression of latent TGF-β binding proteins 4 on the pathogenesis of emphysema as an age-related disease.
- **Authors:** Ishii M ... Akishita M
- **Journal:** Arch Gerontol Geriatr. 2024 Dec;127:105597
- **Date:** e-pub 2024-08-04; print 2024-12
- **DOI:** 10.1016/j.archger.2024.105597
- **PMCID / OA:** none; not open access
- **Abstract quotes:**
  - "Under the suppression of LTBP4, significant changes were observed in the following"
  - "Smoking is the most common cause of emphysema"
- **Details (abstract):** This is a cell-culture study, not a patient study. Human lung fibroblasts were treated with LTBP4 siRNA or control siRNA.
  - LTBP4 knockdown reduced cell contractility and elastin expression.
  - It increased p16 (senescence) and TNF-α.
  - It reduced GSTM3 and SOD, lowered mitochondrial membrane potential, and reduced VEGF.
  - N-acetylcysteine or recombinant LTBP4 restored contractility and GSTM3.
  - The authors propose LTBP4 loss contributes to alveolar wall destruction in emphysema. No numbers are given in the abstract.

## 12. PMID 34807425
- **Title:** Clinical and Molecular Delineation of Cutis Laxa Syndromes: Paradigms for Homeostasis.
- **Authors:** Beyens A ... Callewaert B
- **Journal:** Adv Exp Med Biol. 2021;1348:273-309 (book chapter, review)
- **Date:** published 2021-01-01; print 2021
- **DOI:** 10.1007/978-3-030-80614-9_13
- **PMCID / OA:** none; not open access. An erratum exists (PMID 34985652).
- **Abstract quotes:**
  - "Mendelian forms are often pleiotropic in nature and classified upon systemic manifestations and mode of inheritance."
  - "Though impaired elastogenesis is a common denominator in all Mendelian forms of CL"
- **Details (abstract):** A review of clinical and molecular features across cutis laxa types.
  - Acquired forms are progressive and can follow skin inflammation. Mendelian forms are classified by systemic manifestations and inheritance.
  - Gene defects affect elastic fibre structure, or metabolic pathways such as cellular trafficking, proline synthesis, and mitochondrial function.
  - Covers human and animal data on elastic fibre assembly. No patient numbers are given.

## 13. PMID 26866239 (GeneReviews)
- **Title:** LTBP4-Related Cutis Laxa.
- **Authors:** Callewaert BL, Urban Z
- **Journal:** GeneReviews, University of Washington, Seattle. Bookshelf ID NBK343782
- **Date:** first publication 2023-02-23 per Europe PMC; the record's pubYear is 1993
- **DOI:** none in the record
- **PMCID / OA:** no PMCID in the record. Open access flag Y; free via Europe PMC and NCBI Bookshelf.
- **Abstract quote:** "Early demise has been associated with pulmonary emphysema."
- **Details (from the summary sections in the record, paraphrased):**
  - **Clinical characteristics:** cutis laxa; early childhood-onset pulmonary emphysema; peripheral pulmonary artery stenosis; signs of generalised connective tissue disease such as inguinal hernias and hollow visceral diverticula of intestine or bladder. Other features include pyloric stenosis, diaphragmatic hernia, rectal prolapse, GI elongation or tortuosity, cardiovascular anomalies, pulmonary hypertension, hypotonia, and frequent chest infections. Bladder diverticula and hydronephrosis are common.
  - **Diagnosis:** established in a proband with cutis laxa and biallelic pathogenic LTBP4 variants.
  - **Management:** treatment is mainly symptomatic. Emphysema: inhaled corticosteroids, atropine, selective beta-2 bronchodilators, and oxygen as needed. GI problems: medical or surgical treatment. Bladder: teaching complete emptying during voiding. Pulmonary artery stenosis and pulmonary hypertension: treat if clinically relevant. Physical therapy for muscle strength and stability. Routine vaccination against respiratory infections is important.
  - **Surveillance:** yearly lung function and oxygenation testing; repeat imaging of GI, urinary and cardiovascular systems.
  - **Avoid:** positive-pressure ventilation unless life-saving; exposure to respiratory infections; smoking, which can rapidly worsen lung function; isometric exercise and contact sports or activities that risk abdominal trauma or joint injury; sunbathing or tanning.
  - **Genetic counselling:** autosomal recessive. With both parents heterozygous, each sibling has a 25% chance of being affected, a 50% chance of being an asymptomatic carrier, and a 25% chance of being unaffected and not a carrier. Carrier testing for at-risk relatives, prenatal testing, and preimplantation testing are possible once the variants are known in an affected relative.
  - The record has no case-level data. The full GeneReviews text on NCBI Bookshelf (NBK343782) was not fetched. It is a different host, and I can fetch it if you want the exhaustive version.

## 14. PMID 41349292
- **Title:** A proposed nosology of inherited disorders of the extracellular matrix (ECM): Insights from the IEMbase and dyadic classification.
- **Authors:** Giunta C ... Rohrbach M
- **Journal:** Mol Genet Metab. 2026 Jan;147(1):109288
- **Date:** e-pub 2025-11-13; print 2026-01
- **DOI:** 10.1016/j.ymgme.2025.109288
- **PMCID / OA:** none; not open access (licence CC BY, but not flagged as open access in Europe PMC)
- **Abstract quotes:**
  - "We have identified 252 inherited disorders of the extracellular matrix (ECM) caused by 154 different gene defects"
  - "Conversely, 72.6 % of disorders have multiple phenotypes"
- **Details (abstract):** A classification of ECM disorders into 8 categories. Skeletal (18%), ocular (12%), neurological (10%) and dysmorphic (10%) features were most common. Cardiovascular, dermatological, ear, muscular, digestive, endocrine and haematological features were 3-7%.
  - Among skeletal features: joints 25.8%, spine 18.0%, upper limbs 14.3%, lower limbs 14.1%, mineralisation 11.5%.
  - 27.4% of disorders have a single phenotype; 72.6% have several.
  - LTBP4-related cutis laxa is listed with 10 phenotypes, one of the most multi-system disorders in the set. SMAD4-related Myhre syndrome (gain of function) has up to 11.
  - No patient-level data.

## 15. PMID 41076474
- **Title:** Deleterious variants in LTBP4 are associated with severe pediatric sepsis.
- **Authors:** Qin Y ... Park HJ
- **Journal:** Pediatr Res. 2026 Jun;99(5):2007-2018
- **Date:** e-pub 2025-10-11; print 2026-06-01
- **DOI:** 10.1038/s41390-025-04420-3
- **PMCID / OA:** PMC13182162; open access (CC BY)
- **Abstract quotes:**
  - "Rare variants in LTBP4 are significantly associated with the most severe pediatric sepsis phenotype (PedSep-D)"
  - "one whole-exome significant gene (LTBP4) and two suggestive significant genes (PLA2G4E, CCDC157)"
- **Details (verbatim full text unless marked S):**
  - **Cohort:** PHENOMS multicentre study, enrolled 2015-2017. Children aged 44 weeks to 18 years with suspected infection, 2 or more SIRS criteria, one or more organ failures and an indwelling arterial or central line. Of 404 enrolled, 381 parents consented to sequencing. Sequencing was completed on 332 (2018-2020). After QC, 319 were analysed.
  - **Phenotype sizes (n, %):** PedSep-A 116 (36%), B 86 (27%), C 77 (24%), D 40 (13%).
  - **PedSep-D versus others (Table 2, verbatim):** age mean (SD) 8 (6) vs 6 (6), p=0.242; male 25 (62.5%) vs 150 (53.8%); previous healthy 17 (42.5%) vs 136 (48.7%); surgery 8 (20.0%) vs 30 (10.8%); organ-failure index 3.0 (1.1) vs 1.6 (0.6), p<0.001; ferritin median 575.0 vs 180.0 ng/mL, p<0.001.
  - **Analysis:** exome-wide gene-based SKAT, adjusted for age, sex and 4 ancestry PCs. 3846 genes tested (Methods). Exome-wide threshold 1.3e-05.
  - **LTBP4 (S):** 8 carriers, 6 in PedSep-D and 2 controls. Four variants: rs370696272 (Leu27Leu), rs573310430 (Arg984Cys, CADD 34), 19:41132970:C:T (Pro1388Leu, CADD 25.8), rs200607327 (Gly1437Arg, CADD 27). SKAT p=1.069e-05, OR 24.4 (6/40 vs 2/279).
  - **LTBP4 carriers (S):** median age 8 (IQR 5-12). Sex 3 female, 5 male. Ancestry: White 3, Black 4, other 1; Hispanic 2. Mortality 2/8 (25%) vs 26/311 (8.4%) among non-carriers.
  - **PLA2G4E (S):** 6 carriers (4 cases, 2 controls). SKAT p=3.288e-05, OR 15.4. Mortality 1/6 vs 27/313.
  - **CCDC157 (S):** 17 carriers (7 cases, 10 controls). SKAT p=6.192e-05, OR 5.7. Mortality 1/17 vs 27/302.
  - **Other (S):** ADAMTS13 partly mediated the LTBP4 effect (16% of the total). IL-6 and IL-4 were higher in LTBP4 carriers, and ferritin higher (p=0.023). No pathway (GAUSS) was significant.
  - **Survival:** no survival analysis beyond the mortality counts above.
  - Not read: the final ~31.7k characters, likely the discussion and references.

---

## Summary of gaps
- **Abstracts or case details unavailable (no PMCID or not open access):** 35445908 (abstract only), 40189904, 42298861, 42554033, 24844858 (no abstract), 39121531, 34807425, 26866239 (summary only), 41349292, 40043299 (abstract only).
- **Full-text fetch failed (HTTP 500):** 32341818 (PMC7183407) and 24844858 (PMC4199921).
- **Free full text not fetched:** 35921570 (PMC9353980) and 42554033 (PMC13439482). Say the word and I will fetch them.
- **Full-text read, but partly summarised:** 41076474 (see the S markers above).

All three papers were read three times each: two prompts plus one continuation read. Every URL is over 39,914 characters, so each first read cut off partway through the text, and the continuation read (`offset` 39914) returned the next verbatim section. Verbatim text now covers the tables and Discussion in all three papers, except the back matter and references. Quotes are kept under 125 characters because these sources are not pre-approved.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7727130/fullTextXML (87,941 chars; verbatim to about 79,800; the rest is references)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6625097/fullTextXML (123,032 chars; verbatim to about 79,800; about 43,000 chars unread, mainly the end of the Discussion, Conclusions and references)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8446450/fullTextXML (108,001 chars; verbatim through the full Discussion; the rest is references)

## A. PMC7727130 (Zhang et al., BMC Med Genomics 2020, LTBP4 in a Chinese infant)

**(i) Table 1.** The table has percentages only, with per-patient +/−/NA grids. Its last column header is "Ration" (sic). Counts appear only where the Discussion gives them.
- Pulmonary: Respiratory distress 89.47% (17/19); Pneumonia 63.64% (7/11); Laryngomalacia, tracheomalacia, bronchomalacia 29.41%; Diaphragmatic hernia or eventration 55.56%; Emphysema 94.12% (16/17).
- Gastrointestinal: Diverticula 27.78% (5/18); Intestinal dilation 38.89% (7/18); Rectal prolapse 17.65% (3/17).
- Genitourinary: Bladder diverticula 68.42% (13/19); Hydronephrosis 37.50% (6/16); Inguinal hernia 22.22% (4/18).
- Cardiovascular: Peripheral pulmonary artery stenosis 55.00% (11/20); Atrial septal defect or aneurysms 30.00%; Cardiac valve insufficiency 26.32%; Pulmonary or aortic valve stenosis 10.00%; Pulmonary hypertension 40.00%; Patent foramen ovale 25.00% (5/20).
- Muscle: Hypotonia 61.11% (11/18). It is listed after the cardiovascular rows with no heading of its own.
- Death: "Death or not" 60.00%. The Discussion gives it as "(60.00%, 12/20)".
- Skeletal: there is no skeletal section or row. Joint laxity 55.00% appears in the top block before Craniofacial.

**(ii) LTBP4 variants.** The 24 variants are not listed in the text. The Discussion says the variant types are "frame-shift (10/24), nonsense (8/24), missense (3/24) and splice variants (3/24)." Fig. 4 is an image and was not readable. The named variants are c.605_606delGT (p.Ser204fs*8) and c.1719delC (p.Arg574fs*199). The Background says "only twenty-four LTBP4 variations have been recorded in a total of 20 sufferers."

**(iii) Proband treatment and outcome (Discussion).**
- "In a subsequent follow-up, we found that the patient's respiratory distress was getting worse."
- "...which led to their decision of not pursuing treatment for their child."
- The text does not explicitly state the proband's final outcome.
- Family history: "Soon after that episode, the baby died and her etiology remains unknown" (a previous sibling, Case presentation).

**Conclusions.** "This is the first report of a Chinese infant with ARCL IC in China due to novel pathogenic variations of LTBP4." Discussion closing: "The identification of two novel mutations in the LTBP4 gene make this the first report of this disease in China."

## B. PMC6625097 (Ritelli et al., Mol Genet Genomic Med 2019, 18-month-old infant with ARCL1C)

**(i) Table 1 frequency column.** Table 1 has no separate frequency column. It has per-patient +/−/NA values for "Our Patient" plus P1–P18. The frequencies are in the Discussion as x/y counts:
- Cardiovascular: Peripheral pulmonary artery stenosis 11/17; Pulmonary hypertension 8/17; arterial septal defect 5/17; cardiac valve insufficiency 5/17; joint hypermobility (small joints) 10/17.
- Genitourinary: Bladder diverticula 10/16; Hydronephrosis 5/13.
- Gastrointestinal: Diverticula 5/15; Intestinal dilatation/tortuosity 5/14.
- Pulmonary: Diaphragmatic hernia or eventration 10/15; Emphysema 13/13 "except ours."
- Muscle: Muscular hypotonia 10/15.
- Craniofacial and skin: Cutis laxa 18/18; Depressed nasal bridge with anteverted nares 9/10; Narrow forehead 9/11; Hypertelorism 7/9; Periorbital swelling 6/9; Long philtrum 9/12.
- Other row labels with no count in the text: Tachypnea/respiratory distress; Pneumonia; Laryngomalacia, tracheomalacia, bronchomalacia; Umbilical hernia; Gastrointestinal reflux; Rectal prolapse; Pyloric stenosis; Inguinal hernia; Pulmonary or aortic valve stenosis; Patent foramen ovale; Joint laxity; Foot deformity.

**(ii) Table 2 (verbatim, cDNA; protein; exon; status)**
- P1: c.1450del; p.(Arg484Glyfs*290); exon 12; homozygous
- P2: c.3554del; p.(Gln1185Argfs*27); exon 28; homozygous
- P3: c.791del; p.(Pro264Argfs*37); exon 9; and c.2570_2571delGCinsAA; p.(Cys857*); exon 22; compound het
- P4: c.820T>G; p.(Cys274Gly); exon 9; homozygous
- P5: c.2570_2571delGCinsAA; p.(Cys857*); exon 22; and c.4127dup; p.(Arg1377Alafs*27); exon 33; compound het
- P6: c.1342C>T; p.(Arg448*); exon 11; and c.4115dup; p.(Tyr1373Ilefs*2); exon 31; compound het
- P7: c.2408C>A; p.(Ser803*); exon 19; homozygous
- P8: c.3661C>T; p.(Gln1221*); exon 28; and c.3886C>T; p.(Gln1296*); exon 29; compound het
- P9: c.780+2T>G; splicing; exon 6; homozygous
- P10: c.1263del; p.(Cys422Alafs*352); exon 11; homozygous
- P11: c.1851C>A; p.(Cys617*); exon 15; homozygous
- P12: c.4127dup; p.(Arg1377Alafs*27); exon 31; homozygous
- P13: c.4128C>T; p.(Arg1377*); exon 31; homozygous
- P14: c.3556T>C; p.(Cys1186Arg); exon 26; homozygous
- P15: c.883+1G>T; splicing; exon 7; and c.2161C>T; p.(Arg721*); exon 17; compound het
- P16: c.2377_2378insA; p.(Gly793Glufs*5); exon 18; and c.3856T>A; p.(Cys1286Ser); exon 29; compound het
- P17: c.2632G>T; p.(Gly878*); exon 20; and c.4113dup; p.(Ala1372Argfs*3); exon 31; compound het
- P18: c.341-1G>C; splicing; exon 5; homozygous

That gives 25 variant entries across 18 patients. The Discussion's "The majority (19/23) of the currently described pathogenic variants" uses 23, so the two counts do not match.

**(iii) Discussion sentences (verbatim).**
- GI and GU: "Diaphragmatic hernia or eventration was also common (10/15) as well as bladder (10/16)"; "gastrointestinal diverticula (5/15), intestinal dilatation/tortuosity (5/14), and hydronephrosis (5/13)."
- Introduction: "severe involvement of both systems in LTBP4" (GI and GU).
- Cardiovascular: "peripheral pulmonary artery stenosis (11/17) and pulmonary hypertension (8/17) are common features." The Introduction adds: "Cardiac involvement might be variable and includes peripheral pulmonary artery or supravalvular aortic stenoses."
- Follow-up: "multidisciplinary evaluations are planned including immunizations against respiratory infections"; "periodic assessment of pulmonary function and imaging of gastrointestinal and urinary tracts."
- Genotype-phenotype: "it is most likely due to clinical variability rather than to the specific type of pathogenic variant"; "the patient's variant should represent a null allele, as the majority of the mutations reported so far."
- Emphysema: "Severe pulmonary emphysema was present in all patients (13/13), except ours." The mortality figure is "a mortality rate of 72% (13/18)."

## C. PMC8446450 (Alanazi et al., Front Genet 2021, LTBP4 ARCL1C mutations)

**(i) Affinities as written in the text.** The text uses "nm" for all values, and the KD values are not in verbatim table form.

| Partner (method, construct) | Wild type | Mutant(s) |
|---|---|---|
| Fibrillin-1 PF3 (SPR, C-terminal) | CWT 15.81 nm | C1286S 12.23 nm (text: "equivalent"); C1186R 40.22 nm ("slightly weaker") |
| Tropoelastin (BLI, C-terminal) | CWT 57 nm | C1286S 151.1 nm; C1186R 154.1 nm ("weaker binding affinity") |
| Fibulin-4 (BLI, N-terminal) | NWT 1,294 nm | C274G 177.3 nm ("a 7-fold increase in binding affinity") |

Heparan sulphate (BLI, N-terminal, not requested) is internally inconsistent. The text gives NWT KD = 53.4 nm and mutant KD = 52.6 nm. The Figure 7 legend gives 52.6 nm for wild type and 53.4 nm for mutant.

**Conclusions.** The paper has no heading called "Conclusions." The Discussion closes with: "In summary, we have provided the solution structure of the N- and C-terminal regions of LTBP4." The abstract's concluding sentence reads "LTBP4 mutations contribute to ARCL1C by disrupting the structure and interactions of LTBP4."

**(ii) C1286S "milder" statements.**
- Introduction (not the Discussion): "the C1286S mutation resulted in mild to moderate pulmonary disease," contrasted with C1186R "severe ARCL1C."
- Introduction: "The p.C1286S mutation was reported in a 14-year-old female" with the same case described as heterozygous for p.G793Efs*5.
- Discussion: contains no sentence describing a C1286S patient as milder. The Discussion's C1286S statements concern structure and binding.
- Discussion, verbatim: "The C1286S mutation resulted in a slight increase in the β-sheet content" and "A cysteine to serine substitution is more conservative than a cysteine to arginine substitution."

## Agreement across reads

- **A:** Table 1 percentages and counts agree across all reads and with the verbatim text. Death (60.00%, 12/20) and the variant-type counts agree. One read wrongly said the paper has no Conclusions section; the abstract has one. The treatment quote is verified verbatim.
- **B:** The two earlier reads agree on the counts (10/15, 10/16, 11/17), the recurrent c.4127dup in P5 and P12, and 25 Table 2 entries. The Table 2 list from one read matches the verbatim table row for row. One read wrongly said the table had no header labels.
- **C:** All KD values agree across reads and with the verbatim text. One read wrongly said the paper describes no milder C1286S patient; the Introduction does. The two statements that read claimed to be from the Discussion (β-sheet, "more conservative") are verbatim.

I did not fetch any other pages.

# LTBP4-Related Cutis Laxa (ARCL1C; Urban-Rifkin-Davis syndrome): Research Report

**Scope.** This report covers MONDO:0013170 / OMIM 613177, the recessive disorder caused by biallelic germline variants in ***LTBP4*** (HGNC:6717, latent transforming growth factor beta binding protein 4, 19q13.2). It excludes the similarly numbered types caused by *FBLN5* (1A) and *EFEMP2* (1B).

**How sources were read**
- **[FT]**: open-access full text, read in whole or in large part.
- **[Abs]**: abstract only. This includes the two landmark human papers (PMID 19836010 and 22829427), whose full text could not be retrieved.
- **[Title]**: title or index record only.
- **[GR-abs]** and **[GR-search]**: GeneReviews NBK343782 could not be opened directly. I used its abstract record and search-engine excerpts of the page. Check [GR-search] items against the live chapter before curation.
- Quotes are short exact fragments relayed by a page-reading tool. Check them against the source before entering them as evidence.
- Published case reviews re-count the same patients, so their frequencies must not be added together.

---

## 1. Disease Information

**Overview.** LTBP4-related cutis laxa is a rare, multisystem elastic-fibre disorder. It combines cutis laxa with early childhood-onset emphysema, peripheral pulmonary artery stenosis, inguinal hernias and hollow-organ diverticula ([PMID:26866239](https://pubmed.ncbi.nlm.nih.gov/26866239/) [GR-abs]). The original 2009 paper described four unrelated patients: "We report recessive mutations in the gene for the latent transforming growth factor-beta binding protein 4 (LTBP4)" ([PMID:19836010](https://pubmed.ncbi.nlm.nih.gov/19836010/) [Abs]).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0013170 (cutis laxa with severe pulmonary, gastrointestinal and urinary anomalies) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0013170) |
| OMIM | 613177 (phenotype); 604710 (gene) | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/LTBP4) |
| Orphanet | ORPHA:221145 | OLS |
| MeSH / UMLS / DOID / GARD / MedGen | C567716 / C2750804 / 0070139 / 0017140 / 442566 | OLS |
| ICD-10 / ICD-11 | Q82.8 / LD28.2 | [Orphanet](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=221145) (search excerpt) |

- **Synonyms:** ARCL1C; autosomal recessive cutis laxa type 1C (or IC); Urban-Rifkin-Davis syndrome.
- **Mondo parents:** MONDO:0100237 (inherited cutis laxa) and MONDO:0006025 (autosomal recessive disease) ([Monarch](https://api.monarchinitiative.org/v3/api/entity/MONDO:0013170)).
- **Data type:** aggregated case reports, small family series and reviews. I found no registry or EHR-derived cohort.

---

## 2. Etiology

- **Cause:** homozygous or compound heterozygous germline *LTBP4* variants. No environmental or infectious cause was identified.
- **Risk factor:** two carrier parents. Parental consanguinity was recorded in 52.38% of reviewed cases ([PMID:33302946](https://pmc.ncbi.nlm.nih.gov/articles/PMC7727130/) [FT]).
- **Modifier genes:** none established in patients. Mouse data suggest candidates:
  - *Fbln4* hypomorphism worsens disease in *Ltbp4S*-null mice ([PMID:27585882](https://pubmed.ncbi.nlm.nih.gov/27585882/) [Abs]).
  - *Ltbp2* loss also worsens it ([PMID:28252045](https://pubmed.ncbi.nlm.nih.gov/28252045/) [Abs]).
  - Lowering *Tgfb2*, or losing *Fbln5*, improves lung septation ([PMID:24962333](https://pubmed.ncbi.nlm.nih.gov/24962333/) [Abs]).
- **Protective factors:** none demonstrated in humans.
- **Gene–environment interaction:** GeneReviews warns that smoking can rapidly worsen lung function and advises avoiding respiratory infection (PMID:26866239 [GR-abs]). This is expert guidance; I found no quantitative interaction study.

**Separate associations of the same gene.** Common *LTBP4* haplotypes modify Duchenne muscular dystrophy, MONDO:0010679 (Duchenne muscular dystrophy). IAAM homozygotes walk longer ([PMID:23440719](https://pubmed.ncbi.nlm.nih.gov/23440719/), [PMID:25476005](https://pubmed.ncbi.nlm.nih.gov/25476005/) [Abs]), although a Serbian study did not replicate the effect ([PMID:36011296](https://pubmed.ncbi.nlm.nih.gov/36011296/) [Abs]). This is not evidence about cutis laxa.

---

## 3. Phenotypes

### 3.1 Frequencies

Column A is Zhang 2020 (PMID:33302946 [FT]; counts given only where the paper states them). Column B is Ritelli 2019 ([PMID:31115174](https://pmc.ncbi.nlm.nih.gov/articles/PMC6625097/) [FT]; 18 patients, 14 families). Column C is the HPO annotation of the original four patients ([HPO/JAX](https://ontology.jax.org/api/network/annotation/OMIM:613177), from PMID:19836010).

| Feature | HPO term | A | B | C |
|---|---|---|---|---|
| Cutis laxa | HP:0000973 (Cutis laxa) | 21/21, from birth | 18/18, from birth | 4/4 |
| Emphysema | HP:0002097 (Emphysema) | 16/17 (94%) | 13/13, except the index case | 3/3 |
| Respiratory distress | HP:0002098 (Respiratory distress) | 17/19 (89%) | – | – |
| Pneumonia | HP:0006532 (Recurrent pneumonia) | 7/11 (64%), any pneumonia | – | 1/4 |
| Diaphragmatic hernia or eventration | HP:0000776 (Congenital diaphragmatic hernia); HP:0009110 (Diaphragmatic eventration) | 55.56% | 10/15 | – |
| Airway malacia (combined) | HP:0001601 (Laryngomalacia); HP:0002779 (Tracheomalacia); HP:0002780 (Bronchomalacia) | 29.41% | – | 1/4; 2/4; 1/4 |
| Bladder diverticula | HP:0000015 (Bladder diverticulum) | 13/19 (68%) | 10/16 | 3/3 (HP:0012619 (Multiple bladder diverticula)) |
| Hydronephrosis | HP:0000126 (Hydronephrosis) | 6/16 (38%) | 5/13 | 2/4 |
| GI diverticula | no exact HPO term found; HP:0002253 (Colonic diverticula) if colonic | 5/18 (28%) | 5/15 | – |
| Intestinal dilatation or tortuosity | – | 7/18 (39%) | 5/14 | – |
| Rectal prolapse | HP:0002035 (Rectal prolapse) | 3/17 (18%) | – | 1/4 |
| Pyloric stenosis | HP:0002021 (Pyloric stenosis) | – | – | 2/4 |
| Inguinal hernia | HP:0000023 (Inguinal hernia) | 4/18 (22%) | – | 2/4 |
| Peripheral pulmonary artery stenosis | HP:0004969 (Peripheral pulmonary artery stenosis) | 11/20 (55%) | 11/17 | 1/4 |
| Pulmonary hypertension | HP:0002092 (Pulmonary arterial hypertension) | 40% | 8/17 | – |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 30% (includes aneurysms) | 5/17 | – |
| Patent foramen ovale | HP:0001655 (Patent foramen ovale) | 5/20 (25%) | – | 2/3 |
| Hypotonia | HP:0001252 (Hypotonia) | 11/18 (61%) | 10/15 | 3/4 |
| Joint laxity | HP:0001382 (Joint hypermobility) | 55% | 10/17 (small joints) | 4/4 |
| Growth delay | HP:0001510 (Growth delay) | – | – | 4/4 |
| Hypertelorism | HP:0000316 (Hypertelorism) | 84.62% | 7/9 | 2/2 |
| Long philtrum | HP:0000343 (Long philtrum) | 80% | 9/12 | 3/3 |
| Depressed nasal bridge with anteverted nares | HP:0005280 (Depressed nasal bridge); HP:0000463 (Anteverted nares) | 81.82% | 9/10 | – |
| Narrow forehead | HP:0000341 (Narrow forehead) | 85.71% | 9/11 | – |
| Periorbital swelling | HP:0000629 (Periorbital fullness) | 60% | 6/9 | – |
| Micrognathia | HP:0000347 (Micrognathia) | 57.14% | – | 2/4 |

**Discrepancy.** A [GR-search] excerpt places GI diverticula in the "nearly all" category, whereas counted reviews give about 28–33%. I recommend the counted figures. GeneReviews also reports pyloric stenosis in 3/25 and diaphragmatic defects or hernias in 12/25 [GR-search].

**Lower-frequency features from the original four patients:** HP:0000239 (Large fontanelles) 2/3; HP:0011968 (Feeding difficulties) 3/4; HP:0002020 (Gastroesophageal reflux) 1/4; HP:0001537 (Umbilical hernia) 2/4; HP:0100750 (Atelectasis) 2/4; HP:0001667 (Right ventricular hypertrophy) 1/4; HP:0000938 (Osteopenia) 1/4.

### 3.2 Characteristics by system

- **Skin:** a clinical sign, congenital and often generalised. It typically affects the face, neck, axillae, trunk and limbs.
- **Lung:** onset ranges from neonatal distress to childhood, and it is severe and usually progressive. In one girl, lower-lobe emphysema was seen at 10 months and had enlarged by 17 months ([PMID:35972031](https://pmc.ncbi.nlm.nih.gov/articles/PMC9805176/) [FT]). Severity varies:
  - The index patient of Ritelli 2019 had no emphysema at 18 months.
  - A 5-year-old boy had only mild restriction on lung function testing ([PMID:35921570](https://pubmed.ncbi.nlm.nih.gov/35921570/) [Abs]).
- **Gut and urinary tract:** "Gastrointestinal and genitourinary tract involvement seems to be more severe in patients with LTBP4 mutations" than in *FBLN5* disease ([PMID:22829427](https://pubmed.ncbi.nlm.nih.gov/22829427/) [Abs]).
- **Heart:** often mild, but not always. One Iranian boy died at 7 months from heart problems ([PMID:35445908](https://pubmed.ncbi.nlm.nih.gov/35445908/) [Abs]).
- **Eye:** a 13-patient genetically mixed cohort included two *LTBP4* cases. Reduced corrected acuity occurred only in the *ATP6V0A2* group ([PMID:40043299](https://pubmed.ncbi.nlm.nih.gov/40043299/) [Abs]).
- **Newly described sign:** sublingual outgrowths in two infants with a lethal neonatal form ([PMID:42298861](https://pubmed.ncbi.nlm.nih.gov/42298861/); details from a search excerpt).

**Quality of life.** I found no EQ-5D, SF-36 or other formal study in this disease. Oxygen need, recurrent infection, feeding difficulty, impaired bladder emptying and delayed motor development are plausible contributors (inference).

---

## 4. Genetic and Molecular Information

### 4.1 Gene and protein

- *LTBP4*: HGNC:6717; NCBI Gene 8425; ENSG00000090006; UniProt Q8N2S1 ([HGNC](https://rest.genenames.org/fetch/symbol/LTBP4)).
- **Isoforms:** long (LTBP-4L) and short (LTBP-4S), transcribed from two independent promoters. Heart and skeletal muscle express both, liver mostly L, and lung and small intestine mostly S ([PMID:20175115](https://pubmed.ncbi.nlm.nih.gov/20175115/) [Abs]).
- **Domains:** calcium-binding EGF-like repeats interspersed with 8-cysteine (TB and hybrid) domains. Among latent TGF-β isoforms it binds only TGFβ1 ([PMID:34071145](https://pmc.ncbi.nlm.nih.gov/articles/PMC8224675/) [FT]). A splice form lacking the third 8-Cys repeat does not bind TGF-β ([PMID:11683420](https://pubmed.ncbi.nlm.nih.gov/11683420/) [Abs]).

### 4.2 Reported pathogenic variants

First block as tabulated in PMID:31115174 [FT]. Exon numbers for some variants differ between rows in the source, so they are omitted here.

| Variant(s) | Zygosity | Class |
|---|---|---|
| c.1450del, p.(Arg484Glyfs\*290) | hom | frameshift |
| c.3554del, p.(Gln1185Argfs\*27) | hom | frameshift |
| c.791del, p.(Pro264Argfs\*37) + c.2570_2571delGCinsAA, p.(Cys857\*) | comp het | truncating |
| c.820T>G, p.(Cys274Gly) | hom | missense |
| c.2570_2571delGCinsAA, p.(Cys857\*) + c.4127dup, p.(Arg1377Alafs\*27) | comp het | truncating |
| c.1342C>T, p.(Arg448\*) + c.4115dup, p.(Tyr1373Ilefs\*2) | comp het | truncating |
| c.2408C>A, p.(Ser803\*) | hom | nonsense |
| c.3661C>T, p.(Gln1221\*) + c.3886C>T, p.(Gln1296\*) | comp het | nonsense |
| c.780+2T>G | hom | splice |
| c.1263del, p.(Cys422Alafs\*352) | hom | frameshift |
| c.1851C>A, p.(Cys617\*) | hom | nonsense |
| c.4127dup, p.(Arg1377Alafs\*27) | hom | frameshift |
| c.4128C>T, p.(Arg1377\*) | hom | nonsense |
| c.3556T>C, p.(Cys1186Arg) | hom | missense |
| c.883+1G>T + c.2161C>T, p.(Arg721\*) | comp het | splice + nonsense |
| c.2377_2378insA, p.(Gly793Glufs\*5) + c.3856T>A, p.(Cys1286Ser) | comp het | frameshift + missense |
| c.2632G>T, p.(Gly878\*) + c.4113dup, p.(Ala1372Argfs\*3) | comp het | truncating |
| c.341-1G>C | hom | splice |
| **Other or later reports** | | |
| c.605_606delGT, p.(Ser204fs\*8) + c.1719delC, p.(Arg574fs\*199) (PMID:33302946) | comp het | frameshift |
| c.533-1G>A (PMID:35445908) | hom | splice |
| c.3774_3782del, p.(Asp1259_Asp1261del) (PMID:35972031) | hom | in-frame deletion; ACMG likely pathogenic; absent from gnomAD |
| c.3740A>G and c.2T>G, two families (PMID:35921570) | not stated in the retrieved abstract summary | substitutions; second affects the initiation codon |
| 19-bp deletion ([PMID:32341818](https://pubmed.ncbi.nlm.nih.gov/32341818/) [Abs]) | hom | truncates LTBP-4S |
| c.7_13dup, p.(Val5Glyfs\*98), NM_001042545.2 ([PMID:40709863](https://pmc.ncbi.nlm.nih.gov/articles/PMC12622950/) [FT]) | hom | frameshift |
| c.2052T>A, p.(Cys684\*) (PMID:42298861, search excerpt) | hom | nonsense |

- **Transcript caution:** papers use different references (NM_003573.2 and NM_001042545.2). Re-map variants before merging them.
- **Class distribution** (Zhang review): frameshift 10/24, nonsense 8/24, missense 3/24, splice 3/24.
- **ClinVar:** a pathogenic-significance query for *LTBP4* returned 62 records. Of the records read, most were frameshift or nonsense, but some were large copy-number variants spanning the gene ([ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/?term=LTBP4%5Bgene%5D)).
- **ClinGen:** no published curation. GenCC shows four Strong and one Supportive entries; pLI is 0 and LOEUF 0.73 ([ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:6717)). Tolerance of heterozygous loss fits recessive inheritance (inference).
- **Origin:** germline.

### 4.3 Functional consequences

- **Mainly loss of function.** "most premature termination mutations in LTBP4 result in severely reduced mRNA and protein levels" (PMID:22829427 [Abs]).
- **Exception.** c.4127dupC "escaped nonsense-mediated decay". Its protein colocalised less with fibronectin and gave abnormal microfibrils, yet TGF-β activity was normal. The authors concluded that variants act "through both loss of function and gain of function mechanisms" (same paper).
- **Missense, in vitro** ([PMID:34539739](https://pmc.ncbi.nlm.nih.gov/articles/PMC8446450/) [FT]):

| Partner | Wild type K<sub>D</sub> | Mutant K<sub>D</sub> |
|---|---|---|
| Tropoelastin | 57 nM | C1286S 151.1 nM; C1186R 154.1 nM (weaker) |
| Fibrillin-1 | 15.81 nM | C1186R 40.22 nM (slightly weaker); C1286S 12.23 nM (equivalent) |
| Fibulin-4 | 1,294 nM | C274G 177.3 nM (about 7-fold stronger) |

- **Genotype–phenotype:** no clinically relevant correlation is established [GR-search]. One 14-year-old carrying C1286S with a truncating allele had mild to moderate lung disease, whereas homozygous C1186R was severe (PMID:34539739).

### 4.4 Epigenetic and chromosomal findings

- No epigenetic mechanism is known for ARCL1C.
- Constitutional *LTBP4* CpG-island methylation was seen in one early-onset colorectal cancer patient ([PMID:41194282](https://pubmed.ncbi.nlm.nih.gov/41194282/) [Abs]). This is hypothesis-generating and concerns a different disease.
- I found no recurrent chromosomal abnormality causing ARCL1C.

---

## 5. Environmental Information

- **Toxins or occupational exposures:** no causal role found.
- **Lifestyle:** smoking and tanning are advised against (PMID:26866239 [GR-abs]).
- **Infection:** not causal, but pneumonia is common (7/11) and respiratory infection is an avoidable aggravator.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

1. **Biallelic *LTBP4* variants** lead to reduced or abnormal LTBP4. Most truncating alleles reduce mRNA and protein. *Demonstrated in patient fibroblasts* (PMID:22829427; PMID:19836010).
2. **LTBP4 deficiency** results in failure to place elastogenic partners on microfibrils. Two axes are affected:
   - **2a. LTBP-4L–fibulin-4 axis:** LTBP-4L is needed for fibulin-4 to enter the matrix. *Demonstrated in mice* ([PMID:25713297](https://pmc.ncbi.nlm.nih.gov/articles/PMC4381339/)).
   - **2b. LTBP-4S–fibulin-5 axis:** without LTBP-4, "fibulin-5 and tropoelastin deposition was discontinuous and punctate in vitro and in vivo." *Demonstrated* ([PMID:23382201](https://pubmed.ncbi.nlm.nih.gov/23382201/) [Abs]).
3. **Failed deposition** leads to fragmented, patchy elastic fibres. In mice this is not caused by reduced elastin amount or altered cross-linking (PMID:25713297).
4. **The mechanism then branches:**
   - **Branch A, structural (principal):** defective elastic fibres lead to loss of recoil and tensile support in skin, alveoli, airways, hollow organs, diaphragm and vessels. *Fibre defect shown in human tissues; organ-level mechanics largely inferred.*
   - **Branch B, TGF-β dysregulation:** LTBP4 loss leads to raised extracellular TGF-β activity, then to receptor endocytosis and lysosomal degradation, and so to reduced downstream signalling. *Demonstrated in patient fibroblasts* ([PMID:25882708](https://pubmed.ncbi.nlm.nih.gov/25882708/) [Abs]).
5. **In lung,** branches A and B converge and result in failed alveolar septation. Reduced angiogenesis and profibrotic TGF-β activity are proposed contributors. *Mouse evidence* ([PMID:28684544](https://pubmed.ncbi.nlm.nih.gov/28684544/) [Abs]).
6. **Failed septation and airway collapse** lead to emphysema, atelectasis and respiratory failure, the main cause of death.
7. **In parallel:** skin fibre loss leads to cutis laxa; weak visceral walls lead to diverticula, dilatation and hydronephrosis; weak connective tissue leads to hernias; and pulmonary arterial disease leads to right-heart load. *Mostly inferred from tissue pathology.*

### 6.2 Is TGF-β signalling up or down?

The evidence depends on context, and an entry that says simply "increased TGF-β signalling" would mislead.

| System | Finding | Source |
|---|---|---|
| Patient fibroblasts | "increased transforming growth factor-beta (TGF-beta) activity" | PMID:19836010 |
| Patient fibroblasts | Raised extracellular activity but lower pSMAD2 and pERK. TGFBR1/2 "were reduced at the protein but not at the ribonucleic acid level" | PMID:25882708 |
| *Ltbp4S*-null lung fibroblasts | Less active TGF-β; increased BMP-4 signalling | [PMID:15466481](https://pubmed.ncbi.nlm.nih.gov/15466481/) |
| *Ltbp4S*-null developing lung | Excess signalling; septation defect "was reversed by lowering TGF-beta2 levels" | [PMID:19016471](https://pubmed.ncbi.nlm.nih.gov/19016471/) |

Two findings suggest that the elastic-fibre defect is separable from TGF-β:
- Lowering TGF-β2 fixed septation but not elastogenesis (PMID:19016471; PMID:24962333).
- LTBP-4's elastogenic property "is independent of bound TGF-β" (PMID:23382201).

### 6.3 Molecular detail

- **Chaperoning:** fibulin-4 multimers convert compact LTBP-4L to an extended form. "These data define fibulin-4 as a molecular extracellular chaperone for LTBP-4L" ([PMID:31548410](https://pubmed.ncbi.nlm.nih.gov/31548410/) [Abs]).
- **2025, glycosylation:** fibulin-5 similarly extends LTBP-4S. Loss of fibulin-5 N-glycans cut binding about 10-fold ([PMID:40608550](https://pubmed.ncbi.nlm.nih.gov/40608550/) [Abs]).
- **2025, cell receptors:** syndecan-3 was identified as a receptor for LTBP4, and syndecan-2 and -3 for fibulin-4. Knockdown reduced elastic fibre formation ([PMID:40168061](https://pubmed.ncbi.nlm.nih.gov/40168061/) [Abs]).
- **2024, oxidative and senescence changes:** *LTBP4* knockdown in human lung fibroblasts reduced contractility and elastin and raised p16 and TNF-α. N-acetylcysteine or recombinant LTBP4 restored contractility ([PMID:39121531](https://pubmed.ncbi.nlm.nih.gov/39121531/) [Abs]). This models age-related emphysema, not ARCL1C.
- **Alveolar maintenance:** in *Ltbp4S*-null mice, LTBP4 supports Pdgfrβ signalling through the Nrf2/Keap1 pathway, and *Sesn2* inactivation partly rescues emphysema ([PMID:27645114](https://pubmed.ncbi.nlm.nih.gov/27645114/) [Abs]).
- **Immune involvement:** no primary immune defect is established. Rare *LTBP4* variants were associated with a severe paediatric sepsis phenotype ([PMID:41076474](https://pubmed.ncbi.nlm.nih.gov/41076474/)), based on only eight carriers and separate from ARCL1C.
- **Not found:** patient-tissue transcriptomic, proteomic, metabolomic, lipidomic, single-cell or spatial datasets, or a CRISPR screen, specific to ARCL1C.

### 6.4 Suggested terms

- **GO processes:** GO:0048251 (elastic fiber assembly); GO:0007179 (transforming growth factor beta receptor signaling pathway); GO:0048286 (lung alveolus development); GO:0031623 (receptor internalization); GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay).
- **GO function:** GO:0050431 (transforming growth factor beta binding).
- **Cells:** CL:0002620 (skin fibroblast); CL:0002553 (fibroblast of lung); CL:0000359 (vascular associated smooth muscle cell); CL:0000322 (pulmonary alveolar epithelial cell).
- **Interacting genes:** *FBLN5* HGNC:3602; *EFEMP2* HGNC:3219; *TGFBR1* HGNC:11772; *TGFBR2* HGNC:11773; *TGFB1* HGNC:11766; *TGFB2* HGNC:11768; *FBN1* HGNC:3603; *ELN* HGNC:3327.

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organs | UBERON:0002048 (lung); UBERON:0002097 (skin of body); UBERON:0001555 (digestive tract); UBERON:0001255 (urinary bladder) |
| Airway and chest | UBERON:0003126 (trachea); UBERON:0002185 (bronchus); UBERON:0001103 (diaphragm); UBERON:0002299 (alveolus of lung) |
| Vascular | UBERON:0002012 (pulmonary artery); UBERON:0000947 (aorta), usually minor in patients |
| Secondary | UBERON:0002113 (kidney), through hydronephrosis; right ventricle, through pulmonary vascular disease |
| Tissue | UBERON:0002521 (elastic tissue); UBERON:0002067 (dermis) |
| Subcellular | GO:0031012 (extracellular matrix); GO:0071953 (elastic fiber); GO:0001527 (microfibril) |

**Laterality:** skin disease is generalised. Emphysema can be bilateral, for example in both lower lobes (PMID:35972031). I found no consistent sidedness.

---

## 8. Temporal Development

- **Onset:** congenital. Cutis laxa and dysmorphism were present from birth in all reviewed patients, and diaphragmatic hernia has been seen prenatally (PMID:35445908).
- **Course:** chronic and lifelong. Lung disease is usually progressive at a variable rate. No formal staging exists.
- **Critical period:** infancy. Median age at death was 6 months (PMID:31115174). In mice, elastin defects are visible by embryonic day 14.5 (PMID:19016471), so part of the damage probably precedes birth (inference).
- **Remission:** none reported.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Case counts:** GeneReviews cites 25 individuals from 20 families [GR-search]. Reports from 2025–2026 add more cases, so this is now an undercount.
- **Prevalence:** Orphanet lists <1/1,000,000 (search excerpt). Incidence and carrier frequency were not found. For context, "More than 450 affected families worldwide have been reported" for all cutis laxa ([MedlinePlus](https://medlineplus.gov/genetics/condition/cutis-laxa/), 2021).
- **Penetrance:** no non-penetrant biallelic individual was found, but ascertainment bias is likely. Formal estimates are lacking.
- **Expressivity:** variable, including the presence and severity of emphysema.
- **Anticipation and germline mosaicism:** no reports found; anticipation is not expected for this type of variant.
- **Founder effects:** none established. c.4127dup and c.2570_2571delGCinsAA recur in the published table.
- **Geography:** reported families include Chinese, Indian, Iranian, Algerian-origin, Venezuelan and Turkish-centre cases. No enriched population is established.
- **Sex:** no reliable ratio. All five survivors in the 2019 review were female, aged 1.5–23 years. The numbers are too small to infer protection.

---

## 10. Diagnostics

**Diagnostic definition.** The diagnosis is established in a proband with cutis laxa and biallelic pathogenic *LTBP4* variants (PMID:26866239 [GR-abs]). No scored clinical criteria or published practice guideline were found.

**Tests**
- **Imaging:** chest radiograph and CT for emphysema, atelectasis and diaphragmatic defects, NCIT:C17204 (Computed Tomography); renal and bladder ultrasound, NCIT:C64384 (Ultrasound); GI imaging; echocardiography for pulmonary artery stenosis and hypertension.
- **Function:** NCIT:C38081 (Pulmonary Function Test) and oxygen saturation. Obstructive, restrictive and mixed patterns are reported (PMID:35921570).
- **Biopsy:** NCIT:C51692 (Skin Biopsy). One case showed reduced, fragmented dermal elastic fibres on Verhoeff–van Gieson stain (PMID:40709863). This supports cutis laxa but does not identify the gene (inference).
- **Biomarkers:** no validated blood or urine marker found. In knockout mice the desmosine/isodesmosine ratio was unchanged, so cross-link assays may be uninformative (inference).

**Genetic testing**
- **First line:** a cutis laxa or connective-tissue panel, or exome sequencing, NCIT:C101295 (Whole Exome Sequencing). Exome sequencing found the cause in several recent families (PMID:33302946, 35445908, 32341818).
- **Single-gene testing:** suited to known familial variants.
- **Whole-genome sequencing:** a reasonable next step for missed intronic or structural variants. I found no yield data for this disease.
- **RNA analysis:** useful for splice or in-frame variants (used in PMID:35972031).
- **Microarray, karyotype, FISH, mitochondrial and repeat-expansion tests:** not first-line for a typical presentation (inference).

**Differential diagnosis** ([GR-search], plus the sources cited)

| Condition | Gene | Distinguishing point |
|---|---|---|
| MONDO:0009052 (cutis laxa, autosomal recessive, type 1A) | *FBLN5* | Hard to separate clinically. Supravalvular aortic stenosis favours *FBLN5*; more frequent bladder/GI diverticula and rectal prolapse favour *LTBP4* |
| MONDO:0013754 (cutis laxa, autosomal recessive, type 1B) | *EFEMP2* | Arterial tortuosity and aneurysms dominate |
| MONDO:0030337 (cutis laxa, autosomal recessive, type 2E) | *LTBP1* | Craniosynostosis, short stature, brachydactyly, syndactyly ([PMID:33991472](https://pubmed.ncbi.nlm.nih.gov/33991472/)) |
| MONDO:0018163 (autosomal recessive cutis laxa type 2A) | *ATP6V0A2* | Corneal abnormalities in all four patients of one series (PMID:40043299) |
| Autosomal dominant cutis laxa, MONDO:0019571 (autosomal dominant cutis laxa) | *ELN* in 5 patients of the ocular series | Dominant inheritance |
| MONDO:0008818 (arterial tortuosity syndrome) | not retrieved | Prominent arterial tortuosity |

**Screening.** I found no newborn screening programme. Cascade carrier testing is possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Mortality:** 13/18 (72%), mean age at death 2.4 years, median 6 months (PMID:31115174). A second overlapping review gives 12/20 (60%) (PMID:33302946).
- **GeneReviews:** average survival 2.4 years, range 1 month to 13 years, with four females alive at 7–23 years at the time of reporting [GR-search].
- **Cause of death:** emphysema in 10/12 with a known cause; brain abscess and gastric perforation once each (PMID:31115174). In the first series, "Three of the four patients died of respiratory failure" (PMID:19836010).
- **Recent lethal cases:** two infants with c.2052T>A died two days after discharge, following withdrawal of treatment (PMID:42298861, search excerpt).
- **Bias warning:** severe and fatal cases are more likely to be published. Milder survivors are increasingly described, including an adolescent with lobar overinflation in 2026 ([PMID:42554033](https://pubmed.ncbi.nlm.nih.gov/42554033/) [Title]).
- **Complications:** HP:0002878 (Respiratory failure); HP:0002107 (Pneumothorax), which killed one infant (PMID:35921570); HP:6000383 (Gastric perforation); pulmonary hypertension.
- **Prognostic factors:** early, severe emphysema is the clearest adverse feature. No validated biomarker, prediction model, 5- or 10-year survival estimate, or quality-of-life score was found.

---

## 12. Treatment

No disease-modifying treatment was found. Care is mainly symptomatic, and experience is very limited (PMID:26866239; [GR-search]).

| Problem | Approach | NCIT term |
|---|---|---|
| Emphysema | Inhaled corticosteroid, atropine, selective β2-agonist | NCIT:C319 (Bronchodilator) |
| Hypoxaemia | Oxygen as needed | NCIT:C94624 (Oxygen Therapy) |
| Pneumonia | Antibiotics | NCIT:C15620 (Antibiotic Therapy) |
| Inguinal or diaphragmatic hernia | Surgical repair | NCIT:C168249 (Herniorrhaphy) |
| Pulmonary artery stenosis | Catheter-based treatment if clinically relevant | NCIT:C93007 (Balloon Angioplasty) if balloon dilatation is used |
| Pulmonary hypertension | Drug therapy such as sildenafil, CHEBI:9139 (sildenafil) | NCIT:C61940 (Sildenafil) |
| Bladder diverticula | Teach complete emptying | – |
| Hypotonia, joint laxity | Physiotherapy | NCIT:C15302 (Physical Therapy) |
| Overall | Multidisciplinary support | NCIT:C15747 (Supportive Care) |

**Main cautions**
- **Avoid positive-pressure ventilation unless life-saving** (PMID:26866239). This bears on every anaesthetic decision.
- **Cosmetic surgery:** one 2025 report advises against it because of ventilation-related lung risk, and notes that skin laxity often relapses (PMID:40709863). Relevant term: NCIT:C18192 (Plastic Surgery).
- Also avoid smoke exposure, respiratory infections, contact sports, isometric exercise and activities risking abdominal trauma (PMID:26866239).

**Experimental approaches**
- **TGFBR1 kinase inhibition** normalised receptor levels in patient cells and in an *Ltbp4*-deficient mouse model (PMID:25882708). No human data were found. Because reported signalling is context-dependent (section 6.2), TGF-β blockade should not be assumed safe.
- **Recombinant LTBP-4** increased elastin deposition in cell culture (PMID:23382201).
- **Gene, cell and RNA therapies:** no ARCL1C programme found.
- **Clinical trials:** the first 50 [ClinicalTrials.gov](https://clinicaltrials.gov/search?cond=cutis%20laxa) results contained no *LTBP4* therapy trial. One aortopathy study, [NCT03440697](https://clinicaltrials.gov/study/NCT03440697), lists autosomal recessive cutis laxa among its conditions. Most others were cosmetic skin-laxity studies. Further result pages were not checked.
- **Response rates, pharmacogenomics and genotype-guided therapy:** no data found.

---

## 13. Prevention

- **Primary:** reproductive options for at-risk couples. With two carrier parents, each sibling has a 25% chance of being affected, 50% of being a carrier and 25% of being neither. Prenatal and preimplantation testing are possible once variants are known (PMID:26866239). Relevant term: NCIT:C15240 (Genetic Counseling).
  - Preimplantation testing succeeded in a family with recessive cutis laxa due to *PYCR1*, not *LTBP4* ([PMID:40587079](https://pubmed.ncbi.nlm.nih.gov/40587079/) [Abs]). This shows feasibility by analogy only.
- **Secondary:** early molecular diagnosis and testing of siblings.
- **Tertiary:** routine respiratory vaccination, NCIT:C15346 (Vaccination), with palivizumab considered in RSV season, NCIT:C2625 (Palivizumab) [GR-search].
- **Surveillance:** yearly lung function and oxygenation, with repeat GI, urinary and cardiovascular imaging (PMID:26866239). Yearly vitamin D is suggested where sun is avoided [GR-search].
- **Public-health or environmental programmes:** not applicable beyond smoke avoidance.

---

## 14. Other Species / Natural Disease

- **Natural disease:** [OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=LTBP4) lists no *LTBP4* record, so no breed association can be given.
- **Ortholog:** mouse *Ltbp4*, NCBI Gene 108075, MGI:1321395, in NCBITaxon:10090 (Mus musculus).
- **Dogs:** LTBP4 is studied as a tumour marker in canine mammary tumours ([PMID:20375427](https://pubmed.ncbi.nlm.nih.gov/20375427/) [Title]). This is unrelated to cutis laxa.
- **Conservation:** the role in elastogenesis and alveolar development is shared by human and mouse.
- **Transmission:** not applicable.

---

## 15. Model Organisms

| Model | Recapitulates | Differs from human disease | Source |
|---|---|---|---|
| ***Ltbp4*<sup>-/-</sup>** (both isoforms lost) | Severe emphysema, thin dermis, patchy elastin, hypoxaemia, right ventricular thickening; most die at P8–P14. "Ltbp4−/− mice nearly replicate the features of ARCL1C syndrome" | Aortic wall doubled in thickness; very early death limits later study | PMID:25713297 [FT] |
| ***Ltbp4S*<sup>-/-</sup>** (short form lost) | Emphysema, elastic fibre defects | Survives to adulthood; develops cardiomyopathy and colorectal cancer, not established features in patients | [PMID:12208849](https://pubmed.ncbi.nlm.nih.gov/12208849/) [Abs]; PMID:25713297 |
| ***Ltbp4S*<sup>-/-</sup>;*Fibulin-4*<sup>R/R</sup>** | Septation defect, very short lifespan | Aortic aneurysm and tortuosity, resembling *EFEMP2* disease more | PMID:27585882 [Abs] |
| ***Ltbp2*/*Ltbp4S* double null** | Lethal emphysema, worse than *Ltbp4S* alone | Two genes lost | PMID:28252045 [Abs] |
| ***Ltbp4S*<sup>-/-</sup>;*Fbln5*<sup>-/-</sup>** | Improved septation; no large elastin aggregates | Interaction model, not a disease model | PMID:24962333 [Abs] |
| **Patient dermal fibroblasts** | Receptor loss, TGF-β changes, microfibril defects | No organ-level mechanics | PMID:25882708; PMID:22829427 [Abs] |

- **Best choice:** *Ltbp4*<sup>-/-</sup> for ARCL1C; *Ltbp4S*<sup>-/-</sup> for adult lung and isoform questions.
- **Resources:** [MGI](https://www.informatics.jax.org/marker/MGI:1321395) lists 115 alleles, mostly gene traps. The disease model is homozygous *Ltbp4*<sup>Gt(E301B04)Wrst</sup> (MGI:4352296).
- **Gaps:** I found no zebrafish *ltbp4*, iPSC or lung-organoid model of ARCL1C. Mouse reports do not establish the bladder or GI diverticula typical of patients.

---

## Evidence Gaps and Curation Notes

1. **Frequencies** rest on about 20 overlapping, severity-biased cases. Use one review per annotation.
2. **Variant totals disagree within sources.** Zhang cites both 19 families and 20–21 patients. Ritelli's discussion uses 23 variants, while its table has 25 entries.
3. **TGF-β direction** should be recorded with its context: raised extracellular activity, reduced receptor protein, and reduced downstream signalling in patient fibroblasts.
4. **Mouse cardiomyopathy and colorectal cancer** should not be entered as human ARCL1C features.
5. **Not retrieved:** per-patient data from the 2009 and 2013 series, and case details from [PMID:40189904](https://pubmed.ncbi.nlm.nih.gov/40189904/) (2025, compound heterozygous frameshift and nonsense variants) and PMID:42554033 (2026). These are the highest-value papers to obtain next.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 96 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 10 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 86 |
| On topic | 48 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:40587079` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1242/dmm.026005` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1101/gad.229102` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/jcp.21643` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1002/jcp.22082` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.matbio.2016.06.003` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1016/j.ajhg.2021.04.016` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1074/jbc.273.29.18459` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1186/s13148-025-01924-x` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/srep43714` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 109 |
| Resolved | 96 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 74 |
| Terms named correctly | 74 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:221145` (1 mention), reported as "Orphanet"
- `OMIM:613177` (2 mentions)
- `MGI:1321395` (3 mentions)
- `MGI:4352296` (1 mention)

96 of 109 terms resolved to a current term; the rest could not be looked up either way.