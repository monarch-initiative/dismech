---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-01T03:07:50.861817'
end_time: '2026-12-01T03:14:44.765228'
duration_seconds: 413.9
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Trichuriasis
  mondo_id: MONDO:0005996
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Trichuris trichiura caused disease or disorder; Trichuris trichiura disease
    or disorder; Trichuris trichiura infectious disease; trichuriasis infection; whipworm
    disease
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
  - claude-opus-5-5
  web_search_requests: 12
  num_turns: 23
  total_cost_usd: 1.3399462699999998
  session_id: 72475233-72cd-45f6-9102-ad263741b50f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 30
  retrieval_calls: 28
  assistant_text_blocks: 5
citation_count: 29
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 5
  off_topic: 1
  off_topic_references:
  - PMC:PMC9262172
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 40
  verified: 39
  not_found: 0
  obsolete: 1
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 10
  labels_mismatched: 7
  mislabelled_terms:
  - term_id: MONDO:0005996
    reported_labels:
    - MONDO
    ontology_label: trichuriasis
  - term_id: DOID:1252
    reported_labels:
    - Disease Ontology
    ontology_label: trichuriasis
  - term_id: EFO:0007524
    reported_labels:
    - EFO
    ontology_label: obsolete_trichuriasis
  - term_id: HP:0025318
    reported_labels:
    - hematochezia
    ontology_label: Ovarian carcinoma
  - term_id: HP:0010450
    reported_labels:
    - rectal prolapse
    ontology_label: Esophageal stenosis
  - term_id: HP:0001903
    reported_labels:
    - iron-deficiency anemia/anemia
    ontology_label: Anemia
  - term_id: UBERON:0001159
    reported_labels:
    - rectum
    ontology_label: sigmoid colon
  labels_variant: 7
  obsolete_terms:
  - term_id: EFO:0007524
    ontology_label: obsolete_trichuriasis
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0005996
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Trichuriasis
- **MONDO ID:** MONDO:0005996 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Trichuris trichiura caused disease or disorder; Trichuris trichiura disease or disorder; Trichuris trichiura infectious disease; trichuriasis infection; whipworm disease
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Trichuriasis** covering all of the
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

I'll continue gathering sources. Let me fetch key references.

PubMed's HTML needs cookies. Let me use the open NCBI E-utilities and Europe PMC APIs via the fetch agent.

I have strong sourcing. Let me fill remaining gaps: burden/GBD, clinical syndrome, the classic mechanism papers, and ontology IDs.

Let me confirm identifiers and a few remaining PMIDs, then write the report.

I have enough well-sourced material to write the report. A note on identifiers: the task listed no MeSH, and my retrieval shows the current MeSH descriptor for trichuriasis is D014257 (not a "D014256"); I flag that below. Writing the report now.

---

# Comprehensive Research Report: Trichuriasis (Whipworm Infection)

**MONDO:0005996 · Category: Infectious Disease**

**Interpretation note / scope:** Trichuriasis is an **infectious (parasitic) disease**, not a Mendelian genetic disorder. The template fields "Causal gene(s)" and "OMIM" are correctly recorded as *not recorded* — there is **no human causal gene**. The etiologic agent is the nematode (roundworm) **_Trichuris trichiura_**, the human whipworm. Where the template asks about "causal genes," "variants," "inheritance," etc., the relevant genetics are those of the *parasite* (and, secondarily, host *susceptibility/modifier* loci), which I address explicitly. Much of the deepest mechanistic data derives from the mouse model species **_Trichuris muris_**; I flag species of evidence throughout. Most information here is from **aggregated disease-level resources** (WHO, CDC, GBD, reviews, RCTs) and **model-organism/in vitro** studies, not individual patient EHR data.

A caution on citations: PubMed's HTML blocks automated fetching in this environment, so I verified records via the NCBI E-utilities and Europe PMC REST APIs and web search. Where I could confirm a PMID I give it; where I could retrieve only journal/DOI, I say so rather than inventing a PMID. Verbatim-quote length from some sources was tool-limited to short fragments.

---

## 1. Disease Information

