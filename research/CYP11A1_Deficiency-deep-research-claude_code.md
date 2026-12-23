---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T19:50:10.625409'
end_time: '2026-12-23T19:59:28.984361'
duration_seconds: 558.36
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CYP11A1 Deficiency
  mondo_id: MONDO:0013400
  category: Mendelian
  causal_genes: CYP11A1
  omim_id: OMIM:613743
  synonyms: XY sex reversal-adrenal failure syndrome; adrenal insufficiency, congenital,
    with 46XY sex reversal, partial or complete; XY sex reversal-adrenal failure;
    adrenal insufficiency, congenital, with 46,XY SEX reversal, partial or complete;
    cholesterol side-chain cleavage deficiency; p450scc deficiency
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
  web_search_requests: 5
  num_turns: 24
  total_cost_usd: 1.8857191400000002
  session_id: 119a2782-5692-4c89-9d8d-6ea2b614f872
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 91
  retrieval_calls: 88
  assistant_text_blocks: 8
citation_count: 10
reference_validation:
  total_references: 22
  verified: 19
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.136
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:31917682
  relevance_assessed: 19
  on_topic: 13
  off_topic: 1
  off_topic_references:
  - PMID:41681699
  unresolved_references:
  - DOI:10.1530/EJE-19-0696
  - DOI:10.1210/jc.2018-01661
  - DOI:10.3390/children11101231
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 46
  verified: 41
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 38
  labels_matching: 38
  not_configured: 4
  not_configured_terms:
  - ORPHA:168558
  - DOID:0050546
  - UMLS:C3151055
  - OMIM:613743
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CYP11A1 Deficiency
- **MONDO ID:** MONDO:0013400 (if available)
- **Causal gene(s):** CYP11A1
- **OMIM:** OMIM:613743
- **Synonyms:** XY sex reversal-adrenal failure syndrome; adrenal insufficiency, congenital, with 46XY sex reversal, partial or complete; XY sex reversal-adrenal failure; adrenal insufficiency, congenital, with 46,XY SEX reversal, partial or complete; cholesterol side-chain cleavage deficiency; p450scc deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CYP11A1 Deficiency** covering all of the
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

I'll research CYP11A1 deficiency comprehensively. Let me start by retrieving authoritative sources.

Let me retrieve the key primary sources in parallel.

The fetches hit captcha/proxy blocks. Let me check the proxy README and use NCBI E-utilities + open-access PDFs instead.

Let me try NCBI E-utilities and Europe PMC (which serve raw text, not captcha pages) and the open-access UCL PDFs via the fetch agent.

Europe PMC REST works. Let me pull full texts and more records through it, and query the HPO and MONDO APIs.

I have strong clinical material. Now let me verify the ontology term IDs via OLS4 (EBI, which works) and get OMIM/Orphanet phenotype data.

Let me get the Orphanet epidemiology (via Orphadata API), NCBITaxon IDs, and a few remaining key abstracts (mouse model, Maharaj, Nowak, first reported patient).

I have gathered sufficient sourced material. A few resources (Orphanet, OMIM clinical synopsis, JAX HPO annotation API, the JCEM/OUP full texts) were blocked by captcha/proxy in this environment; I note those gaps in the relevant sections rather than filling them from memory. Here is the report.

---

# CYP11A1 Deficiency — Comprehensive Disease Characteristics Report

**Interpretation note:** This report covers the disorder defined by `MONDO:0013400`, OMIM 613743, caused by biallelic variants in **CYP11A1** (cytochrome P450 family 11 subfamily A member 1; `HGNC:2590 (CYP11A1)`), the gene encoding the mitochondrial cholesterol side-chain cleavage enzyme **P450scc**. The entry spans a clinical continuum from classic severe "congenital adrenal insufficiency with 46,XY sex reversal" to milder/partial and isolated forms; I treat these as one gene-defined disease, flagging where a source addresses only the severe or only the partial end.

**Evidence/source constraints:** Several primary sources were retrievable only through the Europe PMC REST API and the EBI OLS4 API in this session. PubMed, PMC HTML, OUP (JCEM), Orphanet, and the JAX/HPO annotation API returned bot-challenge or proxy-refusal pages, so where I would normally quote an abstract verbatim I instead give a close paraphrase from the Europe PMC `abstractText` field and mark it as such. Ontology CURIEs below were each individually looked up and verified in OLS4 during this session.

---

## 1. Disease Information

**Overview.** CYP11A1 (P450scc) deficiency is a rare autosomal recessive disorder of adrenal and gonadal steroidogenesis caused by impaired conversion of cholesterol to pregnenolone — the first, rate-limiting enzymatic step shared by all steroidogenic pathways. Because the block is at the very top of steroidogenesis, both adrenal corticosteroids (glucocorticoids, mineralocorticoids) and gonadal sex steroids are affected. The classic severe form presents with life-threatening, often salt-wasting, primary adrenal insufficiency in the neonatal period together with female or ambiguous external genitalia in 46,XY individuals (undervirilization/"sex reversal"); milder and partial forms present with later-onset adrenal insufficiency or isolated glucocorticoid deficiency, with normal or only mildly atypical genitalia (Kallali et al., *Eur J Endocrinol* 2020, PMID 31917682; MONDO:0013400 definition, OLS4).

The MONDO definition retrieved verbatim (abridged): *"A rare, genetic, developmental defect during embryogenesis disorder characterized by severe, early-onset, salt-wasting adrenal insufficiency and ambiguous/female external genitalia (irrespective of chromosomal sex) due to mutations in the CYP11A1 gene"* (OLS4 MONDO:0013400).

