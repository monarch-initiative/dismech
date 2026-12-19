---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T02:45:17.541865'
end_time: '2026-12-04T02:51:17.179521'
duration_seconds: 359.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RELA-Associated Inflammatory Disease
  mondo_id: MONDO:0032659
  category: Mendelian
  causal_genes: RELA
  omim_id: OMIM:618287
  synonyms: AIFBL3; CID due to RELA haploinsufficiency; CMCU; RAID; RELA haploinsufficiency-associated
    inflammatory disease; combined immunodeficiency due to RELA haploinsufficiency;
    immune deficiency and dysregulation due to RELA insufficiency; mucocutaneous ulceration,
    chronic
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
  total_cost_usd: 1.076307455
  session_id: 90d64198-0662-42c8-895f-ad1ebcc25886
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 38
  retrieval_calls: 36
  assistant_text_blocks: 2
fell_back: true
requested_provider: falcon
provider_attempts:
- provider: falcon
  succeeded: false
  error_type: ProviderNotConfiguredError
  remedy: the provider is not configured
  retryable: false
- provider: claude_code
  succeeded: true
citation_count: 9
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:28600438
  quotes_not_checkable: 1
  relevance_assessed: 20
  on_topic: 18
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 54
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 2
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0032659
    reported_labels:
    - MONDO
    ontology_label: autoinflammatory disease, familial, Behcet-like-3
  - term_id: UBERON:0002106
    reported_labels:
    - 'Hematopoietic and lymphoid system: spleen'
    ontology_label: spleen
  labels_variant: 5
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RELA-Associated Inflammatory Disease
- **MONDO ID:** MONDO:0032659 (if available)
- **Causal gene(s):** RELA
- **OMIM:** OMIM:618287
- **Synonyms:** AIFBL3; CID due to RELA haploinsufficiency; CMCU; RAID; RELA haploinsufficiency-associated inflammatory disease; combined immunodeficiency due to RELA haploinsufficiency; immune deficiency and dysregulation due to RELA insufficiency; mucocutaneous ulceration, chronic
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RELA-Associated Inflammatory Disease** covering all of the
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

Now pulling abstracts for the key papers from Europe PMC so I can quote them.

**Interpretation.** This report covers the disease at MONDO:0032659 / OMIM 618287, which OMIM calls **"Autoinflammatory disease, familial, Behçet-like 3" (AIFBL3; CMCU)**. It is caused by heterozygous variants in **RELA** (11q13.1; NCBI Gene 5970), which encodes the NF-κB subunit p65/RelA. In this report, "RAID" (RELA-associated inflammatory disease) covers the whole range of monoallelic RELA disease. That range includes haploinsufficiency (the original form), dominant-negative truncations, and a small number of missense variants.

**Method and limits.**
- PMIDs came from PubMed search result pages. Abstracts and full texts came from Europe PMC and PMC.
- PubMed article pages and E-utilities could not be reached directly, so most abstracts were read through an intermediary that limited verbatim quotes to short fragments. Quotes below are therefore brief. Statements marked *(summary-derived)* were extracted by a model from full text and should be checked against the paper.
- Several sections (epigenetics, metabolomics, QoL instruments, gnomAD frequencies, animal/veterinary disease) have no disease-specific data that I could retrieve. Those sections say so.

---

## 1. Disease Information

