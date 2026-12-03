---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T20:18:41.634949'
end_time: '2026-11-30T20:24:56.867316'
duration_seconds: 375.23
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neuronal Ceroid Lipofuscinosis 15
  mondo_id: MONDO:0030947
  category: Mendelian
  causal_genes: CLCN6
  omim_id: OMIM:619173
  synonyms: CLCN6-related childhood-onset progressive neurodegeneration-peripheral
    neuropathy syndrome; CLCN6-related neuronal ceroid lipofuscinosis; CLN15; CONRIBA;
    ceroid lipofuscinosis, neuronal, 15; neurodegeneration, childhood-onset, with
    hypotonia, respiratory insufficiency, and brain imaging abnormalities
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
  web_search_requests: 11
  num_turns: 20
  total_cost_usd: 1.3341655599999998
  session_id: ab56aad6-ab9e-486c-bf3c-7b6ed347d70c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 40
  retrieval_calls: 38
  assistant_text_blocks: 3
citation_count: 18
reference_validation:
  total_references: 22
  verified: 16
  not_found: 0
  unverifiable: 6
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  quotes_not_checkable: 1
  relevance_assessed: 16
  on_topic: 8
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 60
  not_found: 0
  obsolete: 0
  unverifiable: 3
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 4
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0030947
    reported_labels:
    - MONDO
    ontology_label: neuronal ceroid lipofuscinosis 15
  - term_id: HP:0012855
    reported_labels:
    - CNS diffusion restriction
    ontology_label: Scrotal hyperpigmentation
  - term_id: CL:0000101
    reported_labels:
    - approximate
    ontology_label: sensory neuron
  - term_id: UBERON:0002240
    reported_labels:
    - swelling in the T520A patient
    ontology_label: spinal cord
  - term_id: UBERON:0001004
    reported_labels:
    - central hypoventilation, inferred
    ontology_label: respiratory system
  - term_id: UBERON:0001255
    reported_labels:
    - neurogenic
    ontology_label: urinary bladder
  labels_variant: 4
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neuronal Ceroid Lipofuscinosis 15
- **MONDO ID:** MONDO:0030947 (if available)
- **Causal gene(s):** CLCN6
- **OMIM:** OMIM:619173
- **Synonyms:** CLCN6-related childhood-onset progressive neurodegeneration-peripheral neuropathy syndrome; CLCN6-related neuronal ceroid lipofuscinosis; CLN15; CONRIBA; ceroid lipofuscinosis, neuronal, 15; neurodegeneration, childhood-onset, with hypotonia, respiratory insufficiency, and brain imaging abnormalities
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neuronal Ceroid Lipofuscinosis 15** covering all of the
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

Still gathering sources: I'm now pulling PubMed IDs and abstract quotes for the main CLCN6 papers.

Several full-text pages are blocked by the proxy, so I'm filling the gaps with targeted searches before writing the report.

# Neuronal Ceroid Lipofuscinosis 15 (CLN15; CLCN6-related; MONDO:0030947; OMIM:619173): Research Report

**Scope and limits.** This report covers the disease tied to **MONDO:0030947 / OMIM:619173**. It is caused by heterozygous, mostly de novo, gain-of-function variants in **CLCN6**, the gene for the ClC-6 Cl⁻/H⁺ exchanger of late endosomes (chromosome 1p36.22). It is a different disease from CLN6 disease, which is caused by recessive variants in the separate gene *CLN6*.

Abstracts came from PubMed and Europe PMC. The full texts of the main clinical papers could not be retrieved: the PMC, EBI full-text, MedGen, MGI and publisher-PDF requests were refused by the network proxy or returned server errors. So per-patient details such as exact ages, ventilation history and nerve-conduction values are given only where an abstract or indexed snippet supplies them. Fields with no retrieved evidence are marked. The quotes below are short, exact excerpts from abstracts.

---

## 1. Disease Information

**Overview.** CLN15 / CONRIBA is a very rare, early-onset neurodegenerative disorder. Its main features are:
- severe global developmental delay with early regression
- profound generalized hypotonia
- respiratory insufficiency needing intervention
- progressive brain atrophy, sometimes with bilateral diffusion restriction in the brainstem and midbrain on MRI