**Overview.** Trichuriasis is infection of the large intestine by the whipworm *Trichuris trichiura*, one of the three major **soil-transmitted helminths (STH)** alongside *Ascaris lumbricoides* (roundworm) and the hookworms. Adult worms embed their slender anterior ("whip") end in the colonic/cecal mucosa; the thicker posterior end projects into the lumen. Most infections are light and **asymptomatic**; heavy chronic infection in children causes the **Trichuris dysentery syndrome (TDS)**, chronic colitis, anemia, rectal prolapse, and growth/cognitive impairment ([Bethony et al., Lancet 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); [Else et al., Nat Rev Dis Primers 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/); [CDC DPDx Trichuriasis](https://www.cdc.gov/dpdx/trichuriasis/)).

**Key identifiers** (verified this session; [Mondo via SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005996/); [NLM MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D014257); [ICD-11/CISMeF](https://www.cismef.org/page/detail/en/ICD11_CA_422746556); [gesund.bund.de ICD-10 B79](https://gesund.bund.de/en/icd-code-suche/b79)):

| Resource | ID |
|---|---|
| MONDO | **MONDO:0005996** |
| ICD-10 | **B79** (Trichuriasis) |
| ICD-9 | 127.3 |
| ICD-11 | **1F6G** ("A disease of the … intestine, caused by an infection with the parasitic worm Trichuris trichiura") |
| MeSH | **D014257** ("Infection with nematodes of the genus TRICHURIS") — *note: the genus itself is D014258; "D014256" does not map to trichuriasis in current MeSH* |
| Disease Ontology | **DOID:1252** |
| UMLS | **C0040954** |
| NCIT | **C128399** |
| SNOMED CT | **3752003** |
| GARD | 0010720 |
| EFO | EFO:0007524 |
| Orphanet | *No Orphanet ID surfaced in Mondo cross-refs or searches (trichuriasis is common, not rare — consistent with absence from Orphanet)* |

**Synonyms / alternative names:** whipworm disease/infection; whipworm; *Trichuris trichiura* infectious disease; trichocephaliasis (older; genus formerly *Trichocephalus*); trichocephalosis ([MeSH D014257](https://meshb.nlm.nih.gov/record/ui?ui=D014257)).

---

## 2. Etiology

**Primary cause — infectious.** The sole cause is ingestion of **embryonated (larvated) eggs of _Trichuris trichiura_** from soil/food/hands contaminated with human feces (fecal–oral, soil-transmitted). Eggs are passed **unembryonated** in stool and require **~15–30 days** in warm, moist, shaded soil to become infective; there is **no person-to-person** direct transmission and no autoinfection in the classic cycle ([CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)). NCBI Taxon: *Trichuris trichiura* = **txid36087**.

**Environmental risk factors** (the dominant drivers):
- **Poverty, inadequate sanitation, open defecation, lack of clean water (WASH deficits)**; use of human feces ("night soil") as fertilizer ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Warm, humid tropical/subtropical climate** with shaded, clay-rich soils favoring egg survival.
- **Age:** highest intensity in **school-age children (5–15 yr)**; worm burden typically peaks in childhood.
- **Behavioral:** geophagia, poor hand hygiene, contact with contaminated soil; consumption of raw vegetables.
- **Aggregation/overdispersion:** worm burden is highly overdispersed — a minority of hosts ("wormy persons") harbor most worms and contribute disproportionately to transmission ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)).

**Host genetic risk/susceptibility (not causal genes).** Predisposition to heavy *T. trichiura* burden is partly heritable and aggregates in families/households. Human candidate loci reported include the **TNF** promoter region and the chromosome **9q31–q34 / 18p11** linkage regions for *T. trichiura* burden (human genetic-epidemiology literature; I could not retrieve a specific PMID this session, so treat as a pointer, not a verified claim). The mouse model firmly shows host genetics control outcome: resistance vs. chronic susceptibility to *T. muris* maps to **MHC H-2** haplotype and **Th2 vs. Th1** polarization ([Yousefi et al., Pathogens 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).

**Protective factors.** **Robust type-2 (Th2) immunity** (IL-4/IL-5/IL-9/IL-13) promotes worm expulsion (see §6); a **Th1/IFN-γ–skewed** response predisposes to chronic infection in the mouse model ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)). Population-level protection comes from **sanitation, clean water, footwear is irrelevant** (unlike hookworm) but **handwashing, treating/avoiding contaminated produce**, and **periodic deworming** reduce intensity ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)). No validated protective human germline variant is established.

**Gene–environment interaction.** Outcome reflects interaction of **host immune genotype × infecting dose/chronicity × gut microbiota × nutrition**. In *T. muris*, **egg hatching requires gut bacteria** (type-1 fimbriae of *E. coli* and others trigger hatching), and the host microbiome/diet modulates both hatching and the immune set-point — a concrete GxE/host-microbe interaction ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).

---

## 3. Phenotypes

Clinical severity is **worm-burden-dependent**: most light infections are asymptomatic; morbidity concentrates in heavy infections in children ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); [CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/)). Suggested HPO terms are given per phenotype.

| Phenotype | Type | Onset / course / frequency | Suggested HPO |
|---|---|---|---|
| **Asymptomatic infection** | — | Most infections (light burden); chronic | — |
| **Chronic diarrhea / mucoid, bloody diarrhea (dysentery)** | symptom/sign | Childhood; chronic, in heavy infection | **HP:0002014** Diarrhea; **HP:0025318** Hematochezia/Blood in stool |
| **Abdominal pain / tenesmus** | symptom | Chronic | **HP:0002027** Abdominal pain; **HP:0025063** Tenesmus (if available) |
| **Rectal prolapse** | clinical sign | Children with very high burdens (TDS); striking | **HP:0010450** Rectal prolapse |
| **Iron-deficiency anemia** | lab abnormality | Chronic heavy infection; from mucosal blood loss | **HP:0001891** Iron deficiency anemia; **HP:0001903** Anemia |
| **Growth retardation / stunting / wasting** | sign | Childhood; chronic | **HP:0001510** Growth delay; **HP:0004322** Short stature; **HP:0001824** Weight loss |
| **Finger clubbing** | sign | Chronic severe TDS | **HP:0001217** Clubbing of fingers |
| **Eosinophilia** | lab abnormality | Variable, often mild | **HP:0001880** Eosinophilia |
| **Cognitive/educational impairment** | behavioral/functional | Childhood; may partly reverse with treatment | **HP:0001263** Global developmental delay / **HP:0100543** Cognitive impairment |
| **Colitis / colonic inflammation** | pathologic sign | Chronic heavy | **HP:0002583** Colitis |

