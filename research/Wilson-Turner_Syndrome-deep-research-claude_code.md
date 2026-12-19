---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T22:37:52.172171'
end_time: '2026-12-02T22:42:45.355895'
duration_seconds: 293.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Wilson-Turner Syndrome
  mondo_id: MONDO:0010665
  category: Mendelian
  causal_genes: LAS1L
  omim_id: OMIM:309585
  synonyms: Wilson-Turner syndrome, X-linked recessive; intellectual disability, X-linked,
    syndromic 6; intellectual disability, X-linked, with gynecomastia and obesity;
    MRXS6; WTS; X-linked intellectual disability-gynecomastia-obesity syndrome; mental
    retardation, X-linked, syndromic 6; mental retardation, X-linked, with gynecomastia
    and obesity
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
  web_search_requests: 13
  num_turns: 20
  total_cost_usd: 1.16757773
  session_id: e4410224-b9d3-42e9-9e4d-2bf29e0b2e9b
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 40
  not_found: 0
  obsolete: 1
  unverifiable: 14
  confabulation_rate: 0.0
  labels_checked: 13
  labels_matching: 5
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: HP:0001956
    reported_labels:
    - Most WTS males
    ontology_label: Truncal obesity
  - term_id: HP:0000771
    reported_labels:
    - Common in WTS
    ontology_label: Gynecomastia
  - term_id: HP:0003477
    reported_labels:
    - SMARD-like cases
    ontology_label: Peripheral axonal neuropathy
  - term_id: HP:0002650
    reported_labels:
    - 2026 case
    ontology_label: Scoliosis
  - term_id: GO:0005730
    reported_labels:
    - 'Cellular component: nucleolus'
    - Subcellular:** nucleolus
    ontology_label: nucleolus
  labels_variant: 3
  obsolete_terms:
  - term_id: GO:0097344
    ontology_label: obsolete Rix1 complex
    replaced_by: GO:0120330
  unresolvable_prefixes:
  - ORPHA
  - MGI
  service_unreachable: 10
  obsolescence_unchecked: 11
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Wilson-Turner Syndrome
- **MONDO ID:** MONDO:0010665 (if available)
- **Causal gene(s):** LAS1L
- **OMIM:** OMIM:309585
- **Synonyms:** Wilson-Turner syndrome, X-linked recessive; intellectual disability, X-linked, syndromic 6; intellectual disability, X-linked, with gynecomastia and obesity; MRXS6; WTS; X-linked intellectual disability-gynecomastia-obesity syndrome; mental retardation, X-linked, syndromic 6; mental retardation, X-linked, with gynecomastia and obesity
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Wilson-Turner Syndrome** covering all of the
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

Searching sources so far; next I'm fetching KEGG, the 2022/2026 case reports, and the LAS1L functional papers to get PMIDs and quotes.

# Wilson-Turner Syndrome (MRXS6; LAS1L-related): research report

**How this was scoped.** This report covers the disease identified as **MONDO:0010665 / OMIM #309585**, which is caused by hemizygous variants in **LAS1L** (LAS1-like ribosome biogenesis factor, Xq12; HGNC:25726). I followed those identifiers. Some sources name **HDAC8** as the cause of "Wilson-Turner syndrome" because of a 2012 report on a different Dutch family. That conflict is discussed under Etiology and Genetics.

**Limits of the retrieval.** Direct access to PubMed, OMIM, KEGG and some PMC pages was blocked by bot checks, so a few primary texts were read only partly or through secondary records. Every PMID below came up during this session. Ontology IDs (HPO, GO, CL, UBERON, NCIT) are **suggested mappings that I did not look up in the ontologies here**, so check them before importing.

---

## 1. Disease Information

**Overview.** Wilson-Turner syndrome (WTS) is a very rare X-linked recessive syndrome of intellectual disability. Affected males have mild to moderate intellectual disability, truncal obesity, gynecomastia and hypogonadism, along with speech problems, small hands and feet, tapering fingers, short stature and subtle facial features.
- It was first described by Wilson et al. 1991 (Am J Med Genet 40:406–413; **PMID 1746601**). The title states the gene mapping: *"New X-linked syndrome of mental retardation, gynecomastia, and obesity is linked to DXS255."*
- The causal gene was identified as **LAS1L** by X-exome sequencing of the original family (MRXS6/AU10) and of an unrelated French family (Hu et al., Mol Psychiatry 2016; **PMID 25644381**).

