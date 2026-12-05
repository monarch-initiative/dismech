---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-02T18:26:02.896630'
end_time: '2026-12-02T18:38:56.071706'
duration_seconds: 773.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Combined Oxidative Phosphorylation Deficiency 38
  mondo_id: MONDO:0032712
  category: Mendelian
  causal_genes: MRPS14
  omim_id: OMIM:618378
  synonyms: COXPD38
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
  web_search_requests: 2
  num_turns: 18
  total_cost_usd: 2.163450505
  session_id: 547164d1-0c9e-4b81-9c34-67a4f86583ee
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 249
  retrieval_calls: 247
  assistant_text_blocks: 1
citation_count: 14
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 14
  quotes_valid: 9
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:30358850
  - PMID:25503498
  relevance_assessed: 21
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 130
  verified: 120
  not_found: 0
  obsolete: 2
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 35
  labels_matching: 18
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0000732
    reported_labels:
    - Other COXPD subtypes
    ontology_label: combined oxidative phosphorylation deficiency
  - term_id: DOID:0111466
    reported_labels:
    - DOID
    ontology_label: combined oxidative phosphorylation deficiency 38
  - term_id: HP:0008347
    reported_labels:
    - Decreased complex IV activity, muscle (lab/biopsy)
    ontology_label: Decreased activity of mitochondrial complex IV
  - term_id: GO:0005747
    reported_labels:
    - complex IV and complex I cellular components
    ontology_label: obsolete mitochondrial respiratory chain complex I
  - term_id: MONDO:0005045
    reported_labels:
    - Non-mitochondrial HCM
    ontology_label: hypertrophic cardiomyopathy
  labels_variant: 12
  obsolete_terms:
  - term_id: GO:0005751
    ontology_label: obsolete mitochondrial respiratory chain complex IV
    replaced_by: GO:0045277
  - term_id: GO:0005747
    ontology_label: obsolete mitochondrial respiratory chain complex I
    replaced_by: GO:0045271
  unresolvable_prefixes:
  - OMIM
  - GARD
  - MGI
  - RGD
  - SGD
  service_unreachable: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Combined Oxidative Phosphorylation Deficiency 38
- **MONDO ID:** MONDO:0032712 (if available)
- **Causal gene(s):** MRPS14
- **OMIM:** OMIM:618378
- **Synonyms:** COXPD38
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Combined Oxidative Phosphorylation Deficiency 38** covering all of the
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

# Combined Oxidative Phosphorylation Deficiency 38 (COXPD38), caused by MRPS14: research report

**Scope and how sources were handled:** This report covers the MRPS14-related disorder MONDO:0032712 / OMIM:618378. Its causal gene is **MRPS14** (HGNC:14049), which encodes the small-subunit mitoribosomal protein uS14m. The report draws on every MRPS14 case report I could retrieve:

- **Jackson et al. 2019:** one homozygous patient, with functional work in her cells.
- **Otero et al. 2025:** one compound-heterozygous patient, with functional work in his cells.
- **Yadav et al. 2025:** one patient whose diagnosis is stated as "COXPD-38" but whose variant is not reported.

The supporting databases were Mondo/OLS, MedGen, ClinVar, ClinGen, PanelApp, UniProt, HGNC, MGI, IMPC, Alliance, Ensembl and ClinicalTrials.gov.

- **Blocked sources:** OMIM pages (HTTP 403), Orphanet (bot challenge), NCBI Gene (CAPTCHA), SGD and DepMap could not be read. OMIM-derived content is shown here only as relayed by UniProt, MedGen and ClinVar.
- **Quotations:** the abstracts of the Jackson and Otero papers could only be quoted in part. Quotes below come from abstracts or full texts as retrieved.
- **Evidence types** are labelled: [Human-clinical], [In vitro], [Computational], [Database].

---

## 1. Disease Information

**Overview.** COXPD38 is an ultra-rare autosomal recessive mitochondrial translation disorder. It is caused by biallelic variants in **MRPS14**, a nuclear gene encoding the uS14m protein of the 28S small subunit of the mitochondrial ribosome.

