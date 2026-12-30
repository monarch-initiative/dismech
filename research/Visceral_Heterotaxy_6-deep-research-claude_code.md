---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T15:28:49.736905'
end_time: '2026-12-03T15:33:14.682691'
duration_seconds: 264.95
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Visceral Heterotaxy 6
  mondo_id: MONDO:0013887
  category: Mendelian
  causal_genes: CFAP53
  omim_id: OMIM:614779
  synonyms: heterotaxy, visceral, 6, autosomal recessive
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
  total_cost_usd: 1.03902882
  session_id: 9ed63839-5537-4357-b053-65cd46decd1a
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 26
  retrieval_calls: 24
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - DOI:10.1371/journal.pgen.1009232
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 35
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 11
  labels_matching: 0
  labels_mismatched: 8
  mislabelled_terms:
  - term_id: MONDO:0013887
    reported_labels:
    - given in the template
    ontology_label: heterotaxy, visceral, 6, autosomal
  - term_id: HP:0030853
    reported_labels:
    - Perles 2012 proband, aged 14
    ontology_label: Heterotaxy
  - term_id: HP:0001696
    reported_labels:
    - verify
    ontology_label: Situs inversus totalis
  - term_id: HP:0001651
    reported_labels:
    - verify
    ontology_label: Dextrocardia
  - term_id: HP:0001746
    reported_labels:
    - verify
    ontology_label: Asplenia
  - term_id: HP:0001678
    reported_labels:
    - verify
    ontology_label: Atrioventricular block
  - term_id: HP:0000246
    reported_labels:
    - verify
    ontology_label: Sinusitis
  - term_id: HP:0003251
    reported_labels:
    - verify
    ontology_label: Male infertility
  labels_variant: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Visceral Heterotaxy 6
- **MONDO ID:** MONDO:0013887 (if available)
- **Causal gene(s):** CFAP53
- **OMIM:** OMIM:614779
- **Synonyms:** heterotaxy, visceral, 6, autosomal recessive
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Visceral Heterotaxy 6** covering all of the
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

Still gathering sources: next I'm looking up PubMed IDs and further patient reports for CFAP53.

# Visceral Heterotaxy 6 (HTX6; MONDO:0013887; OMIM 614779): Research Report

**Scope and caveats.** Visceral heterotaxy 6 (HTX6) is an autosomal recessive left–right laterality disorder caused by biallelic loss-of-function variants in **CFAP53** (cilia‑ and flagella‑associated protein 53; formerly **CCDC11**; gene MIM 614759). Several sources could not be read in this session:

- The OMIM pages returned HTTP 403.
- PubMed Central (PMC) returned a captcha.
- Direct PubMed and NCBI API calls were not permitted.

The evidence was therefore gathered from web search results, the PLOS Genetics full-text page (Ide et al. 2020), Europe PMC records, and the full text of Mastromoro et al. 2023. That paper is an open-access case report with a literature review. PMIDs 22577226, 25504577 and 33347437 were confirmed in retrieved records. PMIDs 26531781, 26538025, 34124066, 34215651 and 34715025 come from Europe PMC or bibliographic records. Ontology IDs marked "(verify)" are suggestions I did not retrieve here and should be checked before use.

---

## 1. Disease Information

**Overview.** HTX6 is a rare Mendelian laterality disorder. The body's left–right axis is set up incorrectly, giving a spectrum from situs inversus totalis (a complete mirror image of the internal organs) to heterotaxy (situs ambiguus) with complex congenital heart disease. It is caused by biallelic CFAP53 variants. Mastromoro et al. 2023 state: "Biallelic loss-of-function CFAP53 variants are associated with Heterotaxy Visceral 6 (MIM#614779)" ([Mastromoro et al. 2023, J Matern Fetal Neonatal Med 36:2201653, doi:10.1080/14767058.2023.2201653](https://doi.org/10.1080/14767058.2023.2201653)).

