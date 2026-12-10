---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-06T03:17:00.618920'
end_time: '2026-12-06T03:34:05.602623'
duration_seconds: 1024.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Retiform Hemangioendothelioma
  mondo_id: MONDO:0018713
  category: Cancer
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: hobnail hemangioendothelioma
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
  - claude-haiku-4-5-20251001
  - claude-opus-5[1m]
  web_search_requests: 28
  num_turns: 89
  total_cost_usd: 5.787346500000001
  session_id: 43395baa-df84-4a69-a1f8-320f4ee1ba10
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 87
  assistant_text_blocks: 4
citation_count: 45
reference_validation:
  total_references: 43
  verified: 43
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:8291650
  relevance_assessed: 43
  on_topic: 26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 43
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 11
  labels_mismatched: 11
  mislabelled_terms:
  - term_id: MONDO:0018713
    reported_labels:
    - MONDO
    - Disease
    ontology_label: retiform hemangioendothelioma
  - term_id: NCIT:C27511
    reported_labels:
    - Retiform Hemangioendothelioma
    - Disease
    ontology_label: Retiform Hemangioendothelioma
  - term_id: HP:0008069
    reported_labels:
    - Phenotype
    ontology_label: Neoplasm of the skin
  - term_id: HP:0100742
    reported_labels:
    - Phenotype
    ontology_label: Vascular neoplasm
  - term_id: HP:0031459
    reported_labels:
    - Phenotype
    ontology_label: Soft tissue neoplasm
  - term_id: GO:0035329
    reported_labels:
    - Biological process
    ontology_label: hippo signaling
  - term_id: CL:0000071
    reported_labels:
    - Cell type
    ontology_label: blood vessel endothelial cell
  - term_id: CL:0002138
    reported_labels:
    - Cell type
    ontology_label: endothelial cell of lymphatic vessel
  - term_id: UBERON:0000014
    reported_labels:
    - suggested, not independently verified
    ontology_label: zone of skin
  - term_id: UBERON:0002067
    reported_labels:
    - suggested, not independently verified
    ontology_label: dermis
  - term_id: NCIT:C28208
    reported_labels:
    - Intervention
    ontology_label: Mohs Surgery
  labels_variant: 3
  unresolvable_prefixes:
  - ORPHA
  - UMLS
  - SCTID
  - GARD
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Retiform Hemangioendothelioma
- **MONDO ID:** MONDO:0018713 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** hobnail hemangioendothelioma
- **Category:** Cancer

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Retiform Hemangioendothelioma** covering all of the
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

I'll research this now. Let me start by loading the search tools.

I'll research this comprehensively. Starting with parallel searches across key areas.

PubMed direct fetch is blocked. Let me use the Europe PMC API instead.

**Interpretation note:** Retiform hemangioendothelioma (MONDO:0018713) is a *somatic* neoplasm, not a Mendelian disorder. The template lists "Causal gene(s): not recorded," which is correct in the germline sense — there is no inherited causal gene and no OMIM disease entry. The recurrent somatic driver, named in the first paragraph below, is the **YAP1::MAML2** fusion. Sections designed for germline disease (inheritance pattern, penetrance, carrier frequency, prenatal screening) are marked not applicable rather than filled speculatively. A second interpretive point: the WHO 5th-edition classification of *skin* tumours has merged this entity with papillary intralymphatic angioendothelioma under the name **hobnail hemangioendothelioma** — which is why "hobnail hemangioendothelioma" appears as the template synonym. I treat RHE as the primary subject and flag the reclassification throughout.

---

# Retiform Hemangioendothelioma (MONDO:0018713) — Comprehensive Disease Report

---

## 1. Disease Information

### Overview

Retiform hemangioendothelioma (RHE) is a rare, locally aggressive, rarely metastasizing vascular neoplasm of intermediate biological malignancy. **No germline causal gene exists.** The recurrent somatic molecular driver is an intrachromosomal inversion of chromosome 11 producing a **YAP1::MAML2** fusion gene (*YAP1* = Yes1-associated transcriptional regulator, HGNC:16262, 11q22.1, NCBI Gene 10413, UniProt P46937, OMIM 606608; *MAML2* = mastermind-like transcriptional coactivator 2, HGNC:16259, 11q21, NCBI Gene 84441, UniProt Q8IZL2, OMIM 607537 — gene identifiers retrieved from the HGNC REST service, [rest.genenames.org/fetch/symbol/YAP1](https://rest.genenames.org/fetch/symbol/YAP1), [MAML2](https://rest.genenames.org/fetch/symbol/MAML2)). The fusion is present in approximately 38% of cases (5/13) — the remaining majority are fusion-negative and molecularly uncharacterised (PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/)).

The entity was delineated by Calonje, Fletcher, Wilson-Jones and Rosai in 1994 in a series of 15 cases, originally characterised as "a distinctive form of low-grade angiosarcoma" (*Am J Surg Pathol* 1994;18(2):115–125; PMID: [8291650](https://pubmed.ncbi.nlm.nih.gov/8291650)). The defining morphology is "long arborizing blood vessels arranged in a retiform pattern...lined by monomorphic hobnail endothelial cells" — the branching architecture resembling the normal rete testis, which gives the tumour its name.

MONDO defines it as: *"An intermediate, locally aggressive and rarely metastasizing blood vessel neoplasm. It is characterized by the presence of hobnail endothelial cells and formation of arborizing vascular channels."* (retrieved from EBI OLS4, [MONDO:0018713](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018713)).

### Key Identifiers

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0018713 | [OLS4 record](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018713) |
| NCI Thesaurus | NCIT:C27511 (Retiform Hemangioendothelioma) | OLS4 |
| Orphanet | ORPHA:458763 | [orpha.net](https://www.orpha.net/en/disease/detail/458763) |
| UMLS CUI | C1304512 | MONDO xref / MalaCards |
| SNOMED CT | 403982005 | MONDO xref (SCTID) |
| MedGen | 266274 | MONDO xref |
| GARD | 0021908 | MONDO xref |
| ICD-10 | D48.1 (neoplasm of uncertain behaviour, connective and other soft tissue) | Orphanet; [MalaCards](https://www.malacards.org/card/retiform_hemangioendothelioma) |
| ICD-O-3 | 9136/1 (see caveat) | Multiple secondary sources |
| MalaCards | MCID: RTF001 | MalaCards |
| OMIM | **None** — not a Mendelian entity | — |
| MeSH | **No dedicated descriptor**; indexed under the broader *Hemangioendothelioma* concept | Orphanet lists MeSH/UMLS-via-Orphanet as "–" |

**ICD-O caveat (flagged uncertainty):** Several secondary sources state ICD-O-3 **9136/1** for RHE, and the WHO 5th-edition soft tissue framework places it in the "intermediate, rarely metastasizing" category. However, in the ICD-O-3 morphology index the preferred term at 9136/1 is *spindle cell haemangioendothelioma*, with retiform and composite hemangioendothelioma indexed to the same code. I was unable to retrieve the primary ICD-O-3.2 table in this session to resolve which term is preferred in the current revision — treat 9136/1 as probable but not primary-source-verified.

**ICD-11 caveat:** A search result (MalaCards-derived) proposes the stem-code/extension pair **2B56.1 & XH64U8** (angiosarcoma of skin & retiform hemangioendothelioma). I could not reach the WHO ICD-11 browser to verify this; treat as unverified.

### Synonyms and Alternative Names

- **Hobnail hemangioendothelioma** (the preferred WHO 5th-edition skin-tumour designation; also an NCIT synonym)
- **RHE / RH** (abbreviations used throughout the literature)
- *Retiform haemangioendothelioma* (British spelling)
- Historical descriptor: *"low-grade angiosarcoma, retiform type"* (Calonje 1994)
- **Hobnailed hemangioendothelioma** (used by Folpe, PMID: [38360216](https://pubmed.ncbi.nlm.nih.gov/38360216/))

**Important nomenclature change (2023–2024):** In the 5th edition of the WHO Classification of Skin Tumours, *"papillary intralymphatic angioendothelioma (PILA) and retiform hemangioendothelioma (RHE) are now unified under the designation of HHE [hobnail hemangioendothelioma]"* ([J Pathol Transl Med, PMID: 41820009 / PMC13144765](https://www.jpatholtm.org/journal/view.php?doi=10.4132%2Fjptm.2026.01.09)). The 5th-edition WHO soft tissue/bone volume still lists them as separate entities (PMID: [38360216](https://pubmed.ncbi.nlm.nih.gov/38360216/)). **Knowledge-base implication:** MONDO:0018713 may need an equivalence or close-match link to a future "hobnail hemangioendothelioma" concept, and to the PILA/Dabska tumour concept.

### Data Provenance

All information below derives from **aggregated disease-level resources** (Orphanet, MONDO, NCIT, WHO classification) and from **individual published case reports and small case series** — not from EHR cohorts or structured registries. There is no RHE-specific patient registry. The largest single series remains Calonje 1994 (n=15); the largest molecular series is Antonescu 2020 (n=13 RHE). Published case totals are reported as *"only about 50 cases described so far"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)), *"only about 59 reported cases till date"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)), and "fewer than 50 cases" per the WHO 5th-edition skin volume.

---

## 2. Etiology

### Disease Causal Factors

RHE is a **sporadic somatic neoplasm**. There is no evidence for inherited predisposition, and no familial clustering has been reported in any retrieved source.

**Primary demonstrated causal factor (human clinical / molecular evidence):** a somatic **YAP1::MAML2** gene fusion arising from *"an intra-chromosomal inversion on 11q21-q22"* (PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)). This accounts for ~38% of RHE. The driver event in the remaining ~62% is unknown — the Antonescu study explicitly flags *"fusion-negative cases and their pathogenetic relationships"* as requiring further investigation.

A chronological note worth recording: a 2021 review stated that *"To date, no significant molecular abnormalities have been identified in RHEs"* ([Biology (Basel) 2021, PMC8614966](https://pmc.ncbi.nlm.nih.gov/articles/PMC8614966/)) — published after but evidently without reference to the 2020 Antonescu discovery. Knowledge-base entries sourced from pre-2021 reviews will understate the molecular picture.

### Risk Factors

**Genetic risk factors**
- **Causal somatic variant:** YAP1::MAML2 fusion (somatic, not germline). No ClinVar germline classification is applicable.
- **Susceptibility loci / modifier genes:** None identified. No GWAS has been performed (none retrieved); the entity is far too rare for GWAS power.
- **Germline predisposition syndromes:** None reported in any retrieved source.

**Environmental / acquired risk factors — all associations are weak and contested**

| Factor | Evidence | Strength |
|---|---|---|
| Prior radiotherapy | *"one case arose...following radiotherapy for carcinoma of the uterine cervix"*; the WHO 5th-edition skin volume notes *"Some cases associated with prior radiotherapy, lymphedema, or cystic lymphangioma"* | Anecdotal; not established |
| Chronic lymphoedema | *"one case arose in the setting of chronic lymphedema"*; reported in association with Milroy disease | Anecdotal; not established |
| HHV-8 infection | A case report titled *"Retiform hemangioendothelioma: Another tumor associated with human herpesvirus type 8?"* (*J Am Acad Dermatol*) proposed an association; subsequent cases are uniformly HHV-8-negative by IHC | **Not supported**; HHV-8 negativity is used diagnostically to exclude Kaposi sarcoma |
| Prior non-cutaneous malignancy | Reported in isolated cases | Anecdotal |
| Age | Peaks 2nd–4th decades | Descriptive, not a modifiable risk factor |
| Sex | Conflicting (see §9) | Weak |

The 2010 *Sarcoma* review states the position plainly: *"An association between RH and human herpes virus type 8, lymphedema, previous radiotherapy, and noncutaneous malignant neoplasms has been reported but not clearly established"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)).

### Protective Factors

**No genetic or environmental protective factors have been identified or studied.** No gnomAD, nutritional, or lifestyle protective data exist for this entity. This is a genuine evidence gap, not an omission.

### Gene–Environment Interactions

**No data retrieved.** No CTD, PheGenI, or GxE database entry for RHE was found. The plausible but entirely untested hypothesis in the literature is that lymphoedema or prior irradiation creates a permissive endothelial/lymphatic microenvironment in which a YAP1::MAML2 or equivalent event is selected — but **no study has tested this**, and no YAP1-fusion status has been reported for any radiation- or lymphoedema-associated case.

---

## 3. Phenotypes

RHE has a **narrow phenotypic spectrum**: it is essentially a solitary cutaneous/subcutaneous mass with no systemic, neurological, developmental, or laboratory manifestations. The Human Phenotype Ontology contains **no term for "hemangioendothelioma"** (verified: OLS4 query `q=hemangioendothelioma&ontology=hp` returned `numFound: 0`), so phenotype annotation must use generic parent terms.

### Core phenotypes

**1. Solitary cutaneous/subcutaneous mass, nodule or plaque — the presenting sign in essentially 100% of cases**
- *Type:* physical manifestation / clinical sign
- *Description:* Mota et al. describe RHE as a tumour that *"clinically develops as a solitary, gradually enlarging exophytic mass, nodule or plaque, most often on the lower limbs, upper limbs and trunk"* (PMID: [24282657](https://pubmed.ncbi.nlm.nih.gov/24282657/), verbatim from abstract). Other descriptions: *"a single, slowly enlarging mass or plaque-like tumor of the dermis and subcutaneous tissues"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)); *"a painless reddish or bluish slow-growing, indurated nodule or papule"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)).
- *Onset:* adolescent to adult (2nd–4th decade typical; full reported range 6–78 years)
- *Severity:* mild-to-moderate locally; rarely life-threatening at presentation
- *Progression:* slowly progressive over months to years (*"2 months to several years"* symptom duration, PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/))
- *Frequency:* ~100%
- *Suggested HPO:* **HP:0008069** (Neoplasm of the skin); **HP:0100742** (Vascular neoplasm); **HP:0031459** (Soft tissue neoplasm) — all three retrieved and defined via OLS4

**2. Red/violaceous or bluish discolouration of overlying skin**
- *Type:* clinical sign
- *Frequency:* common; NCIT:C27511 describes a *"slow-growing red/bluish nodule or plaque"*
- *Suggested HPO:* **HP:0008069** (no specific HPO term for violaceous vascular plaque)

**3. Asymptomatic / painless course**
- *Type:* symptom (negative finding)
- *Description:* *"The main clinical feature is an asymptomatic, slowly growing, well-defined solitary nodular or plaque-like lesion."* Exception noted: *"multiple, painful lesions are also known to occur"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/))
- *Frequency:* majority asymptomatic

**4. Ulceration**
- *Type:* clinical sign / complication
- *Description:* Reported in advanced or neglected lesions, e.g. a 10×8 cm submandibular mass with *"ulceration and purulent discharge"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)); a medial canthal lesion that was *"nodular, which progressively ulcerated"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/))
- *Frequency:* minority; associated with larger/longstanding lesions
- *Suggested HPO:* **HP:0200041** (Skin ulcer) — *term not independently verified in this session*

