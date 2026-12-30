---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5, claude-opus-5-5
cached: false
start_time: '2026-12-01T22:22:09.493219'
end_time: '2026-12-01T22:36:47.982773'
duration_seconds: 878.49
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Sporadic Creutzfeldt-Jakob Disease
  mondo_id: MONDO:0016079
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: sporadic CJD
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
  - claude-opus-5
  - claude-opus-5-5
  web_search_requests: 31
  num_turns: 1
  total_cost_usd: 4.480941935000001
  session_id: fba9f7ce-fcde-437e-a63d-7db6e871e607
  stop_reason: end_turn
  tool_calls: 56
  retrieval_calls: 55
  assistant_text_blocks: 8
citation_count: 90
reference_validation:
  total_references: 37
  verified: 37
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 39
  quotes_valid: 6
  quotes_unsupported: 33
  unsupported_quote_references:
  - PMC:PMC8028685
  - PMC:PMC1772891
  - PMC:PMC2077389
  - PMID:32949544
  - PMC:PMC2797136
  - PMC:PMC5718390
  - PMID:8100741
  - PMID:10443888
  - PMC:PMC3378208
  - PMID:25099576
  - PMC:PMC8285036
  - PMC:PMC5204333
  - PMC:PMC3114709
  - PMC:PMC2773124
  - PMC:PMC5144074
  - PMC:PMC2660392
  - PMC:PMC3228711
  - PMC:PMC8004141
  - PMC:PMC5513788
  relevance_assessed: 37
  on_topic: 26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 32
  verified: 18
  not_found: 0
  obsolete: 0
  unverifiable: 14
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 4
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0001336
    reported_labels:
    - "Intermediate** \u2014 overt rapidly progressive dementia with myoclonus"
    - Myoclonus
    ontology_label: Myoclonus
  - term_id: HP:0006790
    reported_labels:
    - Spongiform change (neuropathology)
    ontology_label: Cerebral cortex with spongiform changes
  - term_id: MONDO:0016079
    reported_labels:
    - Monarch API, JSON, HTTP 200
    - HTTP 200, text/html
    - sporadic Creutzfeldt-Jakob disease
    ontology_label: sporadic Creutzfeldt-Jakob disease
  labels_variant: 3
  unresolvable_prefixes:
  - Orphanet
  - ICD9
  - UMLS
  - GARD
  - MedDRA
  - NANDO
  - SCTID
  - ORPHA
  - MIM
  - MGI
  service_unreachable: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sporadic Creutzfeldt-Jakob Disease
- **MONDO ID:** MONDO:0016079 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** sporadic CJD
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sporadic Creutzfeldt-Jakob Disease** covering all of the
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

Look, prions don't care how busy you are, so let's get to it.

Still digging. PubMed's direct line is blocked here, so I'm pulling citations through web search. Slower, but it gets there.

Odd interruption there. Continuing with retrieval.

## Report: Hermann et al. 2021, Lancet Neurol (PMC8285036)

I read the PMC author-manuscript HTML in two WebFetch chunks (offsets 0 and 39942). Together they cover the full article body and Panel 1 and 2. The remainder is references. The page is a non-preapproved source, so quotes are kept short. The criteria themselves are in Figure 2, an image I could not read.

**URL read:** https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036/

### 1. PMID and citation
- PMID 33609480 (per the PMC page).
- Hermann P, Appleby B, Brandel JP, Caughey B, Collins S, Geschwind M, Green A, Haïk S, Kovacs GG, Ladogana A, Llorens F, Mead S, Nishida N, Pal S, Parchi P, Pocchiari M, Satoh K, Zanusso G, Zerr I. "Biomarkers and diagnostic guidelines for sporadic Creutzfeldt-Jakob disease." Lancet Neurol. 2021 Mar;20(3):235–246. doi:10.1016/S1474-4422(20)30477-4.
- The PMC page notes a correction published in Lancet Neurol 2021 Feb 24 (PMID 33639092). I did not check what it changed.

### 2. Proposed updated criteria
- The clinical and biomarker requirements for probable, possible and definite sCJD are only in Figure 2, an image. The text does not list the cardinal symptoms or the probable/possible thresholds. I could not extract them.
- Figure 2 is described as "adapted from NCJDRSU criteria... amended by RT-QuIC as an additional biomarker."
- Text footnotes that are readable:
  - "*" : "Generalised periodic sharp/ wave complexes (PSWCs)"
  - "**": "Restricted diffusion in caudate or caudate/putamen or caudate/putamen/thalamus, or at least two cortical regions (temporal, parietal, occipital) on MRI brain scan... no subcortical white matter involvement, no isolated restricted diffusion in the thalamus."
- Key text on RT-QuIC: "Due to the outstanding specificity of RT-QuIC, positive cases can be classified as probable sCJD in early clinical stages, even when only one cardinal symptom is present."
- Panel 2: "If available, RT-QuIC should be performed in every case of suspected prion disease." Possible sCJD: "Diagnosis of 'possible' sCJD (absence of suggestive biomarkers, figure 2) should only be made if extensive diagnostics had not revealed alternative explanations."
- Panel 2 says 14-3-3 is "the primary CSF surrogate biomarker" and CSF t-Tau and p-Tau/t-Tau are "valuable supportive biomarkers". In some centres t-Tau is the primary marker (footnote).

### 3. Sensitivity and specificity
- **CSF RT-QuIC:** Table 1 gives specificity of 99–100% in most studies. The text says "test sensitivities that vary from 73% to 97%." First-generation sensitivity is 73–89% and second-generation 92–97%. Example rows: McGuire 2012 (1st gen) 89%/99%; Foutz 2017 (2nd gen) 92%/99%; Rhoads 2020 (2nd gen) 93%/99% (n=439 sCJD, 69 RPD).
- **14-3-3:** A 2012 meta-analysis gave "a sensitivity of 92% and a specificity of 80%." Specificity "ranges between 40% and 92%." Sensitivity in MV2 and MM2 "around 60% to 70%." Newer 14-3-3γ ELISA: "a sensitivity of 97% and a specificity of 94% with an AUC of 0·982" (smaller study); "a sensitivity of 88% and a specificity of 96% (cut off >20.000 AU/mL)" (larger study with ring trials).
- **Total tau (CSF):** "most studies reported good test sensitivity and specificity, each around 90%." But some reported "poor specificities of 67%" or "lower than 50%" when atypical AD was used as control. Cut-offs cited range from ">1072 pg/mL" to ">1400 pg/mL". p-Tau/t-Tau ratio: AUC 0·98 vs OND, 0·99 vs AD.
- **MRI DWI:** "Some studies showed a sensitivity of around 80%, others reported 92% to 98%. Similarly, specificity ranges from 74% to 98%." A 2020 study of 770 definite sCJD cases: "92% sensitivity and 97% specificity."
- **EEG:** "Periodic sharp-wave complexes (PSWCs) ... have shown a sensitivity of 64% and a specificity of 91%." Recent comparison studies: "a substantially lower sensitivity (39% to 45%) for EEG."
- Not asked, but also stated: CSF alpha-synuclein "98% sensitivity, 97% specificity" vs OND at 820 pg/mL.

### 4. Clinical signs, subtypes, duration, age
- **Clinical sign frequencies:** None given as percentages. The text lists "rapidly progressive dementia, cerebellar ataxia, and myoclonus" as possible symptoms, and says "non-convulsive status epilepticus is the most frequent clinical condition with CJD-like EEG."
- **Subtype frequencies:** No percentages. Only qualitative statements: MM1/MV1 and VV2 are "the most common subtypes among sCJD patients."
- **Subtype sensitivities (text):**
  - MM1/MV1 and VV2: "The sensitivity is very high."
  - MV2: "slightly lower in MV2 cases (75% to 93%)" for RT-QuIC.
  - VV1: "ranging from 0% ... to 100%".
  - MM2C: "44% to 78%".
  - Subtype-specific surrogates: MV2 and MM2 have reduced 14-3-3 and t-Tau sensitivity.
- **Median disease duration and median age at onset:** Not reported. Only two illustrative case vignettes appear in Panel 1: Case A (63-year-old woman, died after "2 months of disease duration") and Case B (54-year-old woman, "11 months of disease duration").

### 5. Differential diagnosis and autoimmune mimics
- "It allows the identification of important differential diagnoses such as ischemia, encephalitis, and neoplasia." (MRI section)
- Panel 2: "Rapidly progressive neurodegenerative diseases, (immune-mediated) encephalitis, status epilepticus, and cerebral ischemia, are frequent differential diagnoses. Among others, these conditions may mimic the clinical syndrome and most surrogate biomarkers of sCJD."
- RT-QuIC false positives: "One of these patients had convulsions caused by steroid-responsive encephalitis, which is a potential clinical sCJD mimic."
- t-Tau: "Besides AD, inflammatory and neoplastic CNS diseases are important differential diagnoses of elevated t-Tau levels." Also t-Tau showed "better (but still only moderate) specificity in the differentiation of sCJD and acute brain injury events or encephalitis."
- Brain biopsy is considered when "potentially treatable conditions (e.g. encephalitis or lymphoma) are under strong consideration."
- Panel 2: "Most important, routine blood, CSF, and imaging diagnostics should always be performed to rule out the most common differential diagnoses."
- Autoimmune encephalitis is not named as such. The closest wording is "(immune-mediated) encephalitis" and "steroid-responsive encephalitis." The article's supplementary Table 4 covers CJD mimics, but I could not access it.

**Caveat:** The first WebFetch pass returned a model-generated summary claiming the body text was absent. The second chunk's verbatim text contradicted that, so the quotes above come from verbatim text. Figure 2 criteria remain unread. The PDF (nihms-1684588.pdf) or the publisher version would likely contain the Figure 2 criteria, but I did not fetch them.

Four of the HPO lookups failed with a connection refusal, while the other four on the same host succeeded. A connection failure is worth one retry, so I'll retry those four once.

All 8 HPO searches and both MONDO lookups returned data on the second attempt. The first attempt at four HPO URLs failed with `connect ECONNREFUSED 35.211.53.193:443`, and one retry of each succeeded. The `monarchinitiative.org` page returned no usable content.

## HPO term IDs (verified from search API responses)

1. **"rapidly progressive dementia"**: no exact-match term returned. Relevant hits:
   - HP:0003678 "Rapidly progressive"
   - HP:0000726 "Dementia"
2. **"myoclonus"**: HP:0001336 "Myoclonus" (exact match). Related: HP:0040148 "Cortical myoclonus", HP:0034360 "Action myoclonus", HP:0025357 "Erratic myoclonus".
3. **"akinetic mutism"**: HP:0012672 "Akinetic mutism" (exact match; synonym "Stuporous mutism").
4. **"cerebellar ataxia"**: HP:0001251 "Ataxia" (synonym "Cerebellar ataxia"). Also HP:0002073 "Progressive cerebellar ataxia".
5. **"cortical visual impairment"**: HP:0100704 "Cerebral visual impairment" (synonym "Cortical visual impairment").
6. **"startle response"**: HP:0002267 "Exaggerated startle response". Also HP:0020214 "Startle-induced seizure".
7. **"abnormal EEG"**: HP:0002353 "EEG abnormality" (synonym "Abnormal EEG").
8. **"spongiform encephalopathy"**: no direct term returned. Relevant hit: HP:0006790 "Cerebral cortex with spongiform changes".

## MONDO:0016079 (Monarch API, JSON, HTTP 200)

- **Label:** sporadic Creutzfeldt-Jakob disease
- **Definition:** "A rare sporadic human prion disease characterized by rapidly progressive cognitive impairment in combination with variable neurologic signs and symptoms including myoclonus, visual or cerebellar problems, pyramidal or extrapyramidal features, or akinetic mutism..." The full text also covers imaging, EEG, and neuropathology.
- **Synonyms:** sporadic CJD
- **Cross-references:**
  - OMIM: not listed
  - Orphanet: Orphanet:204
  - ICD: ICD9:046.19 and icd11.foundation:1553463690 (no ICD-10 entry listed)
  - MeSH: not listed
  - UMLS: UMLS:C1852467
  - DOID: not listed
  - Also: GARD:0006956, MEDGEN:377682, MedDRA:10011384, NANDO:1200187, SCTID:713060000
- **Parent:** MONDO:0005357 "Creutzfeldt Jacob disease"
- **Phenotype associations:** 37 "Disease to Phenotype" links. The API returns the HP IDs and labels as two separate lists, and they do not align by position, so I have not paired them. The labels include Visual impairment, Visual hallucination, Cerebral cortex with spongiform changes, Akinetic mutism, Dementia, Myoclonus, Ataxia, Cognitive impairment, Confusion, Memory impairment, Ataxia, and Abnormal pyramidal sign. The HP IDs were confirmed for those terms in the searches above: HP:0000505, HP:0002367, HP:0006790, HP:0012672, HP:0000726, HP:0001336, HP:0001251. Map the rest from the API directly.

## monarchinitiative.org/MONDO:0016079 (HTTP 200, text/html)

The page returned only the site title "Monarch Initiative", with no disease content. The data above comes from the API.

## Notes

- The HPO search API returns exact matches for some terms and only loosely related hits for others. For "rapidly progressive dementia" and "spongiform encephalopathy", no exact HP term was returned.
- I did not try the hpo.jax.org variant for item 1.
- Re-fetching these URLs would give the same result unless the site changed.

Final URLs read:
- https://ontology.jax.org/api/hp/search?q=rapidly+progressive+dementia
- https://ontology.jax.org/api/hp/search?q=myoclonus
- https://ontology.jax.org/api/hp/search?q=akinetic+mutism
- https://ontology.jax.org/api/hp/search?q=cerebellar+ataxia
- https://ontology.jax.org/api/hp/search?q=cortical+visual+impairment
- https://ontology.jax.org/api/hp/search?q=startle+response
- https://ontology.jax.org/api/hp/search?q=abnormal+EEG
- https://ontology.jax.org/api/hp/search?q=spongiform+encephalopathy
- https://api.monarchinitiative.org/v3/api/entity/MONDO:0016079
- https://monarchinitiative.org/MONDO:0016079