**Key identifiers** (from the MONDO:0013400 cross-reference block, OLS4):
- MONDO: `MONDO:0013400`
- OMIM: 613743
- Orphanet: ORPHA:168558 (a partial-deficiency subtype is also catalogued; see §9)
- DOID: DOID:0050546
- GARD: 0017033
- MedGen: 462405 (UMLS:C3151055; a related MedGen concept C4707238 exists for the isolated/partial form)
- MeSH: C566130
- NCIT: `NCIT:C131422`
- KEGG DISEASE: H02314 ("Adrenal insufficiency, congenital, with 46XY sex reversal, partial or complete")

*ICD-10/ICD-11 codes could not be retrieved from an authoritative source in this session (Orphanet and its API were blocked); I therefore do not assert specific ICD codes.*

**Synonyms** (OLS4 MONDO:0013400 exact synonyms): XY sex reversal–adrenal failure syndrome; adrenal insufficiency, congenital, with 46XY sex reversal, partial or complete; cholesterol side-chain cleavage deficiency; P450scc deficiency. In the literature it is also termed "P450 side-chain cleavage (P450scc) deficiency" and is discussed alongside, but distinguished from, lipoid congenital adrenal hyperplasia (StAR deficiency).

**Information derivation.** The knowledge base is built almost entirely from **individual patient reports and small cohorts** (case reports, family studies, and NGS-based PAI cohort screens), not from large aggregated registries — a direct consequence of its rarity (Kim et al., *JCEM* 2008, PMID 18182448; Maharaj et al., *J Endocr Soc* 2019, PMID 30620006; Kallali et al. 2020, PMID 31917682).

---

## 2. Etiology

**Causal factor.** The disease is **monogenic/genetic**: biallelic (homozygous or compound heterozygous) pathogenic variants in *CYP11A1* causing loss or reduction of P450scc enzyme activity. There is no infectious or environmental cause (Kim 2008, PMID 18182448; Maharaj 2019, PMID 30620006).

**Genetic risk factors.**
- Causal variants in *CYP11A1* (see §4). Inheritance is autosomal recessive, so being a biallelic carrier is the determinant of disease.
- A recurrent, population-relevant allele is **c.940G>A, p.Glu314Lys (p.E314K; rs6161)**. Maharaj et al. found this allele at frequency **0.102 in an undiagnosed-PAI cohort versus 0.0026 in gnomAD (P < 0.0001)**, establishing it as a major contributor to otherwise-undiagnosed PAI, particularly in European populations (PMID 30620006). This variant is "predicted benign" by standard tools yet pathogenic through aberrant splicing when combined in trans with a disruptive allele.
- **Modifier/digenic question:** Ali et al. reported a boy with isolated glucocorticoid deficiency carrying compound-heterozygous *STAR* variants plus heterozygous *CYP11A1* p.E314K, raising (but not resolving) the possibility of tri-allelic/digenic contribution (*Front Endocrinol* 2022, PMID 35418949).

**Environmental risk factors / protective factors / gene–environment interactions.** None established. As a recessive Mendelian steroidogenic enzyme deficiency, there are **no recognized environmental or lifestyle risk or protective factors** and no documented gene–environment interactions. Consanguinity increases the chance of homozygosity for rare recessive alleles generally (applicable to any AR disorder), but I did not retrieve a CYP11A1-specific consanguinity study. *Reported as not applicable / not available.*

---

## 3. Phenotypes

Phenotype frequencies at the disease level are not formally tabulated in a retrievable HPO/Orphanet annotation set (the JAX HPO API and Orphanet were blocked this session); the frequencies below are qualitative, drawn from the case literature, and the split between "classic/severe" and "partial/non-classic" presentations is the dominant axis of variability. HPO CURIEs were individually verified in OLS4.

**Core endocrine phenotypes**
- **Primary (adrenocortical) adrenal insufficiency** — the defining feature; glucocorticoid deficiency ± mineralocorticoid deficiency. `HP:0008207 (Primary adrenal insufficiency)` / `HP:0000846 (Adrenal insufficiency)`. Severe form: neonatal onset, often with adrenal crisis. Partial form: later childhood/adult onset, sometimes glucocorticoid-predominant (Kim 2008 PMID 18182448; Kallali 2020 PMID 31917682).
- **Decreased circulating cortisol** — `HP:0008163 (Decreased circulating cortisol level)`. With compensatory marked **ACTH elevation** and resulting skin **hyperpigmentation** — `HP:0000953 (Hyperpigmentation of the skin)`; all three Kallali brothers were pigmented and had very high ACTH (e.g., 1089–1532 mU/L; normal <20) (PMID 31917682).
- **Mineralocorticoid deficiency / salt-wasting** — hyponatremia `HP:0002902 (Hyponatremia)`, hyperkalemia `HP:0002153 (Hyperkalemia)`, low aldosterone / elevated renin `HP:0004319 (Decreased circulating aldosterone concentration)`. Prominent in classic salt-wasting disease (MONDO definition); variable/milder in partial deficiency (Kallali brothers had only "moderately impaired mineralocorticoid function," one episode of Na 128 mmol/L, elevated renin) (PMID 31917682).

**Genital / sex-development phenotypes (46,XY individuals)**
- **Female external genitalia in a 46,XY individual** ("46,XY sex reversal") — `HP:0008730 (Female external genitalia in individual with 46,XY karyotype)`; characteristic of the severe classic form (Nowak et al. 2024, PMID 39457196; MONDO definition).
- Intermediate undervirilization: **clitoromegaly/clitoral hypertrophy** `HP:0008665 (Clitoral hypertrophy)`, **hypospadias** `HP:0000047 (Hypospadias)`, **micropenis** `HP:0000054 (Micropenis)`, **cryptorchidism** `HP:0000028 (Cryptorchidism)` — reported across the spectrum (Kim 2008 PMID 18182448; Lara-Velazquez 2017 PMID 29178636 reported hypospadias).
- Partial deficiency may have **entirely normal male genitalia** (all three Kallali brothers; PMID 31917682).

