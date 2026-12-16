---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-16T18:04:27.873012'
end_time: '2026-12-16T18:10:49.013855'
duration_seconds: 381.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SLC19A1-Related Folate Transport Deficiency
  mondo_id: MONDO:0957955
  category: Mendelian
  causal_genes: SLC19A1
  omim_id: OMIM:620603
  synonyms: IMD114; SLC19A1-FTD; reduced folate carrier deficiency; megaloblastic
    anemia-immunodeficiency due to folate transporter 1 deficiency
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
  web_search_requests: 16
  num_turns: 38
  total_cost_usd: 1.8436663150000006
  session_id: 23fe3080-2b9a-4ca0-b435-145d8d1a37ae
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 151
  retrieval_calls: 148
  assistant_text_blocks: 20
citation_count: 35
reference_validation:
  total_references: 43
  verified: 40
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.07
  quotes_checked: 5
  quotes_valid: 4
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:36517554
  relevance_assessed: 40
  on_topic: 22
  unresolved_references:
  - DOI:10.21203/rs.3.rs-5383891/v1
  - DOI:10.1038/s41435-022-00191-7
  - DOI:10.1038/s41586-019-1553-0
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 93
  verified: 83
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 79
  labels_matching: 69
  labels_variant: 10
  not_configured: 9
  not_configured_terms:
  - OMIM:620603
  - DOID:0061080
  - MEDGEN:1848890
  - EXT_ID:36745868
  - EXT_ID:32276275
  - EXT_ID:11266438
  - EXT_ID:31511694
  - OMIM:601775
  - MGI:2679677
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SLC19A1-Related Folate Transport Deficiency
- **MONDO ID:** MONDO:0957955 (if available)
- **Causal gene(s):** SLC19A1
- **OMIM:** OMIM:620603
- **Synonyms:** IMD114; SLC19A1-FTD; reduced folate carrier deficiency; megaloblastic anemia-immunodeficiency due to folate transporter 1 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SLC19A1-Related Folate Transport Deficiency** covering all of the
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

Found a GeneReviews chapter on this disease (NBK617054). Next I'm fetching it and the primary papers so I can extract details and PMIDs.

Three fetchers are running (patient papers, mouse models, cGAMP/structure). Meanwhile I'm looking up ontology IDs.

I'll run the OLS4 searches in parallel batches, starting with the HP terms.

The first HP batch is back. Three terms returned nothing with exact=true, so I'll retry those without it, along with the remaining HP terms.

Gathered core citations (Svaton 2020, Shiraishi 2023, Gök 2023, and the Rfc1-null mouse literature). Waiting for the background fetchers to return verbatim abstracts and ontology IDs.

HP is complete except one term I'll retry. Next I'll run the T cell retry alongside the MONDO, GO, and CL searches.

I could not give you the full abstracts verbatim. Both pages are from a non-preapproved source, so I am limited to quotes of 125 characters or fewer. I also could not read either search result set completely.

**Coverage**
- Query 1 (title search, `hitCount` 32): I read the first ~39.7k of 171k characters verbatim. The rest is a model-extracted summary, and the last ~31k characters were not read at all.
- Query 2 (embryonic lethality / null mice, `hitCount` 194): I read the first ~39.8k of 194k characters verbatim. The rest is a model-extracted summary, and the last ~54.6k characters were not read at all. Only about 25 of 194 hits were seen.

**Qualifying papers (mouse or zebrafish model with RFC/Slc19a1 disruption)**

1. **PMID 18383508**. First author Gelineau-van Waes J. *Birth Defects Research Part A* (Clin Mol Teratol), 2008. Title: "Embryonic development in the reduced folate carrier knockout mouse is modulated by maternal folate supplementation." Read verbatim from the search record. Short quote from the abstract: "Without maternal folate supplementation, RFC1 nullizygous embryos die shortly postimplantation." Full abstract: https://doi.org/10.1002/bdra.20453
2. **PMID 11266438**. First author Zhao R. *Journal of Biological Chemistry*, 2001. Title: "Rescue of embryonic lethality in reduced folate carrier-deficient mice by maternal folic acid supplementation reveals early neonatal failure of hematopoietic organs." This came only from the summary, not the verbatim text, so please verify it against PubMed.
3. **PMID 18400109**. First author Gelineau-van Waes J. *BMC Genomics*, 2008. Title: "Microarray analysis of E9.5 reduced folate carrier (RFC1; Slc19a1) knockout embryos reveals altered expression of genes in the cubilin-megalin multiligand endocytic receptor complex." Summary-only; verify.
4. **PMID 40595562**. First author Nobilleau F. *Nature Communications*, 2025. Title: "RFC1 regulates the expansion of neural progenitors in the developing zebrafish cerebellum." Verbatim metadata; zebrafish loss-of-function model.
5. **PMID 17983788**. First author Patterson D. *Molecular Genetics and Metabolism*, 2008. Title: "A humanized mouse model for the reduced folate carrier." Verbatim metadata. The endogenous mouse gene is inactivated and a human RFC gene is introduced.

**Borderline (transient siRNA knockdown in adult mice, not a germline model)**