- **UniProt definition (from OMIM):** "an autosomal recessive disorder due to mitochondrial dysfunction and characterized by perinatal hypertrophic cardiomyopathy, growth retardation, muscle hypotonia, elevated lactate, dysmorphy and intellectual disability" (UniProt O60783, https://rest.uniprot.org/uniprotkb/O60783.txt) [Database].
- **Updated MedGen definition:** after the 2025 report, the MedGen record (UID 1682102, paraphrasing current OMIM text) describes motor and language delay, raised serum lactate and alanine, and neuroimaging consistent with Leigh syndrome [Database].
- **Clinical range:** the condition is a variable, early-onset, multisystem OXPHOS disorder. It runs from fetal/perinatal hypertrophic cardiomyopathy (HCM) with lactic acidosis (Jackson et al. 2019, PMID 30358850) to childhood-onset Leigh-like encephalopathy without cardiomyopathy (Otero et al. 2025, PMID 40317698).

**Key identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0032712, "combined oxidative phosphorylation deficiency 38"; parent MONDO:0000732 "combined oxidative phosphorylation deficiency"; no Mondo text definition | OLS4 API |
| OMIM (phenotype) | 618378 | Mondo xref, UniProt |
| OMIM (gene) | 611978 (allelic variants .0002 = D37N and .0003 = N60D, per ClinVar OMIM-derived records) | HGNC, ClinVar |
| MedGen / UMLS | MedGen UID 1682102; CUI C5193064 | NCBI E-utilities, Mondo xref |
| DOID | DOID:0111466 | Mondo xref, MGI |
| GARD | GARD:0025726 (as listed in the Mondo xref) | Mondo xref |
| GTR | GTRT000041572 (listed in the MedGen record) | MedGen |
| Orphanet | Not retrieved (site blocked); no Orphanet xref on the Mondo term | — |
| ICD-10 / ICD-11 / MeSH | No disease-specific code on the Mondo term; not retrieved elsewhere | — |
| ClinGen umbrella disease | MRPS14 is curated against "mitochondrial disease" MONDO:0044970 | ClinGen |

**Synonyms:** COXPD38 (Mondo related synonym). Other names in the literature are "COXPD-38" and "Combined oxidative phosphorylation defect type 38" (Yadav et al. 2025, PMID 40018422), and "MRPS14-related disorder" (Otero et al. 2025). ClinGen's curator note says that "combined oxidative phosphorylation deficiency" followed by a number is not used in mitochondrial medicine; ClinGen lumps such entries under "primary mitochondrial disease".

**Data provenance:** All knowledge comes from **individual patient case reports**: two molecularly characterised patients plus one report without variant data. Aggregated databases (OMIM, MedGen/HPO, ClinVar) derive from these reports. There are no registries, EHR cohorts or natural-history studies.

---

## 2. Etiology

**Causal factors.** The cause is genetic: biallelic germline **missense** variants in MRPS14 (1q25.1).

- **Variant classes:** only missense variants have been reported as disease-causing. These are homozygous p.(Arg108Cys) (PMID 30358850) and compound heterozygous p.(Asp37Asn) with p.(Asn60Asp) (PMID 40317698) [Human-clinical].
- **Mechanism:** impaired mitochondrial translation, leading to combined OXPHOS deficiency (see §6).

**Genetic risk factors**
- Being born to two carrier parents. The first family was consanguineous: "distantly related Turkish parents" (Jackson 2019). The second was non-consanguineous: "unrelated and seemingly unaffected" parents of Vietnamese and Belgian/German descent (Otero 2025, PMC12343306).
- No susceptibility loci, GWAS signals or modifier genes have been reported.

**Environmental risk factors:** None causal. Intercurrent **fever and viral infections** triggered acute deterioration with lactic acidosis in the index patient (Jackson 2019) [Human-clinical].

**Protective factors:** None identified. Protective variants and environmental protective factors are not reported.

**Gene–environment interaction:** The only documented interaction is metabolic decompensation during febrile and viral illness in a patient with reduced OXPHOS capacity (PMID 30358850). Nothing has been reported for this gene in CTD or other GxE resources; CTD was not queried.

---

## 3. Phenotypes

**Cohort basis:**

- **Patient A (Jackson 2019, PMID 30358850):** female, homozygous R108C, followed to 5 years.
- **Patient B (Otero 2025, PMID 40317698):** male, D37N/N60D, followed to 8 years.
- **Patient C (Yadav 2025, PMID 40018422):** female, 9 months at presentation. Diagnosis was by WES but **no variant was reported**, so attribution to MRPS14 is unverified.
- **Affected fetal sibling of A:** female fetus terminated at 24 weeks with "severe hypertrophic non-compaction cardiomyopathy and intrauterine growth retardation". The sibling's genotype was not reported in the text I read.

Frequencies below are counted over the **2 molecularly confirmed patients (A, B)**, with Patient C noted separately. HPO IDs were checked against OLS4 or taken from the MedGen record for COXPD38.

| Phenotype (type) | HPO | A | B | C | Onset / course | Source |
|---|---|---|---|---|---|---|
| Increased circulating lactate / lactic acidosis (lab) | HP:0002151 / HP:0003128 | + (5–7 mmol/L; worse with fever) | + (31.4, ref 9–16) | + (11.2) | Neonatal–childhood; episodic worsening | PMIDs 30358850, 40317698, 40018422 |
| Hyperalaninemia (lab) | HP:0003348 | + | + (551, ref 157–481) | NR | — | same |
| Elevated lactate:pyruvate ratio (lab) | HP:0032653 | NR | + (78, ref 10–20) | NR | — | 40317698 |
| Hypertrophic cardiomyopathy (sign) | HP:0001639 | + (prenatal ultrasound; moderate LVH) | − (normal cardiac function) | − (normal echo) | Prenatal; regressed by age 5 in A | 30358850, 40317698, 40018422 |
| Left ventricular noncompaction (sign) | HP:0030682 | Fetal sibling only | − | − | Fetal | 30358850 |
| Wolff-Parkinson-White syndrome / ventricular preexcitation | HP:0001716 / HP:0004309 | + (WPW at 4 mo; preexcitation at 5 y) | NR | − | Infancy; persistent | 30358850 |
| Global developmental delay / motor delay | HP:0001263 / HP:0001270 | + | + | + | Infancy–2 y; slow improvement | all three |
| Delayed speech and language development | HP:0000750 | + | + (no language at 2 y; sentences at 8 y) | NR | Childhood | 30358850, 40317698 |
| Intellectual disability / cognitive delay | HP:0001249 | + (cognitive delay) | NR | NR | — | 30358850 |
| Generalized hypotonia | HP:0001290 | + | − (increased tone instead) | NR | Infancy; less prominent at 5 y in A | 30358850 |
| Spasticity, lower limb | HP:0001257 / HP:0002061 | − | + | NR | From 2 y | 40317698 |
| Tip-toe gait | HP:0030051 | − | + | NR | — | 40317698 |
| Basal ganglia (putamen, external capsule) T2/FLAIR lesions, Leigh-like (imaging) | HP:0002134 / HP:0031982 | MRI not reported | + (bilateral posterior putamina, external capsules; "more confluent and vacuolar with time") | NR | Progressive on serial MRI | 40317698 |
| Elevated brain lactate by MRS (imaging) | HP:0012707 | NR | + | NR | — | 40317698 |
| Premature birth | HP:0001622 | + (35 wk) | + (35 wk) | + (34 wk) | Perinatal | all three |
| Intrauterine growth retardation / small for gestational age | HP:0001511 / HP:0001518 | + (1460 g, <3rd centile) | + (weight 4th centile) | 2000 g | Prenatal | 30358850, 40317698 |
| Failure to thrive | HP:0001508 | + | NR | + | Infancy; catch-up from 2 y in A | 30358850, 40018422 |
| Respiratory insufficiency / distress | HP:0002093 / HP:0002098 | + (neonatal NICU) | NICU 2.5 wk (reason NR) | + (needed ventilation) | Neonatal–infancy | all three |
| Fetal anemia | HP:0025716 | − | + (two in utero transfusions) | − | Prenatal | 40317698 |
| Dysmorphic features | various | + hypertelorism (HP:0000316), depressed nasal bridge (HP:0005280), midface hypoplasia (HP:0011800), low-set (HP:0000369) and posteriorly rotated (HP:0000358) ears | + mild prominent glabella (HP:0002057), downslanted palpebral fissures (HP:0000494), prominent upper incisors, deep nasal bridge | − ("no dysmorphic features") | Congenital | all three |
| Decreased complex IV activity, muscle (lab/biopsy) | HP:0008347 | + (44% of control) | NR in main text | NR | — | 30358850 |
| Decreased complex I, III, IV and ATP synthase (fibroblasts) | HP:0011923, HP:0011924, HP:0008347, HP:0011925 | + (BN-PAGE) | COX2 protein reduced | NR | — | 30358850, 40317698 |
| Metabolic acidosis, hyperammonemia, elevated transaminases, hepatic steatosis, anemia | HP:0001942, HP:0001987, HP:0002910, HP:0001397, HP:0001903 | − (ammonia, transaminases normal in A) | NR | + | Infancy | 40018422 (unconfirmed genotype) |

Inheritance HPO: Autosomal recessive inheritance HP:0000007. Onset HPO: Congenital onset (HP:0003577), Neonatal onset (HP:0003623) or Infantile onset (HP:0003593), depending on the patient.

**Parental phenotypes** in family A (heterozygous carriers): the mother had recurrent depressive episodes and two miscarriages (HP:0005268); the father had one episode of rhabdomyolysis (HP:0003201). The authors suggested "a possible partial dominant negative effect" (PMID 30358850). This is speculative and has not been seen in other carriers.

**Quality of life:** No EQ-5D, SF-36 or PROMIS data exist. Functional status from the case reports:

- Patient A at 5 years walks unassisted with a broad-based gait, with language below age norms.
- Patient B at 8 years walks with a walker and speaks in simple sentences.

Both point to persistent motor and communication disability.

---

## 4. Genetic/Molecular Information

**Causal gene:** MRPS14, mitochondrial ribosomal protein S14 (small ribosomal subunit protein uS14m) [Database: HGNC REST, UniProt, MGI].

- **Identifiers:** HGNC:14049; OMIM 611978; NCBI Gene 63931; Ensembl ENSG00000120333; UniProt O60783.
- **Location:** 1q25.1; GRCh38 chr1:175,010,789–175,023,432, minus strand.
- **Reference sequences:** MANE Select NM_022100.3 / NP_071383.1 (ENST00000476371.1).
- **Protein:** 128 aa, 15,139 Da. "Belongs to the universal ribosomal protein uS14 family" (InterPro IPR001209; Pfam PF00253).
- **Aliases:** HSMRPS14, uS14m, MRP-S14, S14mt.

**Pathogenic variants**

| Variant (NM_022100.3) | Type | Zygosity / family | Classification | Population frequency | Functional consequence |
|---|---|---|---|---|---|
| c.322C>T, p.(Arg108Cys), exon 3; rs990763738; GRCh38 1:175014734 G>A | Missense | Homozygous; consanguineous Turkish family; parents heterozygous | ClinVar VCV000625168: **Pathogenic/Likely pathogenic**, criteria provided, multiple submitters, no conflicts (last evaluated 2025-05-24) | Not in ExAC/gnomAD at the time of publication. Ensembl now shows gnomAD exomes AC=1 (AF 6.84×10⁻⁷), gnomAD genomes AC=1 (AF 6.58×10⁻⁶, NFE), TOPMed 3.19×10⁻⁵ | Stable protein, increased about 2-fold; assembles into 28S/55S; global translation defect; rescued by WT cDNA; dominant-negative when overexpressed in control cells (in vitro) |
| c.109G>A, p.(Asp37Asn), exon 2 (maternal) | Missense | Compound heterozygous, in trans | ClinVar VCV004688188 (OMIM 611978.0002): Pathogenic, no assertion criteria | gnomAD v4.1.1: 1/239,348 alleles | Reduced MRPS14 and COX2 protein in fibroblasts; possibly unstable protein (inferred) |
| c.178A>G, p.(Asn60Asp), exon 2 (paternal) | Missense | Compound heterozygous, in trans | ClinVar VCV004688189 (OMIM 611978.0003): Pathogenic, no assertion criteria. A separate ClinVar record, VCV002233697, is a VUS (single submitter, 2022) | gnomAD v4.1.1: 3/250,220 alleles; no homozygotes | As above |

**In silico evidence** [Computational]:
- **R108C:** CADD 8.03. Eight predictors (DANN, GERP, LRT, MetaLR, MetaSVM, MutationAssessor, MutationTaster, PROVEAN) called it pathogenic. Arg108 is "highly conserved" (PMID 30358850).
- **D37N:** PhyloP100way 7.598; EIGEN 0.8682 ("Pathogenic Moderate").
- **N60D:** PhyloP100way 7.814; EIGEN 0.6329 ("Uncertain"). Both residues are conserved across vertebrates and invertebrates (PMID 40317698).

**Germline vs somatic:** All disease variants are germline. No somatic role is described.

**ClinVar landscape for MRPS14** (68 of 102 records read):
- 1 P/LP (R108C)
- 2 OMIM-derived Pathogenic (D37N, N60D)
- 1 conflicting (c.13A>G)
- 45 VUS
- 15 likely benign
- 2 benign/likely benign

There is one nonsense variant, p.Arg41Ter; its classification was not captured. No biallelic loss-of-function patient has been reported.

**Gene-level curation**
- **ClinGen** (Mitochondrial Diseases GCEP): MRPS14 → mitochondrial disease (MONDO:0044970), AR, **Limited**, 06/17/2024. This predates the 2025 Otero report.
- **GenCC:** Limited (2 submissions), Moderate (1).
- **Genomics England PanelApp:** **Amber** (biallelic) on Mitochondrial disorders (panel 112), Possible mitochondrial disorder – nuclear genes (539), Likely inborn error of metabolism (467) and Fetal anomalies (478). The listed phenotype is "?Combined oxidative phosphorylation deficiency 38, OMIM:618378".

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported. ClinVar holds copy-number and region records that overlap MRPS14, but none is linked to COXPD38.

**Gene-function GO terms (UniProt):**
- Cellular component: GO:0005763 mitochondrial small ribosomal subunit; GO:0005761 mitochondrial ribosome; GO:0005743 mitochondrial inner membrane; GO:0005739 mitochondrion.
- Molecular function: GO:0003735 structural constituent of ribosome; GO:0003723 RNA binding.
- Biological process: GO:0032543 mitochondrial translation.

---

## 5. Environmental Information

- **Environmental factors, toxins and radiation:** none known to cause or modify COXPD38. CTD and TOXNET hold no MRPS14-disease data; CTD was not queried directly.
- **Lifestyle factors:** none established. Hypercaloric feeding (five feeds a day) was used to support growth in Patient A (PMID 30358850).
- **Infectious agents:** not causal. Fever and viral infections precipitated metabolic decompensation in Patient A (PMID 30358850). In Patient C, recurrent respiratory distress led to readmission (PMID 40018422).

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic germline missense variants in MRPS14** (R108C homozygous; or D37N/N60D in trans) **lead to** an altered uS14m protein in the 28S mitoribosomal small subunit (SSU). [Human-clinical genetics; PMIDs 30358850, 40317698]
2. **The mechanism branches by allele:**
   - **2a. R108C:** the protein is **stable**. It accumulates about 2-fold and incorporates normally into 28S and 55S particles: "Surprisingly, the mutant uS14m was stable and did not affect assembly of the small ribosomal subunit" (PMID 30358850 abstract). Structural modelling places uS14m "in the mRNA entrance channel on the small ribosomal subunit at the interface with the LSU". There, the Arg108 side chain contacts uS10m (MRPS10) and the 12S rRNA backbone at A579, and a cysteine "would be predicted to disrupt both interactions". This **results in** a functionally defective ribosome during mRNA recruitment or elongation. The structural part is *inferred* from modelling [Computational, In vitro].
   - **2b. D37N/N60D:** steady-state MRPS14 protein is **reduced** in fibroblasts. The authors infer "one or both of this subject's variants produced an unstable protein". Both residues lie "in proximity to the tRNA, mRNA, and mitochondrial initiation factor-2" (PMID 40317698). Instability and any effect on SSU assembly are *inferred*; assembly was not profiled in the main text [In vitro, Computational].
3. **The defective or deficient uS14m results in a global reduction of mitochondrial protein synthesis.** Shown directly for R108C by ³⁵S pulse-labelling: "a general mitochondrial translation defect" (PMID 30358850). For D37N/N60D, this is *inferred* from reduced COX2 levels; translation was not assayed in the main text. Mitochondrial rRNAs (12S, 16S) and mRNAs (ATP8/6) were unchanged, which places the defect at the protein-synthesis step rather than in transcript supply [In vitro].
4. **Reduced synthesis of the 13 mtDNA-encoded OXPHOS subunits (e.g., MT-CO1, MT-CO2) leads to** failed assembly of the multi-origin complexes I, III, IV and V. Complex II, which is entirely nuclear-encoded, is spared. In R108C fibroblasts, BN-PAGE showed complexes I and IV "barely detectable" and complexes III and V "markedly decreased", with complex II unchanged. Muscle complex IV activity was 44% of the control mean (PMID 30358850) [In vitro, Human tissue].
5. **Combined OXPHOS deficiency results in** reduced ADP-dependent (coupled) respiration with unchanged mitochondrial mass (PMID 30358850). This leads to **impaired ATP synthesis**, which is *inferred* from the respiration data.
6. **Reduced respiratory-chain NADH oxidation and ATP supply lead to** a raised cytosolic NADH/NAD⁺ ratio and a shift to glycolysis. Pyruvate is diverted to **lactate** (elevated lactate; L:P ratio 78) and transaminated to **alanine** (hyperalaninemia) (PMIDs 30358850, 40317698). The biochemical link is a standard *inference* from the measured lactate, alanine and L:P values.
7. **Tissue energy failure in high-demand organs causes the clinical manifestations:**
   - **Heart:** cardiomyocyte energy deficiency leads to perinatal or fetal HCM, with LV non-compaction in the fetal sibling, and ventricular pre-excitation/WPW. The pre-excitation is attributed to a lateral accessory bundle (speckle tracking, PMID 30358850). That WPW results from OXPHOS deficiency, rather than coexisting with it, is *not demonstrated*.
   - **Brain (basal ganglia):** energy failure leads to bilateral putaminal and external-capsule lesions that become "more confluent and vacuolar with time" (a Leigh-like pattern) and an MRS lactate peak. Clinically this shows as motor and language delay and lower-limb spasticity (PMID 40317698).
   - **Skeletal muscle:** complex IV deficiency leads to hypotonia and motor delay (PMID 30358850).
   - **Systemic and growth:** IUGR, prematurity and failure to thrive. Placental insufficiency was invoked in Patient A (PMID 30358850).
   - **Episodic:** catabolic stress (fever, viral infection) leads to acute lactic acidosis (PMID 30358850).
8. **Modifying branch, unproven in vivo:** in control fibroblasts, overexpressing R108C "generated a dominant-negative phenotype, reducing MT-CO1 and MT-CO2 abundance" (PMID 30358850). This raises the possibility of mild carrier phenotypes (paternal rhabdomyolysis, maternal miscarriages). It is *speculative*: there is no carrier biochemistry, and the parents' consanguinity means other recessive variants are possible (as noted in PMID 40317698).

**Causality test:** lentiviral wild-type MRPS14 "complemented the steady-state protein levels of MT-CO1 and MT-CO2 and mitochondrial translation" in patient fibroblasts, whereas R108C "failed to rescue the defect" (PMID 30358850) [In vitro]. No rescue experiment was reported in the main text of Otero 2025.

**Mechanistic novelty:** "This is the first reported pathogenic mitoribosomal defect not affecting the assembly or stability of the mitoribosome." The authors propose that uS14m may help recruit **leaderless mitochondrial mRNAs** (PMID 30358850). That proposal is a hypothesis.

### Structural context
- The human mitoribosome structure "reveals 80 extensively interconnected proteins, 36 of which are specific to mitochondria" and "provides a reference for analysis of mutations that cause severe pathologies" (Amunts et al. 2015, PMID 25838379).
- Both patient papers modelled variants on the mitoribosomal initiation complex (PDB 6GAW). The mammalian initiation complex structure was described at 3.2 Å by Kummer et al. 2018 (PMID 30089917): "Mitochondrial translation initiation lacks initiation factor 1". I could not confirm that PDB 6GAW was deposited by that paper.
- uS14m is a **universal (bacterial-origin) uS14 family** protein, not one of the mitochondria-specific supernumerary proteins.

### Checklist categories
- **Pathways:** mitochondrial translation initiation, elongation, termination and mitoribosome quality control (Reactome, as listed in UniProt); oxidative phosphorylation.
- **Protein dysfunction:** loss of function (R108C: functionally defective but stable, with possible partial dominant-negative activity in vitro; D37N/N60D: reduced abundance).
- **Metabolic changes:** lactic acidosis, hyperalaninemia, raised L:P ratio. Hyperammonemia and acidosis appear only in the unconfirmed Patient C.
- **Immune involvement:** none described.
- **Tissue damage:** energy-failure lesions in the basal ganglia (vacuolar change on MRI); cardiomyocyte hypertrophy. Histopathology is not reported.
- **Epigenetics, transcriptomics, proteomics, metabolomics, lipidomics, single-cell, spatial, CRISPR screens:** no disease-specific data. DepMap could not be accessed.

### Suggested GO biological-process terms (OLS-verified)
- GO:0032543 mitochondrial translation
- GO:0070124 mitochondrial translational initiation
- GO:0070125 mitochondrial translational elongation
- GO:0180026 mitochondrial small ribosomal subunit assembly (shown *not* to be disrupted by R108C)
- GO:0033108 mitochondrial respiratory chain complex assembly
- GO:0033617 mitochondrial respiratory chain complex IV assembly
- GO:0006123 mitochondrial electron transport, cytochrome c to oxygen
- GO:0042775 mitochondrial ATP synthesis coupled electron transport
- GO:0006119 oxidative phosphorylation
- GO:0006754 ATP biosynthetic process

Note: GO:0005751 and GO:0005747 (complex IV and complex I cellular components) are obsolete; OLS lists GO:0045277 and GO:0045271 as their replacements.

### Suggested CL terms
- CL:0000746 cardiac muscle cell
- CL:0008002 skeletal muscle fiber
- CL:0000540 neuron
- CL:0000127 astrocyte and CL:0000128 oligodendrocyte (white matter/external capsule; *inferred*)
- CL:0002620 skin fibroblast (the experimental cell type)
- CL:0000057 fibroblast
- CL:0000182 hepatocyte (Patient C only)

---

## 7. Anatomical Structures Affected

**Primary organs and body systems**
- **Heart (cardiovascular):** UBERON:0000948 heart; UBERON:0002084 heart left ventricle; UBERON:0002094 interventricular septum (the HCM site is *inferred*). Conduction system: accessory pathway causing pre-excitation.
- **Brain (nervous system):** UBERON:0000955 brain; UBERON:0001874 putamen (bilateral posterior putamina); UBERON:0004545 external capsule of telencephalon; UBERON:0002420 basal ganglion. Brainstem involvement (UBERON:0002298) was *not* reported.
- **Skeletal muscle (musculoskeletal):** UBERON:0001134 skeletal muscle tissue.

**Secondary and other involvement**
- Craniofacial dysmorphism: UBERON:0001456 face, UBERON:0004089 midface, UBERON:0008340 nasal bridge, UBERON:0001690 ear.
- Growth: prenatal; placenta UBERON:0001987, with placental insufficiency in Patient A.
- Respiratory: neonatal respiratory insufficiency.
- Liver: UBERON:0002107, with steatosis and raised enzymes in Patient C only (unconfirmed genotype).
- Blood: UBERON:0000178, with fetal anemia in Patient B.

**Tissue and cell level:** cardiac muscle, skeletal muscle and neural tissue (see CL terms in §6). The diagnostic tissue is skin fibroblasts (UBERON:0002097 skin of body).

**Subcellular level (GO CC):** GO:0005739 mitochondrion; GO:0005743 mitochondrial inner membrane, where OXPHOS complexes sit and mitoribosomes attach; GO:0005761 mitochondrial ribosome; GO:0005763 mitochondrial small ribosomal subunit.

**Lateralization:** brain lesions were **bilateral but asymmetric**: one focus on the left, two foci on the right (PMID 40317698). The cardiac involvement was a diffuse LV process.

---

## 8. Temporal Development

**Onset**
- **Prenatal/congenital** in family A: HCM on prenatal ultrasound; the fetal sibling had HCM with non-compaction and IUGR at 24 weeks (PMID 30358850).
- **Prenatal anemia, then neurodevelopmental presentation at 2 years**, in Patient B (PMID 40317698).
- **Infantile presentation at 9 months** in Patient C (PMID 40018422).
- The onset pattern is congenital or insidious, with superimposed acute decompensations.

**Progression**
- **Cardiac:** HCM can **regress**. In Patient A, "the cardiomyopathy has completely receded" by age 5, while ECG pre-excitation persisted (PMID 30358850).
- **Neurological:** in Patient B, basal ganglia lesions **progressed** radiologically ("more confluent and vacuolar with time") without clinical regression. The authors state neither subject "has had any developmental regressions" (PMID 40317698).
- **Growth:** catch-up growth from age 2 in Patient A (PMID 30358850).
- **Overall course:** chronic and lifelong, with a stabilising or slowly improving developmental trajectory. Episodic metabolic crises occur with infection.
- **Stages:** no formal staging exists.

**Remission:** cardiac regression in Patient A was spontaneous, not treatment-related; cofactors had "no perceivable positive response".

**Critical periods:**
- **Fetal and perinatal life:** risk of severe cardiomyopathy and fetal loss.
- **Infancy and early childhood:** febrile illness can trigger lactic acidosis.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (UniProt/OMIM, ClinGen AR, PanelApp biallelic). Penetrance appears complete in biallelic individuals (n=2); data are too few to estimate.
- **Expressivity:** highly variable. Cardiac-predominant in Patient A; neurological/Leigh-like in Patient B. This may reflect allele-specific mechanisms (stable dysfunctional protein versus reduced protein) (PMID 40317698).
- **Anticipation, germline mosaicism:** none reported. Anticipation is not expected for missense variants.
- **Consanguinity:** present in family A, absent in family B.
- **Founder effects:** none known.
- **Carrier frequency:** all three known pathogenic alleles are ultra-rare in gnomAD (≤3 alleles each; see §4). No homozygotes in gnomAD v4.1 (PMID 40317698).
- **Prevalence and incidence:** unknown. Three published individuals worldwide (two molecularly confirmed). Orphanet data could not be retrieved.
- **Populations:** Turkish (A); Vietnamese/Belgian-German (B); Patient C was reported by Nepali institutions, but the country is not stated in the paper.
- **Sex ratio:** 2 female : 1 male, or 1:1 among confirmed patients. This is uninformative, and none is expected for an autosomal condition.
- **Age distribution:** all reported individuals are children (9 months to 8 years at last report).

---

## 10. Diagnostics

**Biochemical and metabolic tests**
- Blood lactate and pyruvate with lactate:pyruvate ratio.
- Plasma amino acids (alanine).
- Blood gas, ammonia and liver function tests.
- Acylcarnitines, organic acids and CK were repeatedly normal in Patient A, which helps exclude other inborn errors (PMID 30358850).

**Tissue and cell studies**
- **Muscle biopsy** (NCIT:C51895): spectrophotometric respiratory-chain enzyme activities. Isolated complex IV deficiency (44%) was found in muscle, despite combined deficiency in fibroblasts.
- **Skin biopsy** (NCIT:C51692) for fibroblast culture:
  - BN-PAGE of OXPHOS complexes
  - SDS-PAGE immunoblot (MT-CO1, MT-CO2/COX2, MRPS14)
  - oxygen consumption
  - ³⁵S pulse-chase mitochondrial translation
  - sucrose-gradient mitoribosome profiling
  - lentiviral complementation for confirming variant pathogenicity
  (PMIDs 30358850, 40317698)

**Imaging**
- Brain MRI (NCIT:C16809): T2/FLAIR putaminal and external-capsule hyperintensities.
- MR spectroscopy (NCIT:C16810): lactate peak.
- Prenatal and postnatal echocardiography (NCIT:C16525): HCM.
- 3D speckle tracking.

**Electrophysiology:** ECG (NCIT:C38053) for pre-excitation/WPW. EEG was normal in Patient A.

**Genetic testing**
- **Exome sequencing** (NCIT:C101295): trio exome in Patient B; WES in Patient C. NGS identified the variant in Patient A.
- **Genome sequencing** (NCIT:C101294): an alternative.
- **Gene panels:** MRPS14 is on mitochondrial and metabolic panels (Genomics England panels 112, 539, 467 and 478, rated Amber).
- **mtDNA sequencing and deletion analysis:** used in Patient B to exclude mtDNA disease.
- **Not relevant:** CMA, karyotype, FISH and repeat-expansion testing.
- **Interpreting variants:** functional confirmation in fibroblasts is important, given that ClinGen rated the gene–disease link "Limited" in 2024.

**Omics diagnostics:** no transcriptomic or proteomic diagnostic data have been published. Proteomic or western detection of reduced mtDNA-encoded subunits is supportive.

**Clinical criteria:** no disease-specific criteria. General mitochondrial diagnostic recommendations apply: "Consensus-based recommendations are provided for the diagnosis and treatment of mitochondrial disease" (Parikh et al. 2015, PMID 25503498).

**Differential diagnosis**
- **Other mitoribosomal protein disorders.** Jackson et al. tabulate MRPS2, MRPS7, MRPS16, MRPS22, MRPS23, MRPS34, MRPL3, MRPL12 and MRPL44. Of these, MRPL44 causes infantile cardiomyopathy through a translation defect (PMID 34140213), and MRPL44 and MRPS34 have been linked to Leigh syndrome (PMID 40317698).
- **Other COXPD subtypes** (MONDO:0000732).
- **Leigh syndrome of other genetic causes** (MONDO:0009723).
- **mtDNA disorders.**
- **Non-mitochondrial HCM** (MONDO:0005045), distinguished by the absence of lactic acidosis and multisystem disease.

**Screening:** no newborn screening. Cascade carrier testing of relatives is feasible once familial variants are known.

---

## 11. Outcome/Prognosis

- **Survival:** no survival statistics exist.
  - Patient A: alive at 5 years.
  - Patient B: alive at 8 years.
  - Patient C: outcome not reported; readmitted with "recurrent respiratory distress and persistent metabolic acidosis".
  - **Fetal lethality** is possible: the affected sibling of Patient A was terminated at 24 weeks with severe cardiomyopathy. The authors conclude MRPS14 has the potential to cause lethality in affected fetuses (PMID 30358850).
- **Morbidity and disability:** persistent motor impairment (broad-based gait; walker-dependent), language delay and cognitive delay. Growth is around the 3rd centile at age 5 in Patient A.
- **Complications:** metabolic decompensation during infections; arrhythmia risk from pre-excitation; respiratory failure in infancy (Patient C); progressive basal ganglia lesions.
- **Recovery potential:** HCM can regress completely, and partial developmental catch-up occurs (PMID 30358850).
- **Prognostic factors and biomarkers:** none validated. Fetal or perinatal HCM was the most severe presentation in family A.
- **Quality-of-life instruments:** none applied.

---

## 12. Treatment

**No disease-specific or approved therapy exists.** Management is supportive, following general mitochondrial-disease standards. These standards provide "Consensus-based recommendations ... for the routine care and management of patients" (Parikh et al. 2017, PMID 28749475; Parikh et al. 2015, PMID 25503498).

| Intervention | NCIT | Use and outcome | Source |
|---|---|---|---|
| Levocarnitine | NCIT:C26657 | Patient A: part of a cofactor regimen, "no perceivable positive response". Patient C: 100 mg/kg/day for 6 months, outcome NR | 30358850, 40018422 |
| Riboflavin (incl. riboflavin 5′-phosphate, CHEBI:17621) | NCIT:C808 | Patient A: no response. Patient C: 1 mg/kg/day for 3 months | same |
| Thiamine | NCIT:C874 | Patient A: no response | 30358850 |
| Ascorbic acid (vitamin C) | NCIT:C285 | Patient A: no response | 30358850 |
| Coenzyme Q10 (CHEBI:46245) | NCIT:C916 | Patient A: no response | 30358850 |
| Hypercaloric diet, frequent feeds | NCIT:C15433 (Nutritional Support) | Patient A: five feeds/day; catch-up growth later | 30358850 |
| Sodium bicarbonate (CHEBI:32139) | NCIT:C29457 | Patient C: for metabolic acidosis | 40018422 |
| Mechanical ventilation | NCIT:C70909 | Patient C: respiratory failure | 40018422 |
| Physical / occupational therapy; speech therapy | NCIT:C15302 / NCIT:C121351; no NCIT match found for speech therapy | Implied by motor and language deficits; not reported specifically | — |
| Cardiac and neurological surveillance (echo, ECG, MRI) | NCIT:C16525, C38053, C16809 | Recommended by Otero et al.: cardiac, ophthalmologic, neurologic and neuroimaging follow-up | 40317698 |

- **Evidence on supplements:** the Cochrane review found "there is currently no clear evidence supporting the use of any intervention in mitochondrial disorders" (Pfeffer et al. 2012, PMID 22513923).
- **Pharmacogenomics:** none specific. General mitochondrial-toxic-drug cautions are in the consensus statements, which were not re-quoted here.
- **Advanced therapies:** none. Gene therapy (NCIT:C15238), cell therapy, RNA and targeted therapies have not been studied. In vitro, wild-type MRPS14 cDNA rescue proves the concept that gene replacement corrects the cellular defect (PMID 30358850).
- **Surgery and interventions:**
  - Catheter ablation (NCIT:C100068) for WPW was not reported.
  - Heart transplantation (NCIT:C15246) was not reported; HCM regressed spontaneously in Patient A.
- **Clinical trials:** ClinicalTrials.gov API v2 found **no trials** for MRPS14. The only hit for "combined oxidative phosphorylation deficiency" (NCT02019784, rifaximin in cirrhosis) is a spurious MeSH mapping.
- **Personalized approach:** genotype-directed treatment is not available.

---

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options. For AR inheritance, carrier parents have a 25% recurrence risk per pregnancy. Once familial variants are known, carrier testing, prenatal diagnosis and preimplantation genetic testing are possible. This is general practice; no MRPS14-specific guideline exists, and NCIT terms for PGD and prenatal diagnosis were not found in OLS.
- **Genetic counseling** (NCIT:C15240): recommended for families. Note the fetal-loss history in family A (two miscarriages and one affected fetus).
- **Secondary prevention:** no population screening. Prenatal ultrasound detected fetal HCM in family A, so targeted fetal echocardiography is reasonable in at-risk pregnancies (*inferred*).
- **Tertiary prevention:**
  - Avoid catabolic stress and treat fever and infection early, since acidosis followed febrile and viral illness (PMID 30358850).
  - Serial cardiac (echo/ECG) and neurological/imaging surveillance (PMID 40317698).
  - Nutritional support.
- **Immunization:** no disease-specific data. Standard immunisation per general mitochondrial-care standards (PMID 28749475); not quoted here.
- **Public health and environmental interventions:** not applicable.

---

## 14. Other Species / Natural Disease

- **Natural disease:** no naturally occurring MRPS14-related disease in animals was found in the Europe PMC search. OMIA was not queried in this session.
- **Orthologs** (Alliance of Genome Resources, stringent, high confidence):

| Species (NCBI Taxon) | Gene | ID |
|---|---|---|
| Mouse (*Mus musculus*, 10090) | Mrps14 | MGI:1928141; NCBI Gene 64659; UniProt Q9CR88 (128 aa) |
| Rat (*Rattus norvegicus*, 10116) | Mrps14 | RGD:1309432 |
| Zebrafish (*Danio rerio*, 7955) | mrps14 | ZFIN:ZDB-GENE-060825-75 |
| Fruit fly (*Drosophila melanogaster*, 7227) | mRpS14 | FBgn0044030 (UniProt Q9VWI3, uS14 family) |
| Nematode (*C. elegans*, 6239) | mrps-14 | WBGene00011334 |
| Budding yeast (*S. cerevisiae*, 559292) | MRP2 (YPR166C) | SGD:S000006370; UniProt P10663 |
| *Xenopus laevis* (8355) | mrps14.S | Xenbase:XB-GENE-17345090 |

The NCBI Taxon IDs are standard values and were not re-retrieved in this session.

- **Conservation:** uS14 is a universal ribosomal protein family conserved from bacteria to mitochondria. Yeast MRP2 is a "Component of the mitochondrial ribosome (mitoribosome), a dedicated translation machinery responsible for the synthesis of mitochondrial genome-encoded proteins" (UniProt P10663). The patient residues Arg108, Asp37 and Asn60 are conserved across species (PMIDs 30358850, 40317698).
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

- **Published disease models:** none in any whole organism.
  - **Mouse:** MGI lists 13 Mrps14 alleles (3 targeted, 8 gene-trapped, 2 chemically induced) and 11 IMSR lines, but reports "0 phenotypes from 0 alleles". IMPC has no phenotype or viability records for Mrps14 (numFound = 0). Mouse viability after Mrps14 loss is therefore **unknown**.
  - **Zebrafish, fly, worm, yeast:** no MRPS14-specific disease model papers were found. Yeast null phenotypes from SGD could not be retrieved. A zebrafish model exists for a related gene, MRPS2 (PMID 40360742), but not for MRPS14.
- **Cellular models (main experimental system)** [In vitro]:
  - **Patient fibroblasts:** R108C (PMID 30358850) and D37N/N60D (PMID 40317698).
  - **Lentiviral complementation:** wild-type cDNA rescues; R108C does not.
  - **R108C overexpression in control fibroblasts:** dominant-negative reduction of MT-CO1 and MT-CO2.
  - **siRNA silencing of MRPS14 in cells:** did not lower MT-CO1 steady-state levels (Jackson 2019 supplement, as described in the main text). This suggests that partial knockdown is tolerated better than the missense allele.
- **What the models capture:** translation and OXPHOS defects, mitoribosome assembly and allele mechanism.
- **What they do not capture:** organ-level phenotypes (HCM regression, WPW, basal ganglia lesions), developmental timing, and tissue specificity.
- **Gaps:** no iPSC-cardiomyocyte, neuronal or organoid models have been reported. A conditional heart- or brain-specific Mrps14 knockout or knock-in mouse (for example, an Arg108Cys knock-in) would be the obvious next model; this is a suggestion, not an existing resource.
- **Related functional genomics:** CRISPR knockouts of the 14 supernumerary small-subunit proteins each showed "a unique mitoribosome assembly defect" (Hilander et al. 2024, PMID 39015150). MRPS14 is a universal, not supernumerary, protein and is not named in that abstract.
- **Resources:** MGI (MGI:1928141), IMSR, IMPC, ZFIN, FlyBase, WormBase, SGD, Alliance.

---

## Key evidence and quotations

| Claim | Evidence type | Quote | PMID |
|---|---|---|---|
| R108C uS14m is stable and assembles normally | In vitro | "Surprisingly, the mutant uS14m was stable and did not affect assembly of the small ribosomal subunit" | 30358850 |
| Novel mechanism | In vitro | "This is the first reported pathogenic mitoribosomal defect not affecting the assembly or stability of the mitoribosome." | 30358850 |
| WT rescue | In vitro | "Overexpression of the WT MRPS14 cDNA in the patient's fibroblasts complemented the steady-state protein levels of MT-CO1 and MT-CO2 and mitochondrial translation." | 30358850 |
| Dominant-negative in vitro | In vitro | "generated a dominant-negative phenotype, reducing MT-CO1 and MT-CO2 abundance" | 30358850 |
| Structural location | Computational | "located in the mRNA entrance channel on the small ribosomal subunit at the interface with the LSU" | 30358850 |
| Gene–disease conclusion | Human-clinical | MRPS14 is "a novel gene causing mitochondrial hypertrophic cardiomyopathy with dysmorphic features and neurologic involvement" | 30358850 |
| Cardiac regression | Human-clinical | "the cardiomyopathy has completely receded" | 30358850 |
| Cofactor non-response | Human-clinical | "no perceivable positive response" | 30358850 |
| Second patient | Human-clinical | "We report an additional subject possessing novel compound heterozygous MRPS14 variants (p.Asp37Asn, p.Asn60Asp)." | 40317698 |
| Presentation | Human-clinical | "The subject presented at 2 years with motor and language delays associated with elevated serum lactate/alanine levels." | 40317698 |
| Leigh-like imaging | Human-clinical | "Brain MRI showed a constellation of signal abnormalities consistent with Leigh Syndrome, while MR spectroscopy had an increased lactate peak." | 40317698 |
| Reduced protein | In vitro | "Western blots of fibroblasts showed decreased MRPS14 and COX2 protein levels." | 40317698 |
| Gene function | Database | "MRPS14 (uS14m) is a nuclear-encoded ribosomal protein important for mitochondria-specific translation." | 40317698 |
| Third report (no variant given) | Human-clinical | "The clinical profile of COXPD type 38 remains poorly defined, with only one other case reported." | 40018422 |
| Treatment evidence base | Systematic review | "there is currently no clear evidence supporting the use of any intervention in mitochondrial disorders" | 22513923 |

## References

1. Jackson CB, Huemer M, Bolognini R, … Suomalainen A, Schaller A. A variant in MRPS14 (uS14m) causes perinatal hypertrophic cardiomyopathy with neonatal lactic acidosis, growth retardation, dysmorphic features and neurological involvement. *Hum Mol Genet.* 2019;28(4):639–649. PMID 30358850. doi:10.1093/hmg/ddy374. https://academic.oup.com/hmg/article/28/4/639/5144276
2. Otero MG, Freeman C, … Pierson TM. Compound Heterozygous MRPS14 Variants Associated With Leigh Syndrome. *Ann Clin Transl Neurol.* 2025;12(8):1693–1697. PMID 40317698; PMC12343306. doi:10.1002/acn3.70065. https://pmc.ncbi.nlm.nih.gov/articles/PMC12343306/
3. Yadav BK, Bhattarai CD, … Jha S. Clinical and Genetic Insights Into Combined Oxidative Phosphorylation Defect Type 38. *Clin Case Rep.* 2025;13(3):e70273. PMID 40018422; PMC11865325. doi:10.1002/ccr3.70273. https://pmc.ncbi.nlm.nih.gov/articles/PMC11865325/
4. Amunts A, et al. The structure of the human mitochondrial ribosome. *Science.* 2015;348(6230):95–98. PMID 25838379. doi:10.1126/science.aaa1193
5. Kummer E, et al. Unique features of mammalian mitochondrial translation initiation revealed by cryo-EM. *Nature.* 2018;560:263–267. PMID 30089917. doi:10.1038/s41586-018-0373-y
6. Parikh S, et al. Diagnosis and management of mitochondrial disease: a consensus statement from the Mitochondrial Medicine Society. *Genet Med.* 2015;17(9):689–701. PMID 25503498. doi:10.1038/gim.2014.177
7. Parikh S, et al. Patient care standards for primary mitochondrial disease: a consensus statement from the Mitochondrial Medicine Society. *Genet Med.* 2017;19(12). PMID 28749475. doi:10.1038/gim.2017.107
8. Pfeffer G, Majamaa K, Turnbull DM, Thorburn D, Chinnery PF. Treatment for mitochondrial disorders. *Cochrane Database Syst Rev.* 2012;(4):CD004426. PMID 22513923
9. Hilander T, et al. Supernumerary proteins of the human mitochondrial ribosomal small subunit are integral for assembly and translation. *iScience.* 2024;27(7):110185. PMID 39015150
10. Pathogenic variants in MRPL44 cause infantile cardiomyopathy due to a mitochondrial translation defect. PMID 34140213. https://pubmed.ncbi.nlm.nih.gov/34140213/ (title from search result only)
11. Lopez Sanchez MIG, et al. Human Mitoribosome Biogenesis and Its Emerging Links to Disease. *Int J Mol Sci.* 2021;22(8):3827. PMID 33917098

**Databases accessed (December 2026):**
- Mondo via OLS4: https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032712
- MedGen: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id=1682102
- ClinVar: VCV000625168, VCV004688188, VCV004688189, VCV002233697
- ClinGen: https://search.clinicalgenome.org/kb/genes/HGNC:14049
- Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/api/v1/genes/MRPS14/
- UniProt: https://rest.uniprot.org/uniprotkb/O60783.txt
- HGNC: https://rest.genenames.org/fetch/symbol/MRPS14
- Ensembl: https://rest.ensembl.org/variation/human/rs990763738
- MGI: https://www.informatics.jax.org/marker/MGI:1928141
- IMPC: https://www.mousephenotype.org/data/genes/MGI:1928141
- Alliance: https://www.alliancegenome.org/api/gene/HGNC:14049/orthologs
- ClinicalTrials.gov API v2

**Not retrieved (access blocked):** OMIM 618378 and 611978 full text, Orphanet, NCBI Gene, SGD, DepMap. ICD-10/ICD-11 and MeSH codes for this specific disease were not found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 21 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:30358850` *(abstract only)*: "a possible partial dominant negative effect"
  - Text part not found as substring: 'a possible partial dominant negative effect' (note: only abstract available for PMID:30358850, full text may contain this excerpt)
- `PMID:30358850` *(abstract only)*: "a general mitochondrial translation defect"
  - closest text in source: "In fibroblasts, mitochondrial translation was impaired, and ectopic expression of a wild-type MRPS14 cDNA functionally complemented this defect"
- `PMID:30358850` *(abstract only)*: "generated a dominant-negative phenotype, reducing MT-CO1 and MT-CO2 abundance"
  - Text part not found as substring: 'generated a dominant-negative phenotype, reducing MT-CO1 and MT-CO2 abundance' (note: only abstract available for PMID:30358850, full text may contain this excerpt)
- `PMID:30358850` *(abstract only)*: "failed to rescue the defect"
  - closest text in source: "In fibroblasts, mitochondrial translation was impaired, and ectopic expression of a wild-type MRPS14 cDNA functionally complemented this defect"
- `PMID:25503498` *(abstract only)*: "Consensus-based recommendations ... for the routine care and management of patients"
  - closest text in source: "RESULTS: Consensus-based recommendations are provided for the diagnosis and treatment of mitochondrial disease"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 130 |
| Resolved | 120 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 8 |
| Terms whose name was checked | 35 |
| Terms named correctly | 18 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000732` (2 mentions) - the report calls it "Other COXPD subtypes"; MONDO calls it **combined oxidative phosphorylation deficiency**
- `DOID:0111466` (1 mention) - the report calls it "DOID"; DOID calls it **combined oxidative phosphorylation deficiency 38**
- `HP:0008347` (2 mentions) - the report calls it "Decreased complex IV activity, muscle (lab/biopsy)"; HP calls it **Decreased activity of mitochondrial complex IV**
- `GO:0005747` (1 mention) - the report calls it "complex IV and complex I cellular components"; GO calls it **obsolete mitochondrial respiratory chain complex I**
- `MONDO:0005045` (1 mention) - the report calls it "Non-mitochondrial HCM"; MONDO calls it **hypertrophic cardiomyopathy**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005751` (obsolete mitochondrial respiratory chain complex IV) (1 mention) - replaced by `GO:0045277`
- `GO:0005747` (obsolete mitochondrial respiratory chain complex I) (1 mention) - replaced by `GO:0045271`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003348` (1 mention) - the report calls it "Hyperalaninemia (lab)"; HP calls it **Hyperalaninemia**
- `HP:0032653` (1 mention) - the report calls it "Elevated lactate:pyruvate ratio (lab)"; HP calls it **Elevated lactate:pyruvate ratio**
- `HP:0001639` (1 mention) - the report calls it "Hypertrophic cardiomyopathy (sign)"; HP calls it **Hypertrophic cardiomyopathy**
- `HP:0030682` (1 mention) - the report calls it "Left ventricular noncompaction (sign)"; HP calls it **Left ventricular noncompaction**
- `HP:0001249` (1 mention) - the report calls it "Intellectual disability / cognitive delay"; HP calls it **Intellectual disability**
- `HP:0012707` (1 mention) - the report calls it "Elevated brain lactate by MRS (imaging)"; HP calls it **Elevated brain lactate level by MRS**
- `NCIT:C16809` (1 mention) - the report calls it "Brain MRI"; NCIT calls it **Magnetic Resonance Imaging**, and lists "NMRI" among its other names
- `NCIT:C16525` (2 mentions) - the report calls it "Prenatal and postnatal echocardiography"; NCIT calls it **Echocardiography Test**, and lists "ECHOCARDIOGRAPHY" among its other names
- `NCIT:C101294` (1 mention) - the report calls it "Genome sequencing"; NCIT calls it **Whole Genome Sequencing**
- `MONDO:0009723` (1 mention) - the report calls it "Leigh syndrome of other genetic causes"; MONDO calls it **Leigh syndrome**, and lists "Leigh syndrome spectrum" among its other names
- `NCIT:C285` (1 mention) - the report calls it "Ascorbic acid (vitamin C)"; NCIT calls it **Ascorbic Acid**
- `CHEBI:32139` (1 mention) - the report calls it "Sodium bicarbonate"; CHEBI calls it **sodium hydrogencarbonate**, and lists "Sodium bicarbonate" among its other names

### Terms the ontology service could not be reached for

2 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `UBERON:0002084` (1 mention)
- `UBERON:0001874` (1 mention)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `GARD`, `MGI`, `RGD`, `SGD`.