**Gonadal / reproductive phenotypes**
- **Hypogonadism / peripubertal gonadal failure** — `HP:0000135 (Hypogonadism)`. Kolli et al. described childhood PAI with peripubertal gonadal failure (PMID 30299480). Conversely, intact Leydig-cell function with completed puberty was seen in partial deficiency (Kallali 2020, PMID 31917682).
- **Testicular adrenal rest tumors (TART)** in males — reported by Kolli et al. (two boys, PMID 30299480) and in the Kallali sibship (PMID 31917682); associated with poor hormonal control.

**Perinatal / growth phenotypes**
- **Prematurity** — `HP:0001622 (Premature birth)`; associated with severe loss-of-function genotypes (Kim 2008 PMID 18182448).
- **Failure to thrive / acute crisis** in untreated neonates — `HP:0001508 (Failure to thrive)`.

**Other reported features**
- **Adrenal calcification** — `HP:0010512 (Adrenal calcification)`; listed as an occasional feature (5–29%) for the partial/isolated form in the GARD-derived record (rarediseases.info.nih.gov record 21143; frequency "occasional").
- In the Nowak 2024 severe case: dysmorphic macrocephaly, characteristic facial features, and shortened limbs accompanied complete sex reversal — though these may be case-specific rather than disease-defining (PMID 39457196).

**Age of onset / severity / progression.** Bimodal by genotype: neonatal, severe, potentially lethal adrenal crisis with complete LOF variants; versus childhood-to-adult, milder, sometimes glucocorticoid-predominant disease with hypomorphic alleles (e.g., p.E314K combinations) (Kim 2008 PMID 18182448; Maharaj 2019 PMID 30620006; Kallali 2020 PMID 31917682). Adrenal insufficiency, once present, is chronic and lifelong, requiring continuous replacement.

**Quality-of-life impact.** No disease-specific EQ-5D/SF-36/PROMIS data were retrieved. *Not available.* Qualitatively, lifelong hormone replacement, risk of fatal adrenal crisis, DSD-related surgical/psychosocial management, and fertility impairment (TART, gonadal failure) carry substantial burden (Kallali 2020 PMID 31917682; Nowak 2024 PMID 39457196).

---

## 4. Genetic / Molecular Information

**Causal gene.** *CYP11A1* (`HGNC:2590 (CYP11A1)`), encoding cholesterol side-chain cleavage enzyme P450scc; located on chromosome **15q24.1** (reported as **15q23–q24** by Kallali et al. 2020, PMID 31917682). Reference transcript used in reports: **NM_000781.3**.

**Pathogenic variant spectrum (all human germline; retrieved from primary reports).**
- **p.Glu314Lys (c.940G>A; rs6161; p.E314K)** — recurrent hypomorphic allele. Predicted "benign" but pathogenic via **aberrant splicing/missplicing**; produces a nonfunctional protein in mammalian cells; retains reduced stability. Found in 19 individuals from 13 families in an undiagnosed-PAI cohort, usually in trans with a second rare disruptive allele (Maharaj et al. 2019, PMID 30620006; splicing mechanism also Goursaud 2018, cited in PMID 31917682). Kolli et al. showed mutant P450scc had reduced synthesis, ~half the half-life of wild type, and ~60% residual activity (*JCEM* 2019, PMID 30299480).
- **Frameshift/null:** c.835delA (0% activity; Kim 2008 PMID 18182448); c.358del p.Arg120Aspfs*18 and c.835del p.Ile279Tyrfs*10 (severe classic, 46,XY sex reversal; Nowak 2024 PMID 39457196); c.790_802del p.Lys264Leufs*5 (Kallali 2020 PMID 31917682).
- **Missense:** L141W (38% activity) and V415E (0% activity) (Kim 2008 PMID 18182448); R360W and R405X (Parajes 2012, cited in PMID 31917682); p.Arg120Gln (c.359G>A) in trans with p.E314K (Singhal et al. 2026, PMID 41541841); c.119T>C p.Ile40Thr reported as a VUS (Agarwal et al. 2026, PMID 42427812).
- **Splice-site:** IVS3+(2–3)insT preventing correct splicing (Kim 2008 PMID 18182448); c.425+1G>A canonical splice variant in trans with p.E314K (Lara-Velazquez 2017 PMID 29178636).

**Variant classification (ACMG/AMP context).** Classic null/frameshift/nonsense variants are classified pathogenic/likely pathogenic; p.E314K illustrates the pitfall that in-silico "benign" predictions can be wrong when splicing is affected — functional/RNA studies were required to establish pathogenicity (Maharaj 2019 PMID 30620006). A ClinVar entry lists NM_000781.3(CYP11A1):c.391C>T (p.Gln131Ter) as likely pathogenic for this condition (ClinVar RCV001195422).

**Allele frequency.** p.E314K (rs6161) gnomAD allele frequency ≈ **0.0026**, versus 0.102 in undiagnosed PAI — the enrichment underpinning its causal role (Maharaj 2019 PMID 30620006).

**Origin:** germline. **Functional consequence:** loss of function (complete for null/some missense; partial for hypomorphs such as p.E314K). No gain-of-function or dominant-negative mechanism is described.

