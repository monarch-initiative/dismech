---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-09T18:09:15.199433'
end_time: '2026-12-09T18:26:21.805632'
duration_seconds: 1026.61
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NR3C2-Related Early-Onset Hypertension With Exacerbation in Pregnancy
  mondo_id: MONDO:0011517
  category: Mendelian
  causal_genes: NR3C2
  omim_id: OMIM:605115
  synonyms: early-onset hypertension with exacerbation in pregnancy; hypertension
    due to gain-of-function mutations in the mineralocorticoid receptor; hypertension,
    early-onset, autosomal dominant, with exacerbation in pregnancy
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 9
  num_turns: 28
  total_cost_usd: 4.318634675
  session_id: 4fa3ecea-906b-45bb-91b4-d625158120b7
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 142
  retrieval_calls: 137
  assistant_text_blocks: 6
citation_count: 43
reference_validation:
  total_references: 32
  verified: 31
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.031
  quotes_checked: 25
  quotes_valid: 18
  quotes_unsupported: 7
  unsupported_quote_references:
  - PMID:26203193
  - PMID:40115718
  - PMID:41487602
  relevance_assessed: 31
  on_topic: 25
  unresolved_references:
  - PMID:18284228
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 66
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 51
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0011517
    reported_labels:
    - MONDO
    - pseudohyperaldosteronism type 2
    ontology_label: pseudohyperaldosteronism type 2
  labels_variant: 6
  not_configured: 4
  not_configured_terms:
  - OMIM:605115
  - OMIM:600983
  - ORPHA:88660
  - NC_000004.12:148152549
  obsolescence_unchecked: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NR3C2-Related Early-Onset Hypertension With Exacerbation in Pregnancy
- **MONDO ID:** MONDO:0011517 (if available)
- **Causal gene(s):** NR3C2
- **OMIM:** OMIM:605115
- **Synonyms:** early-onset hypertension with exacerbation in pregnancy; hypertension due to gain-of-function mutations in the mineralocorticoid receptor; hypertension, early-onset, autosomal dominant, with exacerbation in pregnancy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NR3C2-Related Early-Onset Hypertension With Exacerbation in Pregnancy** covering all of the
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

I've started two background lookups, one for the abstracts and one for the ontology IDs. While they run, I'm checking ClinVar and other variant details.

All 18 records came back in one fetch (HTTP 200, about 39,000 characters, no truncation noted). Every record has an abstract.

**The verbatim requirement conflicts with the source rules for this page.** This is a non-preapproved source, so I can quote at most 125 characters per quote and must paraphrase everything else. I have not reproduced the full abstracts. Each entry below gives the bibliographic fields and a paraphrase of the abstract. To get exact wording, run the same efetch URL yourself (`retmode=text`) and copy from it.

Results, in the order returned:

1. **PMID 10884226.** Geller DS (first author). *Science*, 2000. Title: "Activating mineralocorticoid receptor mutation in hypertension exacerbated by pregnancy." Abstract present. Describes the S810L MR mutation causing early-onset hypertension worsened by pregnancy, with constitutive activity and progesterone becoming an agonist.
2. **PMID 12538613.** Rafestin-Oblin ME. *Endocrinology*, 2003. Title: "The severe form of hypertension caused by the activating S810L mutation in the mineralocorticoid receptor is cortisone related." Abstract present. Reports cortisone and 11-dehydrocorticosterone binding and activating the S810L mutant, suggesting cortisone contributes to hypertension.
3. **PMID 15908963.** Fagart J. *Nat Struct Mol Biol*, 2005. Title: "Crystal structure of a mutant mineralocorticoid receptor responsible for hypertension." Abstract present. Crystal structures of the MR S810L ligand-binding domain with progesterone and deoxycorticosterone.
4. **PMID 15967794.** Bledsoe RK. *J Biol Chem*, 2005. Title: "A ligand-mediated hydrogen bond network required for the activation of the mineralocorticoid receptor." Abstract present. Crystal structures of MR with agonists and antagonists, centred on Asn770 and Thr945 hydrogen bonding, and how S810L bypasses that network.
5. **PMID 15134816.** Pinon GM. *Mol Cell Endocrinol*, 2004. Title: "Identification of steroid ligands able to inactivate the mineralocorticoid receptor harboring the S810L mutation responsible for a severe form of hypertension." Abstract present. Identifies steroids that antagonise the S810L mutant, including 5alpha-pregnan-20-one, 4,9-androstadiene-3,17-dione and RU486.
6. **PMID 17569793.** Huyet J. *Mol Pharmacol*, 2007. Title: "Structural basis of spirolactone recognition by the mineralocorticoid receptor." Abstract present. Crystal structure of the S810L LBD bound to the spirolactone SC9420, with the role of its C7 substituent.
7. **PMID 26203193.** Amazit L. *J Biol Chem*, 2015. Title: "Finerenone Impedes Aldosterone-dependent Nuclear Import of the Mineralocorticoid Receptor and Prevents Genomic Recruitment of Steroid Receptor Coactivator-1." Abstract present. Finerenone is a strict MR antagonist, unlike spironolactone, which activates S810L; it delays MR nuclear accumulation and inhibits coactivator recruitment.
8. **PMID 15117605.** Schmider-Ross A. *Hypertens Pregnancy*, 2004. Title: "Analysis of the S810L point mutation of the mineralocorticoid receptor in patients with pregnancy-induced hypertension." Abstract present. Screened 38 pregnant women with hypertension; no codon 810 mutation found, so S810L was judged not a major cause.
9. **PMID 20535141.** Ramírez-Salazar M. *J Hum Hypertens*, 2011. Title: "Relationship of aldosterone synthase gene (C-344T) and mineralocorticoid receptor (S810L) polymorphisms with gestational hypertension." Abstract present. 100 hypertensive and 100 normotensive pregnant women; S810L allele in 12% vs 9.4%, similar between groups.
10. **PMID 16419642.** Kamide K. *Hypertens Res*, 2005. Title: "A novel missense mutation, F826Y, in the mineralocorticoid receptor gene in Japanese hypertensives: its implications for clinical phenotypes." Abstract present. S810L not found in 942 Japanese hypertensives; novel F826Y found in 3 heterozygotes, with no significant difference in frequency from controls.
11. **PMID 40441250.** Kwon L. *Medicine (Baltimore)*, 2025. Title: "Hypertension and hyperkalemia associated with Pro701Leu mutation in the NR3C2 gene: A case report." Abstract present. Case report of a 60-year-old man. **Genetic testing: yes.** Variant found: **NR3C2 Pro701Leu** (leucine for proline at codon 701, exon 5, missense), identified by next-generation sequencing, per the abstract's DIAGNOSES section.
12. **PMID 35898361.** Hindosh N. *Cureus*, 2022. Title: "Geller Syndrome: A Rare Cause of Persistent Hypokalemia During Pregnancy." Abstract present. Case report of a 22-year-old woman with preeclampsia and hypokalemia. **Genetic testing: not stated for this patient.** The abstract says only that "Genetic testing is available, which can confirm the diagnosis of Geller syndrome." No variant is reported.
13. **PMID 41487602.** Gavriilidis E. *Metabol Open*, 2025. Title: "First European case of Geller syndrome complicated with hypokalemic nephropathy: A case report and literature review." Abstract present. Case report of a 35-year-old woman with hypokalemic nephropathy, treated with amiloride. **Genetic testing: yes, but no variant found.** The abstract states "Genetic testing did not reveal known MR mutations," and suggests other variants or epigenetic changes. It does not name NR3C2 explicitly.
14. **PMID 34104455.** Pintavorn P. *Can J Kidney Health Dis*, 2021. Title: "A Case Report of Recurrent Hypokalemia During Pregnancies Associated With Nonaldosterone-Mediated Renal Potassium Loss." Abstract present. Case report of a 33-year-old woman with recurrent pregnancy-associated hypokalemia. **Genetic testing: not reported.** The abstract says "A definite diagnosis requires genetic analysis," so no variant is stated.
15. **PMID 28348114.** Zennaro MC. *J Endocrinol*, 2017. Title: "30 YEARS OF THE MINERALOCORTICOID RECEPTOR: Mineralocorticoid receptor mutations." Abstract present. Review of MR loss-of-function mutations in PHA1 and the gain-of-function mutation causing inherited hypertension, plus rare variants and blood pressure.
16. **PMID 34228431.** Takedomi K. *J Chem Inf Model*, 2021. Title: "Effect of Water Molecules on the Activating S810L Mutation of the Mineralocorticoid Receptor." Abstract present. Molecular dynamics showing that fewer water molecules enter the S810L pocket, which may explain slower progesterone dissociation.
17. **PMID 11496062.** Geller DS. *Curr Opin Nephrol Hypertens*, 2001. Title: "A mineralocorticoid receptor mutation causing human hypertension." Abstract present. Review of the gain-of-function MR mutation and how pregnancy worsens blood pressure.
18. **PMID 40115718.** Valiveti D. *Cureus*, 2025. Title: "Refractory Hypokalemia of Pregnancy: A Rare Case of Non-Aldosterone Mediated Hypokalemia." Abstract present. Case report of a 25-year-old woman with refractory third-trimester hypokalemia. **Genetic testing: not stated for this patient.** The abstract says only that "Genetic testing can confirm the diagnosis of Geller syndrome." No variant is reported.

**Case report summary (NR3C2 testing per abstract):**
- 40441250: testing done; variant NR3C2 Pro701Leu (p.Pro701Leu, exon 5).
- 41487602: testing done; no known MR mutation found.
- 35898361: not stated.
- 34104455: not stated; the abstract says a definite diagnosis requires genetic analysis.
- 40115718: not stated.

Source URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=10884226,12538613,15908963,15967794,15134816,17569793,26203193,15117605,20535141,16419642,40441250,35898361,41487602,34104455,28348114,34228431,11496062,40115718

Quotes below are verbatim from the efetch text, each under 125 characters. Per the source rules, I have not reproduced the abstracts beyond these quotes.

**10884226** (Geller DS, *Science*, 2000)
- "that causes early-onset hypertension that is markedly exacerbated in pregnancy"
- "This mutation results in constitutive MR activity and alters receptor specificity"
- "with progesterone and other steroids lacking 21-hydroxyl groups, normally MR antagonists, becoming potent agonists."
- "the gain of a van der Waals interaction between helix 5 and helix 3"

Numbers: the abstract gives none. It reports no number of carriers, no age at diagnosis (only "early-onset"), and no renin, aldosterone or blood pressure values. Spironolactone is not mentioned in this abstract.

**12538613** (Rafestin-Oblin ME, *Endocrinology*, 2003)
- "cortisone and 11-dehydrocorticosterone bind with high affinity to MR(L810)"
- "cortisone and 11-dehydrocorticosterone are potent activators of the MR(L810) trans-activation function"

**15908963** (Fagart J, *Nat Struct Mol Biol*, 2005)
- "Here we report the crystal structures of the ligand-binding domain of MR S810L in complex with progesterone"
- "These structures, the first for MR, identify the specific contacts created by Leu810"

**15967794** (Bledsoe RK, *J Biol Chem*, 2005)
- "maximal receptor activation involves an intricate ligand-mediated hydrogen bond network with Asn770"
- "most activating ligands hydrogen bond to Thr945 on helix 10"

**15134816** (Pinon GM, *Mol Cell Endocrinol*, 2004)
- "the S810L mutation causes a steric hindrance between the side chains of Leu810 (H5) and Gln776 (H3)"
- "RU486, unable to bind MR(WT), acted as potent MR(L810) antagonists"

**26203193** (Amazit L, *J Biol Chem*, 2015)
- "in contrast to spironolactone, which activates the S810L mutant MR"
- "finerenone displays strict antagonistic properties"
- "finerenone delays aldosterone-induced nuclear accumulation of MR more efficiently than spironolactone"

**15117605** (Schmider-Ross A, *Hypertens Pregnancy*, 2004)
- "Thirty-eight women with hypertension during pregnancy were tested for the mineralocorticoid receptor gene mutation."
- "no point mutations were found at codon 810 in exon 6"
- "does not play a major role in the etiology of pregnancy-induced hypertension"