6. **PMID 37328777**. First author Gurler G. *Fluids and Barriers of the CNS*, 2023. Title: "Reduced folate carrier 1 is present in retinal microvessels and crucial for the inner blood retinal barrier integrity." Verbatim metadata.
7. **No PMID (preprint)**. First author Gurler G. Research Square, 2024 (https://doi.org/10.21203/rs.3.rs-5383891/v1), and bioRxiv, 2024 (https://doi.org/10.1101/2024.10.28.620539). Title: "Reduced Folate Carrier 1 (RFC1/Slc19a1) Suppression Exacerbates Blood-Brain Barrier Breakdown in Experimental Ischemic Stroke in Adult Mice." Verbatim metadata.

**Excluded**
- PMID 18414976 (Höger J, 2009): transgenic overexpression of human RFC, not a disruption.
- PMID 31405972 (Alam C, 2019) and its correction PMID 33619114: Folr1 knockout mice, with RFC not disrupted.
- Reviews and non-model papers in the results (for example PMID 32061804, PMID 36707212, PMID 39234898, and the cell-line papers).

**Not done**
- Full verbatim abstracts. I can give more quotes of 125 characters or fewer, or you can get the full text from the PubMed or DOI links above.
- The unread parts of both result sets, including the remaining ~169 hits in query 2. Their hit counts and records are unknown to me. A narrower query, or fetching the remaining pages at the `nextPageUrl` links, would cover them.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22reduced%20folate%20carrier%22%20AND%20(TITLE:mice%20OR%20TITLE:mouse%20OR%20TITLE:murine%20OR%20TITLE:deficient%20OR%20TITLE:knockout)&resultType=core&pageSize=25&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(RFC1%20OR%20Slc19a1)%20AND%20(%22embryonic%20lethality%22%20OR%20%22null%20mice%22%20OR%20%22nullizygous%22)&resultType=core&pageSize=25&format=json

The mouse-model results are in (Zhao 2001, Gelineau-van Waes 2008, the humanized model, and a 2025 zebrafish study). I'm still waiting on the patient-paper, cGAMP, ontology, and GeneReviews fetchers.

GO, CL, and MONDO are back. The SLC19A1 MONDO hit is actually an HGNC gene record, and I'll flag that in the report. Next I'll run UBERON and CHEBI.

I could not provide verbatim abstracts. This source is not a preapproved one, so I can only quote up to 125 characters per quote, and I have paraphrased the abstracts below. Two of the five papers you named, Wright 2022 and Dang 2022, do not appear in these results. The Luteijn entry is a bioRxiv preprint, not the Nature paper.

Final URLs read:
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(TITLE:SLC19A1%20OR%20TITLE:%22reduced%20folate%20carrier%22%20OR%20TITLE:%22folate%20transporter%22)%20AND%20(TITLE:cGAMP%20OR%20TITLE:%22cyclic%20dinucleotide%22%20OR%20TITLE:structure%20OR%20TITLE:structural%20OR%20TITLE:STING%20OR%20TITLE:%22cryo-EM%22%20OR%20TITLE:basis)&resultType=core&pageSize=30&format=json (read at offsets 0 and 139606; the middle section, roughly characters 39606 to 139606, was only read as a model summary)

**1. Zhang Q et al, 2025, Nat Commun (found)**
- PMID: 40175380 (PMCID PMC11965291; DOI 10.1038/s41467-025-58378-1)
- First author: Zhang Q
- Journal: Nature Communications, vol 16, 2025
- Title: "Molecular basis of SLC19A1-mediated folate and cyclic dinucleotide transport."
- Abstract (paraphrased): The authors used an antibody-facilitated screen to get cryo-EM structures of human SLC19A1 in an outward-open state, with and without bound substrates. They describe folate and antifolate recognition, including an SLC19A1-specific pocket for gamma-carboxylate-modified antifolates. Cyclic dinucleotides bind as monomers in the outward-open state, unlike the dimeric binding seen in inward-open structures. Functional assays support these findings.

**2. Ritchie et al, 2019, Mol Cell (found)**
- PMID: 31126740 (PMCID PMC6711396; DOI 10.1016/j.molcel.2019.05.006)
- First author: Ritchie C
- Journal: Molecular Cell, vol 75, issue 2, 2019
- Title: "SLC19A1 Is an Importer of the Immunotransmitter cGAMP."
- Abstract (paraphrased): A genome-wide CRISPR screen identified SLC19A1 as the first known importer of cGAMP and other cyclic dinucleotides, including the investigational drug 2'3'-CDA-S. The authors discuss what this means for cGAMP's role as an immunotransmitter and for CDN-based cancer therapies.

**3. Luteijn et al, 2019 (preprint only; the Nature paper was not returned)**
- Record: bioRxiv preprint PPR69296, DOI 10.1101/539767
- First author: Luteijn RD
- Title: "SLC19A1 is a cyclic dinucleotide transporter"
- Abstract (paraphrased): A genome-wide CRISPR interference screen identified SLC19A1 as the major transporter of synthetic and naturally occurring cyclic dinucleotides into cells. Folate competitively inhibits uptake, and the SLC19A1 inhibitor sulfasalazine blocks it.
- Discrepancy: the model summary of the middle section lists a different preprint record (PPR69381, DOI 10.1101/539247, first author Cordova AF, title "SLC19A1 is an importer of the immunotransmitter cGAMP"). I could not confirm that record from the verbatim text, so I have not used it.

**4. Wright et al, 2022 Nature (not found)**
- None of the returned records match. The query's title filters may not match this paper's title.

**5. Dang et al, 2022 Nature (not found)**
- None of the returned records match. The query's title filters may not match this paper's title.

**6. Hou Z / Matherly LH review, "Biology of the major facilitative folate transporters SLC19A1 and SLC46A1" (not found)**
- Not in the results. The model summary did mention a related review, which I have not verified against the page text: Hou Z, Gangjee A, Matherly LH, "The evolving biology of the proton-coupled folate transporter..." (FASEB J, 2022; PMID 35061292 per the summary). Also per the summary: Matherly LH, Hou Z, "Structure and function of the reduced folate carrier..." (Vitam Horm, 2008; PMID 18804694).

**Related hits (verbatim metadata):**
- Szemere ZK, Murphy EA, Antiviral Res 2024, PMID 39154753 (2'-3' cGAMP import via SLC19A1 and HSV-1).
- Szemere ZK, Ijezie E, Murphy EA, Virology 2025, PMID 39637474 (HSV-1 targets SLC19A1).

To get the verbatim abstracts for items 1 to 3 and the missing papers, use the DOIs above or search Europe PMC or PubMed directly.

I could not give you the full verbatim abstracts. The Europe PMC pages are from a non-preapproved source, so I can quote only short excerpts (under 125 characters each) and must paraphrase the rest. The Svaton abstract is not in the text I received at all. The metadata below is copied from the JSON records, and the abstract text is quoted or paraphrased.

**Coverage**
- URL 1 (`TITLE:` query): hitCount 6. I read about the first 39,720 of 52,812 characters verbatim. The rest was a model-generated summary, so anything after that point is unverified.
- URL 2 (abstract query): hitCount 87, page size 25. I read verbatim text for characters 0 to 39,739 and 139,739 to 179,478. The rest (about 100,000 characters in the middle and 44,000 at the end) came only as a model summary. The response also has a `nextPageUrl` with a cursor, so about 60 results were never retrieved. I have not followed that link.

**Records describing human patients with biallelic SLC19A1 variants**

1. **GeneReviews chapter**
   - PMID 40811598; Europe PMC/NBK617054; no DOI in the record
   - First author: Goldman ID
   - Journal: GeneReviews (University of Washington, Seattle). The record shows `pubYear` 1993 but a first-publication date of 2025-08-14, so the year is inconsistent.
   - Title: "SLC19A1-Related Folate Transport Deficiency"
   - Source: URL 1, verbatim record
   - Abstract: the diagnosis section requires "biallelic pathogenic variants in SLC19A1 identified by molecular genetic testing." The abstract also covers clinical features, management, and genetic counseling. I have not quoted more than that.

2. **Gök et al., Genes and Immunity 2023**
   - PMID 36517554; DOI 10.1038/s41435-022-00191-7
   - First author: Gök V
   - Journal: Genes and Immunity, 2023 Feb;24(1):12-20
   - Title: "Immunodeficiency associated with a novel functionally defective variant of SLC19A1 benefits from folinic acid treatment."
   - Abstract: it reports two cousins with a homozygous c.1042 G > A (p.G348R) variant and immunodeficiency, and that patients benefited from folinic acid. Quote: "We report two cousins carrying a homozygous pathogenic variant c.1042 G > A, resulting in p.G348R substitution" (about 110 characters).
   - Europe PMC marks this article as not open access. The full text is available through the DOI.

3. **Preprint of the same cohort (Ünal E et al., Research Square 2022)**
   - DOI 10.21203/rs.3.rs-1866280/v2; PMID not listed (PPR533146)
   - First author: Unal E
   - Title: "A Novel Loss of Function Variant of SLC19A1 Presented with Immunodeficiency and Benefited from Folinic Acid Treatment"
   - Open access (CC BY). This is the same two patients as item 2, so do not count them twice.

4. **Svaton et al., Blood 2020**
   - PMID 32276275; PMCID PMC7330012; DOI 10.1182/blood.2019003178
   - First author: Svaton M
   - Title: "A homozygous deletion in the SLC19A1 gene as a cause of folate-dependent recurrent megaloblastic anemia."
   - The raw record I received was cut off before the journal and abstract fields, so the abstract is unknown to me. The journal and year come only from a model summary, which also named the wrong gene. Verify these against the DOI.

**Not found:** the Blood 2023 paper "Novel immunodeficiency caused by homozygous mutation in SLC19A1" did not appear in any text I read. It may be on the unretrieved pages of URL 2.

**Excluded:** Stefanyshyn et al. 2025 (PMID 40156756) studies the rs1051266 common variant in autism, not biallelic patients. Ranasinghe et al. 2024 reports allele frequencies only. Several other hits do not involve SLC19A1 at all.

**Next steps:** for verbatim abstracts, open the DOIs above or the PubMed record for each PMID. I can fetch the next page of URL 2 if you want the remaining hits, or check a specific DOI for the Svaton abstract.

**URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22SLC19A1%22%20AND%20(TITLE:megaloblastic%20OR%20TITLE:immunodeficiency%20OR%20TITLE:folinic%20OR%20TITLE:%22folate%20transport%22%20OR%20TITLE:deficiency)&resultType=core&pageSize=25&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22SLC19A1%22%20AND%20(homozygous%20OR%20biallelic)%20AND%20(anemia%20OR%20anaemia%20OR%20immunodeficiency)%20AND%20PUB_YEAR:[2019%20TO%202026]&resultType=core&pageSize=25&format=json (offsets 0 and 139739)

UBERON and CHEBI are complete. The last batch covers NCIT, NCBITaxon, and the HGNC record.

I launched a fetcher for the Svaton 2020, Shiraishi 2023, and Zhao 2001 abstracts and to confirm the remaining PMIDs. The ontology and GeneReviews fetchers are still running.

All requested lookups completed. Every ID below comes from the OLS4 or HGNC responses. Where the exact label differed from the query, I flagged it as "matched via synonym" or "closest".

**HP (exact=true unless noted)**

| Query | CURIE | Returned label |
|---|---|---|
| Megaloblastic anemia | HP:0001889 | Megaloblastic anemia |
| Pancytopenia | HP:0001876 | Pancytopenia |
| Thrombocytopenia | HP:0001873 | Thrombocytopenia |
| Lymphopenia | HP:0001888 | Decreased total lymphocyte count (synonym match) |
| Neutropenia | HP:0001875 | Decreased total neutrophil count (synonym match) |
| Hypogammaglobulinemia | HP:0004313 | Decreased circulating immunoglobulin concentration (synonym match) |
| Recurrent infections | HP:0002719 | Recurrent infections |
| Recurrent respiratory infections | HP:0002205 | Recurrent respiratory infections |
| Oral ulcer | HP:0000155 | Oral ulcer |
| Chronic diarrhea | HP:0002028 | Chronic diarrhea |
| Failure to thrive | HP:0001508 | Failure to thrive |
| Global developmental delay | HP:0001263 | Global developmental delay |
| Seizure | HP:0001250 | Seizure |
| Hyperhomocysteinemia | not found | No match with or without exact=true |
| Increased serum methylmalonic acid | not found | Skipped per instructions (no match with or without exact=true) |
| Decreased serum folate | not found | No match with or without exact=true |
| Mucosal bleeding | not found | Used fallback below |
| Abnormal bleeding (fallback) | HP:0001892 | Abnormal bleeding |
| Recurrent skin infections | HP:0001581 | Recurrent skin infections |
| Hepatosplenomegaly | HP:0001433 | Hepatosplenomegaly |
| Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance |
| Infantile onset | HP:0003593 | Infantile onset |
| Impaired T cell proliferation | HP:0031402 | Decreased antigen-specific T cell proliferation (closest, no exact match; alternative HP:0025834 "Impaired phytohemagglutinin-induced T lymphocyte transformation") |
| Pneumocystis jirovecii pneumonia | HP:0020102 | Pneumocystis jirovecii pneumonia |
| Macrocytic anemia | HP:0001972 | Macrocytic anemia |
| Cerebral atrophy | HP:0002059 | Cerebral atrophy |
| Hypotonia | HP:0001252 | Hypotonia |

**MONDO**

| Query | Result |
|---|---|
| SLC19A1 | No MONDO disease term. The only hit was an HGNC gene record (iri identifiers.org/hgnc/10937, short_form "10937"). |
| folate transport deficiency | not found |
| immunodeficiency 114 | not found by exact search |
| MONDO:0957955 | Exists: MONDO:0957955, "immunodeficiency 114, folate-responsive" (not "immunodeficiency 114"). Not obsolete. Cross-refs OMIM:620603, DOID:0061080, MEDGEN:1848890. |

**GO**

| Query | CURIE | Returned label |
|---|---|---|
| folate transmembrane transport | GO:0098838 | folate transmembrane transport |
| folic acid transmembrane transporter activity | GO:0008517 | folic acid transmembrane transporter activity |
| methotrexate transport | GO:0051958 | methotrexate transport |
| cyclic-GMP-AMP transmembrane transporter activity | GO:0140360 | cyclic-GMP-AMP transmembrane transporter activity |
| 2',3'-cGAMP transport | not found | No match |
| plasma membrane | GO:0005886 | plasma membrane |
| basolateral plasma membrane | GO:0016323 | basolateral plasma membrane |
| one-carbon metabolic process | GO:0006730 | one-carbon metabolic process |
| DNA replication | GO:0006260 | DNA replication |
| cGAS/STING signaling pathway | GO:0140896 | cGAS/STING signaling pathway |
| activation of innate immune response | GO:0002218 | activation of innate immune response |
| T cell proliferation | GO:0042098 | T cell proliferation |
| erythrocyte maturation | GO:0043249 | erythrocyte maturation |
| B cell differentiation | GO:0030183 | B cell differentiation |

**CL**

| Query | CURIE | Returned label |
|---|---|---|
| erythroblast | CL:0000765 | erythroblast |
| T cell | CL:0000084 | T cell |
| B cell | CL:0000236 | B cell |
| neutrophil | CL:0000775 | neutrophil |
| enterocyte | CL:0019033 | enterocyte (also CL:0000584 "mature enterocyte") |
| hematopoietic stem cell | CL:0000037 | hematopoietic stem cell |
| megakaryocyte | CL:0000556 | megakaryocyte |
| lymphocyte | CL:0000542 | lymphocyte |

**UBERON**

| Query | CURIE | Returned label |
|---|---|---|
| bone marrow | UBERON:0002371 | bone marrow |
| blood | UBERON:0000178 | blood |
| small intestine | UBERON:0002108 | small intestine |
| duodenum | UBERON:0002114 | duodenum |
| jejunum | UBERON:0002115 | jejunum |
| brain | UBERON:0000955 | brain |
| placenta | UBERON:0001987 | placenta |
| oral mucosa | UBERON:0003729 | mouth mucosa (matched via synonym "oral mucosa") |
| mucosa of oral region | UBERON:0003343 | mucosa of oral region |
| kidney | UBERON:0002113 | kidney |
| liver | UBERON:0002107 | liver |
| choroid plexus | UBERON:0001886 | choroid plexus |
| skin of body | UBERON:0002097 | skin of body |

**CHEBI**

| Query | CURIE | Returned label |
|---|---|---|
| folic acid | CHEBI:27470 | folic acid |
| 5-methyltetrahydrofolate | CHEBI:20612 | 5-methyltetrahydrofolate (also CHEBI:15641 "5-methyltetrahydrofolic acid") |
| folinic acid | CHEBI:15640 | 5-formyltetrahydrofolic acid (matched via synonym "Folinic acid") |
| methotrexate | CHEBI:44185 | methotrexate |
| homocysteine | CHEBI:17230 | homocysteine |
| 2',3'-cGAMP | CHEBI:143093 | 2'-3'-cGAMP(2-) |
| levomefolic acid | CHEBI:136009 | (6S)-5-methyltetrahydrofolic acid (matched via synonym "levomefolic acid") |
| thiamine monophosphate | CHEBI:9533 | thiamine(1+) monophosphate |
| pemetrexed | CHEBI:63616 | pemetrexed |

**NCIT**

| Query | CURIE | Returned label |
|---|---|---|
| Leucovorin Calcium | NCIT:C607 | Leucovorin Calcium |
| Folic Acid | NCIT:C510 | Folic Acid (also NCIT:C74676 "Folic Acid Measurement") |
| Levomefolate Calcium | NCIT:C87335 | Levomefolate Calcium |
| L-Methylfolate | NCIT:C107240 | L-methylfolate |
| Immunoglobulin (IVIG) | NCIT:C572 | Immunoglobulin (I searched "Immunoglobulin", not "intravenous immunoglobulin") |
| Red Blood Cell Transfusion | not found | No match |
| Hematopoietic Stem Cell Transplantation | NCIT:C15431 | Hematopoietic Cell Transplantation (matched via synonym "Hematopoietic Stem Cell Transplantation") |
| Methotrexate | NCIT:C642 | Methotrexate |
| Genetic Counseling | NCIT:C15240 | Genetic Counseling |

**HGNC (SLC19A1)**

- HGNC ID: HGNC:10937
- Location: 21q22.3
- Entrez ID: 6573
- Ensembl ID: ENSG00000173638
- UniProt ID: P41440
- OMIM gene ID: 600424

**NCBITaxon**

| Query | CURIE | Returned label |
|---|---|---|
| Homo sapiens | NCBITaxon:9606 | Homo sapiens |
| Mus musculus | NCBITaxon:10090 | Mus musculus |
| Danio rerio | NCBITaxon:7955 | Danio rerio |
| Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |

**Endpoints read**
- OLS4 search: `https://www.ebi.ac.uk/ols4/api/search?q=<label>&ontology=<ont>&exact=true&rows=3`, with a non-exact retry for the three HP terms that had no exact match and for the T cell term.
- MONDO term check: `https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0957955`
- HGNC: `https://rest.genenames.org/fetch/symbol/SLC19A1`. This returned XML (text/xml), not JSON.

## Result

URL 2 worked. I read the full chapter text across two fetches of the same URL: the first returned text up to about character 39,940, and the second (offset 39940) returned the rest verbatim, ending at the copyright notice. Nothing was cut.

- **Not usable:** `https://www.ncbi.nlm.nih.gov/books/NBK617054/table/slc19a1-ft-def.T.slc19a1related_folate_t/` returned HTTP 200 but only a reCAPTCHA "Checking your browser" page. Sending it again would likely fail the same way.
- **Not attempted:** URLs 3 to 5, since URL 2 succeeded. Table 2 is also in the chapter text I read.

The source is non-preapproved, so quotes are capped at 125 characters and everything else is paraphrased. The chapter is GeneReviews (Goldman ID, initial posting Aug 14, 2025; NBK617054; PMID 40811598).

## Summary (clinical characteristics)

- Untreated severe loss of RFC function can show signs at or shortly after birth: poor growth, developmental delay, seizures, recurrent infections (often respiratory, with opportunistic pathogens), oral mucositis, and diarrhea.
- Macrocytic anemia, sometimes with leukopenia and/or thrombocytopenia, can cause oral and nasal bleeding.
- With modest loss of function, signs may appear only when dietary folate is insufficient.
- If the only findings are hematologic, immunologic/infectious, or GI, folate treatment can fully reverse them. Developmental and neurologic findings may improve depending on extent, duration, and adequacy of treatment.

## Diagnosis

- No consensus clinical diagnostic criteria have been published.
- Suggestive clinical findings: low birth weight and head circumference, poor postnatal growth, developmental delay, seizures, recurrent (especially respiratory) infections, mucositis, diarrhea.
- Suggestive labs: typically megaloblastic anemia, possibly with leukopenia/thrombocytopenia; normal blood folate with low RBC folate; low CSF folate; elevated total homocysteine; hypoimmunoglobulinemia.
- Imaging: brain MRI with delayed myelination and cerebral and/or cerebellar calcifications.
- Family history suggestive of autosomal recessive inheritance, but its absence does not exclude the diagnosis.
- Diagnosis is established by biallelic pathogenic (or likely pathogenic) SLC19A1 variants on molecular testing. Biallelic variants of uncertain significance do not establish or rule it out.
- Testing: sequence analysis of SLC19A1 first (gene-targeted deletion/duplication analysis is possible but none has been reported). A multigene panel or exome/genome sequencing are alternatives.

## Table 2: Frequency of select features in untreated individuals

Five affected individuals are described (three MRIs).

| Feature | Proportion |
|---|---|
| Megaloblastic anemia | 5/5 |
| Recurrent infections (most commonly respiratory) | 4/5 |
| Leukopenia and/or thrombocytopenia | 4/5 |
| Low immunoglobulin levels | 4/5 |
| Mucositis (oral lesions) and diarrhea | 4/5 |
| Delayed myelination, cerebral/cerebellar calcifications on MRI | 3/3 (MRI obtained in 3 persons only) |
| Developmental delay / intellectual disability | 4/5 |
| Seizures | 1/5 |

Footnote: four of the five had variants predicted to cause marked loss of RFC function. The fifth, whose only manifestation was late-onset anemia, had a variant predicted to cause only mild loss of function.

Other reported features: curling gray hair in two individuals. Two sibs died early, before diagnosis. Five individuals from three families have biallelic pathogenic variants in the literature.

## Management

**Overall:** No clinical practice guidelines exist. Recommendations are extrapolated from other folate transport disorders.

**Targeted therapy (folate form and dose):**
- The chapter says treatment requires a folate, not folic acid, that reaches supranormal blood levels and normalizes cellular folate. It says there is no information on the dosing needed in RFC deficiency.
- Dosing is based on other folate transport disorders (Potic et al 2023).
- **5-formylTHF (folinic acid / leucovorin):** oral starting dose 2.5 to 5.0 mg/kg/day. The oral formulation is racemic, so only half the dose is the active isomer.
- **5-methylTHF (levomefolic acid, metafolin):** oral starting dose 1.5 to 3.0 mg/kg/day. It is the active "S" isomer, so the whole dose is active.
- Footnote 1 says oral dosing may suffice because intestinal absorption is normal without secondary intestinal disease. The dose needed for therapeutic CSF levels is unclear and is likely much higher than the starting dose. If CSF monitoring is not possible, a 40 to 50 mg/day 5-formylTHF starting dose used for hereditary folate malabsorption is suggested.
- Footnote 2: leucovorin is the major folate used in these conditions and must be enzymatically converted to other folate forms.
- Goal: the dose should reverse both systemic and cerebral consequences. Normalizing anemia, immunoglobulins, RBC folate, and intestinal mucosa does not ensure adequate brain folate delivery.

**Supportive care:**
- Most systemic signs (mucositis, diarrhea, immunodeficiency/infections, anemia) should correct rapidly with folate. Severe anemia may need red cell transfusion for partial initial correction.
- Cognitive and neurologic deficits may persist depending on severity, time to diagnosis, and CSF folate adequacy.
- The chapter says there is no information on whether folate reduces or eliminates seizures.
- Developmental management follows standard US practice: early intervention (0 to 3 years), preschool/IEP, physical, occupational, speech, and feeding therapies, AAC evaluation when needed, and referral to a developmental pediatrician. ABA may help.

**Surveillance (Table 6):**
- Serum and RBC folate and total homocysteine: once corrected, every 3 months for 2 years, then every 6 months if stable.
- CSF folate: until above age-normal levels, then periodically for the first 5 years, or with progressive signs or adherence concerns. Reference values: about 100 nmol/L in infants to age 2, about 75 nmol/L by age 5, about 65 nmol/L by age 19.
- Brain MRI: if progressive developmental or neurologic signs; the chapter suggests periodic repeats if neurologic findings do not resolve or CSF levels are hard to obtain.
- Neurologic exam: every 6 months for at least 5 years, then as needed.
- CBC: once corrected, every 3 months for 2 years, then every 6 months if stable.
- Immunoglobulins: if hematologic findings or recurrent infections. Not needed again once normal and hematologic/metabolic values are stable.
- Developmental progress: at each visit.
- Table 4 (initial evaluation) adds baseline CSF folate, brain MRI, EEG if seizures are a concern, bone marrow exam if pancytopenia, and immunology referral.

## Agents and circumstances to avoid

- Anionic compounds that inhibit RFC transport. The chapter says sustained use of such agents at therapeutic blood levels, such as salicylates, should be avoided if the variant retains some function.
- Folic acid is not recommended. The chapter says it may interfere with CSF folate transport at the choroid plexus and has very low RFC affinity.
- Methotrexate should not be used to treat cancer or leukemia in people with SLC19A1-FTD, since RFC is its main transport route.
- Pemetrexed can be used clinically for cancer in people with impaired RFC, since it is transported by PCFT (SLC46A1).

**Pregnancy:** Folic acid should not be taken when the fetus is affected. The appropriate folates are 5-methylTHF or 5-formylTHF.

## Differential diagnosis

- **Hereditary folate malabsorption (SLC46A1, AR):** very low blood and CSF folate. Anemia, pancytopenia, immune deficiency, mucositis, DD. Normalizing blood folate does not normalize CSF folate. In SLC19A1-FTD, blood folate is normal if intestinal absorption and intake are adequate.
- **FOLR1-related cerebral folate transport deficiency (AR):** very low CSF folate, usually normal blood folate and blood counts. Neurologic signs by age 1 to 2 years, possibly earlier and milder. Hematologic findings are not typical.
- **DHFR deficiency (AR):** onset within months of birth with DD. Usually macrocytic anemia, pancytopenia, neurodegeneration, or isolated macrocytosis. No response to folic acid; corrects with 5-formylTHF or 5-methylTHF.
- **Other disorders with anemia, immune deficiency, DD, or seizures:** FTCD (glutamate formiminotransferase deficiency), MTHFD1 (combined immunodeficiency and megaloblastic anemia), MTHFS (neurodevelopmental disorder with microcephaly and seizures; treated with 5-methylTHF), MTHFR homocystinuria, MTR/MTRR (cblG/cblE; responds to cobalamin), and typical SCID genes (for example ADA, IL2RG, RAG1/2, JAK3, PRKDC, and others).
- Secondary causes (nutritional folate deficiency, intestinal folate malabsorption, B12 deficiency) must be excluded in macrocytic anemia.

## Prevalence

The chapter does not give a numeric prevalence. It says prevalence is likely underestimated, because variants with only modest loss of function may go undiagnosed unless secondary dietary folate deficiency or intestinal disease with malabsorption is present. Also, mice without RFC die in utero, so unrecognized embryonic loss is likely with complete loss of transport function.

## Genetic counseling

- Autosomal recessive. If both parents are heterozygous, each sib has a 25% chance of being affected, a 50% chance of being a carrier, and a 25% chance of inheriting neither variant.
- Parents of a proband are presumed heterozygous. Testing is recommended to confirm this.
- Heterozygotes are likely asymptomatic but may be at greater risk of folate deficiency signs with lower folate intake. No heterozygote data are available.
- Newborn and younger or older at-risk sibs should have molecular testing immediately after birth. If not possible, CBC, serum and RBC folate, total homocysteine, and immunoglobulins should be checked.
- Prenatal testing (amniocentesis or chorionic villus sampling) and preimplantation testing are possible once familial variants are known.

## Reported variants (Table 7 and Molecular Genetics)

Only two variants are listed, both in SLC19A1 (21q22.3; RFC protein). The chapter notes that variants were provided by the author and not independently verified by GeneReviews.

- **c.1042G>A (p.Gly348Arg):** a transmembrane helix variant. Homozygous, it is predicted to cause marked loss of function and severe clinical manifestations (Gök et al 2023; Shiraishi et al 2023). Transport function has not been directly assessed.
- **c.634_636delTTC (p.Phe212del):** a deletion with modest loss of function in the homozygous state. It mainly causes late-onset disease with megaloblastic anemia as the primary finding (Svaton et al 2020). It responded to oral folate.

HGMD and ClinVar lists are linked in Table A. OMIM entries: 600424 (SLC19A1), 601775 (megaloblastic anemia, folate-responsive), 620603 (immunodeficiency 114, folate-responsive).

Molecular pathogenesis: RFC is also a low-affinity transporter of organic anions and is needed for cGAMP import, which activates STING. The STING defect persists after folate. Its clinical significance is unknown.

I now have the full GeneReviews content and verified ontology IDs. Waiting on the last fetcher for the primary-paper abstracts.

Items 1 and 2 have no abstract field in the Europe PMC records, so I'm fetching the two fallback URLs you specified.

Still waiting on the final abstract fetcher. Meanwhile I'm confirming the RFC structural-biology papers.

Items 3, 4 and 5 are fully reported below. Items 1 and 2 have no abstract in Europe PMC, and both fallbacks failed, so I could not obtain the patient-level details for either.

**1. PMID 36745868 (Shiraishi, Blood 2023): abstract not obtained**
- Title: "Novel immunodeficiency caused by homozygous mutation in solute carrier family 19 member 1, which encodes the reduced folate carrier."
- Authors: first Akira Shiraishi, last Chaim M. Roifman (14 authors total).
- Journal: Blood, 2023 Jun, vol 141(26), pp 3226-3230. DOI 10.1182/blood.2022017968.
- Abstract: the Europe PMC record has no abstract field. The ashpublications fallback returned HTTP 403 Forbidden. That is a permanent failure, so I did not retry. Patient number, age, variants, phenotypes, functional studies, treatment and outcomes are unknown to me.
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36745868%20AND%20SRC:MED&resultType=core&format=json

**2. PMID 32276275 (Svaton, Blood 2020): abstract not obtained**
- Title: "A homozygous deletion in the SLC19A1 gene as a cause of folate-dependent recurrent megaloblastic anemia."
- Authors: first Michael Svaton, last Viktor Kozich.
- Journal: Blood, 2020 Jun, vol 135(26), pp 2427-2431. DOI 10.1182/blood.2019003178. PMCID PMC7330012. Record type: Letter, Case reports.
- Abstract: no abstract field in the record. The PMC fullTextXML fallback returned HTTP 500 Internal Server Error. That is not on the retry list, so I did not retry. Patient description, variant notation, folate treatment and doses, lab values and response are unknown to me.
- Not fetched: the record lists a free full text at https://europepmc.org/articles/PMC7330012 and an Unpaywall PDF at https://ashpublications.org/blood/article-pdf/135/26/2427/1745398/bloodbld2019003178r2.pdf. I can fetch either if you want them.
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32276275%20AND%20SRC:MED&resultType=core&format=json

**3. PMID 11266438 (Zhao 2001, JBC): RFC1 knockout mice**
- Title: "Rescue of embryonic lethality in reduced folate carrier-deficient mice by maternal folic acid supplementation reveals early neonatal failure of hematopoietic organs."
- Authors: first R. Zhao, last I. D. Goldman (8 authors).
- Journal: J Biol Chem, 2001 Mar, vol 276(13), pp 10224-10228. DOI 10.1074/jbc.c000905200.
- Abstract, paraphrased: RFC1 (the major route for 5-methyltetrahydrofolate uptake) was knocked out in mice. Null embryos died in utero before E9.5. Supplementing heterozygous dams with 1 mg/day subcutaneous folic acid let null embryos reach near-normal development at E18.5. About 10% were born alive but died within 12 days. Mutant neonates had a marked absence of erythropoiesis in bone marrow, spleen and liver, plus lymphoid depletion in splenic white pulp and thymus, with some impairment of renal and seminiferous tubule development. The authors conclude that neonatal death reflects failure of the hematopoietic organs.
- Short verbatim quote: "RFC1-null embryos died in utero before embryonic day 9.5 (E9.5)".
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:11266438%20AND%20SRC:MED&resultType=core&format=json

**4. PMID 31511694: confirmed as Luteijn 2019 Nature**
- Title: "SLC19A1 transports immunoreactive cyclic dinucleotides."
- Authors: first Rutger D. Luteijn, last David H. Raulet (11 authors).
- Journal: Nature, 2019 Sep, vol 573(7774), pp 434-438. DOI 10.1038/s41586-019-1553-0. Open access. An erratum is listed: Nature 2020 Mar;579(7800):E12.
- Abstract, paraphrased: a genome-wide CRISPR-interference screen identified SLC19A1, a folate-organic phosphate antiporter, as the main transporter of cyclic dinucleotides (CDNs) into cells. Depleting SLC19A1 reduces CDN uptake and downstream responses, and overexpressing it increases them. In human cells and primary cells, folates, sulfasalazine and methotrexate inhibit CDN uptake. The authors link this to cancer immunotherapy, host responses to CDN-producing bacteria, and possibly some inflammatory diseases.
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:31511694%20AND%20SRC:MED&resultType=core&format=json

**5. 2022 Nature SLC19A1 structure**
- PMID 36265513. First author Qixiang Zhang; last author Pu Gao.
- Title: "Recognition of cyclic dinucleotides and folates by human SLC19A1."
- Journal: Nature, 2022 Dec, vol 612(7938), pp 170-176. DOI 10.1038/s41586-022-05452-z.
- Abstract, paraphrased: the authors report cryo-EM structures of human SLC19A1 without substrate and bound to several CDNs, natural folate, and a newer antifolate drug. Two CDNs bind together as a compact unit in the cavity. Folate and the antifolate each bind as a monomer in a separate pocket. The structures help map loss-of-activity and disease-related mutations.
- Read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:%2210.1038/s41586-022-05452-z%22&resultType=core&format=json

# SLC19A1-Related Folate Transport Deficiency (SLC19A1-FTD): research report for a knowledge-base entry

**How I read the request:** This report covers MONDO:0957955 (immunodeficiency 114, folate-responsive) / OMIM:620603. The causal gene is **SLC19A1** (HGNC:10937), which encodes the reduced folate carrier (RFC). The 2025 GeneReviews chapter treats IMD114 and the earlier-described folate-responsive megaloblastic anemia (MEGAF, OMIM:601775) as one severity spectrum, "SLC19A1-FTD", so this report does the same.

**Limits on the evidence:**
- PubMed and NCBI pages blocked automated access, so the sources were Europe PMC records, OLS4/HGNC, GeneReviews (read in full through an alternate NCBI URL) and web-search snippets.
- I could not read the abstracts of Svaton 2020 (PMID 32276275) or Shiraishi 2023 (PMID 36745868). Their details below come from GeneReviews and from search-result summaries, and are marked as such.
- Quotations are kept short (one clause or sentence).

---

## 1. Disease information

**Overview.** SLC19A1-FTD is a very rare autosomal recessive disorder of cellular folate uptake. It is caused by biallelic loss-of-function variants in **SLC19A1** (21q22.3), which encodes the reduced folate carrier, the main route for 5-methyltetrahydrofolate into most cells.
- **Severe loss of function:** onset in infancy, sometimes at birth. Features are megaloblastic anemia, leukopenia and/or thrombocytopenia, hypogammaglobulinemia with recurrent (often respiratory and opportunistic) infections, oral mucositis, diarrhea, poor growth, developmental delay, seizures, and brain MRI changes (delayed myelination, calcifications).
- **Mild loss of function:** late-onset, folate-responsive megaloblastic anemia, which may only become apparent when dietary folate is low.
- Source: GeneReviews, Goldman ID, first posted 14 Aug 2025, PMID 40811598, https://www.ncbi.nlm.nih.gov/sites/books/NBK617054/.
- GeneReviews says that when findings are limited to the blood, immune or gut systems, "treatment with folate can completely reverse these signs and symptoms" (PMID 40811598).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0957955 (immunodeficiency 114, folate-responsive). Cross-references OMIM:620603, DOID:0061080, MedGen 1848890 | OLS4 |
| OMIM (phenotype) | 620603 Immunodeficiency 114, folate-responsive; 601775 Megaloblastic anemia, folate-responsive (MEGAF) | GeneReviews; [PanelApp](https://panelapp.genomicsengland.co.uk/panels/398/gene/SLC19A1/); [KEGG H02699](https://www.kegg.jp/entry/H02699) |
| OMIM (gene) | 600424 | [OMIM](https://omim.org/entry/600424) |
| Disease Ontology | DOID:0061080 | [DO](https://disease-ontology.org/term/DOID:0061080/owl) |
| MedGen | 1848890 (IMD114); C2749656 / 440842 (MEGAF) | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/440842) |
| KEGG Disease | H02699 (folate-responsive megaloblastic anemia) | [KEGG](https://www.kegg.jp/entry/H02699) |
| GeneReviews | NBK617054 / PMID 40811598 | GeneReviews |
| Orphanet, ICD-10/11, MeSH | No disease-specific entry found. ICD-10 D52.8 ("other folate deficiency anaemias") would be the nearest generic code, but I did not verify that mapping | — |

**Synonyms:** IMD114; SLC19A1-FTD; reduced folate carrier deficiency; megaloblastic anemia-immunodeficiency due to folate transporter 1 deficiency; folate-responsive megaloblastic anemia (MEGAF, the mild end of the spectrum).

**Source of information:** All knowledge is aggregated from published case reports (about 5 to 7 patients), the GeneReviews synthesis and curated databases. There are no EHR or registry cohorts.

---

## 2. Etiology

**Cause.** Biallelic germline pathogenic variants in SLC19A1 reduce RFC-mediated folate transport, which causes intracellular folate deficiency. GeneReviews requires "biallelic pathogenic variants in SLC19A1" for diagnosis (PMID 40811598).

**Genetic risk factors**
- **Severity depends on residual RFC function:**
  - p.Gly348Arg (homozygous) is predicted to cause marked loss of function and severe infantile disease (Gök 2023, PMID 36517554; Shiraishi 2023, PMID 36745868).
  - p.Phe212del (homozygous) causes modest loss of function and late-onset anemia (Svaton 2020, PMID 32276275). All three per GeneReviews.
- **Consanguinity:** The p.G348R families include cousins (Gök 2023) and a "distantly related" male patient (EGA study EGAS50000000356, https://ega-archive.org/studies/EGAS50000000356).
- **Heterozygotes:** "likely asymptomatic" but possibly at greater risk of folate-deficiency signs on low folate intake. No data exist (GeneReviews).

**Environmental and modifying factors**
- Low dietary folate, intestinal disease with malabsorption, and drugs that inhibit RFC (anionic compounds such as salicylates, sulfasalazine, methotrexate) can unmask or worsen disease in people with residual-function variants (GeneReviews). Luteijn 2019 (PMID 31511694) showed that folates, sulfasalazine and methotrexate inhibit RFC-mediated uptake in cells.

**Protective factors**
- Adequate intake of reduced folates (5-methylTHF, folinic acid) is protective and therapeutic.
- In the Rfc1-null mouse, maternal folate supplementation rescues embryonic lethality (Zhao 2001, PMID 11266438).
- No protective genetic variants are known.

**Common-variant association data (not causal for this disease)**
- The common SLC19A1 c.80G>A (rs1051266) polymorphism has been studied for neural tube defect, congenital heart disease and methotrexate-response associations, with inconsistent results.
- A 2013 folate-pathway meta-analysis of neural tube defects is PMID 23593147 (https://pubmed.ncbi.nlm.nih.gov/23593147/). I did not read its rs1051266-specific result.
- These associations do not bear on Mendelian SLC19A1-FTD.

**Gene–environment interaction.** How much disease shows depends on genotype together with folate supply. GeneReviews notes that with only modest reductions in transport, hematologic signs "may appear only later in life" when dietary folate is also deficient (PMID 40811598). No database-curated G×E (CTD) records specific to this disease were found.

---

## 3. Phenotypes

**Frequencies** are from GeneReviews Table 2: untreated individuals, n=5 (MRI in 3). Four of the five had severe loss-of-function variants. The fifth, with mild loss of function, had only late-onset anemia.

| Phenotype | HPO | Frequency | Onset / course | Type |
|---|---|---|---|---|
| Megaloblastic anemia | HP:0001889 (Megaloblastic anemia); also HP:0001972 (Macrocytic anemia) | 5/5 | Infancy (severe) or adulthood (mild); recurrent off treatment; reverses with folate | Lab / clinical sign |
| Leukopenia and/or thrombocytopenia | HP:0001873 (Thrombocytopenia); HP:0001875 (Decreased total neutrophil count); HP:0001876 (Pancytopenia) where trilineage | 4/5 | Infancy; folate-responsive | Lab |
| Lymphopenia | HP:0001888 (Decreased total lymphocyte count) | Reported in IMD114 (OMIM/MedGen summary); count not given | Infancy | Lab |
| Low immunoglobulins | HP:0004313 (Decreased circulating immunoglobulin concentration) | 4/5 | Infancy; reverses with folate | Lab |
| Recurrent infections, mostly respiratory, including opportunistic | HP:0002719 (Recurrent infections); HP:0002205 (Recurrent respiratory infections); HP:0001581 (Recurrent skin infections); HP:0020102 (Pneumocystis jirovecii pneumonia) — the last is a candidate term for the "opportunistic" infections; the organism is not specified in GeneReviews | 4/5 | Early infancy; folate-responsive | Clinical |
| Impaired T-cell proliferation | HP:0031402 (Decreased antigen-specific T cell proliferation) — closest term; mitogen-induced proliferation was the assay; alternative HP:0025834 | Reported in Gök 2023 | — | Lab (in vitro) |
| Mucositis / oral ulcers | HP:0000155 (Oral ulcer) | 4/5 (with diarrhea) | Infancy | Sign |
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | 4/5 | Infancy | Symptom |
| Mucosal (oral/nasal) bleeding | HP:0001892 (Abnormal bleeding) | Reported; secondary to thrombocytopenia | Infancy | Sign |
| Poor growth / failure to thrive | HP:0001508 (Failure to thrive) | Common in severe cases | Postnatal; low birth weight and head circumference possible | Sign |
| Developmental delay / intellectual disability | HP:0001263 (Global developmental delay) | 4/5 | Infancy; may persist despite treatment | Neurodevelopmental |
| Seizures | HP:0001250 (Seizure) | 1/5 | — | Neurological |
| Delayed myelination; cerebral/cerebellar calcifications | HP:0002059 (Cerebral atrophy) is not equivalent; no verified HPO IDs for delayed myelination or calcification were retrieved | 3/3 imaged | — | Imaging |
| Hypotonia | HP:0001252 (Hypotonia) | Not quantified in sources; listed only as a candidate term | — | — |
| Low RBC folate with normal serum folate; low CSF folate; raised total homocysteine | No HPO match found for hyperhomocysteinemia or decreased folate | Supportive labs (GeneReviews) | — | Lab |
| Curly grey hair | — | 2 individuals | — | Physical |

**Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0003593 (Infantile onset).

**Quality of life.** No EQ-5D, SF-36 or PROMIS data exist. The main burdens are:
- recurrent infections and hospital stays;
- transfusion need in severe anemia;
- lasting neurodevelopmental impairment when diagnosis is late, which GeneReviews describes as possibly persistent;
- lifelong folate therapy with monitoring that includes repeated CSF sampling.

---

## 4. Genetic and molecular information

**Gene:** SLC19A1, HGNC:10937.
- Location 21q22.3; Entrez 6573; Ensembl ENSG00000173638; UniProt P41440; OMIM 600424 (HGNC REST).
- Protein: RFC, a member of the major facilitator superfamily, folate/organic-phosphate antiporter. Functional annotations:
  - GO:0008517 (folic acid transmembrane transporter activity)
  - GO:0098838 (folate transmembrane transport)
  - GO:0051958 (methotrexate transport)
  - GO:0140360 (cyclic-GMP-AMP transmembrane transporter activity)
  - GO:0005886 (plasma membrane)
  - GO:0016323 (basolateral plasma membrane) — candidate only; polarized localization was not checked in the sources

**Reported pathogenic variants**

| Variant (NM_194255) | Type | Zygosity / patients | Function | Phenotype | Source |
|---|---|---|---|---|---|
| c.1042G>A p.(Gly348Arg) | Missense in a transmembrane helix | Homozygous. Two Turkish cousins (Gök 2023). A distantly related male patient (Shiraishi 2023 / EGA). Absent from gnomAD (PanelApp) | Gök: "first experimental evidence that functionally defective variants of SLC19A1 may present with symptoms of immunodeficiency." Mitogen-induced T-cell proliferation "significantly reduced at suboptimal folic acid and supraoptimal folinic acid concentrations" (search snippet) | Severe infantile IMD114 | PMID 36517554; PMID 36745868 |
| c.634_636delTTC p.(Phe212del) | In-frame deletion | Homozygous; 1 male | Modest loss of function. Variant cells resistant to methotrexate (IC50 0.287 vs 0.036 µM; search summary of the letter, unverified) | Recurrent megaloblastic anemia with hyperhomocysteinemia despite cobalamin; responded to folate | PMID 32276275 |
| c.137G>A p.(Ser46Asn) / c.422_424del p.(Phe141del) | Missense / in-frame deletion, compound heterozygous | 2 siblings | Not reported | Brainstem lesions resembling ADEM; undetectable CSF 5-MTHF; treated with IV folinic acid | AAN 2025 conference abstract (https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-004087.html). Preliminary, not peer-reviewed; zygosity wording inconsistent |

**Further variant-level facts**
- **Patient counts:** GeneReviews counts 5 individuals from 3 families. Genomics England PanelApp cites 5 individuals from 4 families. Two siblings died early, before diagnosis.
- **Classification:** GeneReviews describes both published variants as pathogenic. Biallelic VUS "do not establish or rule out" the diagnosis.
- **Gene–disease validity:** PanelApp lists SLC19A1 green/high evidence for primary immunodeficiency. A ClinGen PIRD GCEP curation rated it "Limited" (September 2025), according to search results.
- **Constraint:** gnomAD loss-of-function observed/expected ratio about 0.69, via genebe.net (https://genebe.net/gene/hg38/SLC19A1). I did not verify this in gnomAD itself.
- **Origin and mechanism:** All variants are germline, and the mechanism is loss of function.
- **Not applicable / no data:** No gene-level copy-number variants or chromosomal abnormalities have been reported, and GeneReviews says no deletions or duplications are known. No modifier genes or disease-specific epigenetic data were found.

---

## 5. Environmental information

- **Diet:** Low folate intake unmasks mild genotypes (GeneReviews).
- **Drugs:** RFC-inhibiting anionic drugs (salicylates at sustained therapeutic levels, sulfasalazine, methotrexate) may worsen transport (GeneReviews; PMID 31511694).
- **Folic acid:** Synthetic folic acid is a poor RFC substrate and may compete with CSF folate transport at the choroid plexus (GeneReviews).
- **Infectious agents:** None are causal. Infections are a consequence of the disease.

---

## 6. Mechanism and pathophysiology

### Causal chain
1. Biallelic loss-of-function SLC19A1 variants (e.g., p.G348R, p.F212del) **lead to** reduced or absent RFC transport of reduced folates (5-methylTHF) across the plasma membrane. This is shown for p.F212del by methotrexate resistance (PMID 32276275); for p.G348R the GeneReviews footnote says transport has not been directly assayed.
2. Reduced RFC transport **results in** intracellular folate deficiency in most tissues, even though intestinal absorption (via PCFT/SLC46A1) and serum folate are normal. The result is the characteristic normal serum folate with low RBC folate (GeneReviews).
3. Intracellular folate deficiency **causes** failure of one-carbon metabolism, GO:0006730 (one-carbon metabolic process). This impairs thymidylate and purine synthesis, and **causes** loss of 5-methylTHF-dependent homocysteine remethylation, which leads to raised total homocysteine. The biochemistry is textbook folate metabolism; patient data show hyperhomocysteinemia (PMID 32276275).
4. The mechanism then branches:
   - **4a. Hematopoiesis.** Impaired DNA synthesis, GO:0006260 (DNA replication), in rapidly dividing CL:0000765 (erythroblast), CL:0000556 (megakaryocyte) and myeloid precursors **leads to** ineffective hematopoiesis. The result is megaloblastic anemia, thrombocytopenia (with mucosal bleeding) and leukopenia. In mice, Rfc1 loss causes "marked absence of erythropoiesis" in bone marrow, spleen and liver (PMID 11266438).
   - **4b. Adaptive immunity.** Folate-starved CL:0000542 (lymphocyte), CL:0000084 (T cell) and CL:0000236 (B cell) **fail to proliferate and differentiate** (GO:0042098 (T cell proliferation); GO:0030183 (B cell differentiation)). This **results in** lymphopenia, hypogammaglobulinemia and recurrent or opportunistic infections. The T-cell defect was shown in vitro by Gök 2023. Lymphoid depletion of the thymus and splenic white pulp occurs in Rfc1-null pups (PMID 11266438).
   - **4c. Epithelium.** Proliferative mucosa of the mouth and intestine (CL:0019033 (enterocyte)) is impaired, which **leads to** mucositis, oral ulcers and diarrhea. This is inferred from folate-deficiency biology.
   - **4d. Brain.** Reduced folate delivery to the brain via the choroid plexus and blood–brain barrier **leads to** cerebral folate deficiency (low CSF folate), hypomyelination, calcifications, developmental delay and seizures. CSF findings and MRI are reported by GeneReviews. RFC's specific role at brain barriers is inferred from transporter biology and supported by the zebrafish cerebellar neural-progenitor phenotype (PMID 40595562).
   - **4e. Innate immunity, folate-independent.** RFC is the main cellular importer of extracellular 2′3′-cGAMP and other cyclic dinucleotides. Loss of RFC **reduces** STING activation (GO:0140896 (cGAS/STING signaling pathway)) in response to extracellular cGAMP (Luteijn 2019, PMID 31511694; Ritchie 2019, PMID 31126740). GeneReviews states this STING defect is not corrected by folate and its clinical significance "is unknown". This branch is demonstrated in cell lines and only inferred for patients.
5. Folate repletion (reduced folates at supranormal blood levels) **reverses** branches 4a–4c fully, and 4d only partly, depending on timing and CSF folate levels (GeneReviews).

### Supporting detail
- **Protein structure:**
  - Cryo-EM structures of human SLC19A1 (Zhang Q et al., Nature 2022, PMID 36265513; PDB 7XQ0–7XQ2) show two cyclic-dinucleotide molecules binding as a "dual-molecule unit", while folate and antifolate bind as a monomer in a separate pocket. The authors used these structures to map disease-related mutations.
  - Outward-open structures were reported in Zhang Q et al., Nat Commun 2025 (PMID 40175380).
  - Gly348 lies in a transmembrane helix (GeneReviews).
- **Substrates and chemicals:**
  - CHEBI:20612 (5-methyltetrahydrofolate)
  - CHEBI:15640 (5-formyltetrahydrofolic acid)
  - CHEBI:27470 (folic acid) — low affinity for RFC
  - CHEBI:44185 (methotrexate)
  - CHEBI:143093 (2'-3'-cGAMP(2-))
  - CHEBI:9533 (thiamine(1+) monophosphate) — organic-phosphate counter-ion for the antiport. Listed as a candidate; the sources here do not confirm this role
  - CHEBI:17230 (homocysteine) — accumulates
  - CHEBI:63616 (pemetrexed) — transported by PCFT, so usable in patients
- **Other GO and CL terms:** GO:0043249 (erythrocyte maturation); GO:0002218 (activation of innate immune response); CL:0000037 (hematopoietic stem cell); CL:0000775 (neutrophil).
- **Mouse transcriptomics:** Microarray analysis of E9.5 Rfc1-knockout embryos showed altered expression of genes in the cubilin–megalin endocytic receptor complex (Gelineau-van Waes 2008, BMC Genomics, PMID 18400109).
- **Omics in patients:** No human transcriptomic, proteomic, metabolomic, single-cell or spatial data were found.
- **Functional screens:** Genome-wide CRISPR knockout and CRISPRi screens identified SLC19A1 as the cGAMP/cyclic-dinucleotide importer (PMIDs 31126740, 31511694). A later study (Lahey et al.) found LRRC8A/VRAC channels also import cGAMP, and found no primary human cell type that relies mainly on SLC19A1, according to search summaries. That would limit the clinical weight of branch 4e.

---

## 7. Anatomical structures affected

- **Primary organs:**
  - UBERON:0002371 (bone marrow); UBERON:0000178 (blood) — hematologic
  - Immune system
  - UBERON:0003729 (mouth mucosa); UBERON:0002108 (small intestine) — gastrointestinal
  - UBERON:0000955 (brain) — nervous system
- **Secondary organs (mouse data):** In Rfc1-null mice, also UBERON:0002107 (liver) (fetal hematopoiesis) and UBERON:0002113 (kidney) (tubule development) (PMID 11266438).
- **Barrier sites:** UBERON:0001886 (choroid plexus) (CSF folate delivery) and UBERON:0001987 (placenta) (fetal folate supply; inferred from embryonic lethality in mice).
- **Skin:** UBERON:0002097 (skin of body) (skin infections; hair changes).
- **Cells:** See section 6.
- **Subcellular:** GO:0005886 (plasma membrane).
- **Lateralization:** Systemic and bilateral.

---

## 8. Temporal development

- **Onset:**
  - Severe genotypes: congenital or neonatal to early infancy. GeneReviews says signs "may be present at or shortly after birth", reflecting folate deficiency in utero.
  - Mild genotypes: childhood or adult-onset anemia, often triggered by dietary folate deficiency.
- **Course:**
  - Chronic and lifelong.
  - Hematologic and immune findings relapse when folate stops (recurrent anemia in Svaton 2020) and remit with treatment.
  - Neurological damage may be permanent.
- **Critical window:** Fetal life and the first years of brain development. Early diagnosis, ideally testing at-risk siblings at birth, prevents irreversible neurodevelopmental injury (GeneReviews).
- **Staging:** No formal staging system exists.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive (HP:0000007). Recurrence risk is 25% for siblings; 50% of siblings are carriers (GeneReviews).
- **Penetrance and expressivity:** Depend on the variant and modified by folate status. Expressivity is variable, from neonatal multisystem disease to isolated late anemia. No anticipation and no germline mosaicism have been reported.
- **Prevalence:** Not established. About 5 to 7 published patients worldwide. GeneReviews says prevalence is likely underestimated, because mild variants go unrecognized and complete loss probably causes undiagnosed embryonic loss (Rfc1-null mice die in utero).
- **Populations:**
  - p.G348R was found in Turkish cousins (Gök 2023) and in the Toronto-reported patient (Shiraishi 2023), who was distantly related to them per the EGA record.
  - p.F212del was found in a patient reported from Czechia (Svaton 2020).
  - Consanguinity plays a role. Too few cases exist to estimate a sex ratio; the known patients include both sexes.
- **Carrier frequency:** Not established. p.G348R is absent from gnomAD (PanelApp).

---

## 10. Diagnostics

GeneReviews states there are no consensus clinical criteria.

**Laboratory**
- **Blood:** CBC, which typically shows megaloblastic anemia ± leukopenia or thrombocytopenia. Serum folate is normal, and **RBC folate is low**.
- **Total homocysteine:** raised.
- **Immunoglobulins:** low.
- **Lymphocyte subsets and T-cell proliferation:** reduced.
- **CSF folate (5-methylTHF):** low. Age-specific reference values are about 100 nmol/L in infants up to age 2, about 75 nmol/L by age 5, and about 65 nmol/L by age 19.
- **Bone marrow:** examination if there is pancytopenia.
- **Exclusions:** B12 deficiency and nutritional or intestinal folate deficiency must be ruled out.

**Imaging and electrophysiology**
- Brain MRI: delayed myelination, cerebral or cerebellar calcifications.
- EEG if seizures are suspected.

**Genetic testing**
- Single-gene SLC19A1 sequencing, a multigene panel (primary immunodeficiency, anemia or folate panels), or exome/genome sequencing.
- Gene-targeted deletion/duplication analysis is optional; none have been reported.
- PanelApp includes SLC19A1 on its primary immunodeficiency and rare anaemia panels.
- Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.

**Differential diagnosis (GeneReviews)**

| Condition (gene) | How it differs from SLC19A1-FTD |
|---|---|
| Hereditary folate malabsorption (SLC46A1) | Blood and CSF folate are both very low |
| FOLR1 cerebral folate transport deficiency | Low CSF folate, but normal blood counts |
| DHFR deficiency | Responds to reduced folates, not folic acid |
| MTHFD1 deficiency (combined immunodeficiency and megaloblastic anemia) | — |
| MTHFS, FTCD, MTHFR, MTR/MTRR (cblG/cblE) | MTR/MTRR forms respond to cobalamin |
| Severe combined immunodeficiency (ADA, IL2RG, RAG1/2, JAK3, PRKDC and others) | — |
| Nutritional, malabsorptive or B12-related megaloblastic anemia | Acquired causes to be excluded |

**Screening:** No newborn screening exists. GeneReviews recommends testing at-risk siblings immediately after birth.

---

## 11. Outcome and prognosis

- **Mortality:** Two untreated siblings died early, before diagnosis (GeneReviews). There are no survival statistics.
- **With treatment:**
  - Hematologic, immune and gut findings are expected to correct "rapidly".
  - The Gök cousins "benefited from folinic acid supplementation" (PMID 36517554).
  - The Svaton patient's anemia and hyperhomocysteinemia persisted on parenteral cobalamin and resolved with folate (search summary of PMID 32276275).
- **Residual morbidity:** Cognitive and neurological deficits may persist, depending on severity, time to diagnosis and how adequate CSF folate is.
- **Prognostic factors:** Residual RFC function of the variant; age at diagnosis; achieving normal CSF folate.
- **Not available:** Quality-of-life instrument data and prognostic biomarkers beyond CSF folate.

---

## 12. Treatment

All recommendations are from GeneReviews and extrapolated from other folate transport disorders. No guidelines or trials exist.

**Targeted folate therapy**

| Agent | Starting dose | Notes |
|---|---|---|
| Folinic acid / leucovorin — NCIT:C607 (Leucovorin Calcium) | Oral 2.5–5.0 mg/kg/day | Racemic, so half the dose is the active isomer. The major folate used in these conditions. If CSF monitoring is not possible, a starting dose of 40–50 mg/day, as used in hereditary folate malabsorption, is suggested |
| 5-methylTHF / levomefolate — NCIT:C87335 (Levomefolate Calcium); NCIT:C107240 (L-methylfolate) | Oral 1.5–3.0 mg/kg/day | Fully active isomer |

- **Treatment goal:** supranormal blood folate and normal CSF folate. Correcting blood counts and immunoglobulins "does not ensure adequate brain folate delivery".
- **IV folinic acid:** used in the AAN 2025 siblings (preliminary report).
- **Avoid NCIT:C510 (Folic Acid).** GeneReviews: "Folic acid is NOT recommended because it is a poor substrate for RFC".

**Pharmacogenomics and contraindications**
- Avoid NCIT:C642 (Methotrexate) for cancer: "Methotrexate should not be used to treat cancer or leukemia in individuals with SLC19A1-FTD" (PMID 40811598).
- Pemetrexed is acceptable because it is transported by PCFT.
- Avoid sustained salicylates and other RFC-inhibiting anions.
- In pregnancy with an affected fetus, use 5-methylTHF or 5-formylTHF rather than folic acid.

**Supportive care**
- Red-cell transfusion for severe anemia at presentation (no NCIT term found).
- Infection management.
- NCIT:C572 (Immunoglobulin) replacement is conceivable before folate correction, but no source documents its use.
- Seizure management.
- Developmental therapies: early intervention, physical, occupational, speech and feeding therapy, augmentative and alternative communication.

**Not applicable or not reported**
- NCIT:C15431 (Hematopoietic Cell Transplantation) has not been reported or needed, since the defect is folate-correctable.
- There is no gene therapy, RNA therapy, surgery or clinical trial (no NCT IDs found).

**Monitoring (GeneReviews Table 6)**

| Test | Frequency |
|---|---|
| Serum folate, RBC folate, total homocysteine, CBC | Every 3 months for 2 years once corrected, then every 6 months |
| CSF folate | Until above age-normal levels, then periodically for 5 years |
| Neurological exam | Every 6 months for at least 5 years |
| Brain MRI | If neurological signs progress |

---

## 13. Prevention

- **Primary prevention:** Carrier testing, prenatal diagnosis (chorionic villus sampling or amniocentesis) and preimplantation testing once the familial variants are known. NCIT:C15240 (Genetic Counseling).
- **Secondary prevention:** Molecular testing of at-risk newborn siblings at birth. If that is not possible, check CBC, serum and RBC folate, homocysteine and immunoglobulins. Start reduced folates early.
- **Tertiary prevention:** Lifelong reduced-folate therapy with CSF-guided dosing, and avoidance of methotrexate, folic acid and RFC-inhibiting drugs.
- **Not applicable:** Vaccines and public-health measures. Ensuring adequate dietary folate reduces the risk of unmasking mild genotypes.

---

## 14. Other species and natural disease

- **Naturally occurring animal disease:** None found. I did not search OMIA.
- **Orthologs and conservation:** The mouse ortholog is Slc19a1, also called Rfc1, in NCBITaxon:10090 (Mus musculus). The zebrafish ortholog is slc19a1 in NCBITaxon:7955 (Danio rerio) (ZFIN ZDB-GENE-110401-1, https://zfin.org/ZDB-GENE-110401-1). RFC function is conserved across vertebrates.
- **Zoonotic potential:** None.

---

## 15. Model organisms

| Model | Key findings | Reference |
|---|---|---|
| **Rfc1/Slc19a1-null mouse** (MGI allele MGI:2679677) | "RFC1-null embryos died in utero before embryonic day 9.5". With 1 mg/day subcutaneous folic acid to heterozygous dams, about 10% were born alive but died within 12 days. Pups lacked erythropoiesis in bone marrow, spleen and liver, with lymphoid depletion of thymus and splenic white pulp and impaired development of renal and seminiferous tubules. Recapitulates the hematopoietic and lymphoid failure of human disease | Zhao 2001, J Biol Chem, PMID 11266438 |
| Same knockout, dose–response | "Without maternal folate supplementation, RFC1 nullizygous embryos die shortly postimplantation". At 25 mg/kg/day, survival to E9.5–10.5 with absent erythropoiesis, neural tube and limb defects, and failed chorioallantoic fusion. At 50 mg/kg/day, 22% survive to E18.5 with eyelid, lung, heart and skin malformations (search summaries) | Gelineau-van Waes 2008, Birth Defects Res A, PMID 18383508 |
| Knockout embryo transcriptome | Altered cubilin–megalin endocytic receptor genes at E9.5 | PMID 18400109 |
| Humanized mouse | Endogenous gene inactivated and human RFC introduced; useful for testing human variants and antifolates | Patterson 2008, Mol Genet Metab, PMID 17983788 |
| Zebrafish slc19a1 loss of function | RFC1 regulates expansion of neural progenitors in the developing cerebellum. Relevant to the neurological branch | Nobilleau 2025, Nat Commun, PMID 40595562 |
| Mouse siRNA knockdown (acquired) | Rfc1 needed for inner blood–retinal barrier integrity | Gurler 2023, PMID 37328777 |
| Cell models | CRISPR knockout or CRISPRi in U937 and THP-1 cells (cGAMP import); patient-variant cell lines (methotrexate resistance) | PMIDs 31126740, 31511694, 32276275 |

**Model limitations**
- Complete knockout is more severe than the hypomorphic human alleles and is embryonic lethal.
- Mouse folate physiology and dietary folic acid content differ from humans.
- No knock-in model of a patient variant (e.g., p.G348R) was found.
- The relevance of the cGAMP–STING branch in vivo is untested.

---

## Key references

| PMID | Reference | Content |
|---|---|---|
| 40811598 | Goldman ID. SLC19A1-Related Folate Transport Deficiency. GeneReviews, 2025 | Disease synthesis |
| 36517554 | Gök V et al. Genes Immun 2023;24:12–20 | p.G348R; folinic acid response |
| 36745868 | Shiraishi A … Roifman CM. Blood 2023;141:3226–3230 | Novel IMD; abstract not read |
| 32276275 | Svaton M … Kozich V. Blood 2020;135:2427–2431 | p.F212del; recurrent megaloblastic anemia |
| 11266438 | Zhao R … Goldman ID. J Biol Chem 2001;276:10224–8 | Rfc1-null mouse |
| 18383508 | Gelineau-van Waes J et al. 2008 | Embryonic development in the RFC knockout |
| 18400109 | Gelineau-van Waes J et al. BMC Genomics 2008 | Knockout embryo microarray |
| 17983788 | Patterson D et al. Mol Genet Metab 2008 | Humanized RFC mouse |
| 40595562 | Nobilleau F et al. Nat Commun 2025 | Zebrafish cerebellum |
| 31511694 | Luteijn RD … Raulet DH. Nature 2019;573:434–438 | Cyclic-dinucleotide transport |
| 31126740 | Ritchie C et al. Mol Cell 2019;75 | cGAMP import |
| 36265513 | Zhang Q … Gao P. Nature 2022;612:170–176 | Cryo-EM structure |
| 40175380 | Zhang Q et al. Nat Commun 2025 | Outward-open structures |
| 37328777 | Gurler G et al. 2023 | Blood–retinal barrier |
| 23593147 | 2013 meta-analysis | Folate-pathway variants and neural tube defects |

**Web sources:** [GeneReviews NBK617054](https://www.ncbi.nlm.nih.gov/books/NBK617054/) · [OMIM 600424](https://omim.org/entry/600424) · [MedGen 440842](https://www.ncbi.nlm.nih.gov/medgen/440842) · [PanelApp PID](https://panelapp.genomicsengland.co.uk/panels/398/gene/SLC19A1/) · [PanelApp Rare anaemia](https://panelapp.genomicsengland.co.uk/panels/518/gene/SLC19A1/) · [KEGG H02699](https://www.kegg.jp/entry/H02699) · [EGA EGAS50000000356](https://ega-archive.org/studies/EGAS50000000356) · [Gök 2023 PDF](https://www.nature.com/articles/s41435-022-00191-7.pdf) · [Nature 2022 structure](https://www.nature.com/articles/s41586-022-05452-z) · [MGI allele](https://informatics.jax.org/allele/MGI:2679677) · [AAN 2025 abstract](https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-004087.html) · [ZFIN slc19a1](https://zfin.org/ZDB-GENE-110401-1) · [genebe SLC19A1](https://genebe.net/gene/hg38/SLC19A1)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 40 |
| On topic | 22 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.21203/rs.3.rs-5383891/v1` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41435-022-00191-7` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1038/s41586-019-1553-0` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:36517554` *(abstract only)*: "benefited from folinic acid supplementation"
  - closest text in source: "Patients were treated with and benefited from folinic acid"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 93 |
| Resolved | 83 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 9 |
| Terms whose name was checked | 79 |
| Terms named correctly | 69 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 10 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001888` (2 mentions) - the report calls it "Lymphopenia", "Decreased total lymphocyte count"; HP calls it **Decreased total lymphocyte count**, and lists "Lymphopenia" among its other names
- `HP:0001875` (2 mentions) - the report calls it "Neutropenia"; HP calls it **Decreased total neutrophil count**, and lists "Neutropenia" among its other names
- `HP:0004313` (2 mentions) - the report calls it "Hypogammaglobulinemia", "Decreased circulating immunoglobulin concentration"; HP calls it **Decreased circulating immunoglobulin concentration**, and lists "Hypogammaglobulinemia" among its other names
- `HP:0001892` (2 mentions) - the report calls it "Abnormal bleeding (fallback)", "Abnormal bleeding"; HP calls it **Abnormal bleeding**
- `HP:0031402` (2 mentions) - the report calls it "Impaired T cell proliferation"; HP calls it **Decreased antigen-specific T cell proliferation**, and lists "Impaired activated T cell proliferation" among its other names
- `UBERON:0003729` (2 mentions) - the report calls it "oral mucosa", "mouth mucosa"; UBERON calls it **mouth mucosa**, and lists "oral mucosa" among its other names
- `CHEBI:15640` (2 mentions) - the report calls it "folinic acid", "5-formyltetrahydrofolic acid"; CHEBI calls it **5-formyltetrahydrofolic acid**, and lists "Folinic acid" among its other names
- `CHEBI:136009` (1 mention) - the report calls it "levomefolic acid"; CHEBI calls it **(6S)-5-methyltetrahydrofolic acid**, and lists "levomefolic acid" among its other names
- `CHEBI:9533` (2 mentions) - the report calls it "thiamine monophosphate"; CHEBI calls it **thiamine(1+) monophosphate**, and lists "thiamine monophosphate" among its other names
- `NCIT:C572` (2 mentions) - the report calls it "Immunoglobulin (IVIG)", "Immunoglobulin"; NCIT calls it **Immunoglobulin**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001888` - called "Lymphopenia", "Decreased total lymphocyte count"
- `HP:0004313` - called "Hypogammaglobulinemia", "Decreased circulating immunoglobulin concentration"
- `HP:0001892` - called "Abnormal bleeding (fallback)", "Abnormal bleeding"
- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** Autosomal recessive"
- `UBERON:0003729` - called "oral mucosa", "mouth mucosa"
- `CHEBI:15640` - called "folinic acid", "5-formyltetrahydrofolic acid"
- `NCIT:C572` - called "Immunoglobulin (IVIG)", "Immunoglobulin"
- `NCIT:C15431` - called "Hematopoietic Stem Cell Transplantation", "Hematopoietic Cell Transplantation"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620603` (3 mentions)
- `DOID:0061080` (5 mentions), reported as "Disease Ontology"
- `MEDGEN:1848890` (1 mention)
- `EXT_ID:36745868` (2 mentions)
- `EXT_ID:32276275` (2 mentions)
- `EXT_ID:11266438` (2 mentions)
- `EXT_ID:31511694` (2 mentions)
- `OMIM:601775` (1 mention)
- `MGI:2679677` (3 mentions)

83 of 93 terms resolved to a current term; the rest could not be looked up either way.