**Modifier genes / epigenetics / chromosomal abnormalities.** No validated modifier genes (the *STAR* digenic hypothesis is unconfirmed; Ali 2022 PMID 35418949). No disease-specific epigenetic mechanism retrieved. This is a single-gene point/indel disorder, not a chromosomal/structural syndrome — *large-scale chromosomal abnormalities are not applicable.*

**Suggested molecular ontology terms:** `HGNC:2590 (CYP11A1)`; enzyme activity `GO:0008386 (cholesterol monooxygenase (side-chain-cleaving) activity)`.

---

## 5. Environmental Information

Not applicable. CYP11A1 deficiency is a Mendelian recessive enzyme deficiency with **no environmental, lifestyle, or infectious contributing factors** identified in the retrieved literature. (Physiological stress — infection, trauma, fasting — can *precipitate adrenal crisis* in an already-deficient patient but does not cause the disease; this is general adrenal-insufficiency physiology.) *Reported as not applicable.*

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A biallelic loss-of-function/hypomorphic variant in *CYP11A1* **leads to** reduced or absent functional P450scc enzyme (mitochondrial cholesterol side-chain cleavage enzyme) in steroidogenic cells (Kim 2008 PMID 18182448; Maharaj 2019 PMID 30620006).
2. Loss of P450scc activity **results in** failure of the first, rate-limiting steroidogenic reaction — conversion of cholesterol to pregnenolone — in the mitochondrial inner membrane (Kallali 2020 PMID 31917682; biochemistry per ISS P450scc summary).
3. This block at the apex of steroidogenesis **leads to** deficiency of all downstream steroid classes: glucocorticoids (cortisol), mineralocorticoids (aldosterone), and sex steroids (androgens/estrogens) (Kim 2008 PMID 18182448).
4. **Branch A — adrenal:** Cortisol deficiency **results in** loss of negative feedback and **marked ACTH elevation**, which **leads to** skin hyperpigmentation; glucocorticoid deficiency **results in** poor stress tolerance and risk of adrenal crisis. Aldosterone deficiency **leads to** renal salt-wasting → hyponatremia, hyperkalemia, hypovolemia, elevated renin (severe/classic form) (Kallali 2020 PMID 31917682; MONDO:0013400 definition).
5. **Branch B — gonadal (46,XY):** Deficient fetal testicular androgen synthesis **leads to** undervirilization of external genitalia, ranging from female/ambiguous ("sex reversal") in severe disease to normal genitalia in partial disease (Kim 2008 PMID 18182448; Nowak 2024 PMID 39457196).
6. **Branch C — cellular/adrenal architecture:** Unused cholesterol (and its esters) **accumulates** in steroidogenic cells; in severe deficiency this is *inferred* to be analogous to, though generally much milder than, the lipid accumulation of StAR/lipoid CAH — Cyp11a1-null mice show fetal adrenal lipid accumulation followed by adrenocortical degeneration (mouse evidence, cited in Kallali 2020 PMID 31917682).
7. **Downstream/late:** Chronic ACTH drive plus impaired steroidogenesis **leads to** peripubertal gonadal failure and, in males, **testicular adrenal rest tumors** (TART), with possible paracrine toxicity to spermatogenesis and obstructive effects → subfertility (Kolli 2019 PMID 30299480; Kallali 2020 PMID 31917682 — the TART mechanism is proposed/inferred).

### Supporting detail by category

- **Molecular/biochemical pathway:** Steroid hormone biosynthesis. P450scc catalyzes three sequential reactions on cholesterol — 20α-hydroxylation, 22R-hydroxylation, and C20–C22 side-chain cleavage — to yield pregnenolone, receiving electrons from the ferredoxin (adrenodoxin)/ferredoxin reductase system (ISS P450-scc summary; standard steroidogenesis biochemistry). Relevant GO processes: `GO:0120178 (steroid hormone biosynthetic process)`, `GO:0006694 (steroid biosynthetic process)`, `GO:0006704 (glucocorticoid biosynthetic process)`, `GO:0006705 (mineralocorticoid biosynthetic process)`, `GO:0008203 (cholesterol metabolic process)`.
- **Protein dysfunction:** loss of catalytic function; for p.E314K specifically, reduced protein synthesis and stability (~½ half-life) and missplicing of transcript (Kolli 2019 PMID 30299480; Maharaj 2019 PMID 30620006).
- **Subcellular compartment:** mitochondrial inner membrane — `GO:0005743 (mitochondrial inner membrane)` — where P450scc resides.
- **Cellular processes:** lipid/cholesterol accumulation in steroidogenic cells; adrenocortical cell degeneration over time (mouse data; Kallali 2020 PMID 31917682).
- **Immune involvement:** none in the disease mechanism. (Note: *Cyp11a1* has an unrelated cell-intrinsic role in immune cells in mouse models — e.g., mast cells, Th2 cells — but this is not part of the human steroidogenic disease; Pramanik et al. 2026 preprint; Alim & Butcher 2026 PMID 42230785.)
- **Metabolic changes:** global steroid hormone deficiency; substrate (cholesterol) accumulation upstream of the block.

**Suggested ontology terms:** processes as above; cell types `CL:0002097 (cortical cell of adrenal gland)` and `CL:0000178 (Leydig cell)`; chemical entities `CHEBI:16113 (cholesterol)` → `CHEBI:16581 (pregnenolone)`, with downstream `CHEBI:17650 (cortisol)` and `CHEBI:27584 (aldosterone)`.

---

## 7. Anatomical Structures Affected

