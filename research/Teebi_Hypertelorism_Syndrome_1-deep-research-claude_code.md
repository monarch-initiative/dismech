---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:53:07.719963'
end_time: '2026-12-02T22:57:42.900030'
duration_seconds: 275.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Teebi Hypertelorism Syndrome 1
  mondo_id: MONDO:0800025
  category: Mendelian
  causal_genes: SPECC1L
  omim_id: OMIM:145420
  synonyms: craniofrontonasal dysplasia, Teebi type; Brachycephalofrontonasal dysplasia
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
  web_search_requests: 12
  num_turns: 17
  total_cost_usd: 0.9084853850000001
  session_id: f1b082d3-0420-45f0-b5f4-7930c5223252
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 18
  retrieval_calls: 16
  assistant_text_blocks: 2
citation_count: 20
reference_validation:
  total_references: 17
  verified: 17
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:26111080
  - PMC:PMC4393015
  relevance_assessed: 17
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 70
  verified: 65
  not_found: 0
  obsolete: 2
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 33
  labels_matching: 16
  labels_mismatched: 4
  mislabelled_terms:
  - term_id: HP:0011829
    reported_labels:
    - Median nasal tip groove
    ontology_label: Narrow philtrum
  - term_id: GO:0036271
    reported_labels:
    - check
    ontology_label: response to methylphenidate
  - term_id: UBERON:0007118
    reported_labels:
    - check
    ontology_label: umbilicus
  - term_id: NCIT:C17020
    reported_labels:
    - check
    ontology_label: Protein Tyrosine Kinase
  labels_variant: 13
  obsolete_terms:
  - term_id: GO:0031532
    ontology_label: obsolete actin cytoskeleton reorganization
    replaced_by: GO:0030036
  - term_id: GO:0014066
    ontology_label: obsolete regulation of phosphatidylinositol 3-kinase signaling
    replaced_by: GO:0051896
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Teebi Hypertelorism Syndrome 1
- **MONDO ID:** MONDO:0800025 (if available)
- **Causal gene(s):** SPECC1L
- **OMIM:** OMIM:145420
- **Synonyms:** craniofrontonasal dysplasia, Teebi type; Brachycephalofrontonasal dysplasia
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Teebi Hypertelorism Syndrome 1** covering all of the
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

I'm collecting the primary literature on SPECC1L and Teebi hypertelorism syndrome 1. Next I'll read the 2019 cohort paper and look up the remaining identifiers.

**Teebi Hypertelorism Syndrome 1 (TBHS1; OMIM 145420; MONDO:0800025): Research Report**

**Scope.** This report covers the disease caused by heterozygous variants in **SPECC1L** (sperm antigen with calponin homology and coiled-coil domains 1-like) on chromosome 22q11.23. It does not cover Teebi hypertelorism syndrome 2 (TBHS2; OMIM 619736), which is caused by **CDH11**, or Teebi-Shaltout syndrome (ORPHA:3291, autosomal recessive). Both are named only to tell them apart from TBHS1.

**How this was researched.** Shell access to NCBI E-utilities was blocked in this session. Evidence comes from web searches and one full-text read of the main cohort paper (Bhoj et al. 2019, PMC6594898).
- PMIDs marked "unverified" came from secondary listings and were not confirmed on PubMed in this session.
- Quotes are short abstract or full-text excerpts as returned by the search tools.
- Where a section could not be supported by retrieved sources, it says so.

---

## 1. Disease Information

**Overview.** TBHS1 is a rare autosomal dominant craniofacial malformation syndrome. Its core features are:
- marked ocular hypertelorism;
- a prominent forehead;
- a broad, high nasal bridge with a short nose;
- widow's peak and thick or arched eyebrows;
- umbilical anomalies, with heart, diaphragm, genital and palate defects in some patients.