**Trichuris Dysentery Syndrome (TDS)** is the characteristic severe phenotype: chronic bloody/mucoid dysentery, rectal prolapse, anemia, growth stunting, and finger clubbing in children with very heavy worm burdens; proposed mechanism of stunting includes chronic mucosal inflammation with **reduced IGF-1 and elevated TNF-α**, partially reversible with repeated anthelmintic treatment ± iron ([Cooper & Bundy / Stephenson, *Parasitology* review "The public health significance of Trichuris trichiura"](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669); PMID not retrieved this session — treat as review-level). A hospitalized-children case series (Honduras, 2010–2012) documented growth retardation, severe anemia, eosinophilia, and severe malnutrition ([Asian Pac J Trop Biomed 2015, via DOAJ](https://doaj.org/article/979cb17953104aa28267eb7845ecaa0b)).

**Quality-of-life impact.** Chronic trichuriasis contributes to the STH disability burden chiefly through **anemia, chronic abdominal symptoms, undernutrition, and impaired child cognition/school performance**; quantified as DALYs at the disease level (see §9/§11). I did not retrieve disease-specific EQ-5D/SF-36 data for trichuriasis alone.

---

## 4. Genetic / Molecular Information (of the parasite and host)

**No human causal gene.** This is a parasitic infection; there is no OMIM gene entry.

**Parasite genome.** High-quality reference genomes for *T. trichiura* (human whipworm) and *T. muris* (mouse whipworm) were published by **Foth et al., Nature Genetics 2014;46(7):693–700, "Whipworm genome and dual-species transcriptome analyses provide molecular insights into an intimate host-parasite interaction," doi:10.1038/ng.3010** (PMID not retrieved this session; available at [PMC5012510 / LSTM archive](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf)). The *T. muris* assembly is **~85 Mb**. The study characterized the transcriptome of the **stichosome**, the whipworm-specific secretory organ composed of stichocytes that bathe the anterior "whip" embedded in host epithelium, and identified families of secreted molecules mediating the intimate host–parasite interface. A companion *T. suis* paper (Jex et al., same issue) highlighted expansions of **chymotrypsin-like serine proteases** implicated in invasion/immunomodulation.

**Drug-resistance-relevant parasite loci.** Benzimidazole resistance in nematodes is canonically linked to **β-tubulin isotype-1 SNPs (codons 167, 198, 200)**. In *T. trichiura* from Mozambique, deep-amplicon sequencing of the complete β-tubulin gene before/after albendazole found **no association with the canonical resistance SNPs**, suggesting resistance/low-efficacy markers likely lie outside β-tubulin ([Gandasegui et al., Int J Parasitol Drugs Drug Resist 2024, PMID 39546832](https://pubmed.ncbi.nlm.nih.gov/39546832/)).

**Host (human) genetics.** Susceptibility to heavy infection is a **complex/polygenic** trait with familial aggregation; candidate immune loci (e.g., TNF, cytokine pathway genes) have been proposed but are not established causal variants (I could not verify a specific PMID this session). **Modifier/"determinant of outcome" genes** are best defined in mouse: **H-2 (MHC) haplotype, IL-4/IL-4Rα, IL-13, STAT6** determine resistance vs. chronicity ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).

**Variant classification / allele frequency / somatic vs germline / ACMG:** **Not applicable** — ACMG/ClinVar/gnomAD frameworks do not apply to a transmissible helminth infection.

**Epigenetics / chromosomal abnormalities (human):** **Not applicable** as disease etiology.

---

## 5. Environmental Information

- **Environmental factors:** fecally contaminated **soil** (the defining reservoir), contaminated water and raw produce; warm humid climate; inadequate latrines/sewage ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/); [CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/)). Not a toxin/radiation disease — CTD/EPA frameworks not applicable.
- **Lifestyle/behavioral:** open defecation, geophagia, poor hygiene, night-soil fertilization, barefoot/soil contact and hand-to-mouth behaviors in children ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)).
- **Infectious agent (CHEBI/Taxon):** **_Trichuris trichiura_** (Nematoda; Enoplea; Trichocephalida; Trichuridae), **NCBI:txid36087**; human whipworm. Egg hatching is **bacteria-dependent** in the gut (a required microbial environmental trigger) ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating event → clinical manifestation)

1. **Ingestion of embryonated eggs** (from feces-contaminated soil/food) → eggs reach the small intestine. *(demonstrated; [CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/))*
2. **Gut-bacteria-triggered hatching** in the small intestine **leads to** release of first-stage larvae (bacterial type-1 fimbriae contact triggers hatching — demonstrated in *T. muris*) *([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/))*.
3. Larvae **migrate to the cecum/proximal colon and penetrate the epithelium**, threading their anterior end through intestinal epithelial cells to form an intracellular **"syncytial tunnel,"** **resulting in** an intimate intraepithelial niche; worms mature over ~**1–3 months** to adults *(demonstrated; [Foth et al., Nat Genet 2014, doi:10.1038/ng.3010](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf); [CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/))*.
4. Adult females **begin ovipositing ~60–70 days post-infection**, shedding **~3,000–20,000 eggs/day**, **leading to** continued environmental contamination and the chronic mucosal presence of worms *([CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/))*.
5. The intraepithelial worm and its stichosome secretions **provoke a host mucosal immune response**; the *direction* of this response **determines outcome** (branch point): 
   - **Branch A — Type-2 (Th2) dominant → protection/expulsion.** Antigen presentation drives **IL-4/IL-13 → STAT6** signaling, which **leads to** (i) **goblet-cell hyperplasia and mucin changes** (Muc5ac induction) that impair worm viability and lubricate expulsion, and (ii) **accelerated intestinal epithelial-cell turnover — the "epithelial escalator"** that physically dislodges worms embedded in the epithelium. *(demonstrated in mouse; see below)*
   - **Branch B — Type-1 (Th1/IFN-γ) dominant → chronic infection.** IFN-γ/IL-18-skewed responses **result in** failure to expel, chronic worm persistence, and low-grade colitis *([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/))*.
6. In **heavy/chronic infection**, persistent worms and inflammation **cause** mucosal injury, mucosal/microscopic bleeding and a chronic colitis-like state, **leading to** iron-deficiency anemia (blood/mucosal loss), and — via a chronic inflammatory state (↑TNF-α, ↓IGF-1, *inferred* from clinical correlation) — **protein-energy malnutrition, growth stunting and impaired cognition**; dense colonic worm masses with mucosal edema/straining **lead to rectal prolapse** (the TDS picture) *([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); [*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669))*.

### Detail by category (checklist)