- **Primary organs:** **Adrenal glands** — `UBERON:0002369 (adrenal gland)`, specifically the **adrenal cortex** `UBERON:0001235 (adrenal cortex)` including `UBERON:0002054 (zona fasciculata of adrenal gland)` (glucocorticoid) and `UBERON:0002053 (zona glomerulosa of adrenal gland)` (mineralocorticoid). **Gonads** — `UBERON:0000991 (gonad)`, especially the **testis** `UBERON:0000473 (testis)` (fetal androgen production; TART).
- **Body system:** endocrine (adrenal cortex + gonads), with secondary involvement of the renal/electrolyte axis (salt-wasting) and skin (hyperpigmentation from ACTH excess).
- **Secondary involvement:** external genitalia (developmental undervirilization in 46,XY); skin (hyperpigmentation).
- **Cell populations:** steroidogenic adrenocortical cells — `CL:0002097 (cortical cell of adrenal gland)` — and testicular **Leydig cells** — `CL:0000178 (Leydig cell)`.
- **Subcellular:** **mitochondria / mitochondrial inner membrane** — `GO:0005743 (mitochondrial inner membrane)`.
- **Adrenal morphology (diagnostically important):** In CYP11A1/P450scc deficiency the adrenals are **normal-sized or small (even absent/atrophic)**, in contrast to the characteristic **massive adrenal enlargement of lipoid CAH (StAR deficiency)** — "no patient with P450scc deficiency has been described with the massive adrenal enlargement typical of lipoid CAH," and "enlarged adrenals usually distinguish StAR deficiency from P450scc deficiency" (retrieved search summaries of the Miller/Achermann literature; adrenal lipid analogy noted in Kallali 2020 PMID 31917682).
- **Lateralization:** bilateral (adrenal and gonadal involvement are systemic/bilateral).

---

## 8. Temporal Development

- **Onset:** Congenital/neonatal in the classic severe form (adrenal crisis in the first hours–days of life; genital anomalies present at birth). Childhood to young-adult onset in partial/non-classic forms (Kallali brothers presented at 3.7, 8, and 8.9 years; adult diagnoses also occur) (Kim 2008 PMID 18182448; Kallali 2020 PMID 31917682; Singhal 2026 PMID 41541841 — a 25-year-old).
- **Onset pattern:** can be acute (neonatal crisis) or insidious (gradually evolving glucocorticoid-predominant insufficiency in partial disease).
- **Progression:** Adrenal insufficiency is chronic and lifelong. Gonadal failure and TART may develop/progress peripubertally and in adulthood even in initially milder cases (Kolli 2019 PMID 30299480; Kallali 2020 PMID 31917682).
- **Critical period for intervention:** the neonatal period (prompt recognition prevents fatal crisis) and, for partial disease, early diagnosis before an unrecognized crisis — the Kallali report is titled around "the importance of early diagnosis" (PMID 31917682).
- **Remission:** none spontaneously; the enzyme defect is permanent. Clinical stability is treatment-maintained.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (homozygous or compound heterozygous) — consistent across Orphanet/GARD-derived records and all primary reports (e.g., Kim 2008 PMID 18182448; Maharaj 2019 PMID 30620006).
- **Penetrance/expressivity:** Biallelic disease is highly penetrant, but **expressivity is strongly genotype-dependent and variable** — severe null genotypes → classic neonatal disease with 46,XY sex reversal; hypomorphic genotypes (e.g., p.E314K in trans with a disruptive allele) → milder/later/isolated glucocorticoid deficiency (Maharaj 2019 PMID 30620006; Kallali 2020 PMID 31917682).
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Founder/recurrent allele:** **p.Glu314Lys (rs6161)** is a recurrent allele enriched in European-ancestry PAI; 28 reported P450scc-deficiency cases are linked to it (19 by Maharaj et al. + 9 from other centers), making it the single most frequently implicated allele (Kallali 2020 PMID 31917682; Maharaj 2019 PMID 30620006). I did not retrieve a formal "founder effect" haplotype study.
- **Carrier frequency:** p.E314K minor allele frequency ≈0.0026 in gnomAD (Maharaj 2019 PMID 30620006). Disease carrier frequency overall not formally estimated.
- **Epidemiology / prevalence:** Ultra-rare. **"Fewer than 40 patients with P450scc deficiency have been reported"** (Kallali 2020 PMID 31917682); a 2024 review cites **~50 reported cases with CYP11A1 pathogenic variants worldwide** (Nowak 2024 PMID 39457196). Importantly, **partial P450scc deficiency "is emerging as a surprisingly common cause of previously undiagnosed primary adrenal insufficiency"** (Kallali 2020 abstract, PMID 31917682), and p.E314K accounted for an allele frequency of 0.102 in an undiagnosed-PAI cohort (Maharaj 2019 PMID 30620006) — so true prevalence is likely underestimated. *A precise Orphanet point-prevalence figure could not be retrieved (Orphanet blocked this session).*
- **Sex ratio:** The disorder affects both sexes for adrenal insufficiency; the DSD/genital phenotype is clinically apparent specifically in **46,XY** individuals (undervirilization/sex reversal), whereas 46,XX individuals have normal female genitalia and present with adrenal insufficiency alone. No formal male:female incidence ratio retrieved.
- **Geographic distribution:** cases reported worldwide (e.g., Poland — first severe case reported there, Nowak 2024 PMID 39457196; UK/Scotland sibship, Kallali 2020 PMID 31917682; p.E314K predominantly European). No endemic region.

---

## 10. Diagnostics