**5. Local recurrence after excision**
- *Type:* clinical course feature
- *Frequency:* **~50–60%** (see §11)

**6. Regional lymphadenopathy / lymph node metastasis**
- *Type:* clinical sign
- *Frequency:* rare — *"Metastasis to lymph nodes is seen in very few cases"*
- *Suggested HPO:* **HP:0002716** (Lymphadenopathy) — *not independently verified in this session*

### Site-specific and rare presentations (each from a single case report)

| Site | Presentation | Reference |
|---|---|---|
| Vulva | 4.4 cm slowly expanding subcutaneous nodule, 63-year-old woman | PMID: [34340581](https://pubmed.ncbi.nlm.nih.gov/34340581/) |
| Breast (female) | 1 cm mobile subcutaneous nodule at inframammary fold | PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/) |
| Breast (male) | 2.2 cm incidental mass; dyspnoea was unrelated | PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/) |
| Liver | Space-occupying lesion, 2-month history, 61-year-old woman | PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/) |
| Pleura | *"this case of RH was observed in an unusual site called pleura"* | PMID: [39015637](https://pubmed.ncbi.nlm.nih.gov/39015637/) |
| Mediastinum | Multiple masses, largest 14.1 × 8.7 cm; shortness of breath and cough | PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/) |
| Scalp/temple | 3 × 2.5 × 1 cm ulcerated lesion | PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/) |
| Toe | 5 × 2.5 × 2 cm, required amputation | PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/) |
| Medial canthus / nasal bridge | 3 × 2 cm ulcerated nodule, mimicked basal cell carcinoma | PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/) |
| Chest (paediatric) | 9-year-old boy, asymptomatic red patch with 5 mm nodule | PMID: [25484427](https://pubmed.ncbi.nlm.nih.gov/25484427/) |
| Groin/thigh/scrotum | Unresectable, 44-year-old man | PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/) |
| Mandible, paranasal sinus, external auditory canal, penis, mons pubis, spleen, long bone | Single reports each | Various (titles retrieved) |

### Laboratory Abnormalities

**None characteristic.** No specific blood, urine, or serum biochemical abnormality is associated with RHE. In the unresectable groin case, *"Laboratory examinations including HIV status were normal"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)). Unlike kaposiform hemangioendothelioma, RHE is **not** associated with Kasabach–Merritt phenomenon (thrombocytopenia/consumptive coagulopathy) — no such case was retrieved. No LOINC-codable disease-specific assay exists.

### Behavioural Changes

**Not applicable.** No neuropsychiatric or behavioural phenotype.

### Quality of Life Impact

**No formal QoL data exist for RHE.** No EQ-5D, SF-36, PROMIS, or disease-specific instrument has been applied in any retrieved publication. Inferred impacts, drawn from case narratives rather than measured:
- **Cosmetic/psychosocial burden** — documented indirectly: a patient with a medial canthal lesion *"refused any possible surgery on the face for cosmetic reasons and did not come for follow-up"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)).
- **Functional loss from radical surgery** — amputation of a toe, finger, or hand, and partial penectomy have been required (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/); PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/)).
- **Surveillance burden** — recommended follow-up includes *"clinical examination every 3 months for the first 2 years, breast ultrasound every 6 months for the first 5 years, and an annual mammogram"* for a breast primary (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)).

---

## 4. Genetic / Molecular Information

### Causal Genes

| Gene | HGNC | Locus | NCBI Gene | Ensembl | UniProt | OMIM (gene) | Role |
|---|---|---|---|---|---|---|---|
| **YAP1** | HGNC:16262 | 11q22.1 | 10413 | ENSG00000137693 | P46937 | 606608 | 5′ fusion partner; Hippo-pathway transcriptional co-activator |
| **MAML2** | HGNC:16259 | 11q21 | 84441 | ENSG00000184384 | Q8IZL2 | 607537 | 3′ fusion partner; Notch transcriptional co-activator |

*(All identifiers retrieved live from the HGNC REST service in this session.)*

**No gene is associated with germline RHE risk. There is no OMIM phenotype entry for this disease.**

### Pathogenic Variants

**Variant class:** **Somatic structural rearrangement (gene fusion / balanced intrachromosomal inversion)**. Not a point mutation, not a copy-number event.

**Mechanism of formation:** Antonescu et al. demonstrated *"an intra-chromosomal inversion on 11q21-q22, resulting in a YAP1-MAML2 fusion"* (PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)). Both partner genes sit on the long arm of chromosome 11, ~1–2 Mb apart, so a paracentric inversion — not a translocation — generates the fusion. Independent corroboration comes from FISH in a composite hemangioendothelioma: *"The constant small gap observed between both gene break-apart signals suggests an inversion-type rather than balanced translocation"* (PMID: [34791601](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)).

