---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-29T21:38:29.685141'
end_time: '2026-11-29T21:44:20.138206'
duration_seconds: 350.45
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Heterophyiasis
  mondo_id: MONDO:0004662
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Heterophyes infection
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
  web_search_requests: 3
  num_turns: 13
  total_cost_usd: 1.1927943900000004
  session_id: 841afa9e-9c4a-49ed-9048-59af1fd38bf6
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 46
  retrieval_calls: 42
  assistant_text_blocks: 2
citation_count: 4
reference_validation:
  total_references: 24
  verified: 24
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 18
  quotes_valid: 16
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:32095640
  quotes_not_checkable: 1
  relevance_assessed: 24
  on_topic: 17
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 43
  verified: 41
  not_found: 0
  obsolete: 1
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 9
  labels_matching: 1
  labels_mismatched: 6
  mislabelled_terms:
  - term_id: MONDO:0004662
    reported_labels:
    - MONDO
    ontology_label: heterophyiasis
  - term_id: DOID:882
    reported_labels:
    - DOID
    ontology_label: heterophyiasis
  - term_id: NCIT:C128389
    reported_labels:
    - NCIT
    ontology_label: Heterophyiasis
  - term_id: HP:0410290
    reported_labels:
    - dyspepsia; verify the term
    ontology_label: Positive urine norpropoxyphene test
  - term_id: GO:0002606
    reported_labels:
    - verify; intended for mast cell activation
    ontology_label: positive regulation of dendritic cell antigen processing and presentation
  - term_id: GO:0072676
    reported_labels:
    - verify; intended for eosinophil migration
    ontology_label: lymphocyte migration
  labels_variant: 2
  obsolete_terms:
  - term_id: CHEBI:8345
    ontology_label: CHEBI_8345
    replaced_by: CHEBI:29103
  unresolvable_prefixes:
  - Suppl
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Heterophyiasis
- **MONDO ID:** MONDO:0004662 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Heterophyes infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Heterophyiasis** covering all of the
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

Writing a script file instead.

# Heterophyiasis (MONDO:0004662): Disease Characteristics Research Report

**How I read the request:** This report covers heterophyiasis, an intestinal fluke infection caused by *Heterophyes heterophyes* and the closely related *H. nocens*. Because many sources group all heterophyid flukes together, I also use evidence on other heterophyids (*Metagonimus*, *Haplorchis*) where it applies, and I label those cases. **There is no causal human gene.** The cause is a parasite, so MONDO, OMIM and ClinVar record no gene. Sections 4 and 9 treat the genetic fields as not applicable.

**Evidence base and limits:** I retrieved sources through PubMed E-utilities, PMC, EBI OLS (MONDO), CDC DPDx and the Merck Manual. Several key Egyptian treatment papers (Ata 1988, El-Hawy 1988) have no PubMed abstract, so their numbers come from the Chai & Jung 2017 review that cites them. I give a claim without a PMID only when I retrieved it from a named web source.

---

## 1. Disease Information