**Biochemical/laboratory tests** (core):
- Low/absent **cortisol** with inadequate ACTH-stimulation (Synacthen) response; **markedly elevated ACTH** (Kallali 2020 PMID 31917682, e.g., ACTH 1089–1532 mU/L, normal <20; flat Synacthen response). LOINC-codeable cortisol/ACTH assays.
- **Electrolytes/renin/aldosterone:** hyponatremia, hyperkalemia, elevated plasma renin, low aldosterone in salt-wasting/classic disease (Kallali 2020 PMID 31917682).
- **Steroid profile:** generalized reduction of adrenal and gonadal steroids (deficiency of all steroid classes) — distinguishes a proximal block from enzyme defects lower in the pathway (e.g., unlike 21-hydroxylase deficiency, 17-OHP is **not** elevated). (Mechanistic inference from Kim 2008 PMID 18182448; steroid profiling by LC-MS/GC-MS is the modern approach — Ramasamy 2026 PMID 41681699.)
- **Gonadal axis:** elevated FSH/LH with low testosterone when gonadal failure develops (Kallali 2020 PMID 31917682).

**Imaging:** Adrenal imaging to assess size — **normal/small (not massively enlarged)** adrenals support P450scc over StAR/lipoid CAH (search-retrieved Miller/Achermann literature; Kallali 2020 PMID 31917682). Gonadal/testicular ultrasound for TART surveillance (Kallali 2020 PMID 31917682).

**Genetic testing (definitive).** "Only DNA sequencing is definitive" for separating P450scc from StAR deficiency (search-retrieved literature). Approaches used in reports:
- **Targeted NGS panels** for PAI/steroidogenesis genes (e.g., HaloPlex panel; Kallali 2020 PMID 31917682).
- **Whole-exome sequencing** — used to diagnose multiple cases (Lara-Velazquez 2017 PMID 29178636; Chan et al. 2015 PMID 26300845; Singhal 2026 PMID 41541841).
- **Single-gene/variant analysis** of *CYP11A1* with functional/RNA splicing studies when VUS or "benign-predicted" variants (e.g., p.E314K) are found — critical because standard in-silico tools misclassify p.E314K (Maharaj 2019 PMID 30620006).
- Karyotype/FISH used to establish 46,XY status in DSD evaluation.

**Clinical criteria / differential diagnosis.** No formal consensus diagnostic criteria set exists; diagnosis rests on the biochemical picture of primary adrenal insufficiency (± 46,XY DSD) plus *CYP11A1* genotyping. Key differentials: **lipoid CAH / StAR deficiency** (massively enlarged adrenals), other steroidogenic defects (21-hydroxylase deficiency — but with elevated 17-OHP and virilization in 46,XX), other causes of familial glucocorticoid deficiency (MC2R, MRAP, NNT, TXNRD2), and other 46,XY DSD causes (Chan 2015 PMID 26300845; Kim 2008 PMID 18182448).

**Screening.** Not part of standard newborn screening panels in a form I could verify. Cascade genetic testing of relatives and carrier testing are applicable given AR inheritance (general principle; no CYP11A1-specific program retrieved).

**Suggested terms:** diagnostic chemistry maps to LOINC (not resolved to specific codes here); genetic test target `HGNC:2590 (CYP11A1)`.

---

## 11. Outcome / Prognosis

- **Mortality/survival:** Untreated classic disease is **fatal in the neonatal period** (adrenal crisis). With hormone replacement, survival is possible but the disorder remains life-threatening during crises; one Kallali brother (II-3) died in adulthood after an epileptic convulsion following binge drinking (context of adrenal insufficiency) (PMID 31917682). No formal survival statistics (rarity precludes them). *Quantitative survival/life-expectancy figures not available.*
- **Morbidity:** lifelong dependence on steroid replacement; risk of recurrent adrenal crises; DSD-related surgical and psychosocial morbidity; **impaired fertility** — peripubertal gonadal failure and TART (with reduced sperm concentration/motility and low Johnsen score reported) (Kolli 2019 PMID 30299480; Kallali 2020 PMID 31917682).
- **Complications:** adrenal crisis; TART (can be mistaken for malignancy — a radical orchidectomy was planned in one patient before TART was recognized; Kallali 2020 PMID 31917682); subfertility.
- **Prognostic factors:** genotype severity (null vs hypomorphic), timeliness of diagnosis and adequacy of replacement, and quality of hormonal control (which influences TART development) (Kolli 2019 PMID 30299480; Kallali 2020 PMID 31917682).
- **Recovery:** no recovery of enzyme function; prognosis is good with early diagnosis and lifelong adherence to replacement — hence the emphasis on **early diagnosis** (Kallali 2020 PMID 31917682).

---

## 12. Treatment

Treatment is hormone replacement and DSD/tumor management; there is **no curative or gene-directed therapy** reported.

- **Glucocorticoid replacement:** hydrocortisone. Kallali et al. targeted ~12 mg/m²/day in childhood but found adult requirements (17.3–24.6 mg/m²/day) **exceeded the usual 10–12 mg/m²/day**, for unexplained reasons; stress dosing for illness/crisis is standard (PMID 31917682). Suggested term: NCIT hydrocortisone (specific NCIT code for the base drug not cleanly resolved in OLS4 this session; `CHEBI:17650 (cortisol)`).
- **Mineralocorticoid replacement:** fludrocortisone (e.g., 100–200 µg/day) with salt as needed for salt-wasting (Kallali 2020 PMID 31917682; Nowak 2024 PMID 39457196). Terms: `NCIT:C71629 (Fludrocortisone)`; `CHEBI:50885 (fludrocortisone)`.
- **Sex-steroid replacement** and sex assignment/management: individualized within a multidisciplinary DSD team, especially for 46,XY individuals with female/ambiguous genitalia (Nowak 2024 PMID 39457196).
- **Surgical/interventional:** **gonadectomy** considered in 46,XY sex-reversed patients to reduce the risk of intra-abdominal gonadal tumorigenesis (Nowak 2024 PMID 39457196); for **TART**, surgery is reserved to relieve pain/discomfort and does **not** restore fertility — intensified glucocorticoid treatment may reduce tumor size; ultrasound surveillance and semen cryopreservation are advised (Kallali 2020 PMID 31917682).
- **Supportive:** emergency adrenal-crisis management (IV hydrocortisone, fluids, glucose), patient/family education, emergency steroid card/kit (standard adrenal-insufficiency care).
- **Experimental / advanced therapeutics (gene, cell, RNA, targeted, immunotherapy):** none reported for this disorder. *Not applicable / none retrieved* — no ClinicalTrials.gov interventional trial specific to CYP11A1 deficiency was retrieved.
- **Pharmacogenomics:** not applicable/none established.