**Breakpoints (RHE index case, targeted RNA-seq):** *"YAP1 exon 5 fused to MAML2 exon 2"*; the transcript comprises *"the first 5 exons of YAP1 fused to most of MAML2 (exons 2-5)"* (PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)). A **novel alternative breakpoint** — *"a fusion between exon 1 of YAP1 and exon 7 of MAML2"* — was reported in 2025 in papillary intralymphatic angioendothelioma, the entity now merged with RHE (Shen et al., *Pathology* 2025;57(6):799–802; PMID: [40738788](https://pubmed.ncbi.nlm.nih.gov/40738788/)).

**Frequency:** **5/13 (38%)** of soft tissue RHE harbour *YAP1* rearrangement by break-apart FISH; all characterised rearrangements were YAP1::MAML2 (PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/)).

**Somatic vs germline:** **Exclusively somatic.** No germline YAP1::MAML2 has ever been described. Consequently:
- **ClinVar / ACMG-AMP classification:** not applicable (ACMG/AMP germline rules do not apply to somatic fusions; the appropriate framework is AMP/ASCO/CAP somatic tiering — no RHE-specific tier assignment was retrieved)
- **Allele frequency in gnomAD / 1000 Genomes / TOPMed:** **not applicable** — somatic fusions do not appear in population germline databases
- **COSMIC/TCGA:** no RHE-specific COSMIC or TCGA cohort exists (RHE is too rare and is coded as /1 borderline, excluding it from most somatic atlases)

**Functional consequence:** **Gain of function / neomorphic chimeric transcription factor.** The fusion retains the YAP1 N-terminal **TEAD-binding domain** and replaces the YAP1 C-terminus — including the transactivation domain and, critically, the regulatory serine residues targeted by LATS1/2 kinases — with the MAML2 C-terminal transactivation domain. The resulting protein is a constitutively active, Hippo-resistant TEAD co-activator (see §6 for the mechanistic chain and supporting functional studies).

**Immunohistochemical surrogate:** Fusion presence can be inferred from protein staining — *"Tumors harboring YAP1 rearrangements show loss of YAP1 C-terminal expression"* ([WHO 5th-ed skin review, PMID 41820009](https://www.jpatholtm.org/journal/view.php?doi=10.4132%2Fjptm.2026.01.09)). This mirrors validated use of YAP1-C-terminus loss in YAP1::TFE3 epithelioid hemangioendothelioma, YAP1::NUTM1 poroid neoplasms, and YAP1::MAML2 metaplastic thymoma.

### Fusion partners across the hemangioendothelioma family (context for the knowledge base)

| Fusion | Entity | Evidence |
|---|---|---|
| **YAP1::MAML2** | Retiform HE (38%), composite HE (27%), PILA | PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/); PMID: [40738788](https://pubmed.ncbi.nlm.nih.gov/40738788/) |
| PTBP1::MAML2 | Composite HE with neuroendocrine differentiation — aggressive | PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/); PMID: [34862698](https://onlinelibrary.wiley.com/doi/abs/10.1002/gcc.23017) |
| ACTB::MAML2, ARID1B::MAML2, YAP1::FOXR1, HSPG2::FGFR1, EPC1::PHC2 | Composite HE | PMID: [37658696](https://pubmed.ncbi.nlm.nih.gov/37658696/) |
| WWTR1(TAZ)::CAMTA1 | Epithelioid HE (~83%) | PMID: [37059271](https://pubmed.ncbi.nlm.nih.gov/37059271/); [Cancer Med 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10417180/) |
| YAP1::TFE3 | Epithelioid HE variant | PMID: [38360216](https://pubmed.ncbi.nlm.nih.gov/38360216/) |

Linos et al. summarise the significance verbatim: *"YAP1::MAML2 fusions have been reported in four cases of CHE, as well as in cases of retiform hemangioendothelioma (RHE) suggesting the possibility of a morphologic continuum"* (PMID: [37658696](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/)).

### Co-occurring somatic mutations

Only one hemangioendothelioma in this family has undergone whole-exome sequencing — an oral **composite** hemangioendothelioma with YAP1-MAML2 fusion (not pure RHE). It carried four somatic variants: **FLT1** c.3046A>G p.(Arg1016Gly), **PIK3CA** c.3140A>T p.(His1047Leu), **C11orf42** c.910G>C p.(Ala304Pro), and a mitochondrial **MT-ND4** c.1107_1108insC p.(Pro370fs) (PMID: [34791601](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)). A *TP53* p.Pro151Ser mutation was found in one composite hemangioendothelioma with ARID1B::MAML2 (PMID: [37658696](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/)). **No exome or genome of a pure RHE has been published** — a clear gap.

### Modifier Genes

**None identified.** No modifier-gene study exists.

### Epigenetic Information

**No data.** No DNA-methylation profiling, histone-modification study, chromatin accessibility analysis, or methylation-classifier assignment has been published for RHE. No ENCODE, Roadmap Epigenomics, MethBase or DiseaseMeth entry was retrieved. *(Note: methylation classification has been transformative for YAP1-fusion meningiomas, so this is a plausible near-term research direction — but nothing exists today.)*

### Chromosomal Abnormalities

The **inv(11)(q21q22)** generating YAP1::MAML2 is the only recurrent cytogenetic abnormality. No aneuploidy, recurrent copy-number alteration, or karyotype-level abnormality has been reported. No DECIPHER or ECARUCA entry applies (these are germline CNV resources).

---

## 5. Environmental Information

### Environmental Factors

- **Ionising radiation:** Isolated reports of RHE arising in a previously irradiated field (post-cervical-carcinoma radiotherapy). *"Case reports of lesions arising after low dose radiation"* are noted in the lymphoedema literature. The WHO 5th-edition skin volume acknowledges *"Some cases associated with prior radiotherapy."* **Status: anecdotal association; not established as causal.** No dose-response data, no latency data, no comparison cohort.
- **Toxins, pollution, occupational exposure:** **No data.** No CTD, TOXNET, or EPA association retrieved. Notably, the classical vascular-tumour carcinogens (vinyl chloride, thorotrast, arsenic — associated with hepatic angiosarcoma) have **not** been linked to RHE in any retrieved source.

### Lifestyle Factors

**No data.** Smoking, alcohol, diet, physical activity, and BMI have never been studied in relation to RHE. No CDC/WHO/NHANES data apply.

### Infectious Agents

- **HHV-8 (Human herpesvirus 8 / KSHV; NCBI Taxonomy ID 37296):** Proposed in one early report (*"Retiform hemangioendothelioma: Another tumor associated with human herpesvirus type 8?"*, *J Am Acad Dermatol*) but **not confirmed**. Contemporary practice uses HHV-8 **negativity** as a diagnostic discriminator from Kaposi sarcoma: *"IHC stain for Human Herpes Virus 8 (HHV8) may also be helpful in difficult cases as KS is positive and RH is negative for HHV8 immunostaining."* The 2025 review concludes *"The relationship between RH and human herpesvirus-8 (HHV-8) remains unclear"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)).
- **HIV:** Not associated. HIV status was normal in the one case where it was explicitly tested and reported (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)).
- **Other pathogens:** No data.

---

## 6. Mechanism / Pathophysiology

### Causal chain: from initiating lesion to clinical manifestation

The chain below applies to the **~38% of RHE that are YAP1::MAML2-positive**. For fusion-negative RHE the initiating lesion is unknown and the chain cannot be drawn. Steps marked **[inferred]** are extrapolated from functional work in other YAP1::MAML2-driven tumours (meningioma, ovarian carcinoma cells), not demonstrated in RHE tissue itself.

1. **A somatic paracentric inversion of chromosome 11q21–q22** occurs in a dermal/subcutaneous endothelial-lineage cell, **leading to** juxtaposition of *YAP1* (11q22.1) and *MAML2* (11q21) in frame. *Demonstrated in RHE — PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/).*

2. The inversion **results in** a chimeric transcript in which *"the first 5 exons of YAP1"* are fused to *"most of MAML2 (exons 2-5)"*, **which produces** a fusion protein that retains the YAP1 N-terminal **TEAD-binding domain** and substitutes the MAML2 C-terminal transactivation domain for the YAP1 C-terminus. *Demonstrated in RHE — PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/).*

3. Loss of the YAP1 C-terminus **removes** the LATS1/2-phosphorylation-dependent regulatory region, **which causes** the fusion protein to escape Hippo-pathway control — it is no longer phosphorylated, cytoplasmically sequestered by 14-3-3, or degraded. Szulzewsky et al. demonstrate that *"YAP1-MAML2 primarily functions by exerting TEAD-dependent YAP activity that is resistant to Hippo signaling"* (PMID: [36008139](https://pubmed.ncbi.nlm.nih.gov/36008139/)). **[Demonstrated in mouse/in vitro; inferred for RHE.]**

4. Constitutive nuclear localisation **leads to** stable binding of the fusion to **TEAD1–4** transcription factors. The fusion *"localizes to nuclear speckles and contains bifunctional domains: the YAP1 N-terminal domain interacts with transcriptional enhanced associate domain (TEAD) transcription factors, while the MAML2 C-terminal domain activates YAP1/TEAD-driven transcription"* (Ni et al., PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/)). **[Demonstrated in vitro; inferred for RHE.]**

5. The MAML2 transactivation domain **drives** aberrant, ligand-independent activation of the **YAP/TEAD transcriptional programme** — *"aberrantly activates the YAP1/TEAD-mediated transcriptional program"* — **which upregulates** TEAD target genes governing proliferation and survival (canonically *CTGF/CCN2*, *CYR61/CCN1*, *ANKRD1*; specific target genes in RHE have not been profiled). **[Demonstrated in vitro; inferred for RHE.]**

   ⤷ **Branch point — Notch independence:** Although MAML2 is normally a Notch co-activator, the fusion's output is **not** Notch-dependent; the oncogenic model proposes *"the TEAD1-interaction domain of YAP1-MAML2 fusion in recruiting the fusion transcript to activate TEAD1 target genes in a Notch-independent manner."* This distinguishes RHE from MAML2-fusion tumours such as mucoepidermoid carcinoma (CRTC1::MAML2). **[Model/inference.]**

6. Sustained YAP/TEAD output **results in** increased endothelial-cell proliferation and apoptosis resistance. Ni et al. showed that *"YM depletion reduced cancer cell proliferation and survival both in vitro and in xenograft tumor models...correlated with a downregulation of YAP1/TEAD-driven genes essential for cellular proliferation and survival"*, establishing that the fusion is required for maintenance and not just initiation (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/)). Szulzewsky et al. showed sufficiency: *"expression of constitutively active YAP1 (S127/397A-YAP1) is sufficient to induce similar tumors, suggesting that the YAP component of the gene fusion is the critical driver"* (PMID: [36008139](https://pubmed.ncbi.nlm.nih.gov/36008139/)). **[Demonstrated in heterologous systems; inferred for RHE.]**

7. Proliferating neoplastic endothelial cells **form** elongated, narrow, branching vascular channels that dissect between dermal and subcutaneous collagen bundles, **producing** the characteristic **retiform (rete-testis-like) architecture** with cells adopting a **hobnail** (protuberant-nucleus, "matchstick") morphology. *Demonstrated — the diagnostic histology, PMID: [8291650](https://pubmed.ncbi.nlm.nih.gov/8291650).* **The physical basis of the hobnail/retiform geometry is unexplained — no mechanistic study links YAP/TEAD output to this architecture.**

8. The infiltrative, poorly circumscribed growth between collagen bundles **causes** the clinical slow-growing, ill-defined plaque or nodule, and **explains** why conservative excision leaves residual tumour — **leading to** the ~50–60% local recurrence rate. *Demonstrated clinically.*

9. **Terminal branch (rare):** Accumulation of additional, largely uncharacterised genetic events **leads to** acquisition of cytological atypia, increased mitotic activity and, exceptionally, **progression to angiosarcoma** with distant metastasis and death. Documented once in detail: a lesion evolved over ~6 years through RHE → composite hemangioendothelioma (*"infiltrative solid nests with both epithelioid and focally retiform architectures and increased mitotic figures (8 mitosis per 10 HPF)"*) → angiosarcoma (*"a CHE with increased cytologic atypia, consistent with evolution to AS"*) (PMID: [41362870](https://pmc.ncbi.nlm.nih.gov/articles/PMC12681793/)). **The molecular events driving this transformation are unknown.**

### Molecular Pathways

- **Hippo signalling pathway** — the central dysregulated cascade. **GO:0035329** (hippo signaling); regulatory children **GO:0035330** (regulation of), **GO:0035331** (negative regulation of), **GO:0035332** (positive regulation of) — all retrieved and defined via OLS4. The GO definition explicitly names the cascade *"that starts with the activation of hippo (STK4/MST1 and STK3/MST2 in mammals...)"* with *"sequential phosphorylation events leading to YAP1 retention or degradation."* The fusion short-circuits exactly this.
- **TEAD-dependent transcription** — the effector arm. Antonescu et al.: *"YAP1 and its paralogue WWTR1 encode the proteins YAP and TAZ, respectively, which are downstream effectors of the Hippo tumor suppressor pathway and function as regulators of TEAD-dependent transcription"* (PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)).
- **Notch signalling** — the normal home of MAML2, but **bypassed**: the fusion acts Notch-independently (model, not formally demonstrated in RHE).
- **PI3K-AKT and VEGF/VEGFR signalling** — possible cooperating pathways. In the one exome-sequenced composite hemangioendothelioma, *"FLT1 and PIK3CA variants may promote lymphangiogenesis through VEGF signaling"* (PMID: [34791601](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)). **Single case; not established for RHE.**
- **MAPK, Wnt, mTOR:** no evidence of involvement retrieved.

### Cellular Processes

- **Endothelial cell proliferation** and **apoptosis resistance** — the demonstrated functional consequences of the fusion (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/))
- **Angiogenesis / vascular morphogenesis** — suggested GO terms: **GO:0001525** (angiogenesis), **GO:0001935** (endothelial cell proliferation) — *suggested by inference; not independently retrieved in this session*
- **Chronic inflammation:** a **prominent lymphocytic infiltrate** is a defining histological feature. Calonje described *"a very prominent lymphocytic infiltrate in most cases"*; the WHO 5th-edition skin volume lists *"a lymphocytic infiltrate"* among shared HHE features. Its mechanistic role — reactive bystander vs. tumour-promoting — is **entirely uninvestigated.** No immune profiling of RHE exists.
- **Cell cycle dysregulation:** proliferative index is characteristically **very low** (see §10), so the fusion appears to drive slow, persistent growth rather than rapid cycling — consistent with the indolent, recurrence-prone clinical phenotype.

### Protein Dysfunction

- **YAP1 (P46937):** wild-type is a 504-aa transcriptional co-activator with an N-terminal TEAD-binding domain, WW domains, a C-terminal transactivation domain, and a PDZ-binding motif. In the fusion the C-terminus is lost — hence the diagnostic *"loss of expression of the YAP1 C-terminus"* by IHC. The regulatory serines Ser127 and Ser397 (the LATS phosphosites whose mutation to alanine produces constitutively active YAP1 in the Szulzewsky model) lie in the lost portion.
- **MAML2 (Q8IZL2):** contributes its C-terminal transactivation domain, which supplies transcriptional activating power to the chimera.
- **Mode of dysfunction:** **gain of function / neomorph** — not loss of function, not dominant negative.
- **Structural data:** No PDB structure of the YAP1-MAML2 chimera exists. Relevant wild-type structures (YAP–TEAD interface) exist but were not retrieved in this session.

### Metabolic Changes

**No data.** No metabolomic, lipidomic, or bioenergetic study of RHE. One incidental and unexplained observation: a mitochondrial *MT-ND4* frameshift in a single composite hemangioendothelioma, with the authors speculating it *"may affect proliferation, angiogenesis and/or inhibition of apoptosis"* (PMID: [34791601](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)) — **single case, speculative.**

### Immune System Involvement

Limited to the **prominent peritumoural and intraluminal lymphocytic infiltrate** noted histologically — *"Lymphocytes infiltrate around the tumor, in the lumen or stroma."* **No immunophenotyping, no T-cell receptor repertoire analysis, no PD-L1 data, no cytokine studies.** There is no evidence of autoimmunity or immunodeficiency in the pathogenesis.

### Tissue Damage Mechanisms

The dominant mechanism is **infiltrative displacement**, not destruction: the tumour grows "among dermal collagen fibers" without necrosis, ischaemia, or fibrosis as primary features. Hyaline fibrosis is described as a shared morphological feature of hobnail hemangioendothelioma. Ulceration occurs secondary to mass effect and surface breakdown in large lesions. Oxidative stress, necrosis, and apoptosis have not been studied.

### Biochemical Abnormalities

**None.** No enzyme deficiency, receptor defect, or ion-channel abnormality.

### Epigenetic Changes

**No data** (see §4).

### Molecular Profiling

| Modality | Status for RHE |
|---|---|
| Transcriptomics | **Targeted RNA fusion panels only** (TruSight RNA Fusion Panel; Archer FusionPlex Sarcoma Assay; MSK-Fusion) used for fusion detection. **No expression profiling, no GEO/ArrayExpress dataset of RHE retrieved.** |
| Proteomics | **None.** No PRIDE/ProteomeXchange dataset. |
| Metabolomics | **None.** |
| Lipidomics | **None.** |
| Genomic structural features | Only the inv(11)(q21q22). No dbVar/DGV entry. |
| Single-cell analysis | **None.** No RHE in Human Cell Atlas, Single Cell Portal, or CELLxGENE. |
| Spatial transcriptomics | **None.** |
| Multi-omics integration | **None.** RHE is absent from TCGA, ICGC, and cBioPortal. |
| Functional genomics (CRISPR/RNAi) | **No RHE-specific screen.** Relevant indirect evidence: shRNA/CRISPR depletion of endogenous YAP1-MAML2 in ES-2 cells reduced proliferation and xenograft growth (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/)). No DepMap line is annotated as RHE. |

### Cell Types and Ontology Suggestions

| Concept | Term | Source |
|---|---|---|
| Neoplastic cell of origin | **CL:0000071** blood vessel endothelial cell | OLS4 |
| Alternative/overlapping lineage | **CL:0002138** endothelial cell of lymphatic vessel | OLS4 |
| Broader | **CL:0002139** endothelial cell of vascular tree; **CL:0000115** endothelial cell | OLS4 |
| Infiltrating immune cells | lymphocyte (CL:0000542) — *suggested, not independently verified* |
| Pericytes (highlighted by SMA in related CHE) | pericyte (CL:0000669) — *suggested, not independently verified* |

**Lineage ambiguity is a genuine open question.** Immunophenotype supports blood-vascular differentiation in most series, yet the WHO 5th edition groups RHE with PILA as sharing *"hobnail endothelial proliferations with a lymphatic endothelial phenotype"*, and states that hobnail endothelial cells coexpress pan-endothelial markers (CD31, ERG, FLI1, CD34) **and** lymphatic markers (podoplanin/D2-40, VEGFR3, PROX1). The counter-position, from a 2021 review: *"Most reported cases are negative for lymphatic markers like D2-40 and VEGFR-3."* A 2021 case series states the controversy explicitly: *"Some authors considered RH to be a vascular entity without lymphatic differentiation...while others recorded the presence of D2-40, suggesting that RH might be a vascular neoplasm of lymphatic differentiation."* **Annotate both CL terms with a "contested" qualifier.**

### Subcellular Compartments

| Compartment | GO Cellular Component | Rationale |
|---|---|---|
| Nucleus / nuclear speckle | GO:0005634 / GO:0016607 | The fusion *"localizes to nuclear speckles"* (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/)); nuclear condensate formation reported for YAP1-MAML2 |
| Cytoplasm | GO:0005737 | Where wild-type phosphorylated YAP1 is sequestered — the compartment the fusion **escapes** |
| Mitochondrion | GO:0005739 | Only via the single *MT-ND4* observation in composite HE — speculative |

*(GO CC identifiers above are suggested by inference and were not individually retrieved in this session; GO:0035329 and its regulatory children were retrieved.)*

---

## 7. Anatomical Structures Affected

### Organ Level

**Primary site — skin and subcutaneous tissue, strongly favouring the distal extremities.**

Orphanet: *"predominant involvement of the skin and subcutaneous tissue of the distal extremities."* NCIT:C27511: *"usually affects the distal extremities, most often the leg."* The WHO 5th-edition skin volume: RHE *"predominantly involves distal extremities, especially lower leg."* The 2025 review ranks sites: *"RH most commonly occurs in distal extremities, followed by trunk involvement. Head and neck presentations are uncommon"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)).