**Identifiers**

| Resource | ID |
|---|---|
| OMIM (phenotype) | #309585 |
| MONDO | MONDO:0010665 (the NIH GARD record links it to ORPHA:3459) ([GARD](https://rarediseases.info.nih.gov/assets/singles/5579.json)) |
| Orphanet | ORPHA:3459 |
| ICD-10 | No specific code found. Orphanet-derived mirrors and GARD leave the field empty. The general code for X-linked ID syndromes (Q87.8/Q89.8 range) would apply, but that is my inference. |
| ICD-11 / MeSH | No disease-specific entry retrieved |
| Disease Ontology | DOID:0060814 ([DO](https://disease-ontology.org/term/DOID:0060814/owl)) |
| KEGG | H02267 |
| LOVD disease | #00771 ([LOVD](https://databases.lovd.nl/shared/diseases/00771)) |
| Broader MONDO grouping | ClinGen curates LAS1L against "X-linked syndromic intellectual disability" (MONDO:0020119) |

**Synonyms.** WTS; MRXS6; intellectual disability, X-linked, syndromic 6; mental retardation, X-linked, with gynecomastia and obesity; X-linked intellectual disability–gynecomastia–obesity syndrome.

**Source of the evidence.** Almost all knowledge comes from case reports and family studies, mainly two multigeneration kindreds plus a handful of single patients. Resources such as OMIM and Orphanet aggregate these reports. There are no EHR or registry cohorts.

---

## 2. Etiology

**Causal factors.** The cause is monogenic: germline hemizygous variants in **LAS1L** in males.
- Hu et al. 2016 (**PMID 25644381**) report from 405 unresolved XLID families: *"In 19 families, we detected likely causative protein truncating and missense variants in 7 novel and validated XLID genes (CLCN4, CNKSR2, FRMPD4, KLHL15, LAS1L, RLIM and USP27X)."*
  - LAS1L missense variants were found in the original Wilson-Turner family MRXS6/AU10 (p.Ala269Gly) and in French family T50 (p.Arg415Trp).

**Conflicting attribution (HDAC8).** Harakalova et al. 2012 (J Med Genet 49:539–543; **PMID 22889856**) described *"a HDAC8 variant in a large pedigree with X-linked intellectual disability, truncal obesity, gynaecomastia, hypogonadism and unusual face."*
- That five-generation Dutch family was not the original Wilson kindred.
- Wikipedia still gives HDAC8 as the only cause, but MONDO, OMIM #309585, DOID and KEGG link the disorder to LAS1L.
- This knowledge-base entry should use LAS1L. The HDAC8 family should be treated as a separate phenocopy.

**Strength of the gene–disease evidence.**
- ClinGen's ID/Autism Gene Curation Expert Panel rated LAS1L for "X-linked syndromic intellectual disability" as **Limited** (approved 21 Sep 2021, re-submitted to GenCC 2024). Its summary reads: *"currently there is limited evidence available for LAS1L and X-linked syndromic intellectual disability"*. No experimental evidence was scored ([GenCC](https://search.thegencc.org/submissions/GENCC_000102-HGNC_25726-MONDO_0020119-HP_0001417-GENCC_100004)).
- GenCC aggregation shows PanelApp Australia rating LAS1L–Wilson-Turner syndrome as **Strong** ([genebe](https://genebe.net/gene/hg38/LAS1L)).

**Risk factors**
- **Genetic:** being male, and having a heterozygous carrier mother. Carrier mothers are typically unaffected or mildly affected. De novo variants also occur (Butterfield 2014, **PMID 24647030**).
- **Environmental:** none known.

**Protective factors.** None known, genetic or environmental. Favourable X-inactivation skewing in carrier females could plausibly protect them, but no study was found.

**Gene–environment interaction.** Not reported. Obesity in this syndrome is likely made worse by diet and inactivity, but that is an inference without data.

---

## 3. Phenotypes

The core phenotype comes from the original family. Hu et al. 2016 (**PMID 25644381**, Table 2 via a summary of the full text) describe the MRXS6/AU10 males as follows:
- mild to moderate intellectual disability and obesity;
- in more than half: speech disability (mutism or stuttering), small or undescended testes, and relatively small feet;
- also listed: gynecomastia, hypogonadism and tapering fingers.

The French family T50 (5 affected males) had intellectual disability with speech impairment, obesity and hypogonadism.

Wilson 1991 (**PMID 1746601**, as summarised secondarily) reports further features: truncal obesity becoming apparent around puberty, short stature, small head circumference, prominent ears, high forehead, drooling, low voice tone and mood swings.

**Allelic, non-WTS phenotypes (LAS1L spectrum)**
- **Congenital lethal motor neuron disease resembling SMARD1** (de novo p.Ser477Asn). From the abstract: *"We describe a novel congenital motor neuron disease with early demise due to respiratory insufficiency"* (Butterfield 2014, **PMID 24647030**). Findings included diaphragm paralysis, tongue fasciculations, and *"chronic distally predominant denervation"* on EMG.
- **Severe infantile axonal neuropathy with respiratory failure** in an 18-month-old boy. The variant was synonymous, c.846G>C (p.Thr282=), inherited from his mother and thought to affect splicing (Stembalska et al., Genes 2022; **PMID 35627110**).
- **Angelman-like neurodevelopmental phenotype** with c.1237G>A (p.Gly413Arg), maternally inherited (Aguilera et al. 2021; **PMID 34653234**, per SFARI and the 2026 review).
- **Growth retardation, mild developmental delay and mild scoliosis without the classic WTS features**, with frameshift c.2082dup (p.Leu697ProfsTer59). The abstract notes the patient lacked *"craniofacial dysmorphism, truncal obesity, hypogonadism"* (Mostafavi et al., Genes 2026;17:708; DOI 10.3390/genes17060708).

| Phenotype | Type | Onset | Severity/course | Frequency | Suggested HPO |
|---|---|---|---|---|---|
| Intellectual disability | Behavioral/cognitive | Childhood | Mild–moderate; static | All classic WTS males | HP:0001249 (HP:0001256 mild; HP:0002342 moderate) |
| Speech delay, mutism, stuttering | Behavioral | Childhood | Variable | More than half of the AU10 family | HP:0000750; HP:0002300 (mutism); HP:0025268? (stuttering, verify) |
| Truncal obesity | Physical sign | Around puberty | Progressive through adolescence | Most WTS males | HP:0001956 |
| Gynecomastia | Physical sign | Puberty | Persistent | Common in WTS | HP:0000771 |
| Hypogonadism, small testes | Physical/endocrine | Puberty | Persistent | More than half of the AU10 family | HP:0000135; HP:0008734 |
| Cryptorchidism | Physical | Congenital | n/a | Some | HP:0000028 |
| Small feet | Physical | Congenital | Static | More than half of the AU10 family | HP:0001773 |
| Tapering fingers | Physical | Congenital | Static | Reported | HP:0001182 |
| Short stature | Growth | Childhood | Static | Reported (also the 2026 case, −2.74 SD) | HP:0004322 |
| Microcephaly, prominent ears, high forehead | Dysmorphic | Congenital | Static | Reported (1991) | HP:0000252; HP:0000411; HP:0000348 |
| Mood swings / emotional lability | Behavioral | Childhood/adolescence | Episodic | Reported (1991) | HP:0000712 |
| Hypotonia, respiratory failure, diaphragm paralysis, tongue fasciculations | Neuromuscular | Neonatal | Severe, lethal | SMARD-like allelic cases only (n=2) | HP:0001252; HP:0002878; HP:0006597; HP:0001308 |
| Axonal motor neuropathy / denervation | Neuromuscular | Infancy | Progressive | SMARD-like cases | HP:0003477 |
| Scoliosis | Skeletal | Childhood | Mild | 2026 case | HP:0002650 |

**Quality of life.** No QoL studies (EQ-5D, SF-36 or similar) were found.
- In classic WTS, lifelong intellectual disability and speech impairment limit independence.
- Obesity and hypogonadism add metabolic and psychosocial burden. This is an inference.
- The neuromuscular allelic forms were fatal or led to ventilator dependence in infancy.

---

## 4. Genetic/Molecular Information

**Gene.** LAS1L, Xq12; HGNC:25726; reference transcript NM_031206 (versions .4 and .7 appear in ClinVar and the papers); protein UniProt Q9Y4W2.
- LAS1L is a nucleolar HEPN-family endoribonuclease and part of the mammalian Rix1/rixosome complex (see Section 6).

**Reported variants** (all germline, hemizygous)

| Variant (NM_031206) | Type | Phenotype | Origin | Source |
|---|---|---|---|---|
| p.Ala269Gly | Missense | Classic WTS (original AU10 family) | Familial, X-linked | PMID 25644381 |
| p.Arg415Trp | Missense | WTS (French family T50) | Familial | PMID 25644381 |
| c.1430G>A p.Ser477Asn | Missense | Lethal congenital MND / SMARD-like | De novo; absent from 6,501 ESP alleles | PMID 24647030 |
| c.846G>C p.Thr282= | Synonymous, predicted to disrupt splicing | Severe infantile axonal neuropathy with respiratory failure | Maternal | PMID 35627110 |
| c.1237G>A p.Gly413Arg | Missense | Angelman-like neurodevelopmental disorder | Maternal | PMID 34653234 (LOVD: "not classified") |
| c.2082dup p.Leu697ProfsTer59 | Frameshift, distal exon (exon 14 / final exon) | Growth retardation and developmental delay | Maternal | Mostafavi 2026; ClinVar VCV004759342; ACMG Likely Pathogenic (PVS1_Moderate, PS3_Supporting, PM2_Supporting) |

**Classification and frequency.**
- Classic WTS missense variants have no ACMG classification in the sources retrieved here.
- ClinVar holds several VUS submissions for LAS1L, for example p.Val428Met under Wilson-Turner syndrome ([RCV001350405](https://www.ncbi.nlm.nih.gov/clinvar/RCV001350405)).
- The frameshift was absent from gnomAD v4.1, 1000 Genomes, ExAC and dbSNP. Population frequencies for the other variants were not retrieved.

**Functional consequence.**
- The proposed mechanism is loss of function, probably partial (hypomorphic): complete loss of an essential ribosome biogenesis factor is unlikely to be compatible with life.
- In the 2026 study, the frameshift reduced protein expression in HEK-293T cells. The authors describe this as "preliminary observations."
- Hu et al. note that which functions the WTS missense variants disrupt "remains to be determined."

**Other genetic features.**
- No modifier genes are known.
- No epigenetic data are specific to this disease.
- No recurrent chromosomal abnormality is described. Xq12 deletions or duplications that include LAS1L could in principle be relevant, but DECIPHER was not queried.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious causes, so this section is not applicable. Lifestyle factors such as diet and activity probably affect how severe the obesity becomes, but this has not been studied.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. A **germline hemizygous LAS1L variant** (missense, splice-altering or distal frameshift) in a male **leads to** reduced LAS1L amount or activity. Lower protein was shown for the frameshift (2026, in vitro). For the missense variants this is inferred.
2. Reduced LAS1L **results in** less efficient ITS2 cleavage of pre-rRNA by the LAS1L–NOL9 endonuclease–kinase. LAS1L cuts ITS2 at site 4, leaving a 2′,3′-cyclic phosphate and a 5′-OH; NOL9 then phosphorylates the 5′ end, and NOL9 also targets the complex to the nucleolus (Gordon, Pillon & Stanley, J Mol Biol 2019; [PMC6733650](https://pmc.ncbi.nlm.nih.gov/articles/PMC6733650)). This is shown in vitro and in cells.
3. Impaired ITS2 processing **leads to** build-up of the 32S pre-rRNA and less 28S rRNA and 60S ribosomal subunit. Castle et al. 2010 (Mol Cell Biol 30:4404; **PMID 20647540**): *"Loss of Las1L abrogates the production of the 60S ribosomal subunit by interfering with 28S rRNA processing."* Shown in cell lines.
4. **Branch A (nucleolar stress):** depleting LAS1L **leads to** *"nucleolar disorganization accompanied by a p53-dependent G1 cell cycle arrest"* (PMID 20647540).
   - Depleting LAS1L-associated proteins likewise *"results in a p53-dependent G1 arrest"* (Castle et al., Mol Biol Cell 2012; **PMID 22190735**).
   - In vivo, this probably **results in** less proliferation or more apoptosis in vulnerable developing tissues. In zebrafish las1l morphants there was *"early lethality and increased apoptosis in the brain, spinal cord, and body musculature"* (PMID 24647030). Applying this to humans is an inference.
5. **Branch B (tissue-specific outcomes):**
   - (a) In the **developing brain**, impaired ribosome production and nucleolar stress plausibly **lead to** intellectual disability and speech impairment. This is inferred; it fits the general model of ribosomopathy-related neurodevelopmental disorders.
   - (b) In **motor neurons, peripheral nerve and muscle**, severe loss of function **leads to** motor neuron degeneration, axonal neuropathy, diaphragm paralysis and respiratory failure (the SMARD-like phenotype). This is supported by the zebrafish morphants (*"disrupted architecture of muscle and peripheral nerve"*) and the partial rescue with wild-type but not mutant human RNA. Butterfield et al. note that IGHMBP2-related SMARD1 may share a ribosome-maturation mechanism.
   - (c) In the **hypothalamic–pituitary–gonadal axis and adipose tissue**, the result is hypogonadism, gynecomastia and truncal obesity. **The mechanism is unknown.** Hypothalamic dysfunction resembling Prader-Willi syndrome has been hypothesized but not demonstrated.
6. **Clinical picture:** milder (hypomorphic) alleles produce the classic WTS picture of ID, obesity, gynecomastia and hypogonadism. Severe alleles produce lethal neuromuscular disease. This allelic-severity model is a hypothesis drawn from the reported spectrum.

### Detail by category

**Protein complex.** LAS1L forms a nucleolar complex with PELP1, TEX10, WDR18, NOL9 and SENP3. This complex *"cofractionates with the 60S preribosomal subunit"* (PMID 22190735).
- Nucleolar localization needs active RNA polymerase I and SENP3.
- A cryo-EM study shows LAS1L joining the PELP1–WDR18–TEX10 core through the C-terminal helix of WDR18. In that study LAS1L provides the endoribonuclease activity and NOL9 the RNA 5′-kinase (**PMID 40195365**).
- The yeast orthologue Las1 is a HEPN nuclease activated by the kinase Grc3, which makes it *"efficiently cleave pre-rRNA at the C2 site"*. The 5′-phosphate Grc3 adds is then the signal for Rat1–Rai1 exonucleolytic trimming (Pillon et al., PNAS 2017; [PMC5514736](https://pmc.ncbi.nlm.nih.gov/articles/PMC5514736)).

**Pathways.** Ribosome biogenesis in eukaryotes (KEGG map03008) and the nucleolar stress → MDM2 → p53 → p21 axis (p21 is raised after knockdown, PMID 22190735).

**Suggested GO terms (not verified)**
- Biological process: rRNA processing (GO:0006364); maturation of LSU-rRNA (GO:0000470); maturation of 5.8S rRNA (GO:0000460); ribosomal large subunit biogenesis (GO:0042273); cell population proliferation (GO:0008283); intrinsic apoptotic signaling in response to DNA damage by p53-class mediator (GO:0042771).
- Molecular function: RNA endonuclease activity (GO:0004521).
- Cellular component: nucleolus (GO:0005730); Rix1 complex (GO:0097344); preribosome, large subunit precursor (GO:0030687).

**Suggested CL terms (not verified):** neuron (CL:0000540); motor neuron (CL:0000100); skeletal muscle fiber (CL:0008002); Leydig cell (CL:0000178); adipocyte (CL:0000136).

**Not reported:** metabolic, immune, epigenetic and omics data (transcriptomic, proteomic, metabolomic, single-cell, spatial, CRISPR-screen) specific to the disease. LAS1L, as a ribosome biogenesis factor, is likely essential in DepMap screens, but this was not checked.

---

## 7. Anatomical Structures Affected

- **Primary organs (suggested UBERON, not verified):**
  - brain (UBERON:0000955), the basis of the ID;
  - testis (UBERON:0000473), hypogonadism;
  - breast/mammary tissue (UBERON:0000310), gynecomastia;
  - adipose tissue (UBERON:0001013), truncal obesity;
  - probably hypothalamus (UBERON:0001898), which is hypothesized.
- **Allelic neuromuscular forms:**
  - spinal cord motor neurons (UBERON:0002240);
  - peripheral nerve (UBERON:0001021);
  - skeletal muscle (UBERON:0001134);
  - diaphragm (UBERON:0001103).
- **Skeleton and limbs:** hands, feet and spine (scoliosis).
- **Body systems:** nervous, endocrine/reproductive, integumentary/adipose, musculoskeletal and (in severe forms) respiratory.
- **Subcellular:** nucleolus (GO:0005730), with relocation to the nucleoplasm when SENP3 is depleted (PMID 22190735).
- **Laterality:** findings are bilateral and symmetric (for example, testes of about 1 mL bilaterally in the 2026 case).

---

## 8. Temporal Development

- **Onset:** the disorder is congenital, but intellectual and speech delay become evident in early childhood. Truncal obesity, gynecomastia and hypogonadism appear at or around puberty (Wilson 1991, via secondary summary). Neuromuscular allelic forms present at birth or in infancy (PMID 24647030; PMID 35627110).
- **Course:** classic WTS has a static neurodevelopmental course, with endocrine and metabolic features emerging in adolescence. There are no defined stages and no remissions.
- **Duration:** lifelong.
- **Critical periods:** early childhood for developmental and speech intervention, and puberty for endocrine assessment (inferred).
- **Natural history:** no natural history studies exist.

---

## 9. Inheritance and Population

- **Prevalence:** Orphanet lists **<1/1,000,000** and ">14 cases" ([Phenodis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5196)). There are no incidence data.
- **Inheritance:** X-linked recessive. Males are affected across five generations of the original kindred. Carrier females are usually unaffected (for example, the asymptomatic mother in the 2026 case).
- **Penetrance and expressivity:** penetrance appears complete in hemizygous males of the WTS families. Expressivity is variable across alleles, from lethal neonatal motor neuron disease to classic WTS to a growth-predominant phenotype.
- **Not reported:** genetic anticipation, germline mosaicism, founder effects, consanguinity effects and carrier frequency.
- **Geography and ancestry:**
  - original family: Australian of European ancestry;
  - other WTS family: French;
  - other cases: US (Utah), Polish (2022, inferred from the authors' affiliation), Spanish (Aguilera 2021, inferred) and Chinese Han (2026).
- **Sex ratio:** essentially only males are affected.

---

## 10. Diagnostics

- **Clinical diagnosis:** the combination of an X-linked pedigree, ID with speech impairment, truncal obesity, gynecomastia and hypogonadism suggests the diagnosis. There are no formal diagnostic criteria.
- **Laboratory tests:** no specific biomarker. Useful work-up includes the following (inferred from the 2026 case, which reported these measurements):
  - LH, FSH, testosterone and estradiol for hypogonadism;
  - HbA1c and HOMA-IR for metabolic status;
  - IGF-1 and GH stimulation testing for short stature.
- **Neuromuscular forms:**
  - EMG/NCS showing denervation or axonal neuropathy;
  - fluoroscopy for diaphragm paralysis;
  - CK normal (<20 U/L) (PMID 24647030).
- **Imaging:** brain MRI was normal in the 2026 case.
- **Genetic testing:** exome or genome sequencing, or an X-linked/ID gene panel including LAS1L, is the practical approach. The genes were found this way (PMID 25644381, PMID 24647030).
  - LAS1L is on the Genomics England PanelApp ID panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/390/gene/LAS1L)).
  - RNA studies help confirm synonymous or splice variants (2022 case).
  - X-inactivation studies and segregation testing in carrier mothers support the interpretation.
  - Chromosomal microarray can exclude CNVs. Karyotyping, FISH, mtDNA testing and repeat-expansion testing have no specific role, apart from excluding Fragile X (FMR1 repeat testing), as was done in the XLID cohorts.
- **Differential diagnosis:**
  - Prader-Willi syndrome (methylation testing; neonatal hypotonia and hyperphagia);
  - HDAC8-related XLID (the Dutch family; HDAC8 sequencing);
  - Börjeson-Forssman-Lehmann syndrome (PHF6);
  - Fragile X syndrome;
  - Bardet-Biedl syndrome (retinal dystrophy, polydactyly, renal disease);
  - Klinefelter syndrome (karyotype);
  - Cohen syndrome;
  - for the SMARD-like forms: IGHMBP2-related SMARD1 and SMN1-related SMA.

  This differential is clinical reasoning; only the IGHMBP2/SMARD1 comparison comes from a retrieved source (PMID 24647030).
- **Screening:** there is no newborn screening. Cascade carrier testing of female relatives is possible once the familial variant is known.

---

## 11. Outcome/Prognosis

- **Classic WTS:**
  - No survival or life-expectancy data exist. The original family spanned five generations, which suggests survival into adulthood, but that is an inference.
  - Morbidity comes from lifelong ID, speech disability, obesity and its metabolic risks, and hypogonadism.
- **Allelic neuromuscular forms:** in the 2014 proband, support was withdrawn in infancy because of respiratory failure. The 2022 case was described as severe infantile neuropathy with respiratory failure.
- **Prognostic factors:** variant type and severity are the only ones suggested, and this is speculative.
- **Biomarkers and QoL:** no prognostic biomarkers and no QoL data.

---

## 12. Treatment

There is **no disease-specific or disease-modifying therapy**. No clinical trials were found. Gene, RNA and cell therapies have not been described. Management is supportive and symptom-directed, as in the 2026 report's recommendation of *endocrine and metabolic surveillance, orthopedic follow-up, and developmental assessment*.

| Intervention | Indication | Suggested NCIT concept (not verified) |
|---|---|---|
| Special education, speech-language therapy | ID, speech impairment | Speech therapy (NCIT C17488?), Educational intervention |
| Testosterone replacement at puberty | Hypogonadism (inferred standard care) | Testosterone (NCIT C872) |
| Reduction mammoplasty | Persistent gynecomastia (inferred) | Mastectomy/reduction surgery |
| Diet and exercise, weight management | Truncal obesity | Dietary intervention; exercise intervention |
| Orthopedic follow-up | Scoliosis | — |
| Ventilatory support, physical therapy | SMARD-like allelic forms | Mechanical ventilation |
| Genetic counseling | Family | Genetic counseling (NCIT C17003?) |

**Not applicable or no data:** pharmacogenomics, targeted therapy, immunotherapy, treatment response rates and adverse events.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options.
- **Counseling for carrier mothers:** each son has a 50% risk of being affected and each daughter a 50% risk of being a carrier. This is standard X-linked recessive risk.
- **Reproductive options:** prenatal diagnosis and preimplantation genetic testing are possible once the familial variant is known.
- **De novo cases:** recurrence risk is low, but germline mosaicism cannot be excluded.
- **Tertiary prevention:** monitoring of weight and metabolic status (glycemia, lipids), pubertal endocrine assessment and scoliosis surveillance.
- **Not applicable:** vaccines and public health measures.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none reported in animals (OMIA not reachable in this session), and none in veterinary practice.
- **Orthologues:**
  - mouse Las1l (MGI:1923380, X chromosome);
  - zebrafish las1l (LOC561321; NM_001126400.1; PMID 24647030);
  - yeast *S. cerevisiae* LAS1 (Las1–Grc3 "RNase PNK").
- **Conservation:** the ITS2-processing nuclease–kinase pair is conserved from yeast (Las1–Grc3) to humans (LAS1L–NOL9). The human proteins carry large insertions that the yeast proteins lack (PMC6733650). The p.Ser477 residue is conserved across vertebrates (PMID 24647030).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

- **Zebrafish (morpholino knockdown; Butterfield 2014, PMID 24647030):**
  - Design: a translation-blocking and an exon-10 splice-blocking morpholino. Exon 10 contains T386, the residue corresponding to human S477.
  - Phenotype: early lethality, increased apoptosis in the brain, spinal cord and muscle, and disrupted muscle (fast and slow fibres) and peripheral nerve architecture.
  - Rescue: wild-type human LAS1L RNA partly rescued the phenotype; c.1430G>A RNA did not.
  - Fit to human disease: models the SMARD-like neuromuscular phenotype, not the obesity, gynecomastia or ID of WTS.
  - Limitation: transient knockdown, with no stable mutant line.
- **Mouse:** a KOMP/Wellcome Sanger reporter knockout allele exists, Las1l<tm1e(KOMP)Wtsi> (MGI:5427223). Germline transmission is listed as "Unknown" and no phenotype data were retrieved. MGI lists 6 strains or lines carrying Las1l mutations. **No validated mouse model of WTS** was found.
- **Yeast:** *S. cerevisiae* las1/grc3 is used to study the biochemistry of ITS2 processing (PMC5514736; PMC3553937).
- **Cell lines:**
  - HCT116, U2OS and HEK-293T knockdown and expression systems, used for 60S biogenesis, p53/G1 arrest and variant expression studies (PMID 20647540, PMID 22190735, Mostafavi 2026);
  - no patient-derived iPSC or organoid models were found.
- **Research gaps:**
  - knock-in mice carrying the WTS missense variants (A269G, R415W), to study the hypothalamic and gonadal mechanism;
  - neurons derived from patient iPSCs.

---

## Key references (retrieved this session)
- Wilson M et al. 1991. Am J Med Genet 40:406–413. **PMID 1746601**.
- Hu H et al. 2016 (epub 2015). Mol Psychiatry 21:133–148. **PMID 25644381**. [PMC5414091](https://pmc.ncbi.nlm.nih.gov/articles/PMC5414091)
- Butterfield RJ et al. 2014. Neurology 82:1322–1330. **PMID 24647030**. [PMC4001186](https://pmc.ncbi.nlm.nih.gov/articles/PMC4001186)
- Stembalska A et al. 2022. Genes 13:725. **PMID 35627110**. ([pubmed.gov](https://www.pubmed.gov/35627110/))
- Aguilera C et al. 2021. **PMID 34653234** (p.Gly413Arg; known only from the SFARI and 2026 review citations, primary text not read).
- Mostafavi N et al. 2026. Genes 17:708. DOI 10.3390/genes17060708. ([MDPI](https://www.mdpi.com/2073-4425/17/6/708))
- Harakalova M et al. 2012. J Med Genet 49:539–543. **PMID 22889856** (HDAC8 phenocopy family).
- Castle CD et al. 2010. Mol Cell Biol 30:4404–4414. **PMID 20647540**.
- Castle CD, Cassimere EK, Denicourt C. 2012. Mol Biol Cell 23:716–728. **PMID 22190735**.
- Gordon J, Pillon MC, Stanley RE. 2019. J Mol Biol 431:3771–3786. [PMC6733650](https://pmc.ncbi.nlm.nih.gov/articles/PMC6733650)
- Pillon MC et al. 2017. PNAS (Las1–Grc3). [PMC5514736](https://pmc.ncbi.nlm.nih.gov/articles/PMC5514736)
- Human rixosome architecture (cryo-EM). 2025. **PMID 40195365**.
- ClinGen ID/Autism GCEP, LAS1L: Limited (2021). [GenCC record](https://search.thegencc.org/submissions/GENCC_000102-HGNC_25726-MONDO_0020119-HP_0001417-GENCC_100004)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 14 |
| Terms whose name was checked | 13 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0001956` (1 mention) - the report calls it "Most WTS males"; HP calls it **Truncal obesity**
- `HP:0000771` (1 mention) - the report calls it "Common in WTS"; HP calls it **Gynecomastia**
- `HP:0003477` (1 mention) - the report calls it "SMARD-like cases"; HP calls it **Peripheral axonal neuropathy**
- `HP:0002650` (1 mention) - the report calls it "2026 case"; HP calls it **Scoliosis**
- `GO:0005730` (2 mentions) - the report calls it "Cellular component: nucleolus", "Subcellular:** nucleolus"; GO calls it **nucleolus**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0097344` (obsolete Rix1 complex) (1 mention) - replaced by `GO:0120330`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0006364` (1 mention) - the report calls it "Biological process: rRNA processing"; GO calls it **rRNA processing**
- `UBERON:0002240` (1 mention) - the report calls it "spinal cord motor neurons"; UBERON calls it **spinal cord**, and lists "spinal cord structure" among its other names
- `UBERON:0001134` (1 mention) - the report calls it "skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0005730` - called "Cellular component: nucleolus", "Subcellular:** nucleolus"

### Terms the ontology service could not be reached for

10 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0002342` (1 mention)
- `HP:0000750` (1 mention)
- `HP:0001773` (1 mention)
- `GO:0030687` (1 mention)
- `CL:0000540` (1 mention)
- `CL:0000100` (1 mention)
- `CL:0008002` (1 mention)
- `UBERON:0000473` (1 mention)
- `UBERON:0000310` (1 mention)
- `UBERON:0001898` (1 mention)

### Terms whose obsolescence could not be checked

11 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0010665` (2 mentions)
- `HP:0025268` (1 mention)
- `HP:0000771` (1 mention)
- `HP:0008734` (1 mention)
- `HP:0000028` (1 mention)
- `HP:0000252` (1 mention)
- `GO:0004521` (1 mention)
- `CL:0000178` (1 mention)
- `CL:0000136` (1 mention)
- `UBERON:0001013` (1 mention)
- `UBERON:0001103` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.