**20535141** (Ramírez-Salazar M, *J Hum Hypertens*, 2011)
- "The 810L-mutated allele of MR was found in 12% of the hypertensive and 9.4% of the normotensive pregnant women."
- "The frequency of the S810L mutation was similar in the hypertensive and normotensive women"

**16419642** (Kamide K, *Hypertens Res*, 2005)
- "We did not identify the S810L mutation in our hypertensive population"
- "we identified a novel missense mutation, F826Y, in three patients in a heterozygous state"
- "suggesting that this mutation does not greatly affect hypertension"

**40441250** (Kwon L, *Medicine (Baltimore)*, 2025)
- "in a 60-year-old man presenting with hypertension and hyperkalemia"
- "Despite these measures, hyperkalemia persisted."
- "The Pro701Leu mutation represents the first documented case linked to hyperkalemia and hypertension"

Phenotype per abstract: hypertension and hyperkalemia. The hyperkalemia persisted despite sodium zirconium cyclosilicate, and potassium normalized with continued furosemide. The abstract does not report renin, aldosterone or potassium values.

**41487602** (Gavriilidis E, *Metabol Open*, 2025)
- "led to complete resolution of the clinical syndrome" (amiloride)
- "Genetic testing did not reveal known MR mutations"
- "Genetic testing was performed in only one case, apart from the initially reported ones."

**28348114** (Zennaro MC, *J Endocrinol*, 2017)
- "Loss-of-function mutations of the MR are responsible for renal pseudohypoaldosteronism type 1 (PHA1)"
- "frequent functional single nucleotide polymorphisms of the MR are associated with salt sensitivity"

Source URL read: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=10884226,12538613,15908963,15967794,15134816,17569793,26203193,15117605,20535141,16419642,40441250,35898361,41487602,34104455,28348114,34228431,11496062,40115718

All 59 lookups returned results except one HP query with no hits. Every obo_id and label below was read from the OLS4 JSON responses. Ranking is the top hit only.

| ontology | query | obo_id | label |
|---|---|---|---|
| MONDO | MONDO:0011517 | MONDO:0011517 | pseudohyperaldosteronism type 2 |
| MONDO | pseudohypoaldosteronism type 1 | MONDO:0019161 | pseudohypoaldosteronism type 1 |
| MONDO | Liddle syndrome | MONDO:0008323 | Liddle syndrome |
| MONDO | apparent mineralocorticoid excess | MONDO:0009025 | apparent mineralocorticoid excess |
| MONDO | preeclampsia | MONDO:0005081 | preeclampsia |
| MONDO | gestational hypertension | MONDO:0024664 | hypertension, pregnancy-induced |
| HP | Hypertension | HP:0000822 | Hypertension |
| HP | Severe hypertension | HP:0001095 | Hypertensive retinopathy (no exact "severe hypertension" term in top 5) |
| HP | Low plasma renin activity | HP:0003351 | Decreased circulating renin concentration |
| HP | Decreased circulating aldosterone level | HP:0004319 | Decreased circulating aldosterone concentration |
| HP | Hypokalemia | HP:0002900 | Hypokalemia |
| HP | Pregnancy exacerbated hypertension | (none) | numFound = 0 |
| HP | Autosomal dominant inheritance | HP:0000006 | Autosomal dominant inheritance |
| HP | Preeclampsia | HP:0100602 | Preeclampsia |
| HP | Left ventricular hypertrophy | HP:0001712 | Left ventricular hypertrophy |
| HP | Hypertensive retinopathy | HP:0001095 | Hypertensive retinopathy |
| HP | Juvenile onset | HP:0003621 | Juvenile onset |
| HP | Hypernatremia | HP:0003228 | Hypernatremia |
| GO | mineralocorticoid receptor activity | (none) | numFound = 0 |
| GO | nuclear receptor activity | GO:0004879 | nuclear receptor activity |
| GO | sodium ion transmembrane transport | GO:0035725 | sodium ion transmembrane transport |
| GO | renal sodium ion absorption | GO:0070294 | renal sodium ion absorption |
| GO | regulation of blood pressure | GO:0008217 | regulation of blood pressure |
| GO | intracellular steroid hormone receptor signaling pathway | GO:0033143 | regulation of intracellular steroid hormone receptor signaling pathway (exact synonym "intracellular steroid hormone receptor signaling pathway" is on GO:0030518, rank 4) |
| GO | nucleus | GO:0005634 | nucleus |
| GO | cytoplasm | GO:0005737 | cytoplasm |
| GO | steroid binding | GO:0005496 | steroid binding |
| CL | kidney collecting duct principal cell | CL:1001431 | kidney collecting duct principal cell |
| CL | kidney distal convoluted tubule epithelial cell | CL:1000849 | kidney distal convoluted tubule epithelial cell |
| CL | colon epithelial cell | CL:0011108 | colon epithelial cell |
| UBERON | kidney | UBERON:0002113 | kidney |
| UBERON | collecting duct of renal tubule | UBERON:0001232 | collecting duct of renal tubule |
| UBERON | distal convoluted tubule | UBERON:0001292 | distal convoluted tubule |
| UBERON | placenta | UBERON:0001987 | placenta |
| UBERON | heart | UBERON:0000948 | heart |
| UBERON | colon | UBERON:0001155 | colon |
| CHEBI | aldosterone | CHEBI:27584 | aldosterone |
| CHEBI | progesterone | CHEBI:17026 | progesterone |
| CHEBI | spironolactone | CHEBI:9241 | spironolactone |
| CHEBI | cortisone | CHEBI:16962 | cortisone |
| CHEBI | eplerenone | CHEBI:31547 | eplerenone |
| CHEBI | finerenone | CHEBI:747008 | Finerenone |
| CHEBI | sodium(1+) | CHEBI:29101 | sodium(1+) |
| CHEBI | potassium(1+) | CHEBI:29103 | potassium(1+) |
| CHEBI | deoxycorticosterone | CHEBI:34671 | Deoxycorticosterone acetate (CHEBI:16973, "11-deoxycorticosterone", is rank 4) |
| CHEBI | cortisol | CHEBI:17650 | cortisol |
| NCIT | Spironolactone | NCIT:C840 | Spironolactone |
| NCIT | Eplerenone | NCIT:C47513 | Eplerenone |
| NCIT | Cesarean Section | NCIT:C46088 | Cesarean Section |
| NCIT | Antihypertensive Agent | NCIT:C270 | Antihypertensive Agent |
| NCIT | Labetalol | NCIT:C29146 | Labetalol |
| NCIT | Nifedipine | NCIT:C29290 | Nifedipine |
| NCIT | Amiloride | NCIT:C61633 | Amiloride |
| NCIT | Finerenone | NCIT:C169981 | Finerenone |
| NCIT | Induction of labor | NCIT:C92814 | Induction of Labor |
| NCBITaxon | Mus musculus | NCBITaxon:10090 | Mus musculus |
| NCBITaxon | Rattus norvegicus | NCBITaxon:10116 | Rattus norvegicus |
| NCBITaxon | Homo sapiens | NCBITaxon:9606 | Homo sapiens |

Notes:
- The first attempts at MONDO:0011517, pseudohypoaldosteronism type 1 and Liddle syndrome timed out. One retry succeeded for each.
- Searches were run with the URL pattern `https://www.ebi.ac.uk/ols4/api/search?q=<encoded query>&ontology=<ont>&exact=false&rows=5`. The MONDO:0011517 query used the URL exactly as you gave it, without `exact` or `rows`.