**Secondary / unusual organ involvement (single case reports each):** liver (PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)), pleura (PMID: [39015637](https://pubmed.ncbi.nlm.nih.gov/39015637/)), mediastinum, breast, vulva, penis, spleen, long bone, mandible, paranasal sinus, external auditory canal, mons pubis. The hepatic case is notable: *"hepatic RH has not been previously reported"* as of 2023.

**Body systems involved:** **Cardiovascular (vascular/endothelial)** primarily; **integumentary** (skin, subcutis); **lymphatic** (debated lineage; regional nodes when metastatic). Respiratory, digestive, nervous, and endocrine systems are involved only incidentally via rare visceral primaries.

### Tissue and Cell Level

- **Tissues:** dermis (reticular dermis predominantly), subcutaneous adipose tissue/hypodermis, superficial fascia; connective tissue stroma with hyaline fibrosis. Lesions are *"poorly circumscribed and can be either subcutaneous or dermal based."*
- **Cell populations:** neoplastic hobnail endothelial cells (CL:0000071 and/or CL:0002138, see §6); reactive lymphocytes; pericytes (SMA-positive in related composite lesions).

### Subcellular Level

Nucleus / nuclear speckles (site of fusion-protein action); cytoplasm (the compartment of normal YAP1 inactivation). See §6 table.

### Localization — UBERON Terms

| Site | UBERON | Definition source |
|---|---|---|
| Skin of leg | **UBERON:0001511** | OLS4 — "A zone of skin that is part of a leg" |
| Lower leg skin | **UBERON:0004264** | OLS4 |
| Upper leg skin | **UBERON:0004262** | OLS4 |
| Skin of calf | **UBERON:8480050** | OLS4 |
| Hypodermis (subcutis) | **UBERON:0002072** | OLS4 — "Lowermost integumentary layer...containing fibroblasts, adipose cells, and macrophages" |
| Subcutaneous adipose tissue | **UBERON:0002190** | OLS4 — "part of the hypodermis, beneath the dermis" |
| Superficial fascia | **UBERON:0011818** | OLS4 |
| Zone of skin (generic) | UBERON:0000014 — *suggested, not independently verified* |
| Dermis | UBERON:0002067 — *suggested, not independently verified* |

**Lateralization:** Typically **unilateral and solitary**. Multiple/multifocal lesions are exceptional but reported (*"multiple, painful lesions are also known to occur"*; a mediastinal case had *"multiple heterogeneously enhancing soft tissue masses"*). There is no left/right predilection in any retrieved source.

---

## 8. Temporal Development

### Onset

- **Typical age:** adolescence through middle adulthood. Orphanet gives age of onset as **"Adolescent, Adult."** The Antonescu molecular cohort (n=13 RHE) ranged **10–55 years, mean 29**. The 2010 review: *"young to middle-aged adults (Range 9–78 years)"*. The 2025 review: ages **6–78 years**, *"primarily affects young to middle-aged individuals."* The Chinese series (n=8) had a **mean age of 40 years**.
- **Paediatric onset occurs but is uncommon.** The youngest well-documented RHE is a **9-year-old boy** with a chest patch (PMID: [25484427](https://pubmed.ncbi.nlm.nih.gov/25484427/)); the Antonescu index fusion-positive case was a **10-year-old male** with a knee lesion. A 6-year-old appears in the 2025 review's age range.
- **Onset pattern:** **insidious and chronic.** Slow, painless enlargement over *"2 months to several years"*.
- **Suggested HPO onset terms (retrieved via OLS4):** **HP:0003581** Adult onset ("age of 16 years or later"); **HP:0011462** Young adult onset ("between 16 and 40 years"); **HP:0410280** Pediatric onset ("before the age of 16 years") for the minority paediatric cases. HPO has no "adolescent onset" term.

### Progression

- **Formal staging: none exists.** RHE has no AJCC stage, no grade, and no validated risk-stratification scheme. As an ICD-O /1 borderline tumour it falls outside standard sarcoma staging. Practical descriptors used in the literature are: localised/resectable → localised/unresectable → regionally metastatic → (exceptionally) angiosarcomatous transformation with distant metastasis.
- **Progression rate:** **slow**, measured in years. Primary lesions grow over months to years; recurrences appear *"after many years"*.
- **Course pattern:** **chronic, relapsing-remitting with surgery.** The characteristic pattern is excision → quiescence → local recurrence, repeated over decades. One patient *"experienced four recurrences over 20 years with eventual malignant transformation and lymph node metastasis"* (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)).
- **Duration:** **chronic/lifelong risk.** Not self-limiting; no spontaneous regression has been reported. Lifelong surveillance is advised because *"local recurrence can be seen many years after the diagnosis of RHE"* (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)).

### Patterns

- **Remission:** **treatment-induced only.** Achieved by wide local excision with negative margins; also documented after definitive chemoradiation (36-month disease-free, PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)) and after repeated microwave ablation (**8 years recurrence-free**, PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)). **No spontaneous remission reported.**
- **Critical periods for intervention:** The **initial excision is the decisive intervention**. Achieving wide, histologically clear margins at first surgery is the single modifiable determinant of recurrence. Conversely, the documented malignant-transformation case had *"focal positive margins"* at the first definitive excision and three years of lost follow-up before it — suggesting the window for preventing progression is the first adequate resection plus sustained surveillance (PMID: [41362870](https://pmc.ncbi.nlm.nih.gov/articles/PMC12681793/)).

---

## 9. Inheritance and Population

### Epidemiology

- **Prevalence:** **< 1 / 1,000,000** (Orphanet ORPHA:458763). This is Orphanet's lowest prevalence band.
- **Incidence:** **Not established.** No incidence rate has been calculated for RHE. For context — and **this figure is not RHE-specific** — US registry data for *malignant* hemangioendothelioma (predominantly epithelioid HE, ICD-O /3) give **0.4 cases per million person-years**, with 122 new cases in 2017 (90 EHE, 32 other) ([Paulson et al., *Cancer Med* 2023, PMC10417180](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10417180/)). RHE is coded /1 (borderline) and is therefore **systematically excluded from SEER and most cancer registries** — a structural reason no incidence estimate exists.
- **Cumulative reported cases:** estimates range from **~40** (per the WHO 2020 soft tissue volume, cited in PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)) to **~50** (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)) to **~59** (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)). A Europe PMC search for "retiform hemangioendothelioma" returns 199 records, most of which are reviews, differential-diagnosis mentions, or related entities rather than new primary cases.

### For Genetic Etiology

**Not applicable — RHE is not a heritable disorder.**

| Parameter | Status |
|---|---|
| Inheritance pattern | **None.** Somatic, sporadic. Not AD/AR/X-linked/mitochondrial/polygenic. |
| Penetrance | Not applicable |
| Expressivity | Not applicable |
| Genetic anticipation | Not applicable (no repeat expansion) |
| Germline mosaicism | Not applicable; no reported case |
| Founder effects | Not applicable |
| Consanguinity | No role; not reported |
| Carrier frequency | Not applicable |

### Population Demographics

- **Sex ratio — genuinely conflicting across sources.** The 2010 review reports *"Female predominance 2 : 1"*. The Chinese series (n=8) was *"predominantly affecting females"*. A 2021 review states *"The preponderance of tumors occurs in females."* But the WHO 5th-edition skin volume says RHE occurs *"in children or young adults, **no sex predilection**"*, and the 2025 review reports a *"slight female predominance and no strong gender predilection."* **Recommended knowledge-base annotation: slight female predominance (approximately 1:1 to 2:1 F:M), contested.**
- **Fusion-status-dependent demographics (important and specific):** Antonescu et al. found *"YAP1-positive RHE occurred preferentially in males and lower limb, compared with negative cases."* The contrasting pattern in composite HE — *"All YAP1-positive composite hemangioendothelioma lesions occurred in female children at acral sites"* (ages 7–9) — is striking. **This is the only demographic sub-stratification with molecular correlation available for this entity** (PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/)).
- **Age distribution:** peak 2nd–4th decades; full range 6–78 years; mean ~29–40 depending on series.
- **Ethnic / geographic distribution:** **No predilection identified.** Cases are reported from Europe, North America, China, India, Pakistan, Japan, Korea, Brazil, Egypt and elsewhere — consistent with a worldwide, non-clustered distribution. **No endemic area, no founder population, no geographic variant distribution.** Note that apparent geographic patterns in the literature reflect publication practice, not biology.