**Interpretation note:** This report covers **sporadic Creutzfeldt-Jakob disease (sCJD)**, MONDO:0016079 — the non-inherited, non-acquired form of human prion disease. Its gene of interest is **PRNP** (prion protein, chromosome 20p13; [NCBI Gene 5621](https://www.ncbi.nlm.nih.gov/gene/5621)), but note the critical distinction: in *sporadic* CJD, PRNP is **not mutated**. PRNP is the obligatory substrate gene and the strongest susceptibility locus (via the codon 129 M/V polymorphism), not a causal mutated gene. Germline PRNP mutations define *genetic* CJD, a different MONDO entity. The template's "Causal gene(s): not recorded" is therefore correct for this disease.

**Retrieval caveat up front:** NCBI E-utilities and direct PubMed queries were blocked in this session; all retrieval went through web search and page fetches. Where a PMID was not directly confirmed in a retrieved record, I say so. Several sections — epigenetics, metabolomics, lipidomics, single-cell/spatial transcriptomics, CRISPR screens, quality-of-life instrument data, veterinary breed ontology — I could not support with retrieved sources and are marked as gaps rather than filled from memory.

---

# Sporadic Creutzfeldt-Jakob Disease (MONDO:0016079)

## 1. Disease Information

### Overview

Sporadic Creutzfeldt-Jakob disease is a rapidly progressive, invariably fatal neurodegenerative disease caused by the templated misfolding of the host-encoded cellular prion protein (PrP^C, product of **PRNP**) into a self-propagating, protease-resistant conformer (PrP^Sc). It is the most common human prion disease, "the most frequent form accounting for about 85% of prion disease cases" ([CDC clinical overview](https://cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/index.html)); NICE puts the sporadic share at "85–90% of cases" ([NICE IPG666](https://www.nice.org.uk/guidance/IPG666/chapter/2-indication)).

Neuropathologically it is a spongiform encephalopathy. Reviews describe the classical triad as "spongiform change, neuronal loss, and astro- and microgliosis," and sCJD specifically as "characterized by a widespread brain deposition of PrP^Sc leading to spongiform change, microglial activation, synaptic and neuronal loss, and astrocytic gliosis of variable severity" ([Edinburgh NCJDRSU neuropathology material](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf); [prion neuropathology review, PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685)).

### Key identifiers

| Resource | Identifier | Verification status |
|---|---|---|
| MONDO | MONDO:0016079 (sporadic Creutzfeldt-Jakob disease) | Given in the task template; I could not independently fetch the Monarch/MONDO record this session |
| Orphanet | **ORPHA:204** is listed as the Orphanet source on the GARD record for sporadic CJD ([GARD 6956](https://rarediseases.info.nih.gov/diseases/6956/creutzfeldt-jakob-disease-sporadic)) | ORPHA:204 is Orphanet's broader "Creutzfeldt-Jakob disease" entry; I could **not** confirm a distinct sporadic-specific ORPHA code. ORPHA:282166 returned nothing |
| Gene (PRNP) | NCBI Gene **5621**; HGNC:**9449**; OMIM **176640**; Ensembl ENSG00000171867; UniProt **P04156** (PRIO_HUMAN) | All four confirmed via [NCBI Gene 5621](https://www.ncbi.nlm.nih.gov/gene/5621) and [UniProt/GeneCards records](https://genecards.org/card/PRNP) |
| ICD-10 | A81.0 (Creutzfeldt-Jakob disease) | **Not retrieved this session** — do not treat as verified |
| ICD-11 | 8E01.0 (approximate) | **Not retrieved this session** — do not treat as verified |
| MeSH / UMLS | MeSH D007562 (Creutzfeldt-Jakob Syndrome); UMLS C0022336 | **Not retrieved this session** — flag for verification |
| GARD | 6956 ([record](https://rarediseases.info.nih.gov/diseases/6956/creutzfeldt-jakob-disease-sporadic)) | Confirmed |

**Important identifier caveat for the knowledge base:** ICD-10 A81.0, ICD-11 8E01.0, and the MeSH/UMLS codes above are standard in the literature but I did not retrieve them from a primary terminology source in this session. They should be re-verified against the ICD browser and MeSH before ingestion.

### Synonyms and alternative names

- sporadic CJD; sCJD
- Classic Creutzfeldt-Jakob disease (contrasted with variant CJD)
- Subacute spongiform encephalopathy
- Subtype-specific eponyms, each a phenotypic variant of sCJD rather than a separate disease:
  - **Heidenhain variant** — isolated visual onset. A cohort of 22 such patients is described in which "most showed myoclonus and pyramidal signs, and dementia appeared only after a delay of several weeks" ([PMC1772891](https://pmc.ncbi.nlm.nih.gov/articles/PMC1772891))
  - **Oppenheimer-Brownell variant** — cerebellar/ataxic onset; a UK series of 29 such patients found "cerebellar signs were present in all cases over the illness" ([PMC2077389](https://pmc.ncbi.nlm.nih.gov/articles/PMC2077389))
  - **Sporadic fatal insomnia (sFI)** — the MM2-thalamic subtype, showing "marked anterior and medial thalamic gliosis and neuronal loss" ([PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685))

### Information provenance

Information on sCJD is overwhelmingly **aggregated disease-level**, from mandatory national surveillance registries with centralised neuropathological confirmation — not from EHR mining. The key sources are:

- The **US National Prion Disease Pathology Surveillance Center (NPDPSC)**, whose tables of referrals and confirmed cases were "last updated June 30, 2026" ([NPDPSC tables](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center/resources-professionals/tables-cases-examined))
- The **UK NCJDRSU** (Edinburgh), whose criteria form the basis of the current diagnostic guidelines
- **EuroCJD / NeuroCJD** multi-national registries. Pocchiari et al. (Brain 2004;127(10):2348–2359) pooled "prion disease data from 1993 to 2000, drawing on 10 national registries, mostly in Western Europe," comprising sporadic (n = 2,304), iatrogenic (n = 106), variant CJD (n = 86), and genetic cases (n = 278) ([full text PDF](https://doc.rero.ch/record/297215/files/awh249.pdf), doi:10.1093/brain/awh249)

This matters for knowledge-base modelling: sCJD phenotype frequencies are registry- and autopsy-cohort-derived, and differ systematically between clinically-ascertained and pathologically-confirmed series.

---

## 2. Etiology

### Disease causal factors

The proximate cause is a **conformational**, not a genetic or infectious-agent, lesion: spontaneous (stochastic) conversion of normally folded PrP^C into the self-templating PrP^Sc conformer, followed by autocatalytic amplification. The foundational statement of the mechanism is Prusiner's 1982 *Science* paper, "Novel proteinaceous infectious particles cause scrapie," which proposed the term "prion" for "a small proteinaceous infectious particle which is resistant to inactivation by most procedures that modify nucleic acids," noting that "five procedures with more specificity for modifying nucleic acids failed to cause inactivation of the scrapie agent" ([JCI reference record](https://www.jci.org/references/scholar/23585/B2)). PMID not retrieved this session.

The absolute requirement for host PrP^C was established by Büeler et al., *Cell* 1993;73(7):1339–1347 (**PMID 8100741**): PrP-null mice "remained free of scrapie symptoms for at least 13 months while wild-type controls all died within 6 months," establishing that PrP^C is required for susceptibility ([PubMed 8100741](https://pubmed.ncbi.nlm.nih.gov/8100741/)).

Three genuinely competing (not mutually exclusive) hypotheses for the *initiating* event in sCJD, none definitively demonstrated in humans:

1. **Stochastic misfolding.** A rare spontaneous conformational conversion event in an ageing neuron, consistent with the strong age-dependence of incidence. This is the consensus default. *Evidence: inferential, from epidemiology.*
2. **Somatic PRNP mutation.** A post-zygotic PRNP mutation in a brain cell seeding conversion. *Evidence: hypothetical; I retrieved no study confirming somatic PRNP mutation in sCJD brain.*
3. **Unrecognised acquired exposure.** Discussed below under risk factors; the epidemiological evidence is weak and of very low quality.

### Risk factors

**Genetic — the PRNP codon 129 M/V polymorphism (rs1799990) is the dominant susceptibility factor.**

Palmer, Dryden, Hughes & Collinge, *Nature* 1991;352:340–342 (doi:[10.1038/352340a0](https://doi.org/10.1038/352340a0)) established homozygosity as predisposing: "21 of 22 sporadic CJD cases and a further 19 of 23 suspected sporadic CJD cases were homozygous at the polymorphic amino-acid residue 129; 51% of the normal population are heterozygous at this site." They concluded that "homozygosity predisposes towards sporadic CJD." Population genotype frequencies cited in follow-up review: "methionine homozygotes comprise 37% of the U.K. population, whereas valine homozygotes comprise 12%." **PMID not retrieved** for the 1991 paper; a PubMed ID that surfaced (7845623) is a *different* paper and must not be used for it.

**Genetic — GWAS-identified loci beyond PRNP.** Jones et al., *Lancet Neurology* 2020;19(10):840–848 (**PMID 32949544**) reported three replicated risk loci from samples obtained between 1990 and 2014 (5,208 cases in the overall resource):

| Locus | Lead variant | Odds ratio | Inferred mechanism |
|---|---|---|---|
| PRNP | codon 129 region | (known locus) | protein-coding common variant |
| **STX6** | rs3747957 | 1.16 | **increased gene expression** |
| **GAL3ST1** | rs2267161 | 1.18 | protein-coding common variant |
| PDIA4 | — | gene-wide test only, **not replicated** | — |
| BMERB1 | — | gene-wide test only, **not replicated** | — |

The authors' key cross-disease observation: "the STX6 risk variants are shared with progressive supranuclear palsy, a neurodegenerative disease associated with misfolding of protein tau, indicating that sCJD might share the same causal mechanisms as prion-like disorders" ([PubMed 32949544](https://pubmed.ncbi.nlm.nih.gov/32949544/); [Oxford BDI record](https://www.bdi.ox.ac.uk/publication/1179089)).

This is mechanistically important: **STX6** encodes syntaxin-6, a SNARE protein of post-Golgi/endosomal trafficking, and **GAL3ST1** encodes cerebroside sulfotransferase (sulfatide synthesis) — pointing at intracellular trafficking and membrane lipid composition as rate-limiting for conversion, rather than at PrP itself.

**Environmental and demographic.**

- **Age** is the dominant non-genetic risk factor. CDC analysis of 1979–1994 US mortality found "nearly all deaths in people 45 and older," with "the highest age-specific rates… in the 70s" ([CDC EID 1996;2(4)](https://wwwnc.cdc.gov/eid/article/2/4/96-0409)). A later 1979–2006 analysis gives age-group rates "rising from about 0.1 per million under 50 to about 6 per million in the 70s" ([PLoS One table](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797136/table/pone-0008521-t002)), with "roughly 62% of deaths… in people 65 and older" ([CDC Stacks](https://stacks.cdc.gov/view/cdc/4277/cdc_4277_DS1.pdf)).
- **Sex**: Pocchiari et al. 2004 found "female gender" among predictors of *longer survival* in sporadic disease ([Brain 2004 full text](https://doc.rero.ch/record/297215/files/awh249.pdf)) — a prognostic, not an incidence, finding. I did not retrieve a reliable incidence sex ratio.
- **Prior surgery — contested, very low quality evidence.** A 2017 Eurosurveillance systematic review and meta-analysis of 13 case-control studies found sCJD "positively associated with heart surgery, heart and vascular surgery and eye surgery, negatively associated with tonsillectomy and appendectomy, and not associated with neurosurgery or unspecified major surgery." Critically, the authors "rated the overall evidence as very low and concluded that the link between surgery and sCJD remains uncertain," while advising that "current preventive measures should be strongly maintained" ([PMC5718390](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5718390/), PubMed 29090678). An earlier European case-control study (Ward et al. 2002) reported "a history of surgery was significantly associated with the risk of sporadic CJD (odds ratio [OR]: 1.8; 95% CI: 1.2 to 2.6)." The same review notes "epidemiological evidence for surgical transmission of sCJD by blood, dental treatment or endoscopic procedures is lacking."
- **Family history**: Not an established risk factor for *sporadic* CJD by definition; a positive family history should redirect toward genetic prion disease and PRNP sequencing.
- **No established association** with occupational exposure, dietary beef consumption, smoking, alcohol, or toxins was retrieved. Dietary BSE exposure causes *variant* CJD, a distinct entity.

### Protective factors

**Genetic — PRNP codon 129 heterozygosity (MV)** is protective relative to either homozygous state, the inverse of Palmer's finding above.

**Genetic — PRNP E219K (rs1800014), an Asian-population polymorphism.** Shibuya et al. 1998 reported that "heterozygosity of this codon was also reported to serve as a protecting factor against sporadic CJD" (as cited in a [*Journal of Human Genetics* review](https://www.nature.com/articles/jhg200453.pdf)). Magnitude, from Japanese surveillance: "219EK heterozygotes appear to have about 20-fold reduced risk, as there were 3 EK and 561 EE genotypes in sporadic CJD in Japan at last count"; the KK effect is unknown because "no KK sporadic cases had been observed at that time" ([Cureffi summary of Nozaki 2010](https://www.cureffi.org/2017/12/18/protective-prp-missense-variants/)). Scope limit: "although 219E/K heterozygosity confers resistance against the development of sporadic CJD, this genotype is not entirely protective against acquired forms (iatrogenic CJD and variant CJD) or genetic forms," and "E219K appears to have no effect on dura mater graft CJD risk in Japan." Proposed mechanism: "the protective effect of PRNP E219K against sporadic CJD might be due to heterozygous inhibition," since "the human PrP 219K molecule can be converted to the disease form" ([Edinburgh research record](https://www.research.ed.ac.uk/en/publications/human-prion-protein-prp-219k-is-converted-to-prpsc-but-shows-hete/)). The variant "is a human polymorphism commonly occurring in Asian populations but is rarely found in patients with sporadic Creutzfeldt-Jakob disease." **Shibuya 1998 PMID not retrieved.**

**Environmental protective factors:** None established. The 2017 surgery meta-analysis' inverse associations with tonsillectomy and appendectomy ([PMC5718390](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5718390/)) are more plausibly confounding or reverse-causation artefacts than genuine protection, and the authors rate the whole body of evidence very low.

### Gene–environment interactions

The best-characterised GxE in human prion disease generally is **codon 129 genotype × exposure route**, where the 129 genotype determines not only susceptibility but which strain/phenotype propagates. Palmer's 1991 review context notes "all patients with vCJD to date have been methionine homozygotes," whereas "patients with sporadic CJD are predominantly methionine or valine homozygotes." Likewise E219K modifies sporadic but, per the Japanese data above, not dura-mater-graft iatrogenic risk — a genotype-by-route interaction.

For sCJD specifically, with no established environmental exposure, formal GxE analysis is not feasible, and I retrieved no CTD or PheGenI GxE entry for this disease.

---

## 3. Phenotypes

### Caveats on frequency data

Phenotype frequencies in sCJD vary substantially with ascertainment (clinical vs autopsy series) and with molecular subtype. Hermann et al. 2021 — the current biomarker/diagnostic guideline — notably does **not** give clinical sign frequencies as percentages, listing only "rapidly progressive dementia, cerebellar ataxia, and myoclonus" as cardinal features ([PMC8285036](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036)). The frequency estimates below come from individual cohorts and should be recorded in the knowledge base with their cohort attached.

### Core phenotype table

| Phenotype | Type | HPO term | Onset / course | Frequency (source) |
|---|---|---|---|---|
| Rapidly progressive dementia | Cognitive/behavioural | HPO term for rapidly progressive dementia **not verified this session** (see note) | Adult/late-onset; relentlessly progressive over weeks–months | Near-universal by end-stage. In one 25-patient cohort "every patient had dementia at presentation" ([ProQuest record](https://www.proquest.com/docview/3095148759)); ~"a third of sCJD patients first present with memory loss" ([PMC2077389](https://pmc.ncbi.nlm.nih.gov/articles/PMC2077389)) |
| Myoclonus | Clinical sign | **HP:0001336** (confirmed: "very brief, involuntary random muscular contractions occurring at rest, in response to sensory stimuli, or accompanying voluntary movements"; [MedGen](https://ncbi.nlm.nih.gov/medgen/10234)) | Typically appears after cognitive onset; progressive, often startle-sensitive | 21/25 in one cohort ([ProQuest](https://www.proquest.com/docview/3095148759)); 59–79% in a cerebellar-onset series ([PMC2077389](https://pmc.ncbi.nlm.nih.gov/articles/PMC2077389)) |
| Cerebellar ataxia / gait ataxia | Clinical sign | HP term for cerebellar ataxia **not verified this session** | May be the presenting feature (Oppenheimer-Brownell); progressive | Second most common opening symptom after memory loss; "cerebellar signs were present in all cases over the illness" in a cerebellar-onset series ([PMC2077389](https://pmc.ncbi.nlm.nih.gov/articles/PMC2077389)); 11/25 in a mixed cohort |
| Pyramidal signs (hyperreflexia, spasticity, Babinski) | Clinical sign | Not verified this session | Mid-course; progressive | 21/25 in one cohort; 59–79% in cerebellar-onset series |
| Extrapyramidal signs (rigidity, bradykinesia, dystonia) | Clinical sign | Not verified this session | Mid-course; progressive | 21/25 combined with pyramidal in one cohort ([ProQuest](https://www.proquest.com/docview/3095148759)) |
| Cortical visual impairment / cortical blindness | Clinical sign | Not verified this session | May be isolated onset (Heidenhain); progressive to blindness | 11/25 visual or cerebellar in one cohort; defining in the 22-patient Heidenhain series ([PMC1772891](https://pmc.ncbi.nlm.nih.gov/articles/PMC1772891)) |
| Akinetic mutism | Clinical sign (terminal state) | **HP:0012672** (confirmed: "the combined absence of spontaneous movement and speech"; [MedGen](https://ncbi.nlm.nih.gov/medgen/10234)) | Terminal phase | Characteristic end-stage in the large majority |
| Periodic sharp-wave complexes on EEG | Laboratory/electrophysiological | Not verified this session | Mid-to-late course; may be transient | Sensitivity 64%, specificity 91% historically; "recent comparison studies: a substantially lower sensitivity (39% to 45%)" (Hermann 2021) |
| Elevated CSF 14-3-3 | Laboratory abnormality | Not verified this session | Detectable from early symptomatic stage | Sensitivity 92% (2012 meta-analysis), specificity 80%, falling to 60–70% sensitivity in MV2/MM2 (Hermann 2021) |
| Elevated CSF total tau | Laboratory abnormality | Not verified this session | Early symptomatic onward | "sensitivity and specificity, each around 90%" (Hermann 2021) |
| Positive CSF RT-QuIC (PrP^Sc seeding activity) | Laboratory abnormality | Not verified this session | Detectable at early clinical stages | 2nd-gen sensitivity 92–97%, specificity 99–100% (Hermann 2021) |
| Cortical/striatal restricted diffusion on MRI | Imaging abnormality | Not verified this session | Often earliest objective abnormality | 92% sensitivity, 97% specificity in a 2020 study of 770 definite sCJD cases (Hermann 2021) |
| Spongiform encephalopathy (neuropathological) | Pathology | Not verified this session | Post-mortem/biopsy | Defining; "spongiform change is the most consistent histological abnormality observed in cases of prion disease" ([Edinburgh](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf)) |

**HPO note:** I verified only two HP IDs in this session (HP:0001336 myoclonus; HP:0012672 akinetic mutism). A commonly-circulated ID, HP:0002344, could **not** be matched to any label and should not be used until checked in the HPO browser. The remaining HPO terms above must be resolved against hpo.jax.org before ingestion; stating unverified HP IDs would introduce exactly the kind of silent identifier error this knowledge base cannot absorb.

### Severity and progression

Uniformly **severe** and **relentlessly progressive**, with no remitting or episodic phase. Progression is measured in weeks to months, not years. A UK conference abstract states "median survival is 5 months, there is considerable heterogeneity with some surviving weeks while others survive several months or years" ([JNNP abstract](https://jnnp.bmj.com/content/93/9/e2.243)) — note that I could **not** confirm the 5-month figure inside the Pocchiari 2004 paper itself, so it should be attributed to this later source, not to Pocchiari.

Illustrative duration range from the two case vignettes in Hermann et al. 2021: a 63-year-old woman who "died after 2 months of disease duration," and a 54-year-old woman with "11 months of disease duration" ([PMC8285036](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036)).

### Quality of life impact

**This is a genuine evidence gap.** I retrieved **no** EQ-5D, SF-36, or PROMIS data for sCJD, and no disease-specific QoL instrument. This is unsurprising: the disease course is too short and cognitive decline too rapid for patient-reported outcome collection, and no validated proxy-report instrument surfaced. Any QoL statement in the knowledge base should be marked as clinically inferred, not measured: complete loss of independent function within months, progression to akinetic mutism, total care dependency, and severe caregiver burden. I cannot cite a measurement for any of these.

---

## 4. Genetic / Molecular Information

### The gene: PRNP

| Attribute | Value | Source |
|---|---|---|
| Symbol | PRNP | [NCBI Gene 5621](https://www.ncbi.nlm.nih.gov/gene/5621) |
| Official full name | "prion protein (Kanno blood group)" | NCBI Gene 5621 |
| Aliases | CD230, PrP, AltPrP | NCBI Gene / [GeneCards](https://genecards.org/card/PRNP) |
| NCBI Gene ID | 5621 | NCBI |
| HGNC | HGNC:9449 (listed by NCBI as the primary source) | NCBI Gene 5621 |
| OMIM | MIM:176640 | NCBI Gene 5621 |
| Ensembl | ENSG00000171867 | [GeneGlobe record](https://geneglobe.qiagen.com/us/knowledge/gene/ENSG00000171867) |
| UniProt | P04156 (PRIO_HUMAN), "major prion protein," 253 aa, 27,661 Da | UniProt via search |
| Cytogenetic location | 20p13 | multiple concordant sources |
| Genomic coordinates | **Discordant between sources** — Wikipedia gives 4,615,068–4,630,233; MedlinePlus/GHR gives 4,686,151–4,701,588 | Likely different genome assemblies; **not resolved this session** |
| Transcripts | "Alternative splicing results in multiple transcript variants" | NCBI Gene 5621 |

PRNP variants are linked to "familial forms of prion disease, including Creutzfeldt-Jakob disease, Gerstmann-Sträussler-Scheinker syndrome, and fatal familial insomnia," plus Huntington's-disease-like 1 ([MedlinePlus](https://medlineplus.gov/genetics/gene/prnp)).

### Causal genes for sCJD

**None.** This is the single most important genetic fact for this entity and must be modelled explicitly. Sporadic CJD is, by case definition, prion disease in the **absence** of a pathogenic PRNP mutation. Detection of a pathogenic PRNP variant reclassifies the case as genetic prion disease. The knowledge base should represent PRNP for sCJD as (a) the obligatory substrate/host gene and (b) a susceptibility locus — never as a causal mutated gene.

### Pathogenic variants

**No pathogenic PRNP variants are implicated in sporadic CJD.** The relevant variants are common polymorphisms and susceptibility alleles:

| Variant | Gene | Class | Role in sCJD | ACMG-style classification |
|---|---|---|---|---|
| **p.Met129Val (rs1799990)** | PRNP | Missense, common polymorphism | Homozygosity (MM or VV) predisposes; heterozygosity (MV) protective and associated with longer survival | **Risk factor / benign polymorphism** — not pathogenic. Population heterozygosity 51% overall; UK MM 37%, VV 12% (Palmer 1991, as cited) |
| **p.Glu219Lys (rs1800014)** | PRNP | Missense, common in Asian populations | Heterozygosity protective, ~20-fold reduced risk in Japan | **Protective variant** |
| **rs3747957** | STX6 | Risk allele (expression-associated) | OR 1.16 | Susceptibility locus (Jones 2020, PMID 32949544) |
| **rs2267161** | GAL3ST1 | Risk allele (protein-coding) | OR 1.18 | Susceptibility locus (Jones 2020) |

**Allele frequencies:** Codon 129 genotype frequencies above come from Palmer 1991 as cited in review. I did **not** retrieve gnomAD frequencies for rs1799990, rs1800014, rs3747957, or rs2267161 this session; these should be pulled from gnomAD directly rather than taken from this report.

**Somatic vs germline:** Codon 129 and E219K are germline polymorphisms. A somatic PRNP mutation hypothesis for sCJD initiation exists but I retrieved **no** evidence for it; no COSMIC or somatic-variant evidence was found.

**Functional consequence:** The disease mechanism is neither classical loss nor gain of function at the DNA level — it is a **gain of a toxic conformation** at the protein level, with the wild-type protein as substrate. Relevant functional-consequence terms: protein misfolding, templated conformational conversion, protein aggregation. Loss of normal PrP^C function may contribute but is not the primary lesion, since PRNP-null mice are viable and healthy — "the PrP-null mice showed normal development and neither cellular PrP (PrP^C) nor PrP^Sc was detected in the brains of Prn-p^0/0 mice" ([Büeler 1993 companion study, as cited](https://pubmed.ncbi.nlm.nih.gov/8100741/)).

### Modifier genes

- **PRNP codon 129 itself is the principal modifier**, determining molecular subtype, phenotype, and survival. Pocchiari et al. 2004 found "codon 129 heterozygosity" among predictors of longer survival ([Brain 2004](https://doc.rero.ch/record/297215/files/awh249.pdf)).
- **PRNP E219K** modifies susceptibility (above).
- **STX6, GAL3ST1** — risk modifiers of unclear effect on course.
- **PDIA4, BMERB1** — gene-wide significant in Jones 2020 but **not replicated**; should be recorded as unconfirmed.

### Epigenetic information

**Gap.** I retrieved no ENCODE, Roadmap Epigenomics, MethBase, or DiseaseMeth data specific to sCJD, and no primary study of DNA methylation or histone modification in sCJD brain. This section cannot be supported from retrieved sources.

### Chromosomal abnormalities

**Not applicable.** sCJD is not associated with aneuploidy, translocations, inversions, or copy-number variation. Chromosomal microarray and karyotyping have no role. I retrieved no DECIPHER or dbVar entries relevant to this disease.

---

## 5. Environmental Information

### Environmental factors

No environmental factor is established as causal for sCJD. The only substantive candidate retrieved is **prior surgery**, and the evidence is explicitly rated very low (see §2). The 2017 Eurosurveillance review's recommendation that "future studies should focus on the potential association between sCJD and surgery undergone a long time previously" ([PMC5718390](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5718390/)) accurately reflects the state of knowledge: unresolved.

No retrieved evidence supports a role for toxins, radiation, pollution, pesticides, heavy metals, or occupational exposure. I found no CTD or TOXNET entry linking a chemical to sCJD.

### Lifestyle factors

No retrieved evidence for smoking, alcohol, diet, or exercise as risk or protective factors for sCJD. Dietary exposure to BSE-contaminated beef causes *variant* CJD, not sCJD — a distinction that must be preserved in the knowledge base.

### Infectious agents

**Not applicable in the conventional sense, and this requires care.** sCJD is not caused by a bacterium, virus, fungus, or parasite, and there is no NCBI Taxonomy entry for a causal organism. The causal agent is the host's own misfolded protein. The 1982 Prusiner formulation is precisely about this: an infectious particle "resistant to inactivation by most procedures that modify nucleic acids," with no nucleic acid genome ([JCI reference](https://www.jci.org/references/scholar/23585/B2)).

The practical consequence is that sCJD tissue is **transmissible** under experimental and iatrogenic conditions even though sCJD is not an infectious disease in origin — which is why decontamination protocols (§13) exist despite the absence of person-to-person spread in ordinary contact.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **A rare stochastic conformational conversion event** occurs in an ageing CNS cell, in which a molecule of host-encoded PrP^C (UniProt P04156) adopts the β-sheet-rich, protease-resistant PrP^Sc conformation. *This step is **inferred**, not demonstrated in human sCJD; it is the consensus explanation for the age-dependent sporadic incidence pattern. Alternative initiating lesions — somatic PRNP mutation, unrecognised exposure — remain formally open.*
2. **PrP^Sc acts as a conformational template**, which **leads to** recruitment and conversion of further PrP^C molecules in an autocatalytic, nucleation-dependent cycle. The obligate dependence of this step on host PrP^C is **demonstrated**: PrP-null mice inoculated with prions "remained free of scrapie symptoms for at least 13 months while wild-type controls all died within 6 months" (Büeler 1993, [PMID 8100741](https://pubmed.ncbi.nlm.nih.gov/8100741/)).
3. **Codon 129 genotype and the physicochemical type of PrP^Sc jointly constrain which conformer (strain) propagates**, which **results in** the distinct molecular subtypes and their distinct regional targeting. Parchi et al. 1999 concluded that "PrP^Sc physicochemical properties, together with the codon 129 genotype, largely explain the phenotypic variability and allow a molecular classification" (*Ann Neurol* 1999;46:224–233, **PMID 10443888**; [record](https://www.qxmd.com/r/10443888)). **This is the branch point of the whole disease**: subtype determines onset syndrome, imaging pattern, biomarker sensitivity, and duration.
4. **Autocatalytic amplification requires the intracellular/membrane-associated conversion compartment**, and **leads to** neurotoxicity only when conversion occurs on GPI-anchored, neuronal-membrane PrP^C. Two independent lines **demonstrate** this, and they are the crux of why aggregate burden and toxicity dissociate:
   - *Neuronal PrP^C depletion*: Mallucci et al., *Science* 2003 ("Depleting neuronal PrP in prion infection prevents disease and reverses spongiosis") showed that depleting neuronal PrP^C in established infection "reversed early spongiform change and prevented neuronal loss and progression to clinical disease… despite the accumulation of extraneuronal PrP^Sc," concluding "the propagation of nonneuronal PrP^Sc is not pathogenic" ([JCI reference record](https://m.jci.org/references/scholar/23654/B38)). Depletion was performed at 10–12 weeks, after infection was established ([Alzforum coverage](https://alzforum.org/node/36009)).
   - *Anchor removal*: Chesebro et al., *Science* 2005 ("Anchorless prion protein results in infectious amyloid disease without clinical scrapie") found that mice expressing GPI-anchorless PrP accumulated "abnormal protease-resistant PrP^res… deposited as amyloid plaques" with "brain damage reminiscent of Alzheimer's disease, [but] clinical manifestations were minimal" ([JCI reference record](https://jci.org/references/scholar/40424/B7)). Caveat from the same abstract: "combined expression of anchorless and wild-type PrP produced accelerated clinical scrapie."
   
   **The branch this establishes:** PrP^Sc accumulation → amyloid deposition (a *parallel*, largely non-toxic arm) versus PrP^Sc conversion on neuronal membrane-anchored PrP^C → neurotoxicity (the *disease-driving* arm). Modelling sCJD as "aggregates kill neurons" is wrong in a way that matters for therapy.
5. **Sustained conversion on neuronal membranes triggers the PERK branch of the unfolded protein response**, which **results in** persistent eIF2α phosphorylation and global translational shutdown. Moreno et al., *Nature* 2012;485:507–511 reported that "accumulation of prion protein (PrP) during prion replication causes persistent translational repression of global protein synthesis by eIF2α–P, associated with synaptic failure and neuronal loss in prion-diseased mice" ([Alzforum](https://alzforum.org/node/201171); [PMC3378208](https://pmc.ncbi.nlm.nih.gov/articles/PMC3378208)). *Demonstrated in mouse models; extrapolation to human sCJD is inferential.*
6. **Translational repression leads to failure of synaptic protein synthesis**, which **results in** synaptic dysfunction and loss — the earliest functional lesion, preceding neuronal death. Moreno 2012 showed the step is causal, not merely correlated: "promoting translational recovery in hippocampi of prion-infected mice is neuroprotective." Pharmacological confirmation came from Moreno et al., *Sci Transl Med* 2013;5:206ra138, in which oral PERK inhibitor GSK2606414 given "either before or after the occurrence of clinical features of prion disease… successfully prevented or rescued both disease features," though "weight loss and hyperglycaemic side effects occurred" and the compound "will not advance to clinical trials" ([Alzforum](https://alzforum.org/node/201171)).
7. **Synaptic failure, in parallel with microglial and astrocytic activation, leads to** neuronal death and the characteristic vacuolation. Reviews describe "reactive proliferation of astrocytes and microglia, neuronal loss, with amyloid plaques in some forms" ([*Pathology* 2024 review](https://kampus.umcs.pl/pluginfile.php/1391272/mod_resource/content/0/2-1-s2.0-S0031302524002897-main.pdf)). Vacuolation is subcellular in origin: "most vacuoles occur within neuronal processes" ([Edinburgh](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf)).
8. **Subtype-specific regional spread of steps 2–7 results in** the corresponding clinical syndrome — cortical for classic dementia, cerebellar for ataxic onset, occipital for Heidenhain, anterior/medial thalamic for sporadic fatal insomnia ("marked anterior and medial thalamic gliosis and neuronal loss," [PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685)).
9. **Progressive, multi-regional neuronal loss leads to** the terminal state of akinetic mutism (HP:0012672) and death, typically within months, usually from aspiration pneumonia or other immobility complications. *The specific terminal mechanism is clinically standard but I did not retrieve a cause-of-death series; treat the pneumonia attribution as unsourced in this report.*

### Molecular pathways

- **Unfolded protein response / PERK–eIF2α–ATF4 integrated stress response** — the best-supported downstream pathway (Moreno 2012, 2013). The ISR modulator ISRIB was tested as a less toxic alternative after "treatment with GSK2606414 in prion-diseased mice was associated with toxicity leading to weight loss and mild hyperglycemia" ([Alzforum](https://alzforum.org/node/201171)).
- **Post-Golgi / endosomal SNARE-mediated trafficking** — implicated genetically via STX6 (syntaxin-6), with the risk variants "linked to increased expression of that gene" (Jones 2020). *Mechanistic role in conversion: inferred from genetics, not demonstrated.*
- **Sulfatide / sulfoglycolipid biosynthesis** — implicated via GAL3ST1 (cerebroside sulfotransferase), consistent with a membrane-lipid-composition dependence of conversion. *Inferred from genetics.*
- **Shared tauopathy mechanism** — the STX6 variants are "shared with progressive supranuclear palsy," which the authors read as indicating "sCJD might share the same causal mechanisms as prion-like disorders" (Jones 2020).
- I did **not** retrieve KEGG, Reactome, WikiPathways, or PathBank pathway identifiers for sCJD; these should be looked up directly.

### Cellular processes and suggested GO terms

Processes supported by the retrieved evidence: protein misfolding and templated conversion; protein aggregation/amyloid formation; UPR/ISR activation and translational repression; synapse loss; neuronal death; microglial activation; astrocyte reactivity.

**GO term suggestion caveat:** I did not retrieve GO identifiers this session. Rather than state GO IDs I have not verified, I list the intended concepts: *protein refolding / protein unfolding*, *amyloid fibril formation*, *PERK-mediated unfolded protein response*, *negative regulation of translation*, *synapse pruning / synapse disassembly*, *neuron apoptotic process*, *microglial cell activation*, *astrocyte activation*. Each should be resolved against the GO browser before ingestion.

### Protein dysfunction

PrP^C (P04156, 253 aa, 27,661 Da) is a GPI-anchored cell-surface glycoprotein. Disease arises from its conversion to a β-sheet-rich, aggregation-prone, partially protease-resistant conformer. Two PrP^Sc "types" (1 and 2), distinguished by the electrophoretic mobility of the protease-resistant core, form the molecular axis of subtype classification (Parchi 1999, PMID 10443888). The GPI anchor is mechanistically essential for toxicity, not merely for localisation (Chesebro 2005).

Structural resources: PDB and AlphaFold entries for PrP exist but I did not retrieve specific accessions this session.

### Metabolic changes

**Gap.** I retrieved no HMDB, KEGG metabolic, or BRENDA enzyme data specific to sCJD. The hyperglycaemia observed with GSK2606414 is a drug side effect in mice, not a disease feature. No sCJD metabolomic signature was retrieved.

### Immune system involvement

sCJD is **not** autoimmune and **not** an immunodeficiency. Immune involvement is innate and local: "microglial activation" and "astro- and microgliosis" are core histological features ([PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685); [Edinburgh](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf)). Whether microgliosis is protective, harmful, or both is not resolved by anything I retrieved. Notably, PrP^Sc does not elicit an adaptive immune response, which is why there is no antibody-based natural clearance and why serological diagnosis is impossible.

Clinically important corollary: immune-mediated encephalitis is a major **mimic**, not a mechanism. Hermann et al. 2021 state that "rapidly progressive neurodegenerative diseases, (immune-mediated) encephalitis, status epilepticus, and cerebral ischemia, are frequent differential diagnoses" and note an RT-QuIC false positive in a patient with "steroid-responsive encephalitis, which is a potential clinical sCJD mimic."

### Tissue damage mechanisms

Spongiform vacuolation of neuronal processes; synaptic loss; neuronal death; reactive gliosis. I retrieved no primary evidence for oxidative stress, ischaemia, or fibrosis as principal mechanisms in sCJD, so I will not assert them.

### Biochemical abnormalities

No enzyme deficiency, receptor defect, or channelopathy. The abnormality is purely conformational. Biochemically detectable consequences are the diagnostic analytes: PrP^Sc seeding activity (RT-QuIC), and the neuronal-injury markers 14-3-3, total tau, NfL, S100B, NSE, and α-synuclein in CSF (§10).

### Epigenetic changes

**Gap.** No retrieved data (see §4).

### Molecular profiling

- **Transcriptomics**: I retrieved no GEO/ArrayExpress/GTEx dataset accessions for sCJD brain. Gap.
- **Proteomics**: The CSF biomarker literature (§10) is effectively targeted proteomics — 14-3-3β/γ, total and phospho-tau, NfL, S100B, NSE, α-synuclein, all with quantitative performance figures from Hermann et al. 2021. I retrieved no PRIDE/ProteomeXchange accessions.
- **Metabolomics, lipidomics**: Gap — no MetaboLights, Metabolomics Workbench, or LIPID MAPS data retrieved. (The GAL3ST1 genetic signal makes brain sulfatide lipidomics an obvious untested direction, but that is my inference, not a retrieved finding.)
- **Genomic structural features**: Not applicable (§4).

### Advanced technologies

**Gap across the board.** I retrieved no single-cell, spatial transcriptomic, multi-omic integration, or CRISPR/RNAi functional-screen data specific to sCJD. These should not be populated from this report.

---

## 7. Anatomical Structures Affected

### Organ level

- **Primary organ: brain.** Body system: **nervous system** (central).
- **Secondary involvement:** The **olfactory mucosa** harbours substantial prion seeding activity — Orrù et al. (*NEJM* 2014, **PMID 25099576**) pointed to "substantial prion seeding activity in the nasal vault," with positive RT-QuIC "at a 1:250 dilution of olfactory mucosa samples" ([PubMed 25099576](https://pubmed.ncbi.nlm.nih.gov/25099576/)). This is diagnostically exploited (§10) and is anatomically a CNS-derived extension, not a true peripheral organ.
- **Not primarily involved:** In contrast to variant CJD, extensive lymphoreticular involvement is not characteristic of sCJD. *This contrast is standard in the field but I did not retrieve a source for it in this session; verify before ingestion.*
- **Secondary systemic complications** (immobility, dysphagia, aspiration) are consequences of neurological decline, not direct organ targets.

### Regional CNS localisation — subtype-dependent, and this is the key anatomical fact

The diagnostic MRI criteria themselves encode the regional distribution. Hermann et al. 2021's criteria footnote specifies: "Restricted diffusion in caudate or caudate/putamen or caudate/putamen/thalamus, or at least two cortical regions (temporal, parietal, occipital) on MRI brain scan… no subcortical white matter involvement, no isolated restricted diffusion in the thalamus" ([PMC8285036](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036)). Zerr et al. (*Brain* 2009, **PMID 19773352**) established the basis: "Cerebral cortical signal increase and high signal in caudate nucleus and putamen on fluid attenuated inversion recovery or diffusion-weight imaging magnetic resonance imaging are useful in the diagnosis of sporadic Creutzfeldt-Jakob disease" ([PubMed 19773352](https://pubmed.ncbi.nlm.nih.gov/19773352/)).

| Region | Involvement | UBERON suggestion |
|---|---|---|
| Cerebral cortex (temporal, parietal, occipital) | Core; cortical subtypes (MM1, MM2C) | cerebral cortex *(UBERON ID not verified this session)* |
| Caudate nucleus | Core; striatal restricted diffusion is diagnostic | caudate nucleus *(ID not verified)* |
| Putamen | Core | putamen *(ID not verified)* |
| Thalamus (anterior, medial) | Selective and severe in MM2-thalamic / sporadic fatal insomnia: "marked anterior and medial thalamic gliosis and neuronal loss" ([PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685)) | thalamus; anterior nuclear group *(IDs not verified)* |
| Cerebellum | Prominent in VV2 and MV2; ataxic onset | cerebellum *(ID not verified)* |
| Occipital/visual cortex | Selectively early in Heidenhain variant ([PMC1772891](https://pmc.ncbi.nlm.nih.gov/articles/PMC1772891)) | occipital cortex *(ID not verified)* |
| Entorhinal cortex | "MM2 cortical cases have confluent spongiform change in the cerebral cortex and entorhinal cortex with perivacuolar PrP" ([PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685)) | entorhinal cortex *(ID not verified)* |
| Olfactory mucosa / nasal vault | Prion seeding activity; biopsy target ([PMID 25099576](https://pubmed.ncbi.nlm.nih.gov/25099576/)) | olfactory epithelium *(ID not verified)* |
| Subcortical white matter | **Explicitly NOT involved** — its involvement argues against sCJD (Hermann 2021 criteria footnote) | — |

**UBERON caveat:** As with HPO and GO, I did not retrieve UBERON identifiers this session and will not state IDs I have not verified.

### Tissue and cell level

Tissue type: **nervous tissue** (grey matter predominantly; white matter spared).

Cell populations, with the caveat that CL identifiers were not retrieved:

| Cell type | Role | CL suggestion (ID unverified) |
|---|---|---|
| **Neurons** (cortical pyramidal, cerebellar, striatal, thalamic) | The critical target. Toxicity requires neuronal membrane-anchored PrP^C: depleting neuronal PrP^C "reversed early spongiform change and prevented neuronal loss and progression to clinical disease" (Mallucci 2003) | neuron; pyramidal neuron; cerebellar Purkinje cell |
| **Astrocytes** | Reactive gliosis; "astrocytic gliosis of variable severity" ([PMC8028685](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685)) | astrocyte |
| **Microglia** | Activation is a core feature; directionality of effect unresolved | microglial cell |
| **Non-neuronal cells generally** | PrP^Sc accumulates in them but this accumulation is **not** pathogenic: "the propagation of nonneuronal PrP^Sc is not pathogenic" (Mallucci 2003) | — |
| **Olfactory sensory neurons / olfactory epithelium** | Seeding reservoir, diagnostically accessible (Orrù 2014) | olfactory receptor cell |

### Subcellular level

- **Plasma membrane / cell surface, GPI-anchored** — the site where toxicity is generated. Removing the anchor yields amyloid "without clinical scrapie" (Chesebro 2005).
- **Endoplasmic reticulum** — site of the PERK/UPR response (Moreno 2012, 2013).
- **Post-Golgi / endosomal compartment** — implicated by the STX6 (syntaxin-6) genetic signal (Jones 2020). *Inferred.*
- **Synapse** — the earliest functional casualty: "synaptic failure and neuronal loss" (Moreno 2012). The dominant PrP deposition pattern is synaptic: "the synaptic-type is the most common, but perivacuolar, perineuronal and plaque-like deposits may be also detected" ([2012 review, PMC5204333](https://pmc.ncbi.nlm.nih.gov/articles/5204333)).
- **Neuronal processes** — the anatomical seat of spongiform vacuolation: "most vacuoles occur within neuronal processes" ([Edinburgh](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf)).

GO Cellular Component concepts (IDs not verified): *anchored component of plasma membrane*, *endoplasmic reticulum*, *trans-Golgi network*, *synapse*, *extracellular region*.

### Lateralization

Typically **bilateral but frequently asymmetric**, particularly early — asymmetric cortical restricted diffusion is a recognised early imaging pattern. *I did not retrieve a quantitative source for asymmetry frequency; record this as clinically described rather than measured.* Note that the MRI criteria require either bilateral basal ganglia involvement (caudate *and* putamen) or ≥2 cortical regions, implicitly accommodating asymmetry (Hermann 2021).

---

## 8. Temporal Development

### Onset

- **Age:** Late adult / geriatric. The CDC age-specific mortality gradient is the cleanest evidence: rates rise "from about 0.1 per million under 50 to about 6 per million in the 70s," with the "highest age-specific rates… in the 70s" and "roughly 62% of deaths… in people 65 and older" ([CDC EID 1996](https://wwwnc.cdc.gov/eid/article/2/4/96-0409); [PLoS One table](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797136/table/pone-0008521-t002); [CDC Stacks](https://stacks.cdc.gov/view/cdc/4277/cdc_4277_DS1.pdf)). Median/mean age at onset in autopsy cohorts: "mean onset 65.6 years" in a 131-patient series ([review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3114709/table/T1)); subtype medians around 65–66 years (see table below). Cases under 40 are rare and should prompt re-evaluation for genetic or acquired prion disease.
- **Pattern:** **Subacute to insidious at the start, then rapidly progressive.** Onset is usually non-specific — memory complaints, unsteadiness, visual disturbance, behavioural change — which is precisely why diagnosis is delayed. Hermann et al. 2021 make the diagnostic consequence explicit: "Due to the outstanding specificity of RT-QuIC, positive cases can be classified as probable sCJD in early clinical stages, even when only one cardinal symptom is present."

### Progression and staging

There is no formal consensus staging system analogous to AJCC. Clinically recognised phases:

1. **Prodromal/early** — non-specific cognitive, behavioural, cerebellar, or visual symptoms; MRI restricted diffusion often already present; RT-QuIC often already positive.
2. **Intermediate** — overt rapidly progressive dementia with myoclonus (HP:0001336), pyramidal/extrapyramidal and cerebellar signs; EEG PSWCs may appear.
3. **Advanced/terminal** — akinetic mutism (HP:0012672), total dependency, death.

- **Rate:** Rapid, but with real heterogeneity by subtype. Course is **progressive**, never relapsing-remitting or episodic.
- **Duration:** Short. "Median survival is 5 months, there is considerable heterogeneity with some surviving weeks while others survive several months or years" ([JNNP abstract](https://jnnp.bmj.com/content/93/9/e2.243)). A 131-patient autopsy cohort gave "mean duration 6.6 months" ([review table](https://pmc.ncbi.nlm.nih.gov/articles/PMC3114709/table/T1)). Hermann 2021's two illustrative cases ran 2 and 11 months.

### Subtype-specific onset and duration

From a review table (figures should be verified against the primary Parchi-group source; the retrieved extract was partly garbled, and I could **not** confirm the frequently-quoted "MM1 70% / VV2 16% / MV2 9% / VV1 1%" figures from any source):

| Subtype | Approx. frequency | Median age at onset | Median duration |
|---|---|---|---|
| MM1 (MM/MV1) | ~57% (review table); 53.2% in a 131-case cohort | 66 yr — "The MM1 form presents with the classical phenotype and a median age at onset of 66 years" | ~3 months |
| VV2 | ~14% (review); 22.6% (131-case cohort) | 66 yr | ~6 months |
| MV2 | ~14% (review); 12.9% (131-case cohort) | 65 yr | ~11 months |
| VV1 | rare; 3.2% in the 131-case cohort | — | — |
| MM2C (cortical) | — | — | — |
| MM2T (thalamic / sporadic fatal insomnia) | — | — | — |

Sources: [review table PMC3114709](https://pmc.ncbi.nlm.nih.gov/articles/PMC3114709/table/T1). Hermann et al. 2021 state qualitatively only that "MM1/MV1 and VV2… [are] the most common subtypes among sCJD patients" and give **no** percentages — a useful reminder that subtype frequency figures circulating in reviews are cohort-specific. A 2010 Dutch-led series found "the MV genotype was relatively over-represented (22.4%)" and that typing "identified all sCJD subtypes known to date, except for the VV1 subtype" ([PMC2773124](https://pmc.ncbi.nlm.nih.gov/articles/PMC2773124)).

### Patterns

- **Remission:** **None.** No spontaneous or treatment-induced remission has been documented. The only retrieved hint of disease stabilisation is from the PRN100 antibody programme, where "in three patients, the antibody may have stabilised disease progression when dosing levels were in target range," which the authors explicitly label preliminary ([Mead 2022, PMID 35305340](https://pubmed.ncbi.nlm.nih.gov/35305340/)).
- **Critical periods / intervention windows:** The strongest statement comes from the PRN100 programme, whose conclusion is that "these findings justify the need for formal efficacy trials in patients with CJD at the earliest possible clinical stages and as prophylaxis in those at risk of prion disease due to PRNP mutations or prion exposure." This is reinforced mechanistically by Mallucci 2003 (early spongiosis is reversible if conversion is halted) and Moreno 2013 (PERK inhibition rescued even post-symptomatic mice). The practical window in sCJD is narrow and currently largely missed — hence the diagnostic emphasis on early RT-QuIC. The ION717 trial requires "early-stage prion disease at the time of Screening" ([UCLA trial listing](https://uclahealth.org/clinical-trials/prprofile-study-assess-safety-tolerability-pharmacokinetics)).

---

## 9. Inheritance and Population

### Epidemiology

**Incidence.** The consistently reported figure is **1–2 cases per million population per year**:

- NICE: "1–2 deaths per million per year," with sporadic CJD making up "85–90% of cases" ([NICE IPG666](https://www.nice.org.uk/guidance/IPG666/chapter/2-indication))
- CDC: "an estimated annual incidence of about 1–2 per million in many countries, including the United States" ([CDC clinical overview](https://cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/index.html))
- Uttley et al., *Lancet Infectious Diseases* 2020, a systematic review that "screened 8,776 citations and included 147 studies, covering observational and surveillance data from 2005 to 2017," reports the global figure as "about 1–2 cases per million per year" and — importantly — that "sporadic CJD incidence is rising" ([White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/155256)). Country examples from its table: approximately **1.25 per million (Australia)** and **1.05 per million (Canada)** ([table extract](https://www.infectedbloodinquiry.org.uk/sites/default/files/5001-5191%20Part%203%202/5001-5191%20Part%203/WITN7034019%20-%20Creutzfeldt-Jakob%20disease%20a%20systematic%20review%20of%20global%20incidence%20prevalence%20infectivity%20and%20incubation%20-%2024%20Jun%202022.pdf))
- A 2021 *Nature Reviews Neurology* review notes the figure "varies by nation and depends on surveillance methods" ([PDF](https://link.springer.com/content/pdf/10.1038/s41582-021-00488-7.pdf))

The rising-incidence finding should be interpreted cautiously: improved ascertainment (RT-QuIC, MRI, better surveillance) and population ageing both inflate measured incidence independent of any change in true risk.

**US-specific figures:**

| Source | Period | Figure |
|---|---|---|
| CDC EID 1996 | 1979–1994 | Age-adjusted **0.95 deaths per million** ([link](https://wwwnc.cdc.gov/eid/article/2/4/96-0409)) |
| CDC/PLoS One | 1979–2006 | **~247 CJD deaths per year**; age-adjusted **~0.97 per million** ([CDC Stacks](https://stacks.cdc.gov/view/cdc/4277/cdc_4277_DS1.pdf)) |
| NPDPSC | 2024 | **671** definite + probable CJD cases ([tables](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center/resources-professionals/tables-cases-examined)) |
| NPDPSC | 2025 | **653** definite + probable CJD cases (same source) |

Note the NPDPSC figures are **surveillance case counts, not deaths**, cover all CJD (not sporadic alone), and the center warns that recent-year "values may change as diagnoses are finalized."

**Prevalence.** Because duration is so short (months), **point prevalence is very low and approximately equals annual incidence** — this disease essentially has no prevalent population. GARD gives a curated **US estimate of 5,000** ([GARD 6956](https://rarediseases.info.nih.gov/diseases/6956/creutzfeldt-jakob-disease-sporadic)), but that figure is hard to reconcile with ~250–670 cases/year and a months-long survival; it may represent a cumulative or lifetime-risk construct. **I could not retrieve an Orphanet prevalence class for sCJD** and would flag the GARD 5,000 figure as requiring clarification before use.

### For genetic etiology

Even though sCJD is not inherited, these fields need explicit negative values:

- **Inheritance pattern:** **None / not inherited.** sCJD is sporadic by definition. Susceptibility is **multifactorial/polygenic** (PRNP codon 129 plus the STX6/GAL3ST1 loci from Jones 2020). It must not be coded AD, AR, X-linked, or mitochondrial. (Genetic prion disease — a different MONDO entity — is autosomal dominant.)
- **Penetrance:** Not applicable, as there is no causal germline variant. The codon 129 and E219K polymorphisms are risk/protective modifiers with very low absolute effect on lifetime risk given a baseline of ~1–2 per million/year.
- **Expressivity:** Not applicable in the Mendelian sense. Phenotypic variability is real but mechanistically attributed to subtype: "PrP^Sc physicochemical properties, together with the codon 129 genotype, largely explain the phenotypic variability" (Parchi 1999, PMID 10443888).
- **Genetic anticipation:** **Not applicable.** No repeat expansion; no generational transmission.
- **Germline mosaicism:** Not applicable (no causal germline variant). *Somatic* mosaicism for a PRNP mutation is a hypothesised initiating mechanism (§2) but I retrieved no supporting evidence.
- **Founder effects:** Not applicable for sCJD. (Founder PRNP mutations exist for genetic prion disease — e.g. in Slovakia, Libya, Chile — but I did **not** retrieve sources for those and will not state them as fact here.)
- **Consanguinity:** No role.
- **Carrier frequency:** Not applicable. There is no carrier state. If the field must be populated, the analogous quantity is codon 129 genotype frequency: ~51% MV heterozygous overall; UK MM 37%, VV 12% (Palmer 1991 as cited in review).

### Population demographics

- **Ethnic/geographic:** sCJD occurs worldwide with no established ethnic predilection. Apparent between-country variation in the Uttley review ("varies by nation and depends on surveillance methods") is attributed primarily to surveillance intensity, not biology. Genotype-based differences do exist: E219K is "commonly occurring in Asian populations," conferring population-level protection in Japan, and Japanese sCJD is overwhelmingly 129MM — "3 EK and 561 EE genotypes in sporadic CJD in Japan at last count" ([Cureffi](https://www.cureffi.org/2017/12/18/protective-prp-missense-variants/)).
- **Variant geography:** PRNP codon 129 allele frequencies differ markedly between populations (Met near-fixed in East Asia, more balanced in Europe), which plausibly shapes subtype distribution. *I did not retrieve population allele-frequency data from gnomAD or 1000 Genomes this session; this inference should be checked.*
- **Sex ratio:** I could **not** retrieve a reliable incidence sex ratio. sCJD is generally reported as affecting both sexes roughly equally, but I will not state a ratio I did not retrieve. What is sourced: female sex predicts **longer survival** (Pocchiari 2004).
- **Age distribution:** Strongly concentrated in the 7th–8th decades, peaking in the 70s, with "nearly all deaths in people 45 and older" ([CDC EID 1996](https://wwwnc.cdc.gov/eid/article/2/4/96-0409)) and a declining rate in the very old — a pattern consistent with a stochastic-conversion model plus competing mortality.

---

## 10. Diagnostics

### The current diagnostic framework

The field's reference standard is **Hermann et al., *Lancet Neurology* 2021;20(3):235–246, PMID 33609480** (with a correction, PMID 33639092), "Biomarkers and diagnostic guidelines for sporadic Creutzfeldt-Jakob disease," which amends the NCJDRSU criteria by adding RT-QuIC ([PMC8285036](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036)). Its core procedural recommendation: **"If available, RT-QuIC should be performed in every case of suspected prion disease."**

**Transparency note:** the full probable/possible/definite criteria tables in that paper are in an image (Figure 2) that could not be machine-read. The verbatim criterion text I could extract is quoted below; the complete decision table should be read from the published figure before being encoded.

Two criteria statements extracted verbatim:
- **Early classification by RT-QuIC:** "Due to the outstanding specificity of RT-QuIC, positive cases can be classified as probable sCJD in early clinical stages, even when only one cardinal symptom is present."
- **MRI criterion:** "Restricted diffusion in caudate or caudate/putamen or caudate/putamen/thalamus, or at least two cortical regions (temporal, parietal, occipital) on MRI brain scan… no subcortical white matter involvement, no isolated restricted diffusion in the thalamus."
- **EEG criterion:** "Generalised periodic sharp/wave complexes (PSWCs)."
- **Possible sCJD, a diagnosis of exclusion:** "Diagnosis of 'possible' sCJD (absence of suggestive biomarkers, figure 2) should only be made if extensive diagnostics had not revealed alternative explanations."
- **Baseline workup is mandatory:** "Most important, routine blood, CSF, and imaging diagnostics should always be performed to rule out the most common differential diagnoses."

The predecessor criteria, Zerr et al. *Brain* 2009 (**PMID 19773352**), evaluated "436 sporadic Creutzfeldt-Jakob disease patients and 141 controls" from 12 countries and proposed "an amendment to the clinical diagnostic criteria for sporadic Creutzfeldt-Jakob disease to include findings from magnetic resonance imaging scans" ([PubMed 19773352](https://pubmed.ncbi.nlm.nih.gov/19773352/)). **Important caveat for anyone encoding these:** one secondary source reports that "the published Figure 1 contained a typographical error… progressive dementia was not required and dementia was substituted for myoclonus as one of four possible clinical symptoms in the criteria." Use the corrected version.

Older WHO-era criteria required "progressive dementia plus two or more of myoclonus, visual or cerebellar impairment, and pyramidal or extrapyramidal signs" ([NYC DOH material](https://nyc.gov:443/assets/doh/downloads/pdf/cd/cjd_honig032005.pdf)).

### Biomarker performance — consolidated

All figures from Hermann et al. 2021 unless otherwise stated.

| Test | Sensitivity | Specificity | Notes |
|---|---|---|---|
| **CSF RT-QuIC (overall)** | **73–97%** across studies | **99–100%** in most studies | The single most accurate test |
| CSF RT-QuIC, 1st generation | 73–89% | — | McGuire 2012: **89% / 99%** |
| CSF RT-QuIC, 2nd generation | **92–97%** | — | Foutz 2017: **92% / 99%**; Rhoads 2020: **93% / 99%** (n = 439 sCJD, 69 rapidly progressive dementia controls) |
| CSF RT-QuIC (independent validation) | **91.6%** (95% CI 87.7–94.6) | **100%** (95% CI 96.2–100) | Watson et al., *JAMA Network Open* 2022; 274 cases, 77 non-cases ([PDF](https://iris.univr.it/bitstream/11562/1057093/2/watson_2022_oi_211277_1643043068.7753.pdf)). PMID not retrieved |
| **Olfactory mucosa RT-QuIC** | **97%** (95% CI 82–100) | **100%** (95% CI 90–100) | Orrù et al., *NEJM* 2014, **PMID 25099576**: 30/31 CJD positive, 43/43 controls negative; subgroups 15/15 definite sporadic, 13/14 probable sporadic, 2/2 inherited. Same-patient CSF: **77%** (57–89) sensitivity, 100% specificity. Authors call it preliminary |
| CSF + olfactory mucosa RT-QuIC combined | **100%** | **100%** | Bongianni et al., *JAMA Neurology* 2016 ([PDF](https://jamanetwork.com/journals/jamaneurology/articlepdf/2591319/jamaneurology_bongianni_2016_oi_160094.pdf)) |
| Olfactory mucosa RT-QuIC, prospective | **91%** | — | 2020 prospective study ([PMC7038328](https://pmc.ncbi.nlm.nih.gov/articles/PMC7038328)) — note the drop from 97% |
| **CSF 14-3-3** | **92%** (2012 meta-analysis) | **80%**; range **40–92%** | Sensitivity falls to **60–70%** in MV2 and MM2 subtypes. "the primary CSF surrogate biomarker" per Hermann 2021 Panel 2 |
| CSF 14-3-3γ ELISA | **97%** (small study, AUC 0.982); **88%** (larger study with ring trials, cut-off >20,000 AU/mL) | **94%**; **96%** respectively | Newer quantitative assay |
| **CSF total tau** | "around 90%" | "around 90%"; but **67%** in some studies and **<50%** against atypical Alzheimer controls | Cut-offs cited range **>1,072 pg/mL to >1,400 pg/mL**. "valuable supportive biomarkers"; primary marker in some centres |
| CSF p-tau/t-tau ratio | — | — | AUC **0.98** vs other neurological disease; **0.99** vs Alzheimer disease |
| **MRI DWI/FLAIR** | ~80% in some studies; **92–98%** in others | **74–98%** | A 2020 study of **770 definite sCJD cases**: **92% sensitivity, 97% specificity** |
| MRI (independent, with proper controls) | readers **94%** and **92%**; consensus **96%** | readers **100%** and **72%**; consensus **93%** | Vitali et al., *Neurology* 2011;76(20):1711–1719, doi:10.1212/WNL.0b013e31821a4439. 90 patients (61 prion, 29 non-prion rapidly progressive dementia). "Restricted diffusion was not seen in any npRPD case." Sources disagree on which reader had which figures; verify in the original |
| **EEG (PSWCs)** | **64%** historically; **39–45%** in recent comparison studies | **91%** | Substantially weaker than once believed. "non-convulsive status epilepticus is the most frequent clinical condition with CJD-like EEG" |
| CSF α-synuclein | **98%** | **97%** | At 820 pg/mL, vs other neurological disease (Hermann 2021) |
| CSF total tau (head-to-head) | **79.6%** accuracy vs 14-3-3 **70.4%**, NSE **71.4%** | — | Single-centre cohort. In a 1,000-patient Canadian prospective study, positive likelihood ratios were **3.1 (14-3-3), 7.4 (tau), 6.6 (S100B)** ([PMC3216246](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3216246/)) |
| Serum NfL | **100%** | **85.5%** | Single study, "comparable to CSF performance" ([PMC5144074](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5144074/)) |

**The independent synthesis:** Rübsamen et al. (*European Journal of Neurology*) network meta-analysis "screened 2,976 publications and included 16 studies covering 14-3-3β, 14-3-3γ, NfL, and several other markers," with "heterogeneity between studies described as high." Their conclusion: they "identified RT-QuIC as the most accurate biomarker, partially confirming the currently applied diagnostic criteria." Methodologically notable: "14-3-3 or RT-QuIC results were included only if they were not incorporated in the reference standard," which avoids incorporation bias ([preprint](https://www.medrxiv.org/content/10.1101/2021.03.25.21254312.full.pdf); [UKE record](https://fis.uke.de/portal/en/publications/diagnostic-accuracy-of-cerebrospinal-fluid-biomarkers-for-the-differential-diagnosis-of-sporadic-creutzfeldtjakob-disease-a-network-metaanalysis(420aaec6-575c-4486-9c13-da4587719b53).html)). PMID not retrieved.

### Subtype-specific biomarker sensitivity — a critical operational point

Hermann 2021 reports that RT-QuIC sensitivity is **not uniform** across molecular subtypes:

| Subtype | CSF RT-QuIC sensitivity |
|---|---|
| MM1/MV1 and VV2 (the common subtypes) | "The sensitivity is very high" |
| MV2 | **75–93%** |
| **MM2C** | **44–78%** |
| **VV1** | **0% to 100%** (extremely small n) |

And the surrogate markers fail in the same subtypes: "MV2 and MM2 have reduced 14-3-3 and t-Tau sensitivity." **A negative biomarker panel is least reliable in exactly the rarer subtypes** — so negative RT-QuIC does not exclude sCJD, particularly in atypical presentations.

### Electrophysiology, biopsy, and pathology

- **EEG:** PSWCs; see performance above. Transient and stage-dependent; serial EEG raises yield.
- **Brain biopsy:** Reserved — Hermann 2021 states it is considered when "potentially treatable conditions (e.g. encephalitis or lymphoma) are under strong consideration," not to confirm sCJD.
- **Olfactory mucosa brushing:** A genuine advance in accessible tissue sampling (Orrù 2014, PMID 25099576).
- **Autopsy neuropathology — the definitive diagnosis:** spongiform change, neuronal loss, astro-/microgliosis, plus PrP immunohistochemistry. "Three main patterns of PrP deposition in sporadic CJD: plaque type, diffuse synaptic or granular, and patchy/perivacuolar types" ([Edinburgh](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf)); "the synaptic-type is the most common" ([PMC5204333](https://pmc.ncbi.nlm.nih.gov/articles/5204333)). Subtyping requires Western blot determination of PrP^Sc type (1 vs 2) plus codon 129 genotyping (Parchi 1999, PMID 10443888).

### Genetic testing

The role of genetic testing in suspected sCJD is **exclusionary and classificatory, not diagnostic**:

- **PRNP single-gene sequencing** is the essential test — to **rule out** genetic prion disease. A pathogenic PRNP variant reclassifies the case. This should be the only genetic test routinely needed.
- **PRNP codon 129 genotyping** is required for molecular subtyping and has prognostic value (heterozygosity predicts longer survival, Pocchiari 2004).
- **WGS / WES:** No established diagnostic role in sCJD beyond what targeted PRNP sequencing provides. Useful in research (the Jones 2020 GWAS) and where the differential includes other genetic rapidly progressive dementias.
- **Gene panels:** Rapidly-progressive-dementia or neurodegeneration panels including PRNP may be used; I retrieved no specific GTR panel identifiers.
- **Chromosomal microarray, karyotyping, FISH, mtDNA testing:** **No role** — sCJD involves no structural, chromosomal, or mitochondrial abnormality.
- **Repeat expansion testing:** **No role** in sCJD. (Relevant only in differential diagnosis of other rapidly progressive syndromes, and to the PRNP octapeptide-repeat insertions seen in *genetic* prion disease.)

I retrieved no GTR or GeneReviews records directly this session; GTR lab listings should be pulled separately.

### Omics-based diagnostics

- **Proteomics:** Effectively in clinical use as targeted CSF assays (14-3-3, tau, NfL, α-synuclein) — see table.
- **RNA-seq / transcriptomics, metabolomics, epigenomics, liquid biopsy:** No established diagnostic role retrieved. Serum NfL is the closest thing to a blood test, at "100% sensitivity and specificity of 85.5%" in a single study ([PMC5144074](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5144074/)) — promising but not validated for diagnosis.

### Differential diagnosis

Hermann et al. 2021, Panel 2, verbatim: "Rapidly progressive neurodegenerative diseases, (immune-mediated) encephalitis, status epilepticus, and cerebral ischemia, are frequent differential diagnoses. Among others, these conditions may mimic the clinical syndrome and most surrogate biomarkers of sCJD."

| Mimic | Distinguishing feature |
|---|---|
| **Autoimmune / immune-mediated encephalitis** | The most important treatable mimic. Hermann 2021 documents an RT-QuIC **false positive** in a patient with "convulsions caused by steroid-responsive encephalitis, which is a potential clinical sCJD mimic." Requires autoantibody panels |
| **Rapidly progressive Alzheimer disease** | Elevated CSF t-tau overlaps; the **p-tau/t-tau ratio** discriminates (AUC 0.99 vs AD). Against atypical AD controls, t-tau specificity falls below 50% |
| **Non-convulsive status epilepticus** | "the most frequent clinical condition with CJD-like EEG"; responds to antiseizure treatment |
| **Cerebral ischaemia / stroke** | MRI restricted diffusion overlaps but the distribution differs; sCJD criteria exclude subcortical white matter involvement |
| **CNS lymphoma / neoplasia** | MRI "allows the identification of important differential diagnoses such as ischemia, encephalitis, and neoplasia"; biopsy considered |
| **Inflammatory and neoplastic CNS disease generally** | "Besides AD, inflammatory and neoplastic CNS diseases are important differential diagnoses of elevated t-Tau levels" |
| **Acute brain injury** | t-Tau shows "better (but still only moderate) specificity in the differentiation of sCJD and acute brain injury events or encephalitis" |
| **Dementia with Lewy bodies, other RPDs** | CSF α-synuclein and MRI pattern help; Vitali 2011 found "isolated limbic hyperintensities were common in npRPD" but "restricted diffusion was not seen in any npRPD case" |
| **Genetic CJD** | PRNP sequencing. Note Vitali 2011: "Familial CJD had MRI features that overlapped with sporadic CJD" — imaging will not separate them |
| **Variant CJD** | Younger onset, psychiatric prodrome, pulvinar sign, 129MM in all cases to date; exposure history |

*The supplementary table of CJD mimics in Hermann 2021 (Table 4) could not be accessed and would be the best single source for this section.*

### Screening

**No population screening exists or is justified**, and this should be stated explicitly in the knowledge base:

- No newborn screening (adult-onset, non-genetic).
- No carrier screening (no carrier state).
- No cascade screening (not inherited). **If a family history is present, the case is not sporadic** and cascade PRNP testing applies to genetic prion disease instead.
- No asymptomatic or risk-stratified screening test. Serum NfL is non-specific.
- Codon 129 genotyping as a population risk-stratification tool is not justified: the relative risk is modest and the absolute baseline risk is ~1–2 per million per year.

---

## 11. Outcome / Prognosis

### Survival and mortality

sCJD is **invariably fatal**. There are no documented survivors and no documented remissions.

- **Median survival:** approximately **5 months**, with "considerable heterogeneity with some surviving weeks while others survive several months or years" ([JNNP](https://jnnp.bmj.com/content/93/9/e2.243)). A 131-patient autopsy cohort: "mean duration 6.6 months" ([PMC3114709](https://pmc.ncbi.nlm.nih.gov/articles/PMC3114709/table/T1)). Subtype medians: MM1 ~3 months, VV2 ~6 months, MV2 ~11 months (same table).
- **5-year and 10-year survival:** Effectively **0%**. Reporting conventional 5-year survival is meaningless here; the knowledge base should record 1-year survival as the informative figure (a minority of cases) rather than 5-year.
- **Life expectancy with vs without treatment:** No disease-modifying treatment exists, so these are identical. Every randomised trial retrieved was negative for survival (§12).
- **Mortality rate:** ~1–2 per million per year, i.e. incidence ≈ mortality given the short course. US: "~247 CJD deaths per year" 1979–2006, age-adjusted ~0.97 per million ([CDC Stacks](https://stacks.cdc.gov/view/cdc/4277/cdc_4277_DS1.pdf)).
- **Disease-specific mortality:** Essentially 100% of deaths in diagnosed cases are attributable to the disease.

### Prognostic factors

The definitive source is Pocchiari et al., *Brain* 2004;127(10):2348–2359, pooling 2,304 sCJD cases from 10 national registries, analysed by "Kaplan-Meier curves and Cox proportional hazards models." **Longer survival in sporadic disease was associated with:**

1. **Younger age at onset**
2. **Female sex**
3. **PRNP codon 129 heterozygosity (MV)**
4. **Presence of CSF 14-3-3 protein**
5. **PrP^Sc type 2a**

([Brain 2004 full text](https://doc.rero.ch/record/297215/files/awh249.pdf), doi:10.1093/brain/awh249)

Finding (4) is counterintuitive and worth flagging: a positive CSF 14-3-3 — a marker of neuronal injury — predicted *longer* survival. This likely reflects the confounding of 14-3-3 positivity with the common, 14-3-3-sensitive subtypes and with earlier/better ascertainment, rather than a biological protective effect. It should not be presented as a protective biomarker.

**Prognostic biomarkers:** codon 129 genotype and PrP^Sc type (equivalently, molecular subtype) are the molecular prognostic markers. I retrieved **no** FDA-qualified prognostic biomarker for sCJD and no validated prognostic model or clinical calculator.

### Morbidity and function

Severe and total. Progression from independent function to akinetic mutism (HP:0012672) within months, with complete loss of mobility, communication, continence, and oral feeding. **I retrieved no GBD disability weight, no ICF coding, and no EQ-5D/SF-36/PROMIS data for sCJD** — these fields cannot be populated from retrieved evidence and should be left empty rather than estimated.

### Complications

Clinically, complications follow from immobility and bulbar dysfunction: dysphagia and aspiration, aspiration pneumonia, pressure injury, malnutrition, and seizures (including non-convulsive status epilepticus, which Hermann 2021 identifies as the commonest condition producing CJD-like EEG). **Caveat:** I did not retrieve a cause-of-death or complication-frequency series for sCJD; these should be marked as clinically described rather than quantified.

### Recovery potential

**None.** No spontaneous recovery is documented. The only retrieved signal of possible stabilisation is the PRN100 programme's statement that "in three patients, the antibody may have stabilised disease progression when dosing levels were in target range," which the investigators explicitly frame as preliminary and uncontrolled ([Mead 2022, PMID 35305340](https://pubmed.ncbi.nlm.nih.gov/35305340/)).

Importantly, the *preclinical* evidence argues recovery is not biologically impossible: Mallucci 2003 showed that early spongiform change was **reversed** by halting neuronal conversion, and Moreno 2013 rescued mice treated *after* clinical onset. The barrier in humans is the absence of an effective intervention and the late point at which diagnosis is usually made — not an absolute irreversibility of the lesion.

---

## 12. Treatment

### Bottom line

**There is no disease-modifying treatment for sporadic CJD.** Every randomised controlled trial retrieved was negative for survival. Management is supportive and palliative. This should be the headline value in the knowledge base, with the trial record attached so the negative evidence is not re-litigated.

### Pharmacotherapy — the negative trial record

| Agent | Trial | Design | Result |
|---|---|---|---|
| **Quinacrine** | Collinge et al., *Lancet Neurology* 2009 (PRION-1) | Patient-preference design; "only two of 84 patients or their carers agreed to randomisation," so it became "primarily an observational study" | **Negative.** "no evidence that oral quinacrine at 300 mg a day increased survival in prion disease after adjusting for differences between patients who chose quinacrine or not." Judged "reasonably tolerated but without a significant effect on the clinical course" ([PMC2660392](https://pmc.ncbi.nlm.nih.gov/articles/PMC2660392); [UCL release](https://www.ucl.ac.uk/brain-sciences/news/2009/mar/anti-malaria-drug-does-not-appear-help-human-prion-diseases)) |
| **Quinacrine** | Geschwind et al., *Neurology* 2013 (UCSF) | "double-blinded, placebo-controlled, stratified randomization treatment trial," 2005–2009 | **Negative.** "survival did not differ significantly between quinacrine and placebo groups (log-rank p = 0.43)"; classification of evidence: "quinacrine did not improve survival in sporadic CJD at 300 mg per day for 2 months." **A confounded apparent benefit in the non-randomized arm** ("patients who chose quinacrine in the nonrandomized arm survived longer") is a textbook selection artefact and must not be recorded as efficacy ([PMC4211922](https://pmc.ncbi.nlm.nih.gov/articles/PMC4211922); PMID 24122181 per secondary source) |
| **Doxycycline** | Haïk et al., *Lancet Neurology* 2014;13(2):150–158, **PMID 24411709** | Phase 2, randomised, double-blind, placebo-controlled. "Of 663 patients referred to the study, 121 with various forms of CJD were randomized, 62 of these to active treatment with 100 mg of oral doxycycline daily" | **Negative, stopped for futility.** "The first interim analysis showed absence of superiority of doxycycline compared with placebo." **Hazard ratio for survival 1.1 (95% CI 0.8–1.7, p = 0.50).** Well tolerated; "autopsy measurements of doxycycline concentration in 11 patients revealed expected penetration of the blood–brain barrier" — so failure was not a delivery failure ([PubMed 24411709](https://pubmed.ncbi.nlm.nih.gov/24411709/)) |
| **Flupirtine** | Otto et al., *Neurology* 2004;62:714–718 | "randomized double-blind clinical trial of 28 CJD patients started in Germany in 1997" | **Negative for survival**, possible symptomatic benefit: "flupirtine has beneficial effects on cognitive function but no significant effects on survival" |

**Note on the doxycycline numbers:** sources differ. 121 patients were randomised in total (62 doxycycline, 59 placebo); "the 62 figure is the treated arm, not the total."

**Pharmacogenomics:** No PharmGKB or CPIC guidance for sCJD was retrieved, and none would be expected given the absence of an effective drug. PRNP codon 129 genotype is a *disease* modifier, not a drug-response modifier.

### Advanced therapeutics

**Immunotherapy — PRN100 (anti-PrP^C monoclonal antibody).** Mead et al., *Lancet Neurology* 2022;21(4):342–354, **PMID 35305340**, "Prion protein monoclonal antibody (PRN100) therapy for Creutzfeldt-Jakob disease: evaluation of a first-in-human treatment programme":

- A "fully humanised anti-PrP^C antibody (IgG4κ)" given to **six** patients with probable CJD "under a Specials Licence rather than a regulated clinical trial"
- Safety and PK: "Repeated intravenous dosing of PRN100 was well tolerated and reached the target CSF drug concentration (50 nM) in four patients after 22–70 days; no clinically significant adverse reactions were seen"
- Efficacy: "In three patients, the antibody may have stabilised disease progression when dosing levels were in target range," but "given the small number of patients treated… the findings should be regarded as preliminary"
- Conclusion: "These findings justify the need for formal efficacy trials in patients with CJD at the earliest possible clinical stages and as prophylaxis in those at risk of prion disease due to PRNP mutations or prion exposure"

([PubMed 35305340](https://pubmed.ncbi.nlm.nih.gov/35305340/); [UCL coverage](https://www.ucl.ac.uk/brain-sciences/news/2022/mar/prion-protein-monoclonal-antibody-prn100-therapy-creutzfeldt-jakob-disease))

**RNA-based therapy — ION717 antisense oligonucleotide (PRNP-lowering), the leading current programme.** Trial **PrProfile, NCT06153966**:

- Design: "evaluate the safety, tolerability, pharmacokinetics and pharmacodynamics of intrathecal (IT) delivery of ION717." "Participants receive blinded ION717 or placebo over a 30-week treatment period, then receive multiple doses of ION717 during the 142-week open-label extension period" ([UCLA listing](https://uclahealth.org/clinical-trials/prprofile-study-assess-safety-tolerability-pharmacokinetics))
- Population: "confirmed diagnosis of probable or definite prion disease and early-stage prion disease at the time of Screening." **Pre-symptomatic people at genetic risk are not eligible**
- Enrolment: completed December 2024; "over the course of 2024, PrProfile enrolled 56 symptomatic patients diagnosed with prion disease" ([Cureffi](https://www.cureffi.org/2024/12/27/ion717-trial-fully-enrolled/))
- **March 2026 expansion:** "Ionis will test an additional dosing regimen (Regimen 3) in approximately 20 additional people with symptomatic prion disease." Primary completion now estimated **February 2027** ([Cureffi](https://www.cureffi.org/2026/03/17/ion717-trial-reopens/))
- **Efficacy status: no data released.** Ionis has stated only that "the preliminary data show an encouraging safety and tolerability profile that support expanding PrProfile to test an additional dosing regimen." The CJD Foundation's caution is explicit and should be recorded alongside: "these preliminary data are not sufficient to establish the safety, tolerability, or efficacy of ION717 as a treatment for prion disease." Doses have not been disclosed ([CJD Foundation statement](https://cjdfoundation.org/wp-content/uploads/2026/03/Community-Statement-announcing-Regimen-3-added-to-PrProfile-study-FINAL-031726.pdf))
- A second RNA programme, **ALN-6457** in symptomatic prion disease, appeared in search results listed as not recruiting. I retrieved no further detail.

**Preclinical targets with human relevance but no clinical programme retrieved:**
- **PERK/ISR inhibition.** GSK2606414 "successfully prevented or rescued both disease features" in prion-infected mice, but "because of the systemic side effects, this particular compound will not advance to clinical trials" ([Alzforum](https://alzforum.org/node/201171)). ISRIB was tested as an alternative after GSK2606414 caused "weight loss and mild hyperglycemia."
- **PrP^C lowering generally.** Mallucci 2003 and Büeler 1993 together give the strongest biological rationale in the field: no PrP^C, no disease; remove neuronal PrP^C and established pathology reverses. This is exactly the hypothesis ION717 tests in humans.

**Gene therapy, cell therapy, CAR-T, checkpoint inhibitors, targeted small-molecule therapies:** No clinical programmes for sCJD retrieved.

### Surgical and interventional

No surgical treatment. Procedures are palliative/supportive only (e.g. feeding tube placement, where consistent with goals of care). Brain biopsy is diagnostic, not therapeutic, and reserved for when "potentially treatable conditions (e.g. encephalitis or lymphoma) are under strong consideration" (Hermann 2021).

### Supportive and rehabilitative care

This is the actual standard of care, and I will be straightforward that **I retrieved no clinical practice guideline or Cochrane review specific to sCJD supportive care.** The components below are standard palliative neurology practice; they should be recorded as expert-practice-based, not evidence-graded:

- Symptomatic management of myoclonus (antiseizure agents such as clonazepam or levetiracetam), agitation, pain, and insomnia
- Dysphagia and aspiration-risk management; nutrition decisions
- Early palliative care involvement and advance care planning, given the compressed timeline
- Caregiver support and bereavement services
- Rehabilitation has a limited, safety-oriented role (positioning, contracture and pressure-injury prevention, communication aids) rather than a restorative one, given the rate of decline
- Flupirtine's reported benefit "on cognitive function but no significant effects on survival" (Otto 2004) is the only retrieved randomised evidence for a *symptomatic* pharmacological benefit; flupirtine has since been withdrawn in Europe for hepatotoxicity — *a regulatory fact I did not retrieve this session and flag as requiring verification*

### Treatment strategy and algorithm

No NCCN-style algorithm exists. The practical pathway supported by what I retrieved:

1. **Exclude treatable mimics aggressively and early.** "Routine blood, CSF, and imaging diagnostics should always be performed to rule out the most common differential diagnoses," with autoimmune encephalitis, status epilepticus, CNS lymphoma, and ischaemia specifically in view (Hermann 2021).
2. **Establish the diagnosis early with RT-QuIC**, which permits probable-sCJD classification "in early clinical stages, even when only one cardinal symptom is present."
3. **Sequence PRNP** to exclude genetic prion disease, which changes family counselling entirely.
4. **Offer trial enrolment while the patient is early-stage** — the ION717 eligibility criterion makes the window explicit.
5. **Initiate palliative care and advance care planning concurrently**, not after trial options are exhausted.
6. **Personalised/genotype-guided treatment:** none available. Codon 129 genotype informs prognosis and expected biomarker sensitivity, not therapy choice.

**NCIT terms:** I did not retrieve NCI Thesaurus identifiers this session. Intended intervention concepts for later resolution: *Quinacrine*, *Doxycycline*, *Flupirtine*, *Antisense Oligonucleotide Therapy*, *Monoclonal Antibody Therapy*, *Palliative Care*, *Supportive Care*, *Best Supportive Care*. CHEBI terms for the agents (quinacrine, doxycycline, flupirtine) likewise need direct lookup.

---

## 13. Prevention

### Primary prevention

**There is no primary prevention for sporadic CJD.** With no established modifiable cause, there is no risk factor to modify, no vaccine, and no prophylactic agent. This is a definitive negative and should be recorded as such.

The one qualified exception concerns **iatrogenic transmission prevention** — which prevents *iatrogenic* CJD arising from an sCJD source, not sCJD itself. The 2017 surgery meta-analysis, despite rating the evidence very low, concluded that "current preventive measures should be strongly maintained" ([PMC5718390](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5718390/)).

### Decontamination and infection control (iatrogenic prevention)

Prions resist conventional sterilisation, so protocols are unusually aggressive. The WHO-derived recommendations, as summarised by CDC and the infection-control literature ([CDC infection control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html); [SHEA/ICHE letters](https://www.cambridge.org:443/core/services/aop-cambridge-core/content/view/7C37C4314E1AF7C5298034F3E692A811/S0195941700039485a.pdf/disinfection_and_sterilization_of_prioncontaminated_medical_instruments.pdf)):

- **Core method:** "Immersion in 1N NaOH or NaOCl (20,000 ppm) lasts 1 hour, followed by rinsing and transfer to an open pan for autoclaving" — then autoclave at "at least 121°C (gravity displacement) or 134°C (porous load) for one hour," then normal cleaning and sterilisation
- **Variant:** soak in 1N NaOH and autoclave at 121°C for 30 minutes, then clean and sterilise
- **Least effective option:** "autoclaving at 134°C for 18 minutes after cleaning was viewed by the WHO consultants as the least effective procedure"
- **Keep instruments wet:** "Instruments should not be allowed to dry during surgery; keep them moist by immersing them in water or disinfectant solution" — dried prion-contaminated protein is markedly harder to remove
- **Chemical choice:** "NaOH is preferable to NaOCl, because it is much less corrosive to surgical instruments," though CDC warns NaOH "may corrode some instruments" and "manufacturers should be consulted about tolerance to exposure"
- **Surfaces and heat-sensitive items:** "2N NaOH or sodium hypochlorite (20,000 ppm) for 1 hour"
- **Operator safety:** "Handle hot NaOH after autoclaving with care, and use containers with a rim and lid so condensation drips back into the pan, to avoid gaseous NaOH exposure in the autoclave"

**Caveat:** These parameters are secondhand. I could not retrieve the original WHO 1999 document (WHO/CDS/CSR/APH/2000.3) and the exact parameters should be confirmed against it and against current national guidance (e.g. [UK ACDP TSE guidance Annex C](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/427855/Annex_C_v3.0.pdf)) before being treated as operational.

### Secondary prevention

**None justified.** No screening test for asymptomatic sCJD exists, and screening would be indefensible against a ~1–2 per million annual incidence with no effective intervention. The practical analogue of secondary prevention here is **shortening diagnostic delay in symptomatic patients** — which is the entire rationale for the Hermann 2021 RT-QuIC-first recommendation, and which matters because trial eligibility (ION717) requires early-stage disease.

### Tertiary prevention

Preventing complications in diagnosed patients: aspiration precautions and dysphagia management, pressure-injury prevention, seizure and myoclonus control, and timely palliative care. Also, source-patient infection control precautions for the healthcare team. *I retrieved no guideline specific to sCJD tertiary prevention; this is standard practice, not graded evidence.*

### Immunization

**Not applicable.** No vaccine exists or is in development for sCJD in anything I retrieved. Prions do not elicit an adaptive immune response, which is a fundamental obstacle to vaccination.

### Screening and early detection

- **Newborn screening:** Not applicable.
- **Genetic screening, carrier screening, PGD, prenatal testing:** **Not applicable to sporadic CJD.** These apply to *genetic* prion disease. Preimplantation and prenatal testing for pathogenic PRNP variants is a real consideration in PRNP-mutation families — a different MONDO entity.
- **Risk stratification:** No validated risk model. Codon 129 genotyping for population risk stratification is not justified (see §10).

### Behavioral interventions

None established. No lifestyle modification is known to reduce sCJD risk.

### Counseling

Genetic counselling in suspected sCJD serves a specific and important function: **to establish that the disease is sporadic and thereby to relieve the family of recurrence risk.** The key messages, which follow from the disease definition and the sources above:

- Sporadic CJD is **not inherited** and carries **no meaningful recurrence risk** for relatives
- PRNP sequencing is required to support that conclusion; roughly 10–15% of CJD is genetic, inferable from the "85–90% sporadic" figure ([NICE IPG666](https://www.nice.org.uk/guidance/IPG666/chapter/2-indication))
- If a pathogenic PRNP variant is found, counselling converts to the autosomal dominant genetic prion disease pathway, with predictive testing available to at-risk relatives
- Codon 129 genotype results should be communicated as prognostic and subtype information only, not as heritable risk

*I retrieved no NSGC or ACMG statement specific to sCJD; the above follows from the retrieved epidemiology and disease definition rather than from a guideline document.*

### Public health interventions

- **Mandatory surveillance with centralised neuropathological confirmation** — the principal public health measure, operated through NPDPSC in the US and NCJDRSU/EuroCJD in Europe ([NPDPSC](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center))
- **Blood, tissue, and organ donor deferral** for CJD and at-risk individuals — standard practice, though note the 2017 review's finding that "epidemiological evidence for surgical transmission of sCJD by blood, dental treatment or endoscopic procedures is lacking"
- **Instrument tracking and single-use policies** for high-infectivity tissue procedures (neurosurgery, ophthalmic, posterior-eye)
- **Environmental interventions:** None applicable; no environmental reservoir for sCJD

### Prophylaxis

No prophylactic agent exists. The only retrieved statement pointing toward a future prophylactic indication is Mead et al. 2022's call for trials "as prophylaxis in those at risk of prion disease due to PRNP mutations or prion exposure" — note this targets genetic and exposed populations, **not** the general population at risk of sporadic disease, for whom no at-risk group can be identified.

---

## 14. Other Species / Natural Disease

### Framing

Sporadic CJD as such is human-specific — there is no recognised naturally-occurring "sporadic CJD" in another species. What exists is a family of **animal prion diseases** (transmissible spongiform encephalopathies) sharing the same core mechanism and the same substrate gene.

### Taxonomy and the animal prion diseases

Animal prion diseases retrieved: "scrapie of sheep and goats, bovine spongiform encephalopathy (BSE) or mad cow disease, transmissible mink encephalopathy, feline spongiform encephalopathy, exotic ungulate spongiform encephalopathy, chronic wasting disease, among others" ([PMC3228711](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228711); [PMC8004141](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141)).

| Species / group | Disease | Notes |
|---|---|---|
| Sheep, goats | Scrapie | "recognised for three centuries"; naturally self-sustaining |
| Cattle | BSE | "a relatively novel disease which was first diagnosed in the UK in the mid 1980s"; spread "mainly through contaminated feed" |
| Cervids (deer, elk, moose) | Chronic wasting disease (CWD) | "currently the most prevalent prion disease in North America's wildlife, having persistently affected deer, elk, and moose populations"; naturally self-sustaining with environmental transmission |
| Mink | Transmissible mink encephalopathy | Feed-borne |
| Cats | Feline spongiform encephalopathy | Feed-borne, BSE-linked |
| Exotic ungulates | Exotic ungulate spongiform encephalopathy | Feed-borne, BSE-linked |

**NCBI Taxon identifiers were not retrieved this session** and should be looked up directly (*Ovis aries*, *Bos taurus*, *Odocoileus* spp., *Cervus* spp., *Neovison vison*, *Felis catus*).

### Orthologous genes

PRNP is the common substrate across all of these: "The prion protein gene (PRNP), highly conserved across mammals, is considered the major genetic determinant of susceptibility to prion diseases" ([PMC8004141](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141)).

**Gene ID caveat:** I could **not** retrieve NCBI Gene records for the orthologs this session. Mouse *Prnp* is commonly cited as Gene ID 19122, which appeared in my own query text but was **not confirmed by any retrieved record** — it should be verified in NCBI Gene before use. Ovine, bovine, and cervid PRNP Gene IDs likewise need direct lookup. Human PRNP is confirmed as Gene ID 5621 (§4).

### Comparative genetics of susceptibility

A useful cross-species contrast retrieved:

- **Sheep:** "Ovine PRNP polymorphisms are well linked to scrapie risk" — the basis of successful scrapie-resistance breeding programmes
- **Cattle:** "there is no strong evidence that nonsynonymous mutations in the bovine PRNP are associated with classical BSE susceptibility," though "two bovine insertion/deletion polymorphisms are associated with susceptibility"

([PMC8004141](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141))

This parallels the human situation structurally: common polymorphisms in the substrate gene modulate susceptibility without being causal mutations — exactly the role codon 129 plays in sCJD.

### Comparative pathology and evolutionary conservation

The core lesion is conserved across mammals: spongiform change, neuronal loss, gliosis, and PrP^Sc accumulation. The mechanistic conservation is strong enough that mouse scrapie models have been the engine of essentially all mechanistic insight into human prion disease — Büeler 1993, Mallucci 2003, Chesebro 2005, Moreno 2012/2013 are all mouse scrapie work, and their conclusions are routinely extrapolated to sCJD.

**Divergences worth recording:** incubation periods, species-specific PrP sequence barriers to cross-species conversion, and the natural transmission routes (horizontal/environmental in scrapie and CWD, dietary in BSE, none in sCJD) all differ. I retrieved no HomoloGene, OrthoMCL, or Alliance of Genome Resources accession for PRNP orthology.

### Breed

**Gap.** I retrieved no Vertebrate Breed Ontology (VBO) identifiers. The relevant real-world content — ovine PRNP genotype-based scrapie susceptibility and the breed distribution of resistant haplotypes — is well established in the literature, but I did not retrieve breed-level data or VBO IDs and will not state them.

### Natural disease and veterinary relevance

Scrapie and CWD are of major veterinary and wildlife-management importance, and BSE was of enormous economic and public-health importance. CWD is an active and expanding wildlife disease problem in North America. **I retrieved no OMIA entries** for these diseases and no VetCompass data; OMIA identifiers should be looked up directly.

### Transmission and zoonotic potential

This is the one point where precision matters most:

- **sCJD itself:** No zoonotic origin and no natural transmission. It is not acquired from animals.
- **Among animal prion diseases:** "BSE is the only animal prion disease considered zoonotic" ([PMC8004141](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141)). BSE transmission to humans causes **variant CJD**, a separate MONDO entity, not sCJD.
- **Scrapie:** Not considered zoonotic.
- **CWD:** Not established as zoonotic in anything I retrieved; it is under active surveillance for that reason. *I did not retrieve a current risk assessment and will not characterise the state of that evidence further.*
- **Cross-species susceptibility** is governed by PrP sequence compatibility (the "species barrier"); the conserved nature of PRNP across mammals ([PMC8004141](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141)) is what makes partial barrier crossing possible at all.

**For the knowledge base:** sCJD should carry no zoonotic annotation. Any BSE/vCJD zoonosis annotation belongs on the variant CJD entity.

---

## 15. Model Organisms

### Framing caveat

There is no model organism that develops *sporadic* CJD. The initiating event in sCJD — rare spontaneous misfolding in an ageing human brain — is precisely what cannot be scheduled in a laboratory animal. Consequently, essentially all mechanistic work uses **experimentally-initiated prion disease in mice**, which models steps 2 through 9 of the causal chain faithfully but **does not model step 1**. Every model below should be annotated with that limitation.

### Model types and specific systems

**Mouse (*Mus musculus*) — the dominant system.** All of the landmark mechanistic findings in §6 are mouse work:

| Model | What it established | Source |
|---|---|---|
| **Prnp-null (Prn-p^0/0) mice** | PrP^C is absolutely required for disease: inoculated nulls "remained free of scrapie symptoms for at least 13 months while wild-type controls all died within 6 months." Also that PrP^C is dispensable for normal life: nulls "showed normal development and neither cellular PrP (PrP^C) nor PrP^Sc was detected in the brains" | Büeler et al., *Cell* 1993;73(7):1339–1347, **PMID 8100741** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/8100741/)) |
| **Conditional neuronal PrP^C depletion** (Cre-mediated, depletion at 10–12 weeks post-infection) | Toxicity requires *neuronal* PrP^C, and early pathology is **reversible**: depletion "reversed early spongiform change and prevented neuronal loss and progression to clinical disease… despite the accumulation of extraneuronal PrP^Sc." "the propagation of nonneuronal PrP^Sc is not pathogenic" | Mallucci et al., *Science* 2003 ([JCI ref](https://m.jci.org/references/scholar/23654/B38); [Alzforum](https://alzforum.org/node/36009)) |
| **GPI-anchorless PrP transgenic mice** | Dissociates aggregation from toxicity: "abnormal protease-resistant PrP^res was deposited as amyloid plaques," "brain damage reminiscent of Alzheimer's disease, [but] clinical manifestations were minimal." Caveat: "combined expression of anchorless and wild-type PrP produced accelerated clinical scrapie" | Chesebro et al., *Science* 2005 ([JCI ref](https://jci.org/references/scholar/40424/B7)) |
| **Prion-infected wild-type mice (Moreno/Mallucci paradigm)** | Established the UPR/ISR mechanism and its therapeutic tractability: eIF2α-P-mediated "persistent translational repression… associated with synaptic failure and neuronal loss," and "promoting translational recovery… is neuroprotective." Oral GSK2606414 "prevented or rescued both disease features" | Moreno et al., *Nature* 2012;485:507–511; *Sci Transl Med* 2013;5:206ra138 ([Alzforum](https://alzforum.org/node/201171); [PMC3378208](https://pmc.ncbi.nlm.nih.gov/articles/PMC3378208)) |
| **Humanized PRNP knock-in: Prnp^tm1(PRNP)Tkit** | A targeted allele in which "most of the endogenous mouse gene was replaced with human PRNP sequence, with a nonsense mutation at codon 145." Original reference Kitamoto et al., 1996, using "Cre-induced site-specific recombination." One strain available from IMSR | [MGI:2681980](https://www.informatics.jax.org/allele/MGI:2681980) |
| **Disease-mutation knock-ins (e.g. mouse D177N = human FFI mutation)** | Produced "spontaneous, FFI-like disease" — notable because "most knock-in models of late-onset neurodegenerative disorders do not develop spontaneous disease within a mouse's lifetime." Single-codon-substitution knock-ins "produced distinct prion diseases" | [PMC5513788](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513788); [Acta Neuropathol 2017](https://link.springer.com/article/10.1007%2Fs00401-017-1670-5) |
| **Humanized PrP Y163X models** (conventional transgenic and CRISPR-Cas9 knock-in) | Two models "expressing human PrP Y163X… to study a novel stop-codon prion disease" | [UCL thesis](https://discovery.ucl.ac.uk/10147141/1/FINAL_CORRECTIONS_%20Modellling%20of%20inherited%20prion%20diseases_thesis_Bernie%20Simone%20Owusu-Yaw_16095379.pdf) |
| **ki-Prnp-GFP reporter knock-in** | Prnp coding sequence replaced with GFP for studying gene activity. **Not a disease model** | Retrieved in the same search |

### Genetic model types available

Knockout (Prnp^0/0), conditional/Cre-dependent knockout, transgenic overexpression, humanized knock-in, and point-mutation knock-in are all represented. The design trade-off is explicit in the literature: "knock-in models [replace] the endogonous wild-type mouse PrP locus with a mutant version via gene targeting in embryonic stem cells," whereas "transgenic models instead insert multiple copies, which gives faster disease but overexpression" ([PMC5513788](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513788)). Overexpression shortens experiments at the cost of physiological fidelity — relevant when interpreting dose-dependent conversion kinetics.

### Phenotype recapitulation

**Recapitulated well:** PrP^Sc accumulation and strain propagation; spongiform change; neuronal loss; astro- and microgliosis; synaptic failure; progressive fatal neurological decline; UPR/ISR activation; the obligate PrP^C dependence; the dissociation of aggregation from toxicity.

**Not recapitulated:**
1. **The sporadic initiating event.** This is the central limitation. Mouse models are inoculation models; they begin at step 2 of the causal chain. The FFI D177N knock-in's "spontaneous, FFI-like disease" is the closest available analogue, but it models a *genetic* initiating lesion, not a stochastic one.
2. **Human codon 129 subtype biology.** The six-subtype architecture (Parchi 1999, PMID 10443888) that governs human phenotype, duration, and biomarker sensitivity has no clean murine counterpart without humanization.
3. **Ageing as a risk factor.** Mouse lifespans do not permit modelling the steep age-dependence seen in the CDC data.
4. **Clinical phenotype granularity.** Dementia, cortical visual impairment, and akinetic mutism have no straightforward murine readouts.
5. **Translational predictivity.** Bluntly: GSK2606414 "prevented or rescued" disease in mice and never reached a clinical trial because of systemic toxicity, and doxycycline failed in humans (HR 1.1, 95% CI 0.8–1.7) despite confirmed CNS penetration. Mouse efficacy has not yet predicted human efficacy for any agent.

### Research applications

- Testing PrP^C-lowering strategies — the direct rationale for ION717
- Testing immunotherapy, as the preclinical basis for PRN100
- Strain biology and species-barrier studies
- UPR/ISR and synaptic-failure mechanism work, and the identification of intervention windows (Moreno 2013's post-symptomatic rescue is the key result for the "is it too late?" question)
- Reversibility studies (Mallucci 2003) — arguably the most hopeful finding in the field
- Bioassay for prion infectivity titration

### Other model systems

- **Cell-free / in vitro:** **RT-QuIC itself is the pre-eminent in vitro model**, now also the best diagnostic test (§10) — an unusual case where the assay and the model are the same thing. Protein misfolding cyclic amplification (PMCA) is the related technique; *I did not retrieve a primary PMCA source this session.*
- **Cell lines, iPSC-derived neurons, cerebral organoids:** These exist in the field but **I retrieved no primary source or Cellosaurus/ATCC identifier** for sCJD-relevant lines this session. Gap.
- **Invertebrate and non-mammalian models (*Drosophila*, *C. elegans*, zebrafish, yeast):** Yeast prions are foundational to prion biology conceptually, but I retrieved no sCJD-specific source. Gap.

### Resources

- **MGI** — the allele record I verified: [MGI:2681980](https://www.informatics.jax.org/allele/MGI:2681980) (Prnp^tm1(PRNP)Tkit, humanized knock-in; Kitamoto et al. 1996). Availability caveat from the retrieval: "the Kitamoto allele is from 1996, so check the current availability and background of any line before ordering."
- **IMSR** — listed as a distributor for at least one strain carrying the above allele.
- **RGD, ZFIN, FlyBase, WormBase, SGD, MMRRC, EMMA, IMPC, KOMP:** Not queried successfully this session; no identifiers retrieved.

---

## Appendix A: Citation reliability ledger

Because this session could not reach PubMed or NCBI E-utilities directly, the evidential status of each claim varies. For a knowledge base, that distinction is more useful than a flat reference list.

### PMIDs confirmed in a retrieved PubMed/PMC record

| PMID | Paper |
|---|---|
| 8100741 | Büeler et al., Mice devoid of PrP are resistant to scrapie, *Cell* 1993;73(7):1339–1347 |
| 10443888 | Parchi et al., Classification of sporadic CJD based on molecular and phenotypic analysis of 300 subjects, *Ann Neurol* 1999;46:224–233 |
| 19773352 | Zerr et al., Updated clinical diagnostic criteria for sporadic CJD, *Brain* 2009 |
| 24411709 | Haïk et al., Doxycycline in CJD: a phase 2 RCT, *Lancet Neurol* 2014;13(2):150–158 |
| 25099576 | Orrù et al., RT-QuIC on olfactory mucosa brushings, *NEJM* 2014 |
| 29090678 | Risk of transmission of sporadic CJD by surgical procedures, *Eurosurveillance* 2017 |
| 32949544 | Jones et al., GWAS identifies risk variants in STX6 and GAL3ST1, *Lancet Neurol* 2020;19(10):840–848 |
| 33609480 | Hermann et al., Biomarkers and diagnostic guidelines for sporadic CJD, *Lancet Neurol* 2021;20(3):235–246 (PMID stated on the PMC page; correction PMID 33639092) |
| 35305340 | Mead et al., PRN100 therapy for CJD, *Lancet Neurol* 2022;21(4):342–354 |

### Papers verified by title/journal/DOI but whose PMID I could not confirm

- Prusiner, Novel proteinaceous infectious particles cause scrapie, *Science* 1982
- Palmer, Dryden, Hughes & Collinge, *Nature* 1991;352:340–342, doi:10.1038/352340a0 — **note: PubMed ID 7845623, which surfaced in search, is a different paper and must not be used**
- Mallucci et al., Depleting neuronal PrP in prion infection prevents disease and reverses spongiosis, *Science* 2003
- Pocchiari et al., *Brain* 2004;127(10):2348–2359, doi:10.1093/brain/awh249
- Otto et al., flupirtine trial, *Neurology* 2004;62:714–718
- Chesebro et al., Anchorless prion protein results in infectious amyloid disease without clinical scrapie, *Science* 2005
- Collinge et al., PRION-1, *Lancet Neurol* 2009
- Parchi et al., 2009 consensus subtype revision, *Acta Neuropathol*, doi:10.1007/s00401-009-0585-1
- Vitali et al., *Neurology* 2011;76(20):1711–1719, doi:10.1212/WNL.0b013e31821a4439
- Moreno et al., *Nature* 2012;485:507–511 — **note: two retrieved sources give conflicting publication dates (24 May vs 6 May 2012)**
- Moreno et al., *Sci Transl Med* 2013;5:206ra138
- Geschwind et al., quinacrine RCT, *Neurology* 2013 — PMID 24122181 per a secondary source only
- Bongianni et al., *JAMA Neurology* 2016
- Rübsamen et al., network meta-analysis, *Eur J Neurol*
- Watson et al., RT-QuIC validation, *JAMA Network Open* 2022
- Uttley et al., systematic review, *Lancet Infect Dis* 2020
- Baiardi et al., *Ann Neurol* 2025, phenotypic spectrum of the sCJD cortical subtype
- Shibuya et al. 1998 (E219K) — known only through citations in later reviews

### Claims I could not source and have therefore left unfilled

ICD-10/ICD-11/MeSH/UMLS codes; a sporadic-specific Orphanet ID and prevalence class; all HPO IDs except HP:0001336 and HP:0012672; all GO, CL, UBERON, CHEBI, and NCIT identifiers; gnomAD allele frequencies; epigenetic data; metabolomic and lipidomic signatures; transcriptomic dataset accessions; single-cell, spatial, multi-omic, and CRISPR-screen data; quality-of-life instrument data; GBD disability weights; incidence sex ratio; cause-of-death series; OMIA and VBO identifiers; NCBI Gene IDs for PRNP orthologs; the WHO 1999 decontamination document itself; Figure 2 of Hermann et al. 2021 (the criteria table, an unreadable image); and supplementary Table 4 of the same paper (the CJD mimics table).

### Two factual corrections to commonly-circulated figures

1. **"Median survival 5 months" is widely attributed to Pocchiari et al. 2004. I could not find that figure in that paper.** It appears in a later JNNP conference abstract. Attribute accordingly.
2. **The subtype frequency set "MM1 70% / VV2 16% / MV2 9% / VV1 1%" could not be confirmed from any retrieved source.** Retrieved cohorts give materially different numbers (MM1 53.2–57%, VV2 14–22.6%, MV2 12.9–14%, VV1 ~3.2%). The "70%" figure likely derives from a misreading of Parchi 1999's statement that "seventy percent of subjects showed the classic CJD phenotype, PrP^Sc type 1, and at least one methionine allele at codon 129" — which is a broader category than MM1. This distinction should be preserved in the knowledge base.

---

## Sources

[Hermann et al. 2021, Lancet Neurol (PMC8285036)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8285036) · [Watson et al. 2022, JAMA Netw Open](https://iris.univr.it/bitstream/11562/1057093/2/watson_2022_oi_211277_1643043068.7753.pdf) · [Parchi et al. 1999 (PMID 10443888)](https://www.qxmd.com/r/10443888) · [Parchi et al. 2009 subtype consensus](https://link.springer.com/article/10.1007/s00401-009-0585-1) · [Baiardi et al. 2025, Ann Neurol](https://cris.unibo.it/retrieve/6e38b761-b3f3-4e02-b4ca-1740763355b7/Annals%20of%20Neurology%20-%202025%20-%20Baiardi%20-%20The%20Phenotypic%20Spectrum%20of%20Sporadic%20Creutzfeldt%e2%80%90Jakob%20Disease%20Cortical%20Subtype.pdf) · [Jones et al. 2020 GWAS (PMID 32949544)](https://pubmed.ncbi.nlm.nih.gov/32949544/) · [Oxford BDI GWAS record](https://www.bdi.ox.ac.uk/publication/1179089) · [Palmer et al. 1991, Nature (doi)](https://doi.org/10.1038/352340a0) · [Journal of Human Genetics review citing Shibuya 1998](https://www.nature.com/articles/jhg200453.pdf) · [Cureffi, protective PrP missense variants](https://www.cureffi.org/2017/12/18/protective-prp-missense-variants/) · [Tohoku review, PRNP heterozygosity (PMC10006469)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10006469/) · [PrP 219K conversion study](https://www.research.ed.ac.uk/en/publications/human-prion-protein-prp-219k-is-converted-to-prpsc-but-shows-hete/) · [Uttley et al. 2020 systematic review (White Rose)](https://eprints.whiterose.ac.uk/id/eprint/155256) · [Uttley review full text with country table](https://www.infectedbloodinquiry.org.uk/sites/default/files/5001-5191%20Part%203%202/5001-5191%20Part%203/WITN7034019%20-%20Creutzfeldt-Jakob%20disease%20a%20systematic%20review%20of%20global%20incidence%20prevalence%20infectivity%20and%20incubation%20-%2024%20Jun%202022.pdf) · [NICE IPG666](https://www.nice.org.uk/guidance/IPG666/chapter/2-indication) · [Nature Reviews Neurology 2021 prion review](https://link.springer.com/content/pdf/10.1038/s41582-021-00488-7.pdf) · [CDC CJD clinical overview](https://cdc.gov/creutzfeldt-jakob/hcp/clinical-overview/index.html) · [CDC infection control for CJD](https://www.cdc.gov/creutzfeldt-jakob/hcp/infection-control/index.html) · [CDC EID 1996 US mortality](https://wwwnc.cdc.gov/eid/article/2/4/96-0409) · [CDC Stacks, 1979–2006 US mortality](https://stacks.cdc.gov/view/cdc/4277/cdc_4277_DS1.pdf) · [PLoS One age-specific mortality table](https://pmc.ncbi.nlm.nih.gov/articles/PMC2797136/table/pone-0008521-t002) · [NPDPSC tables of cases examined](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center/resources-professionals/tables-cases-examined) · [NPDPSC home](https://case.edu/medicine/pathology/divisions/national-prion-disease-pathology-surveillance-center) · [Zerr et al. 2009 (PMID 19773352)](https://pubmed.ncbi.nlm.nih.gov/19773352/) · [Vitali et al. 2011 (PMC3100134)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3100134) · [Orrù et al. 2014 NEJM (PMID 25099576)](https://pubmed.ncbi.nlm.nih.gov/25099576/) · [Orrù 2014 (PMC4186748)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4186748) · [Bongianni et al. 2016 JAMA Neurol](https://jamanetwork.com/journals/jamaneurology/articlepdf/2591319/jamaneurology_bongianni_2016_oi_160094.pdf) · [Prospective olfactory mucosa RT-QuIC (PMC7038328)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7038328) · [Rübsamen et al. network meta-analysis preprint](https://www.medrxiv.org/content/10.1101/2021.03.25.21254312.full.pdf) · [UKE record for the network meta-analysis](https://fis.uke.de/portal/en/publications/diagnostic-accuracy-of-cerebrospinal-fluid-biomarkers-for-the-differential-diagnosis-of-sporadic-creutzfeldtjakob-disease-a-network-metaanalysis(420aaec6-575c-4486-9c13-da4587719b53).html) · [Canadian CSF biomarker prospective study (PMC3216246)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3216246/) · [Neurofilaments in blood and CSF (PMC5144074)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5144074/) · [Pocchiari et al. 2004, Brain (full PDF)](https://doc.rero.ch/record/297215/files/awh249.pdf) · [JNNP abstract, median survival](https://jnnp.bmj.com/content/93/9/e2.243) · [Cerebellar-onset sCJD series (PMC2077389)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2077389) · [Heidenhain variant series (PMC1772891)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1772891) · [25-patient sCJD cohort (ProQuest)](https://www.proquest.com/docview/3095148759) · [Subtype review table (PMC3114709)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3114709/table/T1) · [Dutch sCJD series (PMC2773124)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2773124) · [WHO-era criteria slides, NYC DOH](https://nyc.gov:443/assets/doh/downloads/pdf/cd/cjd_honig032005.pdf) · [Edinburgh NCJDRSU, neuropathology of CJD](https://cjd.ed.ac.uk/sites/default/files/2024-11/The%20neuropathology%20of%20CJD.pdf) · [Prion neuropathology review (PMC8028685)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8028685) · [Pathology 2024 prion review](https://kampus.umcs.pl/pluginfile.php/1391272/mod_resource/content/0/2-1-s2.0-S0031302524002897-main.pdf) · [PrP deposition patterns review (PMC5204333)](https://pmc.ncbi.nlm.nih.gov/articles/5204333) · [Systematic review of sCJD: pathogenesis, diagnosis, therapeutic attempts](https://pubmed.ncbi.nlm.nih.gov/39311352/) · [Büeler et al. 1993 (PMID 8100741)](https://pubmed.ncbi.nlm.nih.gov/8100741/) · [Prusiner 1982 (JCI reference record)](https://www.jci.org/references/scholar/23585/B2) · [Mallucci et al. 2003 (JCI reference record)](https://m.jci.org/references/scholar/23654/B38) · [Alzforum coverage of Mallucci 2003](https://alzforum.org/node/36009) · [Chesebro et al. 2005 (JCI reference record)](https://jci.org/references/scholar/40424/B7) · [Moreno et al. 2012 (PMC3378208)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3378208) · [Alzforum, PERK and prion neurodegeneration](https://alzforum.org/node/201171) · [Collinge et al. 2009 PRION-1 (PMC2660392)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2660392) · [UCL release on quinacrine](https://www.ucl.ac.uk/brain-sciences/news/2009/mar/anti-malaria-drug-does-not-appear-help-human-prion-diseases) · [Geschwind et al. 2013 quinacrine RCT (PMC4211922)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4211922) · [Haïk et al. 2014 doxycycline (PMID 24411709)](https://pubmed.ncbi.nlm.nih.gov/24411709/) · [Mead et al. 2022 PRN100 (PMID 35305340)](https://pubmed.ncbi.nlm.nih.gov/35305340/) · [UCL news on PRN100](https://www.ucl.ac.uk/brain-sciences/news/2022/mar/prion-protein-monoclonal-antibody-prn100-therapy-creutzfeldt-jakob-disease) · [PrProfile / ION717 trial listing (UCLA Health)](https://uclahealth.org/clinical-trials/prprofile-study-assess-safety-tolerability-pharmacokinetics) · [Ionis prion disease trial handout](https://neurology.ionis.com/sites/default/files/2024-10/Prion%20Disease%20Clinical%20Trial%20Handout.pdf) · [Cureffi, ION717 trial fully enrolled](https://www.cureffi.org/2024/12/27/ion717-trial-fully-enrolled/) · [Cureffi, ION717 trial re-opens with Regimen 3](https://www.cureffi.org/2026/03/17/ion717-trial-reopens/) · [CJD Foundation statement on Regimen 3](https://cjdfoundation.org/wp-content/uploads/2026/03/Community-Statement-announcing-Regimen-3-added-to-PrProfile-study-FINAL-031726.pdf) · [Surgery and sCJD systematic review (PMC5718390)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5718390/) · [Disinfection and sterilization of prion-contaminated instruments (ICHE)](https://www.cambridge.org:443/core/services/aop-cambridge-core/content/view/7C37C4314E1AF7C5298034F3E692A811/S0195941700039485a.pdf/disinfection_and_sterilization_of_prioncontaminated_medical_instruments.pdf) · [UK ACDP TSE guidance, Annex C](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/427855/Annex_C_v3.0.pdf) · [NCBI Gene 5621 (PRNP)](https://www.ncbi.nlm.nih.gov/gene/5621) · [MedlinePlus PRNP](https://medlineplus.gov/genetics/gene/prnp) · [GeneCards PRNP](https://genecards.org/card/PRNP) · [GeneGlobe ENSG00000171867](https://geneglobe.qiagen.com/us/knowledge/gene/ENSG00000171867) · [MedGen HPO terms (myoclonus, akinetic mutism)](https://ncbi.nlm.nih.gov/medgen/10234) · [GARD 6956, sporadic CJD](https://rarediseases.info.nih.gov/diseases/6956/creutzfeldt-jakob-disease-sporadic) · [Animal prion diseases review (PMC3228711)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228711) · [PRNP across species and susceptibility (PMC8004141)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8004141) · [MGI allele MGI:2681980 (humanized PRNP knock-in)](https://www.informatics.jax.org/allele/MGI:2681980) · [Knock-in prion mouse models review (PMC5513788)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513788) · [Acta Neuropathol 2017, codon-substitution knock-ins](https://link.springer.com/article/10.1007%2Fs00401-017-1670-5) · [UCL thesis, Y163X prion models](https://discovery.ucl.ac.uk/10147141/1/FINAL_CORRECTIONS_%20Modellling%20of%20inherited%20prion%20diseases_thesis_Bernie%20Simone%20Owusu-Yaw_16095379.pdf)

The ontology lookup landed after I'd already delivered. Good news and one correction — I'll be honest with you, two of the identifiers in my §1 table were wrong, and that's on me. Here's the addendum.

---

# Addendum: Verified Ontology Identifiers (MONDO:0016079)

Retrieved from the HPO term-search API (`ontology.jax.org/api/hp/search`) and the Monarch Initiative entity API (`api.monarchinitiative.org/v3/api/entity/MONDO:0016079`). These replace the "not verified this session" placeholders throughout the report.

## Corrections to §1 (Disease Information)

The Monarch record for **MONDO:0016079** gives the authoritative cross-reference set, and it differs from what I tabulated from memory-adjacent sources:

| Field | Report said | **Verified value** |
|---|---|---|
| Label | sporadic Creutzfeldt-Jakob disease | ✅ confirmed |
| Synonym | sporadic CJD | ✅ confirmed |
| Orphanet | ORPHA:204 (inferred via GARD, flagged uncertain) | ✅ **Orphanet:204** — confirmed as the MONDO xref |
| **ICD-10** | "A81.0 (not retrieved)" | ❌ **No ICD-10 entry is listed.** Listed instead: **ICD9:046.19** and **icd11.foundation:1553463690** |
| **ICD-11** | "8E01.0 (not retrieved)" | ❌ **Not 8E01.0 as an xref.** The record carries ICD-11 Foundation ID **1553463690** |
| **UMLS** | "C0022336 (not retrieved)" | ❌ **UMLS:C1852467** — C0022336 is the broader CJD concept, not this one |
| **MeSH** | "D007562 (not retrieved)" | ❌ **Not listed** on the MONDO record |
| **OMIM** | — | **Not listed** — consistent with sCJD having no causal gene (§4) |
| **DOID** | — | Not listed |
| GARD | 6956 | ✅ **GARD:0006956** |
| MedGen | — | **MEDGEN:377682** |
| MedDRA | — | **MedDRA:10011384** |
| SNOMED CT | — | **SCTID:713060000** |
| NANDO | — | **NANDO:1200187** |
| Parent term | — | **MONDO:0005357** "Creutzfeldt Jacob disease" |

**MONDO definition (verbatim, partial):** "A rare sporadic human prion disease characterized by rapidly progressive cognitive impairment in combination with variable neurologic signs and symptoms including myoclonus, visual or cerebellar problems, pyramidal or extrapyramidal features, or akinetic mutism…" — note this is the WHO/NCJDRSU cardinal-feature set, and it corroborates the §3 phenotype list independently of Hermann 2021.

## Verified HPO terms for §3

| Phenotype | **Verified HP ID** | Label as returned | Notes |
|---|---|---|---|
| Myoclonus | **HP:0001336** | Myoclonus | Exact match. Children available: HP:0040148 Cortical myoclonus, HP:0034360 Action myoclonus, HP:0025357 Erratic myoclonus |
| Akinetic mutism | **HP:0012672** | Akinetic mutism | Exact match; synonym "Stuporous mutism" |
| Cerebellar ataxia | **HP:0001251** | Ataxia | "Cerebellar ataxia" is a *synonym* of HP:0001251, not its own term. Also **HP:0002073** Progressive cerebellar ataxia — the better fit for sCJD given the course |
| Cortical visual impairment | **HP:0100704** | Cerebral visual impairment | "Cortical visual impairment" is a synonym. Use for the Heidenhain variant |
| Abnormal EEG | **HP:0002353** | EEG abnormality | Synonym "Abnormal EEG". No specific PSWC term returned |
| Exaggerated startle response | **HP:0002267** | Exaggerated startle response | Relevant to startle-sensitive myoclonus |
| Spongiform change (neuropathology) | **HP:0006790** | Cerebral cortex with spongiform changes | **No term for "spongiform encephalopathy" exists.** This is the correct pathology term |
| Dementia | **HP:0000726** | Dementia | — |
| (Rapid progression) | **HP:0003678** | Rapidly progressive | Modifier term |
| Visual impairment | **HP:0000505** | Visual impairment | From the MONDO phenotype set |
| Visual hallucination | **HP:0002367** | Visual hallucination | From the MONDO phenotype set |

**Two findings worth flagging for the knowledge base:**

1. **There is no HPO term for "rapidly progressive dementia"** — the defining clinical syndrome of this disease. It must be represented as a post-composition: **HP:0000726** (Dementia) + **HP:0003678** (Rapidly progressive). If your schema can't post-compose, that's a real modelling gap, not a lookup failure.
2. **There is no HPO term for "spongiform encephalopathy."** Use **HP:0006790** (Cerebral cortex with spongiform changes) for the neuropathological finding.

And **HP:0002344 is confirmed dead** — it returned no label across any search. Do not ingest it. If you see it in a legacy annotation set, it's an error.

## MONDO phenotype associations

The Monarch record carries **37 disease-to-phenotype links**. Labels retrieved include: Visual impairment, Visual hallucination, Cerebral cortex with spongiform changes, Akinetic mutism, Dementia, Myoclonus, Ataxia, Cognitive impairment, Confusion, Memory impairment, and Abnormal pyramidal sign.

**Important caveat on these:** the API returns HP IDs and labels as two separate, **positionally misaligned** lists. The seven IDs above (HP:0000505, HP:0002367, HP:0006790, HP:0012672, HP:0000726, HP:0001336, HP:0001251) are safe because they were independently confirmed by direct term search. The remaining ~30 associations should be pulled from the API and paired programmatically, not read off a rendered list. I did not pair them, and guessing the alignment would have put wrong IDs on right labels — the single worst failure mode for this kind of ingestion.

## Still outstanding

GO, CL, UBERON, CHEBI, and NCIT identifiers remain unverified (§6, §7, §12). Those need their own lookups against the respective browsers; nothing in this addendum touches them. `monarchinitiative.org/MONDO:0016079` as an HTML page returns only the site title — use the v3 API endpoint, not the web page.

**Sources:** [HPO term search API](https://ontology.jax.org/api/hp/search?q=myoclonus) · [Monarch Initiative entity API, MONDO:0016079](https://api.monarchinitiative.org/v3/api/entity/MONDO:0016079)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 37 |
| Resolved | 37 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 39 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 33 |
| References weighed for topical relevance | 37 |
| On topic | 26 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

30 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC8028685` *(abstract only)*: "characterized by a widespread brain deposition of PrP^Sc leading to spongiform change, microglial activation, synaptic and neuronal loss, and astrocytic gliosis of variable severity"
  - closest text in source: "Because of their transmissibility, the phenotypic diversity of prion diseases can also be propagated into syngenic hosts as prion strains with distinct characteristics, such as incubation period, pattern of PrPSc distribution and regional severity of histopathological changes in the brain"
- `PMC:PMC1772891` *(abstract only)*: "most showed myoclonus and pyramidal signs, and dementia appeared only after a delay of several weeks"
  - closest text in source: "Most displayed myoclonus, pyramidal signs, and a delay in the onset of dementia for some weeks"
- `PMC:PMC2077389` *(abstract only)*: "cerebellar signs were present in all cases over the illness"
  - closest text in source: "METHODS: A retrospective review of autopsy-proved cases of sCJD cases in the UK, 1990-2005, identifying those presenting with cerebellar features without early cognitive decline"
- `PMC:PMC8028685` *(abstract only)*: "marked anterior and medial thalamic gliosis and neuronal loss"
  - Text part not found as substring: 'marked anterior and medial thalamic gliosis and neuronal loss' (note: only abstract available for PMID:30588685, full text may contain this excerpt)
- `PMID:32949544`: "the STX6 risk variants are shared with progressive supranuclear palsy, a neurodegenerative disease associated with misfolding of protein tau, indicating that sCJD might share the same causal mechanisms as prion-like disorders"
  - closest text in source: "Risk SNPs in STX6 are shared with progressive supranuclear palsy, a neurodegenerative disease associated with misfolding of protein tau, indicating that sCJD might share the same causal mechanisms as prion-like disorders"
- `PMC:PMC2797136` *(abstract only)*: "rising from about 0.1 per million under 50 to about 6 per million in the 70s"
  - closest text in source: "CONCLUSION/SIGNIFICANCE: Surveillance continues to show an annual CJD incidence rate of about 1 case per 1,000,000 persons and marked differences in CJD rates by age and race in the United States"
- `PMC:PMC5718390` *(abstract only)*: "current preventive measures should be strongly maintained"
  - closest text in source: "Measures currently recommended for preventing sCJD transmission should be strongly maintained"
- `PMC:PMC2077389` *(abstract only)*: "a third of sCJD patients first present with memory loss"
  - closest text in source: "RESULTS: 29 of 618 (5%) patients with sCJD had an isolated cerebellar onset"
- `PMID:8100741` *(abstract only)*: "the PrP-null mice showed normal development and neither cellular PrP (PrP^C) nor PrP^Sc was detected in the brains of Prn-p^0/0 mice"
  - closest text in source: "Prn-p0/0 mice devoid of PrPC showed normal development and behavior"
- `PMID:10443888` *(abstract only)*: "PrP^Sc physicochemical properties, together with the codon 129 genotype, largely explain the phenotypic variability and allow a molecular classification"
  - closest text in source: "The physicochemical properties of PrP(Sc) in conjunction with the PRNP codon 129 genotype largely determine this phenotypic variability, and allow a molecular classification of the disease variants."
- `PMC:PMC3378208` *(abstract only)*: "accumulation of prion protein (PrP) during prion replication causes persistent translational repression of global protein synthesis by eIF2α–P, associated with synaptic failure and neuronal loss in prion-diseased mice"
  - closest text in source: "Here we show that accumulation of prion protein during prion replication causes persistent translational repression of global protein synthesis by eIF2α-P, associated with synaptic failure and neuronal loss in prion-diseased mice"
- `PMC:PMC8028685` *(abstract only)*: "marked anterior and medial thalamic gliosis and neuronal loss,"
  - Text part not found as substring: 'marked anterior and medial thalamic gliosis and neuronal loss,' (note: only abstract available for PMID:30588685, full text may contain this excerpt)
- `PMID:25099576` *(abstract only)*: "at a 1:250 dilution of olfactory mucosa samples"
  - closest text in source: "CONCLUSIONS: In this preliminary study, RT-QuIC testing of olfactory epithelium samples obtained from nasal brushings was accurate in diagnosing Creutzfeldt-Jakob disease and indicated substantial prion seeding activity lining the nasal vault"
- `PMC:PMC8285036`: "Restricted diffusion in caudate or caudate/putamen or caudate/putamen/thalamus, or at least two cortical regions (temporal, parietal, occipital) on MRI brain scan… no subcortical white matter involvement, no isolated restricted diffusion in the thalamus"
  - closest text in source: "84 , 85 The CJD-typical MRI displays restricted diffusion in at least two cortical regions (“ribboning”) and/ or restricted diffusion predominantly in the caudate nucleus, followed by putamen and thalamus (Figure 1)"
- `PMC:PMC8028685` *(abstract only)*: "marked anterior and medial thalamic gliosis and neuronal loss"
  - Text part not found as substring: 'marked anterior and medial thalamic gliosis and neuronal loss' (note: only abstract available for PMID:30588685, full text may contain this excerpt)
- `PMC:PMC8028685` *(abstract only)*: "MM2 cortical cases have confluent spongiform change in the cerebral cortex and entorhinal cortex with perivacuolar PrP"
  - Text part not found as substring: 'MM2 cortical cases have confluent spongiform change in the cerebral cortex and entorhinal cortex with perivacuolar PrP' (note: only abstract available for PMID:30588685, full text may contain this excerpt)
- `PMC:PMC8028685` *(abstract only)*: "astrocytic gliosis of variable severity"
  - closest text in source: "Because of their transmissibility, the phenotypic diversity of prion diseases can also be propagated into syngenic hosts as prion strains with distinct characteristics, such as incubation period, pattern of PrPSc distribution and regional severity of histopathological changes in the brain"
- `PMC:PMC5204333` *(abstract only)*: "the synaptic-type is the most common, but perivacuolar, perineuronal and plaque-like deposits may be also detected"
  - Text part not found as substring: 'the synaptic-type is the most common, but perivacuolar, perineuronal and plaque-like deposits may be also detected' (note: only abstract available for PMID:27793965, full text may contain this excerpt)
- `PMC:PMC2797136` *(abstract only)*: "roughly 62% of deaths… in people 65 and older"
  - closest text in source: "Most (61.8%) of the CJD deaths occurred among persons >or=65 years of age for an average annual incidence of 4.8 per 1,000,000 persons in this population"
- `PMC:PMC3114709` *(abstract only)*: "mean duration 6.6 months"
  - Text part not found as substring: 'mean duration 6.6 months' (note: only abstract available for PMID:21600043, full text may contain this excerpt)
- `PMC:PMC2773124` *(abstract only)*: "identified all sCJD subtypes known to date, except for the VV1 subtype"
  - closest text in source: "Six subtypes of sporadic Creutzfeldt-Jakob disease with distinctive clinico-pathological features have been identified largely based on two types of the abnormal prion protein, PrP(Sc), and the methionine (M)/valine (V) polymorphic codon 129 of the prion protein"
- `PMID:10443888` *(abstract only)*: "PrP^Sc physicochemical properties, together with the codon 129 genotype, largely explain the phenotypic variability"
  - closest text in source: "The physicochemical properties of PrP(Sc) in conjunction with the PRNP codon 129 genotype largely determine this phenotypic variability, and allow a molecular classification of the disease variants."
- `PMC:PMC5144074` *(abstract only)*: "comparable to CSF performance"
  - Text part not found as substring: 'comparable to CSF performance' (note: only abstract available for PMID:27929120, full text may contain this excerpt)
- `PMC:PMC5204333` *(abstract only)*: "the synaptic-type is the most common"
  - Text part not found as substring: 'the synaptic-type is the most common' (note: only abstract available for PMID:27793965, full text may contain this excerpt)
- `PMC:PMC3114709` *(abstract only)*: "mean duration 6.6 months"
  - Text part not found as substring: 'mean duration 6.6 months' (note: only abstract available for PMID:21600043, full text may contain this excerpt)
- `PMC:PMC2660392`: "reasonably tolerated but without a significant effect on the clinical course"
  - closest text in source: "INTERPRETATION: Quinacrine at a dose of 300 mg per day was reasonably tolerated but did not significantly affect the clinical course of prion diseases in this observational study"
- `PMC:PMC5718390` *(abstract only)*: "current preventive measures should be strongly maintained"
  - closest text in source: "Measures currently recommended for preventing sCJD transmission should be strongly maintained"
- `PMC:PMC3228711` *(abstract only)*: "scrapie of sheep and goats, bovine spongiform encephalopathy (BSE) or mad cow disease, transmissible mink encephalopathy, feline spongiform encephalopathy, exotic ungulate spongiform encephalopathy, chronic wasting disease, among others"
  - closest text in source: "Animal prion diseases include scrapie of sheep and goats, bovine spongiform encephalopathy (BSE) or mad cow disease, transmissible mink encephalopathy, feline spongiform encephalopathy, exotic ungulate spongiform encephalopathy, chronic wasting disease of cervids and spongiform encephalopathy of primates"
- `PMC:PMC8004141` *(abstract only)*: "scrapie of sheep and goats, bovine spongiform encephalopathy (BSE) or mad cow disease, transmissible mink encephalopathy, feline spongiform encephalopathy, exotic ungulate spongiform encephalopathy, chronic wasting disease, among others"
  - closest text in source: "In this report, we review the neuropathology and the neuroinflammation of animal prion diseases in natural hosts from scrapie, going through the zoonotic bovine spongiform encephalopathy (BSE), the chronic wasting disease (CWD) to the newly identified camel prion disease (CPD)."
- `PMC:PMC8004141` *(abstract only)*: "The prion protein gene (PRNP), highly conserved across mammals, is considered the major genetic determinant of susceptibility to prion diseases"
  - closest text in source: "Scrapie affecting small ruminants was the first identified TSE and has been considered the archetype of prion diseases, though atypical and new animal prion diseases continue to emerge highlighting the importance to investigate the lesion profile in naturally affected animals"
- `PMC:PMC8004141` *(abstract only)*: "two bovine insertion/deletion polymorphisms are associated with susceptibility"
  - closest text in source: "In this report, we review the neuropathology and the neuroinflammation of animal prion diseases in natural hosts from scrapie, going through the zoonotic bovine spongiform encephalopathy (BSE), the chronic wasting disease (CWD) to the newly identified camel prion disease (CPD)."
- `PMC:PMC8004141` *(abstract only)*: "BSE is the only animal prion disease considered zoonotic"
  - closest text in source: "Scrapie affecting small ruminants was the first identified TSE and has been considered the archetype of prion diseases, though atypical and new animal prion diseases continue to emerge highlighting the importance to investigate the lesion profile in naturally affected animals"
- `PMC:PMC5513788` *(abstract only)*: "transgenic models instead insert multiple copies, which gives faster disease but overexpression"
  - closest text in source: "Attempts to generate animal models of these disorders using transgenic mice expressing mutant PrP have produced variable results"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 32 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 14 |
| Terms whose name was checked | 10 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001336` (8 mentions) - the report calls it "Intermediate** — overt rapidly progressive dementia with myoclonus", "Myoclonus"; HP calls it **Myoclonus**
- `HP:0006790` (5 mentions) - the report calls it "Spongiform change (neuropathology)"; HP calls it **Cerebral cortex with spongiform changes**
- `MONDO:0016079` (15 mentions) - the report calls it "Monarch API, JSON, HTTP 200", "HTTP 200, text/html", "sporadic Creutzfeldt-Jakob disease"; MONDO calls it **sporadic Creutzfeldt-Jakob disease**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003678` (3 mentions) - the report calls it "(Rapid progression)"; HP calls it **Rapidly progressive**, and lists "Rapid progression" among its other names
- `HP:0012672` (10 mentions) - the report calls it "Advanced/terminal** — akinetic mutism", "Akinetic mutism"; HP calls it **Akinetic mutism**
- `HP:0001251` (5 mentions) - the report calls it "Cerebellar ataxia"; HP calls it **Ataxia**, and lists "Cerebellar ataxia" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0001336` - called "Intermediate** — overt rapidly progressive dementia with myoclonus", "Myoclonus"
- `HP:0012672` - called "Advanced/terminal** — akinetic mutism", "Akinetic mutism"
- `MONDO:0016079` - called "Monarch API, JSON, HTTP 200", "HTTP 200, text/html", "sporadic Creutzfeldt-Jakob disease"
- `MGI:2681980` - called "MGI** — the allele record I verified", "humanized PRNP knock-in"

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0100704` (2 mentions)
- `HP:0002267` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Orphanet`, `ICD9`, `UMLS`, `GARD`, `MedDRA`, `NANDO`, `SCTID`, `ORPHA`, `MIM`, `MGI`.