MedGen describes TBHS1 as "an autosomal dominant disorder characterized by hypertelorism with upslanting palpebral fissures, prominent forehead, broad and depressed nasal bridge with short nose, thick eyebrows, and widow's peak" ([MedGen 208673](https://ncbi.nlm.nih.gov/medgen/208673)).

The molecular cause was unknown for decades. Bhoj et al. 2015 wrote: "Teebi hypertelorism syndrome is a rare autosomal dominant disorder that has eluded a molecular etiology since first described in 1987." They then reported "two unrelated families with a Teebi hypertelorism-like syndrome and Teebi hypertelorism phenotype who have missense mutations in SPECC1L" (Am J Med Genet A 2015;167A(11):2497–502; PMID 26111080, which comes from a library record and is unverified; [record](https://searchworks.jioinstitute.edu.in/articles/cmedm__26111080)).

**Nosology.** TBHS1 sits on a spectrum with SPECC1L-related autosomal dominant Opitz G/BBB syndrome (OMIM 145410), now called "**SPECC1L syndrome**" (Bhoj et al. 2019, PMID 30472488; [PMC6594898](https://pmc.ncbi.nlm.nih.gov/articles/PMC6594898)). Those authors concluded that patients with pathogenic SPECC1L variants "should not be described as 'dominant (or type 2) Opitz GBBB syndrome'" but rather as "SPECC1L syndrome." They also proposed "SPECC1L-related syndrome – or Teebi syndrome."

**Identifiers**

| Resource | ID |
|---|---|
| OMIM | 145420 (TBHS1); gene SPECC1L *614140. The gene number comes from general knowledge and was not retrieved here. |
| MONDO | MONDO:0800025 (TBHS1). Umbrella term MONDO:0030639; TBHS2 is MONDO:0030674 ([MedGen](https://ncbi.nlm.nih.gov/medgen/208673)) |
| Orphanet | ORPHA:1519, "Hypertelorism, Teebi type" ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/857)) |
| MedGen / GTR | CN306405 ([GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/CN306405)) |
| ICD-10 | Q87.0 (per Orphanet/Phenodis) |
| ICD-11 | LD24.GY (per [KEGG H02853](https://www.kegg.jp/entry/H02853)) |
| Disease Ontology | DOID:0081073 ([DO](https://disease-ontology.org/term/DOID:0081073)) |
| MeSH | No specific descriptor was retrieved. Hypertelorism (D006972) is the nearest parent; that ID comes from general knowledge and was not verified. |

**Synonyms.** Hypertelorism, Teebi type; craniofrontonasal dysplasia, Teebi type; brachycephalofrontonasal dysplasia; Teebi syndrome; SPECC1L syndrome (the spectrum term).

**Data source type.** The data are aggregated at disease level from case reports and families: about 12 families and 31 patients in the 2019 review, plus later single-case reports. There are no EHR-derived cohorts.

---

## 2. Etiology

**Causal factor.** The cause is a germline heterozygous missense variant in SPECC1L, either de novo or inherited in an autosomal dominant pattern.
- The original Teebi 1987 family was "a four-generation Arabian family, 16 affected people, male-to-male transmission." This is cited in Bhoj 2019 (ref. 29: Teebi AS, *Am J Med Genet* 28:581–591). The PMID 3425628 for that paper is unverified.
- Recurrent missense hotspots cluster in **coiled-coil domain 2 (CCD2)**, for example p.Thr397Pro, Gln415, Ala416, Thr417 and Glu420. A second cluster lies in the C-terminal **calponin homology domain (CHD)**, for example p.Tyr1009Ser, p.Gly1083Ser and p.Arg1098Gln.
- "SPECC1L variants…cluster in the second coiled-coil and calponin homology domains" and "severely affect the ability of SPECC1L to associate with microtubules" (Hall et al. 2020, PMID 31943082; [PMC7104672](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104672)).

**Risk factors**
- *Genetic*: A parent with a pathogenic variant gives a 50% recurrence risk. De novo variants are frequent: of 9 families in Bhoj 2019, 5 had variants confirmed as de novo.
- *Environmental*: None identified. A search of CTD and the literature found no environmental risk or protective factors.

**Protective factors and gene–environment interactions.** None reported.
- A possible genetic interaction comes from mouse work: SPECC1L acts **downstream of IRF6**. "SPECC1L expression is drastically reduced in Irf6 mutant palatal shelves" (PMID 31943082). This suggests IRF6-pathway status could modify palate phenotypes. It has not been shown in humans.

---

## 3. Phenotypes

Frequencies below come from Bhoj et al. 2019, Table 2 (31 patients, 12 families, SPECC1L syndrome including Teebi). Denominators vary because not every patient was assessed for every feature. All features are congenital and static, except developmental and learning issues, which show up in childhood. Severity is variable, including within families.

| Phenotype | HPO suggestion | Frequency |
|---|---|---|
| Broad/high nasal bridge | HP:0000431 Wide nasal bridge | 30/30 (100%) |
| Ocular hypertelorism | HP:0000316 | 30/31 (97%) |
| Long philtrum | HP:0000343 | 20/21 (95%) |
| Prominent forehead | HP:0011220 | 19/22 (86%) |
| Anteverted nares | HP:0000463 | 19/23 (83%) |
| Palpebral ptosis | HP:0000508 | 12/17 (71%) |
| CNS anomaly (ventriculomegaly, corpus callosum abnormality) | HP:0002119; HP:0001273 | 6/9 (67%) |
| Short stature | HP:0004322 | 9/14 (64%) |
| Developmental delay or learning disability | HP:0001263 | 11/18 (61%) |
| Micrognathia | HP:0000347 | 12/21 (57%) |
| Umbilical hernia or omphalocele | HP:0001537 / HP:0001539 | 10/21 (48%) |
| Downslanted palpebral fissures | HP:0000494 (note that MedGen lists *upslanting*, HP:0000582) | 8/18 (44%) |
| Widow's peak | HP:0000349 | 8/22 (36%) |
| Preauricular or helical pits or tags | HP:0004467 | 7/20 (35%) |
| Inguinal hernia | HP:0000023 | 5/17 (29%) |
| Posteriorly rotated ears | HP:0000358 | 5/17 (29%) |
| Congenital heart defect (ASD, VSD, aortic root dilatation) | HP:0001627; HP:0002616 | 6/23 (26%) |
| Cleft palate | HP:0000175 | 7/30 (23%) |
| Congenital diaphragmatic hernia | HP:0000776 | 5/22 (23%) |
| Craniosynostosis (metopic, sagittal, ± coronal) | HP:0001363 | 3/16 (19%) |
| Urinary tract malformation | HP:0000079 | 3/16 (19%) |
| Cleft lip | HP:0410030 | 5/31 (16%) |
| Median nasal tip groove | HP:0011829 | 3/19 (16%) |
| Autism spectrum disorder | HP:0000729 | 2/13 (15%) |
| Intellectual disability (age >2 years) | HP:0001249 | 3/23 (13%) |
| Shawl scrotum | HP:0000049 | 1/6 (17%) |
| Bicornuate uterus | HP:0000813 | 9/9 (100% of those assessed) |
| Natal teeth | HP:0000695 | 3 individuals |
| Cryptorchidism | HP:0000028 | 3 individuals |
| Laryngeal or tracheal anomaly | — | 2/29 (7%) |
| Hypospadias / laryngeal cleft / anorectal malformation | — | 0/14, 0/29, 0/31. These absences are discriminating features. |

**Additional reported features**
- Aortic root dilation and craniosynostosis were highlighted in Bhoj 2015 as findings that matter for management.
- One patient had a giant umbilical hernia.
- A Chinese patient with p.(Thr417Pro) had "recurrent infections, febrile seizures and a widely open anterior fontanelle" (*Eur J Med Genet* 2020; [AMiner](https://www.aminer.cn/pub/5e242a8bdf1a9c0c41e5af6d)). No PMID was retrieved.
- A 13-year-old with a de novo p.(Gln415Arg) variant had growth and developmental delay (*Chin J Med Genet* 2023; [BVS](https://search.bvsalud.org/gim/resource/es/wpr-1009247)).

**Quality of life.** No QoL instrument (EQ-5D, SF-36) data exist. The main burdens are inferred to be:
- surgery for clefts, hernias, CDH, heart defects and craniosynostosis;
- appearance-related psychosocial effects;
- learning difficulties in a subset of patients.

---

## 4. Genetic and Molecular Information

**Gene.** SPECC1L (HGNC symbol SPECC1L; aliases CYTSA, "cytokinesis and spindle organization A"; [MedlinePlus](https://medlineplus.gov/genetics/gene/specc1l)). Reference transcript NM_015330. The protein contains:
- two coiled-coil domains, with CCD2 mediating microtubule association;
- a C-terminal calponin homology (actin-binding) domain.

**Reported pathogenic and likely pathogenic variants** (NM_015330.4 unless stated; germline in all cases)

| Variant | Domain | Phenotype context | Source |
|---|---|---|---|
| c.1189A>C p.(Thr397Pro) | CCD2 | Familial; Opitz/SPECC1L syndrome | Kruszka 2015 (PMID 25412741); Bhoj 2019 Family 8 |
| c.1244A>C p.(Gln415Pro) (NM_015330.2) | CCD2 | De novo; isolated oblique facial cleft | Saadi 2011 (PMID 21703590) |
| c.1244A>G p.(Gln415Arg) | CCD2 | De novo; TBHS1 | Chin J Med Genet 2023 |
| c.1246G>A p.(Ala416Thr) | CCD2 | De novo | Bhoj 2019 |
| c.1249A>C p.(Thr417Pro) (NM_015330.3) | CCD2 | De novo; TBHS | EJMG 2020 |
| c.1258G>A p.(Glu420Lys) | CCD2 | Recurrent; de novo and familial | Bhoj 2019 Families 2, 4, 5 |
| c.1382G>A p.(Arg461Gln) | CCD2 region | De novo | Bhoj 2019 |
| c.3026A>C p.(Tyr1009Ser) | CHD | Familial | Bhoj 2019 |
| c.3247G>A p.(Gly1083Ser) | CHD | Large pedigree | Kruszka 2015 |
| c.3293G>A p.(Arg1098Gln) | CHD | Familial and de novo | Bhoj 2019 Families 1 and 9 |

The two Teebi families in Bhoj 2015 carry missense variants; their specific nomenclature was not retrieved in this session. Teebi-labelled variants are listed in [ClinVar Miner](https://clinvarminer.genetics.utah.edu/variants-by-condition/Teebi%20hypertelorism%20syndrome/significance/any).

**Variant class.** All reported variants are missense. A de novo balanced translocation t(1;22)(q21.3;q11.23) that disrupts SPECC1L intron 14 caused haploinsufficiency and oblique facial cleft rather than Teebi syndrome (Saadi 2011; cited in Bhoj 2019).

**Allele frequency.** gnomAD data were not retrieved. These variants are expected to be absent from population databases; that is an inference.

**Functional consequence.** The mechanism is most likely **gain of function or dominant negative**, not simple haploinsufficiency:
- Kruszka 2015 showed that T397P and G1083S mutant proteins stabilize microtubules poorly and form a punctate pattern in U2OS cells, "similar to the Q415P mutant protein" ([PMC4393015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4393015)). That abstract states: "SPECC1L mutations account for a subset of the autosomal dominant cases."
- In mice, in-frame deletion of CCD2 gave cleft palate or exencephaly, while the null allele alone produced no fusion defects. The authors concluded that human CCD2 variants act as gain of function (Goering et al., *Hum Mol Genet* 2021, DOI 10.1093/hmg/ddab211; PMID 34302166; [PMC8682745](https://pmc.ncbi.nlm.nih.gov/articles/PMC8682745)).

**Modifier genes.** IRF6 lies upstream of SPECC1L in mouse palate development (PMID 31943082). No modifier genes have been identified in humans.

**Epigenetics.** No data.

**Chromosomal abnormalities.** As noted above, a 1q21.3;22q11.23 translocation (Dasouki 1988; Saadi 2011) causes oblique facial cleft. SPECC1L lies in 22q11.23, distal to the common 22q11.2 deletion region; this location is general knowledge and was not verified here.

---

## 5. Environmental Information

No environmental, lifestyle or infectious factors have been reported. This section does not apply to this monogenic developmental disorder.

---

## 6. Mechanism and Pathophysiology

**Causal chain**

1. A germline heterozygous **missense variant in SPECC1L CCD2 or CHD** (demonstrated in humans).
2. **leads to** a mutant SPECC1L protein that associates poorly with microtubules and stabilizes them poorly. It forms puncta or abnormal perinuclear accumulations instead of decorating acetylated microtubules.
   - Demonstrated in vitro: Saadi 2011 (PMID 21703590); Kruszka 2015 (PMID 25412741).
   - Demonstrated in mouse ΔCCD2 cells: PMID 34302166.
3. **which results in** disrupted crosstalk between microtubules and the actin cytoskeleton. Mouse ΔCCD2 cells show "abnormally increased actin and non-muscle myosin II bundles dislocated to the cell periphery" (PMID 34302166).
   - *Branch A (dosage-loss arm, mouse):* SPECC1L deficiency → **reduced PI3K–AKT signaling** → more stable adherens junctions (E-cadherin/β-catenin) → **reduced cranial neural crest cell (CNCC) delamination** and neural tube defects. Wilson et al. 2016, *Sci Rep* (PMID 26787558): "SPECC1L deficiency results in increased adherens junction stability and reduced cranial neural crest cell delamination." The adherens junction changes were rescued by PI3K–AKT activation.
   - *Branch B (palatal mesenchyme, mouse):* SPECC1L-deficient embryonic palatal mesenchyme cells show defects in migration speed and directionality and impaired collective "stream" migration. These were rescued by the PI3K activator 740Y-P (Goering et al. 2021, *Sci Rep*; [PMC7809270](https://pmc.ncbi.nlm.nih.gov/articles/PMC7809270)).
4. **leads to** abnormal movement and remodeling of embryonic tissues:
   - delayed palatal shelf elevation, with transient oral epithelial adhesions (Hall 2020, PMID 31943082);
   - in mice, abnormal fusion events (cleft palate or exencephaly, never both in the same embryo; PMID 34302166).
5. **results in** the human craniofacial phenotype: hypertelorism, a broad nasal root, clefting and frontal prominence.
   - The link from step 4 to the specific human facial phenotype is *inferred*. The proposed path is altered CNCC-derived frontonasal mesenchyme behavior. Facial fusion failure (oblique cleft) is the extreme end of this spectrum.
6. *Parallel branch (inferred):* the same cytoskeletal or migration defect in other mesoderm-derived fusion events and body-wall closure plausibly produces umbilical hernia or omphalocele, diaphragmatic hernia, heart septal defects and Müllerian fusion defects (bicornuate uterus). This has not been tested mechanistically.

**Supporting model data.** In zebrafish, Specc1l knockdown gave a "faceless" phenotype. In Drosophila, knockdown phenocopied integrin-pathway mutants with defects in migration and adhesion. SPECC1L colocalizes with tubulin and actin, and its deficiency disrupts actin reorganization (Saadi 2011; [PMC3135813](https://pmc.ncbi.nlm.nih.gov/articles/PMC3135813)).

**Not reported:** metabolic changes, immune involvement, tissue-damage mechanisms, epigenetics, omics, single-cell or spatial studies, or CRISPR screens.

**Suggested GO terms.** These are suggestions; the term IDs were not verified.
- Biological process: microtubule cytoskeleton organization (GO:0000226); actin cytoskeleton reorganization (GO:0031532); neural crest cell delamination (GO:0036271 – check); cell migration (GO:0016477); palate development (GO:0060021); regulation of phosphatidylinositol 3-kinase signaling (GO:0014066); adherens junction organization (GO:0034332); neural tube closure (GO:0001843).
- Cellular component: microtubule (GO:0005874); actin cytoskeleton (GO:0015629); adherens junction (GO:0005912).

**Suggested CL terms.** Cranial neural crest cell (CL:0008020); neural crest cell (CL:0000333); mesenchymal cell (CL:0008019); epithelial cell (CL:0000066).

---

## 7. Anatomical Structures Affected

- **Primary.** Craniofacial: frontonasal process and face (UBERON:0001456 face; UBERON:0000970 eye/orbit region), nose (UBERON:0000004), palate (UBERON:0001716 secondary palate), lip, cranial sutures (UBERON:0003685).
- **Secondary or variable.**
  - Anterior abdominal wall and umbilicus (UBERON:0001052-region; umbilicus UBERON:0007118 – check)
  - Diaphragm (UBERON:0001103)
  - Heart and aortic root (UBERON:0000948; UBERON:0001496 ascending aorta)
  - Uterus (UBERON:0000995)
  - Urinary tract
  - Brain (corpus callosum UBERON:0002336; lateral ventricles)
  - External ear
- **Tissue and cell level.** Neural crest-derived mesenchyme; palatal mesenchyme and oral epithelium (mouse data).
- **Subcellular.** Microtubules, actin cytoskeleton, adherens junctions.
- **Laterality.** Bilateral and symmetric for hypertelorism. Clefts and diaphragmatic hernias may be unilateral; one case had a left-sided diaphragmatic hernia.

---

## 8. Temporal Development

- **Onset.** Congenital. Anomalies form during embryogenesis, in the window of neural crest migration and palatogenesis (in humans, roughly weeks 4–12; general knowledge). Severe anomalies such as omphalocele or CDH may be found on prenatal ultrasound; Family 4 included affected fetuses.
- **Course.** Structural features are static. Developmental and learning issues appear in childhood.
- **Possible progressive concern.** Aortic root dilation was flagged by Bhoj 2015 as needing follow-up. Its progression rate has not been characterized.
- **Natural history.** No natural history study or disease staging exists.

---

## 9. Inheritance and Population

- **Prevalence.** Below 1 in 1,000,000. Orphanet counts about 20 reported cases for the classic Teebi entity ([Phenodis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/857)). Incidence is unknown.
- **Inheritance.** Autosomal dominant, with male-to-male transmission in the original Teebi pedigree.
- **Penetrance.** Appears high. No non-penetrant carriers were explicitly reported, but formal estimates are lacking.
- **Expressivity.** Markedly variable within families. In Bhoj 2019 Family 1, the proband had severe intellectual disability with no speech, while the carrier mother and uncle had normal development.
- **Anticipation.** Not reported.
- **Mosaicism.** Not reported.
- **Founder effects.** None known. The original family was Arab (Kuwait/Arabian Peninsula). Reported cases are of European, North American and Chinese origin, and Glu420Lys is recurrent across families.
- **Consanguinity.** Not relevant (dominant inheritance).
- **Sex ratio.** 14 male to 17 female in Bhoj 2019.

---

## 10. Diagnostics

**Clinical diagnosis** rests on the dysmorphology: hypertelorism plus a broad nasal root, frontal prominence, widow's peak and umbilical anomalies. There are no formal consensus criteria and no biochemical biomarkers.

**Imaging and evaluations** (inferred from the reported anomalies):
- echocardiogram, including aortic root measurement;
- cranial CT or 3D CT for craniosynostosis;
- brain MRI (ventriculomegaly, corpus callosum anomalies);
- renal ultrasound;
- pelvic ultrasound in females for uterine anomalies;
- prenatal ultrasound for omphalocele or CDH.

**Genetic testing**
- Exome sequencing (trio preferred) or a craniofacial or multiple-congenital-anomaly panel that includes SPECC1L. Several cases were solved by exome sequencing: Kruszka 2015 and the 2020 and 2023 Chinese cases.
- Single-gene SPECC1L sequencing is appropriate for familial cascade testing ([GTR CN306405](https://https.ncbi.nlm.nih.gov/gtr/conditions/CN306405)).
- Chromosomal microarray or karyotype only for rearrangements; the translocation pathway is linked to oblique clefting rather than TBHS1.
- Mitochondrial DNA, repeat-expansion and omics testing are not applicable.

**Differential diagnosis**

| Condition | Gene | Distinguishing features |
|---|---|---|
| X-linked Opitz G/BBB | MID1 | Hypospadias in 95/120 MID1 males vs 0/14 in SPECC1L syndrome; laryngeal defects 56/120 vs 2/29; anorectal malformations 22/120 vs 0/31 (all p<0.001; Bhoj 2019) |
| Baraitser-Winter syndrome | ACTB, ACTG1 | ID universal (42/42 vs 3/23 with ID); neuronal migration defects; omphalocele and ear pits absent |
| Teebi hypertelorism syndrome 2 | CDH11 | Distinct phenotype per Li et al. 2021, "Pathogenic variants in CDH11 impair cell adhesion and cause Teebi hypertelorism syndrome," *Hum Genet* (PMID 33811546; 19 subjects from 9 families) |
| Craniofrontonasal syndrome | EFNB1 | X-linked; more severe in females; split nasal tip, coronal synostosis, longitudinal nail grooves (general knowledge) |
| Oblique facial cleft | SPECC1L (CCD2 de novo) | Allelic disorder |
| Frontonasal dysplasias | ALX1/3/4 | Midline facial clefting (general knowledge) |

**Screening.** No newborn or population screening exists. Cascade testing of relatives and prenatal or preimplantation testing are possible once the familial variant is known.

---

## 11. Outcome and Prognosis

- **Survival.** No survival or mortality data exist. Life expectancy appears normal in most patients; the original pedigree spanned four generations. Early mortality risk comes from CDH, large omphalocele or severe heart defects. One fetus with Glu420Lys was reported in Family 4, but its outcome details were not retrieved.
- **Morbidity.** Reported morbidities include:
  - surgical burden;
  - feeding difficulties (2/14);
  - hearing loss (1/10);
  - learning disability or developmental delay (11/18), with ID in 13%;
  - autism (2/13);
  - pulmonary hypertension in one adult (Family 8).
- **Prognostic factors.** Presence of CDH, major heart defect, craniosynostosis or CNS anomaly. No biomarkers exist and no QoL studies have been done.

---

## 12. Treatment

There is no disease-specific pharmacotherapy, gene therapy, or registered clinical trial; no NCT identifiers were found. Management is symptomatic and multidisciplinary. This is inferred from the phenotype: Bhoj 2019 gave no explicit management guideline, and Bhoj 2015 emphasized surveillance for aortic root dilation and craniosynostosis.

| Intervention | Indication | Suggested NCIT concept |
|---|---|---|
| Cleft lip/palate repair | Clefts | Cleft palate repair / Surgical procedure (NCIT:C15329) |
| Cranial vault remodeling | Craniosynostosis | Craniofacial surgery |
| Orbital or hypertelorism correction (box osteotomy, facial bipartition) | Severe hypertelorism | Plastic surgery procedure |
| Omphalocele, umbilical or inguinal hernia repair | Abdominal wall defects | Herniorrhaphy |
| CDH repair with neonatal intensive care | CDH | Diaphragmatic hernia repair |
| Cardiac surgery; echocardiographic surveillance of the aortic root | CHD, aortic dilation | Echocardiography (NCIT:C16525 – check) |
| Orchiopexy | Cryptorchidism | Orchiopexy |
| Speech, occupational, educational and developmental therapy; audiology | Delay, hearing | Speech therapy; physical therapy |
| Genetic counseling | All | Genetic counseling (NCIT:C17020 – check) |

**Experimental.** In mouse cells, the PI3K activator 740Y-P rescued SPECC1L-deficiency migration and adherens-junction defects (PMIDs 26787558; PMC7809270). This is preclinical only and not a treatment.

**Pharmacogenomics.** Not applicable.

---

## 13. Prevention

- **Primary.** No prevention is possible.
- **Genetic counseling.** Each child of an affected individual has a 50% recurrence risk. When both parents test negative after a de novo variant, recurrence risk is low but not zero, because germline mosaicism cannot be excluded; this is a general principle, as no mosaicism has been reported. Prenatal diagnosis and PGT-M are available for a known familial variant.
- **Secondary.** Early identification through prenatal ultrasound and postnatal dysmorphology review, with genetic confirmation.
- **Tertiary.** Surveillance for aortic root dilation, monitoring of cranial sutures, developmental screening and hearing testing. Bhoj 2019 stressed that SPECC1L- and MID1-related disorders need different counseling "as the medical or surgical complications are not superimposable."
- **Vaccination, public health and environmental measures.** Not applicable.

---

## 14. Other Species and Natural Disease

- No naturally occurring animal disease is reported. A search of OMIA found nothing.
- Orthologs exist in mouse (*Specc1l*, *Mus musculus*, NCBI Taxon 10090) and zebrafish (*specc1l*, *Danio rerio*, Taxon 7955). Drosophila uses a functional homolog in knockdown studies. Ortholog NCBI Gene IDs were not retrieved.
- The cytoskeletal and migration function appears conserved across fly, fish and mouse (Saadi 2011).
- No zoonotic relevance.

---

## 15. Model Organisms

| Model | Genetics | Phenotype and recapitulation | Reference |
|---|---|---|---|
| Mouse *Specc1l* gene-trap / hypomorph (cGT) | LOF | Homozygous embryonic lethal; impaired neural tube closure and CNCC delamination; reduced PI3K–AKT; increased adherens junction stability | Wilson 2016, PMID 26787558 ([PMC4726231](https://pmc.ncbi.nlm.nih.gov/articles/PMC4726231)) |
| Mouse *Specc1l*^cGT/ΔC510 compound heterozygote | Hypomorph | Delayed palatal shelf elevation, transient oral epithelial adhesions, incompletely penetrant cleft palate; SPECC1L downstream of IRF6 | Hall 2020, PMID 31943082 |
| Mouse *Specc1l* ΔCCD2 in-frame deletion | Models human CCD2 missense (GOF) | About 50% exencephaly or about 50% cleft palate, mutually exclusive; perinuclear protein accumulation; peripheral actin and myosin II bundles. Null allele alone: no fusion defects | Goering 2021, *HMG*, PMID 34302166; MGI allele [MGI:7286337](https://www.informatics.jax.org/allele/MGI:7286337) |
| Primary mouse embryonic palatal mesenchyme (MEPM) cells | Mutant | Speed, directionality and collective stream migration defects; rescued by PI3K activator 740Y-P | Goering 2021, *Sci Rep* ([PMC7809270](https://pmc.ncbi.nlm.nih.gov/articles/PMC7809270)) |
| Zebrafish morphant | Knockdown | "Faceless," with craniofacial cartilage loss | Saadi 2011, PMID 21703590 |
| Drosophila knockdown | RNAi | Phenocopies integrin-pathway mutants, with migration and adhesion defects | Saadi 2011 |
| U2OS and other cell lines with mutant GFP-SPECC1L | Overexpression | Loss of microtubule stabilization; punctate localization | Saadi 2011; Kruszka 2015 |

**Limitations**
- No mouse model carrying a human Teebi missense variant, such as Glu420Lys, has been reported in the retrieved literature.
- Mouse models emphasize palate and neural tube defects rather than hypertelorism itself.
- Umbilical, diaphragm and uterine phenotypes are not modeled.

**Resources.** MGI, ZFIN (pub ZDB-PUB-110629-38).

---

## Key References

1. Teebi AS 1987, *Am J Med Genet* 28:581–591. Original description; PMID 3425628 unverified.
2. Saadi I et al. 2011, "Deficiency of the cytoskeletal protein SPECC1L leads to oblique facial clefting," *Am J Hum Genet* 89:44–55. PMID 21703590. https://pmc.ncbi.nlm.nih.gov/articles/PMC3135813
3. Kruszka P et al. 2015, *J Med Genet* 52:104–110. PMID 25412741. https://pmc.ncbi.nlm.nih.gov/articles/PMC4393015
4. Bhoj EJ et al. 2015, "Expanding the SPECC1L mutation phenotypic spectrum to include Teebi hypertelorism syndrome," *Am J Med Genet A* 167A:2497–502. PMID 26111080 (unverified).
5. Wilson NR et al. 2016, *Sci Rep*. PMID 26787558. https://pubmed.ncbi.nlm.nih.gov/26787558/
6. Bhoj EJ et al. 2019, *Eur J Med Genet* 62:103588. PMID 30472488. https://pmc.ncbi.nlm.nih.gov/articles/PMC6594898
7. Hall EG et al. 2020, "SPECC1L regulates palate development downstream of IRF6," *Hum Mol Genet*. PMID 31943082. https://pmc.ncbi.nlm.nih.gov/articles/PMC7104672
8. Goering JP et al. 2021, *Sci Rep* (MEPM, PI3K–AKT). https://pmc.ncbi.nlm.nih.gov/articles/PMC7809270
9. Goering JP et al. 2021, *Hum Mol Genet*, ΔCCD2 gain of function. PMID 34302166. https://pmc.ncbi.nlm.nih.gov/articles/PMC8682745
10. Li et al. 2021, CDH11 and TBHS2, *Hum Genet*. PMID 33811546. https://pubmed.ncbi.nlm.nih.gov/33811546/
11. Novel SPECC1L p.(Thr417Pro) in a Chinese TBHS patient, *Eur J Med Genet* 2020. https://www.aminer.cn/pub/5e242a8bdf1a9c0c41e5af6d
12. SPECC1L p.(Gln415Arg) TBHS1 case, *Chin J Med Genet* 2023. https://search.bvsalud.org/gim/resource/es/wpr-1009247
13. MedGen/GTR, Orphanet/Phenodis, KEGG, DO and MedlinePlus records as linked above.

**Gaps:** gnomAD frequencies, ClinVar classifications for individual variants, ortholog NCBI Gene IDs, any QoL or natural-history data, and verbatim full abstracts. None of these could be retrieved in this session.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 17 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 17 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26111080` *(abstract only)*: "two unrelated families with a Teebi hypertelorism-like syndrome and Teebi hypertelorism phenotype who have missense mutations in SPECC1L"
  - closest text in source: "Here we report on two unrelated families with a Teebi hypertelorism-like syndrome and Teebi hypertelorism phenotype who have missense mutations in Sperm Antigen With Calponin Homology And Coiled-Coil Domains (SPECC1L), previously associated with oblique facial clefting and Opitz G/BBB syndrome"
- `PMC:PMC4393015`: "similar to the Q415P mutant protein"
  - closest text in source: "The altered expression pattern of both Thr397Pro-GFP and Gly1083Ser-GFP mutant proteins is similar to that of the previously described Gln415Pro mutation (figure 3J–L)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 70 |
| Resolved | 65 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 3 |
| Terms whose name was checked | 33 |
| Terms named correctly | 16 |
| Terms named as a **different** term | 4 |
| Terms whose name is worth a second look | 13 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0011829` (1 mention) - the report calls it "Median nasal tip groove"; HP calls it **Narrow philtrum**
- `GO:0036271` (1 mention) - the report calls it "check"; GO calls it **response to methylphenidate**
- `UBERON:0007118` (1 mention) - the report calls it "check"; UBERON calls it **umbilicus**
- `NCIT:C17020` (1 mention) - the report calls it "check"; NCIT calls it **Protein Tyrosine Kinase**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0031532` (obsolete actin cytoskeleton reorganization) (1 mention) - replaced by `GO:0030036`
- `GO:0014066` (obsolete regulation of phosphatidylinositol 3-kinase signaling) (1 mention) - replaced by `GO:0051896`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000316` (1 mention) - the report calls it "Ocular hypertelorism"; HP calls it **Hypertelorism**, and lists "Ocular hypertelorism" among its other names
- `HP:0000508` (1 mention) - the report calls it "Palpebral ptosis"; HP calls it **Ptosis**, and lists "Palpebral ptosis" among its other names
- `HP:0001263` (1 mention) - the report calls it "Developmental delay or learning disability"; HP calls it **Global developmental delay**, and lists "Developmental delay in early childhood" among its other names
- `HP:0004467` (1 mention) - the report calls it "Preauricular or helical pits or tags"; HP calls it **Preauricular pit**, and lists "Preauricular earpits" among its other names
- `HP:0001363` (1 mention) - the report calls it "Craniosynostosis (metopic, sagittal, ± coronal)"; HP calls it **Craniosynostosis**
- `HP:0000079` (1 mention) - the report calls it "Urinary tract malformation"; HP calls it **Abnormality of the urinary system**, and lists "Urinary tract abnormalities" among its other names
- `HP:0000729` (1 mention) - the report calls it "Autism spectrum disorder"; HP calls it **Autistic behavior**, and lists "Autism spectrum disorder" among its other names
- `HP:0001249` (1 mention) - the report calls it "Intellectual disability (age >2 years)"; HP calls it **Intellectual disability**
- `HP:0000695` (1 mention) - the report calls it "Natal teeth"; HP calls it **Natal tooth**, and lists "Natal teeth" among its other names
- `GO:0000226` (1 mention) - the report calls it "Biological process: microtubule cytoskeleton organization"; GO calls it **microtubule cytoskeleton organization**
- `GO:0005874` (1 mention) - the report calls it "Cellular component: microtubule"; GO calls it **microtubule**
- `NCIT:C15329` (1 mention) - the report calls it "Cleft palate repair / Surgical procedure"; NCIT calls it **Surgical Procedure**
- `NCIT:C16525` (1 mention) - the report calls it "check"; NCIT calls it **Echocardiography Test**, and lists "EC" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.