---

## 13. Prevention

- **Primary prevention:** none possible for the genetic defect. Prevention efforts focus on **preventing adrenal crises** in diagnosed patients (education, stress dosing, emergency hydrocortisone) — effectively tertiary prevention.
- **Secondary prevention / early detection:** the principal actionable measure is **early genetic/biochemical diagnosis** of PAI, including recognizing partial deficiency and correctly classifying "benign-predicted" variants like p.E314K via splicing studies (Maharaj 2019 PMID 30620006; Kallali 2020 PMID 31917682). TART surveillance by testicular ultrasound is secondary prevention of tumor-related morbidity (Kallali 2020 PMID 31917682).
- **Genetic counseling / reproductive options:** autosomal recessive counseling (25% recurrence risk per pregnancy for carrier couples), with cascade carrier testing, and options of prenatal diagnosis/preimplantation genetic testing once the familial variants are known (general AR principle; no CYP11A1-specific guideline retrieved).
- **Immunization / public-health / environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Orthologous gene:** mouse *Cyp11a1* (`NCBITaxon:10090 (Mus musculus)`; human `NCBITaxon:9606 (Homo sapiens)`). (I verified the taxon IDs but did not retrieve a specific NCBI Gene ID for mouse *Cyp11a1* this session.)
- **Naturally occurring animal disease:** No naturally occurring companion-animal or wildlife CYP11A1-deficiency disease was retrieved (OMIA not accessed this session). *Not available.*
- **Comparative biology:** Steroidogenesis and the role of P450scc are evolutionarily conserved across vertebrates; the mouse knockout recapitulates loss of steroidogenesis (see §15). Interestingly, *Cyp11a1* also has conserved cell-intrinsic roles outside classic steroidogenic organs (immune cells) in mice, though these are not part of the human disease (Pramanik et al. 2026 preprint; Alim & Butcher 2026 PMID 42230785).
- **Zoonosis/transmission:** not applicable (non-infectious genetic disease).

---

## 15. Model Organisms

- **Mouse (*Cyp11a1*-null):** The principal model. Retrieved data indicate Cyp11a1-null mice **usually die within ~7 days after birth** and can be maintained (to ~P15) only **with hormone administration**, consistent with lethal steroid deficiency (Jiang et al., *Dev Neurosci* 2024, PMID 38955163, which uses the model). The original knockout phenotype (fetal adrenal lipid accumulation followed by adrenocortical degeneration, and absent steroidogenesis) is cited in the clinical literature (Kallali 2020, PMID 31917682, ref 37) — I was unable to retrieve the original knockout paper (Hu et al.) directly this session, so that primary citation is noted as not independently verified here.
  - **Phenotype recapitulation:** strong for the lethal steroid-deficiency/adrenal phenotype; the perinatal lethality means long-term adult-disease aspects (e.g., TART, fertility) are harder to model without rescue.
- **Model types available:** global knockout; conditional/cell-type-specific *Cyp11a1* knockouts exist (used in immunology — e.g., mast-cell–specific, T-cell–specific), demonstrating Cre-lox conditional tools for the gene (Alim & Butcher 2026 PMID 42230785; Pramanik et al. 2026 preprint).
- **In vitro / cellular models:** Heterologous expression systems (HEK293T cells) and bacterial (E. coli) assays have been used for variant functional characterization, and splicing minigene assays for p.E314K (Kolli 2019 PMID 30299480; Maharaj 2019 PMID 30620006). The H295R adrenocortical carcinoma cell line is a standard human steroidogenesis cell model used in the broader field.
- **Resources:** MGI (mouse), IMPC/KOMP for knockout alleles — not queried directly this session.

---

## Key Sources (retrieved this session)