- **Molecular pathways / signaling:** **IL-4Rα → STAT6** type-2 axis is the master regulator of expulsion; **IL-13** is the key effector cytokine driving both goblet-cell Muc5ac and epithelial turnover. **IFN-γ/IL-12/IL-18** (Th1) drives the chronic-susceptible branch ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)). Suggested GO: **GO:0042113** B/T-cell activation context; **GO:0035771** interleukin-4-mediated signaling; **GO:0035772** interleukin-13-mediated signaling; **GO:0001913** (type 2 immune response-related).
- **Cellular processes:** **goblet-cell hyperplasia and mucin hypersecretion**; **accelerated epithelial proliferation/turnover** ("escalator"); chronic **inflammation**. The landmark mechanism: **Cliffe et al., "Accelerated Intestinal Epithelial Cell Turnover: A New Mechanism of Parasite Expulsion," Science 2005;308(5727):1463–1465** (PMID not retrieved this session) showed epithelial cell movement is **IL-13– and CXCL10-regulated** and functions as an "epithelial escalator" expelling *Trichuris*; resistant mice had ~2× the crypt proliferation of susceptible mice ([summarized here](https://m.jci.org/references/scholar/30795/B52); [University of Manchester release](https://www.eurekalert.org/pub_releases/2005-06/uom-pwu061605.php)). GO: **GO:0008283** cell population proliferation; **GO:0006935**→mucus; **GO:0002532** production of molecular mediator of mucosal immunity.
- **Protein dysfunction / effector proteins:** **Muc5ac mucin** is a critical anti-whipworm effector — **Muc5ac-deficient mice fail to expel _T. muris_ despite a strong Th2 response**, and human MUC5AC reduced worm vitality; Muc5ac alters the biochemical properties of the mucus gel ([Hasnain et al., J Exp Med 2011;208(5):893, "Muc5ac: a critical component…"](https://rupress.org/jem/article/208/5/893/41170/Muc5ac-a-critical-component-mediating-the); reviewed in [Sheng & Hasnain, Front Cell Infect Microbiol 2022, PMID 35774401](https://pubmed.ncbi.nlm.nih.gov/35774401/)). **RELMβ** (resistin-like molecule β) is a Th2/IL-13-dependent goblet-cell product induced during infection, with context-dependent roles (dispensable for acute expulsion but promoting Th1 inflammation in chronic infection) (reviewed in [Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).
- **Immune system involvement:** classic **type-2 vs type-1 dichotomy** governing resistance vs chronicity; **eosinophilia, mast cells, IgE, ILC2, Tregs**; worm **stichosome-secreted immunomodulators** skew host immunity ([Foth et al. 2014, doi:10.1038/ng.3010](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf); [Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)). This immunomodulation underpins the "hygiene hypothesis" rationale for using *Trichuris* ova in IBD (see §12).
- **Metabolic/biochemical abnormalities (host):** iron deficiency from chronic blood/mucosal loss; in TDS, chronic inflammation with **reduced IGF-1, elevated TNF-α** proposed as the growth-stunting mechanism ([*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669)).
- **Tissue-damage mechanisms:** direct epithelial penetration/syncytial tunneling, mucosal inflammation, microerosion/bleeding; chronic colitis.
- **Molecular profiling / advanced tech:** **dual-species (host+parasite) transcriptomics** defined the stichosome secretome and the interface ([Foth et al. 2014](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf)); MinION-only de novo assembly of the *T. trichiura* genome has been benchmarked (88.9–97.6% of complete CDS matching polished assemblies; [Herzog et al., iScience 2024, PMID 39211578](https://pubmed.ncbi.nlm.nih.gov/39211578/)). Single-cell/spatial/CRISPR screen data specific to human trichuriasis were not retrieved.

**Cell types (CL) / processes involved:** intestinal **goblet cell (CL:0000160)**, **enterocyte / intestinal epithelial cell (CL:0000584 / CL:0002563 colonic epithelial cell)**, **intestinal stem/transit-amplifying crypt cells**, **eosinophil (CL:0000771)**, **mast cell (CL:0000097)**, **Th2 cell (CL:0000546)**, **ILC2 (CL:0001069)**, **goblet-cell-associated RELMβ+ cells**.

---

## 7. Anatomical Structures Affected

- **Primary organ:** **large intestine — cecum and ascending/proximal colon** (preferred adult-worm site); appendix in heavy infection ([CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/)). UBERON: **UBERON:0001153** cecum; **UBERON:0001156** ascending colon; **UBERON:0000059** large intestine; **UBERON:0001159** rectum (prolapse).
- **Secondary / systemic involvement:** hematologic (anemia; bone-marrow iron depletion), growth/nutritional (systemic protein-energy effects), neurocognitive (childhood cognition), and rectal/anal (prolapse) ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)).
- **Body systems:** **digestive** (primary), **hematologic/immune**, with downstream effects on **growth/endocrine (IGF-1)** and **nervous/cognitive**.
- **Tissue/cell level:** **colonic/cecal epithelium (epithelial tissue)**; worm anterior end tunnels through **surface epithelial cells (syncytial tunnel)**; **goblet cells** and **crypt epithelial/stem cells** are functionally central; mucosal lamina propria immune infiltrate ([Foth et al. 2014](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf); [Cliffe et al., Science 2005](https://m.jci.org/references/scholar/30795/B52)).
- **Subcellular (GO Cellular Component):** mucin granules / secretory vesicles of goblet cells (**GO:0070703** mucin granule-related); apical plasma membrane of enterocytes; the intracellular epithelial niche of the worm.
- **Localization / lateralization:** luminal/mucosal surface of cecum–colon; diffuse along colon in heavy infection; **not lateralized** (bilateral/diffuse colonic).

---

## 8. Temporal Development

- **Onset / incubation:** patent infection (eggs in stool) begins **~60–90 days** after egg ingestion (prepatent period: larvae mature over ~1–3 months; females oviposit at ~60–70 days) ([CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/)). Symptoms (when present) have an **insidious, chronic** onset.
- **Age of first infection:** typically **early childhood**, with intensity peaking in **school-age children** ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)).
- **Course:** **chronic** — adult worms live **~1–5 years**; repeated reinfection in endemic settings sustains infection for years. Light infection is stable/asymptomatic; heavy infection is persistently symptomatic (chronic/relapsing colitis, TDS).
- **Progression & reversibility:** morbidity (anemia, stunting, cognitive deficit) can be **partially reversible** with treatment ± iron, especially the growth/stunting component in TDS ([*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669)).
- **Critical period / window for intervention:** **school-age childhood** is the key window — WHO targets this age group for preventive chemotherapy to avert developmental harm ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).

---

## 9. Inheritance and Population (Epidemiology)

- **Inheritance:** **Not applicable** (infectious). Host susceptibility is **complex/polygenic** with familial aggregation; the parasite reproduces sexually within the host.
- **Global burden:** STH collectively infect **~1.5 billion people (~24% of the world population)** per the WHO fact sheet (18 Jan 2023) ([WHO STH fact sheet](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections)). *T. trichiura* specifically has historically been estimated at **~460 million to ~1 billion** infected (classic estimates ~1,049 million cited in the [*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669)); GBD 2021-based analysis reports **~266.9 million prevalent cases** and **~193.9 thousand DALYs** for trichuriasis (GBD 2021, [via PMC analysis](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12655046/)). WHO-linked analysis reports trichuriasis DALYs falling from **532 (×10³?) in 2000 → 272 in 2010 → ~232 (≈232,000) in 2019** (>56% reduction vs 2000) ([PMC9262172](https://pmc.ncbi.nlm.nih.gov/articles/PMC9262172)). *(Note: GBD figures vary by cycle and diagnostic-sensitivity assumptions; treat exact numbers as estimate ranges.)*
- **Trend:** Between 2005–2015 ascariasis prevalence fell ~10% but **trichuriasis prevalence fell only ~2%** — mass drug administration (MDA) is **substantially less effective against trichuriasis** than ascariasis, especially in sub-Saharan Africa ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Geographic distribution:** **tropical and subtropical** regions — sub-Saharan Africa, South/Southeast Asia, China, Latin America and the Caribbean; co-endemic with other STH ([WHO](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Age distribution:** intensity peaks in **school-age children**; TDS is essentially a **pediatric** syndrome (no adult TDS cases noted in [StatPearls/NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK507843/)).
- **Sex ratio:** roughly equal; exposure-driven rather than sex-linked.
- **Penetrance/expressivity/anticipation/founder effects/consanguinity/carrier frequency:** **Not applicable** (infectious disease).

---

## 10. Diagnostics

- **Gold standard — stool microscopy:** detection of the characteristic **barrel/lemon-shaped eggs with bipolar (polar) plugs (~50–55 × 22–24 µm)** by direct smear or **Kato-Katz thick smear** (also enables egg-count intensity grading = eggs per gram) ([CDC DPDx](https://www.cdc.gov/dpdx/trichuriasis/); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)). Concentration methods (e.g., FLOTAC/Mini-FLOTAC) improve sensitivity for light infections.
- **Molecular:** **PCR / qPCR** on stool detects parasite DNA with higher sensitivity/specificity, increasingly used in research and monitoring ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Endoscopy:** **colonoscopy** can directly visualize adult worms attached to cecal/colonic mucosa (incidental or in heavy infection) — supportive/confirmatory.
- **Laboratory abnormalities (LOINC-type):** **microcytic/hypochromic iron-deficiency anemia**, **peripheral eosinophilia** (often mild), hypoalbuminemia in heavy infection ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); [Honduras series, DOAJ](https://doaj.org/article/979cb17953104aa28267eb7845ecaa0b)).
- **Genetic/omics diagnostics:** **not used for human diagnosis.** Parasite β-tubulin amplicon sequencing is a **research tool for drug-resistance/efficacy monitoring**, not clinical diagnosis ([Gandasegui et al. 2024, PMID 39546832](https://pubmed.ncbi.nlm.nih.gov/39546832/)).
- **Clinical/diagnostic criteria:** diagnosis = compatible clinical picture + egg detection (or endoscopic visualization). ICD-10 **B79** / ICD-11 **1F6G**.
- **Differential diagnosis:** other STH (ascariasis, hookworm), **amebiasis, bacillary dysentery (shigellosis), inflammatory bowel disease, schistosomiasis, other causes of pediatric chronic diarrhea/rectal prolapse** ([StatPearls/NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK507843/)).
- **Screening:** population-level **Kato-Katz prevalence/intensity surveys** underpin WHO MDA decisions (no individual asymptomatic screening program; no newborn/carrier screening — N/A).

---

## 11. Outcome / Prognosis

- **Mortality:** **low; trichuriasis is rarely directly fatal.** Deaths are uncommon and usually relate to severe anemia/malnutrition in heavy pediatric infection or complications; most burden is **morbidity (DALYs), not mortality** ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/); DALY estimates in §9).
- **Morbidity/disability:** chronic **anemia, undernutrition/stunting, impaired cognition and school performance**, chronic colitis; TDS in heavy pediatric infection ([*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Complications:** rectal prolapse, chronic colitis, iron-deficiency anemia, growth/cognitive impairment, rarely appendicitis/colonic obstruction in massive infection.
- **Recovery:** light infections resolve with treatment; **morbidity (growth, anemia) is substantially reversible** with deworming ± iron, though cognitive gains are variable; **reinfection is the rule** in endemic settings without sustained control ([Bethony et al. 2006, PMID 16679166](https://pubmed.ncbi.nlm.nih.gov/16679166/)).
- **Prognostic factors:** **worm burden/intensity** (the key determinant of morbidity and treatment response), host age/nutrition, co-infection, and reinfection pressure. No molecular prognostic biomarkers in clinical use.

---

## 12. Treatment

**Core issue:** *T. trichiura* is the **most drug-refractory** of the STH to standard single-dose benzimidazoles; **novel/combination anthelmintics are needed** ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)). NCIT term examples: **albendazole NCIT:C233**, **mebendazole NCIT:C29053**, **ivermectin NCIT:C61796**.

**Pharmacotherapy (benzimidazoles — first-line MDA):**
- **Albendazole** (single 400 mg dose) and **mebendazole** (single 500 mg, or 100 mg BID ×3 days): mechanism = bind parasite **β-tubulin**, inhibiting microtubule polymerization. **Single-dose cure rates against _T. trichiura_ are poor.** A 2024 meta-analysis found cure rates of **albendazole 50.8%** and **mebendazole 48.15%**, with egg-reduction rates **below 80%** against *T. trichiura* ([Bekele et al., J Epidemiol Glob Health 2024, PMID 38696109](https://pubmed.ncbi.nlm.nih.gov/38696109/)). Multi-day mebendazole is more effective than single dose.

**Combination / newer regimens (strong evidence from Pemba Island RCTs):**
- **Oxantel pamoate + albendazole** markedly outperforms benzimidazole monotherapy. In a double-blind RCT (Pemba, children 6–14 yr), **_T. trichiura_ cure rate 31.2% with oxantel pamoate–albendazole vs 11.8% with mebendazole (P=0.001)**, with egg-reduction rate 96.0% for the combination ([**Speich et al., N Engl J Med 2014;370:610–620, PMID 24521107**](https://www.pubmed.gov/24521107/); DOI 10.1056/NEJMoa1301956).
- **Ivermectin + albendazole** is effective; in a head-to-head trial **ivermectin–albendazole was superior to moxidectin–albendazole** (higher egg-reduction and cure rates) ([Pemba trial, n=536; see summary](https://pmc.ncbi.nlm.nih.gov/articles/PMC9946839)).
- **Moxidectin + albendazole vs albendazole + oxantel pamoate:** non-inferiority trial found similar egg reduction but a clear cure-rate gap — **moxidectin+albendazole 51% (100/197) vs albendazole+oxantel pamoate 83% (166/200)** cure ([Pemba non-inferiority trial, summarized](https://pmc.ncbi.nlm.nih.gov/articles/PMC9946839)) (PMIDs not individually retrieved this session).
- **Modeling (correcting for diagnostic error):** a Bayesian transmission model across 7 trials found **true cure rates are lower than published**; **albendazole + pyrantel pamoate + oxantel pamoate had the highest cure rate (~79%)**, and **albendazole + oxantel pamoate the highest egg-reduction rate (~97%), cure ~69%** ([Grolimund et al., Sci Rep 2024, PMID 39384803](https://pubmed.ncbi.nlm.nih.gov/39384803/)).

**Pharmacogenomics:** N/A for the human host; **parasite β-tubulin genotyping** is the analogous "resistance pharmacogenetics," though canonical SNPs were **not** associated with efficacy in *T. trichiura* ([Gandasegui et al. 2024, PMID 39546832](https://pubmed.ncbi.nlm.nih.gov/39546832/)).

**Advanced therapeutics / vaccines:** No licensed human vaccine; **vaccine development is an active research area** ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/); and the [Cambridge review "Advances in vaccine development for human trichuriasis"](https://www.cambridge.org/core/journals/parasitology/article/advances-in-vaccine-development-for-human-trichuriasis/BC69C1FCD75C44CE0839BF78BF31AF4F)). Gene/cell/RNA therapies: **N/A**.

**Supportive care:** iron supplementation and nutritional rehabilitation for anemia/stunting; manual reduction of rectal prolapse (which typically resolves after deworming) ([*Parasitology* review](https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669)).

**Adverse events:** benzimidazoles/oxantel combinations are generally well tolerated; mild, transient AEs (e.g., ~30.9% in the Speich trial, mostly mild) ([Speich et al. 2014, PMID 24521107](https://www.pubmed.gov/24521107/)).

**Treatment strategy / personalized approach:** WHO MDA uses albendazole/mebendazole for simplicity, but for *T. trichiura* control, **oxantel-pamoate-containing combinations** are the most efficacious option identified to date ([Speich et al. 2014, PMID 24521107](https://www.pubmed.gov/24521107/); [Grolimund et al. 2024, PMID 39384803](https://pubmed.ncbi.nlm.nih.gov/39384803/)).

**Note — *Trichuris* as therapy (reverse direction):** Deliberate *Trichuris suis* ova (TSO) administration has been trialed as immunotherapy for IBD. Early open-label work suggested safety/benefit (e.g., [Summers et al. 2003, PMID 14499784](https://pubmed.ncbi.nlm.nih.gov/14499784/); a UC RCT showing improvement in 13/30 (43.3%) TSO vs 4/24 (16.7%) placebo, [Summers et al. 2005, PMID 15825065](https://pubmed.ncbi.nlm.nih.gov/15825065/)), but **larger placebo-controlled trials (e.g., Crohn's TRUST-2) showed no clinically relevant benefit over placebo**, and a 2018 meta-analysis found no significant benefit. This is relevant to trichuriasis *pathophysiology* (immunomodulation) but is a separate therapeutic context.

---

## 13. Prevention

- **Primary prevention:** **WASH** — sanitation/latrine construction, safe excreta disposal, clean water, hand hygiene, washing/cooking produce, and stopping night-soil fertilization; health education ([WHO STH fact sheet](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections); [Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Preventive chemotherapy (MDA):** WHO recommends **periodic deworming of at-risk groups (school-age and preschool children, women of reproductive age) with albendazole/mebendazole** in endemic areas. In 2024, **>883 million children required preventive chemotherapy** for STH ([WHO STH fact sheet](https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections)). **Caveat:** single-drug MDA has **limited efficacy against *T. trichiura*** (see §12), a recognized control gap ([Else et al. 2020, PMID 32467581](https://pubmed.ncbi.nlm.nih.gov/32467581/)).
- **Secondary prevention:** community Kato-Katz surveillance to target MDA; treat heavy-intensity individuals.
- **Tertiary prevention:** iron/nutritional support and repeat deworming to reverse anemia/stunting and prevent recurrent prolapse.
- **Immunization:** **no licensed vaccine** (in research).
- **Public-health/environmental interventions:** integrated STH control combining MDA + WASH + behavior change is most effective.
- **Genetic screening/counseling:** **Not applicable.**

---

## 14. Other Species / Natural Disease

- **Causative agent taxonomy:** *Trichuris trichiura* (**NCBI:txid36087**); genus *Trichuris* (whipworms) infects many mammals host-specifically.
- **Related/natural whipworm diseases in other species:**
  - **_Trichuris muris_** — mouse whipworm (**NCBI:txid70415**); the principal **laboratory model** for human trichuriasis ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/); [Foth et al. 2014](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf)).
  - **_Trichuris suis_** — pig whipworm; close relative of *T. trichiura*, used in TSO immunotherapy research ([Summers et al. 2005, PMID 15825065](https://pubmed.ncbi.nlm.nih.gov/15825065/)).
  - **_Trichuris vulpis_** — dog whipworm (veterinary; canine trichuriasis).
  - **_Trichuris ovis_** — ruminant (sheep/goat) whipworm; Th2-mediated expulsion analogous to *T. muris* ([Ilić et al., Int J Mol Sci 2026, PMID 43028039](https://pubmed.ncbi.nlm.nih.gov/43028039/)).
- **Comparative biology / evolutionary conservation:** the dual-genome *T. trichiura*/*T. muris* project demonstrated **strong conservation of the stichosome secretome and host-interaction biology** across whipworm species, validating cross-species inference ([Foth et al. 2014](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf)).
- **Zoonotic potential:** limited — *T. trichiura* is essentially human-adapted; some evidence of occasional cross-infection with *T. suis* and primate *Trichuris*, but zoonotic transmission is minor relative to human-to-soil-to-human cycling.

---

## 15. Model Organisms

- **Principal model — _Trichuris muris_ in the laboratory mouse** (*Mus musculus*). This is the **gold-standard model of human trichuriasis**, extensively used to dissect mucosal type-2 immunity, worm expulsion, and chronic infection ([Yousefi et al., Pathogens 2021, PMID 34451389 — "Trichuris muris Model: Role in Understanding Intestinal Immune Response, Inflammation and Host Defense"](https://pubmed.ncbi.nlm.nih.gov/34451389/)).
- **Model design / use of host genetics:** different **inbred mouse strains + knockout/transgenic lines** (e.g., **IL-4Rα⁻/⁻, IL-13⁻/⁻, STAT6⁻/⁻, Muc5ac⁻/⁻, RELMβ⁻/⁻**) separate resistant (Th2, expelling) from susceptible (Th1, chronic) phenotypes and define effector mechanisms:
  - **Muc5ac⁻/⁻ mice fail to expel worms** despite strong Th2 responses → established Muc5ac as a required effector ([Hasnain et al., J Exp Med 2011](https://rupress.org/jem/article/208/5/893/41170/Muc5ac-a-critical-component-mediating-the)).
  - **IL-13/CXCL10-driven "epithelial escalator"** demonstrated in mouse strains differing in crypt proliferation ([Cliffe et al., Science 2005](https://m.jci.org/references/scholar/30795/B52)).
  - **RELMβ⁻/⁻** dissected its chronic-phase Th1-promoting role ([Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).
- **Phenotype recapitulation:** *T. muris* reproduces the human **cecal/colonic niche, intraepithelial syncytial tunnel, type-2 immunity, goblet-cell/mucin responses, and chronic colitis**, making it highly faithful for immunobiology and drug screening ([Foth et al. 2014](https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf); [Yousefi et al. 2021, PMID 34451389](https://pubmed.ncbi.nlm.nih.gov/34451389/)).
- **Limitations:** mouse ≠ human in strain-defined immune polarization, microbiome, and the fact that human disease is burden-/reinfection-driven in undernourished children; drug efficacy in mice does not perfectly predict human cure rates.
- **Other models:** *T. suis* in pigs (vaccine/immunotherapy, large-animal); in vitro larval/egg hatching assays (bacteria-dependent hatching); the *T. muris* system also serves anthelmintic drug screening. Cellular/organoid intestinal models are emerging but were not specifically retrieved for trichuriasis.
- **Resources/databases:** parasite genomes via **WormBase ParaSite** (*T. trichiura*, *T. muris*); mouse host alleles via **MGI/IMPC**.

---

## Summary of Key Ontology Term Suggestions

- **Disease:** MONDO:0005996; DOID:1252; ICD-10 B79; ICD-11 1F6G; MeSH D014257; NCIT C128399; SNOMED 3752003.
- **Organism (CHEBI/Taxon):** *Trichuris trichiura* NCBI:txid36087; *T. muris* txid70415.
- **Phenotypes (HPO):** HP:0002014 (diarrhea), HP:0025318 (hematochezia), HP:0010450 (rectal prolapse), HP:0001891/HP:0001903 (iron-deficiency anemia/anemia), HP:0004322/HP:0001510 (short stature/growth delay), HP:0001217 (clubbing), HP:0001880 (eosinophilia), HP:0002583 (colitis), HP:0100543 (cognitive impairment).
- **Anatomy (UBERON):** UBERON:0001153 (cecum), UBERON:0001156 (ascending colon), UBERON:0000059 (large intestine), UBERON:0001159 (rectum).
- **Cells (CL):** CL:0000160 (goblet cell), CL:0000584/CL:0002563 (enterocyte/colonic epithelial cell), CL:0000546 (Th2 cell), CL:0000771 (eosinophil), CL:0000097 (mast cell), CL:0001069 (ILC2).
- **Processes (GO):** GO:0035771/GO:0035772 (IL-4/IL-13 signaling), GO:0008283 (cell proliferation — epithelial escalator), type-2 immune response processes.
- **Treatments (NCIT):** C233 (albendazole), C29053 (mebendazole), C61796 (ivermectin); oxantel pamoate, moxidectin (map in NCIT/ChEBI as available).

---

### Evidence-source legend
**Human clinical/epidemiologic:** Bethony 2006 (PMID 16679166), Else 2020 (PMID 32467581), Speich 2014 (PMID 24521107), Bekele 2024 (PMID 38696109), Grolimund 2024 (PMID 39384803), WHO/GBD, *Parasitology* review, Honduras case series, TSO trials (PMID 14499784, 15825065). **Model organism/in vitro:** Yousefi 2021 (PMID 34451389), Cliffe 2005 (Science; PMID not retrieved), Hasnain 2011 (J Exp Med; PMID not retrieved). **Genomic/computational:** Foth 2014 (Nat Genet; doi:10.1038/ng.3010), Gandasegui 2024 (PMID 39546832), Herzog 2024 (PMID 39211578).

**Caveats / gaps:** (1) PubMed HTML was not directly fetchable; PMIDs I could not independently confirm this session (Cliffe 2005 Science; Foth 2014 Nat Genet; Hasnain 2011 JEM; several Pemba combination-trial PMIDs) are cited by journal/DOI and flagged. (2) Exact GBD prevalence/DALY figures vary by cycle and diagnostic-sensitivity assumptions — ranges given. (3) Human host-susceptibility gene claims (TNF, 9q/18p linkage) are pointers I could not PMID-verify this session and should be re-checked before entry into a knowledge base.

**Sources:**
- https://pubmed.ncbi.nlm.nih.gov/32467581/
- https://pubmed.ncbi.nlm.nih.gov/16679166/
- https://www.pubmed.gov/24521107/
- https://pubmed.ncbi.nlm.nih.gov/34451389/
- https://pubmed.ncbi.nlm.nih.gov/35774401/
- https://pubmed.ncbi.nlm.nih.gov/39384803/
- https://pubmed.ncbi.nlm.nih.gov/38696109/
- https://pubmed.ncbi.nlm.nih.gov/39546832/
- https://pubmed.ncbi.nlm.nih.gov/39211578/
- https://pubmed.ncbi.nlm.nih.gov/14499784/
- https://pubmed.ncbi.nlm.nih.gov/15825065/
- https://www.cdc.gov/dpdx/trichuriasis/
- https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections
- https://archive.lstmed.ac.uk/5148/1/Nature_Genetics_46_693-700.pdf
- https://rupress.org/jem/article/208/5/893/41170/Muc5ac-a-critical-component-mediating-the
- https://m.jci.org/references/scholar/30795/B52
- https://www.cambridge.org/core/journals/parasitology/article/public-health-significance-of-trichuris-trichiura/5654C62D7D9F4A136EE4DA0428365669
- https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0005996/
- https://meshb.nlm.nih.gov/record/ui?ui=D014257
- https://www.ncbi.nlm.nih.gov/books/NBK507843/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9946839

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 5 |
| Off topic | 1 |

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMC:PMC9262172` (3 mentions) - Reduction in DALYs lost due to soil-transmitted helminthiases and schistosomiasis from 2000 to 2019 is parallel to the increase in coverage of the global control programmes.
  - shared terms: human

Weighed against this report's own most characteristic terms: `trichiura`, `infection`, `human`, `trichuris`, `worm`, `trichuriasis`, `chronic`, `anemia`, `disease`, `host`, `bethony`, `heavy`, `children`, `prolapse`, `colonic`, `muris`, `yousefi`, `colitis`, `dpdx`, `rectal`.

All extracted references resolved successfully.
Resolving is not the same as being relevant, though - see the references listed above as possibly off topic.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 40 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 0 |
| Terms whose name was checked | 24 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 7 |
| Terms whose name is worth a second look | 7 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0005996` (6 mentions) - the report calls it "MONDO"; MONDO calls it **trichuriasis**
- `DOID:1252` (2 mentions) - the report calls it "Disease Ontology"; DOID calls it **trichuriasis**
- `EFO:0007524` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_trichuriasis**
- `HP:0025318` (2 mentions) - the report calls it "hematochezia"; HP calls it **Ovarian carcinoma**
- `HP:0010450` (2 mentions) - the report calls it "rectal prolapse"; HP calls it **Esophageal stenosis**
- `HP:0001903` (2 mentions) - the report calls it "iron-deficiency anemia/anemia"; HP calls it **Anemia**
- `UBERON:0001159` (2 mentions) - the report calls it "rectum"; UBERON calls it **sigmoid colon**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:0007524` (obsolete_trichuriasis) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0005996`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001510` (2 mentions) - the report calls it "short stature/growth delay"; HP calls it **Growth delay**
- `HP:0001880` (2 mentions) - the report calls it "eosinophilia"; HP calls it **Increased total eosinophil count**, and lists "Eosinophilia" among its other names
- `GO:0035772` (2 mentions) - the report calls it "IL-4/IL-13 signaling"; GO calls it **interleukin-13-mediated signaling pathway**, and lists "IL-13-mediated signaling pathway" among its other names
- `GO:0008283` (2 mentions) - the report calls it "cell proliferation — epithelial escalator"; GO calls it **cell population proliferation**, and lists "cell proliferation" among its other names
- `CL:0002563` (2 mentions) - the report calls it "enterocyte/colonic epithelial cell"; CL calls it **intestinal epithelial cell**
- `CL:0000546` (2 mentions) - the report calls it "Th2 cell"; CL calls it **T-helper 2 cell**, and lists "Th2 cell" among its other names
- `CL:0001069` (2 mentions) - the report calls it "ILC2"; CL calls it **group 2 innate lymphoid cell**, and lists "ILC2" among its other names