**HGNC REST (https://rest.genenames.org/fetch/symbol/NR3C2)**, returned as XML:
- hgnc_id: HGNC:7979
- location: 4q31.23
- entrez_id: 4306
- ensembl_gene_id: ENSG00000151623
- omim_id: 600983
- uniprot_ids: P08235

Still gathering — I have the primary literature and ontology IDs; now checking the Science paper full text and gnomAD, then I'll write the report.

# NR3C2-Related Early-Onset Hypertension With Exacerbation in Pregnancy (MONDO:0011517)

**Interpretation stated up front.** This report covers the disease identified by `MONDO:0011517 (pseudohyperaldosteronism type 2)` and OMIM 605115, caused by **gain-of-function (activating) missense variation in *NR3C2***, the gene encoding the mineralocorticoid receptor (MR). It is the mirror image of *NR3C2* loss-of-function disease (autosomal dominant pseudohypoaldosteronism type 1, OMIM 177735, `MONDO:0019161 (pseudohypoaldosteronism type 1)`), which is a different disorder and is excluded here except as a differential. The eponym in current use is "Geller syndrome."

**A second interpretive decision, which governs the whole report.** The literature splits into two evidence tiers that must not be merged:

- **Tier 1 — genotype-confirmed:** the single North American kindred of Geller et al. (PMID 10884226) carrying *NR3C2* p.Ser810Leu, plus a large body of in-vitro molecular pharmacology and crystallography on the S810L receptor.
- **Tier 2 — clinically diagnosed, genotype-unconfirmed:** a set of pregnancy case reports labelled "Geller syndrome" on phenotype alone. In the most recent systematic compilation, genetic testing was *not performed* in the majority, and where it was performed outside the original kindred it was **negative** (PMID 41487602; PMID 41064623).

Most of what is written about hypokalemia, amiloride responsiveness, proteinuria, edema and postpartum resolution derives from Tier 2 and is therefore **not established as being this genetic disease**. Each section below labels its tier. Several canonical resources could not be retrieved in this session (OMIM free text, gnomAD, MGI, ICD-10, MeSH, LOVD, and the Geller 2000 full text, which is paywalled and returned HTTP 403/203 across five routes); those gaps are stated in place rather than filled from memory.

---

## 1. Disease Information

### Overview

Severe, early-onset, therapy-resistant arterial hypertension with suppressed plasma renin and low circulating aldosterone, transmitted as an autosomal dominant trait, in which blood pressure is markedly worsened by pregnancy. The mechanistic basis is a gain-of-function substitution in the MR ligand-binding domain that (i) confers constitutive, ligand-independent receptor activity and (ii) rewrites receptor specificity so that steroids lacking a C21 hydroxyl group — progesterone above all — convert from antagonists to potent agonists. Geller et al. described the disease as a mutation "that causes early-onset hypertension that is markedly exacerbated in pregnancy," noting that "**This mutation results in constitutive MR activity and alters receptor specificity**," "**with progesterone and other steroids lacking 21-hydroxyl groups, normally MR antagonists, becoming potent agonists**" (PMID 10884226).

MedGen's ORDO-derived definition describes "severe early-onset therapy-resistant hypertension due to a gain-of-function mutation in the mineralocorticoid receptor," "markedly exacerbated during pregnancy" (MedGen C1854631). KEGG frames it as "a syndrome similar to Apparent mineralocorticoid excess (AME) with autosomal dominant early-onset hypertension," where "the characteristic feature is marked worsening during pregnancy," proposing that the mutation renders the receptor progesterone-sensitive and that progesterone "rises 100-fold during pregnancy" (KEGG H00603).

### Identifiers

| Resource | Identifier | Retrieval note |
|---|---|---|
| Mondo | `MONDO:0011517 (pseudohyperaldosteronism type 2)` | Confirmed via EBI OLS4; note the ontology's own label differs from the name in the request |
| OMIM (phenotype) | OMIM:605115 — HYPERTENSION, EARLY-ONSET, AUTOSOMAL DOMINANT, WITH SEVERE EXACERBATION IN PREGNANCY | Confirmed via MedGen and KEGG cross-references; OMIM's own page returned HTTP 403, so its narrative text was **not** retrieved |
| OMIM (gene) | OMIM:600983 (*NR3C2*); allelic variant **600983.0005** for S810L | Gene MIM from HGNC/NCBI Gene; allelic variant number from ClinVar xrefs |
| MedGen | UID 343170; concept **C1854631**; MedGen title "Pseudohyperaldosteronism type 2" | Retrieved |
| UMLS CUI | C1854631 | Via MedGen |
| Orphanet | **ORPHA:88660** | Second-hand, listed as a MedGen cross-reference; orpha.net itself returned a bot-check page and was not read |
| KEGG Disease | H00603 "Hypertension exacerbated in pregnancy" | Retrieved |
| ICD-11 | **BA04** (Secondary hypertension) | Second-hand, as mapped by KEGG H00603; not verified at the WHO ICD-11 browser |
| ICD-10 | **Not retrieved.** No ICD-10 code appeared on MedGen or KEGG | Gap |
| MeSH | **Not retrieved.** No MeSH descriptor is shown on MedGen for this concept | Gap |
| LOVD | Disease #02533 (title matched in search results); the LOVD page returned HTTP 403 and was not read | Partial |
| Gene | *NR3C2*, `HGNC:7979`, 4q31.23, NCBI Gene 4306, ENSG00000151623, UniProt P08235 | Retrieved from HGNC REST, NCBI Gene esummary, Ensembl REST |

### Synonyms and alternative names

Early-onset hypertension with (severe) exacerbation in pregnancy; hypertension due to gain-of-function mutations in the mineralocorticoid receptor; hypertension, early-onset, autosomal dominant, with severe exacerbation in pregnancy (OMIM/MedGen form); pseudohyperaldosteronism type 2 (MedGen title and MONDO label); hypertension exacerbated in pregnancy (KEGG); **Geller syndrome** (the eponym used in all recent clinical reports — PMIDs 35898361, 40115718, 41064623, 41487602). Note the naming trap: "pseudohyperaldosteronism type 2" invites confusion with pseudohypoaldosteronism type **1** (the *NR3C2* loss-of-function disease) and with pseudohypoaldosteronism type **2**/Gordon syndrome (*WNK1/WNK4/KLHL3/CUL3*), neither of which is this entity.

### Source of information

Aggregated disease-level resources (OMIM, Orphanet via MedGen, KEGG, MONDO, ClinVar) plus individual-level primary literature in the form of a single genotyped kindred and a series of individual case reports. There is **no registry, no EHR cohort and no natural-history study** for this disease; everything quantitative below comes from single reports or from in-vitro experiments.

---

## 2. Etiology

### Disease causal factors

Monogenic and germline. The established cause is a heterozygous activating missense substitution in the *NR3C2* ligand-binding domain, p.Ser810Leu (`HGNC:7979`). Zennaro's review of MR mutations frames the field in exactly these two directions: "**Loss-of-function mutations of the MR are responsible for renal pseudohypoaldosteronism type 1 (PHA1)**," with the gain-of-function lesion accounting for inherited hypertension (PMID 28348114). No environmental or infectious cause exists.

### Genetic risk factors

- **Causal variant:** *NR3C2* NM_000901.5:c.2429C>T, p.Ser810Leu (S810L; also numbered S693L in an alternative isoform), rs41511344, GRCh38 chr4:148152550 G>A (ClinVar VCV000008557).
- **Not a second causal allele — p.Pro701Leu:** a 2025 case report described "in a 60-year-old man presenting with hypertension and **hyperkalemia**" with *NR3C2* Pro701Leu found by NGS, claiming "The Pro701Leu mutation represents the first documented case linked to hyperkalemia and hypertension" (PMID 40441250). Hyperkalemia is the *opposite* electrolyte direction from mineralocorticoid excess, ClinVar classifies c.2102C>T p.Pro701Leu as **Uncertain significance** under the generic condition "Inborn genetic diseases" (VCV003407677), and the report is a single case. This should not be entered as a cause of MONDO:0011517.
- **Not a risk allele — p.Phe826Tyr:** Kamide et al. screened 942 Japanese hypertensives: "**We did not identify the S810L mutation in our hypertensive population**," but "**we identified a novel missense mutation, F826Y, in three patients in a heterozygous state**," concluding this "**suggesting that this mutation does not greatly affect hypertension**" (PMID 16419642).
- **Modifier genes:** none identified in any retrieved source.
- **Family history** is the dominant risk factor in the genetic sense (autosomal dominant transmission); **female sex** is a risk factor for the severe phenotype only through pregnancy, which supplies the agonist ligand.

### Environmental risk factors

The one established "environmental" exposure is **endogenous and physiological: pregnancy**, acting through the gestational rise in progesterone (`CHEBI:17026 (progesterone)`). KEGG states progesterone "rises 100-fold during pregnancy" (KEGG H00603). No toxin, occupational exposure, radiation or dietary factor has been linked to the disease in any retrieved source. By mechanistic analogy with mineralocorticoid excess states, dietary sodium (`CHEBI:29101 (sodium(1+))`) load would be expected to worsen blood pressure, but **no retrieved study tests this in S810L carriers** — treat as inference, not evidence.

A further inferred, untested exposure worth flagging for a knowledge base: **exogenous progestins and spironolactone** would be predicted to act as agonists in carriers (see §4 and §12). The spironolactone agonism is demonstrated in vitro (PMID 26203193); the clinical consequence is inferred.

### Protective factors

- **Genetic protective factors:** none identified. gnomAD could not be retrieved in this session (the variant page is JavaScript-only); secondary annotation sources state the variant is absent from large population databases (GeneBe for rs41511344; a 2024 ClinVar submitter, as rendered by ClinVar Miner). Treat "absent from gnomAD" as a second-hand claim.
- **Environmental protective factors:** none established. **Avoiding pregnancy, or ending it,** is the only intervention with a consistent clinical signal, and that signal comes from Tier-2 cases: blood pressure and potassium normalized after delivery in the reported pregnancies (PMID 35898361; PMID 41487602; PMID 41064623).

### Gene–environment interactions

This disease is close to a textbook single-gene × single-exposure interaction. The genotype (S810L) is necessary but produces only moderate hypertension on its own; the exposure (gestational progesterone surge) is harmless in non-carriers but, on the mutant receptor, becomes a potent agonist. The result is a genotype-specific, exposure-timed hypertensive crisis. No CTD, PheGenI or formal GxE database entry for this pair was retrieved.

---

## 3. Phenotypes

**Evidence caveat.** Phenotype frequencies cannot be given as percentages of affected individuals for this disease, because no cohort exists. MedGen lists only three HPO-annotated features for OMIM 605115; those three are the only phenotype annotations with ontology backing in a retrieved authoritative resource.

### Tier 1 — core phenotype (genotype-confirmed kindred and curated resources)

| Phenotype | Type | HPO term | Onset / course / severity | Frequency | Evidence |
|---|---|---|---|---|---|
| Hypertension, early-onset, therapy-resistant | Clinical sign | `HP:0000822 (Hypertension)` | Onset in childhood/adolescence; chronic and progressive; severe. Amazit et al. state "**Patients harboring this mutation develop early onset hypertension before the age of 15**" (PMID 26203193). MedGen's definition adds that it is therapy-resistant | Obligate; MedGen's only cardiovascular annotation | PMID 10884226; PMID 26203193; MedGen C1854631 |
| Marked exacerbation of hypertension in pregnancy | Clinical sign (episodic) | No HPO term found. The nearest retrieved candidates are `HP:0008071 (Maternal hypertension)` and `HP:0100603 (Toxemia of pregnancy)`; an OLS4 search for "pregnancy exacerbated hypertension" returned **zero** hits, so this defining feature appears to lack a dedicated HP term | Episodic, tied to gestation; severe; resolves postpartum | The defining feature in carriers who become pregnant | PMID 10884226 ("markedly exacerbated in pregnancy"); PMID 26203193 ("this arterial hypertension is exacerbated during pregnancy") |
| Suppressed plasma renin | Laboratory abnormality | `HP:0003351 (Decreased circulating renin concentration)` | Present from onset; stable | One of three MedGen HPO annotations | MedGen C1854631 |
| Low circulating aldosterone | Laboratory abnormality | `HP:0004319 (Decreased circulating aldosterone concentration)` | Present from onset; stable | One of three MedGen HPO annotations | MedGen C1854631 |
| Autosomal dominant transmission | Inheritance | `HP:0000006 (Autosomal dominant inheritance)` | — | — | PMID 10884226; PMID 41487602 |

### Tier 2 — features reported in clinically diagnosed, genotype-unconfirmed pregnancy cases

These are the features clinicians actually encounter under the label "Geller syndrome," but in the reported series genetic confirmation was absent or negative. They should be stored with an explicit "unconfirmed genotype" qualifier.

| Phenotype | HPO term | Reported values | Evidence |
|---|---|---|---|
| Severe, refractory hypokalemia in pregnancy | `HP:0002900 (Hypokalemia)` | K⁺ 1.8 mEq/L (Gavriilidis, 22 weeks, genotype-negative); 2.5 mmol/L (Hindosh, 36 weeks, untested); 2.7 mmol/L (Valiveti, 29 weeks, untested); 2.6 mmol/L (Tse, 21w6d, S810L **absent**) | PMIDs 41487602; 35898361; 40115718; 41064623 |
| Renal potassium wasting with inappropriately suppressed aldosterone | — (constellation; see `HP:0004319`) | TTKG ~10–11; fractional K⁺ excretion 12.6–14.2%; urine K⁺ 22–38 mmol/L; aldosterone <1 ng/dL with low-normal renin | PMIDs 41487602; 35898361; 40115718; 41064623 |
| Polyuria / nephrogenic diabetes insipidus from hypokalemic nephropathy | — | 7–10 L/day urine output; post-desmopressin urine osmolarity 330 mOsm | PMID 41487602 |
| Proteinuria | — | 24-h urine protein 1680–2475 mg (Gavriilidis); 320 mg/24 h (Valiveti); near-normal P/Cr in Tse | PMIDs 41487602; 40115718; 41064623 |
| Mild peripheral edema | — | "trace edema" (Gavriilidis); "trace bilateral leg swelling" (Hindosh); "trace pedal edema" (Valiveti) | PMIDs 41487602; 35898361; 40115718 |
| Muscle weakness and cramps with rhabdomyolysis | — | CPK 1917 U/L | PMID 41487602 |
| Urgent delivery / fetal loss | — | Urgent delivery in 4/17 (23.5%) compiled cases; one in-utero fetal death attributed to decompensated hypokalemia and hypertension | PMID 41487602 (Table 3) |

Important negative: in these reports hypertension was **mild-to-moderate in pregnancy and absent before it** (SBP 140–150 in Gavriilidis; 144/90 in Hindosh; 112/56 at admission in Valiveti; max 164/95 in Tse), and several patients had no pre-pregnancy hypertension at all. That is a material divergence from the Tier-1 phenotype of severe pre-pregnancy early-onset hypertension, and is part of why these cases are probably not all the same disease.

### Phenotypes explicitly *not* part of this disease

Preeclampsia (`HP:0100602 (Preeclampsia)`, `MONDO:0005081 (preeclampsia)`) is the chief misdiagnosis, not a feature: Tse et al. judged preeclampsia unlikely on normal platelets, creatinine and transaminases with no headache or visual symptoms (PMID 41064623), and Gavriilidis et al. warn against reflexively diagnosing preeclampsia (PMID 41487602). Hyperkalemia (`HP:0002153 (Hyperkalemia)`) is the signature of *NR3C2* **loss**-of-function disease and of the unrelated P701L case (PMID 40441250), not of this one.

### Quality of life

No EQ-5D, SF-36, PROMIS or disease-specific QoL instrument has been applied to this disease in any retrieved source — this is a hard gap. What can be said descriptively: the Tier-2 Greek case required 28 days of inpatient care with intravenous potassium up to 300 mEq/day before amiloride controlled it (PMID 41487602), and Valiveti's patient "presented to the emergency department on seven separate occasions for elevated blood pressure" (PMID 40115718). For Tier-1 carriers, the burden is lifelong drug-resistant hypertension from adolescence plus high-risk pregnancy management.

---

## 4. Genetic / Molecular Information

### Causal gene

***NR3C2*** — nuclear receptor subfamily 3 group C member 2, the mineralocorticoid (aldosterone) receptor. `HGNC:7979`; NCBI Gene 4306; OMIM 600983; UniProt P08235; Ensembl ENSG00000151623 (chromosome 4, 148,078,762–148,445,549, minus strand, protein_coding; canonical transcript ENST00000358102.8); cytoband 4q31.23. Aliases: MCR, MLR, MR, NR3C2VIT. The RefSeq summary states the gene encodes the mineralocorticoid receptor, which mediates aldosterone action on salt and water balance as a ligand-dependent transcription factor, that mutations cause autosomal dominant pseudohypoaldosteronism type I, and that the gene is also linked to early-onset hypertension with exacerbation in pregnancy; multiple transcript variants arise by alternative splicing (NCBI Gene 4306).

### Pathogenic variant

**NM_000901.5:c.2429C>T, p.Ser810Leu (p.Ser693Leu in an alternative numbering)**

| Attribute | Value | Source |
|---|---|---|
| ClinVar variation | **VCV000008557** (.3); RCV000009088, RCV004730839, RCV005025042 | ClinVar esummary (UID 8557) |
| ClinVar germline classification | **Uncertain significance**, last evaluated 2024-06-04 | ClinVar esummary |
| Review status | **criteria provided, single submitter** | ClinVar esummary |
| Conditions listed | Autosomal dominant pseudohypoaldosteronism type 1 (OMIM 177735) **and** Pseudohyperaldosteronism type 2 (OMIM 605115) — i.e. ClinVar links the record to both, which is itself a curation problem | ClinVar esummary |
| Variant type | Missense (single-nucleotide, G>A on the reference strand) | ClinVar esummary |
| Coordinates | GRCh38 chr4:148152550; SPDI NC_000004.12:148152549:G:A; GRCh37 chr4:149073701 | ClinVar esummary |
| dbSNP | rs41511344 | ClinVar esummary |
| Other IDs | ClinGen CA119732; OMIM allelic variant 600983.0005; UniProt variant VAR_015626 | ClinVar esummary; Expasy variant page |
| Allele frequency | ClinVar's `allele_freq_set` is **empty**. gnomAD was not retrievable (JS-only page). Secondary annotators (GeneBe; a ClinVar submitter) state the variant is **absent** from large population databases | Gap, partially covered second-hand |
| Origin | **Germline**, heterozygous, autosomal dominant. No somatic role; COSMIC/TCGA not applicable | PMID 10884226 |
| Functional consequence | **Gain of function**, with two distinct components: constitutive (ligand-independent) activity *and* altered ligand specificity | PMID 10884226 |

**Classification note for the knowledge base.** Do **not** record this variant as "Pathogenic" on ClinVar's authority: the aggregate germline classification is Uncertain significance with a single criteria-providing submitter. Pathogenic assertions exist but come from the OMIM-derived literature-only record and from a 2024 clinical lab submission without assertion criteria (as rendered by ClinVar Miner); UniProt places it in its likely-pathogenic/pathogenic category (Expasy VAR_015626). The functional evidence (PS3-type) is strong and independent of the ClinVar aggregate.

### Population screening results — the variant is not a common hypertension allele

Three screens, plus one dissenting outlier:

- Schmider-Ross et al.: "**Thirty-eight women with hypertension during pregnancy were tested for the mineralocorticoid receptor gene mutation**," and "**no point mutations were found at codon 810 in exon 6**," concluding it "**does not play a major role in the etiology of pregnancy-induced hypertension**" (PMID 15117605).
- Kamide et al.: 0/942 Japanese hypertensives carried S810L (PMID 16419642).
- Tse et al.: in a clinically suspected case, "The S810L mutation (associated with Geller syndrome) was absent" (PMID 41064623).
- **Outlier, treat with caution:** Ramírez-Salazar et al. reported "**The 810L-mutated allele of MR was found in 12% of the hypertensive and 9.4% of the normotensive pregnant women**," with "**The frequency of the S810L mutation was similar in the hypertensive and normotensive women**" (PMID 20535141). Allele frequencies of 9–12% are **irreconcilable** with 0/38, 0/942 and the reported absence from population databases, and would make this a common polymorphism rather than a private pathogenic variant. This result is unreplicated and most plausibly reflects an assay artifact; it should not be used as an allele frequency. Its only defensible use is as negative evidence that, whatever was being genotyped, it did not associate with gestational hypertension.

### Modifier genes, epigenetics, chromosomal abnormalities

- **Modifier genes:** none reported.
- **Epigenetics:** no disease-specific methylation or chromatin data. Gavriilidis et al. raise epigenetic change at *NR3C2* as a speculative explanation for their genotype-negative case, citing *NR3C2* methylation work from neuropsychiatric contexts (PMID 41487602) — hypothesis only, with no data in this disease. ENCODE/Roadmap/DiseaseMeth were not queried for this locus.
- **Chromosomal abnormalities:** none. This is a single-nucleotide missense disease; CMA, karyotype and FISH have no role.

---

## 5. Environmental Information

- **Environmental factors (exogenous):** None established. No CTD, TOXNET or EPA association was retrieved. The disease is monogenic.
- **The operative "exposure" is endogenous:** gestational progesterone. Pregnancy supplies, at ~100-fold normal concentration (KEGG H00603), a steroid that is inert-to-antagonist at wild-type MR and a full agonist at MR-S810L.
- **Pharmacological exposures that behave as environmental triggers:** spironolactone (`CHEBI:9241 (spironolactone)`) and eplerenone (`CHEBI:31547 (eplerenone)`) are **full agonists** at the mutant receptor in vitro — "Progesterone, spironolactone, and eplerenone behave as full agonists at MR^S810L^" (PMID 26203193). Administering a conventional MR antagonist to a carrier is therefore an iatrogenic exposure. Multiple sources describe spironolactone as contraindicated in this disease (PMID 41064623, citing it as "contraindicated" because it "has been shown to also activate the mutated receptor in Geller syndrome"; PMID 35898361 notes "spironolactone has been noted to worsen blood pressure by activating the mutated MR"). Note that Gavriilidis et al. do not state a spironolactone contraindication, and in their case **eplerenone was clinically ineffective** (PMID 41487602) — consistent with, though not proof of, agonism.
- **Lifestyle factors:** no data specific to this disease. Dietary sodium restriction is a mechanistically plausible adjunct but untested here.
- **Infectious agents:** not applicable.

---

## 6. Mechanism / Pathophysiology

### The causal chain

**Shared initiating steps (all carriers):**

1. A heterozygous germline C>T transition at *NR3C2* c.2429 **results in** substitution of serine by leucine at MR residue 810, in helix 5 of the ligand-binding domain (PMID 10884226; ClinVar VCV000008557).
2. The bulky, apolar Leu810 side chain **leads to** steric contact with helix 3: "**the S810L mutation causes a steric hindrance between the side chains of Leu810 (H5) and Gln776 (H3)**" (PMID 15134816), which Geller et al. attributed to "**the gain of a van der Waals interaction between helix 5 and helix 3**" (PMID 10884226).
3. That new H5–H3 contact **stabilizes the agonist conformation of the LBD independently of ligand**, which **results in** constitutive, hormone-free transcriptional activity: "This mutation results in constitutive MR activity" (PMID 10884226). *Demonstrated in vitro (reporter assays in transfected cells).*
4. In parallel, the same contact **removes the receptor's normal requirement for a C21-hydroxyl-mediated hydrogen-bond network**. Wild-type activation depends on it — "**maximal receptor activation involves an intricate ligand-mediated hydrogen bond network with Asn770**," and "**most activating ligands hydrogen bond to Thr945 on helix 10**" (PMID 15967794). Bledsoe et al. concluded that stabilizing the H3/H5 interaction can circumvent that requirement. The consequence **is** a rewritten pharmacology: "with progesterone and other steroids lacking 21-hydroxyl groups, normally MR antagonists, becoming potent agonists" (PMID 10884226). Fagart et al. provided the structural proof: "**Here we report the crystal structures of the ligand-binding domain of MR S810L in complex with progesterone**," and "**These structures, the first for MR, identify the specific contacts created by Leu810**" (PMID 15908963, PDB 1YA3/2AA2/2AA5/2AA6 family). Molecular dynamics adds a kinetic contribution: fewer water molecules enter the mutant pocket, which may slow progesterone dissociation (PMID 34228431). *Demonstrated: crystallography, in-vitro binding and transactivation; the water/residence-time component is computational.*

**Branch A — non-pregnant carriers (including males): constitutive activity plus aberrant glucocorticoid-precursor agonism.**

5A. Constitutive activity (step 3) **plus** activation by circulating 11-keto steroids that are inert at wild-type MR **leads to** chronic, ligand-independent-plus-ligand-driven MR signalling. Rafestin-Oblin et al. showed "**cortisone and 11-dehydrocorticosterone bind with high affinity to MR(L810)**" and that "**cortisone and 11-dehydrocorticosterone are potent activators of the MR(L810) trans-activation function**," concluding the severe hypertension is cortisone-related (PMID 12538613). Because cortisone is the 11β-HSD2 *product* — the inactivation route that normally protects MR from glucocorticoids — this converts the kidney's protective enzyme into a source of agonist. *Demonstrated in vitro.*

**Branch B — pregnancy: progesterone as a high-concentration agonist.**

5B. The ~100-fold gestational rise in progesterone (KEGG H00603) **supplies** a full agonist for the mutant receptor (step 4), **resulting in** a large, timed increment in MR activity superimposed on branch A — hence the marked exacerbation. Gavriilidis et al. state that in Geller syndrome "progesterone acts as an agonist, instead of antagonist" (PMID 41487602). *Demonstrated at the receptor level in vitro; the quantitative link to the clinical gestational crisis is inferential.*

**Converging downstream steps (both branches).**

6. Activated MR translocates to the nucleus and **drives** its transcriptional programme — `GO:0030518 (nuclear receptor-mediated steroid hormone signaling pathway)`, `GO:0003707 (nuclear steroid receptor activity)`, `GO:0005496 (steroid binding)`. Finerenone work makes the trafficking and coactivator steps explicit for MR generally: it "delays aldosterone-induced nuclear accumulation of MR more efficiently than spironolactone" and prevents recruitment of steroid receptor coactivator-1 (PMID 26203193). *Demonstrated for MR; not specifically mapped for the constitutively active mutant in vivo.*
7. MR target-gene induction in the aldosterone-sensitive distal nephron **increases** apical epithelial sodium channel activity and basolateral Na⁺/K⁺-ATPase-driven transport, **leading to** increased renal sodium reabsorption — `GO:0070294 (renal sodium ion absorption)`, `GO:0035725 (sodium ion transmembrane transport)`. **Inferred.** No retrieved source demonstrates ENaC induction by MR-S810L in vivo; this step is imported from canonical MR physiology, and no ontology term was verified for ENaC itself.
8. Sodium retention **causes** plasma volume expansion, which **results in** elevated blood pressure — `GO:0008217 (regulation of blood pressure)`. **Inferred** from the clinical phenotype (PMID 10884226) rather than measured in carriers in any retrieved source.
9. Volume expansion **suppresses** renin release and thereby aldosterone synthesis, producing the diagnostic signature of low renin *with* low aldosterone (`HP:0003351`, `HP:0004319`; MedGen C1854631). **Mechanistically inferred**, phenotypically documented.
10. Increased distal sodium delivery and electrogenic Na⁺ reabsorption **drive** compensatory potassium secretion, **leading to** renal potassium wasting and hypokalemia (`HP:0002900`). **Inferred at the mechanistic level; documented only in Tier-2 genotype-unconfirmed cases** (TTKG 10–11, fractional K⁺ excretion 12.6–14.2%: PMIDs 41487602, 40115718).
11. Severe sustained hypokalemia **causes** downstream tissue injury: a hypokalemic nephropathy with nephrogenic diabetes insipidus and proteinuria, and skeletal-muscle injury with raised CPK (PMID 41487602). **Tier-2, single case.**
12. Removal of the gestational agonist at delivery **leads to** resolution of hypertension and hypokalemia within days (PMIDs 35898361, 41487602, 41064623), returning the patient to branch A. **Tier-2.**

### Checklist coverage

- **Molecular pathways:** nuclear-receptor-mediated steroid hormone signalling (`GO:0030518`); the ligand-mediated Asn770/Thr945 hydrogen-bond network that normally gates MR activation (PMID 15967794); coactivator (SRC-1) recruitment and nucleocytoplasmic trafficking (PMID 26203193). Downstream aldosterone-ENaC signalling in the distal nephron is assumed, not retrieved. KEGG, Reactome and WikiPathways pathway IDs were not retrieved.
- **Cellular processes:** ligand-dependent transcription in epithelial cells; transepithelial ion transport. No apoptosis, autophagy or cell-cycle component reported.
- **Protein dysfunction:** gain of function by conformational stabilization, not misfolding or aggregation. Two separable gains: constitutive activity and promiscuous ligand recognition (PMID 10884226). Ser810 is "a key residue to define the agonist or antagonist behavior of the ligand" (PMID 26203193). Structures: PDB 1YA3 and related S810L LBD complexes with progesterone and 11-deoxycorticosterone (PMID 15908963); S810L LBD with the spirolactone SC9420 (PMID 17569793). UniProt P08235.
- **Metabolic changes:** no primary metabolic defect. Secondary electrolyte and acid–base consequences only; notably, bicarbonate was normal in Tse's case (26 mmol/L), i.e. no obligatory metabolic alkalosis (PMID 41064623).
- **Immune system involvement:** none reported. Not an autoimmune or inflammatory disease.
- **Tissue damage mechanisms:** hypokalemic tubular injury and nephrogenic DI; rhabdomyolysis-range CPK elevation (PMID 41487602). Hypertensive end-organ damage (left ventricular hypertrophy, `HP:0001712 (Left ventricular hypertrophy)`; hypertensive retinopathy, `HP:0001095 (Hypertensive retinopathy)`) is the expected consequence of untreated severe early-onset hypertension but was **not documented** in any retrieved report of this disease — record as expected-but-unreported.
- **Biochemical abnormalities:** nuclear receptor dysfunction (not an enzymopathy or channelopathy at the primary level), with secondary ion-transport derangement.
- **Molecular profiling:** **no transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, multi-omics or CRISPR-screen data specific to this disease were retrieved.** No GEO/ArrayExpress series, no PRIDE dataset, no DepMap entry. This is a genuine and complete gap — the molecular evidence base is structural and pharmacological, not omics.

### Cell types and anatomy involved (ontology terms)

`CL:1001431 (kidney collecting duct principal cell)` as the principal MR-expressing effector cell; `CL:1000849 (kidney distal convoluted tubule epithelial cell)`; `CL:0011108 (colon epithelial cell)` for MR-dependent colonic sodium absorption (inferred from MR physiology, not demonstrated in this disease). Subcellular: `GO:0005737 (cytoplasm)` (inactive receptor) and `GO:0005634 (nucleus)` (activated receptor).

---

## 7. Anatomical Structures Affected

**Organ level.**
- *Primary:* `UBERON:0002113 (kidney)` — specifically the aldosterone-sensitive distal nephron, `UBERON:0001232 (collecting duct of renal tubule)` and `UBERON:0001292 (distal convoluted tubule)`. Involvement is **bilateral and symmetric**, as expected of a systemic germline receptor defect.
- *Primary by physiology:* the systemic vasculature and arterial pressure regulation (cardiovascular system).
- *Secondary:* `UBERON:0000948 (heart)` — hypertensive cardiac remodelling expected but unreported here; kidney again as a target of hypokalemic nephropathy (PMID 41487602); skeletal muscle (weakness, cramps, raised CPK, PMID 41487602); `UBERON:0001987 (placenta)` and the fetus as the site of adverse pregnancy outcome — urgent delivery in 23.5% and one in-utero fetal death in the compiled Tier-2 series (PMID 41487602). `UBERON:0001155 (colon)` is an MR-expressing sodium-transporting tissue, involvement inferred only.
- *Body systems:* cardiovascular (hypertension), renal/urinary (sodium and potassium handling), endocrine (renin–angiotensin–aldosterone axis suppression), reproductive (pregnancy as trigger), musculoskeletal (hypokalemic myopathy, secondary).

**Tissue and cell level.** Epithelial tissue of the renal tubule is the effector compartment; principal cells of the collecting duct (`CL:1001431`) and distal convoluted tubule epithelium (`CL:1000849`) are the specific populations. MR is also expressed in vascular smooth muscle, myeloid cells, heart and brain, and a germline activating variant is present in all of them — but **no retrieved source examines extrarenal MR-S810L biology in patients**, so extrarenal cell involvement is unassessed rather than excluded.

**Subcellular level.** `GO:0005737 (cytoplasm)` → `GO:0005634 (nucleus)`, the ligand-dependent (here partly ligand-independent) translocation axis; chromatin at MR response elements is the ultimate site of action.

**Localization and lateralization.** Not a focal disease. Bilateral, systemic, symmetric. No imaging-defined lesion.

---

## 8. Temporal Development

**Onset.**
- *Age:* pediatric/adolescent. Amazit et al.: "Patients harboring this mutation develop early onset hypertension before the age of 15" (PMID 26203193). MedGen records onset before age 20 for the familial hypertension. `HP:0003621 (Juvenile onset)` is the closest verified onset term; an OLS4 search for a generic "Early onset" HP term returned only "Early onset absence seizures," so no general early-onset term is offered here. The index case in the original report was a 15-year-old boy (Yale institutional account of Geller's work; the paywalled Science abstract itself gives no ages).
- *Pattern:* insidious and chronic for the baseline hypertension; **acute and dramatic** for the gestational exacerbation. The Tier-2 pregnancy cases presented in the second and third trimesters (22 weeks, 21w6d, 29 weeks, 36 weeks — PMIDs 41487602, 41064623, 40115718, 35898361), consistent with the progesterone rise.

**Progression.**
- No formal staging system exists. A practical staging is: (i) childhood/adolescent hypertension with suppressed renin and aldosterone; (ii) drug-resistant hypertension through adulthood; (iii) pregnancy-triggered crisis with severe hypokalemia in affected women, with potential for hypokalemic nephropathy and adverse fetal outcome; (iv) hypertensive end-organ damage (expected, undocumented).
- *Rate:* the baseline course is slow and chronic; the gestational course is rapid, developing over weeks.
- *Course pattern:* chronic progressive baseline with **superimposed episodic, pregnancy-locked exacerbations**.
- *Duration:* lifelong. No retrieved natural-history or longitudinal cohort study exists for this disease — the single largest evidence gap in this section.

**Patterns.**
- *Remission:* the exacerbation remits reliably after delivery. In the Greek case, amiloride was stopped two days postpartum and potassium stayed normal, with no recurrence at one year (PMID 41487602); in Hindosh's case BP normalized within 48 hours and potassium by 10 days postpartum (PMID 35898361). Baseline hypertension does **not** remit.
- *Critical periods:* (i) the second and third trimesters, the window of maximal progesterone exposure and the window for intervention; (ii) adolescence, when hypertension first becomes detectable and when cascade testing of at-risk relatives has most value; (iii) preconception, when the drug regimen must be reviewed to remove MR "antagonists."

---

## 9. Inheritance and Population

**Epidemiology.** No prevalence or incidence estimate exists. Orphanet's own page could not be read (bot-check), so no ORPHA prevalence class is reported. What is retrievable is a case count: Gavriilidis et al.'s 2025 compilation identified "a total of 17 cases" including their own — 2 from the original Geller report, 6 from other full articles, 8 from 7 conference abstracts, and the index case (PMID 41487602). Tse et al. independently describe "fewer than 10 reported cases at the time of writing" for pregnancy presentations (PMID 41064623). Both figures count *clinical* diagnoses; the number of genotype-confirmed individuals worldwide remains essentially the original kindred. Any prevalence entry should read "unknown; fewer than ~20 reported cases, most genotype-unconfirmed."

**Inheritance pattern.** Autosomal dominant (`HP:0000006 (Autosomal dominant inheritance)`); PMID 10884226; "typically follows an autosomal dominant pattern" (PMID 41487602); PMID 41064623. Gavriilidis et al. speculate, for their genotype-negative Pomak patient, that an autosomal **recessive** founder variant might explain that case — a hypothesis about a possibly different disorder, not a revision of this one (PMID 41487602).

**Kindred numbers — all second-hand, with internal inconsistencies.** The Science full text is paywalled and was not read, so none of the following should be attributed to PMID 10884226 itself:
- Gavriilidis et al. describe the original cases as coming "from a family with 11 carriers of the S810L mutation," with a footnote that two S810L-carrying women "underwent 5 gestations," while their table counts 2 cases and their introduction says "five women exhibited early-onset hypertension" — the paper does not reconcile these (PMID 41487602).
- The Geller 2000 abstract contains **no** numbers at all: no carrier count, no ages, no blood pressure, renin, aldosterone or potassium values, and no mention of spironolactone.

**Penetrance and expressivity.** Not formally estimated. With a single kindred and no systematic family screening published, penetrance is unknown; the discrepancy between 11 carriers and a smaller number of described affected individuals is at least consistent with **incomplete or age-dependent penetrance**, and the pregnancy-dependence of the severe phenotype is itself **sex- and exposure-conditional expressivity**. Expressivity should be recorded as variable on the strength of that exposure dependence.

**Genetic anticipation:** not applicable (no repeat expansion). **Germline mosaicism:** not reported. **Founder effects:** none established for S810L; a founder hypothesis was raised only for an unidentified variant in the Pomak population (PMID 41487602). **Consanguinity:** no role in a dominant disease; invoked only within the recessive hypothesis above. **Carrier frequency:** not applicable to a dominant disease; the variant appears absent from population databases (second-hand), and the 9–12% figure from PMID 20535141 is discussed and set aside in §4.

**Population demographics.** No ethnic predilection established. The original kindred is described as North American (PMID 26203193: "has been identified in a North American family"). Geographic distribution of reports is strongly ascertainment-driven: 13 of 17 compiled cases (76.4%) were from the United States, and the 2025 Greek report was the first European one (PMID 41487602). **Sex ratio:** the genotype is autosomal and should affect both sexes equally; the *severe* phenotype is concentrated in women of reproductive age because pregnancy is the trigger, and all recent reports are of pregnant women. **Age distribution:** hypertension from the second decade; crises in the reproductive years.

---

## 10. Diagnostics

### Laboratory tests and biomarkers

The diagnostic signature is **hypertension with low renin AND low/suppressed aldosterone**, which distinguishes this disease from primary aldosteronism (low renin, *high* aldosterone) and from renin-driven secondary hypertension.

- Plasma renin: suppressed or low-normal (`HP:0003351`). Reported: 2.83 pg/mL (ref 5.41–34.53), PMID 41487602; 0.83 ng/mL/h described as "low normal," PMID 41064623; 1.597 ng/mL/h, PMID 35898361.
- Plasma/serum aldosterone: low (`HP:0004319`). Reported repeatedly as **<1 ng/dL** (PMIDs 35898361, 40115718, 41064623) and 37.98 pg/mL against a 49.3–175 reference (PMID 41487602). Tse et al. note that "suppressed serum aldosterone indicates the diagnosis of an activating mineralocorticoid receptor mutation."
- Serum potassium: low in the Tier-2 pregnancy cases (1.8–2.7 mmol/L).
- Renal potassium-handling indices, to prove renal rather than GI or shift-related loss: TTKG ~10–11, fractional potassium excretion 12.6–14.2%, urine K⁺ 22–38 mmol/L, urine K/creatinine ~45 (PMIDs 41487602, 40115718, 41064623).
- Serum bicarbonate/acid–base: normal in at least one worked-up case (26 mmol/L, PMID 41064623) — useful against Bartter/Gitelman.
- Cortisol, TSH, magnesium, creatinine: used to exclude Cushing syndrome, thyrotoxic periodic paralysis and renal impairment (PMIDs 41064623, 41487602).
- Urine steroid profiling (cortisol/cortisone ratio) is the discriminator against apparent mineralocorticoid excess; **no retrieved report performs it in this disease**, though AME is the nearest phenocopy (KEGG H00603 calls the syndrome "similar to Apparent mineralocorticoid excess").
- LOINC codes for these analytes were not retrieved in this session.

### Imaging, functional, electrophysiological and pathology testing

- **Imaging:** no diagnostic imaging finding. Adrenal and renal artery imaging is used only to exclude adrenal adenoma/hyperplasia and renal artery stenosis (differentials listed in PMID 41487602, Table 2). No RadLex/Radiopaedia entry retrieved.
- **Functional tests:** water-deprivation/desmopressin testing may be used where hypokalemic nephrogenic DI is suspected — post-desmopressin urine osmolarity 330 mOsm in the Greek case (PMID 41487602).
- **Electrophysiology:** ECG is indicated for hypokalemia-related arrhythmia risk by general practice; no disease-specific ECG finding was retrieved.
- **Biopsy / pathology:** no diagnostic histopathology. Renal biopsy is not part of the diagnostic pathway; "hypokalemic nephropathy" in PMID 41487602 was a clinical, not histological, diagnosis.

### Genetic testing

- **Recommended approach:** targeted single-gene *NR3C2* sequencing (coding exons, including exon 6 where codon 810 lies — "no point mutations were found at codon 810 in exon 6," PMID 15117605), or a monogenic-hypertension gene panel that includes *NR3C2* alongside *SCNN1A/B/G* (Liddle), *HSD11B2* (AME), *CYP11B1/CYP11B2*, *WNK1/WNK4/KLHL3/CUL3* and *KCNJ5*. Tse et al. call genetic testing the "gold standard" for this diagnosis (PMID 41064623).
- **WES/WGS:** WES was used in the Greek case and found no known pathogenic *NR3C2* variant (PMID 41487602), illustrating both the utility of broad sequencing and the fact that the clinical label is frequently applied without a molecular correlate. WES/WGS is appropriate where a panel is negative and the phenotype persists. Genomics England's PanelApp has rated *NR3C2* inconsistently for "extreme early-onset hypertension" — reportedly Green at one point and later downgraded to Red on the basis of only one reported family (PanelApp, panel 314; retrieved only via search summary, not read directly).
- **Not indicated:** chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat-expansion testing have no role — this is a single-nucleotide missense disease with no structural or repeat component.
- **Interpretation caveat:** a laboratory report on c.2429C>T may return **Uncertain significance**, reflecting ClinVar's current aggregate classification (VCV000008557). Clinicians and curators should weigh the functional evidence (PMIDs 10884226, 12538613, 15908963, 26203193) rather than the ClinVar label alone. Also note ClinVar lists this variant under *both* OMIM 605115 and OMIM 177735 (PHA1) — a condition-mapping error to watch for.

### Omics-based diagnostics

None available or in development for this disease. No RNA-seq, proteomic, metabolomic, epigenomic or liquid-biopsy diagnostic was retrieved. (A urine steroid metabolomics panel would be a logical addition for distinguishing mineralocorticoid-excess phenocopies, but no such application to this disease was found.)

### Clinical criteria and differential diagnosis

No society guideline or formal diagnostic criteria exist. The operative clinical criteria, as used in the case literature, are: early-onset or pregnancy-exacerbated hypertension + renal potassium wasting + **suppressed renin with suppressed aldosterone** + exclusion of phenocopies + ideally an *NR3C2* activating variant.

Differential diagnosis (from PMID 41487602, Table 2, plus PMID 41064623):

| Condition | Discriminating feature |
|---|---|
| Preeclampsia (`MONDO:0005081`, `HP:0100602`) | Significant proteinuria with end-organ features (thrombocytopenia, transaminitis, rising creatinine, neurological/visual symptoms); hypokalemia is not characteristic. The most common misdiagnosis — both PMID 41487602 and PMID 41064623 warn against it |
| Liddle syndrome (`MONDO:0008323 (Liddle syndrome)`) | ENaC gain of function; also low renin/low aldosterone and amiloride-responsive, but **not pregnancy-limited**. Gavriilidis et al. excluded it because amiloride could be stopped postpartum without relapse, confirming gestation as the trigger (PMID 41487602) |
| Apparent mineralocorticoid excess (`MONDO:0009025 (apparent mineralocorticoid excess)`) | 11β-HSD2 deficiency; abnormal urinary cortisol/cortisone ratio; recessive. KEGG explicitly describes this disease as AME-like (KEGG H00603) |
| Primary aldosteronism | Low renin with **high** aldosterone — the single most useful discriminator |
| Cushing syndrome; congenital adrenal hyperplasia (11β-hydroxylase deficiency) | Cortisol excess features; characteristic steroid precursors |
| Renal artery stenosis | High renin |
| Bartter / Gitelman syndromes | Metabolic alkalosis, **normal or low** blood pressure, high renin and aldosterone |
| Thyrotoxic periodic paralysis | Thyrotoxicosis; transcellular potassium shift rather than renal wasting |
| *NR3C2* loss-of-function PHA1 (`MONDO:0019161`) | Opposite direction entirely: neonatal salt wasting, hyperkalemia, hyponatremia, high renin and aldosterone (PMID 28348114) |

### Screening

No newborn screening, no population carrier screening, and no society screening recommendation exists for this disease. The appropriate approach is **cascade (targeted familial) testing** of first-degree relatives in a family with a confirmed activating *NR3C2* variant, combined with blood-pressure and electrolyte surveillance in at-risk adolescents and preconception counselling for at-risk women. No ACMG recommendation specific to *NR3C2* was retrieved.

---

## 11. Outcome / Prognosis

**Survival and mortality.** No survival, life-expectancy or mortality figure exists for this disease — no SEER-type registry, no cohort, no actuarial data. Any prognosis statement must be extrapolated from untreated severe early-onset hypertension generally, which is not this disease's own evidence. The one documented death in the retrieved literature is **fetal**: one in-utero fetal death in the compiled series, attributed to decompensated hypokalemia and hypertension (PMID 41487602, Tier 2).

**Morbidity and function.** Driven by (i) lifelong drug-resistant hypertension and its expected but undocumented end-organ consequences, and (ii) the gestational crisis. In the Tier-2 compiled series, urgent delivery was required in 4/17 (23.5%) (PMID 41487602). Documented maternal morbidity in single cases includes hypokalemic nephropathy with nephrogenic diabetes insipidus and proteinuria, hypokalemic myopathy with CPK 1917 U/L, and 28 days of hospitalization with intravenous potassium up to 300 mEq/day (PMID 41487602). No ICF-coded disability data and **no QoL instrument data of any kind** were retrieved.

**Disease course and complications.** Maternal: severe hypertension, refractory hypokalemia, hypokalemic nephropathy, myopathy, iatrogenic worsening if an MR "antagonist" is given. Fetal/obstetric: preterm or urgent delivery, fetal death in one reported case. Long-term: presumed hypertensive cardiovascular and renal damage.

**Recovery potential.** For the pregnancy exacerbation, excellent and essentially complete: BP normalized within 48 hours and potassium by 10 days postpartum in one case (PMID 35898361); potassium normalized, amiloride was discontinued two days postpartum, and there was no recurrence at one year in another (PMID 41487602). Management is "largely supportive with the expectation of resolution after delivery" (PMID 41064623). For the **baseline** hypertension there is no recovery — it is lifelong and, per MedGen's definition, therapy-resistant.

**Prognostic factors.** None validated. Plausible but unvalidated: depth and refractoriness of hypokalemia; development of hypokalemic nephropathy; gestational age at presentation; whether a conventional MR antagonist was administered; and genotype itself (confirmed *NR3C2* activating variant versus unexplained phenocopy, which have no reason to share a prognosis). **No prognostic biomarker has been established**; aldosterone and renin are diagnostic, not prognostic, in the retrieved literature.

---

## 12. Treatment

**Framing.** There is no clinical trial, no guideline and no approved therapy for this disease. Everything below is single-case experience plus in-vitro pharmacology. The most important actionable fact is a **pharmacogenomic contraindication**.

### The central pharmacogenomic point: conventional MR antagonists are agonists on the mutant receptor

Amazit et al. measured it directly: "**aldosterone and spironolactone activate the MR^S810L^ in a dose-dependent manner with EC50 of 4.2 ± 0.4 10⁻¹⁰ m and 25 ± 2 10⁻¹¹ m, respectively**," and concluded that "Progesterone, spironolactone, and eplerenone behave as full agonists at MR^S810L^" (PMID 26203193). Spironolactone is thus **more potent than aldosterone** at the mutant receptor in that assay.

Clinical corollaries: spironolactone (`CHEBI:9241`, `NCIT:C840 (Spironolactone)`) is described as contraindicated, because it "has been shown to also activate the mutated receptor in Geller syndrome" (PMID 41064623), and "spironolactone has been noted to worsen blood pressure by activating the mutated MR" (PMID 35898361). Eplerenone (`CHEBI:31547`, `NCIT:C47513 (Eplerenone)`) carries the same in-vitro liability, and in the one case where it was tried, "Eplerenone 50 mg daily failed to keep potassium above 3 mEq/L" (PMID 41487602) — consistent with agonism, though that single clinical failure is not proof of it. Reviews of spirolactone recognition at the mutant receptor reach the same conclusion from structure (PMID 17569793; PMID 15134816). **This is the one treatment statement in the report that is both high-confidence and high-consequence: the drug a clinician would reach for first in low-renin hypertension is the drug that makes this disease worse.**

### Pharmacotherapy that is reported to work

- **Amiloride** (`NCIT:C61633 (Amiloride)`) — ENaC blocker, acting *downstream* of the receptor and therefore immune to the receptor's altered pharmacology. This is the rational first-line agent. In the Greek case, oral amiloride 10 mg daily produced "rapid normalization of potassium levels within 48 h," later reduced to 5 mg, and the authors call amiloride "the treatment of choice"; it was used in 5/17 (29.4%) of compiled cases (PMID 41487602). Hindosh et al. report that "patients responded well to amiloride" (PMID 35898361). Tse et al. note "there are no contraindications for it to be used in pregnancy," having deferred it when potassium and magnesium repletion sufficed (PMID 41064623). A separate precedent exists for amiloride in pregnancy in Liddle syndrome (PMID 25210634, as cited by PMID 41064623).
- **Potassium and magnesium repletion** — supportive and sometimes massive: "nearly 500 mEq" of potassium in one case (PMID 41064623); IV KCl up to 300 mEq/day plus magnesium sulfate 4 g/day in another (PMID 41487602).
- **Conventional antihypertensives** (`NCIT:C270 (Antihypertensive Agent)`): methyldopa 250 mg bid (PMID 41487602); nifedipine (`NCIT:C29290 (Nifedipine)`) (PMID 41064623). Labetalol (`NCIT:C29146 (Labetalol)`) is standard in pregnancy hypertension but was not documented in these specific reports. Of note, some marketed dihydropyridine calcium channel blockers possess intrinsic MR antagonist activity (PMID 18250364) — whether that helps or harms in an S810L carrier is **untested and should not be assumed**.
- **Desmopressin** for the hypokalemia-induced nephrogenic DI, titrated to 16 mcg with only transient effect (PMID 41487602).

### Pharmacology with therapeutic promise, in vitro only

- **Finerenone** (`CHEBI:747008 (Finerenone)`, `NCIT:C169981 (Finerenone)`): "in contrast to spironolactone, which activates the S810L mutant MR," "**finerenone displays strict antagonistic properties**," and it "delays aldosterone-induced nuclear accumulation of MR more efficiently than spironolactone" while preventing SRC-1 recruitment (PMID 26203193). Structurally, finerenone is anchored by four hydrogen bonds including one to Ser-810 itself, so S810L reduces its potency substantially (the Discussion cites ~280-fold for S810L; note the paper's own tables are internally inconsistent on the related S810M figure). **This work is entirely in transfected HEK293T cells.** Finerenone has never been reported in a patient with this disease, and its reduced potency at the mutant receptor is a real caveat. Record as a mechanistically rational but unproven candidate.
- **Steroidal antagonists of the mutant receptor:** Pinon et al. screened for ligands that inactivate MR-S810L and found that "**RU486, unable to bind MR(WT), acted as potent MR(L810) antagonists**," alongside 5α-pregnan-20-one and 4,9-androstadiene-3,17-dione (PMID 15134816). Mifepristone/RU486 is a pregnancy-terminating abortifacient and is not usable in a continuing pregnancy — this is a probe compound and a lead, not a therapy.

### Definitive and interventional management

- **Delivery** is the definitive treatment of the exacerbation. Cesarean section (`NCIT:C46088 (Cesarean Section)`) at 37w6d with a healthy male infant, amiloride stopped two days later (PMID 41487602); cesarean delivery with BP normal within 48 h (PMID 35898361). Induction of labor (`NCIT:C92814 (Induction of Labor)`) is the alternative route where obstetrically appropriate. Urgent delivery was required in 23.5% of compiled cases (PMID 41487602).
- **No surgical, gene, cell, RNA-based, targeted or immunotherapeutic treatment exists or is in trial.** No ClinicalTrials.gov NCT record for this disease was retrieved — there is no trial landscape to report. Gene therapy is not a near-term prospect: the lesion is a dominant gain-of-function point mutation in a widely expressed nuclear receptor, so allele-specific silencing or base editing would be the conceptual approach, and nothing of the kind has been reported.
- **Rehabilitation:** not applicable beyond recovery from hypokalemic myopathy.

### Treatment algorithm (synthesized; no guideline exists)

1. In a young person with hypertension, **measure renin and aldosterone before treating**. Low renin with low aldosterone should raise this diagnosis and its phenocopies.
2. **Do not start spironolactone or eplerenone** until an activating *NR3C2* variant is excluded; if a carrier is already on one, stop it.
3. Confirm renal potassium wasting (TTKG, fractional potassium excretion) and exclude AME, Liddle, primary aldosteronism and Bartter/Gitelman.
4. Send *NR3C2* sequencing (or a monogenic hypertension panel); on a negative panel with a persuasive phenotype, consider WES, and expect that many clinically labelled cases remain genotype-negative (PMID 41487602).
5. Treat with amiloride plus potassium and magnesium repletion, adding pregnancy-compatible antihypertensives (methyldopa, labetalol, nifedipine) as needed.
6. In pregnancy, co-manage with maternal–fetal medicine, monitor potassium and BP intensively, and plan delivery timing with the knowledge that delivery is curative for the exacerbation; be prepared for urgent delivery.
7. Postpartum, wean amiloride and potassium, resume lifelong management of the baseline hypertension, and offer cascade genetic testing and counselling.

**Side effects and adverse events.** No FAERS or trial safety data specific to this disease. The clinically important adverse event in the literature is **drug-induced worsening** of hypertension and hypokalemia by MR antagonists in carriers (PMIDs 41064623, 35898361, 26203193); amiloride's generic risk is hyperkalemia, which was not reported as a problem in the retrieved cases.

---

## 13. Prevention

**Primary prevention.** The disease itself cannot be prevented — it is germline and dominant. What *can* be prevented is the severe gestational episode and iatrogenic harm:
- **Avoid MR antagonists in carriers** (see §12) — the single highest-yield preventive action.
- **Preconception planning** in carrier women: a management plan, an amiloride-based regimen, intensive potassium surveillance, and maternal–fetal medicine co-management from early pregnancy. This is a reasonable inference from the natural history, not a guideline-backed recommendation.
- **Reproductive options** for carriers who wish to avoid transmission: prenatal diagnosis and preimplantation genetic testing are technically applicable to a known dominant point variant, but **no ACMG or ACOG statement addressing this disease was retrieved**, and the classification of c.2429C>T as Uncertain significance in ClinVar would complicate PGT laboratory acceptance in practice.

**Secondary prevention (early detection).** Cascade testing of first-degree relatives in a genotype-confirmed family, with blood-pressure and electrolyte monitoring from childhood, so that hypertension is identified and treated before end-organ damage and before a first pregnancy. There is **no population or newborn screening program** and no justification for one at this rarity.

**Tertiary prevention (preventing complications in those affected).** Intensive potassium and magnesium repletion to prevent hypokalemic nephropathy, myopathy and arrhythmia; amiloride to control the underlying wasting; blood-pressure control to prevent hypertensive end-organ damage; timely delivery to prevent fetal loss (one in-utero death in the compiled series, PMID 41487602); and avoiding the preeclampsia misdiagnosis, which risks both the wrong treatment and unnecessary intervention (PMIDs 41487602, 41064623).

**Immunization:** not applicable. **Behavioral interventions:** dietary sodium restriction is mechanistically plausible but untested in this disease; potassium-rich dietary advice was used adjunctively (PMID 41064623). **Public health and environmental interventions:** not applicable to a monogenic disease.

**Counseling.** Genetic counselling should cover: autosomal dominant inheritance with 50% transmission risk per pregnancy (PMID 10884226; PMID 41487602); unknown penetrance and clearly variable, exposure-dependent expressivity; the sex-specific pregnancy risk; the drug contraindication, which should be documented in the medical record and communicated to the patient directly; and the real possibility that testing returns a VUS or is negative despite a convincing phenotype. No NSGC or GeneReviews chapter for this disease was retrieved — there appears to be no GeneReviews entry.

---

## 14. Other Species / Natural Disease

- **Taxonomy.** The disease as described is human-only: `NCBITaxon:9606 (Homo sapiens)`. Species used for MR research include `NCBITaxon:10090 (Mus musculus)` and `NCBITaxon:10116 (Rattus norvegicus)`.
- **Breed.** Not applicable; no VBO identifier.
- **Orthologous genes.** Mouse *Nr3c2* and rat *Nr3c2* exist and are extensively studied (mouse MR knockouts and conditional alleles appear throughout the literature — e.g. PMIDs 9689096, 32208832, 29929989, 40640339). **I was unable to retrieve the MGI accession or the mouse NCBI Gene ID in this session** (informatics.jax.org timed out repeatedly), so no mouse gene identifier is asserted here. MR is deeply conserved across vertebrates; evolutionary analyses of the receptor exist (PMID 16195247 "The evolution of mineralocorticoid receptors"; PMID 21343255 "Mineralocorticoid receptors: evolutionary and pathophysiological considerations"), and the ligand-binding-domain residues involved (Ser810, Gln776, Asn770, Thr945) are the conserved machinery those papers concern.
- **Natural disease in other species.** **No naturally occurring animal counterpart was retrieved.** No OMIA entry for an activating *Nr3c2* variant was found. This should be recorded as "none known," with the caveat that OMIA was not searched directly in this session.
- **Comparative pathology and evolutionary conservation.** The mechanism is conserved in principle: the C21-hydroxyl requirement and the Asn770/Thr945 hydrogen-bond network that S810L bypasses (PMID 15967794) are features of the vertebrate MR ligand-binding domain, so an engineered S810L-equivalent should behave similarly in any mammalian MR. **This is a structural inference; no cross-species functional comparison of the mutant receptor was retrieved.**
- **Transmission.** No zoonotic potential and no cross-species susceptibility — the disease is genetic, not transmissible.

---

## 15. Model Organisms

**Headline finding: no S810L animal model was retrieved.** A targeted search for an S810L knock-in or transgenic mouse found none, and none of the mechanistic papers on the mutant receptor used an animal. State this as "no model retrieved," not "no model exists" — MGI could not be reached in this session, so a model could exist without appearing in what was searched.

**What the mechanistic work actually used — cellular and structural systems.**
- **Transfected cell lines:** the definitive pharmacology of MR-S810L is from reporter-gene transactivation and binding assays in transfected cells, including HEK293T (PMID 26203193) and comparable systems in PMIDs 10884226, 12538613 and 15134816. These establish constitutive activity, progesterone/spironolactone/eplerenone agonism, cortisone and 11-dehydrocorticosterone agonism, and antagonist screening.
- **Purified protein and crystallography:** recombinant MR ligand-binding domain, wild-type and S810L, in complex with progesterone, 11-deoxycorticosterone and spirolactones (PMIDs 15908963, 15967794, 17569793; PDB 1YA3 and the 2AA2/2AA5/2AA6 series).
- **In silico:** DFT-D calculations on activation of wild-type and S810L receptors (PMID 18284228) and molecular dynamics on water occupancy in the mutant pocket (PMID 34228431).
- **No iPSC, organoid, zebrafish, *Drosophila*, *C. elegans* or yeast model of this disease was retrieved.**

**Existing *Nr3c2* mouse resources, and why they model the wrong direction.** Mouse MR genetics is well developed but overwhelmingly **loss**-of-function. Berger et al.'s MR knockout had "normal prenatal development," and "during the first week of life, MR-deficient (−/−) mice developed symptoms of pseudohypoaldosteronism," with "hyperkalemia, hyponatremia, and a strong increase in renin, angiotensin II, and aldosterone plasma concentrations" at day 8 and fractional renal Na⁺ excretion "elevated >8-fold," the neonates dying because they cannot compensate for renal sodium loss (PMID 9689096). That is a model of **PHA1**, the opposite disease. Conditional and cell-type-specific MR deletions (myeloid, smooth muscle, parietal epithelial, intestinal, neuronal — PMIDs 34615372, 33095647, 41005568, 29929989, 40640339) are likewise ablation models, informative about MR physiology but not about a constitutively active receptor.

**Phenotype recapitulation and limitations of the available systems.**
- *What cellular systems capture well:* the two primary molecular gains — constitutive activity and rewritten ligand specificity — plus the drug-response reversal (spironolactone/eplerenone agonism, finerenone antagonism). For a disease whose actionable biology is receptor pharmacology, this is the evidence that matters most.
- *What nothing currently captures:* the integrated physiology. No model demonstrates ENaC induction, sodium retention, volume expansion, renin suppression, renal potassium wasting or hypertension arising from MR-S810L in vivo — these steps in §6 remain inferred. Critically, **no model reproduces the defining feature of the disease**, pregnancy-induced exacerbation, which would require a pregnant S810L-knock-in female; the mouse's own progesterone physiology differs from the human's, so even that model would need careful interpretation.
- *The obvious experiment, apparently not yet done:* an *Nr3c2* S810L knock-in mouse, phenotyped non-pregnant and through gestation, with spironolactone, eplerenone, amiloride and finerenone challenges. Nothing of the kind was retrieved.

**Resources.** MGI (mouse *Nr3c2* alleles — not reachable in this session), IMPC/KOMP, IMSR, EMMA, MMRRC for mouse lines; RGD for rat; Alliance of Genome Resources for orthology; Cellosaurus/ATCC for the HEK293T-type expression systems used; PDB for the S810L LBD structures.

---

## Summary of gaps (for knowledge-base curation)

Not retrieved in this session, and therefore not asserted anywhere above: OMIM 605115 and 600983 narrative text and clinical synopsis (HTTP 403); the Geller 2000 full text and all of its kindred-level numbers (paywalled, five routes failed — the abstract contains no numbers and no mention of spironolactone); gnomAD allele frequency (JavaScript-only page); ICD-10 code; MeSH descriptor; Orphanet's own page and prevalence class (ORPHA:88660 is second-hand via MedGen); ICD-11 BA04 is second-hand via KEGG; LOVD disease page (HTTP 403); MGI accession and mouse gene ID (timeouts); LOINC codes; any omics dataset, QoL instrument, clinical trial, natural-history study, guideline or GeneReviews chapter — these last appear genuinely not to exist for this disease rather than merely to have eluded retrieval.

---

## Sources

- [PMID 10884226 — Geller DS et al., *Science* 2000;289:119–123. Activating mineralocorticoid receptor mutation in hypertension exacerbated by pregnancy](https://pubmed.ncbi.nlm.nih.gov/10884226/) (abstract via Europe PMC REST and NCBI efetch; full text paywalled)
- [PMID 11496062 — Geller DS, *Curr Opin Nephrol Hypertens* 2001. A mineralocorticoid receptor mutation causing human hypertension](https://pubmed.ncbi.nlm.nih.gov/11496062/)
- [PMID 12538613 — Rafestin-Oblin ME et al., *Endocrinology* 2003. The severe form of hypertension caused by the activating S810L mutation in the MR is cortisone related](https://pubmed.ncbi.nlm.nih.gov/12538613/)
- [PMID 15134816 — Pinon GM et al., *Mol Cell Endocrinol* 2004. Identification of steroid ligands able to inactivate the MR harboring the S810L mutation](https://pubmed.ncbi.nlm.nih.gov/15134816/)
- [PMID 15908963 — Fagart J et al., *Nat Struct Mol Biol* 2005. Crystal structure of a mutant mineralocorticoid receptor responsible for hypertension](https://www.nature.com/articles/nsmb939)
- [PMID 15967794 — Bledsoe RK et al., *J Biol Chem* 2005. A ligand-mediated hydrogen bond network required for the activation of the MR](https://pubmed.ncbi.nlm.nih.gov/15967794/)
- [PMID 17569793 — Huyet J et al., *Mol Pharmacol* 2007. Structural basis of spirolactone recognition by the mineralocorticoid receptor](https://pubmed.ncbi.nlm.nih.gov/17569793/)
- [PMID 26203193 / PMC4571943 — Amazit L et al., *J Biol Chem* 2015. Finerenone impedes aldosterone-dependent nuclear import of the MR](https://pmc.ncbi.nlm.nih.gov/articles/PMC4571943)
- [PMID 34228431 — Takedomi K et al., *J Chem Inf Model* 2021. Effect of water molecules on the activating S810L mutation of the MR](https://pubmed.ncbi.nlm.nih.gov/34228431/)
- [PMID 18284228 — Riley KE et al., *J Phys Chem B* 2008. A DFT-D investigation of activation of wild-type and S810L mutated MR](https://pubmed.ncbi.nlm.nih.gov/18284228/)
- [PMID 18250364 — Dietz JD et al., *Hypertension* 2008. Marketed dihydropyridine calcium channel blockers with MR antagonist activity](https://pubmed.ncbi.nlm.nih.gov/18250364/)
- [PMID 28348114 — Zennaro MC et al., *J Endocrinol* 2017. 30 years of the mineralocorticoid receptor: mineralocorticoid receptor mutations](https://pubmed.ncbi.nlm.nih.gov/28348114/)
- [PMID 15117605 — Schmider-Ross A et al., *Hypertens Pregnancy* 2004. Analysis of the S810L point mutation in patients with pregnancy-induced hypertension](https://pubmed.ncbi.nlm.nih.gov/15117605/)
- [PMID 16419642 — Kamide K et al., *Hypertens Res* 2005. A novel missense mutation, F826Y, in the MR gene in Japanese hypertensives](https://doi.org/10.1291/hypres.28.703)
- [PMID 20535141 — Ramírez-Salazar M et al., *J Hum Hypertens* 2011. CYP11B2 (C-344T) and MR (S810L) polymorphisms with gestational hypertension](https://pubmed.ncbi.nlm.nih.gov/20535141/)
- [PMID 41487602 / PMC12756607 — Gavriilidis E et al., *Metabol Open* 2025;29:100429. First European case of Geller syndrome complicated with hypokalemic nephropathy: case report and literature review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12756607/)
- [PMID 41064623 / PMC12503471 — Tse JD et al., *Case Rep Nephrol Dial* 2025;15:177–182. The diagnostic challenge of potassium-wasting and hypertension in pregnancy](https://pmc.ncbi.nlm.nih.gov/articles/PMC12503471/)
- [PMID 35898361 / PMC9308893 — Hindosh N et al., *Cureus* 2022. Geller syndrome: a rare cause of persistent hypokalemia during pregnancy](https://pmc.ncbi.nlm.nih.gov/articles/PMC9308893/)
- [PMID 40115718 / PMC11925403 — Valiveti D et al., *Cureus* 2025. Refractory hypokalemia of pregnancy: a rare case of non-aldosterone mediated hypokalemia](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11925403/)
- [PMID 34104455 — Pintavorn P et al., *Can J Kidney Health Dis* 2021. Recurrent hypokalemia during pregnancies associated with nonaldosterone-mediated renal potassium loss](https://doaj.org/article/477138a98e8248fbbc0b666519b2d7b0)
- [PMID 40441250 — Kwon L et al., *Medicine (Baltimore)* 2025. Hypertension and hyperkalemia associated with Pro701Leu mutation in the NR3C2 gene](https://pubmed.ncbi.nlm.nih.gov/40441250/)
- [PMID 9689096 / PMC21354 — Berger S et al., *PNAS* 1998;95:9424–9429. Mineralocorticoid receptor knockout mice: pathophysiology of Na⁺ metabolism](https://pmc.ncbi.nlm.nih.gov/articles/PMC21354/)
- [PMID 16195247 — Hu X, Funder JW, *Mol Endocrinol* 2006. The evolution of mineralocorticoid receptors](https://pubmed.ncbi.nlm.nih.gov/16195247/)
- [PMID 21343255 — Kassahn KS et al., *Endocrinology* 2011. Mineralocorticoid receptors: evolutionary and pathophysiological considerations](https://pubmed.ncbi.nlm.nih.gov/21343255/)
- [MedGen concept C1854631 (UID 343170) — Pseudohyperaldosteronism type 2](https://www.ncbi.nlm.nih.gov/medgen/C1854631)
- [KEGG DISEASE H00603 — Hypertension exacerbated in pregnancy](https://www.kegg.jp/entry/H00603)
- [ClinVar VCV000008557 — NM_000901.5(NR3C2):c.2429C>T (p.Ser810Leu)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=8557)
- [ClinVar VCV003407677 — NM_000901.5(NR3C2):c.2102C>T (p.Pro701Leu)](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=3407677)
- [ClinVar Miner — submissions for NM_000901.5(NR3C2):c.2429C>T](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_000901.5%28NR3C2%29%3Ac.2429C%3ET%20%28p.Ser810Leu%29)
- [GeneBe — rs41511344](https://genebe.net/variant/hg38/rs41511344)
- [UniProt/Expasy variant page VAR_015626 (P08235 S810L)](https://web.expasy.org/variant_pages/VAR_015626.html)
- [NCBI Gene 4306 — NR3C2](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=gene&retmode=json&id=4306)
- [HGNC:7979 — NR3C2](https://rest.genenames.org/fetch/symbol/NR3C2)
- [Ensembl ENSG00000151623 — NR3C2](https://rest.ensembl.org/lookup/id/ENSG00000151623?content-type=application/json)
- [EBI OLS4 — ontology term lookups (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon)](https://www.ebi.ac.uk/ols4/api/search)
- [RCSB PDB 1YA3 — mineralocorticoid receptor S810L ligand-binding domain](https://www.rcsb.org/structure/1YA3)
- [RCSB PDB 2AA2 — ligand-mediated hydrogen bond network required for MR activation](https://www.rcsb.org/structure/2AA2)
- [MedlinePlus Genetics — NR3C2 gene](https://medlineplus.gov/genetics/gene/nr3c2)
- [Genomics England PanelApp — NR3C2, extreme early-onset hypertension](https://panelapp.genomicsengland.co.uk/panels/314/gene/NR3C2)
- [Yale School of Medicine — a genetic cause for hypertension during pregnancy (institutional account of the index case)](https://medicine.yale.edu/news/yale-medicine-magazine/article/a-genetic-cause-for-hypertension-during-pregnancy)
- [LOVD shared disease #02533 (title only; page returned HTTP 403)](https://databases.lovd.nl/shared/diseases/02533)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 31 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 18 |
| Quoted claims **not** found in source | 7 |
| References weighed for topical relevance | 31 |
| On topic | 25 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:18284228` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

6 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26203193` *(abstract only)*: "**Patients harboring this mutation develop early onset hypertension before the age of 15**"
  - closest text in source: "Moreover, we showed that, in contrast to spironolactone, which activates the S810L mutant MR responsible for a severe form of early onset hypertension, finerenone displays strict antagonistic properties"
- `PMID:40115718` *(abstract only)*: "presented to the emergency department on seven separate occasions for elevated blood pressure"
  - closest text in source: "This report describes the case of a 25-year-old female patient with a history of alpha-1 antitrypsin deficiency who presented with symptomatic hypokalemia refractory to treatment in her third trimester."
- `PMID:26203193` *(abstract only)*: "Progesterone, spironolactone, and eplerenone behave as full agonists at MR^S810L^"
  - closest text in source: "Although steroidal antagonists such as spironolactone and eplerenone are clinically useful for the treatment of cardiovascular diseases, they are associated with several side effects"
- `PMID:26203193` *(abstract only)*: "a key residue to define the agonist or antagonist behavior of the ligand"
  - closest text in source: "Molecular modeling and mutagenesis approaches allowed identification of Ser-810 and Ala-773 as key residues for the high MR selectivity of finerenone"
- `PMID:26203193` *(abstract only)*: "Patients harboring this mutation develop early onset hypertension before the age of 15"
  - closest text in source: "Moreover, we showed that, in contrast to spironolactone, which activates the S810L mutant MR responsible for a severe form of early onset hypertension, finerenone displays strict antagonistic properties"
- `PMID:26203193` *(abstract only)*: "Progesterone, spironolactone, and eplerenone behave as full agonists at MR^S810L^"
  - closest text in source: "Although steroidal antagonists such as spironolactone and eplerenone are clinically useful for the treatment of cardiovascular diseases, they are associated with several side effects"
- `PMID:41487602`: "Eplerenone 50 mg daily failed to keep potassium above 3 mEq/L"
  - closest text in source: "Eplerenone 50 mg qd was administered but failed to maintain potassium levels more than 3 mEq/L"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 66 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 58 |
| Terms named correctly | 51 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011517` (8 mentions) - the report calls it "MONDO", "pseudohyperaldosteronism type 2"; MONDO calls it **pseudohyperaldosteronism type 2**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0024664` (1 mention) - the report calls it "gestational hypertension"; MONDO calls it **hypertension, pregnancy-induced**, and lists "gestational hypertension" among its other names
- `HP:0001095` (3 mentions) - the report calls it "Severe hypertension", "Hypertensive retinopathy"; HP calls it **Hypertensive retinopathy**
- `HP:0003351` (4 mentions) - the report calls it "Low plasma renin activity", "Decreased circulating renin concentration"; HP calls it **Decreased circulating renin concentration**, and lists "Low plasma renin activity" among its other names
- `HP:0004319` (5 mentions) - the report calls it "Decreased circulating aldosterone level", "Decreased circulating aldosterone concentration"; HP calls it **Decreased circulating aldosterone concentration**
- `GO:0033143` (1 mention) - the report calls it "intracellular steroid hormone receptor signaling pathway"; GO calls it **regulation of intracellular steroid hormone receptor signaling pathway**
- `CHEBI:34671` (1 mention) - the report calls it "deoxycorticosterone"; CHEBI calls it **Deoxycorticosterone acetate**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011517` - called "MONDO", "pseudohyperaldosteronism type 2"
- `HP:0001095` - called "Severe hypertension", "Hypertensive retinopathy"
- `HP:0003351` - called "Low plasma renin activity", "Decreased circulating renin concentration"
- `HP:0004319` - called "Decreased circulating aldosterone level", "Decreased circulating aldosterone concentration"
- `CHEBI:747008` - called "finerenone", "Finerenone"
- `NCIT:C92814` - called "Induction of labor", "Induction of Labor"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:605115` (1 mention), reported as "HYPERTENSION, EARLY-ONSET, AUTOSOMAL DOMINANT, WITH SEVERE EXACERBATION IN PREGNANCY"
- `OMIM:600983` (1 mention), reported as "NR3C2"
- `ORPHA:88660` (2 mentions), reported as "Orphanet"
- `NC_000004.12:148152549` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0000822` (2 mentions)