Unlike classic primary ciliary dyskinesia (PCD), CFAP53 disease usually spares the respiratory tract. One patient had sinusitis (see §3). Mastromoro et al. note that "CFAP53 has not been associated with respiratory involvement."

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0013887 (given in the template) |
| OMIM (phenotype) | 614779, "Heterotaxy, visceral, 6, autosomal recessive" |
| OMIM (gene) | 614759, CFAP53 (cited in [Gur et al. 2017, Int J Dev Biol 61:267–276](https://ijdb.ehu.eus/article/160442yc)) |
| Orphanet | No HTX6-specific entry retrieved. The parent disorders are heterotaxy and situs inversus totalis; I did not retrieve their ORPHA codes. |
| ICD-10 | Q89.3, situs inversus (from general knowledge, verify) |
| MeSH | Heterotaxy Syndrome; Situs Inversus (verify descriptor IDs) |
| HPO umbrella term | Heterotaxy, HP:0030853. This term is named in Mastromoro et al. 2023. |

**Synonyms.** HTX6; heterotaxy, visceral, 6, autosomal recessive; CCDC11-related laterality disorder; CFAP53-related laterality defect.

**Evidence base.** All human data come from individual patient and family reports (case-level). There are no registries or aggregated cohorts specific to HTX6.

## 2. Etiology

**Causal factors.** The cause is genetic: biallelic germline CFAP53 variants (homozygous or compound heterozygous) that lead to loss of function. The mechanism is immotile or dysmotile cilia in the embryonic left–right organizer (LRO; the node in mammals, Kupffer's vesicle in zebrafish). This disrupts the leftward fluid flow and the downstream left-sided Nodal cascade ([Narasimhan et al. 2015, Hum Mutat 36:307–318, PMID 25504577](https://zfin.org/ZDB-PUB-141217-15); [Ide et al. 2020, PLoS Genet, PMID 33347437](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009232)).

**Genetic risk factors**

- **Consanguinity.** Every early family came from an inbred or consanguineous background. Mastromoro et al.: "Few cases of CFAP53-related disorders are reported… all caused by homozygous variants in inbred families."
- **Arab-Muslim founder populations.** Perles et al. 2012 described an Arab-Muslim family ([PMID 22577226](https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-22577226)). The Bolkier et al. cohort was also Arab-Muslim and found homozygous CFAP53 variants (see §9).
- **Modifier genes.** None have been reported. Phenotypes differ within a family (one sibling with heterotaxy, the other with situs inversus totalis), which fits stochastic randomization of situs rather than proven modifiers.

**Environmental risk and protective factors; gene–environment interactions.** None reported for HTX6. No CTD or GWAS data are specific to this disease. Maternal diabetes and other environmental factors are discussed for heterotaxy in general but have not been studied for CFAP53.

## 3. Phenotypes

The following list combines all case-level phenotypes found in the retrieved literature. About 7 individuals or fetuses with molecular confirmation are reported in the sources reviewed.

| Phenotype | Evidence (patient) | Suggested HPO |
|---|---|---|
| Heterotaxy / situs ambiguus, consistent with right isomerism | Perles 2012 proband, aged 14 | HP:0030853 |
| Situs inversus totalis | Perles 2012 brother; Narasimhan 2015 patient; sibling in Noël 2016 family 1 | HP:0001696 (verify) |
| Dextrocardia | 3 patients in Noël 2016 | HP:0001651 (verify) |
| Asplenia | Noël 2016 family 1 | HP:0001746 (verify) |
| Complete unbalanced atrioventricular canal defect, hypoplastic LV, single atrium, double-outlet right ventricle, transposition of the great arteries with severe pulmonary stenosis, right aortic arch, abnormal systemic venous return, total anomalous pulmonary venous drainage | Perles 2012 proband | AV canal defect HP:0006695; DORV HP:0001719; TGA HP:0001669; pulmonic stenosis HP:0001642; right aortic arch HP:0012020; TAPVR HP:0010773 (all verify) |
| Midline liver; inverted stomach and spleen | Perles 2012 proband | Midline liver HP:0001678 (verify) |
| Situs inversus with azygos continuation of the IVC | Mastromoro 2023 fetus | Azygos continuation of IVC (verify ID) |
| Sinusitis | Narasimhan 2015 patient | HP:0000246 (verify) |
| Male infertility | Mouse only (§15); not reported in humans | HP:0003251 (verify) |

The clinical details in this table come from the review in Mastromoro et al. 2023, which states: "Perles described a 14-year-old with complete unbalanced atrioventricular canal defect, hypoplastic left ventricle and single atrium, double outlet right ventricle, transposition of great arteries with severe pulmonary valve stenosis, right aortic arch, abnormal systemic venous return and total anomalous pulmonary venous drainage, consistent with right isomerism… He also showed midline liver and inverted stomach and spleen. The asymptomatic brother was detected with situs inversus totalis."

**Characteristics**

- **Onset.** Congenital (embryonic). It can be detected prenatally; in Mastromoro 2023 the anomaly was suspected at 12 weeks' gestation and confirmed on echocardiography at 22 weeks 1 day.
- **Severity.** Highly variable, from asymptomatic situs inversus totalis to life-threatening complex congenital heart disease.
- **Course.** The anatomy is static. Morbidity depends on the cardiac lesions.
- **Frequencies.** Too few cases exist to calculate frequencies. Qualitatively, situs inversus totalis and dextrocardia are the most common findings, and complex congenital heart disease occurs in a minority.
- **Respiratory disease.** Usually absent. The newborn in Mastromoro 2023 "did not show respiratory involvement."

**Quality of life.** No HTX6-specific QoL data (EQ-5D, SF-36) were found. The impact depends on the cardiac lesions; situs inversus totalis alone can be asymptomatic.

## 4. Genetic and Molecular Information

**Gene.** CFAP53 (alias CCDC11), on chromosome 18q21 (verify band). The canonical transcript is NM_145020.4 and the protein has 514 amino acids ([Mastromoro 2023](https://doi.org/10.1080/14767058.2023.2201653)). The NCBI Gene ID is probably 220136 and the HGNC ID was not retrieved; both should be verified. The protein is a coiled-coil cytoplasmic and ciliary protein.

**Reported pathogenic variants** (NM_145020.4; nomenclature as given in Mastromoro 2023)

| Variant | Type | Zygosity / origin | Phenotype | Source |
|---|---|---|---|---|
| c.1213+1G>A | Canonical splice donor. The protein made in patient fibroblasts was abnormally small; later work describes skipping of exon 6. | Homozygous; parents and 5 healthy siblings were heterozygous; absent from 112 controls | Heterotaxy with complex CHD; brother with situs inversus totalis | Perles 2012 (PMID 22577226); [Gur 2017](https://ijdb.ehu.eus/article/160442yc) |
| c.121C>T p.(Arg41Ter) | Nonsense | Homozygous | Situs inversus totalis and sinusitis | Narasimhan 2015 (PMID 25504577) |
| c.472A>G p.(Arg158Gly) | Missense | Homozygous | Dextrocardia and asplenia; sibling with situs inversus | Noël 2016 (PMID 26531781) |
| p.(Leu101_Glu125del) | In-frame deletion | Biallelic | Dextrocardia | Noël 2016 |
| c.737_740del p.(Gln246fsTer4), rs759013557 | Frameshift | Compound heterozygous, paternal allele; ACMG Pathogenic (PVS1, PM2, PP3); gnomAD v2.1.1 frequency 0.00000401 | Fetal situs inversus with azygos continuation of the IVC | Mastromoro 2023 |
| c.1282G>T p.(Glu428Ter), rs199505634 | Nonsense near the C-terminus, removing the last 87 amino acids | Compound heterozygous, maternal allele; ACMG Likely Pathogenic (PM3, PM2, PP3); listed as a VUS in ClinVar; gnomAD frequency 0.000272 | Same fetus | Mastromoro 2023 |

GeneCards summarizes ClinVar as holding about 136 CFAP53 variants, with p.Arg41Ter and c.1213+1G>A listed as pathogenic for HTX6 ([GeneCards CFAP53](https://www.genecards.org/cgi-bin/carddisp.pl?gene=CFAP53)).

**Functional consequence.** Loss of function. All variants are germline. No somatic disease, epigenetic mechanism, or chromosomal mechanism has been described. The fetus in Mastromoro 2023 also carried an incidental maternally inherited 15q25.2 microduplication of 559 kb, which was not considered causal.

**Modifier genes.** None established.

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors to HTX6. This is not applicable to the disease.

## 6. Mechanism and Pathophysiology

**Causal chain**

1. **Biallelic CFAP53 loss-of-function variant** results in absent or truncated CFAP53 protein. This is shown for the splice variant, which produced an abnormally small protein in patient fibroblasts (Perles 2012); for the other variants it is inferred from variant class.
2. **CFAP53 is lost from centriolar satellites and the ciliary base**, which impairs ciliogenesis and the delivery of ciliary proteins. Silva et al. showed that Ccdc11 is "a novel centriolar satellite protein essential for ciliogenesis," and that its loss disrupts the organization of satellite proteins and the assembly of primary and motile cilia ([Silva et al. 2016, Mol Biol Cell 27:48–63, PMID 26538025](https://pmc.ncbi.nlm.nih.gov/articles/PMC4694761); cell-line, zebrafish and *Xenopus* data).
3. **At the node (9+0 motile monocilia)**, CFAP53 at the ciliary base normally drives axonemal transport of TTC25 and the outer dynein arms (ODAs). Its loss leads to ODAs missing from node cilia and to **immotile node cilia**. Ide et al.: "node (9+0) cilia of Cfap53 mutants were immotile… CFAP53 at the base of node cilia facilitates axonemal transport of TTC25 and dyneins" ([Ide 2020](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009232); mouse).
4. **Immotile or non-rotating LRO cilia** leave no leftward nodal flow. In zebrafish, cilia rotation in Kupffer's vesicle is strongly impaired ([Narasimhan 2015](https://zfin.org/ZDB-PUB-141217-15); [Noël 2016](https://zfin.org/ZDB-PUB-151105-3)).
5. **Without flow**, the left-sided Nodal cascade fails to switch on in the lateral plate mesoderm (LPM): "Nodal expression was missing in the LPM of Cfap53–/– embryos" (Ide 2020). In zebrafish, asymmetric gene expression becomes randomized (Noël 2016).
6. **Organ situs is then randomized.** The result is situs solitus, situs inversus or heterotaxy. In the mouse, 7 of 14 mutants had situs inversus and 2 of 14 had heterotaxy.
7. **The clinical picture follows:** situs inversus totalis, dextrocardia, isomerism, asplenia, complex CHD and venous anomalies.

**Branch for 9+2 cilia (airway, ependyma, sperm).** In tracheal cilia, CFAP53 runs along the whole axoneme and stabilizes dynein binding to microtubules. Its loss causes an altered beat pattern but motility is preserved. This explains the mild or absent respiratory phenotype in humans (Ide 2020; Narasimhan 2015: "largely dispensable for their structure and motility").

- **Mouse ependyma:** loss leads to hydrocephalus (all 14 of 14 mutant mice, at 3–4 weeks).
- **Sperm:** CFAP53 sits in the manchette and flagellum and works with IFT88 and CCDC42. Its loss leads to defective flagellum and sperm-head formation and male infertility ([Wu et al. 2021, Front Cell Dev Biol, PMID 34124066](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8195676/); mouse).
- **Humans:** whether CFAP53 loss causes hydrocephalus or infertility in people is unknown (inferred only).

**Structural biology.** A cryo-EM model of the bovine respiratory doublet microtubule (48-nm repeat, 3.4 Å resolution; PDB 7RRO) places CFAP53 among the microtubule-associated or inner proteins that help position the ODA docking complex. In zebrafish and mice, knocking out CFAP53 or MNS1 removes ODAs and impairs motility ([Gui et al. 2021, Cell 184:5791–5806, PMID 34715025](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595878)).

**Checklist of other mechanism categories**

- No metabolic, immune, epigenetic, transcriptomic or single-cell disease signatures have been reported.
- Tissue damage is not a primary mechanism; the disease is a developmental patterning defect.
- Interactors reported: TTC25 and axonemal dyneins (Ide 2020); core satellite proteins (Silva 2016); IFT88 and CCDC42 (Wu 2021).

**Suggested GO terms (verify IDs)**

- Biological process: determination of left/right symmetry (GO:0007368); cilium movement involved in determination of left/right asymmetry (GO:0060294); outer dynein arm assembly (GO:0036158); cilium assembly (GO:0060271); nodal signaling pathway (GO:0038092); spermatid development (GO:0007286).
- Cellular component: centriolar satellite (GO:0034451); ciliary basal body (GO:0036064); axoneme (GO:0005930); sperm flagellum (GO:0036126); manchette (GO:0002177).

**Suggested CL terms (verify IDs).** Ciliated cells of the embryonic node or LRO (no confirmed CL ID); ciliated epithelial cell (CL:0000067); ependymal cell (CL:0000065); spermatid (CL:0000018).

## 7. Anatomical Structures Affected

- **Primary site:** the embryonic node / LRO (UBERON "primitive knot," verify ID). This is a transient structure that patterns the whole body.
- **Organs affected:** heart (UBERON:0000948), great vessels and systemic and pulmonary veins (including the IVC and azygos vein), spleen (UBERON:0002106; asplenia), liver (UBERON:0002107; midline liver), stomach, and lungs (lobation follows situs).
- **Body systems:** cardiovascular and digestive. The respiratory system is minimally involved, limited to sinusitis in one patient.
- **Tissue and cell level:** ciliated epithelium of the node; airway multiciliated epithelium (mild phenotype only); ependyma and germ cells in mice.
- **Subcellular level:** centriolar satellites and basal body (in node cilia), and the axoneme (in 9+2 cilia) (Ide 2020; Silva 2016).
- **Lateralization:** the defining feature is reversed or ambiguous left–right asymmetry: mirror-image situs inversus, or isomerism (right isomerism in the Perles proband; left-isomerism-like azygos continuation in the Mastromoro fetus).

## 8. Temporal Development

- **Onset:** congenital. Situs is set during gastrulation and early somitogenesis.
  - In the mouse, LPM Nodal expression is lost at early somite stages (Ide 2020).
  - In zebrafish, Kupffer's vesicle cilia are reduced at the 8–10 somite stage (cited in Mastromoro 2023).
  - The critical window is therefore embryonic, roughly human weeks 3–4 (inferred by analogy).
- **Progression:** the anatomy does not progress. The clinical course is driven by CHD and surgery. There are no stages and no remission.
- **Detection:** the defects can be found on prenatal ultrasound from the first and second trimester (Mastromoro 2023).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive. Perles 2012 showed segregation: the parents and 5 unaffected siblings were heterozygous.
- **Penetrance and expressivity:** laterality is randomized, so the phenotype is variable even within a family. In the mouse, 9 of 14 mutants (64%) had abnormal situs and about 5 of 14 had normal situs, which implies incomplete penetrance of the laterality defect. Ide et al. state the 5 of 14 figure only by subtraction.
- **Anticipation and germline mosaicism:** not reported.
- **Founder effects and consanguinity:** most families were consanguineous or Arab-Muslim. In a WES study of 30 Arab-Muslim probands with laterality defects and CHD, 17 (56.7%) received a molecular diagnosis, and the genes with homozygous pathogenic or likely pathogenic variants included CFAP53 ([Bolkier et al. 2022, J Med Genet 59:691–696, PMID 34215651](https://jmg.bmj.com/content/early/2021/09/03/jmedgenet-2021-107775.info)). The number of CFAP53-positive families in that study was not retrieved.
- **Non-consanguineous cases:** a European (Italian) non-consanguineous fetus with compound heterozygous variants has been reported (Mastromoro 2023).
- **Prevalence:** not known for HTX6. Heterotaxy in general is estimated at about 1 in 10,000 ([MedlinePlus Genetics](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome)), and classic situs ambiguus makes up about 3% of CHD cases ([Eur J Hum Genet 2006 review](https://www.nature.com/articles/5201506)). CFAP53 accounts for a very small fraction.
- **Carrier frequency and sex ratio:** carrier frequency has not been estimated. The gnomAD allele frequency for p.Glu428Ter is 0.000272. Most reported patients are male, but numbers are too small to give a sex ratio.

## 10. Diagnostics

- **Imaging:** fetal and postnatal echocardiography, abdominal ultrasound, and MRI to define situs, cardiac and venous anatomy, and the spleen (Mastromoro 2023 used fetal echocardiography, then postnatal MRI and echocardiography). Asplenia work-up (blood smear for Howell-Jolly bodies, spleen imaging) is standard heterotaxy practice and not specific to HTX6.
- **Genetic testing:**
  - Exome or genome sequencing, or heterotaxy/PCD gene panels that include CFAP53.
  - Bolkier 2022 achieved a 56.7% WES yield in a consanguineous cohort.
  - Mastromoro 2023 ran rapid prenatal trio exome sequencing with a virtual heterotaxy panel (ZIC3, CFC1, DNAH9, FOXJ1, ACVR2B, NODAL, LEFTY2, MMP21, CFAP52, CFAP53, and others). They note that "fetuses with laterality defects are suitable candidates for prenatal exome sequencing."
  - Chromosomal microarray is usually done first to exclude copy-number variants.
- **PCD-type tests:** nasal nitric oxide, high-speed video microscopy and TEM may be normal or near-normal, because 9+2 respiratory cilia stay largely motile (Narasimhan 2015; Ide 2020). Normal results therefore do not exclude CFAP53 disease. This interpretation is inferred from the mechanism; diagnostic-accuracy data were not found.
- **Differential diagnosis:**
  - Other heterotaxy genes: ZIC3 (X-linked), NODAL, CFC1, MMP21, PKD1L1, CIROP, DAND5.
  - PCD genes with situs abnormalities and respiratory disease: DNAH5, DNAH11, CCDC39, LRRC6, and others.
  - Chromosomal heterotaxy.
- **Screening:** no newborn screening. Cascade carrier testing is possible in families with a known variant.

## 11. Outcome and Prognosis

- No HTX6-specific survival data exist.
- Prognosis depends on the cardiac anatomy. Isolated situs inversus totalis can be asymptomatic (the Perles brother). Complex right-isomerism CHD with TAPVR and a functionally single ventricle carries high morbidity and needs staged surgery, according to general heterotaxy literature that I did not retrieve for this report.
- Asplenia confers a risk of serious infection.
- Respiratory prognosis seems favorable compared with PCD (Mastromoro 2023).
- Fertility outcomes in humans are unknown. Male mouse knockouts are infertile (Wu 2021).
- No prognostic biomarkers are known.

## 12. Treatment

There is no disease-specific or molecular therapy. No clinical trials were found. Care is symptomatic and based on the cardiac anatomy, following standard heterotaxy practice; this is extrapolated, as no HTX6-specific guidelines exist.

- **Cardiac surgery:** biventricular repair or single-ventricle (Fontan) palliation as the anatomy requires. Suggested NCIT term: Cardiac Surgical Procedure.
- **Asplenia:** antibiotic prophylaxis and vaccination against encapsulated organisms. Suggested NCIT terms: Antibiotic Prophylaxis; Vaccination.
- **Intestinal malrotation:** surgical evaluation if present. Malrotation is not reported in HTX6 cases but is a recognized heterotaxy risk.
- **Sinus and respiratory symptoms:** symptomatic management.
- **Not available:** pharmacogenomics, gene therapy, ASO or cell therapy.

## 13. Prevention

- **Primary prevention:** genetic counseling for consanguineous couples; carrier testing; preimplantation genetic testing or prenatal diagnosis once the familial variants are known. The recurrence risk for carrier couples is 25%. Mastromoro et al.: "A timely molecular diagnosis plays a fundamental role in genetic counseling… providing recurrence risks, and in predicting possible respiratory complications."
- **Secondary prevention:** fetal ultrasound and echocardiography, followed by rapid prenatal exome sequencing.
- **Tertiary prevention:** preventing asplenia-related infections; cardiology follow-up.
- **Not applicable:** vaccines (other than routine asplenia vaccination), environmental measures, behavioral measures.

## 14. Other Species and Natural Disease

- **OMIA:** no naturally occurring CFAP53 disease in animals was found.
- **Orthologs:** found in mouse (*Cfap53*; *Mus musculus*, NCBITaxon:10090), zebrafish (*cfap53*/*ccdc11*; *Danio rerio*, NCBITaxon:7955), *Xenopus* (NCBITaxon:8355, species used not verified) and cattle (*Bos taurus*, NCBITaxon:9913; protein in the respiratory doublet-microtubule structure, Gui 2021). Ortholog Gene IDs were not retrieved.
- **Conservation:** the role in LRO cilia is conserved across fish, frog and mammals. Narasimhan 2015 concluded that CCDC11 has a "conserved, essential role in the cilia of the vertebrate left-right organizer."
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

| Model | Genetics | Phenotype | Recapitulation and limits | Source |
|---|---|---|---|---|
| Mouse, *Cfap53*⁻/⁻ | Knockouts lacking exon 2 or exons 2–8 | Small at birth; 7/14 situs inversus and 2/14 heterotaxy; no LPM Nodal; immotile node cilia with ODA/TTC25 lost; tracheal and ependymal cilia motile but with altered beating; hydrocephalus in 14/14 at 3–4 weeks; all dead by 6 weeks | Laterality is well recapitulated. Hydrocephalus and lethality are more severe than anything reported in humans. | Ide 2020, PMID 33347437 |
| Mouse, *Cfap53* KO, male fertility | Knockout | Males completely infertile with defective flagellum and head shaping; IFT88 and CCDC42 reduced or mislocalized; females fertile | Human fertility not studied; the authors propose a link to MMAF (multiple morphological abnormalities of the sperm flagella) | Wu 2021, PMID 34124066 |
| Zebrafish, *cfap53* mutant (genome-edited) | Loss of function | Kupffer's vesicle cilia do not rotate; organ laterality defects; randomized asymmetric gene expression; spinal-canal cilia unaffected | Faithful model of the LRO-specific defect | Noël 2016, PMID 26531781 |
| Zebrafish, morphant or deficient | Knockdown | Ccdc11 at basal bodies of Kupffer's vesicle cilia; rotation strongly impaired; only minor pronephric defects | Laterality | Narasimhan 2015 |
| Zebrafish and *Xenopus*; human cell lines | Knockdown and overexpression | Defective ciliogenesis in pronephros and Kupffer's vesicle; *Xenopus* epidermal multiciliated cells defective; centriolar satellite disruption | In vitro and in vivo mechanism | Silva 2016, PMID 26538025 |
| *Xenopus* | Overexpression of full-length or truncated protein, or knockdown | Severe disruption of left–right patterning | Suggests the truncated protein may have dosage or interfering effects (not established) | Gur 2017 |
| Bovine respiratory cilia | Cryo-EM (structural) | Places CFAP53 near the ODA docking complex | Structural context | Gui 2021, PMID 34715025 |

Model resources include MGI (mouse *Cfap53*) and ZFIN (ZDB-PUB-151105-3, ZDB-PUB-141217-15).

---

## Gaps and items to verify

1. **OMIM text and clinical synopsis.** These could not be retrieved; some variant attributions rely on the Mastromoro 2023 review.
2. **Noël 2016 details.** The exact HGVS of the in-frame deletion and the full patient list were not verified.
3. **Bolkier 2022 CFAP53 cases.** The number of CFAP53-positive families and their variants were not retrieved.
4. **Ontology IDs.** HGNC, NCBI Gene, Orphanet, ICD and most HPO/GO/UBERON/CL IDs are suggestions and need checking.
5. **2024–2026 case reports.** None were found; recent literature may have been missed.

## Sources
- [Perles et al. 2012, J Med Genet, PMID 22577226](https://pesquisa.bvsalud.org/bvsms/resource/pt/mdl-22577226)
- [Narasimhan et al. 2015, Hum Mutat, PMID 25504577 (ZFIN record)](https://zfin.org/ZDB-PUB-141217-15)
- [Noël et al. 2016, Hum Mutat, PMID 26531781](https://onlinelibrary.wiley.com/doi/10.1002/humu.22928)
- [Silva et al. 2016, Mol Biol Cell, PMID 26538025](https://pmc.ncbi.nlm.nih.gov/articles/PMC4694761)
- [Gur et al. 2017, Int J Dev Biol](https://ijdb.ehu.eus/article/160442yc)
- [Ide et al. 2020, PLoS Genet, PMID 33347437](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1009232)
- [Wu et al. 2021, Front Cell Dev Biol, PMID 34124066](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8195676/)
- [Gui et al. 2021, Cell, PMID 34715025](https://pmc.ncbi.nlm.nih.gov/articles/PMC8595878)
- [Bolkier et al. 2022, J Med Genet, PMID 34215651](https://jmg.bmj.com/content/early/2021/09/03/jmedgenet-2021-107775.info)
- [Mastromoro et al. 2023, J Matern Fetal Neonatal Med](https://doi.org/10.1080/14767058.2023.2201653)
- [GeneCards CFAP53](https://www.genecards.org/cgi-bin/carddisp.pl?gene=CFAP53)
- [MedlinePlus Genetics: Heterotaxy syndrome](https://medlineplus.gov/genetics/condition/heterotaxy-syndrome)
- [Eur J Hum Genet 2006 heterotaxy review](https://www.nature.com/articles/5201506)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `DOI:10.1371/journal.pgen.1009232` *(abstract only)*: "node (9+0) cilia of Cfap53 mutants were immotile… CFAP53 at the base of node cilia facilitates axonemal transport of TTC25 and dyneins"
  - closest text in source: "Thus, CFAP53 at the base of node cilia facilitates axonemal transport of TTC25 and dyneins, while axonemal CFAP53 in 9+2 cilia stabilizes dynein binding to microtubules"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1080/14767058.2023.2201653`: "Biallelic loss-of-function CFAP53 variants are associated with Heterotaxy Visceral 6 (MIM#614779)"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 35 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 11 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 8 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013887` (2 mentions) - the report calls it "given in the template"; MONDO calls it **heterotaxy, visceral, 6, autosomal**
- `HP:0030853` (2 mentions) - the report calls it "Perles 2012 proband, aged 14"; HP calls it **Heterotaxy**
- `HP:0001696` (1 mention) - the report calls it "verify"; HP calls it **Situs inversus totalis**
- `HP:0001651` (1 mention) - the report calls it "verify"; HP calls it **Dextrocardia**
- `HP:0001746` (1 mention) - the report calls it "verify"; HP calls it **Asplenia**
- `HP:0001678` (1 mention) - the report calls it "verify"; HP calls it **Atrioventricular block**
- `HP:0000246` (1 mention) - the report calls it "verify"; HP calls it **Sinusitis**
- `HP:0003251` (1 mention) - the report calls it "verify"; HP calls it **Male infertility**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0007368` (1 mention) - the report calls it "Biological process: determination of left/right symmetry"; GO calls it **determination of left/right symmetry**
- `GO:0034451` (1 mention) - the report calls it "Cellular component: centriolar satellite"; GO calls it **centriolar satellite**
- `UBERON:0000948` (1 mention) - the report calls it "Organs affected:** heart"; UBERON calls it **heart**, and lists "branchial heart" among its other names