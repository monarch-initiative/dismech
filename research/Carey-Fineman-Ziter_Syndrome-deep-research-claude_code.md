---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T04:42:30.495667'
end_time: '2026-12-04T04:49:30.688667'
duration_seconds: 420.19
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Carey-Fineman-Ziter Syndrome
  mondo_id: MONDO:0031415
  category: Mendelian
  causal_genes: MYMK, MYMX
  omim_id: not recorded
  synonyms: CFZS; myopathy-Moebius-Robin syndrome; congenital nonprogressive myopathy
    with Moebius and Robin sequences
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
  web_search_requests: 17
  num_turns: 25
  total_cost_usd: 1.3752479
  session_id: ccdd6f7c-f881-40dd-95b0-06100c7ec5d4
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Write
  tool_calls: 59
  retrieval_calls: 56
  assistant_text_blocks: 2
citation_count: 27
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 9
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMC:PMC11127446
  - PMC:PMC5899482
  relevance_assessed: 32
  on_topic: 21
  off_topic: 1
  off_topic_references:
  - PMID:15150780
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 57
  verified: 54
  not_found: 0
  obsolete: 1
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 1
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: MONDO:0031415
    reported_labels:
    - given; the NIH GARD record lists this
    ontology_label: Carey-Fineman-Ziter syndrome
  - term_id: HP:0000508
    reported_labels:
    - Congenital
    ontology_label: Ptosis
  - term_id: HP:0011968
    reported_labels:
    - Neonatal
    ontology_label: Feeding difficulties
  - term_id: HP:0002650
    reported_labels:
    - Childhood; may progress
    ontology_label: Scoliosis
  - term_id: HP:0000028
    reported_labels:
    - Congenital
    ontology_label: Cryptorchidism
  - term_id: HP:0002092
    reported_labels:
    - Adulthood
    ontology_label: Pulmonary arterial hypertension
  - term_id: HP:0002091
    reported_labels:
    - Childhood or adult
    ontology_label: Restrictive ventilatory defect
  labels_variant: 1
  obsolete_terms:
  - term_id: MONDO:0009700
    ontology_label: obsolete Carey-Fineman-Ziter syndrome
    replaced_by: MONDO:0031415
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Carey-Fineman-Ziter Syndrome
- **MONDO ID:** MONDO:0031415 (if available)
- **Causal gene(s):** MYMK, MYMX
- **OMIM:** not recorded
- **Synonyms:** CFZS; myopathy-Moebius-Robin syndrome; congenital nonprogressive myopathy with Moebius and Robin sequences
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Carey-Fineman-Ziter Syndrome** covering all of the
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

Still gathering sources; next I'm looking up the MYMX paper and further case reports.

# Carey-Fineman-Ziter Syndrome (CFZS; MONDO:0031415): research report on the MYMK and MYMX myoblast-fusion myopathy

**How I scoped this report and what limited it.** I treated the requested entity, MONDO:0031415, as the overall CFZS concept. It covers two autosomal recessive myoblast-fusion myopathies:

- **CFZS1**, caused by biallelic **MYMK** (myomaker, also called TMEM8C) variants.
- **CFZS2**, caused by biallelic **MYMX** (myomixer, also called myomerger or Minion) variants.

Several sources could not be reached:

- OMIM returned HTTP 403.
- Orphanet returned a bot-check page.
- PubMed abstract pages were blocked by a cookie wall.
- My local PubMed API script needed a permission I did not have.

Because of this, most quotes come from PMC full texts and from search-engine summaries of abstracts. A quote marked "(abstract)" is the source's wording as returned in this session. Ontology codes marked "suggested" were **not** retrieved in this session and must be checked before use. Statements I could not support with a retrieved source say so.

---

## 1. Disease information

**Overview.** CFZS is a congenital, largely non-progressive myopathy. Its main features are marked bilateral facial weakness (a Moebius-like appearance), Robin sequence or micrognathia, generalized muscle hypoplasia and hypotonia, feeding difficulties, and normal cognition.