Primary literature (Europe PMC / PubMed IDs):
- Kim CJ, Lin L, Huang N, Quigley CA, AvRuskin TW, Achermann JC, Miller WL. "Severe combined adrenal and gonadal deficiency caused by novel mutations in the cholesterol side chain cleavage enzyme, P450scc." *J Clin Endocrinol Metab.* 2008;93(3):696–702. PMID 18182448; DOI 10.1210/jc.2007-2330. https://europepmc.org/article/MED/18182448
- Kallali W, Gray E, Mehdi MZ, Lindsay R, Metherell LA, Buonocore F, Suntharalingham JP, Achermann JC, Donaldson M. "Long-term outcome of partial P450 side-chain cleavage enzyme deficiency in three brothers: the importance of early diagnosis." *Eur J Endocrinol.* 2020;182(3):K15–K24. PMID 31917682; DOI 10.1530/EJE-19-0696; PMC7087497. https://pmc.ncbi.nlm.nih.gov/articles/PMC7087497
- Maharaj A, Buonocore F, Meimaridou E, … Achermann JC, Metherell LA. "Predicted Benign and Synonymous Variants in CYP11A1 Cause Primary Adrenal Insufficiency Through Missplicing." *J Endocr Soc.* 2019;3(1):201–221. PMID 30620006; DOI 10.1210/js.2018-00130.
- Kolli V, Kim H, Torky A, Lao Q, Tatsi C, Mallappa A, Merke DP. "Characterization of the CYP11A1 Nonsynonymous Variant p.E314K in Children Presenting With Adrenal Insufficiency." *J Clin Endocrinol Metab.* 2019. PMID 30299480; DOI 10.1210/jc.2018-01661.
- Lara-Velazquez M, Perdomo-Pantoja A, Blackburn PR, Gass JM, Caulfield TR, Atwal PS. "A novel splice site variant in CYP11A1 in trans with the p.E314K variant in a male patient with congenital adrenal insufficiency." *Mol Genet Genomic Med.* 2017. PMID 29178636; DOI 10.1002/mgg3.322.
- Ali N, Maharaj AV, Buonocore F, Achermann JC, Metherell LA. "Can Digenic, Tri-Allelic Inheritance of Variants in STAR and CYP11A1 Give Rise to Primary Adrenal Insufficiency? A Case Report." *Front Endocrinol (Lausanne).* 2022. PMID 35418949; DOI 10.3389/fendo.2022.860055.
- Nowak Z, Preizner-Rzucidło E, Gawlik J, Starzyk JB, Januś D. "Primary Adrenal Insufficiency, Complete Sex Reversal, and Unique Clinical Phenotype in a Patient with Severe CYP11A1 (P450scc) Deficiency—Case Report and Literature Overview." *Children (Basel).* 2024;11(10):1231. PMID 39457196; DOI 10.3390/children11101231.
- Chan LF, Campbell DC, Novoselova TV, Clark AJ, Metherell LA. "Whole-Exome Sequencing in the Differential Diagnosis of Primary Adrenal Insufficiency in Children." *Front Endocrinol.* 2015. PMID 26300845; DOI 10.3389/fendo.2015.00113.
- Singhal A, et al. "Unmasking Isolated Glucocorticoid Deficiency: Clinical Insights From 2 Cases." *JCEM Case Rep.* 2026. PMID 41541841.
- Agarwal H, et al. "Genetically Confirmed Osteogenesis Imperfecta (COL1A1) With Unexplained Ambiguous Genitalia in a 46,XY Child." *Clin Case Rep.* 2026. PMID 42427812.
- Jiang HH, et al. "Dendritic Morphology of Developing Hippocampal Neurons in Cyp11a1 Null Mice." *Dev Neurosci.* 2024. PMID 38955163 (used here for the Cyp11a1-null lethality phenotype).

Databases / ontologies:
- MONDO:0013400 — EBI OLS4: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http://purl.obolibrary.org/obo/MONDO_0013400
- KEGG DISEASE H02314: https://www.kegg.jp/entry/H02314
- GARD/NORD records: https://rarediseases.org/mondo-disease/congenital-adrenal-insuffiency-with-46-xy-sex-reversal-or-46xy-disorder-of-sex-development-adrenal-insufficiency-due-to-cyp11a1-deficiency/ ; https://rarediseases.info.nih.gov/assets/singles/21143.json
- ISS P450-Side-Chain Cleavage Deficiency: https://www.iss.it/en/-/p450-side-chain-cleavage-deficiency
- GeneCards CYP11A1: https://www.genecards.org/card/CYP11A1
- ClinVar RCV001195422: https://www.ncbi.nlm.nih.gov/clinvar/RCV001195422
- Ontology term lookups (HP, GO, CL, UBERON, CHEBI, NCIT, HGNC, NCBITaxon) via EBI OLS4: https://www.ebi.ac.uk/ols4

**Principal gaps (not retrievable this session):** Orphanet point-prevalence and ICD-10/ICD-11 codes (site + API blocked); the official OMIM 613743 clinical synopsis and the JAX HPO annotation set for OMIM:613743 (APIs blocked) — phenotype frequencies above are therefore qualitative; the OUP/JCEM full texts (quantitative genotype–phenotype tables beyond the abstract) for Kolli 2019 and the 2019 JCEM genotype–phenotype article; and the original *Cyp11a1*-knockout primary paper and OMIA animal-disease data.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 19 |
| On topic | 13 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1530/EJE-19-0696` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1210/jc.2018-01661` (1 mention) - Identifier did not resolve to a record
- `DOI:10.3390/children11101231` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:31917682`: "enlarged adrenals usually distinguish StAR deficiency from P450scc deficiency"
  - closest text in source: "This case of P450scc deficiency and previous reports on fertility in patients with CAH due to 21 hydroxylase deficiency and StAR protein deficiency ( 31 , 40 ) reinforces the importance of early diagnosis"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:41681699` (1 mention) - Clinical Application of Steroid Profiles and Their Interpretation in Adrenal Disorders.
  - shared terms: adrenal

Weighed against this report's own most characteristic terms: `deficiency`, `cyp11a1`, `kallali`, `adrenal`, `disease`, `maharaj`, `p450scc`, `primary`, `variant`, `classic`, `e314k`, `partial`, `kim`, `gonadal`, `tart`, `enzyme`, `glucocorticoid`, `insufficiency`, `patient`, `severe`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 46 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 38 |
| Terms named correctly | 38 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:168558` (1 mention), reported as "a partial-deficiency subtype is also catalogued; see §9"
- `DOID:0050546` (1 mention)
- `UMLS:C3151055` (1 mention)
- `OMIM:613743` (1 mention), reported as "APIs blocked"

41 of 46 terms resolved to a current term; the rest could not be looked up either way.