---

## 10. Diagnostics

**Diagnosis is histopathological.** There is no serum biomarker, no imaging signature specific enough to be diagnostic, and no screening test. Clinical recognition is notoriously poor: *"Clinical recognition of RH is troublesome because of its non-specific appearance, with differential diagnosis comprising a variety of benign and malignant tumors clinically presenting as reddish nodules"* (PMID: [24282657](https://pubmed.ncbi.nlm.nih.gov/24282657/)). One case was clinically diagnosed as basal cell carcinoma (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)); a hepatic case was called a haemangioma on ultrasound and a liver abscess on CT (PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)).

### Clinical Tests

**Laboratory tests:** No diagnostic laboratory test. Routine bloods are normal. No LOINC-codable disease-specific assay.

**Biomarkers:** No circulating or serum biomarker. No FDA-recognised biomarker. The only tissue-level molecular biomarker is the **YAP1::MAML2 fusion** (present in 38%) and its IHC surrogate, **loss of YAP1 C-terminus staining**.

**Imaging studies** — supportive only, never diagnostic:
- **Ultrasound:** *"fairly well-defined, hypoechoic, lobulated with low internal blood flow"* (breast, PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)); *"well-demarcated tumor lesion, a slightly heterogeneous internal echo"* with internal vascularity on colour Doppler (PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)). In the liver, *"an irregular hyperechoic lesion with liquefaction in the center"* with **no contrast enhancement in any of the three phases** on CEUS (PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)).
- **MRI:** T2/STIR high signal; T1 post-gadolinium showing *"early contrast accumulation and gradual contrast accumulation in the late phase"* with early margin enhancement (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/); PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)).
- **CT:** solid enhancing mass; used for staging/extent. In the unresectable pelvic case, *"abnormal fluid-like density ill-defined in nature...dissecting into the medial proximal right thigh"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)).
- **PET-CT:** RHE **can be FDG-avid** despite being low-grade. SUVmax **3.11** in a male breast RHE — reported as the first documented FDG-accumulating RHE, with the authors suggesting *"FDG accumulation on PET may be useful for the diagnosis of RH"* (PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)). **Caveat: n=1; FDG avidity should not be used to exclude or confirm RHE.**
- **Dermoscopy:** May aid recognition; Mota et al. *"discuss the possible role of dermoscopy in facilitating the clinical recognition of this rare tumor"* (PMID: [24282657](https://pubmed.ncbi.nlm.nih.gov/24282657/)). A dermoscopic–pathological correlation was published in 2022 (PMID: [36159153](https://pubmed.ncbi.nlm.nih.gov/36159153/)). **Specific dermoscopic criteria were not retrievable in this session.**
- **Suggested RadLex/NCIT:** magnetic resonance imaging (NCIT:C16809), computed tomography (NCIT:C17204), ultrasound imaging (NCIT:C17230), FDG-PET (NCIT:C18282) — *suggested by inference; not individually verified in this session.*

**Functional tests / electrophysiology:** Not applicable.

**Biopsy and histopathology — the diagnostic standard**

*Architecture (the defining feature):* *"long arborizing blood vessels arranged in a retiform pattern (reminiscent of normal rete testis)"* (Calonje, PMID: [8291650](https://pubmed.ncbi.nlm.nih.gov/8291650)); *"infiltrative growth of elongated, branching vascular channels resembling the rete testis"* (WHO 5th ed.); channels are slender, elongated, thin-walled, and dissect between dermal collagen bundles.

*Cytology:* *"monomorphic hobnail endothelial cells"* — also described as *"hobnail or matchstick endothelium"* (PMID: [26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/)) and *"darkly staining hobnail or columnar endothelial cells"* (WHO 5th ed.). Scant cytoplasm; protuberant hyperchromatic nuclei bulging into the lumen; *"claw-like projections into the lumen"* (PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)).

*Additional features:* intraluminal papillary tufts with hyaline collagenous cores (Dabska-like, *"more conspicuous in PILA"*); hyaline fibrosis; prominent lymphocytic infiltrate around, within the lumen, and in the stroma.

*Atypia and mitoses — near-absent, and diagnostically critical:* *"Minimal cytological atypia with rare mitotic figures."* Calonje's cases showed *"no nuclear atypia, spindle cell proliferation...or more than rare mitotic figures."* This is the key discriminator from angiosarcoma: *"even in well-differentiated [cutaneous angiosarcoma], mitotic figures, cytologic atypia, variation in cellular size, and multilayering can be found, while there is almost no cytologic atypia and no mitotic activity in RH"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)).

*Proliferation index — variable, and a diagnostic pitfall:* Most cases show **Ki-67/MIB-1 ≈ 1%** (≤1% in a resection specimen, PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)). But an index of **~40%** was reported in one aggressive submandibular case (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)), and marked heterogeneity within a single tumour has been documented (1% overall but 40% in focal areas on biopsy). **A high Ki-67 does not exclude RHE but should prompt careful exclusion of angiosarcoma.**

**Immunohistochemistry**

| Marker | Expected result | Evidence |
|---|---|---|
| **CD31** | Positive (8/8 in one series; 3/3 in another) | PMID: [26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/); PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/) |
| **ERG** | Positive (consistently) | PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/); PMID: [39015637](https://pubmed.ncbi.nlm.nih.gov/39015637/) |
| **CD34** | Positive (5/7) | PMID: [26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/) |
| **FLI1** | Positive | PMID: [34340581](https://pubmed.ncbi.nlm.nih.gov/34340581/); WHO 5th ed. |
| **Factor VIII-related antigen** | Positive (5/8) | PMID: [26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/) |
| **D2-40 (podoplanin)** | **Variable/contested** — positive 1/2 in one series, negative in multiple reports, 1/4 focal in related CHE | PMID: [26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/); PMID: [37658696](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/) |
| **PROX1, VEGFR3** | Coexpressed with pan-endothelial markers per WHO 5th ed. (contested — a 2021 review reports most cases VEGFR-3 negative) | WHO 5th ed.; PMC8614966 |
| **HHV-8 (LANA-1)** | **Negative** — excludes Kaposi sarcoma | Multiple |
| **GLUT1** | **Negative** — excludes infantile haemangioma | Review-level |
| **YAP1 C-terminus** | **Lost** in fusion-positive cases — surrogate for YAP1 rearrangement | WHO 5th ed. ([PMID 41820009](https://www.jpatholtm.org/journal/view.php?doi=10.4132%2Fjptm.2026.01.09)) |
| **Synaptophysin** | Usually negative; **focal expression** occurs and links HHE to composite HE | WHO 5th ed.; PMID: [37658696](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/) |
| **c-MYC** | Negative (helps exclude radiation-associated angiosarcoma) | PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/) |
| **SMA** | Negative in tumour cells (highlights pericytes) | PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/); PMID: [37658696](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/) |

### Genetic / Molecular Testing

**Recommended approach:** Molecular testing is **adjunctive, not required** for diagnosis — the diagnosis rests on morphology plus endothelial IHC. Molecular testing is useful when morphology is equivocal (especially vs. composite HE or well-differentiated angiosarcoma).

- **Break-apart FISH for *YAP1* and *MAML2*** — the method used in the defining study: *"Custom probes made by bacterial artificial chromosomes (BAC) clones flanking the YAP1 and MAML2 genes...a positive score...interpreted when at least 20% of the nuclei showed a break-apart signal"* (PMID: [32991341](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)). **Useful, with ~38% sensitivity.** A FISH caveat: because the two genes are close together on 11q, the break-apart signals show *"a constant small gap"* consistent with inversion rather than translocation — interpretation requires awareness of this.
- **Targeted RNA sequencing (fusion panels)** — the definitive method. Panels documented in use: **TruSight RNA Fusion Panel** (Illumina MiSeq), **Archer FusionPlex Sarcoma Assay** (Ion Torrent S5), **MSK-Fusion**. These identify the exact breakpoint and detect non-canonical partners.
- **YAP1 C-terminus IHC** — a cheap, widely deployable surrogate for YAP1 rearrangement.

| Modality | Utility in RHE |
|---|---|
| **WGS** | No established role; never reported for RHE |
| **WES** | No role in diagnosis. Reported once in a related composite HE (PMID: [34791601](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)) |
| **Targeted DNA gene panels** | Low yield — DNA panels detect fusions poorly; RNA fusion panels are preferred |
| **Single-gene testing** | Not applicable (no germline gene) |
| **Chromosomal microarray** | **No role** — the causative inversion is balanced and CMA-invisible |
| **Karyotyping** | Not used clinically; the inversion is submicroscopic in practice |
| **FISH** | **Yes** — YAP1 and MAML2 break-apart (see above) |
| **Mitochondrial DNA testing** | No role |
| **Repeat expansion testing** | Not applicable |
| **Germline testing / GTR panel** | **Not indicated.** No germline predisposition; no GTR test exists for RHE |

### Omics-Based Diagnostics

- **RNA sequencing:** used, but only as a **targeted fusion assay** (above). No expression-based classifier.
- **Proteomics, metabolomics, epigenomics (methylation classifier), liquid biopsy / ctDNA:** **None available or reported for RHE.** No circulating-fusion-transcript assay has been developed.

### Clinical Criteria

**There are no published society diagnostic criteria, no DSM/ICD-based criteria, and no consensus checklist** for RHE. Diagnosis in practice requires: (1) characteristic retiform architecture of slender arborizing vessels, (2) hobnail endothelial morphology, (3) endothelial immunophenotype (CD31/ERG positive), (4) absence of significant atypia and mitoses, (5) HHV-8 negativity. Optional confirmation: YAP1 rearrangement or YAP1-C-terminus loss.

### Differential Diagnosis

| Entity | Distinguishing features |
|---|---|
| **Cutaneous angiosarcoma** (the principal and most consequential differential) | Older patients; *"marked atypia, mitotic activity, and particularly the absence of hobnail morphology"*; multilayering; variation in cellular size; infiltrative dissecting pattern without retiform architecture. MYC amplification/overexpression in radiation-associated cases. |
| **Papillary intralymphatic angioendothelioma (Dabska tumour)** | Now merged with RHE as HHE in WHO skin 5th ed. Historically: infants/children; proximal extremities (buttock, thigh); *"poorly defined proliferation of slit-like or dilated lymphatic channels"* with prominent intraluminal papillae and hyaline cores; typically D2-40/VEGFR-3 positive; *"lacks slender branching testicular network vessels."* *"EPA may be the hardest to distinguish from RHE, leaving the age of the patient to guide the diagnosis."* |
| **Kaposi sarcoma** | **HHV-8/LANA-1 positive** (RHE negative); spindled fascicles, slit-like vessels, plasma cell infiltrate, hyaline globules |
| **Composite hemangioendothelioma** | Requires *"at least 2 morphologically distinct vascular tumor elements"*; may contain retiform areas; shares YAP1::MAML2 — *"RHE and CHE represent a morphologic continuum"* |
| **Kaposiform hemangioendothelioma** | Infants; Kasabach–Merritt phenomenon; glomeruloid nests; D2-40 positive |
| **Epithelioid hemangioendothelioma** | Epithelioid cells in myxohyaline stroma; intracytoplasmic vacuoles; **WWTR1::CAMTA1** (CAMTA1 IHC) or **YAP1::TFE3** |
| **Targetoid hemosiderotic (hobnail) haemangioma** | Benign; small; targetoid clinical appearance; hobnail cells but no retiform infiltrative architecture |
| **Infantile haemangioma** | **GLUT1 positive** (RHE negative) |
| **Basal cell carcinoma / other reddish nodules** | Clinical mimics only; resolved on histology |

### Screening

**No screening program exists and none is justified** — the disease is far too rare, has no detectable precursor state, no germline predisposition, and no asymptomatic detectable phase. Newborn screening, carrier screening, and cascade screening are all **not applicable**.

---

## 11. Outcome / Prognosis

### Survival and Mortality

- **Disease-specific mortality: very low, approaching zero historically.** Calonje's defining series, with a **median follow-up of 7.25 years in 14 cases**, found RHE *"to be a low-grade neoplasm that recurs frequently but has a very low metastatic rate"*, with **no tumour-related deaths**. The 2010 review states RHE *"has a high local recurrence rate, however, rarely metastasizes and there have been no tumor-related deaths reported."* The 2025 review similarly reports *"no cases of distant metastasis or death from the disease have been reported."*
- **This "no deaths" statement is now outdated.** A 2025 JAAD Case Reports documents a **34-year-old man who died approximately 6 years after his first lesion**, following evolution RHE → composite HE → angiosarcoma with nodal, skeletal and pleural metastases; the proximate cause of death was *"septic shock and respiratory failure"* (PMID: [41362870](https://pmc.ncbi.nlm.nih.gov/articles/PMC12681793/)). **Knowledge-base note: record disease-specific mortality as "very rare but non-zero."**
- **5-/10-year survival rates:** **Not calculable.** No survival analysis has been performed for RHE. The entity is absent from SEER because of its /1 behaviour code. The registry figures for *malignant* hemangioendothelioma (3-year relative survival 65.2%, cause-specific survival 67.5%) **do not apply to RHE** and should not be imported into an RHE entry.
- **Life expectancy:** Expected to be **normal** with adequate surgical management.

### Morbidity and Function

- **Local recurrence is the dominant morbidity: ~50–60%.** *"RH demonstrates locally aggressive behavior as recurrence is reported in 60% cases"* (PMID: [33593408](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/)); *"local recurrence...in ~60% of the cases"* (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)); the 2010 review is slightly lower — *"RH recurs in almost half of the cases"*, with *"multiple recurrences...observed ranging from months to several years."* In the Chinese series (n=8, follow-up 18–67 months), **2/8 recurred**.
- **Regional lymph node metastasis: rare.** *"Metastasis to lymph nodes is seen in very few cases."* The 2010 review counted *"One case of regional lymph node metastasis"* and *"one soft-tissue metastasis."*
- **Distant metastasis: exceptional.** *"distant metastasis has been observed in a single case"*; liver metastasis reported once.
- **Functional disability:** driven by the extent of surgery. Documented radical procedures include *"Amputation of hand, disarticulation of toe, partial penectomy, and amputation of finger"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)). No ICF-coded disability data exist.
- **Quality of life measures:** **none applied** (see §3).

### Disease Course and Complications

- Repeated local recurrence requiring repeated surgery
- Ulceration, bleeding, secondary infection of exophytic lesions (*"ulceration and purulent discharge"*)
- Cosmetic disfigurement, particularly facial/periocular sites
- **Malignant transformation to angiosarcoma** — exceptional; the 2025 report notes *"transformation into AS is even less common with only 1 reported case to date that has convincingly demonstrated evolution from CHE to AS"*
- **Recovery potential:** Good. Complete excision with clear margins is usually curative for that episode, though lifelong recurrence risk persists.

### Prediction — Prognostic Factors

**Established (by consensus of case literature, not by formal multivariable analysis):**
1. **Margin status at excision — the dominant factor.** Negative wide margins are the single consistent predictor of non-recurrence. *"Due to the high recurrence rate of RH, the best treatment plan is wide local excision, ensuring negative tumor margins."*
2. **Adequacy of follow-up** — recurrences appear years later; loss to follow-up preceded the one fatal transformation case.

**Suggested but unvalidated:**
3. Large tumour size (range 1–30 cm reported)
4. High Ki-67/mitotic activity, cytological atypia (the 40%-Ki-67 case had the most aggressive behaviour)
5. Multiple prior recurrences — *"Patients with recurrent relapses may undergo malignant transformation or lymph node metastases"*
6. Deep/visceral location

**Prognostic biomarkers: none validated.** YAP1 fusion status has **not** been shown to predict outcome in RHE — Antonescu et al. correlated it with sex and site, not behaviour. The one genuinely prognostic molecular finding in this tumour family concerns a different entity: the composite HE with **PTBP1::MAML2** that *"displayed aggressive behavior with metastases"* (PMID: [32991341](https://pubmed.ncbi.nlm.nih.gov/32991341/)).

---

## 12. Treatment

**There is no clinical practice guideline, no NCCN pathway, and no prospective trial for RHE.** All recommendations are derived from retrospective case experience. No drug has regulatory approval for this indication.

### Surgical and Interventional — first-line and the only established curative modality

- **Wide local excision with histologically negative margins — treatment of choice.** *"Wide local excision with clear margins is the treatment of choice."* Orphanet: *"surgical excision with adequate tumor margins and monitoring for local recurrence."* One review specifies *"free margins of 2–3 cm...whenever feasible"* (PMID: [36561409](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)); a breast case used a *"3-cm wide, tumor-free margin"* with intraoperative frozen section and specimen mammography (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)). **No evidence-based optimal margin width exists** — the breast report notes *"no standards have been established for the preferred resection margin"* (PMID: [37027101](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)).
  - *NCIT:* **C94441** (Wide Local Excision) — "A surgical procedure in which normal tissue is cut out in addition to the lesion or tumor"
- **Mohs micrographic surgery** — a margin-sparing alternative, particularly for cosmetically or functionally sensitive sites; published as *"Casting a wider net: Mohs micrographic surgery for retiform hemangioendothelioma"* (PMID: [38780065](https://pubmed.ncbi.nlm.nih.gov/38780065/)) and listed among options in the 2025 review.
  - *NCIT:* **C28208** (Mohs Surgery) — "tissue is removed and immediately tested via frozen section; tissue continues to be removed until clear margins are achieved"
- **Regional lymph node dissection** — only when nodal metastasis is suspected or confirmed.
- **Radical/ablative surgery** (amputation, disarticulation, partial penectomy) — historically used for extremity and genital lesions; should now be weighed against margin-sparing alternatives.
- **Ultrasound-guided microwave ablation** — reported once, for hepatic RHE in a 61-year-old woman who *"underwent ultrasound-guided microwave ablation three times and has been followed up for 8 years with no tumor recurrence or metastasis."* The authors position it carefully: *"Surgical excision is still the first choice...however, for patients who refuse to undergo surgery or have surgical contraindications, ultrasound-guided microwave ablation is an alternative treatment option"* (PMID: [37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)). **n=1.**

### Radiotherapy

- **Adjuvant external beam radiotherapy** for positive margins, recurrence, or regional nodal disease. *"Radiotherapy has been reported to be successfully administered as adjuvant treatment for local as well as regional nodal RH recurrences."* One patient received **14 radiotherapy sessions** after extended resection for a recurrent transformed lesion (PMID: [39823973](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)).
- **Definitive chemoradiation for unresectable disease** — best-documented non-surgical regimen: **4140 cGy in 180 cGy fractions** (3D-conformal, GTV + 2 cm) with **concurrent weekly cisplatin 30 mg/m²**, in a 44-year-old man with unresectable groin/thigh/scrotal RHE. Outcome: complete clinical response at 6 months, **disease-free at 36 months**. The authors describe it as *"the first reported successful treatment of RH with low-dose cisplatin and moderate RT without surgical resection"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)). **n=1 — a strong anecdote, not a standard.**
  - *NCIT:* radiation therapy (C15313), cisplatin (C376) — *suggested; NCIT codes not individually verified in this session*

### Pharmacotherapy

- **Cisplatin** (radiosensitising, 30 mg/m² weekly) — see above. CHEBI:27899 (cisplatin) — *suggested; not independently verified.*
- **Recombinant interferon-alpha** — *"adjuvant immunotherapy with recombinant interferon alpha has been tried"* (PMID: [20936126](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)). Outcome data not retrievable.
- **Pazopanib** (multi-target VEGFR/PDGFR/KIT tyrosine kinase inhibitor) — used in the single fatal transformation case: the patient was started on *"pazopanib, a tyrosine kinase inhibitor used in the treatment of soft tissue sarcomas"*, but died of septic shock and respiratory failure (PMID: [41362870](https://pmc.ncbi.nlm.nih.gov/articles/PMC12681793/)). **No efficacy can be inferred.**
- **Topical/conservative options** — pulsed dye laser and imiquimod are mentioned as alternatives in one 2026 report (PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)); **no efficacy data retrieved.**
- **Sirolimus — a correction worth flagging.** Web search results in this session asserted that "sirolimus has demonstrated clinical benefit in retiform hemangioendothelioma." **I could not substantiate this.** The retrieved sirolimus literature concerns kaposiform hemangioendothelioma, epithelioid hemangioendothelioma, and vascular malformations. The 10-year paediatric series (11 children; 10 partial responses, 1 stable disease) does not list RHE among the treated conditions (PMID: [42626166](https://pubmed.ncbi.nlm.nih.gov/42626166/)). **Do not annotate sirolimus as an RHE treatment on current evidence.**

**Pharmacogenomics:** No PharmGKB or CPIC guidance specific to RHE. Standard cisplatin pharmacogenomic considerations (e.g. *TPMT*/*COMT* and ototoxicity) would apply generically, but no RHE-specific data exist.

### Advanced Therapeutics

- **Gene therapy, cell therapy, CAR-T, RNA-based therapy:** **none developed, none in trial.**
- **Targeted therapy — the clearest translational opportunity, currently untested in RHE.** The Hippo/YAP–TEAD axis is directly druggable, and the preclinical rationale is strong:
  - *"Treatment with YAP-TEAD inhibitors is sufficient to inhibit the viability of YAP1-MAML2-driven mouse tumors ex vivo"* (PMID: [36008139](https://pubmed.ncbi.nlm.nih.gov/36008139/))
  - *"YM-positive cancer cells were sensitive to YAP1/TEAD-targeted pharmacologic inhibition...establish[ing] the YM fusion as...a promising therapeutic target for cancers harboring the YM fusion"* (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/))
  
  **TEAD inhibitors are in human trials — but none enrol RHE.** From the ClinicalTrials.gov API: **NCT05228015** (IK-930, oral TEAD inhibitor; conditions include EHE, NF2-deficient tumours, and explicitly *"YAP1/TAZ Fusion Genes"*) — **status TERMINATED**; **NCT04665206** (VT3989; EHE, mesothelioma, NSCLC) — **RECRUITING**; **NCT06452160** (BGC515; EHE, mesothelioma) — **RECRUITING**. A patient with YAP1::MAML2-positive RHE might be eligible for NCT04665206 or a successor on the basis of the fusion, but **RHE is not a listed condition in any registered trial.**
- **Immunotherapy:** no RHE-specific data. Sarcoma basket trials (e.g. NCT02815995 durvalumab/tremelimumab) do not list RHE.

### Supportive and Rehabilitative Care

Wound care for ulcerated lesions; reconstruction and local tissue rearrangement after wide excision; prosthetic rehabilitation and physiotherapy after amputation. **No RHE-specific supportive care literature.**

### Experimental Treatments / Clinical Trials

**A full ClinicalTrials.gov query (condition = "hemangioendothelioma", 36 studies returned) found that none mention retiform hemangioendothelioma.** The trial landscape is dominated by sirolimus for kaposiform HE and by TEAD inhibitors / nab-sirolimus / trametinib / eribulin for epithelioid HE. Potentially relevant by mechanism or basket design:

| NCT | Title | Status | Relevance |
|---|---|---|---|
| [NCT04665206](https://clinicaltrials.gov/study/NCT04665206) | VT3989 in metastatic solid tumors | Recruiting | TEAD inhibitor; EHE/mesothelioma listed |
| [NCT06452160](https://clinicaltrials.gov/study/NCT06452160) | BGC515 in advanced solid tumors | Recruiting | TEAD inhibitor |
| [NCT05228015](https://clinicaltrials.gov/study/NCT05228015) | IK-930 oral TEAD inhibitor | **Terminated** | Explicitly listed "YAP1/TAZ Fusion Genes" |
| [NCT03967834](https://clinicaltrials.gov/study/NCT03967834) | MIRAS — immune characterisation of rare soft tissue sarcoma | Recruiting | Rare-sarcoma biology |
| [NCT03148275](https://clinicaltrials.gov/study/NCT03148275) | Trametinib in EHE | Completed | EHE only |

### Treatment Outcomes

- **Wide excision with negative margins:** the only modality with consistent evidence; **~40–50% remain recurrence-free** (inverse of the 50–60% recurrence rate).
- **Definitive chemoradiation:** 1/1 complete response, disease-free at 36 months.
- **Microwave ablation:** 1/1 disease-free at 8 years.
- **Pazopanib:** 1/1 progression and death.
- **Adverse events:** No RHE-specific AE data. Generic cisplatin and radiotherapy toxicity profiles apply. The paediatric sirolimus series (different conditions) reported *"proteinuria, hypokalemia, elevated serum creatinine, and hypercholesterolemia, with no serious infections observed"* (PMID: [42626166](https://pubmed.ncbi.nlm.nih.gov/42626166/)).

### Treatment Strategy — pragmatic algorithm synthesised from the case literature

1. **Biopsy → histological diagnosis** (retiform architecture + hobnail cells + CD31/ERG+ + HHV-8−, minimal atypia). Consider YAP1 FISH / YAP1-C-terminus IHC / RNA fusion panel if morphology is equivocal.
2. **Staging:** local MRI/US for extent; cross-sectional imaging for deep/visceral primaries or suspected nodal disease. Routine distant staging is low-yield given the rarity of metastasis.
3. **Resectable → wide local excision with histologically clear margins** (2–3 cm where anatomically feasible; Mohs for cosmetically/functionally critical sites). Intraoperative margin assessment where available.
4. **Positive/close margins → re-excision**; consider adjuvant radiotherapy if re-excision is not feasible.
5. **Unresectable → definitive radiotherapy ± concurrent low-dose cisplatin**; consider ablative techniques for visceral lesions.
6. **Nodal metastasis → regional lymphadenectomy ± radiotherapy.**
7. **Recurrent/transformed disease → re-biopsy to exclude angiosarcomatous transformation**; consider systemic therapy and molecular profiling for trial eligibility (TEAD inhibitors if YAP1-fusion-positive).
8. **Lifelong surveillance** — clinical examination 3-monthly for 2 years, imaging 6-monthly for 5 years, then annually (extrapolated from the breast protocol, PMID: [42630922](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)).

**Combination therapy:** only cisplatin + radiotherapy is documented. **Personalised/genotype-guided treatment:** no established approach; YAP1 fusion status is the only actionable biomarker candidate, and its clinical utility is **hypothetical**.

---

## 13. Prevention

**No prevention is possible or recommended for RHE.** It is a sporadic somatic neoplasm with no identified modifiable cause, no precursor lesion, and no germline risk.

- **Primary prevention:** **Not applicable.** No vaccine, no risk-factor modification. The only theoretically relevant exposure — therapeutic irradiation — is associated only anecdotally and could never justify altering cancer treatment decisions.
- **Secondary prevention (early detection):** **No screening program and no justification for one** (prevalence <1/1,000,000; no asymptomatic detectable phase). What substitutes for screening is **prompt biopsy of any persistent, slowly enlarging reddish/violaceous cutaneous nodule or plaque**, since clinical appearance is non-specific and early histological diagnosis enables curative wide excision.
- **Tertiary prevention (preventing complications in diagnosed patients) — this is where the real opportunity lies, and it is the single most actionable prevention item:**
  1. **Achieve histologically negative margins at the first excision** — the dominant determinant of recurrence.
  2. **Structured long-term surveillance** — recurrences occur years to decades later; the one fatal case involved three years lost to follow-up.
  3. **Re-biopsy any recurrence** to detect transformation to composite hemangioendothelioma or angiosarcoma early.
- **Immunization:** Not applicable (HHV-8 causality is unsupported, and no HHV-8 vaccine exists).
- **Genetic screening, carrier screening, PGD, prenatal testing:** **All not applicable** — no germline basis.
- **Risk stratification:** No validated model exists.
- **Behavioural interventions:** None identified.
- **Genetic counselling:** **Not indicated for disease risk.** Families can be reassured that RHE is somatic and carries no inherited risk to relatives or offspring — this reassurance is itself a useful counselling output.
- **Public health and environmental interventions:** Not applicable.
- **Prophylaxis:** None.

---

## 14. Other Species / Natural Disease

**No naturally occurring retiform hemangioendothelioma has been documented in any non-human species.** This section is largely a negative finding, and that negative should be recorded explicitly.

### Taxonomy

- **Homo sapiens** — NCBI:txid9606 — the only species with confirmed RHE.

### Breed

**Not applicable.** No breed predisposition; no VBO identifier applies.

### Genes / Orthologs

*YAP1* and *MAML2* are deeply conserved across vertebrates, and functional YAP1-MAML2 work has been done in mice (see §15). **However, I did not retrieve NCBI Gene IDs for the mouse, rat, zebrafish or dog orthologs in this session, and I am not stating them from memory.** The Alliance of Genome Resources / HomoloGene would be the appropriate source for a knowledge-base curator to fill this in.

### Natural Disease in Other Species

- **OMIA:** A search of OMIA for "hemangioendothelioma" returned **no matching phene entries**. There is no OMIA record for RHE or any hemangioendothelioma subtype.
- **Kaposiform hemangioendothelioma (a different entity):** reported in a 10-year-old dog — described as *"the first report of this vascular tumor occurring in a nonhuman animal species"* — and in cattle and one bird; also reported at the gastroduodenal junction in a cat (*Vet Res Commun* 2026). *"In veterinary medicine, this lesion is classified as an intermediate vascular tumor and is rare among animal species."*
- **Epithelioid hemangioendothelioma:** hepatic EHE reported in a dog; epithelioid/spindle-cell hemangioendothelioma reported in the brain of a dog and a 5-month-old calf (only 2 CNS cases in the veterinary literature).
- **Reptiles:** Thirteen Brazilian rainbow boas (*Epicrates cenchria*) in one colony developed *"multifocal cutaneous neoplastic processes consistent with hemangioma and hemangioendothelioma, with a differential diagnosis of angiomatosis"*, in a collection also affected by boid inclusion body disease; reptarenavirus was detected in cells within the neoplastic processes, and the authors conclude the findings *"hint towards an association of reptarenavirus infection and BIBD with neoplastic processes which is worth further investigations"* (PMID: [39504334](https://pubmed.ncbi.nlm.nih.gov/39504334/)). **These were not retiform hemangioendotheliomas, and the proposed viral association is explicitly preliminary.**
- **Hobnail morphology in animals:** Veterinary descriptions note that neoplastic endothelial cells lining narrow vasoformative slits *"frequently had a tall 'hob-nailed' configuration"* — but this is a descriptive morphological observation, **not** a diagnosis of RHE.

### Comparative Biology

- **Comparative pathology:** The dominant vascular endothelial malignancy in dogs is **hemangiosarcoma** (splenic, cardiac, cutaneous) — biologically far more aggressive than any human hemangioendothelioma and not a model for RHE. The intermediate-grade hemangioendothelioma category is poorly represented and inconsistently applied in veterinary pathology.
- **Evolutionary conservation of mechanism:** The Hippo–YAP/TAZ–TEAD axis is conserved from *Drosophila* (where *hippo*, *yorkie* and *scalloped* were discovered) through mammals — GO:0035329's definition names both the Drosophila *hpo* kinase and mammalian STK4/MST1 and STK3/MST2. So the *pathway* is deeply conserved even though the *disease* is not known outside humans.

### Transmission

**No zoonotic potential. No cross-species transmission. Not an infectious disease.** (The HHV-8 hypothesis is unsupported; even if HHV-8 were involved, it is a human-restricted gammaherpesvirus.)

---

## 15. Model Organisms

**There is no model organism, cell line, organoid, or xenograft of retiform hemangioendothelioma.** This is the single largest gap in the field, and it should be recorded as such. All available models address the *fusion* in non-endothelial contexts.

### Available models of the YAP1-MAML2 fusion (heterologous contexts)

**1. RCAS/tv-a somatic gene-transfer mouse model — Szulzewsky et al., *Genes Dev* 2022 (PMID: [36008139](https://pubmed.ncbi.nlm.nih.gov/36008139/))**
- *Type:* mammalian in vivo, somatic transgenic (not germline knock-in)
- *Design:* expression of YAP1-MAML2, and separately of constitutively active S127A/S397A-YAP1, in mice
- *Findings (verbatim):* *"expression of YAP1-MAML2 in mice induces tumors that resemble human YAP1 fusion-positive and NF2 mutant meningiomas by gene expression"*; *"YAP1-MAML2 primarily functions by exerting TEAD-dependent YAP activity that is resistant to Hippo signaling"*; *"Treatment with YAP-TEAD inhibitors is sufficient to inhibit the viability of YAP1-MAML2-driven mouse tumors ex vivo."*
- *Phenotype recapitulation for RHE:* **None.** The tumours are **meningioma-like, not vascular.** The model validates the fusion's oncogenic sufficiency and Hippo-resistance — mechanism steps 3–6 of §6 — but reproduces no feature of RHE morphology, site, or behaviour.
- *Limitations:* wrong lineage (meningeal, not endothelial), wrong anatomical compartment, no retiform architecture, no hobnail cytology, no recurrence biology.

**2. ES-2 human ovarian clear cell carcinoma line — Ni et al., *Mol Ther Oncol* 2024 (PMID: [39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/))**
- *Type:* in vitro human cell line + xenograft; the only system carrying an **endogenous** YAP1-MAML2 fusion
- *Findings (verbatim):* *"we employed YM-positive ES-2 ovarian cancer cells as a model to explore the roles of the YM fusion in cancer initiation and maintenance"*; *"YM exhibited transforming activity, as shown by its ability to induce focus formation in immortalized epithelial cells"*; *"YM depletion reduced cancer cell proliferation and survival both in vitro and in xenograft tumor models."*
- *Value:* the strongest evidence that the fusion is required for tumour *maintenance*, not merely initiation — directly relevant to therapeutic targeting.
- *Limitations:* epithelial, not endothelial; ovarian, not cutaneous; does not model RHE morphology or indolent clinical course.
- *Cellosaurus:* ES-2 — *identifier not retrieved in this session.*

**3. Focus-formation assay in immortalized epithelial cells** — in vitro transformation readout (same paper). Useful for structure–function dissection of the fusion domains.

### Models NOT available

| Model type | Status for RHE |
|---|---|
| Germline or conditional *Yap1-Maml2* knock-in mouse | **None reported** |
| Endothelial-specific (e.g. Cdh5-Cre / Tie2-Cre) fusion-expressing mouse | **None reported** — this is the obvious missing experiment |
| Patient-derived xenograft of RHE | **None** |
| RHE-derived cell line | **None** |
| Zebrafish, *Drosophila*, *C. elegans*, yeast model of RHE | **None** (though the Hippo pathway itself is well-modelled in fly and fish) |
| iPSC-derived endothelial model | **None** |
| Organoid / vascular organoid model | **None** |
| Induced (chemical/radiation/surgical) model | **None** |
| DepMap line annotated as RHE | **None** |

### Research Applications of Existing Models

What the current models *can* support: validation of Hippo-independence of the fusion; identification of YAP/TEAD target gene programmes; preclinical testing of TEAD inhibitors and YAP-TEAD interface disruptors; structure–function mapping of the fusion's bifunctional domains.

What they *cannot* support, and what an RHE model would be needed for: the origin of retiform vascular architecture and hobnail cytology; the basis of the indolent-but-recurrent natural history; the role of the lymphocytic infiltrate; the lineage question (blood-vascular vs lymphatic endothelium); the drivers of the ~62% fusion-negative cases; and the mechanism of angiosarcomatous transformation.

### Model Databases

MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, IMPC, MMRRC, Cellosaurus — **no RHE-specific entries retrieved from any of these.** A curator should expect negative results.

---

## Appendix A — Evidence Summary by Source Type

| Evidence type | Examples in this report |
|---|---|
| **Human clinical — case series** | Calonje 1994 (n=15, PMID 8291650); Antonescu 2020 (n=13 RHE, PMID 32991341); Lao 2015 (n=8, PMID 26705038); Chundriger 2021 (n=3, PMID 33593408); Linos 2024 (n=4 CHE, PMID 37658696) |
| **Human clinical — single case reports** | Hepatic (37333485), pleural (39015637), breast ×2 (37027101, 42630922), vulva (34340581), paediatric chest (25484427), medial canthus (36561409), unresectable groin (20936126), transformation to angiosarcoma (41362870), submandibular (39823973) |
| **Human — review / classification** | Folpe 2024 (38360216); Saleh 2023 (37059271); Kalmykova 2024 (39264472); WHO 5th-ed skin review (41820009); Biology 2021 (34827153/PMC8614966) |
| **Model organism** | Szulzewsky 2022 mouse (36008139); boid/reptile observational (39504334) |
| **In vitro / cell line** | Ni 2024 ES-2 (39624057) |
| **Molecular / sequencing** | Antonescu 2020 (FISH + RNA-seq); Linos 2024 (RNA-seq); Shen 2025 PILA (40738788); oral CHE WES (34791601) |
| **Registry / population** | Orphanet ORPHA:458763; Paulson 2023 US registry (non-RHE context, PMC10417180); ClinicalTrials.gov API |
| **Ontology / database** | MONDO, NCIT, HGNC, UBERON, CL, GO, HPO (all via live OLS4/HGNC/HPO queries) |
| **Computational** | None — no in silico study of RHE exists |

## Appendix B — Consolidated Ontology Annotations

| Domain | Term | Label | Verified this session |
|---|---|---|---|
| Disease | MONDO:0018713 | Retiform hemangioendothelioma | ✔ OLS4 |
| Disease | NCIT:C27511 | Retiform Hemangioendothelioma | ✔ OLS4 |
| Disease | ORPHA:458763 | Retiform hemangioendothelioma | ✔ |
| Disease | UMLS:C1304512 / SCTID:403982005 / MedGen:266274 / GARD:0021908 | — | ✔ MONDO xrefs |
| Phenotype | HP:0008069 | Neoplasm of the skin | ✔ OLS4 |
| Phenotype | HP:0100742 | Vascular neoplasm | ✔ OLS4 |
| Phenotype | HP:0031459 | Soft tissue neoplasm | ✔ OLS4 |
| Onset | HP:0003581 / HP:0011462 / HP:0410280 | Adult / Young adult / Pediatric onset | ✔ OLS4 |
| Gene | HGNC:16262 (YAP1), HGNC:16259 (MAML2) | — | ✔ HGNC REST |
| Biological process | GO:0035329 | Hippo signaling | ✔ OLS4 |
| Biological process | GO:0035330 / GO:0035331 / GO:0035332 | Regulation of Hippo signaling | ✔ OLS4 |
| Cell type | CL:0000071 | Blood vessel endothelial cell | ✔ OLS4 |
| Cell type | CL:0002138 | Endothelial cell of lymphatic vessel | ✔ OLS4 |
| Anatomy | UBERON:0001511 / 0004264 / 0004262 / 8480050 | Skin of leg / lower leg / upper leg / calf | ✔ OLS4 |
| Anatomy | UBERON:0002072 / 0002190 / 0011818 | Hypodermis / subcutaneous adipose tissue / superficial fascia | ✔ OLS4 |
| Intervention | NCIT:C94441 | Wide Local Excision | ✔ OLS4 |
| Intervention | NCIT:C28208 | Mohs Surgery | ✔ OLS4 |

## Appendix C — Highest-Priority Evidence Gaps

1. **No exome or genome of a pure RHE** — the driver in ~62% of cases is unknown.
2. **No endothelial-lineage model** of YAP1::MAML2 — the link from fusion to retiform/hobnail morphology is entirely unexplained.
3. **No methylation or expression profiling** — no classifier, no epigenetic data at all.
4. **Lineage ambiguity unresolved** — blood-vascular vs lymphatic endothelial origin; D2-40/PROX1/VEGFR3 findings are contradictory across series.
5. **No prognostic model and no prospective trial**; RHE is excluded from registries by its /1 behaviour code, so incidence and survival cannot be calculated.
6. **TEAD inhibitors have strong preclinical rationale but zero RHE clinical data** — RHE appears in no registered trial.
7. **No QoL instrument has ever been applied.**
8. **Nomenclature instability** — the WHO 5th-edition skin volume merges RHE with PILA as "hobnail hemangioendothelioma" while the soft tissue volume keeps them separate; knowledge-base mappings need to accommodate both.

---

**Sources:**
- [Calonje et al. 1994, Am J Surg Pathol — PMID 8291650](https://pubmed.ncbi.nlm.nih.gov/8291650)
- [Antonescu et al. 2020, Am J Surg Pathol — PMID 32991341 / PMC7773139](https://pmc.ncbi.nlm.nih.gov/articles/PMC7773139/)
- [Linos et al. 2024, Genes Chromosomes Cancer — PMID 37658696 / PMC10842102](https://pmc.ncbi.nlm.nih.gov/articles/PMC10842102/)
- [Folpe 2024, Hum Pathol — PMID 38360216](https://pubmed.ncbi.nlm.nih.gov/38360216/)
- [Saleh et al. 2023, Hum Pathol — PMID 37059271](https://pubmed.ncbi.nlm.nih.gov/37059271/)
- [Kalmykova et al. 2024, Virchows Arch — PMID 39264472](https://pubmed.ncbi.nlm.nih.gov/39264472/)
- [WHO 5th-edition skin tumours review, J Pathol Transl Med — PMID 41820009](https://www.jpatholtm.org/journal/view.php?doi=10.4132%2Fjptm.2026.01.09)
- [Chundriger et al. 2021, J Med Case Rep — PMID 33593408 / PMC7887779](https://pmc.ncbi.nlm.nih.gov/articles/PMC7887779/)
- [Song et al. 2025, Int J Surg Case Rep — PMID 39823973 / PMC11786691](https://pmc.ncbi.nlm.nih.gov/articles/PMC11786691/)
- [Lao et al. 2015, Zhonghua Bing Li Xue Za Zhi — PMID 26705038](https://pubmed.ncbi.nlm.nih.gov/26705038/)
- [Zhang et al. 2021, J Int Med Res — PMID 34340581](https://pubmed.ncbi.nlm.nih.gov/34340581/)
- [Ranga et al. 2014, Indian J Dermatol — PMID 25484427](https://pubmed.ncbi.nlm.nih.gov/25484427/)
- [Mota et al. 2013, Dermatol Pract Concept — PMID 24282657](https://pubmed.ncbi.nlm.nih.gov/24282657/)
- [Qin et al. 2023, Open Life Sci — PMID 37333485](https://pubmed.ncbi.nlm.nih.gov/37333485/)
- [Ullah et al. 2024, Case Rep Oncol — PMID 39015637](https://pubmed.ncbi.nlm.nih.gov/39015637/)
- [Hardy et al. 2025, JAAD Case Rep — PMID 41362870 / PMC12681793](https://pmc.ncbi.nlm.nih.gov/articles/PMC12681793/)
- [Arcaira et al. 2024, Int J Dermatol — PMID 38780065](https://pubmed.ncbi.nlm.nih.gov/38780065/)
- [Unresectable RHE chemoradiation, Sarcoma 2010 — PMID 20936126 / PMC2948930](https://pmc.ncbi.nlm.nih.gov/articles/PMC2948930/)
- [Szulzewsky et al. 2022, Genes Dev — PMID 36008139](https://pubmed.ncbi.nlm.nih.gov/36008139/)
- [Ni et al. 2024, Mol Ther Oncol — PMID 39624057](https://pubmed.ncbi.nlm.nih.gov/39624057/)
- [Shen et al. 2025, Pathology — PMID 40738788](https://pubmed.ncbi.nlm.nih.gov/40738788/)
- [Medial canthus RHE, J Cutan Aesthet Surg 2022 — PMID 36561409 / PMC9764955](https://pmc.ncbi.nlm.nih.gov/articles/PMC9764955/)
- [Breast RHE, J Surg Case Rep 2026 — PMID 42630922 / PMC13494904](https://pmc.ncbi.nlm.nih.gov/articles/PMC13494904/)
- [Male breast RHE with FDG uptake, Surg Case Rep 2023 — PMID 37027101 / PMC10082138](https://pmc.ncbi.nlm.nih.gov/articles/PMC10082138/)
- [Oral composite HE WES, Head Neck Pathol — PMID 34791601 / PMC9424484](https://pmc.ncbi.nlm.nih.gov/articles/PMC9424484/)
- [Cutaneous Vascular Neoplasms of Uncertain Biological Behavior, Biology 2021 — PMC8614966](https://pmc.ncbi.nlm.nih.gov/articles/PMC8614966/)
- [Dermawan et al. 2022, Genes Chromosomes Cancer — PMID 34862698](https://onlinelibrary.wiley.com/doi/abs/10.1002/gcc.23017)
- [Thongngam et al. 2026, World J Clin Pediatr — PMID 42626166](https://pubmed.ncbi.nlm.nih.gov/42626166/)
- [Broering Ferreira et al. 2024, PLoS One — PMID 39504334](https://pubmed.ncbi.nlm.nih.gov/39504334/)
- [Paulson et al. 2023, Cancer Med — PMC10417180](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10417180/)
- [Orphanet ORPHA:458763](https://www.orpha.net/en/disease/detail/458763)
- [MONDO:0018713 via EBI OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0018713)
- [MalaCards: Retiform Hemangioendothelioma](https://www.malacards.org/card/retiform_hemangioendothelioma)
- [HGNC YAP1](https://rest.genenames.org/fetch/symbol/YAP1) · [HGNC MAML2](https://rest.genenames.org/fetch/symbol/MAML2)
- [ClinicalTrials.gov API — condition: hemangioendothelioma](https://clinicaltrials.gov/api/v2/studies?query.cond=hemangioendothelioma)
- [NCI PDQ Childhood Vascular Tumors Treatment](https://www.cancer.gov/types/soft-tissue-sarcoma/hp/child-vascular-tumors-treatment-pdq)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 43 |
| On topic | 26 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:8291650` *(abstract only)*: "a distinctive form of low-grade angiosarcoma"
  - closest text in source: "Fifteen cases of a distinctive type of low-grade angiosarcoma of the skin are described"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 43 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 25 |
| Terms named correctly | 11 |
| Terms named as a **different** term | 11 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0018713` (11 mentions) - the report calls it "MONDO", "Disease"; MONDO calls it **retiform hemangioendothelioma**
- `NCIT:C27511` (4 mentions) - the report calls it "Retiform Hemangioendothelioma", "Disease"; NCIT calls it **Retiform Hemangioendothelioma**
- `HP:0008069` (3 mentions) - the report calls it "Phenotype"; HP calls it **Neoplasm of the skin**
- `HP:0100742` (2 mentions) - the report calls it "Phenotype"; HP calls it **Vascular neoplasm**
- `HP:0031459` (2 mentions) - the report calls it "Phenotype"; HP calls it **Soft tissue neoplasm**
- `GO:0035329` (4 mentions) - the report calls it "Biological process"; GO calls it **hippo signaling**
- `CL:0000071` (3 mentions) - the report calls it "Cell type"; CL calls it **blood vessel endothelial cell**
- `CL:0002138` (3 mentions) - the report calls it "Cell type"; CL calls it **endothelial cell of lymphatic vessel**
- `UBERON:0000014` (1 mention) - the report calls it "suggested, not independently verified"; UBERON calls it **zone of skin**
- `UBERON:0002067` (1 mention) - the report calls it "suggested, not independently verified"; UBERON calls it **dermis**
- `NCIT:C28208` (1 mention) - the report calls it "Intervention"; NCIT calls it **Mohs Surgery**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002072` (2 mentions) - the report calls it "Hypodermis (subcutis)"; UBERON calls it **hypodermis**
- `NCIT:C16809` (1 mention) - the report calls it "Suggested RadLex/NCIT:** magnetic resonance imaging"; NCIT calls it **Magnetic Resonance Imaging**, and lists "Nuclear Magnetic Resonance Imaging" among its other names
- `NCIT:C94441` (1 mention) - the report calls it "Intervention"; NCIT calls it **Wide Local Excision**, and lists "Wide Resection" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0018713` - called "MONDO", "Disease"
- `NCIT:C27511` - called "Retiform Hemangioendothelioma", "Disease"
- `ORPHA:458763` - called "Orphanet", "Disease"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `UMLS`, `SCTID`, `GARD`.