- The first two siblings were presented in 1981 and published by Carey, Fineman and Ziter in *J Pediatr* in 1982. Sources disagree on the pages (101:353–364 or 101:858–864). The pages are cited in the 2004 follow-up, Carey JC et al., *Am J Med Genet A*, PMID 15150782 ([search summary](https://zendy.io/title/10.1002/ajmg.a.20689)).
- The original siblings had "facial diplegia with an ophthalmoplegia comprising the Moebius sequence, the Pierre Robin sequence, short stature, postnatal-onset microcephaly, congenital and persistent hypotonia" ([search summary of the 2004 follow-up](https://zendy.io/title/10.1002/ajmg.a.20689)).
- The genetic cause was found in 2017: "autosomal recessive mutations in MYMK (OMIM 615345) cause Carey-Fineman-Ziter syndrome in humans (CFZS; OMIM 254940) by reducing but not eliminating MYMK function" (Di Gioia et al., *Nat Commun* 2017, PMID 28681861, [PMC5504296](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5504296/)).
- MYMX was added in 2022: "Our findings identify MYMX as a recessive, monogenic human disease gene involved in CFZS" (Ramirez-Martinez et al., *J Clin Invest* 2022;132(11):e159002, PMID 35642635, [PMC9151691](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9151691/)).
- Camacho et al. (2020) re-framed the disorder as a myopathy rather than brainstem dysgenesis: "Carey-Fineman-Ziter syndrome is a congenital myopathy associated with mutations in the MYMK gene" (*J Neuromuscul Dis* 7:309–313, PMID 32333597, [IOS Press](https://content.iospress.com/articles/journal-of-neuromuscular-diseases/jnd200477)).

**Identifiers**

| System | ID | Source / note |
|---|---|---|
| MONDO | MONDO:0031415 (given; the NIH GARD record lists this) | Pharos lists MONDO:0009700, which is probably the OMIM 254940 / CFZS1 node ([Pharos](https://pharos.nih.gov/diseases/Carey-Fineman-Ziter%20syndrome)). This is unresolved; check MONDO. |
| OMIM, CFZS1 | 254940 (phenotype); MYMK gene 615345 | PMID 28681861 |
| OMIM, CFZS2 | 619941, as cited by Genomics England PanelApp ([PanelApp MYMX](https://panelapp.genomicsengland.co.uk/panels/225/gene/MYMX/)) | A search summary also mentioned "619315", which I could not confirm. 619941 is the better-supported number but still needs checking in OMIM. |
| Orphanet | ORPHA:1358 | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/534); [PubCaseFinder ORDO:1358](https://pubcasefinder.dbcls.jp/phenotype_context/disease:ORDO:1358/phenotype:HP:0000508/page:1/size:20) |
| ICD-10 | Q87.0 | [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/534) |
| ICD-11 | LD2F.1Y | [KEGG H01908](https://www.kegg.jp/entry/H01908) |
| KEGG Disease | H01908 | [KEGG](https://www.kegg.jp/entry/H01908) |
| MeSH | No specific descriptor was retrieved | — |

**Synonyms:** CFZS; Carey-Fineman-Ziter syndrome 1 (MYMK) and 2 (MYMX); myopathy-Moebius-Robin syndrome; congenital nonprogressive myopathy with Moebius and Robin sequences (the title of the 1993 confirmatory report, PMID 8362917); MYMK-related myopathy.

**Type of data.** Everything here is aggregated case-report and case-series data: about 20 patients, all published. There are no EHR or registry cohorts. Dugdale et al. (2024) note that CFZS diagnosis "has been documented in fewer than twenty patients" ([PMC11127446](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11127446/)).

---

## 2. Etiology

**Causal factors.** CFZS is a purely genetic, autosomal recessive disease. It is caused by biallelic germline variants that lower the activity of either of the two muscle fusogens:

- **MYMK.** The variants are hypomorphic missense alleles, usually paired with a null allele (PMID 28681861).
- **MYMX.** The variants are truncating or stop-loss.
  - Homozygous c.136C>T p.(Arg46*) (PMID 35642635).
  - Homozygous c.107T>A p.(Leu36Ter) and homozygous stop-loss c.255A>G (Rahman et al., *Eur J Hum Genet* 2025;33:552–555, PMID 39668186, [PMC11986149](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11986149/)).

**Genetic risk factors**

- The recurrent MYMK allele c.271C>A p.(Pro91Thr), rs776566597 (ClinVar VariationID 430839, [ClinVar](https://https.ncbi.nlm.nih.gov/clinvar/variation/430839)), is on at least one allele in most MYMK patients.
  - It was found in 4 of 5 families in Di Gioia 2017.
  - It was also found in the Swedish sibship (PMID 30065953) and the British patient (PMID 29560417).
- **Parental relatedness:**
  - The MYMX R46* parents were related "multiple generations back," which the authors suggest may be a founder effect (PMID 35642635).
  - The MYMK families in Di Gioia 2017 were described as "unrelated non-consanguineous."

**Environmental risk factors.** None have been reported. Not applicable.

**Protective factors and modifier genes.** None have been identified. No such studies were found.

**Gene–environment interactions.** None have been reported. Not applicable.

---

## 3. Phenotypes

The core quantitative data come from Table 1 of Di Gioia 2017 (n = 8, MYMK; PMID 28681861). Other cohorts:

- Hedberg-Oldfors 2018: 3 Swedish siblings (PMID 30065953).
- Alrohaif 2018: 1 adult with a mild form (PMID 29560417).
- Camacho 2020: 1 Spanish boy (PMID 32333597).
- MYMX patients: 2 in PMID 35642635 and 2 in PMID 39668186.

HPO IDs are **suggested** and were not retrieved here, except HP:0000508, which appeared in the PubCaseFinder ORDO:1358 link.

| Phenotype | Type | Frequency (Di Gioia n=8 unless noted) | Onset / course | Suggested HPO |
|---|---|---|---|---|
| Bilateral facial weakness / facial diplegia, hypomimia | Sign | 100%; also in all MYMX patients | Congenital; static | HP:0001349 Facial diplegia; HP:0000338 Hypomimic face |
| Micrognathia / retrognathia (Robin spectrum) | Sign | 100% | Congenital | HP:0000347; HP:0000278; HP:0000201 Pierre-Robin sequence |
| Upturned or broad nasal tip | Dysmorphism | 100% | Congenital | HP:0000463 Anteverted nares (to verify) |
| Generalized muscle hypoplasia | Sign | 100% | Congenital | HP:0009004 Hypoplasia of the musculature (to verify) |
| Neonatal hypotonia | Sign | All (text) | Neonatal; improves | HP:0001319 Neonatal hypotonia |
| Delayed motor milestones (walking ~15 months, Gowers sign) | Developmental | ~100% | Infancy | HP:0002194; HP:0003391 Gowers sign |
| Normal cognition | — | 100% | — | (absence of HP:0001249) |
| No abducens palsy | — | 100% absent in Di Gioia; slight abduction limitation in 1 Swedish sibling | — | (useful for distinguishing from Moebius) |
| Congenital contractures (talipes, finger contractures, Achilles tendon) | Sign | 87% | Congenital or childhood | HP:0001883 Talipes; HP:0001771 Achilles tendon contracture |
| Growth failure / short stature | Sign | 87% | Infancy onward | HP:0001508; HP:0004322 |
| Feeding problems | Symptom | 87% | Neonatal | HP:0011968 |
| Ptosis | Sign | 75% | Congenital | HP:0000508 |
| High palate / cleft palate | Sign | 75% | Congenital | HP:0000218; HP:0000175 |
| Gastrostomy / jejunostomy needed | Clinical | 62% | Infancy | HP:0011471 Gastrostomy tube feeding in infancy |
| Thin tubular neck | Sign | 62% | — | — |
| Pectoralis hypoplasia | Sign | 62% | Congenital | Hypoplasia of the pectoralis major (to verify) |
| Hypoglossia | Sign | 50% | Congenital | HP:0000171 Microglossia (to verify) |
| Scoliosis (progressive in a MYMX patient) | Sign | 50% | Childhood; may progress | HP:0002650 |
| Cryptorchidism | Sign | 2/2 males with data; also the British patient | Congenital | HP:0000028 |
| Pulmonary hypertension | Sign | 25% (original sibship) | Adulthood | HP:0002092 |
| Restrictive lung disease | Functional | 2/3 Swedish siblings | Childhood or adult | HP:0002091 |
| Elevated CK (mild, 282–589 IU/L; 500–1,000 in the adult case) | Lab | Elevated in 4 of 6 tested in Di Gioia | — | HP:0003236 |
| Myopathic EMG | Lab | 5/5 tested | — | HP:0003458 |
| Joint hypermobility | Sign | Reported in all (text) | — | HP:0001382 |
| Brachydactyly, camptodactyly, sandal gap | Dysmorphism | Swedish sibship | Congenital | HP:0001156; HP:0012385; HP:0001852 |
| Increased overbite, dental crowding | Sign | MYMX family | — | HP:0011094 (to verify); HP:0000678 |
| Hearing loss, cataract, glaucoma, epilepsy | Signs | Single reports only (the British adult; low-frequency hearing loss in 1 Swedish sibling) | Adult | Association with CFZS uncertain |

**Quality of life.** No CFZS-specific instrument data were retrieved. Liberton et al. (2024) measured oral-health-related quality of life (OHIP-14) in 44 people with congenital facial weakness. The CFW group scored worse than controls (mean 13.11 vs 4.46, where higher means worse) (*IJERPH* 21:615, PMID 38791829, [PMC11121611](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11121611/)). I could not confirm how many CFZS patients were in that cohort. Expected impacts follow from the phenotype: feeding, speech, facial expression and social communication, and mobility. In the mild adult case, the patient "remains ambulant" at 69 (PMID 29560417).

---

## 4. Genetic and molecular information

**Causal genes**

| Gene | Aliases | Location | IDs | Protein |
|---|---|---|---|---|
| **MYMK** | TMEM8C, myomaker | 9q34.2 | HGNC:33778; NCBI Gene 389827; ENSG00000187616; UniProt A6NI61; MANE NM_001080483.3; OMIM 615345 ([GeneBe / NCBI search summary](https://genebe.net/gene/hg38/MYMK); [HPA](https://www.proteinatlas.org/A6NI61)) | Multi-pass (7-TM) plasma-membrane protein; Di Gioia locates variant M5 in "TM5" |
| **MYMX** | Myomixer, myomerger, Minion | Chromosome 6 (PMID 35642635) | Transcript NM_001315494.2; HGNC and NCBI IDs not retrieved | 84-amino-acid micropeptide ([PMC5502127](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502127)) |

**Reported pathogenic variants**

| Gene | Variant | Type | Zygosity / cohort | Function | Notes |
|---|---|---|---|---|---|
| MYMK | c.271C>A p.(Pro91Thr), rs776566597 | Missense | Compound heterozygous in multiple families | **Hypomorphic** (partial rescue in zebrafish) | gnomAD 328/276,516 alleles (~0.12%), all heterozygous (PMID 30065953). ClinVar 430839 has more than one submission, including a VUS. |
| MYMK | c.553T>C p.(Cys185Arg) | Missense | Paired with P91T (original Utah sibship; British adult) | Null in the assays | — |
| MYMK | c.298G>A p.(Gly100Ser) | Missense | Paired with P91T (NZ and NIH siblings) | Null | — |
| MYMK | Start-loss (M4; HGVS not retrieved) | Initiation codon | Paired with P91T (ID 7) | Predicted null | — |
| MYMK | M5, TM5 hydrophobic residue to Thr (HGVS not confirmed) | Missense | Homozygous; Brazilian patient | Hypomorphic | — |
| MYMK | c.235T>C p.(Trp79Arg) | Missense | Paired with P91T (Swedish sibship) | Predicted deleterious; absent from gnomAD | PMID 30065953 |
| MYMK | Compound heterozygous variants (not detailed in the abstract) | — | Spanish boy | — | PMID 32333597 |
| MYMX | c.136C>T p.(Arg46*) (NM_001315494.2) | Nonsense, truncating | Homozygous; 2 siblings | Removes the conserved extracellular hydrophobic domain. Protein is stable and localizes normally but is barely fusogenic. | Absent from gnomAD (PMID 35642635) |
| MYMX | c.107T>A p.(Leu36Ter) | Nonsense | Homozygous | LoF (truncation) | PMID 39668186 |
| MYMX | c.255A>G (stop-loss) | Stop-loss | Homozygous | Presumed altered function | PMID 39668186 |

**Mechanism class.** For MYMK the variants act through **partial loss of function**. Complete loss is presumably lethal: Di Gioia states CFZS arises "by reducing but not eliminating MYMK function," and genotypes always include at least one hypomorph. For MYMX the variants are loss of function, but the R46* protein keeps minimal fusogenicity. All variants are germline. No somatic involvement has been reported.

**Modifier genes, epigenetics, chromosomal abnormalities.** None have been reported. No CFZS-associated copy-number variants or structural rearrangements were found.

---

## 5. Environmental information

There are no known environmental, lifestyle, or infectious contributors. Not applicable.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic hypomorphic MYMK variants, or truncating or stop-loss MYMX variants, **lead to** reduced fusogenic activity at the myoblast plasma membrane. This is shown by heterologous cell-fusion and split-luciferase assays (PMIDs 28681861, 35642635).
2. Reduced fusogen activity **results in** impaired fusion of myoblasts into multinucleated myofibers during embryonic and fetal myogenesis.
   - Shown in patient iPSC-derived myoblasts: "Myoblasts generated from patient-derived induced pluripotent stem cells displayed defective fusion" (PMID 35642635, abstract).
   - Shown in zebrafish *mymk* mutants and *Mymx* R46* mice.
3. Impaired fusion **leads to** fewer myofibers.
   - Mice: hypoplastic hind-limb muscles with fewer nuclei per fiber (PMID 35642635).
   - Humans: fewer myofibers per mm² (PMID 28681861). Hedberg-Oldfors estimate about one quarter of the normal fiber number, but this is inferred and they call it speculative (PMID 30065953).
4. **Branch A, compensation.** Surviving fibers keep accreting nuclei through residual fusion and **undergo** marked hypertrophy. Type I and type II fibers can exceed twice the control diameter (PMID 30065953). Type II fiber cross-sectional area reached about 330% of controls (PMID 28681861).
   - Single-fiber work found fibers about 4 times control size with about twice as many myonuclei (Dugdale et al. 2024, PMID 38790073).
   - This **results in** enlarged myonuclear domains and "smaller intrinsic cellular force generating-capacities," with remodeling of 233 proteins, especially cellular-respiration proteins. The authors conclude that "the associated nuclear accretion may ultimately lead to non-functional hypertrophy and altered energy-related mechanisms" ([PMC11127446](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11127446/)).
4. **Branch B, fiber-type disproportion.** In some biopsies type I fibers are atrophic (about 60% of fibers) and type II fibers are hypertrophic (PMID 28681861).
5. **Branch C, craniofacial muscles.** Reduced fusion in craniofacial muscle precursors **leads to** hypoplastic facial, masticatory, tongue and pharyngeal muscles.
   - Zebrafish: "loss of these fusogens results in defects in craniofacial myoblast fusion" (Zhang et al., *Dev Dyn* 2025, PMID 40317819, [ZFIN](https://zfin.org/ZDB-PUB-250504-3)).
   - The resulting phenotype is facial diplegia, hypoglossia, feeding problems and hypomimia.
6. Reduced fetal jaw and tongue muscle activity **results in** micrognathia, high or cleft palate and Robin sequence. This is **inferred** from the craniofacial deformities in *mymk* knockout zebrafish (PMID 30016436) and the known role of fetal movement in jaw growth. It has not been shown directly in humans.
7. Generalized muscle hypoplasia and weakness **lead to**:
   - Hypotonia and delayed motor milestones.
   - Contractures and talipes (inferred as a consequence of fetal hypokinesia).
   - Scoliosis, restrictive lung disease and, in some patients, pulmonary hypertension (inferred).
8. Impaired satellite-cell fusion after birth may limit regeneration and maintenance. This is **inferred** from mouse conditional knockouts: Myomixer is "needed for satellite cells to fuse and form new fibers after adult muscle injury" (Bi et al., *PNAS* 2018, [PMC5899482](https://pmc.ncbi.nlm.nih.gov/articles/PMC5899482)). Clinical correlates are mild CK elevation, myopathic EMG, and slow progression in some adults (PMID 29560417).

**Pathway and process.** This is the myoblast fusion machinery. MYMK, a membrane protein, mediates hemifusion. MYMX, a micropeptide, completes the fusion pore and works with MYMK ([PMC5502127](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502127)). No classical signaling cascade such as Wnt or MAPK is implicated. There is no immune, epigenetic or primary metabolic mechanism, apart from the secondary respiratory-protein remodeling described above (PMID 38790073).

**Molecular profiling.**

- Proteomics of patient single fibers: 233 proteins remodeled (PMID 38790073).
- Transcriptomics: no human dataset was retrieved. In *Mymx* R46* mice, hind-limb Mymx transcript was increased and Mymk was unchanged (PMID 35642635).

**Suggested GO terms (to verify):**

- GO:0007520 myoblast fusion
- GO:0014905 myoblast fusion involved in skeletal muscle regeneration
- GO:0048741 skeletal muscle fiber development
- GO:0007519 skeletal muscle tissue development
- GO:0014898 cardiac muscle hypertrophy in response to stress is not applicable; use GO:0014734 skeletal muscle hypertrophy

**Suggested CL terms (to verify):**

- CL:0000056 myoblast
- CL:0000515 skeletal muscle myoblast
- CL:0008002 skeletal muscle fiber
- CL:0000594 skeletal muscle satellite cell
- CL:0000189 slow muscle cell / CL:0000190 fast muscle cell

---

## 7. Anatomical structures affected

- **Primary:** skeletal muscle in general (UBERON:0001134, suggested), especially:
  - facial expression muscles
  - tongue (UBERON:0001723)
  - masticatory and pharyngeal muscles
  - pectoralis major
  - axial muscles
- **Muscle MRI pattern in the thigh:** disproportionate atrophy and fat infiltration of sartorius and adductor magnus (PMID 28681861).
  - In the mild adult: severe fat replacement of hamstrings, adductors and sartorius, with gracilis and quadriceps relatively spared. In the calves, gastrocnemius and soleus were affected (PMID 29560417).
- **Secondary:**
  - Craniofacial skeleton: mandible (UBERON:0001684) and palate.
  - Spine (scoliosis).
  - Joints (contractures).
  - Lungs (restrictive defect, pulmonary hypertension).
  - Testis (cryptorchidism).
- **Systems:** musculoskeletal, craniofacial, respiratory, digestive (feeding), genitourinary.
- **Not affected:** the central nervous system. Cognition is normal, and brain MRI was normal where reported. Pontine hypoplasia was described in 2004 (PMID 15150780) before molecular confirmation, and its relationship to MYMK-CFZS is unclear.
- **Subcellular:** the myoblast plasma membrane, where both fusogens act (GO:0005886, suggested). EM of mutant mouse muscle showed fragmented sarcomeres (GO:0030017, suggested) (PMID 35642635).
- **Laterality:** bilateral and largely symmetric. Calf involvement was asymmetric in one adult (PMID 29560417).

---

## 8. Temporal development

- **Onset:** congenital or neonatal: hypotonia, feeding difficulty, facial weakness (PMID 28681861). Orphanet lists neonatal onset ([search summary](https://iegext02.helmholtz-munich.de/phenodis/disease/show/534)). One adult had juvenile or late-teen onset (PMID 29560417).
- **Course:**
  - Mostly static or nonprogressive, with motor improvement in childhood. Camacho: "Clinical course is fairly static" (PMID 32333597).
  - Some features progress. Scoliosis progressed in a MYMX patient (PMID 35642635). Slow progression of weakness occurred in one adult (PMID 29560417).
  - One original-pedigree patient died at age 37; the cause was not retrieved (PMID 28681861).
- **Stages, remission:** none defined. The disease is lifelong.
- **Critical periods:** fetal myogenesis (inferred) and the neonatal feeding and airway period.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive for both genes. Parents are heterozygous carriers (PMIDs 28681861, 30065953, 35642635). One aggregator lists autosomal dominant inheritance, which is an error.
- **Prevalence:** fewer than 20 molecularly confirmed patients (PMID 38790073). Orphanet lists it as rare, below 1 per 1,000,000 or by case count only.
- **Penetrance:** appears complete in biallelic individuals. Expressivity is **variable**, from severe infantile disease to a man still ambulant at 69 who first presented in his teens.
- **Anticipation, germline mosaicism:** none reported.
- **Founder effects:** possible distant relatedness in the MYMX family (PMID 35642635). P91T recurs in white European-ancestry families from the US, New Zealand, the UK and Sweden; no haplotype study was retrieved.
- **Carrier frequency:** P91T allele frequency is about 0.12% in gnomAD (PMID 30065953), which gives a carrier frequency of roughly 0.24% for that allele alone. No combined estimate exists.
- **Demographics:**
  - Most MYMK patients reported so far are White.
  - One Brazilian patient had mixed White, Indian and African ancestry.
  - Families have come from Spain, Sweden, the UK, the US, New Zealand and Brazil.
  - Both sexes are affected.

---

## 10. Diagnostics

- **Laboratory:** CK is normal to mildly raised, from about 282 to 1,000 IU/L (PMIDs 28681861, 29560417).
- **EMG and nerve conduction:**
  - Limb EMG is myopathic. Facial nerve conduction is normal in MYMK-CFZS.
  - Moebius syndrome and hereditary congenital facial paresis instead show low-amplitude facial responses.
  - Source: Lehky et al., *Muscle Nerve* 2021, PMID 33389762 ([PMC8353595](https://pmc.ncbi.nlm.nih.gov/articles/PMC8353595)).
- **Muscle MRI:** selective involvement of sartorius and adductors (PMIDs 28681861, 29560417).
- **Biopsy:**
  - Fiber-size variation and type I atrophy with type II hypertrophy (PMID 28681861).
  - Or marked hypertrophy of both fiber types, without necrosis or fibrosis (PMID 30065953).
  - Nonspecific myopathic changes in the adult (PMID 29560417).
  - "Minimal pathology" in the MYMX patient (PMID 35642635).
- **Craniofacial phenotyping:** multimodality craniofacial phenotyping of congenital facial weakness disorders is described in a 2026 paper (*Cleft Palate Craniofac J*, PMID 40611650; abstract not retrieved).
- **Genetic testing:**
  - Exome or genome sequencing is the main route. Exome identified the MYMK, MYMX and adult cases; WGS was used in the Swedish sibship.
  - MYMK and MYMX appear on congenital myopathy panels. MYMX is "green" on PanelApp ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/225/gene/MYMX/)).
  - MYMX is very small (an 84-amino-acid micropeptide), and older exome capture or annotation may miss it. This caution is inferred.
  - CMA, karyotype, FISH, mitochondrial DNA testing and repeat-expansion testing are not indicated.
- **Differential diagnosis:**
  - **Moebius syndrome:** abducens or gaze palsy, neurogenic facial EMG. CFZS shows no abducens palsy in most cases (PMID 28681861).
  - **Hereditary congenital facial paresis.**
  - **STAC3-related Native American myopathy:** malignant hyperthermia risk. A Qatari family with suspected CFZS had homozygous STAC3 p.Trp284Ser. STAC3 screening of 12 CFZS individuals found no further variants (Telegrafi et al., *Am J Med Genet A* 2017;173:2763, PMID 28777491).
  - Myotonic dystrophy type 1 (congenital).
  - Other congenital myopathies.
  - Isolated Robin sequence.
  - Brainstem dysgenesis (PMID 32333597).
  - A possible temporomandibular joint ankylosis link has been raised (PMID 27232676; abstract not retrieved).
- **Screening:** there is no newborn or population screening. Cascade carrier testing is possible once familial variants are known.

---

## 11. Outcome and prognosis

- **Survival:** no survival statistics exist. Patients have survived into adulthood, including to 69 years (PMID 29560417). One died at age 37 (PMID 28681861).
- **Morbidity:**
  - Feeding failure: 62% needed a gastrostomy (PMID 28681861).
  - Growth failure, scoliosis, restrictive lung disease and pulmonary hypertension.
  - Communication and facial-expression limits. Oral-health quality of life is reduced in the wider congenital facial weakness group (PMID 38791829).
- **Recovery:** motor function improves in childhood; walking begins at about 15 months. Most patients stay ambulant.
- **Prognostic factors and biomarkers:** none validated. Pulmonary hypertension and severe scoliosis are plausible markers of a worse course (inferred).

---

## 12. Treatment

There is no disease-specific therapy. Care is supportive and multidisciplinary; this is inferred from reported interventions, and no guideline was retrieved.

- **Feeding:** gastrostomy or jejunostomy (NCIT: Gastrostomy, suggested) (PMID 28681861).
- **Orthopedic surgery:** Achilles tendon lengthening at 9 years (PMIDs 28681861, 30065953), orchiopexy for cryptorchidism, and scoliosis management.
- **Respiratory:** monitoring for restrictive disease and pulmonary hypertension.
- **Craniofacial and dental:** cleft palate repair. Reanimation surgery is used across congenital facial weakness, but in PMID 38791829 it was associated with *higher*, meaning worse, OHIP-14 scores.
- **Rehabilitation:** physical, occupational and speech or feeding therapy. No CFZS outcome data were retrieved.
- **Experimental:** CRISPR adenine base editing (NG-ABEmax) corrected MYMX R46* in patient iPSCs with 84% editing efficiency and restored myoblast fusion **in vitro only** (PMID 35642635): "could be restored with CRISPR/Cas9–mediated base editing." There are no clinical trials; none were found.
- **Pharmacogenomics:** none specific. A malignant hyperthermia risk has **not** been reported for MYMK or MYMX. It is relevant to the STAC3 differential diagnosis (PMID 28777491).

---

## 13. Prevention

- **Primary:** none.
- **Genetic counseling:** each sibling of an affected child has a 25% recurrence risk (autosomal recessive). Carrier testing, prenatal diagnosis and PGT are available once familial variants are known; this is standard practice, not specifically sourced.
- **Tertiary:** surveillance for scoliosis, respiratory function, pulmonary hypertension, feeding and growth (inferred from reported complications).
- **Immunization, public-health and environmental measures:** not applicable.

---

## 14. Other species and natural disease

- No naturally occurring animal disease was found; OMIA was not searched successfully.
- **Orthologs:** *Mymk* and *Mymx* in mouse (*Mus musculus*, NCBITaxon:10090) and *mymk* and *mymx* in zebrafish (*Danio rerio*, NCBITaxon:7955). Ortholog gene IDs were not retrieved.
- Function is conserved across vertebrates: mymk mediates fusion of fast myocytes in zebrafish (PMID 25078621, [PubMed](https://pubmed.ncbi.nlm.nih.gov/25078621/)), and Mymx has been studied in zebrafish ([PMC12755067](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12755067/)).
- Not zoonotic.

---

## 15. Model organisms

| Model | Genotype | Phenotype | Fit to human disease | Source |
|---|---|---|---|---|
| Mouse | *Mymk*−/− (null) | "perinatal death due to an absence of multi-nucleated muscle fibres"; apoptosis of unfused myoblasts | Null mouse is more severe than human hypomorphic disease (embryonic/perinatal lethality) | Millay et al., *Nature* 2013;499:301, PMID 23868259 ([PMC3739301](https://pmc.ncbi.nlm.nih.gov/articles/PMC3739301)) |
| Mouse | Satellite-cell conditional *Mymk* KO | Impaired regeneration | Models postnatal maintenance | Cited in PMID 28681861 |
| Mouse | *Mymx*−/− (Myomixer/Minion null) | Die shortly after birth; muscles lack multinucleated myofibers | Null mouse more severe than human disease | Bi et al., *Science* 2017;356:323, PMID 28386024; Zhang et al., *Nat Commun* 2017 ([ADS](https://ui.adsabs.harvard.edu/abs/2017NatCo...815664Z/abstract)) |
| Mouse | Conditional *Mymx* KO (satellite cells) | Fails regeneration after injury | Postnatal role | [PMC5899482](https://pmc.ncbi.nlm.nih.gov/articles/PMC5899482) |
| Mouse | Humanized knock-in *Mymx* R46*/R46* | Mendelian ratios at birth; 40% die neonatally (hypoxia, uninflated lungs, no milk spot); none survive past P14; muscle hypoplasia, fewer nuclei per fiber, fiber-size disproportion, fragmented sarcomeres | Directly models the patient allele, but more severe than human | PMID 35642635 |
| Zebrafish | *mymk* insT/insT (ZFIN ZDB-ALT-170608-19); knockdown | Fusion failure at 48 hpf. Allelic complementation separates WT, hypomorphic (P91T, M5) and null (C185R, G100S) alleles. Adults smaller with craniofacial deformity (per summary) | Good model of craniofacial features and for testing variant pathogenicity | PMID 28681861 |
| Zebrafish | *mymk* knockout | "craniofacial deformities, resembling the facial defect observed in... Carey-Fineman-Ziter syndrome"; reduced muscle growth, adipocyte infiltration | Recapitulates facial and Robin-like features | *Hum Mol Genet* 2018, PMID 30016436 |
| Zebrafish | *mymk* / *mymx* mutants | Defective craniofacial myoblast fusion in slow and fast craniofacial muscles | Mechanistic basis of the facial weakness | PMID 40317819 |
| Human iPSC myoblasts | MYMX R46* and base-edited isogenic control | Defective fusion, rescued by editing | Patient-specific in vitro model | PMID 35642635 |
| Heterologous fusion assays | Fibroblasts co-expressing MYMK/MYMX variants | Quantify residual fusogenicity | Supports variant classification | PMIDs 28681861, 35642635 |

**Resources:** MGI (*Mymk*, *Mymx*), ZFIN (CL201 line), and dbGaP phs001383.v1.p1 (CFZS participant genomic and phenotype data, PMID 28681861).

---

## Main evidence gaps

- Fewer than 25 patients are described, so phenotype frequencies are unstable.
- No natural-history, quality-of-life or survival studies exist.
- Most MYMK variants lack ClinVar or ClinGen gene-disease curation, and none was retrieved here.
- The OMIM number for CFZS2 (619941 vs 619315) and the right MONDO node (0031415 vs 0009700) need direct checking.
- Full Camacho 2020 and Rahman 2025 clinical details were not retrieved.

### Sources
- [Di Gioia et al., *Nat Commun* 2017 (PMC5504296)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5504296/)
- [Alrohaif et al., *Neurol Genet* 2018 (PMC5858950)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5858950/)
- [Hedberg-Oldfors et al., *Neurol Genet* 2018 (PMC6066360)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6066360)
- [Ramirez-Martinez et al., *J Clin Invest* 2022 (PMC9151691)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9151691/)
- [Rahman et al., *Eur J Hum Genet* 2025 (PMC11986149)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11986149/)
- [Dugdale et al., *Acta Neuropathol Commun* 2024 (PMC11127446)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11127446/)
- [Camacho et al., *J Neuromuscul Dis* 2020](https://content.iospress.com/articles/journal-of-neuromuscular-diseases/jnd200477)
- [Carey et al., 2004 follow-up of the original siblings](https://zendy.io/title/10.1002/ajmg.a.20689)
- [Lehky et al., *Muscle Nerve* 2021 (PMC8353595)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8353595)
- [Liberton et al., *IJERPH* 2024 (PMC11121611)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11121611/)
- [Telegrafi et al., 2017, STAC3 (CMG Rutgers)](https://cmg.rutgers.edu/node/427)
- [Millay et al., *Nature* 2013 (PMC3739301)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3739301)
- [Bi et al., *Science* 2017 (PMC5502127)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502127)
- [Bi et al., *PNAS* 2018 (PMC5899482)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5899482)
- [Zhang et al., *Nat Commun* 2017 (Minion)](https://ui.adsabs.harvard.edu/abs/2017NatCo...815664Z/abstract)
- [Zhang et al., *Dev Dyn* 2025 (ZFIN)](https://zfin.org/ZDB-PUB-250504-3)
- [Zebrafish Mymx study (PMC12755067)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12755067/)
- [Zebrafish mymk fast-myocyte fusion (PubMed 25078621)](https://pubmed.ncbi.nlm.nih.gov/25078621/)
- [ClinVar 430839](https://https.ncbi.nlm.nih.gov/clinvar/variation/430839)
- [GeneBe: MYMK](https://genebe.net/gene/hg38/MYMK)
- [Human Protein Atlas: A6NI61](https://www.proteinatlas.org/A6NI61)
- [PanelApp: MYMX](https://panelapp.genomicsengland.co.uk/panels/225/gene/MYMX/)
- [PhenoDis: CFZS](https://iegext02.helmholtz-munich.de/phenodis/disease/show/534)
- [PubCaseFinder: ORDO:1358](https://pubcasefinder.dbcls.jp/phenotype_context/disease:ORDO:1358/phenotype:HP:0000508/page:1/size:20)
- [KEGG: H01908](https://www.kegg.jp/entry/H01908)
- [Pharos: CFZS](https://pharos.nih.gov/diseases/Carey-Fineman-Ziter%20syndrome)
- [NIH news release, 2017](https://www.genome.gov/news/news-release/nih-and-collaborators-identify-the-genomic-cause-for-carey-fineman-ziter-syndrome)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 32 |
| On topic | 21 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC11127446`: "has been documented in fewer than twenty patients"
  - closest text in source: "Hence, to date, confirmation of a CFZS diagnosis has been documented in less than twenty patients [ 1 , 9 , 18 ]"
- `PMC:PMC5899482` *(abstract only)*: "needed for satellite cells to fuse and form new fibers after adult muscle injury"
  - closest text in source: "We show that genetic deletion of Myomixer in satellite cells using a tamoxifen-regulated Cre recombinase transgene under control of the Pax7 promoter abolishes satellite cell fusion and prevents muscle regeneration, resulting in severe muscle degeneration after injury"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:15150780` (1 mention) - Pontine hypoplasia in Carey-Fineman-Ziter (CFZ) syndrome.
  - shared terms: congenital

Weighed against this report's own most characteristic terms: `mymx`, `mymk`, `patient`, `disease`, `facial`, `cfzs`, `muscle`, `variant`, `feeding`, `weakness`, `adult`, `congenital`, `found`, `scoliosis`, `inferred`, `fusion`, `hypertension`, `pulmonary`, `craniofacial`, `gene`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 57 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 2 |
| Terms whose name was checked | 9 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0031415` (3 mentions) - the report calls it "given; the NIH GARD record lists this"; MONDO calls it **Carey-Fineman-Ziter syndrome**
- `HP:0000508` (5 mentions) - the report calls it "Congenital"; HP calls it **Ptosis**
- `HP:0011968` (1 mention) - the report calls it "Neonatal"; HP calls it **Feeding difficulties**
- `HP:0002650` (1 mention) - the report calls it "Childhood; may progress"; HP calls it **Scoliosis**
- `HP:0000028` (1 mention) - the report calls it "Congenital"; HP calls it **Cryptorchidism**
- `HP:0002092` (1 mention) - the report calls it "Adulthood"; HP calls it **Pulmonary arterial hypertension**
- `HP:0002091` (1 mention) - the report calls it "Childhood or adult"; HP calls it **Restrictive ventilatory defect**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `MONDO:0009700` (obsolete Carey-Fineman-Ziter syndrome) (1 mention) - replaced by `MONDO:0031415`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001684` (1 mention) - the report calls it "Craniofacial skeleton: mandible"; UBERON calls it **mandible**, and lists "mammaliam mandible" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.