**Overview.** MONDO defines heterophyiasis as "An infection that is caused by the intestinal fluke Heterophyes heterophyes, which is most commonly found in Asia, the Middle East, and Africa…" (MONDO:0004662, via EBI OLS4).
- Merck Manual: "Heterophyiasis is infection with the intestinal fluke *Heterophyes heterophyes*, which is acquired by eating infected raw or undercooked fish from freshwater or brackish water" ([Merck Manual Professional](https://www.merckmanuals.com/professional/infectious-diseases/trematodes-flukes/heterophyiasis-and-related-trematode-infections)).
- The CDC calls the agent "a minute intestinal fluke" ([CDC DPDx](https://www.cdc.gov/dpdx/heterophyiasis/index.html)).
- Heterophyiasis belongs to the fishborne heterophyid infections. These are caused by "at least 29 species worldwide and belong to 13 genera", with "much more than 7 million infected people" ([Chai & Jung 2017, PMID 32095640](https://pmc.ncbi.nlm.nih.gov/articles/PMC7034020/)).

**Identifiers** (cross-references taken from the MONDO record via OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0004662 |
| DOID | DOID:882 |
| NCIT | NCIT:C128389 |
| SNOMED CT | 22905009 |
| UMLS | C0152071 |
| MedGen | 508869 |
| ICD-9 | 121.6 |
| ICD-11 (foundation URI) | 322536023 |
| ICD-10 | Not in the MONDO record; not verified in this session |
| MeSH | No disease-specific descriptor found; the related organism descriptor is likely Heterophyidae (not verified) |
| OMIM / Orphanet | Not applicable or not found (infectious disease) |

**Synonyms:** Heterophyes infection (exact synonym); "infections, Heterophyes" (related synonym). The literature also uses heterophyidiasis, intestinal heterophyidiasis, and "minute intestinal fluke (MIF)" infection.

**Data source type:** Aggregated disease-level resources (ontologies, reviews, CDC and Merck), plus case reports and field surveys. No EHR-derived data were used.

---

## 2. Etiology

- **Cause:** Infection with the digenean trematode *Heterophyes heterophyes* (and *H. nocens* in East Asia). People are infected by eating metacercariae (the encysted larval stage) in raw, undercooked or salted fish.
  - Chai & Jung 2017: "The source of human infection is ingestion of raw or improperly cooked fish" (PMID 32095640).
  - CDC: "The definitive host becomes infected by ingesting undercooked or salted fish containing metacercariae."
- **Environmental risk factors:**
  - Eating raw or insufficiently processed mullet (*Mugil* spp.), tilapia and gobies in endemic areas, such as Egypt's Nile Delta and lake areas (Lake Manzala, Lake Edku) and Korea's southwestern coast (PMID 32095640).
  - Mullet (*M. cephalus*) from Lake Manzala carries *H. heterophyes* encysted metacercariae (EMC) (Khalefa 2022, PMID 36091276).
  - "Heterophyiasis is a highly endemic disease in the Nile Delta, Egypt" (Mahdy 2024, PMID 39215340).
  - Two Korean *H. nocens* patients had eaten raw mullet (Chai 1984, PMID 12891029).
  - Persistent risky eating behaviour, for example in psychiatric illness, has been linked to multiple fluke infections including *Heterophyes* (PMID 31703657).
- **Host factors:**
  - Symptoms "are more common with heavy infections or in immunocompromised patients" (Merck).
  - Extraintestinal migration occurs "in particular, in immunocompromised patients" (Chai & Jung 2022, PMID 35591777).
- **Genetic risk and protective factors:** None identified. No GWAS, ClinVar or candidate-gene data were found.
- **Protective factors (environmental):**
  - Cooking fish thoroughly.
  - Metacercariae survive "only 1 day in pickled fish dish" (heterophyid data, Sukontason 1998, as cited in PMID 32095640).
  - Gamma irradiation at 200 Gy inactivates metacercariae but is "not feasible in the field" (PMID 32095640).
- **Gene–environment interactions:** No data found.

---

## 3. Phenotypes

Infection is often asymptomatic. Severity depends on worm burden, and disease is generally mild and self-limited.
- Merck: "Infections are frequently asymptomatic."
- For heterophyids generally: "generally mild and transient, unless the patients are heavily infected" (PMID 32095640).
- No quantitative frequencies specific to *Heterophyes* were retrieved.

| Phenotype | Type | Suggested HPO term | Notes and source |
|---|---|---|---|
| Diarrhea | Symptom | HP:0002014 Diarrhea | CDC: "The main symptoms are diarrhea and colicky abdominal pain." |
| Colicky abdominal pain | Symptom | HP:0002027 Abdominal pain | CDC; Merck |
| Anorexia | Symptom | HP:0002039 Anorexia | Merck |
| Nausea | Symptom | HP:0002018 Nausea | Merck |
| Dyspepsia | Symptom | HP:0410290 (dyspepsia; verify the term) | Merck |
| Malabsorption | Sign | HP:0002024 Malabsorption | Merck; PMID 32095640 |
| Weight loss | Sign | HP:0001824 Weight loss | Merck; PMID 32095640 |
| Lethargy | Symptom | HP:0001254 Lethargy | Heterophyid data, PMID 32095640 |
| Eosinophilia | Lab | HP:0001880 Eosinophilia | Merck: "Eosinophilia may be present." 7% eosinophilia in a heavy *Pygidiopsis summa* infection (PMID 32095640) |
| Elevated serum IgE | Lab | HP:0003212 Increased circulating IgE level | "highly elevated IgE levels in serum but not in intestinal contents" (El-Ganayni 1989, PMID 2708855) |
| Myocardial or valvular damage, heart failure (ectopic eggs) | Sign, rare | HP:0001638 Cardiomyopathy; HP:0001635 Congestive heart failure | CDC: "Migration of the eggs to the heart, resulting in potentially fatal myocardial and valvular damage, has been reported from the Philippines." |
| Seizures or epilepsy (eggs in brain) | Sign, rare | HP:0001250 Seizure | "Parasitic epilepsy… due to Heterophyes heterophyes" (Collomb & Bert 1959, PMID 13811314); eggs encapsulated in the brain (PMID 32095640) |
| Spinal cord lesions | Sign, rare | HP:0002143 Abnormality of the spinal cord | Africa et al. 1940, cited in PMID 32095640 |

- **Onset:** Symptoms start "typically about 9 days after ingestion of contaminated fish" (Merck). Disease can occur at any age; schoolchildren are heavily affected in Egypt (88% prevalence at Mataria in 1933).
- **Course:** Acute to subacute and usually self-limited. In experimental *Metagonimus* infection, intestinal histopathology "normalized about 3–4 weeks after infection" (PMID 32095640).
- **Quality of life:** No EQ-5D, SF-36 or other quality-of-life studies were found.

---

## 4. Genetic and Molecular Information

**Not applicable.** No human causal gene, pathogenic variant, modifier gene, epigenetic change or chromosomal abnormality is reported. ClinVar, gnomAD and DECIPHER data do not apply.

**Pathogen molecular markers:** Species are identified with rDNA ITS2/5.8S, 18S and 28S, and mitochondrial *cox1* sequences.
- Nested PCR of 5.8S-ITS2 has been applied to human stools (PMID 40721193).
- *H. heterophyes* was confirmed molecularly in the snail *Melanoides tuberculata* (PMID 43022314).

---

## 5. Environmental Information

- **Infectious agents:**
  - *Heterophyes heterophyes*: NCBI Taxonomy esearch returned ID 1849833 (the record itself was not opened).
  - *Heterophyes nocens*: esearch returned ID 104455 (not opened).
  - Family Heterophyidae.
- **Life cycle** (CDC; PMID 32095640):
  1. Embryonated eggs in feces are eaten by a snail, the first intermediate host. These are *Pirenella conica* in the Middle East, and *Cerithidea cingulata* or *C. fluviatilis* for *H. nocens*. The CDC adds: "Genera *Cerithidia* and *Pironella* are important snail hosts in Asia and the Middle East respectively."
  2. Cercariae released from the snail encyst as metacercariae, "chiefly in the muscle", of fresh or brackish-water fish: *Mugil* spp., *Tilapia* spp. and gobies. *H. nocens* uses *Mugil cephalus*, *Liza menada* and *Acanthogobius flavimanus*.
  3. Mammals or birds eat the fish.
- **Reservoir hosts:** "dogs, cats, wolves, bats, rats, foxes, gulls, pelicans" (PMID 32095640).
- **Lifestyle factors:** Raw, salted or fermented fish dishes are the main lifestyle risk. Smoking, alcohol and exercise have no established role.
- **Environmental contamination:** Infection of Lake Manzala fish has been studied alongside heavy-metal pollution (PMID 36091276), but no causal link to human disease is established.

---

## 6. Mechanism / Pathophysiology

**Causal chain:**
1. A person eats raw or undercooked fish containing metacercariae. This **leads to** excystation of juvenile flukes in the duodenum and jejunum.
   - That excystation occurs is inferred from trematode biology generally; the chemical triggers (bile, digestive enzymes) are not documented in the sources retrieved here.
2. Juvenile and adult flukes (1–2 mm) settle in the middle small intestine, "within the crypt of Lieberkuhn in early stages of infection (by day 2–3 post-infection)" (PMID 32095640). This **results in** mechanical irritation at the attachment site.
3. Attachment and feeding **cause** "mild inflammatory reactions, together with ulcers, irritation, and superficial necrosis of the site of their attachment" (PMID 32095640). Peyer's patches and mesenteric lymph nodes are involved in experimental dogs and cats.
4. Mucosal injury **leads to** villous atrophy and crypt hyperplasia.
   - This was shown in the *Metagonimus* and rodent models; the review says *Heterophyes* histopathology is "essentially the same."
5. Villous atrophy **results in** malabsorption, diarrhea, abdominal pain and weight loss. The link to symptoms is inferred from clinical correlation.
6. **Parallel branch (immune):** Th2-type responses **lead to** mucosal mast cell and goblet cell responses, eosinophilia, and raised serum IgE, IgG and IgM, plus intestinal IgA (PMID 2708855). The worms are then expelled spontaneously.
   - In *H. taichui*-infected rats (a related heterophyid), eosinophils and IgE peaked at day 14 and mast cells at day 21 (PMID 32095640).
   - In mouse models, pro-inflammatory cytokines (IL-1β, TNF-α, MHC-II) rise in the infected intestine (pigeon model, PMID 39215340).
7. **Rare branch (ectopic):** Adults or eggs enter the mucosa, lymphatics or venules. Eggs embolize to the heart (myocardium, mitral valve), brain or spinal cord, which **leads to** granulomatous or encapsulated lesions. These can cause heart failure or seizures.
   - Human evidence comes from autopsy series (Africa et al. 1940, no PMID) and neurological case reports (PMID 13811314).
   - Experimentally, eggs or immature worms were found in the intestinal wall, lymph nodes, liver and spleen "in four of 20 rats" (PMID 32095640).
   - Immunocompromise is a proposed predisposing factor (PMID 35591777).

**Ontology suggestions:**
- **GO processes:** GO:0006954 inflammatory response; GO:0002606 (verify; intended for mast cell activation); GO:0072676 (verify; intended for eosinophil migration); GO:0042092 type 2 immune response; GO:0002381 immunoglobulin production in mucosal tissue (verify the exact term); GO:0050892 intestinal absorption (disrupted).
- **CL cell types:** CL:0000584 enterocyte; CL:0000160 goblet cell; CL:0000097 mast cell; CL:0000771 eosinophil; CL:0000786 plasma cell; CL:0000236 B cell; CL:0000084 T cell.
  - CD3+ T cells and CD79α+ B cells were assessed in a dog heterophyiasis model (PMID 30157335).
- **Omics:** No human transcriptomic, proteomic, metabolomic, single-cell or spatial data were found.

---

## 7. Anatomical Structures Affected

- **Primary site:**
  - Small intestine, mainly the jejunum and middle small intestine: UBERON:0002108 small intestine; UBERON:0002115 jejunum.
  - Crypts of Lieberkühn (UBERON:0001983) and intestinal villi (UBERON:0001213).
- **Secondary sites:**
  - Peyer's patches (UBERON:0001211) and mesenteric lymph nodes (UBERON:0002509), both seen in animal studies.
  - Ectopic (rare): heart and myocardium (UBERON:0002349), mitral valve (UBERON:0002135), brain (UBERON:0000955), spinal cord (UBERON:0002240).
  - Liver and spleen, seen in experimental rats.
- **Body systems:** Digestive system, immune system, and rarely the cardiovascular and nervous systems.
- **Subcellular level:** Not specifically characterized. GO:0005903 brush border is a candidate site of enterocyte injury, but this is inferred.
- **Lateralization:** Not applicable.

---

## 8. Temporal Development

- **Onset:** Acute. Symptoms begin about 9 days after eating infected fish (Merck).
- **Course and duration:** Usually self-limited.
  - Animal studies show spontaneous expulsion of the related *H. taichui* at 9 days in mice, 18 days in chicks and 28 days in rats (PMID 32095640).
  - Human worm lifespan is not documented in the sources retrieved here.
  - Reinfection is common in endemic areas.
- **Remission:** Spontaneous, or induced by praziquantel.
- **Stages:** No formal staging exists.
- **Critical window:** Treating early, before eggs can migrate ectopically, is proposed to reduce complications. Belizario et al. note "decreased chances for complications like heart or brain involvement" (PMID 12041601).

---

## 9. Inheritance and Population

**Inheritance:** Not applicable. Penetrance, anticipation, founder effects and carrier frequency do not apply to an infection.

**Epidemiology** (all from PMID 32095640 unless noted):
- **Global:**
  - About 30 million people are estimated to be infected with *H. heterophyes*.
  - More than 7 million people are infected with heterophyids overall.
  - Fürst et al. estimated that "About 56·2 million people were infected with food-borne trematodes in 2005" (PMID 22108757). That figure covers all food-borne trematodes, not heterophyids alone.
- **Egypt:**
  - 88% of schoolchildren at Mataria (Lake Manzala) in 1933, later falling to 2.5–10%.
  - 33.8% of 2,219 people near Lake Edku.
  - In a meta-analysis of Egyptian children, *H. heterophyes* was a less common parasite at 0.7% (PMID 40495169).
- **Iran (Khuzestan):** 2–24% across 13 villages (heterophyids).
- **Korea (*H. nocens*):** About 50,000 people infected, with 10–40% prevalence in southwestern coastal endemic areas.
- **Japan (*H. nocens*):** 18.5% in Yamaguchi Prefecture (early report). In Harai village, Shizuoka, prevalence fell from 20.7% to 3.4% after control measures.
- **Other countries:** Sporadic reports from Greece, Turkey, Italy, Spain, Tunisia, Yemen, Sri Lanka, Sudan (Merck), China and Taiwan. Merck also lists southeastern Europe.
- **Sex and age:** No specific sex ratio was retrieved. Children and riverside or lakeside fishing communities are heavily affected.

---

## 10. Diagnostics

- **Stool microscopy (the standard method):** "The diagnosis is based on the microscopic identification of eggs in the stool" (CDC).
  - Eggs are yellow-brown, about 30 × 15 µm (Merck).
  - They are "indistinguishable from those of *Metagonimus yokogawai* and resemble those of *Clonorchis* and *Opisthorchis*" (CDC). Laboratories therefore often report them as "small trematode eggs" or "MIF eggs."
  - Light infections (fewer than 100 worms) may test falsely egg-negative (PMID 32095640).
- **Species identification:** Adult worms are recovered after praziquantel and purging. Species are told apart by counting gonotyl rodlets: 70–85 in *H. heterophyes* versus 50–62 in *H. nocens* (PMID 32095640).
- **Serology:** Not routinely available.
  - In experimental dogs, an intradermal test reached "sensitivity and specificity: 100% and 90%" and detected infection sooner than serological tests (Elshazly 2008, PMID 18079065).
  - Serum IgE is raised (PMID 2708855).
- **Molecular methods:**
  - PCR, PCR-RFLP, nested PCR (5.8S-ITS2) and *cox1* or 28S sequencing of stool DNA are available (PMIDs 40721193, 40780503, 36286076).
  - Their status for routine use is "still at an infant stage" (PMID 32095640).
- **Ectopic disease:** Cannot be diagnosed "unless biopsy or necropsy is performed on the affected lesion." The review suggests cardiac ultrasonography combined with serology and molecular tests (PMID 32095640).
- **Blood count:** Eosinophilia is supportive (HP:0001880).
- **Differential diagnosis:**
  - Metagonimiasis, haplorchiasis, clonorchiasis and opisthorchiasis (eggs look alike).
  - Other causes of diarrhea and eosinophilia: strongyloidiasis, echinostomiasis, giardiasis.
  - In the cardiac case, a mixed *Clonorchis*–heterophyid infection was shown; heterophyid DNA was not detected in the heart lesion (Li 2019, PMID 31200659).
- **Genetic testing of the host:** Not applicable.
- **Screening:** Stool surveys (Kato-Katz or formalin–ether concentration) in endemic communities.

---

## 11. Outcome and Prognosis

- **Prognosis:** Generally excellent. The infection is usually mild, and treatment is highly effective (PMID 32095640).
- **Mortality:** Rare. Deaths come from cardiac complications, described as "potentially fatal myocardial and valvular damage" (CDC).
  - Fürst 2012 attributed 7,158 food-borne trematode deaths in 2005 "most from cholangiocarcinoma and cerebral infection" (PMID 22108757). Those deaths are mainly from other trematodes, not *Heterophyes*.
  - No heterophyiasis-specific mortality rate was found.
- **Morbidity:** Malabsorption and weight loss in heavy infections. Cardiac failure and epilepsy in rare ectopic cases.
- **Prognostic factors:** Worm burden, immune status, and ectopic egg migration.
- **Quality-of-life data:** None found.

---

## 12. Treatment

- **Praziquantel (first-line):** NCIT term is Praziquantel (C66463, verify); CHEBI:8345 praziquantel (verify). It is a pyrazinoisoquinoline anthelmintic.
  - **Dose:** "A single oral dose of 10–20 mg/kg is usually satisfactory" (PMID 32095640). Merck gives "praziquantel orally 3 times a day for 1 day" for *H. heterophyes*. Single doses of 20–30 mg/kg and 30–40 mg/kg have been used in mixed infections with liver flukes (PMIDs 17876167, 29529854).
  - **Efficacy:** "over 95% cure rate" for *H. heterophyes* (Ata 1988, PMID 3418149; El-Hawy 1988, PMID 3418143; both as cited in PMID 32095640).
  - **Adverse events:** Not detailed for heterophyiasis in the sources retrieved here. Merck and the praziquantel review (PMID 24265948) are general references.
- **Alternatives:** Niclosamide or bithionol (PMID 32095640). El-Hawy 1988 compared praziquantel with niclosamide (PMID 3418143; no abstract available).
- **Experimental (animal only):**
  - Sulphonamides and *Cucurbita pepo* (pumpkin) seed extract in *H. heterophyes*-infected mice (PMID 38009148).
  - Praziquantel with aminoguanidine in dogs (PMID 30157335).
- **Advanced therapies:** Gene, cell, RNA and immunotherapies are not applicable. No ClinicalTrials.gov trials were identified (not searched exhaustively).
- **Supportive care:** Rehydration and nutritional support for heavy infections (general practice; not specifically sourced). Cardiac surgery was used in the mixed-infection cardiac case (PMID 31200659).
- **Pharmacogenomics:** No heterophyiasis-specific data.

---

## 13. Prevention

- **Primary prevention:** "Prevention involves not eating raw or undercooked fish that may contain these intestinal flukes" (Merck). Thorough cooking or adequate freezing are the main measures.
- **Public health:**
  - Health education combined with mass praziquantel treatment cut *H. nocens* prevalence in Harai, Japan, from 20.7% to 3.4% (PMID 32095640).
  - Controlling sanitation and fecal contamination of brackish waters breaks transmission to snails.
  - Inspecting fish (for example, monitoring EMC in mullet and tilapia in Egypt, PMID 38007971) is also used.
  - Irradiation at 200 Gy is effective but impractical.
- **Reservoir control:** Do not feed raw fish to dogs and cats.
- **Secondary prevention:** Stool screening and treating egg-positive people in endemic areas.
- **Vaccines and genetic counselling:** None exist or apply.

---

## 14. Other Species / Natural Disease

- **Natural definitive hosts:** Dogs, cats, wolves, bats, rats, foxes, gulls and pelicans for *H. heterophyes*. Cats, dogs and rats for *H. nocens* (PMID 32095640).
- **Zoonosis:** Yes. Heterophyiasis is a classic fishborne zoonosis.
- **Veterinary relevance:** Fish carry metacercariae, a food-safety concern. Infection of companion animals sustains transmission.
- **Breeds and orthologous genes:** Not applicable.

---

## 15. Model Organisms

All models below are induced infections; no genetic models exist.

- **Experimental hosts:** "Rats, dogs, cats, foxes, badgers, pigs, macaques, and gulls" for *H. heterophyes*, and mice and rats for *H. nocens* (PMID 32095640). Specific models:
  - **Mouse:** Infection with EMC from fish, used for drug testing (PMID 38009148). Antigen or immune-complex deposits were found in kidney and brain (Daoud 2012, as cited in PMID 32095640).
  - **Rat:** Ectopic eggs or worms were found in 4 of 20 rats (Elsheikha 2007, as cited in PMID 32095640).
  - **Dog:** Used for histopathology and CD3/CD79α immunohistochemistry across intestine, liver, heart and lung (PMID 30157335). Also used to evaluate diagnostic immunoassays (PMID 18079065). Peyer's patches and lymph nodes are involved.
  - **Pigeon:** Used for cytokine profiling of heterophyid infection (PMID 39215340).
- **How well models reproduce human disease:** They reproduce intestinal inflammation and ectopic spread. Spontaneous worm expulsion in rodents limits study of chronic infection.
- **Repositories:** MGI, IMPC and similar databases do not apply.

---

## Key References
- Chai JY, Jung BK (2017). Fishborne zoonotic heterophyid infections: an update. *Food Waterborne Parasitol* 8–9:33–63. PMID 32095640. https://pmc.ncbi.nlm.nih.gov/articles/PMC7034020/
- Chai JY, Jung BK (2022). General overview of the current status of human foodborne trematodiasis. *Parasitology* 149:1262–85. PMID 35591777.
- Chai JY, et al. (2009). Foodborne intestinal flukes in Southeast Asia. *Korean J Parasitol* 47 Suppl:S69–102. PMID 19885337.
- Chai JY, Jung BK (2020). Foodborne intestinal flukes: a brief review of epidemiology and geographical distribution. *Acta Trop* 201:105210. PMID 31600520.
- Fürst T, Keiser J, Utzinger J (2012). Global burden of human food-borne trematodiasis: a systematic review and meta-analysis. *Lancet Infect Dis* 12:210–21. PMID 22108757.
- Ata AA, et al. (1988). Effect of praziquantel on *Heterophyes heterophyes*. *J Egypt Soc Parasitol*. PMID 3418149.
- El-Hawy AM, et al. (1988). The cure rates of patients infected with heterophyiasis and treated with praziquantel versus niclosamide. *J Egypt Soc Parasitol*. PMID 3418143.
- El-Ganayni GA, et al. (1989). Serum and intestinal immunoglobulins in heterophyiasis. *J Egypt Soc Parasitol*. PMID 2708855.
- Elshazly AM, et al. (2008). Comparison of three immunodiagnostic tests for experimental *H. heterophyes* infection in dogs. *Vet Parasitol*. PMID 18079065.
- Collomb H, Bert J (1959). Parasitic epilepsy due to *Heterophyes heterophyes*. *Neurochirurgie*. PMID 13811314.
- Chai JY, Seo BS, Lee SH (1984). Two cases of human infection by *H. heterophyes nocens*. PMID 12891029.
- Belizario VY Jr, et al. (2001). Intestinal heterophyidiasis: an emerging food-borne parasitic zoonosis in southern Philippines. PMID 12041601.
- Li L, et al. (2019). Multiple food-borne trematodiases with profound systemic involvement. *BMC Infect Dis*. PMID 31200659.
- Nada SMM, et al. (2017). Experimental heterophyiasis in dogs, with praziquantel and aminoguanidine. PMID 30157335.
- Ashour DS, et al. (2023). Sulphonamides and *Cucurbita pepo* in *H. heterophyes*-infected mice. PMID 38009148.
- Mahdy OA, et al. (2024). Molecular and immunological approaches to heterophyiasis in Egyptian marketed fishes. PMID 39215340.
- Khalefa HS, et al. (2022). Parasitic infections of Lake Manzala fish in relation to heavy-metal pollution. PMID 36091276.
- Azzam A, Khaled H (2025). Intestinal parasites in Egyptian children: a meta-analysis. PMID 40495169.
- Salvo PLM, et al. (2026). Molecular identification of heterophyids in human stool, Philippines. PMID 40721193.
- Komsuwan J, et al. (2026). *H. heterophyes* in *Melanoides tuberculata*, southern Thailand. PMID 43022314.
- Chai JY (2013). Praziquantel treatment in trematode and cestode infections: an update. PMID 24265948.
- CDC DPDx, Heterophyiasis: https://www.cdc.gov/dpdx/heterophyiasis/index.html
- Merck Manual Professional, Heterophyiasis and related trematode infections: https://www.merckmanuals.com/professional/infectious-diseases/trematodes-flukes/heterophyiasis-and-related-trematode-infections
- EBI OLS4, MONDO:0004662: https://www.ebi.ac.uk/ols4/ontologies/mondo

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 18 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 24 |
| On topic | 17 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32095640`: "normalized about 3–4 weeks after infection"
  - closest text in source: "In animals, the intestinal histopathology was normalized at 3–4 weeks after the infection ( Chai, 1979 , Chai et al., 1995a )"
- `PMID:32095640`: "dogs, cats, wolves, bats, rats, foxes, gulls, pelicans"
  - closest text in source: "Various species of mammals and birds, including dogs, cats, wolves, bats, rats, foxes, sea gulls, and pelicans, act as the natural definitive hosts and take the role of reservoir hosts ( Yamaguti, 1958 , Chai, 2014b )"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:13811314`: "Parasitic epilepsy… due to Heterophyes heterophyes"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 41 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 1 |
| Unverifiable | 1 |
| Terms whose name was checked | 9 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0004662` (4 mentions) - the report calls it "MONDO"; MONDO calls it **heterophyiasis**
- `DOID:882` (1 mention) - the report calls it "DOID"; DOID calls it **heterophyiasis**
- `NCIT:C128389` (1 mention) - the report calls it "NCIT"; NCIT calls it **Heterophyiasis**
- `HP:0410290` (1 mention) - the report calls it "dyspepsia; verify the term"; HP calls it **Positive urine norpropoxyphene test**
- `GO:0002606` (1 mention) - the report calls it "verify; intended for mast cell activation"; GO calls it **positive regulation of dendritic cell antigen processing and presentation**
- `GO:0072676` (1 mention) - the report calls it "verify; intended for eosinophil migration"; GO calls it **lymphocyte migration**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `CHEBI:8345` (CHEBI_8345) (1 mention) - replaced by `CHEBI:29103`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001880` (2 mentions) - the report calls it "Blood count:** Eosinophilia is supportive"; HP calls it **Increased total eosinophil count**, and lists "High blood eosinophil count" among its other names
- `UBERON:0001211` (1 mention) - the report calls it "Peyer's patches"; UBERON calls it **Peyer's patch**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `Suppl`.