**Overview.** RAID is an autosomal dominant inborn error of immunity and autoinflammatory disease. It is caused by heterozygous loss-of-function RELA variants.
- OMIM describes it as "characterized predominantly by chronic mucocutaneous ulceration" (via MedGen: https://www.ncbi.nlm.nih.gov/medgen/1648375).
- The founding report described TNF-dependent ulceration of the "oral, gastrointestinal, and vaginal mucosae" (Badran et al., J Exp Med 2017, **PMID 28600438**, https://pmc.ncbi.nlm.nih.gov/articles/PMC5502421).
- The phenotype has since widened to include:
  - Behçet-like disease and IBD (PMIDs 32969189, 35412596, 36926348)
  - ALPS-like CD4 lymphoproliferation with autoimmune cytopenias (PMID 29305315)
  - Type I interferonopathy with autoimmunity (PMID 37273177)
- A 2026 systematic review of genetically defined Behçet-like disorders found that RAID "ranged from isolated mucosal ulceration to interferon-driven systemic lupus erythematosus-like disease" (Demir et al., Rheumatology (Oxford) 2026, **PMID 43108443**).

**Identifiers** (from MedGen 1648375):

| Resource | ID |
|---|---|
| OMIM | 618287 |
| MONDO | MONDO:0032659 |
| Orphanet | ORPHA:596759 |
| UMLS CUI | C4748997 |
| MedGen | 1648375 |
| Gene | RELA, NCBI Gene 5970; HGNC symbol RELA (the HGNC numeric ID was not retrieved) |
| MeSH | No disease-specific descriptor (not listed in MedGen) |
| ICD-10/ICD-11 | No specific code retrieved. Nonspecific codes such as D84.8 or ICD-11 4A60-series autoinflammatory codes would probably be used; this has not been verified |

**Synonyms.** AIFBL3; CMCU; chronic mucocutaneous ulceration; RELA haploinsufficiency; RAID (RELA-associated autoinflammatory/inflammatory disease); RelA deficiency (PMID 40134438); combined immunodeficiency due to RELA haploinsufficiency; immune deficiency and dysregulation due to RELA insufficiency.

**Data source type.** The data are aggregated from published case reports and case series of individual patients and families. There is no registry or EHR-based cohort.
- Pan et al. (Genes 2026, **PMID 42792936**) report that "A total of 72 individuals with RELA variants… were analyzed".
- An et al. (2023) noted that "only eight cases have been reported" before their series (**PMID 36926348**).

## 2. Etiology

- **Causal factor.** The cause is a germline heterozygous RELA variant that is either null (haploinsufficiency) or truncating with a dominant-negative effect.
  - Badran 2017: "A heterozygous mutation in RELA… segregated with the disease phenotype and resulted in RelA haploinsufficiency" (PMID 28600438).
  - Moriya 2023 found that 3′-end truncating variants "exert a dominant-negative effect" (**PMID 37273177**).
- **Mechanistic trigger.** TNF is the main effector of tissue injury. Badran et al. "identify TNF as a major driver of epithelial and stromal cell apoptosis in RelA haploinsufficiency" (PMID 28600438).
- **Genetic risk factors.**
  - The causal variants are listed in §4.
  - Variant class and position appear to modify phenotype. Hayakawa et al. (J Allergy Clin Immunol 2026, **PMID 41823919**) propose that residue **P290** separates haploinsufficient (upstream) from dominant-negative (downstream) nonsense variants *(summary-derived)*.
  - Pan et al. report that truncating and splice variants associate more with mucocutaneous lesions, and missense variants more with autoimmune disease (PMID 42792936).
- **Modifier genes.** None identified.
- **Environmental risk factors.** No exposures are established. Inflammatory flares are presumably triggered by TNF-inducing stimuli such as infection or mucosal injury; this is inferred from the mouse DSS and TNF-challenge models (PMID 28600438).
- **Protective factors.** None known. Reduced penetrance is documented (PMID 36926348), but its determinants have not been identified.
- **Gene–environment interaction.** The mouse data show this experimentally: Rela+/- mice are normal at baseline but develop ulceration after exposure to TNF or DSS (PMID 28600438). No human GxE data exist.

## 3. Phenotypes

The best frequency data come from An et al. 2023 (PMID 36926348; Table 1; 15 variant-positive patients from 4 families).

| Phenotype | Type | Frequency | Onset / course | Suggested HPO |
|---|---|---|---|---|
| Oral (aphthous) ulcers | Sign | 60% (9/15) | Infancy or early childhood (from age 2–3 y; one infant at 8 mo); recurrent, episodic | HP:0000155 Oral ulcer; HP:0100534 Episodic fever? (see fever row) |
| Genital ulcers (vulvar/vaginal, scrotal, anogenital) | Sign | 53% (8/15) | Childhood to adolescence; one at about 1 month (PMID 35412596) | HP:0200008 Genital ulcers (verify ID); MedGen lists "Vaginal mucosal ulceration" |
| Rash (erythema nodosum-like, urticarial, folliculitis) | Sign | 47% (7/15) | Variable | HP:0000988 Skin rash; HP:0012219 Erythema nodosum |
| Recurrent fever (>38 °C) | Symptom | 40% (6/15) | Periodic | HP:0001954 Recurrent fever |
| Arthralgia/arthritis | Symptom/sign | 40% | Episodic | HP:0002829 Arthralgia; HP:0001369 Arthritis |
| GI involvement (ileitis, Crohn's-like or pan-enteric IBD, bloody stools, abdominal pain) | Sign | 33% (5/15) | Can start in infancy (bloody stools at 6 mo; acute ileitis at 3 y in PMID 28600438) | HP:0005261? Ileitis (MedGen lists Ileitis); HP:0100280 Crohn's disease; HP:0002027 Abdominal pain |
| Headache | Symptom | 27% | — | HP:0002315 Headache |
| Conjunctivitis/episcleritis | Sign | 13% | — | HP:0000509 Conjunctivitis; HP:0100534 Episcleritis |
| Recurrent infections | Sign | 13% (MedGen also lists "Recurrent infectious disease") | — | HP:0002719 Recurrent infections |
| Autoimmune cytopenias (ITP, AIHA, neutropenia; Evans-like) | Lab | Rare (single patients, PMIDs 29305315 and 37273177) | Childhood (age 5) | HP:0001973 Autoimmune thrombocytopenia; HP:0001890 Autoimmune hemolytic anemia; HP:0001875 Neutropenia |
| Splenomegaly/lymphadenopathy (ALPS-like) | Sign | Rare (PMID 29305315) | Childhood | HP:0001744 Splenomegaly; HP:0002716 Lymphadenopathy |
| Aseptic meningitis | Sign | Rare (PMID 29305315) | Episodic | HP:0012795? Aseptic meningitis (verify) |
| SLE / lupus nephritis | Disease feature | 2 of 15 in An et al. (one fatal lupus nephritis) *(summary-derived)* | — | HP:0002725 Systemic lupus erythematosus |
| Neuromyelitis optica | Sign | Single family (PMID 32969189) | — | HP:0012220? (verify) |
| Juvenile idiopathic arthritis | Disease feature | Single patients (PMID 37273177) | Childhood | HP:0001370 Rheumatoid arthritis (closest) |
| Type I IFN signature | Lab | Dominant-negative cases (PMID 37273177); also reported with a missense variant (PMID 40876844) | — | No exact HPO term; consider an "Elevated interferon-stimulated gene expression" type term |
| Altered T-cell subsets (fewer naive and more memory/senescent CD28+CD57+ cells; increased activated CD4+CD25+ or HLA-DR+ cells; Th1 skewing) | Lab | Single patients (PMIDs 35412596, 29305315) | — | HP:0010975 Abnormal B/T cell count terms |

**Phenotype notes.**
- The HPO IDs marked "?" or "verify" were not retrieved and need to be checked.
- Many patients were first misdiagnosed. In An et al., 47% had a prior alternative diagnosis, most often Behçet's disease (PMID 36926348).
- Severity varies and is often relapsing-remitting. One SLE-associated death is reported (PMID 36926348).
- **Quality of life:** no EQ-5D, SF-36, or disease-specific QoL data exist. Recurrent painful oral and genital ulcers, GI disease, and long-term immunosuppression are the likely QoL drivers (inferred).

## 4. Genetic/Molecular Information

**Gene.** RELA (v-rel avian reticuloendotheliosis viral oncogene homolog A; p65). It encodes the transactivating subunit of the canonical NF-κB p50/p65 heterodimer. The protein has an N-terminal Rel homology domain (RHD; DNA binding and dimerization) and C-terminal transactivation domains.

**Reported pathogenic variants.** The reference transcript is NM_021975. All are germline and heterozygous.

| Variant | Type | Mechanism | Phenotype | Source |
|---|---|---|---|---|
| c.559+1G>A | Canonical splice donor (exon 6) | Haploinsufficiency: 50% mRNA and protein, no truncated protein detected | CMCU, ileitis, vaginal ulcers; 2-generation family | PMID 28600438 |
| c.736C>T p.Arg246* | Nonsense (de novo in Comrie) | NMD, haploinsufficiency | ALPS-like CD4 lymphoproliferation with cytopenias; Behçet-like family 4 in An et al. | PMIDs 29305315, 36926348 |
| c.706C>T p.Arg236* | Nonsense | Haploinsufficiency (inferred) | Familial | PMID 42792936 |
| c.985C>T p.Arg329* | Nonsense | Dominant-negative per Moriya | Behçet-like; interferonopathy, needed HSCT | PMIDs 36926348, 37273177 |
| c.1034-1G>A | Splice acceptor | Dominant-negative | Interferonopathy | PMID 37273177 |
| c.1044dupC / c.1047T>A, p.Tyr349LeufsTer13 / p.Tyr349* | Frameshift / nonsense | Reduced p-p65 and pIκBα; dominant-negative (Moriya) | Multigenerational Behçet-like disease and IBD | PMIDs 35412596, 37273177 |
| c.1153C>T p.Gln385* | Nonsense | — | Behçet-like | PMID 36926348 |
| c.1165C>T p.Gln389* | Nonsense | Dominant-negative | Mother–child pair | PMID 37273177 |
| c.1166_1184del p.Gln389fs | Frameshift | — | RelA deficiency, 2 families | PMID 40134438 |
| c.1311_1312insA p.Glu438Argfs*9 | Frameshift | — | Behçet-like | PMID 36926348 |
| c.1416dup p.Glu473Argfs*18 | Frameshift | Hypomorphic | Interferonopathy | PMID 37273177 |
| p.His487ThrfsTer7 | Frameshift | Truncated protein; impaired NF-κB; increased TNF-induced apoptosis | Irish 3-generation Behçet-like family; neuromyelitis optica | PMID 32969189 |
| c.587T>C p.Val196Ala | Missense (RHD) | Uncertain; IFN signature, reduced Tregs | Pan-enteric Crohn's-like disease | PMID 40876844 |

**Functional consequences.**
- **Loss of function.** Haploinsufficiency applies to null and early-truncating alleles. Late truncations that lose the transactivation domain but keep the RHD act as dominant-negatives (PMIDs 37273177, 41823919).
- **Impaired negative feedback.** Lucas et al. (JCI Insight 2026, **PMID 42579371**) studied "6 patients from 5 unrelated families carrying heterozygous truncating RELA variants." They showed impaired induction of the negative feedback regulators IκBα and A20.
- **No gain-of-function disease is described.**

**Classification and allele frequency.**
- ClinVar/ACMG classifications were not retrieved for individual variants.
- p.Tyr349LeufsTer13 is absent from gnomAD and TOPMed (PMID 35412596).
- gnomAD constraint metrics were not retrieved.

**Other genetic information.**
- **Somatic:** RELA is somatically altered in cancers (e.g., RELA fusion ependymoma), but that is not relevant to this germline disease.
- **Modifiers, epigenetics, chromosomal abnormalities:** none reported specifically for this disease. Whether 11q13 deletions that include RELA reproduce the phenotype is unknown.
- **Evidence status:** Genomics England PanelApp rates RELA **Green** for AIFBL3 (MONOALLELIC). It was upgraded from Amber on 10 Dec 2025 (https://panelapp.genomicsengland.co.uk/panels/1075/gene/RELA/).

## 5. Environmental Information

- **Toxins, lifestyle, occupational:** no disease-specific data.
- **Infectious agents:** no causative pathogen. Infections are plausible flare triggers (inferred). Recurrent infections occur in about 13% of patients (PMID 36926348), and immunosuppressive treatment adds infection risk. For example, one patient developed septic arthritis on infliximab (PMID 35412596).
- **Experimental exposures:** in mice, DSS (CHEBI: dextran sulfate) and exogenous TNF unmask the phenotype (PMID 28600438).

## 6. Mechanism / Pathophysiology

**Causal chain.**
1. A heterozygous germline RELA variant **leads to** about 50% loss of RelA/p65 protein through splice defects or NMD. Alternatively, a C-terminally truncated p65 that keeps the RHD but lacks the transactivation domain **results in** dominant-negative interference with wild-type NF-κB dimers (PMIDs 28600438, 37273177).
2. Reduced functional p65 **leads to** impaired canonical NF-κB activation after TNF-receptor signalling. Patient cells show lower phospho-p65 and phospho-IκBα (PMID 35412596) and impaired nuclear p65 activity (PMID 28600438).
3. Impaired NF-κB transcription **results in** defective induction of anti-apoptotic and feedback genes, including TNFAIP3/A20, TRAF1, BCL2A1, BIRC3/cIAP2 (PMID 28600438) and NFKBIA/IκBα (PMID 42579371).
4. **Branch A (tissue injury):**
   - Without these survival genes, TNF exposure **leads to** apoptosis of epithelial and stromal cells, including fibroblasts and keratinocytes/epidermis.
   - Lucas et al. also showed necroptosis (PMID 42579371).
   - Lymphocytes are not affected; they showed no increase in TNF-induced apoptosis (PMID 28600438).
   - This **results in** mucocutaneous ulceration (oral, genital, skin) and intestinal ulceration/IBD.
   - Evidence: patient fibroblasts and Rela+/- mice show TNF-induced skin ulceration and worse DSS colitis that infliximab improves (PMID 28600438).
   - That TNF comes from local innate cells is inferred.
5. **Branch B (interferonopathy and autoimmunity):**
   - Dominant-negative and truncating variants **lead to** increased TLR7 and MYD88 expression in plasmacytoid DCs and myeloid cells. This **results in** excess TLR7-driven type I/III IFN and ISG expression (PMID 37273177).
   - Monocytes show constitutive IFN and NF-κB activation, attributed to lost IκBα/A20 negative feedback (PMID 42579371).
   - This **plausibly leads to** SLE-like disease, autoimmune cytopenias, and JIA. The link between the IFN signature and the clinical autoimmunity is associative in humans.
6. **Branch C (T-cell dysregulation; single patient):** increased CD4 T-cell activation and Th1 effector function **results in** ALPS-like lymphoproliferation and cytopenias. Comrie et al. described this as "apparently largely driven by augmented T cell activation" (PMID 29305315). The mechanism is incompletely defined; a contribution from Treg instability is suspected, with reduced Tregs reported in PMID 40876844.
7. **Downstream:** recurrent inflammation and ulcer healing **lead to** chronic relapsing disease, which needs anti-TNF, colchicine, or steroid therapy. In refractory dominant-negative cases, HSCT corrected the disease, which shows that the hematopoietic compartment contributes (PMID 37273177).

**Pathways, processes, and cell types.**
- **Pathways:** canonical NF-κB (Reactome R-HSA-9020702 "Interleukin-1 signaling"/TNF signaling; KEGG hsa04064 NF-κB signaling pathway, hsa04668 TNF signaling pathway); TLR7/MyD88; type I IFN.
- **GO terms:**
  - GO:0007249 canonical NF-κB signal transduction
  - GO:0033209 tumor necrosis factor-mediated signaling pathway
  - GO:0097191 extrinsic apoptotic signaling pathway
  - GO:0070266 necroptotic process
  - GO:0034154 toll-like receptor 7 signaling pathway
  - GO:0032606 type I interferon production
  - GO:0043066 negative regulation of apoptotic process (lost)
  - GO:0042110 T cell activation
- **CL terms:**
  - CL:0000057 fibroblast
  - CL:0000066 epithelial cell
  - CL:0000312 keratinocyte
  - CL:0002563 intestinal epithelial cell
  - CL:0000784 plasmacytoid dendritic cell
  - CL:0000576 monocyte
  - CL:0000624 CD4-positive alpha-beta T cell
  - CL:0000815 regulatory T cell
- **Not available:** metabolomics, lipidomics, epigenetic, single-cell, and spatial data. Transcriptomics is limited to targeted qPCR, NanoString-type panels, and ISG scores in the cited studies.

## 7. Anatomical Structures Affected

- **Primary:**
  - Oral mucosa (UBERON:0003729 mouth mucosa)
  - Genital mucosa (UBERON:0000996 vagina; UBERON:0001300 scrotum; vulva)
  - Skin (UBERON:0002097)
  - Intestine: ileum (UBERON:0002116) and colon (UBERON:0001155)
- **Secondary:**
  - Eye: conjunctiva (UBERON:0001811), episclera
  - Joints (UBERON:0000982)
  - Hematopoietic and lymphoid system: spleen (UBERON:0002106), lymph nodes
  - CNS/meninges (aseptic meningitis; neuromyelitis optica)
  - Kidney (lupus nephritis)
- **Tissue level:** stratified squamous epithelium, intestinal epithelium, dermal stroma.
- **Subcellular level:**
  - Nucleus (GO:0005634), where p65 acts as a transcription factor
  - Cytoplasm (GO:0005737), where it is held by IκB
  - NF-κB complex (GO:0071159)
- **Lateralization:** not applicable; lesions are multifocal.

## 8. Temporal Development

- **Onset:** usually infancy or early childhood. Reported examples include an anogenital ulcer at about 1 month, bloody stools at 6 months, oral ulcers from age 2–3, ileitis at age 3, and ALPS-like disease at age 5 (PMIDs 35412596, 36926348, 28600438, 29305315). Onset in adolescence or adulthood also occurs, for example genital ulcers starting at age 12–16 (PMID 35412596).
- **Course:** chronic and lifelong, with relapses and remissions (episodic ulcers and fevers). Flares occurred when the infliximab dose fell below 5 mg/kg (PMID 28600438).
- **Remission:** treatment-induced (anti-TNF; HSCT in one patient, with more than 1 year of remission). Spontaneous remission is not documented.
- **Stages and critical periods:** not defined.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant. Variants can be inherited or de novo (de novo examples: p.Arg246* in PMID 29305315; p.Arg329* in PMID 37273177).
- **Penetrance:** incomplete ("Incomplete penetrance was observed," PMID 36926348). An asymptomatic or mildly affected carrier mother was reported in PMID 37273177.
- **Expressivity:** highly variable, even within families (PMID 36926348).
- **Not reported:** anticipation, germline mosaicism, and founder effects. Consanguinity is not relevant.
- **Epidemiology:** prevalence is unknown; this is an ultra-rare disease. About 72 individuals were compiled in 2026 (PMID 42792936). Reported families come from the USA, Ireland (PMID 32969189), Japan (PMID 37273177; Hayakawa 41823919), China (PMIDs 40134438, 42151600), and Europe (PMID 42579371). No sex bias has been reported.

## 10. Diagnostics

**Genetic testing**
- The recommended approach is an IEI or autoinflammatory gene panel that includes RELA. PanelApp lists RELA as Green on the Autoinflammatory disorders panel.
- WES and WGS are useful. The original variant was found by WES (PMID 28600438), and p.Tyr349LeufsTer13 by trio genome sequencing (PMID 35412596).
- Single-gene testing is appropriate for cascade testing of relatives.
- CMA, karyotype, FISH, mtDNA, and repeat testing are not relevant, except to look for 11q13 deletions.
- A pediatric Behçet's cohort study supports routine genetic testing of early-onset Behçet's disease and intestinal Behçet's disease (PMIDs 42682521, 43081421).

**Functional and laboratory tests (research or specialist use)**
- RelA protein by immunoblot (about 50% in haploinsufficiency)
- Phospho-p65 and phospho-IκBα after TNF stimulation (PMID 35412596)
- TNF-induced apoptosis assay in patient fibroblasts (PMID 28600438)
- Induction of NF-κB targets (TNFAIP3, NFKBIA, BCL2A1)
- Interferon-stimulated gene score (PMIDs 37273177, 40876844)
- Routine immunology is often normal, with normal lymphocyte counts and immunoglobulins (PMIDs 28600438, 29305315). Some patients have T-cell subset abnormalities or slightly raised DNT cells (2.4%, PMID 29305315).
- Inflammatory markers (CRP, ESR) rise during flares (not quantified).

**Biopsy and imaging**
- Biopsy shows ulceration with epithelial loss and ileitis or Crohn's-like ulceration (PMIDs 28600438, 35412596).
- Endoscopy and enterography are used to assess GI disease.

**Clinical criteria and differential diagnosis**
- There are no disease-specific criteria. ISSAID/PReS recommendations on genetically defined Behçet-like disorders are being developed (PMID 43108443).
- Differential diagnosis:
  - Behçet's disease, including meeting ISG/ICBD criteria
  - A20 haploinsufficiency (TNFAIP3; HA20), which is phenotypically the closest
  - NFKB1 and NFKBIA disorders
  - Trisomy 8 myelodysplasia
  - PFAPA
  - Early-onset IBD (IL10R and others)
  - ALPS (FAS)
  - Monogenic SLE
  - OTULIN and LUBAC deficiencies

**Screening:** no newborn screening. Cascade testing of relatives is appropriate.

## 11. Outcome/Prognosis

- **Survival:** no survival data. Most reported patients survive with chronic disease. One SLE/lupus-nephritis death was reported (PMID 36926348) *(summary-derived)*.
- **Morbidity:** recurrent painful ulcers, IBD complications, refractory cytopenias (one patient needed splenectomy at age 7; PMID 29305315), and treatment-related infections (septic arthritis on infliximab; PMID 35412596).
- **Prognostic factors:**
  - Dominant-negative variants (downstream of P290) appear more severe and less responsive to steroids (PMID 41823919) *(summary-derived)*.
  - An IFN signature may mark autoimmune and lupus risk (inferred from PMID 37273177).
  - An et al. found that the data "do not support a correlation between the specific mutation and clinical manifestations" *(summary-derived)*.
- **Quality of life:** no QoL instrument data.

## 12. Treatment

There are no trials or guidelines. All evidence comes from case reports and series.

| Therapy | Class / NCIT suggestion | Evidence and response |
|---|---|---|
| Infliximab ± methotrexate | Anti-TNF monoclonal antibody (NCIT C1660 Infliximab; methotrexate C642) | Remission without prednisone in the index patient; dose-dependent, flaring below 5 mg/kg (PMID 28600438). The only effective agent in one dominant-negative patient (PMID 37273177) |
| Etanercept, adalimumab | TNF inhibitors (NCIT C1715 Etanercept; C65216 Adalimumab) | Beneficial in several patients (PMIDs 36926348, 37273177); TNF inhibitors associated with favorable response (PMID 42792936) |
| Glucocorticoids | Corticosteroid (NCIT C211) | Effective for flares; less effective in dominant-negative variants (PMID 41823919) |
| Colchicine | Antimitotic/anti-inflammatory (NCIT C385) | Variable; effective in some (PMIDs 35412596, 36926348), failed in others (PMID 28600438) |
| Methotrexate combinations | — | Steroids + colchicine + methotrexate effective in one pediatric case (PMID 41591550) |
| Apremilast | PDE4 inhibitor | "Excellent control" in one patient (PMID 35412596) |
| Anakinra, canakinumab | IL-1 blockade | Mixed: failed in PMID 28600438; good response in one patient in PMID 35412596 |
| Tocilizumab | IL-6R blockade | Used before adalimumab in one patient (PMID 37273177) |
| Azathioprine, mesalamine, thalidomide, hydroxychloroquine | Immunomodulators | Generally poor or partial responses |
| MMF, IVIG, eltrombopag, rituximab, splenectomy | For cytopenias | ITP resolved after a third round of rituximab (PMID 29305315) |
| HSCT (reduced intensity) | Cell therapy (NCIT C15431?) | Full donor chimerism and more than 1 year of remission in a refractory dominant-negative patient (PMID 37273177) |
| JAK inhibitors | Targeted therapy | Proposed as "a promising option" for the IFN-driven form; not tested (PMID 37273177) |

- **Pharmacogenomics:** none disease-specific.
- **Gene or RNA therapy:** none.
- **Clinical trials:** no RELA-specific NCT trials were identified. A dedicated ClinicalTrials.gov search was not completed.
- **Suggested treatment algorithm (expert synthesis from the series, not a guideline):**
  1. Colchicine or short courses of steroids for mild mucocutaneous disease.
  2. Early anti-TNF for GI disease or steroid dependence.
  3. Consider JAK inhibition or HSCT for dominant-negative or IFN-high refractory disease.

## 13. Prevention

- **Primary:** not applicable beyond genetic counseling. Each child of an affected person has a 50% risk of inheriting the variant, with reduced penetrance. Prenatal testing and PGT are technically possible once the familial variant is known.
- **Secondary:** cascade testing of relatives and genetic testing of early-onset Behçet's disease or IBD.
- **Tertiary:** avoid under-dosing anti-TNF (PMID 28600438); monitor for infection while on biologics; screen for cytopenias and lupus nephritis in IFN-high patients (inferred).
- **Vaccination and prophylaxis:** no disease-specific guidance. Standard immunosuppression-related practice applies (no live vaccines on biologics).

## 14. Other Species / Natural Disease

- **Naturally occurring animal disease:** none found. An OMIA search was not performed, and no veterinary reports were retrieved.
- **Orthologs:** RELA is conserved across vertebrates, including mouse Rela (NCBI Gene 19697; the ID was not verified in this session).
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

- **Rela+/- mouse (heterozygous knockout).**
  - About 50% RelA, with normal development.
  - Low-dose subcutaneous TNF causes cutaneous ulceration with epidermal loss.
  - DSS colitis is worse (twofold weight loss, shorter colon) and is improved by infliximab.
  - Rela+/- mice "develop cutaneous ulceration from TNF exposure" (PMID 28600438).
  - It is a good model of TNF-dependent mucocutaneous injury. It does not reproduce spontaneous oral or genital ulcers or the IFN/autoimmune branch.
- **Rela-/- mouse.**
  - Embryonic lethal at E15–16, "concomitant with a massive degeneration of the liver by programmed cell death" (Beg et al., Nature 1995, doi:10.1038/376167a0; PMID not retrieved).
  - Lethality is rescued by deleting TNF (Doi et al., PNAS 1999) or TNFR1 (Rosenfeld et al., 2000). This establishes the TNF–RelA survival axis that underlies the human disease (https://pmc.ncbi.nlm.nih.gov/articles/PMC15883; PMIDs not retrieved).
- **Cellular models:**
  - Patient dermal fibroblasts (TNF apoptosis and necroptosis assays)
  - Patient PBMCs, pDCs, and monocytes (IFN and NF-κB signatures)
  - Overexpression of truncated RELA to test dominant negativity (PMIDs 28600438, 37273177, 42579371)
- **Not available:** no knock-in models of dominant-negative alleles and no zebrafish or iPSC models were identified.
- **Resources:** MGI (Rela alleles), IMSR.

---

### Key references (PMIDs)
- 28600438 Badran 2017 J Exp Med (https://pmc.ncbi.nlm.nih.gov/articles/PMC5502421)
- 29305315 Comrie 2018 J Allergy Clin Immunol (https://pmc.ncbi.nlm.nih.gov/articles/PMC5889970)
- 32969189 Adeeb 2021 Arthritis Rheumatol
- 35412596 Lecerf 2022 Rheumatology (Oxford) (https://pmc.ncbi.nlm.nih.gov/articles/PMC9960492)
- 36926348 An 2023 Front Immunol (https://pmc.ncbi.nlm.nih.gov/articles/PMC10011480/)
- 37273177 Moriya 2023 J Exp Med (https://pmc.ncbi.nlm.nih.gov/articles/PMC10242411)
- 40134438 Wang 2025 Front Immunol
- 40876844 Tal 2025 Inflamm Bowel Dis
- 41591550 Karaçayır 2026 J Clin Immunol
- 41823919 Hayakawa 2026 J Allergy Clin Immunol
- 42579371 Lucas 2026 JCI Insight
- 42792936 Pan 2026 Genes
- 43108443 Demir 2026 Rheumatology (Oxford)
- 41802804 Nourse 2026 Pediatr Dermatol

Other sources: MedGen 1648375 (https://www.ncbi.nlm.nih.gov/medgen/1648375); PanelApp (https://panelapp.genomicsengland.co.uk/panels/1075/gene/RELA/); Beg 1995 Nature (https://www.nature.com/articles/376167a0).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 20 |
| On topic | 18 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:28600438`: "A heterozygous mutation in RELA… segregated with the disease phenotype and resulted in RelA haploinsufficiency"
  - closest text in source: "A heterozygous mutation in RELA, encoding the NF-κB subunit RelA, segregated with the disease phenotype and resulted in RelA haploinsufficiency"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/376167a0`: "concomitant with a massive degeneration of the liver by programmed cell death"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 54 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0032659` (2 mentions) - the report calls it "MONDO"; MONDO calls it **autoinflammatory disease, familial, Behcet-like-3**
- `UBERON:0002106` (1 mention) - the report calls it "Hematopoietic and lymphoid system: spleen"; UBERON calls it **spleen**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002097` (1 mention) - the report calls it "Skin"; UBERON calls it **skin of body**, and lists "skin" among its other names
- `UBERON:0002116` (1 mention) - the report calls it "Intestine: ileum"; UBERON calls it **ileum**, and lists "intestinum ileum" among its other names
- `UBERON:0001811` (1 mention) - the report calls it "Eye: conjunctiva"; UBERON calls it **conjunctiva**
- `UBERON:0000982` (1 mention) - the report calls it "Joints"; UBERON calls it **skeletal joint**, and lists "joints" among its other names
- `GO:0071159` (1 mention) - the report calls it "NF-κB complex"; GO calls it **NF-kappaB complex**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.