It was first defined by Polovitskaya et al. (2020). They described "three unrelated children with severe neurodegenerative disease, who carry the same de novo c.1658A>G" (p.Tyr553Cys) CLCN6 variant, with "variable neurodegeneration and diffusion restriction in cerebral peduncles, midbrain, and/or brainstem in MRI scans" (PMID 33217309; Am J Hum Genet 2020;107:1062–1077; doi:10.1016/j.ajhg.2020.11.004).

The NCL label came after He et al. (2024) found a de novo p.E200A variant in a girl with an NCL-like phenotype. The matching knock-in mouse reproduced NCL pathology (PMID 38877824; Ann Neurol 2024;96:608–624; correction PMID 39210683).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM | 619173 (gene entry for *CLCN6*: not retrieved) |
| MONDO | MONDO:0030947 |
| Orphanet | ORPHA:610573 (as listed by MedGen) |
| Disease Ontology | DOID:0061189 ("neuronal ceroid lipofuscinosis 15") |
| MedGen | 1781967 |
| KEGG Disease | H02740 |
| LOVD disease | 07010 |
| ICD-10 / ICD-11 | No specific code found. The nearest parent is ICD-10 E75.4 (neuronal ceroid lipofuscinosis), applied by inference; not verified. |
| MeSH | No specific descriptor. The parent is "Neuronal Ceroid-Lipofuscinoses" (not verified in this session). |

Sources: [MedGen 1781967](https://ncbi.nlm.nih.gov/medgen/1781967) (search snippet), [Disease Ontology](https://disease-ontology.org/term/DOID:0061189/owl), [KEGG H02740](https://www.kegg.jp/entry/H02740), [LOVD](https://databases.lovd.nl/shared/diseases/07010).

**Synonyms:**
- CLN15
- Ceroid lipofuscinosis, neuronal, 15
- CLCN6-related neuronal ceroid lipofuscinosis
- CONRIBA (neurodegeneration, childhood-onset, with hypotonia, respiratory insufficiency, and brain imaging abnormalities)
- CLCN6-related childhood-onset progressive neurodegeneration–peripheral neuropathy syndrome

MedGen's description (from OMIM): CLN15 "is characterized by severe global developmental delay apparent in infancy or early childhood. The disorder is progressive, as manifest by developmental regression consistent with neurodegeneration."

**Source of the data.** All knowledge comes from individual case reports and small case series (about 5–7 published patients), aggregated by OMIM, Orphanet and MedGen. There are no EHR or registry cohorts.

---

## 2. Etiology

**Causal factors.** The cause is genetic: heterozygous, mostly de novo, missense variants in *CLCN6* that alter the transport properties of ClC-6.
- **p.Tyr553Cys**, recurrent in 3 children (PMID 33217309): gain of function. It slows gating, increases current, and shifts activation toward less depolarized voltages (PMID 35262198).
- **p.Glu200Ala**, c.599A>C, de novo, in 2 children (West syndrome, PMID 33590434; NCL phenotype, PMID 38877824). This is the "gating glutamate" residue. The change uncouples Cl⁻ transport from H⁺ countertransport.
- **p.Thr520A**, c.1558A>G, de novo, in 1 girl (PMID 37831762). It sits in the Y553/F317/T520 hotspot and shifts gating to more negative potentials (gain of function).

**Genetic risk factors / susceptibility (weaker or uncertain evidence):**
- Poët et al. (2006) screened 75 NCL patients and "identified ClC-6 amino acid exchanges in two patients but failed to prove a causative role" (PMID 16950870).
- **p.Val580Met**, found in a patient with late-onset lysosomal storage disease, shifts activation to more positive voltages. This is a proposed loss-of-function mechanism (PMID 35262198, in vitro).
- **p.Ser116Pro**, a near-splice variant, segregated in an Apulian family with frontotemporal-dementia-like phenotypes (PMID 33737586). **p.Ser539Gly** was found in an Indian woman with rapidly progressive frontotemporal dementia (PMID 42831372). Both are uncertain and outside the CLN15 phenotype.
- CLCN6 variants in benign partial epilepsy of infancy and febrile seizures showed no detectable functional effect (PMID 25794116).

**Environmental risk factors:** none known.

**Protective factors (genetic or environmental):** none described for CLN15.
- One retrieved index listing (PMID 32898326) reports *CLCN6* loss-of-function variants enriched in long-surviving sickle-cell patients. This is unrelated to CLN15, and only the title-level description was seen.

**Gene–environment interactions:** none described. The *CLCN6–NPPA–MTHFR* locus has blood-pressure and drug-response associations (for example, sulfonylurea response, PMID 37234931, title only). These do not bear on CLN15.

---

## 3. Phenotypes

The frequencies below assume about 3 p.Y553C patients plus 1 T520A patient plus 2 E200A patients. The denominators are small.

| Phenotype | Suggested HPO | Onset / course | Frequency / notes | Evidence |
|---|---|---|---|---|
| Global developmental delay (severe; absent motor development) | HP:0001263; HP:0011344 (severe GDD) | Infancy; progressive | 3/3 Y553C; also the T520A and both E200A patients | PMID 33217309; 37831762; 38877824; 33590434 |
| Developmental regression | HP:0002376 | Early childhood | 3/3 Y553C ("developmental delay with early-onset regression") | PMID 33217309 |
| Generalized hypotonia (severe) | HP:0001290 | Infancy | 3/3 Y553C; T520A | PMID 33217309; 37831762 |
| Respiratory insufficiency / chronic respiratory failure | HP:0002093; HP:0002878 | Childhood; needs intervention | 3/3 Y553C. T520A: hypopnea/apnea episodes from about 16 months, with periods of invasive ventilation (from a model summary of the full text) | PMID 33217309; 37831762 |
| Apnea / hypoventilation episodes | HP:0002104; HP:0002791 | From about 16 months (T520A) | 1 patient | PMID 37831762 |
| Cerebral / cortical atrophy (progressive) | HP:0002059; HP:0002120 | Early onset | Y553C (variable); E200A (progressive brain atrophy) | PMID 33217309; 38877824 |
| Restricted diffusion in brainstem, cerebral peduncles, dorsal midbrain | HP:0012855 (CNS diffusion restriction) | Childhood | Y553C, variable | PMID 33217309 |
| Hypomyelination; spinal cord swelling | HP:0003429 | — | T520A (from a summary of the full text) | PMID 37831762 |
| Peripheral sensory neuropathy | HP:0000763 | Childhood | 2/3 Y553C (AJHG clinical-summary snippet) | PMID 33217309 |
| Neurogenic bladder | HP:0000011 | — | 2/3 Y553C | PMID 33217309 |
| Progressive visual loss; optic nerve elevation that later decreased (optic atrophy) | HP:0000529; HP:0000648 | Childhood, progressive | 1 Y553C patient reached visual acuity 20/470 | PMID 38095064 |
| Retinal dysfunction / visual impairment | HP:0000479; HP:0000505 | — | Both E200A patients | PMID 38877824; 33590434 |
| Seizures: intractable epilepsy; infantile spasms (West syndrome) | HP:0001250; HP:0012469 | Infancy | E200A patients | PMID 38877824; 33590434 |
| Behavioral abnormality / autism | HP:0000708; HP:0000717 | — | E200A patients | PMID 38877824; 33590434 |
| Movement disorder | HP:0100022 | — | 1 E200A patient | PMID 33590434 |
| Microcephaly; facial dysmorphism | HP:0000252; HP:0001999 | — | 1 E200A patient | PMID 33590434 |
| Paroxysmal loss of consciousness with tonic/myoclonic upper-limb movements; encephalopathic EEG without epileptiform discharges | HP:0007185; HP:0001298 | From about 16 months | T520A | PMID 37831762 |
| Inability to walk unsupported | HP:0002540 | — | T520A | PMID 37831762 |

**Variability.** A Genetics in Medicine meeting abstract (eP179) described a p.Y553C carrier without regression, without diffusion restriction and with normal nerve conduction. That child also carried a *PMM2* variant ([GIM eP179](https://www.gimjournal.org/article/S1098-3600(22)00232-5/fulltext); no PMID).

**Quality-of-life impact.** No formal QoL data (EQ-5D, PedsQL) exist. Inferred impact: complete dependence for mobility, feeding and respiration, plus severe intellectual disability and visual loss.

---

## 4. Genetic / Molecular Information

**Gene.** *CLCN6* (chloride voltage-gated channel 6). HGNC:2024, NCBI Gene 1185, chromosome 1p36.22 ([GTR gene 1185](https://ncbi.nlm.nih.gov/gtr/genes/1185)). The HGNC ID is from memory and was not retrieved; please verify. The protein, ClC-6, is a 2Cl⁻/1H⁺ exchanger of the CLC family, expressed "almost exclusively in neurons" with highest levels in dorsal root ganglia, and located in late endosomes (PMID 16950870).

**Pathogenic variants**

| Variant (NM_001286.5) | Type | Origin | Classification | Function |
|---|---|---|---|---|
| c.1658A>G p.(Tyr553Cys) | Missense | De novo, recurrent (3 patients) | Pathogenic, ClinVar [RCV001290031](https://https.ncbi.nlm.nih.gov/clinvar/RCV001290031.3) (Bambino Gesù lab plus OMIM) | Gain of function: slower gating, larger currents at acidic pH, less-depolarized activation |
| c.599A>C p.(Glu200Ala) | Missense, gating glutamate | De novo (2 patients) | Reported as pathogenic in the literature | Cl⁻/H⁺ uncoupling; dominant effect on lysosomes and autophagy |
| c.1558A>G p.(Thr520Ala) | Missense | De novo | Pathogenic per the authors' ACMG assessment (from a summary of the full text) | Gain of function: negative shift in gating |

- **Allele frequency:** the full text was not retrieved. The de novo status implies absence from gnomAD, but this was not confirmed in this session.
- **Germline vs somatic:** all germline, mostly de novo. No mosaicism has been reported.
- **Modifier genes:** none established. In the eP179 case, a *PMM2* variant was proposed as a possible modifier. PMID 37363915 (title only) studied *Clcn7* as a modifier in *Fig4/Vac14* mutants using *CLCN6* knockout cells; it is not about CLN15.
- **Epigenetics:** nothing disease-specific. One title-only listing (PMID 37754271) describes a smoking-associated CpG that affects CLCN6 expression; it is not about CLN15.
- **Chromosomal abnormalities:** none reported. Large 1p36 deletions that include *CLCN6* would cause haploinsufficiency, which is not the disease mechanism.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This is a monogenic, de novo disorder.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. A heterozygous de novo *CLCN6* missense variant (Y553C, T520A or E200A) **leads to** a ClC-6 protein with altered transport. Y553C and T520A shift voltage-dependent activation to less depolarized potentials and increase current (gain of function; PMID 33217309, 35262198, 37831762). E200A uncouples Cl⁻ from H⁺ (PMID 33590434, 38877824).
   - **Branch A (gain-of-function exchangers: Y553C, T520A):** increased H⁺-driven Cl⁻ entry into late endosomes and lysosomes **results in** osmotic swelling and giant, poorly acidified LAMP1-positive vacuoles. Vacuole formation needs Cl⁻/H⁺ exchange and is abolished by bafilomycin (PMID 33217309; in vitro).
   - **Branch B (uncoupled E200A):** a dominant effect on the autophagic-lysosomal pathway (PMID 38877824). In the E200A patient study, the variant **impaired** autophagosome–lysosome fusion (PMID 33590434).
2. Both branches converge: Y553C and E200A each "blocked autophagic flux" and activated TFEB/TFE3, which **leads to** accumulation of autophagic vesicles and cholesterol. The transport-dead mutant E267A does not do this (PMID 38877824; cells and mice).
3. E200A suppresses mTORC1–TFEB signaling, which **increases** lysosomal biogenesis. Loss of ClC-6 (*Clcn6*⁻/⁻) does not (PMID 38877824).
4. Lysosomal dysfunction **results in** storage of carbohydrate and lipid material, the NCL-like deposits. E200A brain stores both; *Clcn6*⁻/⁻ brain stores only lipid (PMID 38877824).
5. "Lysosome dysfunction, autophagy defects, and gliosis were early pathogenic events preceding neuron loss," which **leads to** increased apoptosis and neuronal loss (PMID 38877824; mouse).
6. Neuron loss **results in** brain atrophy, developmental regression, seizures and visual loss. In humans, the step linking it to brainstem diffusion restriction and respiratory insufficiency is **inferred** from brainstem involvement on MRI; it has not been shown mechanistically.
7. ClC-6 expression is highest in dorsal root ganglia (PMID 16950870). Its dysfunction there **probably underlies** the sensory neuropathy and neurogenic bladder. This is inferred; knockout mice do show reduced pain sensitivity.

**Gain of function rather than loss of function.** "Mutant Y553C associated with early-onset neurodegeneration exerts gain-of-function" (PMID 35262198). The *Clcn6*⁻/⁻ mouse has only mild disease (PMID 16950870).

**Structure.** Cryo-EM showed that "previously unrecognized ATP binding to cytosolic ClC-6 domains enhanced ion transport activity." It also identified the Y553/F317/T520 network as a hotspot for disease mutations (PMID 37831762).

**Other categories:**
- *Immune / glial:* gliosis is an early event (PMID 38877824). No adaptive-immune involvement is known.
- *Metabolic and lipid:* cholesterol accumulation and lipid storage (PMID 38877824). No omics, single-cell or CRISPR-screen data are available.

**Suggested GO terms:**
- chloride transmembrane transport GO:1902476
- lysosomal lumen acidification GO:0007042
- autophagosome–lysosome fusion GO:0061909 (macroautophagy GO:0016236)
- regulation of TORC1 signaling GO:1903432
- lysosome organization GO:0007040
- neuron apoptotic process GO:0051402
- astrocyte activation GO:0048143

**Suggested CL terms:**
- neuron CL:0000540
- sensory neuron of dorsal root ganglion CL:0000101 (approximate)
- astrocyte CL:0000127
- microglial cell CL:0000129
- retinal cell types (e.g., CL:0000604, rod photoreceptor), inferred

---

## 7. Anatomical Structures Affected

- **Primary:**
  - brain UBERON:0000955, including cerebral cortex UBERON:0000956
  - brainstem UBERON:0002298, midbrain UBERON:0001891, cerebral peduncle UBERON:0002623
  - spinal cord UBERON:0002240 (swelling in the T520A patient)
- **Peripheral nervous system:** dorsal root ganglion UBERON:0000044; peripheral nerve UBERON:0001021.
- **Eye:** optic nerve UBERON:0000941; retina UBERON:0000966.
- **Secondary:**
  - respiratory system UBERON:0001004 (central hypoventilation, inferred)
  - urinary bladder UBERON:0001255 (neurogenic)
- **Subcellular:**
  - late endosome GO:0005770
  - lysosome GO:0005764 and lysosomal membrane GO:0005765
  - autophagosome GO:0005776
  - In mice, storage was found in the proximal axon (axon GO:0030424) (PMID 16950870).
- **Lateralization:** MRI changes are **bilateral** (as noted in commentary on PMID 33217309).

---

## 8. Temporal Development

- **Onset:** infancy to early childhood. In the T520A patient, paroxysmal respiratory episodes started at about 16 months (PMID 37831762, summary).
- **Pattern:** insidious developmental delay, followed by regression.
- **Course:** progressive and neurodegenerative, lifelong. Vision loss and brain atrophy progress (PMID 38095064, 38877824).
- **Stages, remission and critical periods:** no formal staging or remission exists. Mouse data place lysosomal and autophagy defects and gliosis *before* neuron loss (PMID 38877824). This suggests a pre-degenerative therapeutic window (inferred).

---

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant. Variants are usually de novo (MedGen, LOVD).
- **Penetrance:** presumed complete for Y553C (3/3 de novo cases), though expressivity varies (eP179).
- **Anticipation, founder effects, consanguinity:** none.
- **Germline mosaicism:** not reported. It is theoretically possible, which bears on recurrence risk.
- **Prevalence:** fewer than 1 per 1,000,000. About 6–7 patients are reported worldwide: US, Italy and Germany for Y553C; Belgium for T520A, inferred from the author list; China for E200A.
- **Sex ratio:** not determinable. The reported patients include both girls and boys.
- **Carrier frequency:** not applicable (dominant, de novo).

---

## 10. Diagnostics

- **Genetic testing:** exome or genome sequencing in trio design is the main route. Every case was found this way (PMID 38877824; PMID 33217309; the Undiagnosed Diseases Network for PMID 38095064). *CLCN6* is on some NCL and neurodevelopmental panels (GTR gene 1185). CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not informative.
- **Imaging:** brain MRI shows progressive cerebral atrophy, bilateral diffusion restriction in the cerebral peduncles, dorsal midbrain and brainstem, and in one case hypomyelination (PMID 33217309, 37831762).
- **Electrophysiology:**
  - EEG: encephalopathic slowing, or epileptic patterns such as hypsarrhythmia in West syndrome (PMID 33590434).
  - NCS/EMG: sensory neuropathy in 2 of 3 Y553C patients.
  - ERG/VEP: retinal dysfunction (PMID 38877824).
- **Ophthalmology:** optic disc elevation that later regresses toward atrophy; progressive loss of acuity (PMID 38095064).
- **Pathology / biomarkers:** no validated biomarker. NCL-type storage was shown in mice. Human biopsy or electron-microscopy data were not retrieved. Functional testing (whole-cell currents, vacuole assay) helps classify new variants (PMID 33217309, 37831762).
- **Differential diagnosis:**
  - other NCLs (*CLN1–14*; enzyme assays for PPT1 and TPP1)
  - *CLCN7*- and *CLCN3*-related neurodevelopmental disease
  - mitochondrial disease or Leigh-like brainstem lesions
  - spinal muscular atrophy or congenital myopathy (hypotonia plus respiratory failure)
  - PMM2-CDG
- **Screening:** no newborn or carrier screening applies.

---

## 11. Outcome / Prognosis

There are no survival or mortality data. The disorder is described as severe and progressive, with chronic respiratory insufficiency needing intervention and progressive vision loss to 20/470 (PMID 33217309, 38095064). Deaths, life expectancy and QoL instruments were not reported in the retrieved material. There are no prognostic biomarkers. One tentative genotype–phenotype link is that T520A appears milder than Y553C, possibly because of a smaller gating shift (PMID 37831762, summary).

---

## 12. Treatment

- **No disease-modifying therapy, no clinical trials** (no NCT entries found).
- **Supportive care:**
  - respiratory support or mechanical ventilation (NCIT: Mechanical Ventilation C70909)
  - antiseizure medication (NCIT: Anticonvulsant Agent C264)
  - gastrostomy feeding, if needed (inferred)
  - physiotherapy, occupational therapy and vision rehabilitation (NCIT: Physical Therapy C16996)
  - bladder management for neurogenic bladder
- **Rationale for future therapy (preclinical, inferred):**
  - allele-specific silencing (ASO or siRNA) of the gain-of-function allele, which is plausible because *Clcn6* knockout is mild
  - ClC-6 inhibition
  - modulating the mTORC1–TFEB axis (PMID 38877824)
  - In vitro, bafilomycin abolished vacuole formation (PMID 33217309). It is a research tool, not a therapy.
- **Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary prevention:** not applicable (de novo).
- **Genetic counseling:** recurrence risk is low for de novo cases but above population risk because of possible parental germline mosaicism. Prenatal or preimplantation testing can be offered to families with a known variant.
- **Tertiary prevention:**
  - respiratory surveillance to prevent hypoventilation crises
  - seizure control
  - ophthalmologic monitoring
  - urologic monitoring

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** no *CLCN6* disease is reported in animals (OMIA not checked).
- **Orthologs:** mouse *Clcn6* (NCBI Taxon 10090) and rat *Clcn6* (Taxon 10116).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Phenotype | Recapitulation |
|---|---|---|
| *Clcn6*⁻/⁻ knockout mouse (PMID 16950870) | Reduced pain sensitivity, moderate behavioral abnormalities, electron-dense storage material in proximal axons that is positive for lysosomal and NCL markers, normal lysosomal pH | Mild NCL-like disease; does **not** reproduce the severe human phenotype |
| *Clcn6*^E200A/+ knock-in mouse (PMID 38877824) | "developed severe neurodegeneration with typical features of NCLs"; early lysosomal and autophagy defects, gliosis, then neuron loss; carbohydrate and lipid storage | Good model of the gain-of-function dominant mechanism |
| SS-*Clcn6* rat (Dahl salt-sensitive background; [PMC7856014](https://pmc.ncbi.nlm.nih.gov/articles/PMC7856014), [PMC9353118](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9353118/)) | Lower diastolic blood pressure, vascular and Ca²⁺-handling changes, altered *Mthfr* and *Nppa* expression | Cardiovascular model only; not neurological |
| Cell models (HEK/HeLa transfection with Y553C, T520A, E200A; Xenopus oocyte electrophysiology) | Giant LAMP1-positive vacuoles; changes in gating | Mechanistic, in vitro |

No zebrafish, Drosophila or iPSC models were found. Resources to check: MGI ([OMIM:619173 page](https://www.informatics.jax.org/disease/OMIM:619173); not accessible in this session) and IMPC.

---

### Key references (PMIDs)
- 33217309 – Polovitskaya et al. 2020, AJHG (Y553C; defines the disease)
- 38877824 – He et al. 2024, Ann Neurol (E200A; NCL in patients and knock-in mice); correction 39210683
- 37831762 – Zhang et al. 2023, Sci Adv (structure; T520A)
- 33590434 – He et al. 2021, Mol Neurobiol (E200A; West syndrome)
- 35262198 – Zifarelli et al. 2022, J Physiol (voltage dependence; V580M)
- 38095064 – Kimera et al. 2024, Ophthalmic Genet (ocular findings)
- 16950870 – Poët et al. 2006, PNAS (*Clcn6*⁻/⁻ mouse)
- 25794116 – Yamamoto et al. 2015, PLoS One (epilepsy variants; uncertain)
- 33737586 – Sassi et al. 2021, Sci Rep (p.S116P; FTD-like)
- 42831372 – Singh Sethi et al. 2026, Psychiatr Genet (p.S539G; dementia)

Sources: [PMC7820737](https://pmc.ncbi.nlm.nih.gov/articles/PMC7820737) · [PMC10575590](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10575590/) · [MDC edoc 24453](https://edoc.mdc-berlin.de/id/eprint/24453/) · [PubMed 38095064](https://pubmed.ncbi.nlm.nih.gov/38095064/) · [PMC1564226](https://pmc.ncbi.nlm.nih.gov/articles/PMC1564226) · [PMC4368117](https://pmc.ncbi.nlm.nih.gov/articles/PMC4368117) · [ClinVar Miner](https://clinvarminer.genetics.utah.edu/submissions-by-variant/NM_001286.5%28CLCN6%29%3Ac.1658A%3EG%20%28p.Tyr553Cys%29) · [GIM eP179](https://www.gimjournal.org/article/S1098-3600(22)00232-5/fulltext) · [Nature GIM news](https://www.nature.com/articles/s41436-021-01103-2) · [KEGG H02740](https://www.kegg.jp/entry/H02740) · [LOVD 07010](https://databases.lovd.nl/shared/diseases/07010) · [MedGen 1781967](https://ncbi.nlm.nih.gov/medgen/1781967)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 6 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 16 |
| On topic | 8 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/j.ajhg.2020.11.004`: "variable neurodegeneration and diffusion restriction in cerebral peduncles, midbrain, and/or brainstem in MRI scans"
  - Reference resolved but exposes no abstract or full text to search

16 of 22 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 60 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 14 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0030947` (3 mentions) - the report calls it "MONDO"; MONDO calls it **neuronal ceroid lipofuscinosis 15**
- `HP:0012855` (1 mention) - the report calls it "CNS diffusion restriction"; HP calls it **Scrotal hyperpigmentation**
- `CL:0000101` (1 mention) - the report calls it "approximate"; CL calls it **sensory neuron**
- `UBERON:0002240` (1 mention) - the report calls it "swelling in the T520A patient"; UBERON calls it **spinal cord**
- `UBERON:0001004` (1 mention) - the report calls it "central hypoventilation, inferred"; UBERON calls it **respiratory system**
- `UBERON:0001255` (1 mention) - the report calls it "neurogenic"; UBERON calls it **urinary bladder**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001290` (1 mention) - the report calls it "Generalized hypotonia (severe)"; HP calls it **Generalized hypotonia**
- `HP:0003429` (1 mention) - the report calls it "Hypomyelination; spinal cord swelling"; HP calls it **CNS hypomyelination**
- `HP:0000763` (1 mention) - the report calls it "Peripheral sensory neuropathy"; HP calls it **Sensory neuropathy**, and lists "Peripheral sensory neuropathy" among its other names
- `HP:0002540` (1 mention) - the report calls it "Inability to walk unsupported"; HP calls it **Inability to walk**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.