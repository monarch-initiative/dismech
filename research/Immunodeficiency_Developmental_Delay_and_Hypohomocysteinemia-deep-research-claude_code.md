---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-25T00:49:35.582173'
end_time: '2026-12-25T01:12:53.720637'
duration_seconds: 1398.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Immunodeficiency, Developmental Delay, and Hypohomocysteinemia
  mondo_id: MONDO:0060591
  category: Mendelian
  causal_genes: NFE2L2
  omim_id: OMIM:617744
  synonyms: not recorded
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 42
  total_cost_usd: 4.284229774999999
  session_id: 68937ec5-cde9-47d8-97f5-9185e446c93f
  stop_reason: end_turn
  permission_denials: 9
  denied_tools:
  - Bash
  - Write
  tool_calls: 226
  retrieval_calls: 217
  assistant_text_blocks: 6
citation_count: 42
reference_validation:
  total_references: 31
  verified: 28
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.097
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:42260890
  quotes_not_checkable: 1
  relevance_assessed: 28
  on_topic: 8
  unresolved_references:
  - DOI:10.1038/s41467-017-00932-7
  - DOI:10.70962/jhi.20250003
  - DOI:10.64898/2026.06.30.735631
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 122
  verified: 102
  not_found: 0
  obsolete: 0
  unverifiable: 16
  confabulation_rate: 0.0
  labels_checked: 87
  labels_matching: 77
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: MONDO:0850071
    reported_labels:
    - developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia
      syndrome
    - OLS4
    ontology_label: developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia
      syndrome
  - term_id: HP:0410178
    reported_labels:
    - Elevated circulating glucose-6-phosphate dehydrogenase activity
    - elevated erythrocyte G6PD
    ontology_label: Elevated circulating glucose-6-phosphate dehydrogenase activity
  - term_id: UBERON:0002048
    reported_labels:
    - Respiratory/skin:** lung
    ontology_label: lung
  - term_id: MONDO:0015517
    reported_labels:
    - common variable immunodeficiency
    - CVID
    ontology_label: common variable immunodeficiency
  - term_id: NCBITaxon:9606
    reported_labels:
    - Homo sapiens
    - Taxonomy/orthologs:** human *NFE2L2* Gene 4780
    ontology_label: Homo sapiens
  labels_variant: 5
  not_configured: 4
  not_configured_terms:
  - OMIM:617744
  - Orphanet:619979
  - ORPHA:619979
  - GARD:0022468
  service_unreachable: 7
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Immunodeficiency, Developmental Delay, and Hypohomocysteinemia
- **MONDO ID:** MONDO:0060591 (if available)
- **Causal gene(s):** NFE2L2
- **OMIM:** OMIM:617744
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Immunodeficiency, Developmental Delay, and Hypohomocysteinemia** covering all of the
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


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

## Huppke et al. 2017, Nature Communications (PMC5635015): clinical extraction

**Access status**
- **EBI Europe PMC** (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5635015/fullTextXML`, HTTP 200, XML): I read the verbatim text from the start through about character 79,828 of 123,724, which covers the abstract, Results, Table 1, Discussion, and most Methods. The tool returned a model-generated summary for the last ~43,900 characters. Parts of this report that rest only on that summary are marked. Re-fetching does not change the split.
- **PMC** (`https://pmc.ncbi.nlm.nih.gov/articles/PMC5635015/`, HTTP 200): returned a reCAPTCHA "Checking your browser" page, not article text. I did not retry, since a repeat would hit the same block.
- **Reporting limit:** this source is non-preapproved, so I cannot reproduce the full abstract verbatim. The abstract, and the full text, are available at the DOI below. The content below is paraphrased, with quotes kept short.

**Identifiers and dates**
- Title: "Activating de novo mutations in NFE2L2 encoding NRF2 cause a multisystem disorder."
- Authors: Huppke P (corresponding), Weissbach S, Church JA, Schnur R, Krusen M, Dreha-Kulaczewski S, Kühn-Velten WN, Wolf A, Huppke B, Millan F, Begtrup A, Almusafri F, Thiele H, Altmüller J, Nürnberg P, Müller M, Gärtner J. Huppke P and Weissbach S are flagged as equal contributors.
- Journal: Nature Communications, volume 8, article number 818, 2017.
- DOI: 10.1038/s41467-017-00932-7. PMID 29018201. PMCID PMC5635015.
- Received 29 Dec 2016. Accepted 7 Aug 2017. Published online 10 Oct 2017 (PMC release the same day).
- License: CC BY 4.0.

**Abstract (paraphrased)**
NRF2, encoded by NFE2L2, is the master regulator of the stress defense in mammalian cells. Somatic NFE2L2 mutations that raise NRF2 levels promote survival and drug resistance in cancer. The authors show that the same mutations occur as inborn de novo changes and cause an early-onset multisystem disorder with failure to thrive, immunodeficiency, and neurological symptoms. NRF2 accumulation misregulates gene expression and shifts cytosolic redox balance. The authors propose that white matter lesions, hypohomocysteinaemia, and increased G6PD activity together allow early diagnosis and treatment.

### Table 1: clinical summary (restated by row)

Patient columns: P1 = c.239C>A, p.T80K; P2 = c.241G>A, p.G81S; P3 = c.91G>A, p.G31R; P4 = c.235G>A, p.E79K. "+" means present, "−" absent, "↔" normal, "↑" or "↓" high or low, "ND" not done, "NA" not applicable.

| Row | P1 | P2 | P3 | P4 | Reference (as given) |
|---|---|---|---|---|---|
| Inheritance | De novo | De novo | De novo | De novo | |
| Sex | Male | Male | Male | Female | |
| Age (years) | 9 | 13 | 14 | 1.8 | |
| Dystrophy | + | + | + | + | |
| Short stature | − | + | + | NA | |
| Delayed bone age | − | + | + | NA | |
| Muscle weakness | + | − | + | − | |
| Mild developmental delay | + | + | + | + | |
| Learning disability | + | + | + | NA | |
| Chronic headaches | + | + | − | NA | |
| Recurrent lung infections | + | + | + | + | |
| Recurrent skin infections | + | + | + | − | |
| Heart | none (−) | thickened bicuspid aortic valve | atrial septal defect, cardiomyopathy | atrial septal defect | |
| Homocysteine (µmol/l) | ↓ 2.9 | ND | ↓ 1.6 | ↓ 3 | 5.5–16.2 |
| Creatinine (µmol/l) | ↓ 16.8 | ↓ 31 | ↓ 26.5 | ↓ 33 | 53–80 |
| AST (U/l) | ↑ 73 | ↔ 25 | ↑ 57 (intermittent) | ↔ 21 | 26–55 |
| ALT (U/l) | ↑ 107 | ↑ 33 | ↑ 75 (intermittent) | ↔ 7 | 11–30 |
| IGF1 | ↓ | ↓ | ↓ | ND | Age-specific lab range |
| GSR (U/g Hb) | ↑ 19.7 | ND | ND | ND | 5.0–11.0 (see inconsistencies) |
| G6PD (U/g Hb) | ↑ 29.4 | ND | ↑ 14.4 | ND | 7.2–10.5 |
| IgA (mg/dl) | ↔ 138 | ↓ 47 | ↓ 52 | ↓ 28 | 62–236 |
| IgG (mg/dl) | ↔ 1110 | ↓ 541 | ↓ 494 | ↓ 319 | 698–1560 |
| IgM (mg/dl) | ↔ 99 | ↓ 21 | ↓ 18 | ↔ 130 | 31–179 |
| Switched memory B cells | ↓ | ND | ↓ (<1/µl) | ND | |
| Pneumovax response | ↓ positive for 1 of 6 serotypes | ↓ positive for 2 of 10 | ↓ positive for 2 of 23 | NA | Positive if >1.3 µg/ml in ≥70% of serotypes tested |

Table footnotes: AST/ALT intermittently elevated (normal at other times); age-specific laboratory range for IGF1; the Pneumovax cut-off as above.

**Not in Table 1, and not found in the text I read:** T-cell counts, IQ (the IQ of 74 is in the P1 text only), cystine as a separate row (the paper reports cysteine in text, see below), and glutathione levels (the paper measured GSR activity instead). The table has no MRI row; MRI is described in the text.

### Case descriptions (Results)

**Patient 1 (c.239C>A, p.T80K).** Second child of non-consanguineous parents from India. Presented to the Göttingen pediatric neurology department at age 6 with suspected multiple sclerosis. Since the first year of life he had repeated admissions for poor weight gain, growth retardation, and recurrent lung and skin infections. From early on he had generalized weakness, fatigue, and difficulty walking long distances. Examination: shy, underweight, and growth-retarded; weight 16 kg (below 3rd percentile), length 112 cm (3rd), BMI 12.6 (below 3rd), OFC 50 cm (3rd). No focal neurological signs or dysmorphic features, but easily fatigued on exertion. IQ 74. Laboratory: signs of liver damage, homocysteine 2.9 µmol/l, cysteine 5.0 µmol/l (age reference 5–45), blood lactate 2.8 mmol/l (0.5–2.2), CSF lactate 2.0 mmol/l (1.1–1.8). The Discussion adds that CSF showed oligoclonal bands.

**Patient 2 (c.241G>A, p.G81S).** 13-year-old Caucasian boy from New Jersey. Whole exome sequencing was done for an undiagnosed disorder with recurrent sinus, lung, and skin infections; short stature with delayed bone age; feeding problems with recurrent choking and aspiration; severe failure to thrive; mild developmental delay; absence seizures; and chronic headaches. Also silvery-blonde hair, malar and plantar erythema, borderline liver enlargement, a bicuspid aortic valve with thickened cusps, intermittent tremor, and a hypernasal, hoarse voice. Labs: hypogammaglobulinemia, IgA deficiency, poor polysaccharide response. MRI pattern similar to P1.

**Patient 3 (c.91G>A, p.G31R).** From Los Angeles. History of combined immune deficiency, short stature, failure to thrive, mild developmental and speech delay, and eczematous lesions of the face and neck. Exome sequencing found the de novo variant in the DLG motif. Reduced homocysteine (1.6 µmol/l). MRI pattern similar to P1 and P2. Table 1 adds male sex, age 14, muscle weakness, an atrial septal defect with cardiomyopathy, and raised G6PD.

**Patient 4 (c.235G>A, p.E79K).** 20-month-old Qatari girl (Table 1 gives 1.8 years). Born at term as one of non-identical twins to non-consanguineous parents. Intrauterine growth restriction, birth weight 1.7 kg (below 3rd percentile). Mild dysmorphic features and developmental delay, especially fine motor skills. Common primary immunodeficiency with NK-cell dysfunction was suspected because of recurrent severe chest infections. No MRI had been done. Plasma cysteine 16.0 µmol/l (age reference 16–84). The variant is in the ETGE motif.

### MRI findings
- **P1 (T2-weighted, Fig. 1a):** bilateral periventricular and subcortical white matter hyperintensities, with infratentorial and spinal structures spared. No contrast enhancement. Unchanged on serial scans over 3 years. MR spectroscopy: reduced N-acetylaspartylglutamate and creatine, normal lactate in grey and white matter. Quantitative MT saturation (MT sat) maps, a myelin measure, showed a distinct myelin deficit, most marked occipitally, with values close to grey matter (Fig. 1d).
- **P2 and P3 (FLAIR, Fig. 1b, c):** multiple small or larger confluent hyperintense lesions, described as similar to P1.
- **Interpretation (Discussion):** the pattern resembles multiple sclerosis, but there was no enhancement and no dissemination in time, so MS was judged unlikely. The authors note that mild lactate elevation in blood and CSF was not seen on proton MRS. They suggest leukoencephalopathy may come from toxic metabolites or an energy deficit, and compare it to mitochondrial disorders.
- P4 has not had MRI.

### Treatment and outcome

- **Diet:** no dietary intervention is described in the text I read.
- **Ascorbic acid:** in vitro, P1 fibroblasts were treated with 0.1 to 1 mM for 24 h. Effect was weaker and inconsistent. In the patient, it was given orally at 200 mg once daily together with luteolin.
- **Luteolin:** in vitro, 50 µM for 24 h reduced NRF2 protein by up to 90% and reduced AKR1B10 and AKR1C1 mRNA. In the patient, it was given orally at 50 mg once daily.
- **P1 outcome after 6 months (Results and Discussion):** elevated liver enzymes normalized; homocysteine unchanged; infections less frequent and less severe; he could carry his school bag and attend sport lessons for the first time; school performance improved; per the Discussion, muscle strength and endurance increased. The Discussion says "No side effects were reported." The authors call the result "clearly a preliminary result to be viewed with caution as only one patient has received treatment so far." Outcome is largely parent-reported.
- **Immunoglobulins (IVIG):** given to P2 and P3, and did not reduce the frequency or severity of respiratory infections. The authors suggest pre-existing lung and sinus disease and possibly T-cell dysfunction as reasons.

### How variants were identified

- **P1:** Mendeliome sequencing (4,813 disease-associated genes, TruSight One panel, Illumina MiSeq, 2×150 bp) of the patient and both parents (trio). Mean coverage 71–80×. Analysis used the Varbank pipeline v2.14 on hg19 with BWA-aln and GATK. Filters: high-quality calls; rare variants (MAF ≤0.005 in 1000 Genomes, ESP6500, and ExAC); predicted to alter protein or splicing (MaxEntScan). DeNovoGear was used for de novo calls. False positives were reduced using an in-house database of 511 epilepsy exomes. dbNSFP v3.0a was used for predictions. Phenotype links were checked in OMIM, Orphanet, and ClinVar. Only one plausible variant remained: NFE2L2 c.239C>A, predicted damaging by 7 of 10 tools and absent from ExAC. Three further NFE2L2 patients were found through GeneMatcher.
- **P2 and P3:** whole exome sequencing at GeneDx (Clinical Research Exome kit, Agilent), with parents.
- **P4:** exome sequencing; the method details are not in the text I read.
- **De novo status:** Table 1 lists all four as de novo. Each variant was confirmed by Sanger sequencing (Supplementary Fig. 1). Conservation was assessed with PhastCons and GERP. Ten in silico tools were used (SIFT, PolyPhen2, Provean, LRT, MutationTaster, MutationAssessor, FATHMM, VEST, MetaSVM, MetaLR). Population-database results for the other three variants are in the supplement, which I did not read.
- **Cancer databases:** the COSMIC database shows that all four variants have been reported in various cancers.
- **Cell validation:** NFE2L2 status of the fibroblasts was checked by Sanger sequencing.

### Functional and biochemical data

- P1 fibroblasts vs two controls: higher NRF2 protein; higher GCLM, GSR, G6PD, ME1, TXNRD1, PRDX1, HMOX1, and ABCC1 expression. The strongest rise was in AKR1C1 and AKR1B10. GCL expression rose about 2-fold.
- Cytosolic redox (roGFP1): relative oxidation 52.9 ± 6.1% in controls vs 20.6 ± 2.6% in P1, giving redox potentials of −287.5 ± 4.4 and −309.6 ± 2.1 mV. The authors say this is "22 mV more negative" in P1.
- In blood: G6PD 29.4 U/g Hb in P1 (about 3-fold the upper reference) and 14.4 in P3. GSR 19.7 U/g Hb in P1. The Discussion states "3-fold elevation of G6PD activity and 2-fold of GSR activity."
- Fibroblasts were available only from P1. Patients 2 and 3 refused skin biopsy.

### Discussion highlights

- **Cancer:** somatic DLG and ETGE missense changes in NRF2 occur in many cancers and are linked to poor prognosis. The authors cite Shibata et al. on binding loss in ETGE and DLG mutants. The Discussion does not assess cancer risk in these four patients. I did not find a patient cancer-risk statement in the text I read.
- **Hypohomocysteinaemia:** attributed to NRF2 driving glutathione synthesis. Homocysteine feeds glutathione through the transsulfuration pathway (half of cysteine for glutathione in HepG2 cells), and cysteine is the limiting substrate. Glutamate–cysteine ligase is the rate-limiting enzyme.
- **Keap1-null mice:** Wakabayashi et al. (2003) reported growth retardation and death by about postnatal day 21. In the patients, birth measurements were normal, so the authors argue the disorder is primarily postnatal and early diagnosis could allow pre-symptomatic treatment.
- **Newborn screening:** homocysteine and G6PD are included in many newborn screening programs, which the authors see as a route to early diagnosis.
- **Therapy proposals:** caution against drugs that raise NRF2, such as dimethyl fumarate (DMF), which is in clinical use. Luteolin and ascorbic acid were chosen as widely considered harmless. The authors also mention a KEAP1-independent route via GSK-3 phosphorylation and βTrCP-mediated degradation of NRF2 as a possible approach.
- **Immunology:** the authors call the infection pattern "surprising" given mouse data showing NRF2 protects against sepsis. They point to lower immunoglobulins, fewer switched memory B cells, and no pneumococcal antibody response.

### Limitations stated or implied in the text

- Luteolin result is a single, parent-reported case, described as preliminary.
- Functional and molecular work comes from one patient's fibroblasts, with two controls in some figures and three independent replicates in most assays. Patients 2 and 3 refused skin biopsy.
- CSF oligoclonal bands and lactate data are available for P1 only. P2 and P3 had no CSF analysis, and proton MRS was done only in P1.
- IVIG and infection outcomes are confounded by existing lung and sinus disease.
- The authors offer the mechanism for the neurological findings as speculative ("One can only speculate").
- There is no dedicated limitations section in the text I read.

### Inconsistencies noticed in the text

- **Variant nomenclature:** the Discussion calls the P1 change "p.T80R," while the rest of the paper uses p.T80K. The Discussion's p.T80R refers to Shibata et al.'s study.
- **Calibration:** the Results section gives 10 mM H2O2 for oxidation and 5 mM DTT for reduction. The Methods and Fig. 3 legend give 5 mM H2O2 and 10 mM DTT.
- **GSR reference range:** the Results text gives 50–110 U/g Hb, while Table 1 gives 5.0–11.0 U/g Hb.
- **Age of P1:** the text says he presented at 6 years, while Table 1 lists 9 years. The table may reflect a later time point.
- **Age of P4:** the text says 20 months; Table 1 says 1.8 years (about 22 months).
- **Cysteine vs cystine:** the paper reports cysteine, not cystine, and only for P1 and P4 (P2 and P3 not investigated).

### Items I could not verify
- Full abstract and full verbatim text (reporting limit).
- The Data availability and Acknowledgements statements came only from the model summary in the EBI tool output. The summary says data are "available from the corresponding author upon request." Treat this as unverified against the original.
- Supplementary material, the statistics section, and the reference list were not read.
- PMC full text was not reachable.

**Summary:** The IUIS entries (2019 and 2024) and the Treatable ID review all describe NFE2L2 as gain-of-function ("activating" or "superactivity"), not deficiency. The only deletion case (Medicine 2026) is a loss-of-function-type event, and it is a 2-patient report, not an IMDDHH series.

**1. PMC13246097 (Medicine 2026;105(23):e49153, DOI 10.1097/MD.0000000000049153)**
- Case 2 is a 5-year-old boy with chronic wet cough, recurrent wheeze, rhinosinusitis, and an obstructive defect. The text says IgE "was markedly elevated at 5607 IU/L."
- Genetics: DNAH9 compound heterozygotes plus an NFE2L2 exon 2–5 deletion (chr2:178095514-178098999), classified as a VUS (PM2).
- Inheritance: the text says the deletion was "heterozygous," but Table 2 lists it as "Compound heterozygous." The text also says "parental testing did not identify the NFE2L2 deletion, supporting a de novo event."
- Interpretation: the authors call NFE2L2 a possible modifier and say "this model remains hypothetical." They add that "direct functional evidence for NFE2L2 as a PCD modifier is lacking."
- Homocysteine: no patient-level value is reported. The only homocysteine term is the Table 2 disease label, "Immunodeficiency, developmental delay, hypohomocysteinemia."
- Case 1 has no NFE2L2 variant.

**2. PMC12829761 (IUIS 2024 update; J Hum Immun 2025, DOI 10.70962/jhi.20250003)**
- NFE2L2 is in **Table 2**, "CIDs with associated or syndromic features," section "9. Other defects."
- Row (verbatim): disease "Activating de novo mutations in nuclear factor, erythroid 2–like (NFE2L2)"; inheritance AD; OMIM 617744; T cells "Not reported"; B cells "Decreased switched memory B cells"; Ig "Hypogammaglobulinemia, decreased antibody responses."
- Features (verbatim): "Recurrent respiratory and skin infections; growth retardation, developmental delay; white matter cerebral lesions; increased level of homocysteine; increased expression of stress response genes."
- No reference number is printed in the row.

**3. PMC7082301 (IUIS 2019 update; J Clin Immunol 2020;40:24–64, DOI 10.1007/s10875-019-00737-x)**
- Same location: **Table 2**, section "9. Other defects."
- Row (verbatim): "Activating de novo mutations in nuclear factor, erythroid 2- like (NFE2L2)"; AD; OMIM 617744; T cells "Not reported"; B cells "Decreased switched memory B cells"; Ig "Hypogammaglobulinemia, decreased antibody responses"; features are the same as in item 2.
- The footnote lists "NFE2L2 [44]" among the new IEIs.

**4. Patient search**
- **PMC12921212** (Sci Rep 2026, Eastern Iranian PID cohort, WES in 99 patients): **Yes.** Table 2 row (verbatim): NFE2L2, "Homo (AD)," c.745G > T (p.Ala249Se), exon 5, NM_006164.5, "VUS (PM2, BP4)," "Novel," disease "IMDDHH (617,744)." The footnote defines IMDDHH as "immunodeficiency, developmental delay, and hypohomocysteinemia." The paper gives no patient narrative. The "Ser" in the protein change is probably a typo for p.Ala249Ser, and "Homo (AD)" is internally inconsistent.
- **PMC11087740** (Open Life Sci 2024, short-stature WES, 56 subjects): **No patient or IMDDHH.** NFE2L2 appears only in gene tables. Table 1 (verbatim): "OMIM: 617744," "AD," "Maternal heterozygosis." Table 2 (verbatim): NM_006164, chr2, c.160C>T, p.Leu54Phe. The discussion does not mention NFE2L2 (from summary of the tail).

**5. PMC8042729 (Orphanet J Rare Dis 2021;16:170, Treatable ID review)**
- NFE2L2 deficiency is **not** listed. The entry is "NRF2 superactivity (synonym: immunodeficiency, developmental delay, and hypohomocysteinemia)," marked as a new treatable ID.
- Table 3, "Overview of all causal therapies" (verbatim rows):
  - Ascorbic acid (vitamin and trace element), evidence "4 to 5," effect "A," reference [132].
  - Luteolin (pharmacological), evidence "4 to 5," effect "A," reference [132].
- Footnote: effect A is "improves psychomotor/cognitive development/IQ." For evidence, the footnote says "If only one patient was reported, we assigned level" 4 to 5. The Table 2 gene/AD entry was seen only in summary.

**6. Saturation-seq preprint (Europe PMC search JSON)**
- Title: "Saturation-seq integrates single-cell saturation genome editing and RNA-seq to quantify NFE2L2 (NRF2) variant effects."
- DOI 10.64898/2026.06.30.735631; bioRxiv preprint (PPR1271599); first published 2026-07-04; pubYear 2026; 14 authors, first Strauss ME, last Adams DJ.
- Abstract quotes: "characterize 230 variants in the recurrently mutated N-terminal region of NFE2L2 (NRF2)"; "scores separate pathogenic/benign truthset variants with >90% accuracy"; "as well as a rare NFE2L2 germline variant linked to a developmental syndrome."

**Files and URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13246097/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12829761/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7082301/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12921212/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11087740/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8042729/fullTextXML
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&query=%22NFE2L2%22%20AND%20%22Saturation-seq%22

The sources are not preapproved, so quotes are kept short. Several passages above come from model-extracted summaries of unread stretches. I flagged those where they matter. Parts of the Table 2 gene list in item 5 and the discussion in item 4b rest on summaries.

The searches are finished. I'm checking the last gene IDs, then I'll write the report.

# Immunodeficiency, Developmental Delay, and Hypohomocysteinemia (IMDDHH): Disease Characteristics Report

**Identity check.** This report covers MONDO:0060591 (immunodeficiency, developmental delay, and hypohomocysteinemia), OMIM 617744. The causal gene is **NFE2L2**, HGNC:7782 (NFE2L2), at 2q31.2, which encodes the transcription factor NRF2 ([HGNC](https://rest.genenames.org/fetch/symbol/NFE2L2)). The disease results from heterozygous, de novo, **activating** missense variants, not from loss of function ([Huppke 2017, PMID 29018201](https://pubmed.ncbi.nlm.nih.gov/29018201/)).

**Evidence base.** Almost everything known clinically comes from one paper describing **four unrelated patients**: Huppke et al., *Nat Commun* 2017;8:818, [PMID 29018201](https://pubmed.ncbi.nlm.nih.gov/29018201/), [PMC5635015](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5635015/fullTextXML), published 10 October 2017. "Huppke 2017" below means this source. My searches (PubMed, Europe PMC, its 68 citing records and the web) found no second well-documented case with an activating variant. Three later reports of other NFE2L2 variants are assessed in Section 4.

**Access limits.**
- The OMIM pages refused automated access, so OMIM content is indirect (ClinVar, HPO, search extracts).
- The Huppke main text and Table 1 were read. The supplement was not.
- All frequencies are counts out of at most four patients and are not population estimates.

**Points a curator should know first**
1. **Homocysteine is low.** The IUIS 2019 and 2024 tables list "increased level of homocysteine" for this disease ([PMC7082301](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7082301/fullTextXML); [PMC12829761](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12829761/fullTextXML)). This contradicts the primary data (1.6–3.0 µmol/l; reference 5.5–16.2) and appears to be an error.
2. **Mondo has two terms for apparently one disease.** MONDO:0060591 maps to OMIM:617744. MONDO:0850071 (developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome) maps to Orphanet:619979 ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0850071)). Orphanet itself maps 619979 exactly to OMIM 617744, so these are merge candidates.
3. **Some HPO annotation counts differ from the paper's Table 1** (see Section 3).

---

## 1. Disease Information

**Overview.** IMDDHH is an ultra-rare, early-onset, autosomal dominant multisystem disorder. The abstract states that the mutations "cause an early onset multisystem disorder with failure to thrive, immunodeficiency and neurological symptoms". It highlights "The unique combination of white matter lesions, hypohomocysteinaemia and increased G-6-P-dehydrogenase activity" as a diagnostic signature ([PMID 29018201](https://pubmed.ncbi.nlm.nih.gov/29018201/)).

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0060591; probable duplicate MONDO:0850071 | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0060591) |
| OMIM | 617744 (gene entry 600492) | OLS; HGNC |
| Orphanet | ORPHA:619979 | [Orphadata](https://api.orphadata.com/rd-cross-referencing/orphacodes/619979?lang=en) |
| ICD-10 | E72.8 (disease narrower than code) | Orphadata. A web search extract of the Orphanet page gave E72.1, so verify. |
| ICD-11 | 5C50.5 and 5C50.B (disease narrower than codes) | Orphadata |
| UMLS | C4540293 (MONDO:0060591); C5681830 (Orphanet) | OLS; Orphadata |
| MedGen | 1616061; 1842938 (MONDO:0850071) | OLS |
| GARD | 0022468 (via MONDO:0850071) | OLS |
| MeSH | None found | – |

**Synonyms**
- IMDDHH
- Developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome (Orphanet)
- "NRF2 superactivity" ([PMID 33845862](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8042729/fullTextXML))

**Classification.** IUIS places it in Table 2, combined immunodeficiencies with associated or syndromic features, under "Other defects" ([PMC12829761](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12829761/fullTextXML)). It is also listed among treatable inherited metabolic causes of intellectual disability ([PMID 33845862](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8042729/fullTextXML)).

**Source type.** The data are individual patient case descriptions. The database entries are derived from that same paper; every HPO annotation cites PMID 29018201 ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:617744)).

---

## 2. Etiology

- **Primary cause:** genetic. The cause is a heterozygous germline activating missense variant in a KEAP1-binding motif of NRF2 (Huppke 2017).
- **Genetic risk factors:** none beyond the causal variants. All four occurred de novo, and the parents of patients 1 and 4 were reported as non-consanguineous (Huppke 2017).
- **Environmental risk factors:** none reported.
- **Protective factors:** none reported, genetic or environmental.
- **Gene–environment interaction:** not studied. The authors advise that "caution should be applied in the use of medications known to lead to NRF2 accumulation", and they mention CHEBI:76004 (dimethyl fumarate). This is a precaution based on mechanism, not on observed harm.

---

## 3. Phenotypes

The first problems (poor weight gain, infections) date from the first year of life in patient 1. Orphanet lists onset as neonatal or infancy ([Orphadata](https://api.orphadata.com/rd-natural_history/orphacodes/619979)). Counts below come from Huppke 2017 Table 1 and text, using only patients who were assessed.

### Clinical features

| Phenotype | HPO term | Count | Notes |
|---|---|---|---|
| Recurrent lung infections | HP:0002783 (Recurrent lower respiratory tract infections) | 4/4 | "Severe" chest infections in patient 4 |
| Recurrent skin infections | HP:0001581 (Recurrent skin infections) | 3/4 | Absent in the youngest patient |
| Recurrent sinus infections | HP:0011108 (Recurrent sinusitis) | Patient 2 | Pre-existing lung and sinus disease noted |
| Immunodeficiency | HP:0002721 (Immunodeficiency) | 4/4 clinically | Labelled "combined" in patient 3; suspected with NK-cell dysfunction in patient 4 |
| Failure to thrive ("dystrophy") | HP:0001508 (Failure to thrive) | 4/4 | HPO lists 3/4 |
| Short stature | HP:0004322 (Short stature) | 2/3 | Patient 1 was on the 3rd centile |
| Delayed bone age | HP:0002750 (Delayed skeletal maturation) | 2/3 | |
| Fetal growth restriction | HP:0001511 (Fetal growth restriction) | 1/4 | Twin; birth weight 1.7 kg at term |
| Mild developmental delay | HP:0011342 (Mild global developmental delay) | 4/4 | |
| Learning disability | HP:0001328 (Specific learning disability) | 3/3 | IQ 74 in patient 1; the HPO term is an approximate match |
| Speech delay | HP:0000750 (Delayed speech and language development) | 1/4 | Patient 3 |
| Leukoencephalopathy | HP:0002352 (Leukoencephalopathy) | 3/3 imaged | Unchanged over 3 years in patient 1 |
| Chronic headache | HP:0002315 (Headache) | 2/3 | |
| Muscle weakness | HP:0001324 (Muscle weakness) | 2/4 | |
| Easy fatigability | HP:0003388 (Easy fatigability) | Patient 1 | Could not walk long distances |
| Absence seizures | HP:0011147 (Typical absence seizure) | Patient 2 | Subtype not specified in the paper |
| Tremor | HP:0001337 (Tremor) | Patient 2 | Intermittent |
| Hoarse voice | HP:0001609 (Hoarse voice) | Patient 2 | Also hypernasal |
| Feeding difficulty, reflux | HP:0011968 (Feeding difficulties); HP:0002020 (Gastroesophageal reflux) | Patient 2 | Choking, aspiration, narrow esophagus |
| Atrial septal defect | HP:0001631 (Atrial septal defect) | 2/4 | Patients 3 and 4 |
| Bicuspid aortic valve | HP:0001647 (Bicuspid aortic valve) | 1/4 | Thickened cusps |
| Cardiomyopathy | HP:0001638 (Cardiomyopathy) | 1/4 | Patient 3; no HPO annotation yet |
| Eczematous rash | HP:0000964 (Eczematoid dermatitis) | Patient 3 | Face and neck |

Patient 2 also had borderline liver enlargement, silvery-blonde hair, and malar and plantar erythema. Patient 4 had mild dysmorphic features.

### Laboratory abnormalities

| Finding | HPO term | P1 (T80K) | P2 (G81S) | P3 (G31R) | P4 (E79K) | Reference |
|---|---|---|---|---|---|---|
| Homocysteine, µmol/l | HP:0020222 (Hypohomocysteinemia) | **2.9** | not done | **1.6** | **3** | 5.5–16.2 |
| Creatinine, µmol/l | HP:0012101 (Decreased serum creatinine) | **16.8** | **31** | **26.5** | **33** | 53–80 |
| Erythrocyte G6PD, U/g Hb | HP:0410178 (Elevated circulating glucose-6-phosphate dehydrogenase activity) | **29.4** | not done | **14.4** | not done | 7.2–10.5 |
| Glutathione reductase, U/g Hb | – | **19.7** | not done | not done | not done | 5.0–11.0 |
| AST / ALT, U/l | HP:0002910 (Elevated circulating hepatic transaminase concentration) | **73 / 107** | 25 / **33** | **57 / 75**, intermittent | 21 / 7 | 26–55 / 11–30 |
| IgG, mg/dl | HP:0004315 (Decreased circulating IgG concentration) | 1110 | **541** | **494** | **319** | 698–1560 |
| IgA, mg/dl | HP:0002720 (Decreased circulating IgA concentration) | 138 | **47** | **52** | **28** | 62–236 |
| IgM, mg/dl | HP:0002850 (Decreased circulating IgM concentration) | 99 | **21** | **18** | 130 | 31–179 |
| Switched memory B cells | HP:0030388 (Decreased class-switched memory B cell proportion) | **low** | not done | **low** (<1/µl) | not done | – |
| Pneumococcal response, serotypes | HP:0012476 (Decreased circulating specific pneumococcal antibody concentration) | **1/6** | **2/10** | **2/23** | n/a | ≥70% of serotypes |
| IGF1 | HP:0030353 (Decreased circulating insulin-like growth factor 1 concentration) | **low** | **low** | **low** | not done | age-specific |

Patient 1 also had mildly raised lactate in blood (2.8 mmol/l; reference 0.5–2.2) and CSF (2.0; reference 1.1–1.8), matching HP:0002151 (Increased circulating lactate concentration). CSF oligoclonal bands were present, matching HP:6000397 (CSF oligoclonal immunoglobulin G bands).

**Discrepancies to resolve in curation**
- **Low IgA and low immunoglobulins:** HPO records 1/4 for each. Table 1 supports 3/4 for each (patients 2, 3 and 4).
- **Hypohomocysteinemia:** HPO records 3/4. Only three patients were tested, so 3/3 is more accurate.
- **HP:0500152 (Hypocystinemia), 2/4 in HPO:** the paper reports *cysteine*, with values at the lower limit of age-specific ranges (patient 1, 5.0, reference 5–45; patient 4, 16.0, reference 16–84). This is a borderline finding.
- **Creatinine:** the stated range (53–80 µmol/l) looks like an adult range. That is my observation; values in small, low-muscle-mass children need age-matched interpretation.

**Severity and course.** Developmental delay is mild. Failure to thrive was severe in patient 2, and chest infections were severe in patient 4.

**Quality of life.** No formal instrument was used. Functional limits in patient 1 included fatigue on exertion and being unable to carry a school bag or join sports before treatment (Huppke 2017).

---

## 4. Genetic and Molecular Information

### Pathogenic variants (NM_006164.5, exon 2, all de novo germline missense)

| Variant | Motif | Patient | ClinVar | gnomAD v4 |
|---|---|---|---|---|
| c.91G>A, p.Gly31Arg | DLG | 3 | [445150](https://www.ncbi.nlm.nih.gov/clinvar/variation/445150/): Pathogenic/Likely pathogenic, no assertion criteria | Not returned |
| c.235G>A, p.Glu79Lys | ETGE | 4 | [376466](https://www.ncbi.nlm.nih.gov/clinvar/variation/376466/): Pathogenic, no assertion criteria | Not returned |
| c.239C>A, p.Thr80Lys | ETGE | 1 | [445148](https://www.ncbi.nlm.nih.gov/clinvar/variation/445148/): Pathogenic, criteria provided, single submitter (evaluated 2022) | Not returned |
| c.241G>A, p.Gly81Ser | ETGE | 2 | [445149](https://www.ncbi.nlm.nih.gov/clinvar/variation/445149/): Pathogenic, no assertion criteria | Not returned |

The ClinVar data came from [NCBI esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=445150,445149,445148,376466&retmode=json). The gnomAD column reflects two region queries of the [gnomAD API](https://gnomad.broadinstitute.org/api) (chr2:177234070–177234090 and chr2:177234220–177234248, GRCh38). The Likely pathogenic part of the 445150 record is a somatic colorectal cancer submission.

- **Functional consequence:** gain of function through loss of negative regulation. The abstract states that "NRF2 accumulation leads to widespread misregulation of gene expression and an imbalance in cytosolic redox balance" ([PMID 29018201](https://pubmed.ncbi.nlm.nih.gov/29018201/)).
- **Gene constraint:** gnomAD gives pLI 0.40, LOEUF 0.59 and missense Z 2.17. This is not strong loss-of-function intolerance, and it fits a disease driven by specific activating variants.
- **Somatic overlap:** all four variants also occur in cancers according to COSMIC (Huppke 2017). Shibata et al. showed that "in human cancer, somatic mutations occur in the coding region of NRF2" and disrupt recognition by KEAP1–CUL3 ([PMID 18757741](https://pubmed.ncbi.nlm.nih.gov/18757741/)).
- **Genotype–phenotype correlation:** cannot be drawn from one patient per variant.
- **Modifier genes, epigenetic changes, chromosomal abnormalities:** none reported.

### Later NFE2L2 reports that do not establish new IMDDHH cases

| Report | Finding | Assessment |
|---|---|---|
| Eastern Iranian immunodeficiency cohort, 2026 ([PMC12921212](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12921212/fullTextXML)) | c.745G>T, p.Ala249Ser, exon 5, labelled IMDDHH, listed as homozygous | The authors classify it as a VUS (PM2, BP4). It lies outside the DLG/ETGE motifs and no clinical narrative is given. Unconvincing. |
| Primary ciliary dyskinesia case, 2026 ([PMID 42260890](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13246097/fullTextXML)) | Apparently de novo exon 2–5 deletion alongside biallelic HGNC:2953 (DNAH9) variants | VUS. The authors say "this model remains hypothetical". A large deletion would not be assumed to activate NRF2. |
| Short-stature exome study, 2024 ([PMC11087740](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11087740/fullTextXML)) | c.160C>T, p.Leu54Phe, maternally inherited | Outside the motifs. No IMDDHH phenotype described. |

### Recent development: variant-effect mapping
A July 2026 bioRxiv preprint used "Saturation-seq" to "characterize 230 variants in the recurrently mutated N-terminal region of NFE2L2 (NRF2)". It reports that "scores separate pathogenic/benign truthset variants with >90% accuracy" and covers "a rare NFE2L2 germline variant linked to a developmental syndrome" ([doi:10.64898/2026.06.30.735631](https://doi.org/10.64898/2026.06.30.735631)). It is not peer reviewed. If validated, it could help classify new DLG/ETGE-region variants.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none identified as contributing.
- **Infectious agents:** infections are a consequence, not a cause. The paper does not name any organisms, so no pathogen profile can be given.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

**Shared trunk**
1. A de novo missense variant changes the DLG or ETGE motif of NRF2, which **leads to** impaired control by HGNC:23177 (KEAP1). *Inferred for the patients' own variants, whose KEAP1 binding was not tested. Demonstrated for cancer-associated DLG/ETGE mutants ([PMID 18757741](https://pubmed.ncbi.nlm.nih.gov/18757741/)).*
2. Impaired KEAP1 recognition **results in** reduced ubiquitination and degradation of NRF2. *Shown for cancer mutants, inferred in patients.*
3. Reduced degradation **leads to** NRF2 protein accumulation without stress. *Demonstrated in patient 1 fibroblasts.*
4. NRF2 accumulation **causes** overexpression of its target genes. *Demonstrated in patient 1 fibroblasts.*
5. Target overexpression **results in** a more reduced cytosol and raised red-cell enzyme activity. *Demonstrated: G6PD in patients 1 and 3, glutathione reductase in patient 1.*

**Branch A: metabolic**

6a. Raised glutathione synthesis **leads to** increased use of cysteine and its precursor homocysteine. *Inferred; no flux was measured.*
7a. Increased consumption **results in** hypohomocysteinemia. *Low levels demonstrated; cause inferred.*

**Branch B: immune**

6b. Chronic NRF2 activity **disturbs** lymphocyte function. *Inferred; supported by mouse T-cell data below.*
7b. Lymphocyte dysfunction **leads to** low immunoglobulins, few switched memory B cells and poor vaccine responses. *Findings demonstrated; link inferred.*
8b. Weak antibody immunity **results in** recurrent lung, sinus and skin infections. *Inferred, clinically plausible.*

**Branch C: nervous system**

6c. Chronic NRF2 activation **causes** toxic metabolite build-up or an energy deficit. *Speculative, proposed by the authors.*
7c. This **leads to** myelin loss in supratentorial white matter. *Myelin deficit demonstrated by MRI in patient 1; cause unknown.*
8c. White matter disease **contributes to** developmental delay, learning disability and possibly headache. *Inferred.*

**Branch D: growth, liver, heart**

6d. Constant NRF2 activity **depletes** metabolic substrates, which **leads to** poor weight gain. *Speculative, proposed by the authors.*
7d. Raised transaminases, low IGF1 and heart defects follow by **unknown** steps. *Mouse data suggest possible direct bone and heart effects.*

### Supporting detail

**KEAP1–NRF2 pathway.** NRF2 normally has a half-life of only about 20 minutes. ETGE binds KEAP1 tightly as the "hinge" and DLG binds weakly as the "latch" (background cited in Huppke 2017).
- GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process)
- GO:0031463 (Cul3-RING ubiquitin ligase complex)
- GO:0045944 (positive regulation of transcription by RNA polymerase II)

**Gene expression.** About a dozen genes were tested by qRT-PCR in CL:0000057 (fibroblast) from patient 1. Expression rose for glutathione, thioredoxin and NADPH-related genes, including HGNC:4312 (GCLM), HGNC:4623 (GSR) and HGNC:4057 (G6PD). The largest increases were in HGNC:384 (AKR1C1) and HGNC:382 (AKR1B10). No transcriptome-wide, proteomic, lipidomic, single-cell or spatial data were reported for patients.

**Redox state.** Relative oxidation of a cytosolic probe was 20.6 ± 2.6% in patient cells versus 52.9 ± 6.1% in controls, and the redox potential was "22 mV more negative" (Huppke 2017). The cytosol is therefore over-reduced, not oxidatively stressed.
- GO:0045454 (cell redox homeostasis)
- GO:0006740 (NADPH regeneration)
- GO:0006098 (pentose-phosphate shunt)

**Homocysteine.** The authors write that "Hypohomocysteinaemia is most likely a direct effect of NRF2 activation". They cite HepG2 data that "as much as half of the cysteine used for glutathione biosynthesis is generated from homocysteine". My literature check found no independent study showing that genetic NRF2 activation lowers homocysteine.
- GO:0019346 (transsulfuration)
- GO:0006749 (glutathione metabolic process)
- GO:0050667 (homocysteine metabolic process)
- CHEBI:17230 (homocysteine); CHEBI:16856 (glutathione); CHEBI:17561 (L-cysteine)

**Immunity.** Huppke 2017 did not study T cells, cytokines or NF-κB. The authors found the infections "surprising" because NRF2 is protective in mouse sepsis. Independent mouse work offers plausible links:

| Finding on KEAP1 loss (NRF2 activation) | Source |
|---|---|
| "Loss of KEAP1 in T cells impaired control of chronic viral infection." | Zhu 2024, [PMID 39612322](https://pubmed.ncbi.nlm.nih.gov/39612322/) |
| Increases glutathione in CD8+ T cells "but accelerates terminal exhaustion" | Dahabieh 2025, [PMID 40579556](https://pubmed.ncbi.nlm.nih.gov/40579556/) |
| "results in defective development and reduced numbers of invariant natural killer T (NKT) cells" | Pyaram 2019, [PMID 30995469](https://pubmed.ncbi.nlm.nih.gov/30995469/) |
| "suppressed proinflammatory Th1 and Th17 subset differentiation" | Dasgupta 2026, [PMID 42970945](https://pubmed.ncbi.nlm.nih.gov/42970945/) |
| "Nrf2 interferes with lipopolysaccharide-induced transcriptional upregulation of proinflammatory cytokines" (NRF2 function in macrophages, not KEAP1 loss) | Kobayashi 2016, [PMID 27211851](https://pubmed.ncbi.nlm.nih.gov/27211851/) |

Together these suggest a blunted inflammatory and T-cell response. That is my synthesis and has not been tested in patients. None of these studies explains the B-cell defect directly.
- CL:0000084 (T cell); CL:0000236 (B cell); CL:0000972 (class switched memory B cell); CL:0000235 (macrophage)
- GO:0002250 (adaptive immune response); GO:0001816 (cytokine production)

**White matter.** In mice with focal lesions, "Remyelination fails following sustained astrocytic Nrf2 activation", and the study reports that luteolin restored it ([PMID 37291151](https://pubmed.ncbi.nlm.nih.gov/37291151/)). This is the closest experimental parallel to the human lesions. Loss of Nrf2 also harms white matter: deletion "caused vacuolar (spongiform) leukoencephalopathy with widespread astrogliosis" ([PMID 17525273](https://pubmed.ncbi.nlm.nih.gov/17525273/)). Too much and too little NRF2 may both be damaging.
- CL:0000127 (astrocyte); CL:0000128 (oligodendrocyte); GO:0042552 (myelination)

**Bone and heart.** Nrf2 hyperactivation in mice causes bone hypoplasia, where "impaired differentiation of osteoblasts rather than osteoclasts is responsible" ([PMID 29542224](https://pubmed.ncbi.nlm.nih.gov/29542224/)). Sustained activation in mouse heart produces "pathological cardiomyopathy with diastolic dysfunction" ([PMID 32064894](https://pubmed.ncbi.nlm.nih.gov/32064894/)). These parallel the short stature and the single cardiomyopathy case, but causation in patients is unproven.
- CL:0000062 (osteoblast)

---

## 7. Anatomical Structures Affected

| Level | Structure | Evidence (Huppke 2017) |
|---|---|---|
| Brain | UBERON:0000955 (brain); UBERON:0002316 (white matter) | Bilateral supratentorial periventricular and subcortical lesions. Brainstem, cerebellum and spine spared in patient 1; myelin loss greatest in occipital regions. |
| Respiratory | UBERON:0002048 (lung); UBERON:0001825 (paranasal sinus) | Recurrent infection |
| Skin | UBERON:0002097 (skin of body) | Recurrent infection, eczematous lesions |
| Blood and immune | UBERON:0000178 (blood); CL:0000232 (erythrocyte) | Low immunoglobulins; raised red-cell G6PD |
| Liver | UBERON:0002107 (liver) | Raised transaminases; borderline enlargement in patient 2 |
| Heart | UBERON:0002085 (interatrial septum); UBERON:0002137 (aortic valve) | Septal defects, bicuspid valve, cardiomyopathy |
| Skeleton | UBERON:0001474 (bone element) | Delayed bone age |
| Esophagus | UBERON:0001043 (esophagus) | Narrow in patient 2; mucosa normal on endoscopy in patients 1 and 2 |

**Subcellular.** The site of action is GO:0005634 (nucleus), where NRF2 drives transcription. The measured redox shift is in the GO:0005829 (cytosol). NRF2 localization was not examined in patient cells.

---

## 8. Temporal Development

- **Onset:** infancy, with chronic, gradual presentation. The authors consider the disorder primarily postnatal and say "birth measurements in all four patients were also normal". This conflicts with their own report of patient 4, whose birth weight was below the 3rd centile.
- **Progression:** no staging exists. White matter lesions were stable over 3 years in patient 1, the only longitudinal imaging available. The course appears chronic, with recurrent infections.
- **Remission:** none reported spontaneously. Partial improvement on treatment was reported in one patient (Section 12).
- **Critical period:** the authors suggest that diagnosis soon after birth could allow treatment before symptoms. This is untested.

---

## 9. Inheritance and Population

| Attribute | Finding |
|---|---|
| Prevalence | <1 / 1,000,000 ([Orphadata](https://api.orphadata.com/rd-epidemiology/orphacodes/619979)) |
| Incidence | Not available |
| Inheritance | HP:0000006 (Autosomal dominant inheritance); all documented cases de novo |
| Penetrance | Unknown. All four carriers were affected, but they were ascertained through illness. |
| Expressivity | Variable for immunoglobulins, heart defects, stature and seizures |
| Anticipation, founder effect | None reported, and not expected for de novo missense variants |
| Germline mosaicism | Not reported. It cannot be excluded as a theoretical recurrence risk. |
| Consanguinity | Parents of patients 1 and 4 reported as non-consanguineous |
| Carrier frequency | Not applicable |
| Sex | 3 male, 1 female; too few to infer a ratio |
| Geography | Indian parents (seen in Germany), USA (New Jersey and Los Angeles), Qatar |
| Ages reported | 1.8, 9, 13 and 14 years; no adults described |

---

## 10. Diagnostics

No formal diagnostic criteria exist. The authors propose the triad of **white matter lesions, low homocysteine and raised G6PD activity** (Huppke 2017).

**Suggested work-up, based on published findings**

| Step | Test | Expected result |
|---|---|---|
| Metabolic | Plasma total homocysteine | Low (3/3 tested) |
| Enzyme | Red-cell G6PD, glutathione reductase | High (2/2; 1/1) |
| Immune | IgG, IgA, IgM, memory B cells, pneumococcal response | Often abnormal; normal immunoglobulins do not exclude the disease (patient 1) |
| Chemistry | Transaminases, IGF1, creatinine, lactate | See Section 3 |
| Imaging | Brain MRI, NCIT:C16809 (Magnetic Resonance Imaging) | Confluent T2/FLAIR white matter lesions without enhancement |
| Cardiac | Echocardiography | Septal, valve or muscle disease in 3 of 4. A reasonable inference; the paper does not set out a protocol. |

**Genetic testing**
- **Exome sequencing:** NCIT:C101295 (Whole Exome Sequencing), or a large trio panel, is the approach with proven yield. Patient 1 was solved by a 4,813-gene trio panel, and patients 2–4 by exome sequencing.
- **Genome sequencing:** NCIT:C101294 (Whole Genome Sequencing) would be expected to detect these variants, but no published diagnosis used it.
- **Targeted testing:** NFE2L2 exon 2 sequencing is reasonable when the biochemical triad is present.
- **Panels:** a search extract indicated NFE2L2 is on some commercial immunodeficiency panels. I did not verify panel contents.
- **Interpretation:** variants outside DLG/ETGE, or predicted loss-of-function variants, should not be assumed to cause IMDDHH.
- **Microarray, karyotype, FISH, mitochondrial DNA and repeat testing:** no role for the known variants, which are single-nucleotide changes.

**Differential diagnosis**

| Condition | Distinguishing point |
|---|---|
| MONDO:0005301 (multiple sclerosis) | Patient 1 was referred for suspected MS and had oligoclonal bands. There was no enhancement and no new lesions over 3 years (Huppke 2017). |
| MONDO:0015517 (common variable immunodeficiency) | Shares low immunoglobulins and poor vaccine response. Low homocysteine, high G6PD and leukoencephalopathy point to IMDDHH (my inference). |
| Mitochondrial disease | The authors draw this comparison because of the mild lactate rise and leukoencephalopathy. |
| MONDO:0009352 (classic homocystinuria) | Homocysteine moves in the opposite direction (my inference). |

**Newborn screening.** The authors note that "Analysis of amino acids including homocysteine and G6PD activity is included in many newborn screening programs". Those programs are not known to flag *low* homocysteine or *high* G6PD, so this remains a proposal.

---

## 11. Outcome and Prognosis

- **Survival, life expectancy, mortality:** no data. No deaths were described, and the oldest reported patient was 14.
- **Morbidity:** recurrent infection with established lung and sinus disease, poor growth, learning disability, fatigue and, in one patient, cardiomyopathy.
- **Cancer risk:** unknown. The same variants are somatic cancer drivers, but no malignancy was reported in the four children. The published text does not give a patient-specific risk or a surveillance protocol.
- **Prognostic factors and biomarkers:** none validated. Homocysteine did not change in the one patient who improved clinically, so it may be a poor marker of treatment response.
- **Quality-of-life instruments:** none used.

---

## 12. Treatment

No approved or guideline-based therapy exists.

| Treatment | NCIT / CHEBI term | Evidence | Outcome |
|---|---|---|---|
| Luteolin 50 mg/day by mouth | NCIT:C68467 (Luteolin); CHEBI:15864 (luteolin) | One patient, uncontrolled, 6 months, combined with ascorbic acid | See below |
| Ascorbic acid 200 mg/day by mouth | NCIT:C285 (Ascorbic Acid); CHEBI:29073 (L-ascorbic acid) | Same patient | Weaker and inconsistent NRF2 lowering in cells |
| Intravenous immunoglobulin | NCIT:C121331 (Intravenous Immunoglobulin Therapy) | Patients 2 and 3 | No clear reduction in respiratory infections |

**Luteolin plus ascorbic acid.** In patient 1 fibroblasts, 50 µM luteolin for 24 hours cut NRF2 protein by up to 90% and lowered AKR1B10 and AKR1C1 expression. After 6 months of treatment in the patient:
- "liver enzymes had normalized but no effect was seen on the homocysteine level".
- Infections were fewer and milder.
- He could carry his school bag and take part in sports for the first time, and school performance improved.
- No side effects were reported.

The authors call this "clearly a preliminary result to be viewed with caution as only one patient has received treatment so far" (Huppke 2017). A 2021 review rated both agents at evidence level "4 to 5", its category for single-patient reports ([PMID 33845862](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8042729/fullTextXML)).

**Rationale for luteolin.** It was previously shown to inhibit the Nrf2/ARE pathway and to sensitize A549 lung cancer cells to drugs ([PMID 21402146](https://pubmed.ncbi.nlm.nih.gov/21402146/)).

**Immunoglobulin.** The authors suggest that pre-existing lung and sinus disease, and perhaps T-cell dysfunction, may explain the lack of benefit. Two patients are too few to rule out a role for it.

**Supportive care.** The paper gives no protocol. General measures for the documented problems, inferred rather than disease-specific, include:
- NCIT:C51993 (Antibiotic Prophylaxis)
- NCIT:C15302 (Physical Therapy)
- NCIT:C121351 (Occupational Therapy)
- NCIT:C159273 (Speech Language Therapy)
- Nutritional support

**Drugs to use with caution.** NRF2 activators, for example CHEBI:76004 (dimethyl fumarate).

**Trials.** A ClinicalTrials.gov search returned no IMDDHH study on its first page of results. The NFE2L2-related hits were mostly somatic cancer trials, such as NCT05275673 (sapanisertib) and NCT07249372 (DRP-104) ([search](https://clinicaltrials.gov/api/v2/studies?query.cond=NFE2L2%20OR%20IMDDHH%20OR%20hypohomocysteinemia&pageSize=10&fields=NCTId,BriefTitle,Condition)). These should not be generalized to children with the germline disorder.

**Gene, cell and RNA therapy, surgery, pharmacogenomics.** I found no reports for this disease, including stem cell transplantation.

---

## 13. Prevention

- **Primary prevention:** not possible for de novo variants.
- **Secondary prevention:** early recognition by metabolic screening has been proposed but not implemented.
- **Tertiary prevention:** infection prevention and prompt treatment, and avoidance of NRF2-activating drugs. Both are inferred or precautionary.
- **Immunization:** NCIT:C15346 (Vaccination). Polysaccharide pneumococcal responses were poor in 3 of 3 patients assessed. There are no disease-specific vaccine data, including on live vaccines, so immunology advice is needed.
- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Under standard dominant inheritance, an affected person would have a 50% chance of passing on the variant. Recurrence risk for parents of a de novo case is low but not zero because of possible germline mosaicism. These are general genetic principles; no family data exist. Prenatal or preimplantation testing is technically possible once a variant is known.
- **Public health and behavioral measures:** not applicable.

---

## 14. Other Species / Natural Disease

I found no reports of naturally occurring NFE2L2 gain-of-function disease in animals. I did not search OMIA directly. The disorder is not infectious, so zoonotic transmission does not apply.

| Species | Gene and NCBI Gene ID |
|---|---|
| NCBITaxon:9606 (Homo sapiens) | NFE2L2, 4780 |
| NCBITaxon:10090 (Mus musculus) | Nfe2l2, 18024; Keap1, 50868 |
| NCBITaxon:7955 (Danio rerio) | nfe2l2a, 360149 |

The mouse searches returned three gene records each. The IDs above are the first listed and should be confirmed. The KEAP1–NRF2 mechanism is conserved: Keap1 loss is lethal through Nrf2 in both mouse and zebrafish (Section 15).

---

## 15. Model Organisms

I found **no knock-in animal carrying a patient variant**. Existing models raise NRF2 by removing KEAP1, which is related but not equivalent.

| Model | Key result | Overlap with human disease | Limits |
|---|---|---|---|
| Keap1-null mouse ([PMID 14517554](https://pubmed.ncbi.nlm.nih.gov/14517554/)) | "Keap1-deficient mice died postnatally, probably from malnutrition". "Breeding to Nrf2-deficient mice reversed the phenotypic Keap1 deficiencies". | Postnatal growth failure | Lethal; severe hyperkeratosis of esophagus and forestomach not seen in the two patients examined by endoscopy |
| keap1a/keap1b double-knockout zebrafish ([PMID 36934645](https://pubmed.ncbi.nlm.nih.gov/36934645/)) | Nrf2 mutation "rescued both the eating defects and the larval lethality" | Feeding and growth failure | Larval lethality |
| Nrf2-hyperactive mouse, bone ([PMID 29542224](https://pubmed.ncbi.nlm.nih.gov/29542224/)) | Bone hypoplasia from impaired osteoblasts | Short stature, delayed bone age | Human bone tissue not studied |
| Renal tubular Keap1 deletion ([PMID 28233855](https://pubmed.ncbi.nlm.nih.gov/28233855/)) | "promotes nephrogenic diabetes insipidus features" | None reported in patients | Shows a possible organ effect to watch for |
| Constitutively active Nrf2 in heart ([PMID 32064894](https://pubmed.ncbi.nlm.nih.gov/32064894/)) | Cardiomyopathy with diastolic dysfunction | One patient with cardiomyopathy | Does not model septal defects |
| Sustained astrocytic Nrf2 activation ([PMID 37291151](https://pubmed.ncbi.nlm.nih.gov/37291151/)) | Failed remyelination, restored by luteolin | White matter lesions | Requires an induced lesion |
| T-cell Keap1 deletion ([PMID 39612322](https://pubmed.ncbi.nlm.nih.gov/39612322/)) | Impaired control of chronic viral infection | Infection susceptibility | Does not address antibody defects |
| Nrf2-null mouse ([PMID 17525273](https://pubmed.ncbi.nlm.nih.g

I now have everything needed. Writing the report.

The report is complete. Since file-writing isn't permitted, I'm delivering it inline below.

---

# Immunodeficiency, Developmental Delay, and Hypohomocysteinemia (IMDDHH)

**Disease knowledge-base research report** — MONDO:0060591 · OMIM:617744 · Orphanet ORPHA:619979 · Causal gene **NFE2L2** (HGNC:7782, encoding transcription factor NRF2)

## Scope, interpretation, and evidence base (read first)

This report concerns the rare **autosomal-dominant multisystem disorder caused by activating (gain-of-function) germline *de novo* missense mutations in *NFE2L2***, the gene encoding the transcription factor **NRF2** (NF-E2–related factor 2; HGNC:7782, chromosome 2q31.2, UniProt Q16236). The disease is *not* caused by loss of NRF2; it is caused by its constitutive **over-activation**. This is the single most important curation fact, because the vast NRF2/KEAP1 literature is dominated by (a) somatic NRF2-activating mutations in cancer and (b) NRF2-*deficient* knockout models — neither is the germline syndrome. I distinguish evidence types throughout: **human clinical, disease-specific** (essentially one primary paper, Huppke et al. *Nat Commun* 2017, PMID 29018201, plus classification/registry entries); **human genetic/database** (ClinVar, gnomAD, HGNC, Orphanet, MONDO, HPO); and **model/in-vitro/mechanistic surrogate** (Keap1-knockout animals and cell studies, which phenocopy constitutive NRF2 activation and are labeled as *inference*).

**The evidence base is extremely thin.** The entire clinical description rests on **4 patients** in one 2017 report; **no validated second clinical case series exists** as of December 2026. Many template sections (survival statistics, formal QoL instruments, staging, trials, epigenetics, proteomics, prevention programs) have **no disease-specific data**, and I say so rather than import generic NRF2 biology. Primary sources were retrieved and read (Huppke 2017 full text via Europe PMC JATS XML; ClinVar/E-utilities; gnomAD GraphQL; OLS4; Orphadata; HPO API). OMIM.org, ClinVar HTML, and orpha.net HTML were blocked/CAPTCHA'd; I substituted their API/database equivalents and flag where a value comes from a secondary channel.

## 1. Disease Information

**Overview.** IMDDHH is an early-onset (neonatal/infantile), autosomal-dominant multisystem disorder caused by heterozygous *de novo* gain-of-function missense variants in ***NFE2L2*/NRF2**. The name's core triad is **immunodeficiency** (recurrent respiratory and skin infections, hypogammaglobulinemia, reduced class-switched memory B cells, poor polysaccharide-vaccine responses), **developmental delay** (mild, with learning disability and failure to thrive), and **hypohomocysteinemia** (paradoxically *low* plasma homocysteine — the mirror image of classic homocystinuria). Additional hallmarks: an **MS-like leukoencephalopathy**, **low serum creatinine**, and **increased erythrocyte G6PD and glutathione-reductase activity**, reflecting constitutive activation of the NRF2 antioxidant program. The abstract states the condition is "an early onset multisystem disorder with failure to thrive, immunodeficiency and neurological symptoms," highlighting "the unique combination of white matter lesions, hypohomocysteinaemia and increased G-6-P-dehydrogenase activity" (PMID 29018201).

**Key identifiers.**
- **OMIM:** 617744 (phenotype); gene *NFE2L2* = OMIM 600492.
- **MONDO:** MONDO:0060591 (*immunodeficiency, developmental delay, and hypohomocysteinemia*). A second, equivalent class exists under the Orphanet-derived name: **MONDO:0850071** (*developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome*), cross-referencing GARD:0022468, MedGen 1842938, Orphanet 619979, UMLS C5681830 (EBI OLS4). The knowledge base may wish to reconcile the duplicate.
- **Orphanet:** ORPHA:619979 (Orphadata, 2026-12-14).
- **ICD-10:** E72.8 per Orphanet ("other specified disorders of amino-acid metabolism"; a WebSearch of the Orphanet page returned E72.1 — the exact 4th character is uncertain, both within E72). **ICD-11:** 5C50.5 and 5C50.B (Orphanet "NTBT" broader-term mappings).
- **UMLS:** C5681830 (via MONDO:0850071) and C4540293 (via MONDO:0060591); **MedGen** 1616061 and 1842938. **MeSH:** no dedicated descriptor found. **MalaCards** entry exists.

**Synonyms / alternative names.** IMDDHH (abbreviation); Developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome (Orphanet); "NRF2 superactivity" (PMID 33845862); informally *NFE2L2*/NRF2 gain-of-function (activating) multisystem disorder. (Template lists "not recorded"; these are documented.)

**Data provenance.** Disease-level, but **aggregated from individual patient reports** (OMIM, Orphanet, HPO, ClinVar, IUIS). HPO frequencies are explicit case counts (e.g., 4/4, 3/4) traceable to the 4 index patients in PMID 29018201. No EHR-scale or population cohort.

## 2. Etiology

**Primary cause (genetic).** Heterozygous **activating *de novo* missense mutations in *NFE2L2* (NRF2)**, clustering in exon 2 within the two KEAP1-binding degrons of the Neh2 domain — the high-affinity **ETGE** and weaker **DLG** motifs ("All NFE2L2 mutations that have been identified are heterozygous de novo missense mutations in exon 2"; PMID 29018201). By disrupting KEAP1 binding, they block NRF2 ubiquitination/degradation, so NRF2 constitutively accumulates and drives its program without oxidative stress. This is a **gain-of-function / dominant** mechanism — the same substitutions are somatic cancer drivers. Disrupted step: GO:0043161 (*proteasome-mediated ubiquitin-dependent protein catabolic process*).

**Risk factors.** *Genetic:* the causal variants, all **de novo** (absent from both parents) — so the operative risk is a sporadic new mutation, not an inherited/susceptibility allele. No modifier genes, founder effect, or consanguinity. *NFE2L2* shows moderate missense constraint (gnomAD v4 missense Z = 2.17; pLI = 0.40; oe_mis = 0.81). *Environmental:* none cause the germline disease; mechanistically, any **NRF2-inducing drug** could aggravate it — authors caution against **dimethyl fumarate** (CHEBI:76004); sulforaphane (CHEBI:47807) is a canonical inducer used only as a lab control.

**Protective factors.** None demonstrated in patients. By animal-genetic analogy, **reducing NRF2** rescues the phenotype: Keap1-null × *Nrf2*-null mice reversed the Keap1-deficiency phenotype (PMID 14517554); an Nrf2 mutation rescued Keap1a/Keap1b double-KO zebrafish (PMID 36934645). Mechanistic inference only.

**Gene–environment interactions.** No formal data. Plausible pharmacologic interaction: NRF2 inducers worsen, NRF2 inhibitors (luteolin) mitigate. Unverified in controlled settings.

## 3. Phenotypes

Frequencies = **case counts among 4 index patients** (HPO API for OMIM:617744, all sourced to PMID 29018201; cross-checked vs Table 1). Onset **infantile** (HP:0003593 *Infantile onset*); course largely **stable/non-progressive** (patient 1's white-matter lesions unchanged over 3 years) with recurrent/episodic infections. Severity **mild–moderate** neurodevelopmentally, **moderate–severe** for infections and failure to thrive. No formal QoL instrument applied; impact described narratively (after treatment, patient 1 could "carry his school bag and attend sport lessons for the first time").

**Growth/constitutive:** Failure to thrive/dystrophy **4/4** — HP:0001508 (*Failure to thrive*); short stature 2/3 — HP:0004322 (*Short stature*); growth delay HP:0001510; delayed skeletal maturation 2/3 — HP:0002750 (*Delayed skeletal maturation*); fetal growth restriction 1/4 — HP:0001511 (*Fetal growth restriction*); decreased IGF-1 (P1–3) — HP:0030353 (*Decreased circulating insulin-like growth factor 1 concentration*); feeding difficulties — HP:0011968 (*Feeding difficulties*); GERD — HP:0002020 (*Gastroesophageal reflux*).

**Immunologic:** Recurrent lower respiratory infections **4/4** — HP:0002783; recurrent skin infections 3/4 — HP:0001581 (*Recurrent skin infections*); recurrent sinusitis — HP:0011108 (*Recurrent sinusitis*); overall immunodeficiency — HP:0002721 (*Immunodeficiency*); hypogammaglobulinemia (IgG low 3/4, IgA low 3/4, IgM low 2/4) — HP:0004313 (*Decreased circulating immunoglobulin concentration*), HP:0004315 (*Decreased circulating IgG concentration*), HP:0002850 (*Decreased circulating IgM concentration*), HP:0002720 (*Decreased circulating IgA concentration*); decreased class-switched memory B cells (P1, P3; <1/µL in P3) — HP:0030388 (*Decreased class-switched memory B cell proportion*); impaired pneumococcal response (positive 1/6, 2/10, 2/23 serotypes) — HP:0012476 (*Decreased circulating specific pneumococcal antibody concentration*); suspected NK dysfunction (P4, unconfirmed).

**Neurologic/developmental:** Mild global developmental delay **4/4** — HP:0011342 (*Mild global developmental delay*); mild intellectual disability (P1 IQ 74) — HP:0001256 (*Mild intellectual disability*); learning disability 3/3 — HP:0001328 (*Specific learning disability*); delayed speech (P3) — HP:0000750 (*Delayed speech and language development*); hoarse/hypernasal voice (P2) — HP:0001609 (*Hoarse voice*); leukoencephalopathy — HP:0002352 (*Leukoencephalopathy*); CSF oligoclonal bands (P1) — HP:6000397 (*CSF oligoclonal immunoglobulin G bands*); headaches 2/3 — HP:0002315 (*Headache*); tremor (P2) — HP:0001337 (*Tremor*); absence seizures (P2) — HP:0011147 (*Typical absence seizure*).

**Musculoskeletal:** muscle weakness 2/4 — HP:0001324 (*Muscle weakness*); easy fatigability 1/4 — HP:0003388 (*Easy fatigability*).

**Cardiac:** atrial septal defect 2/4 — HP:0001631 (*Atrial septal defect*); bicuspid aortic valve (P2) — HP:0001647 (*Bicuspid aortic valve*); cardiomyopathy (P3) — HP:0001638 (*Cardiomyopathy*).

**Hepatic:** intermittent transaminitis — HP:0002910 (*Elevated circulating hepatic transaminase concentration*); borderline hepatomegaly (P2) — HP:0002240 (*Hepatomegaly*).

**Metabolic/laboratory (signature):** **Hypohomocysteinemia** 3/4 (1.6, 2.9, 3 µmol/L; ref 5.5–16.2) — HP:0020222 (*Hypohomocysteinemia*); hypocystinemia 2/4 — HP:0500152 (*Hypocystinemia*); **decreased serum creatinine 4/4** (16.8–33; ref 53–80) — HP:0012101 (*Decreased serum creatinine*); increased erythrocyte G6PD activity (29.4, 14.4 U/g Hb; ref 7.2–10.5) — HP:0410178 (*Elevated circulating glucose-6-phosphate dehydrogenase activity*); increased GSR activity (P1); mildly increased lactate (P1) — HP:0002151 (*Increased circulating lactate concentration*).

**Dermatologic:** eczematoid lesions (P3) — HP:0000964 (*Eczematoid dermatitis*); silvery-blonde hair and malar/plantar erythema (P2).

## 4. Genetic / Molecular Information

**Causal gene.** *NFE2L2* — HGNC:7782; NCBI Gene 4780; Ensembl ENSG00000116044; UniProt Q16236; OMIM 600492; **2q31.2**; MANE **NM_006164.5 / ENST00000397062.8**; aliases NRF2, NRF-2. Functional partner **KEAP1** (HGNC:23177, 19p13.2, Q14145) with **CUL3** (HGNC:2553) forms the degradation complex — GO:0031463 (*Cul3-RING ubiquitin ligase complex*).

**Pathogenic variants (the four index alleles — germline, *de novo*, heterozygous, missense, exon 2 degrons; NM_006164.5; GRCh38 from E-utilities):**

| Pt | cDNA | Protein | Motif | ClinVar | GRCh38 | Classification |
|---|---|---|---|---|---|---|
| P1 | c.239C>A | p.Thr80Lys | ETGE | VCV000445148 | chr2:177234078 G>T | **Pathogenic** (Labcorp + OMIM) |
| P2 | c.241G>A | p.Gly81Ser | ETGE | VCV000445149 | — | Pathogenic (OMIM) |
| P3 | c.91G>A | p.Gly31Arg | DLG | VCV000445150 | chr2:177234226 C>T | **Path/Likely path** (OMIM=path IMDDHH; Oxford=likely path, somatic *colorectal cancer* submission) |
| P4 | c.235G>A | p.Glu79Lys | ETGE | VCV000376466 | chr2:177234082 C>T | Pathogenic (OMIM) |

The P3 record carries two conditions (germline IMDDHH + somatic colorectal cancer), illustrating the germline/somatic overlap. In the paper's Discussion the P1 change is once mistyped "p.T80R" (that is Shibata et al.'s cancer construct); the patient's change is p.Thr80Lys elsewhere.

**Variant type/class:** all **missense** in the DLG/ETGE degrons; **gain of function** (NRF2 stabilization → increased transcription); dominant.

**Allele frequency:** all four **absent from gnomAD v4** (direct region queries chr2:177234070–090 and 177234220–248 confirmed the four causal positions not present; ClinVar Labcorp notes p.Thr80Lys "not present in population databases"). Consistent with private, de novo, disease-causing alleles.

**Somatic vs germline:** identical substitutions are recurrent **somatic** NRF2 drivers in cancer (COSMIC; Shibata PMID 18757741). In IMDDHH they are **constitutional**. No malignancy observed in the 4 patients, but theoretical cancer risk is flagged.

**Other reported/candidate germline variants (weak evidence):** an Eastern-Iranian PID cohort lists novel c.745G>T p.Ala249Ser (exon 5), VUS, labeled "IMDDHH," no narrative (PMC12921212, 2026); a short-stature WES study lists c.160C>T p.Leu54Phe, maternally inherited, gene-table only (PMC11087740, 2024); a PCD report found an NFE2L2 exon 2–5 deletion (VUS, apparently de novo) as a *possible modifier* of a DNAH9 phenotype — "this model remains hypothetical" (PMID 42260890, 2026). A deletion is loss-of-function, mechanistically opposite to IMDDHH.

**Modifier genes / epigenetics / chromosomal abnormalities:** none established — not applicable.

## 5. Environmental Information

No environmental, lifestyle, or infectious **cause** of the germline disease. Recurrent bacterial infections are consequences of the immunodeficiency (no specific organisms named). The one actionable consideration is **avoiding NRF2-inducing drugs** (dimethyl fumarate) and, conversely, trialing NRF2 *inhibitors* (luteolin, ascorbate; §12). Otherwise not applicable.

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A **germline de novo missense mutation in *NFE2L2*** alters a DLG- or ETGE-degron residue in NRF2's Neh2 domain. *(Demonstrated; 4 patients.)*
2. The altered degron **reduces NRF2 binding to the KEAP1–CUL3 E3 ligase**, impairing poly-ubiquitination (GO:0043161). *(Inferred for the exact patient alleles from homologous cancer constructs, Shibata PMID 18757741; the four variants were not assayed for KEAP1 binding by the authors.)*
3. **→ leads to** escape from proteasomal degradation and **constitutive NRF2 accumulation** (normal t½ ≈ 20 min). *(Demonstrated: NRF2 protein increased in P1 fibroblasts; mutants accumulate in the nucleus, GO:0005634, in 293T cells.)*
4. **→ results in** constitutive, stress-independent **transcription of the ARE antioxidant battery** — GO:0006979 (*response to oxidative stress*), GO:0045944 (*positive regulation of transcription by RNA polymerase II*). *(Demonstrated by qRT-PCR: GCLM [HGNC:4312], GSR [HGNC:4623], G6PD [HGNC:4057], ME1, TXNRD1, PRDX1, HMOX1, ABCC1 up; AKR1C1 [HGNC:384] and AKR1B10 [HGNC:382] most strongly up.)*
5. **→ results in** over-active NADPH/glutathione/thioredoxin systems → **cytosolic reductive shift**: P1 fibroblasts ~22 mV more reducing (roGFP1 −309.6 vs −287.5 mV); erythrocyte **G6PD ~3×, GSR ~2×** elevated — GO:0006098 (*pentose-phosphate shunt*), GO:0006740 (*NADPH regeneration*), GO:0045454 (*cell redox homeostasis*), GO:0006749 (*glutathione metabolic process*). *(Demonstrated.)*
6. **Branch A — hypohomocysteinemia/hypocystinemia:** up-regulated glutamate-cysteine ligase (rate-limiting for glutathione, CHEBI:16856) increases cysteine demand; because much cysteine derives from homocysteine via transsulfuration (GO:0019346), **homocysteine (CHEBI:17230) is drawn down** → low homocysteine, low cysteine (CHEBI:17561) — GO:0050667 (*homocysteine metabolic process*), GO:0019344 (*L-cysteine biosynthetic process*). *(Author hypothesis; flux not measured. Low creatinine reported but unexplained — plausibly reduced muscle mass, inferred.)*
7. **Branch B — immunodeficiency:** reduced class-switched memory B cells (CL:0000972), hypogammaglobulinemia, failed polysaccharide responses → recurrent infections (GO:0002250 *adaptive immune response*). Mechanism unresolved, called "surprising" since NRF2 normally *restrains* inflammation (Kobayashi PMID 27211851; GO:0001816, GO:0007249). Supporting that *excess* T-cell NRF2 is harmful: T-cell KEAP1 loss "impaired control of chronic viral infection" (Zhu PMID 39612322), distorts Th17/Treg balance (PMID 42970945), and impairs iNKT development (PMID 30995469). *(Model inference; no patient immune-mechanism assays.)*
8. **Branch C — leukoencephalopathy:** confluent white-matter lesions with myelin deficit, "might be caused by toxic metabolites or an energy deficit caused by the chronic NRF2 activation." *(Explicitly speculative.)* Asymmetry: NRF2-*deficient* mice get "vacuolar (spongiform) leukoencephalopathy with widespread astrogliosis" (Hubbs PMID 17525273), and sustained astrocytic NRF2 activation blocks remyelination (PMID 37291151) — white matter (UBERON:0002316) is dose-sensitive both ways. Cells: oligodendrocyte CL:0000128, astrocyte CL:0000127.
9. **Branch D — other organs** mirror constitutive-NRF2 models: postnatal failure to thrive (Keap1-null mice, PMID 14517554); bone hypoplasia via impaired osteoblast (CL:0000062) differentiation (PMID 29542224); renal tubular/NDI effects (PMID 28233855); reductive-stress cardiomyopathy (PMID 32064894, PMID 36497112). *(Model inference.)*

**Upstream** = degron mutation → loss of KEAP1 degradation → NRF2 accumulation. **Downstream** = ARE overexpression → reductive shift/PPP-NADPH overdrive/glutathione overproduction → amino-acid depletion and tissue dysfunction. **Cells:** fibroblast (CL:0000057), erythrocyte (CL:0000232), B cell (CL:0000236), class-switched memory B cell (CL:0000972), T cell (CL:0000084), NK cell (CL:0000623), oligodendrocyte, astrocyte, keratinocyte (CL:0000312, from Keap1-null model). **Subcellular:** nucleus (GO:0005634), cytosol (GO:0005829), CUL3-RING complex (GO:0031463).

**Molecular profiling.** No disease RNA-seq/proteomics/metabolomics/lipidomics/single-cell/spatial data. Only targeted qRT-PCR (~12 ARE genes) and roGFP1 redox imaging in one patient's fibroblasts. A saturation-genome-editing map of NFE2L2 variants exists (bioRxiv "Saturation-seq," PPR1271599, 2026 — "characterize 230 variants in the recurrently mutated N-terminal region," including "a rare NFE2L2 germline variant linked to a developmental syndrome") — a variant-interpretation tool, not patient data.

## 7. Anatomical Structures Affected

- **Brain/nervous system:** cerebral **white matter** (UBERON:0002316) in brain (UBERON:0000955) — bilateral/symmetric periventricular-subcortical lesions, infratentorial/spinal sparing; oligodendrocyte (CL:0000128), astrocyte (CL:0000127).
- **Immune/hematologic:** blood (UBERON:0000178) — lymphocytes, immunoglobulins; erythrocytes (CL:0000232) carry the enzyme signature.
- **Respiratory/skin:** lung (UBERON:0002048), paranasal sinus (UBERON:0001825), skin of body (UBERON:0002097; keratinocyte CL:0000312) — recurrent infections/eczema.
- **Cardiovascular:** interatrial septum (UBERON:0002085, ASD), aortic valve (UBERON:0002137, bicuspid), myocardium (cardiomyopathy).
- **Hepatic:** liver (UBERON:0002107). **Digestive:** esophagus (UBERON:0001043, narrow/reflux in P2). **Musculoskeletal:** skeletal muscle; bone element (UBERON:0001474, delayed bone age).
- **Lateralization:** CNS lesions bilateral/symmetric. **Subcellular:** nucleus (GO:0005634), cytosol (GO:0005829). Primary = brain, immune system, growth/metabolic axis; secondary = heart, liver, bone, kidney.

## 8. Temporal Development

- **Onset:** congenital/neonatal–infantile (HP:0003593; Orphanet "Neonatal, Infancy"); insidious/chronic with recurrent episodic infections. Birth measurements "normal" (one had IUGR), so authors call it "primarily a postnatal disorder," mirroring Keap1-null mice (normal at birth, decline from ~P4).
- **Progression:** largely **stable/non-progressive** neurologically (P1 lesions unchanged 3 years, no dissemination in time — key distinction from MS). No staging (not stageable). **Duration:** chronic/lifelong (oldest reported 14 y; no natural-history study beyond adolescence).
- **Remission:** none spontaneous; partial treatment-associated improvement in one patient (uncontrolled).
- **Critical window:** authors propose **newborn screening** (homocysteine + G6PD already measured in many programs) could enable pre-symptomatic treatment — inferred, not demonstrated.

## 9. Inheritance and Population

- **Epidemiology:** Orphanet point prevalence **<1/1,000,000** (validated, PMID 29018201). Incidence unknown. Ultra-rare: 4 well-characterized patients + a few VUS/candidate reports. No registry/SEER/GBD data.
- **Inheritance:** **autosomal dominant** (HP:0000006); all 4 **de novo**; no vertical transmission reported (patients are children). Theoretical 50% transmission if an affected adult reproduced.
- **Penetrance:** presumed high for the biochemical/constitutional phenotype; **variable expressivity** across organ systems (cardiac 2/4, headaches 2/3). Too sparse to quantify. **Anticipation:** N/A (not a repeat disorder). **Germline mosaicism:** not reported; theoretically possible (recurrence counseling). **Founder/consanguinity:** none (private de novo alleles; non-consanguineous families). **Carrier frequency:** ~zero (all four absent from gnomAD v4).
- **Demographics:** Indian, Caucasian-American, Qatari backgrounds — no clustering; sex 3M:1F (n=4, not meaningful).

## 10. Diagnostics

**Biochemical clues (entry point):** low plasma **homocysteine** (HP:0020222; 1.6–3 µmol/L) — most specific; low **creatinine** (HP:0012101, 4/4); low **cysteine** (HP:0500152); **elevated erythrocyte G6PD** (HP:0410178) and GSR activity; intermittent transaminitis; mild lactate elevation.

**Immunology:** quantitative Ig (often low), lymphocyte subsets (reduced class-switched memory B cells), pneumococcal polysaccharide vaccine-response testing (impaired).

**Imaging:** brain **MRI** (NCIT:C16809) — confluent supratentorial white-matter T2/FLAIR hyperintensities, **non-enhancing, temporally stable**; MRS (reduced NAA-glutamate, creatine) and magnetization-transfer maps show myelin deficit. CSF may show oligoclonal bands (MS pitfall).

**Genetic testing (definitive):** **trio exome sequencing** (NCIT:C101295 *Whole Exome Sequencing*) or genome sequencing (NCIT:C101294 *Whole Genome Sequencing*), or a **PID/leukodystrophy gene panel including NFE2L2**, with Sanger + parental testing for de novo status. Index report: P1 via trio Mendeliome panel (4,813 genes), others via clinical exome, three connected by **GeneMatcher**. Interpretation must note the DLG/ETGE degron location and the germline/somatic-cancer overlap. CMA/karyotype/FISH/mtDNA/repeat testing not indicated. ACMG/AMP classification: Pathogenic / Path-Likely path for the four alleles.

**Clinical classification / differential.** No formal criteria. Differentials: **MS/leukodystrophies** (distinguished by non-enhancing stable lesions + biochemistry), **CVID** (MONDO:0015517) and other IEI, and the biochemical mirror-image **classic homocystinuria/CBS deficiency** (MONDO:0009352) — IMDDHH has **low** homocysteine. IUIS 2019 (PMID 31953710) and 2024 classify it under **"Combined immunodeficiencies with associated/syndromic features – other defects"**: AD, "decreased switched memory B cells," "hypogammaglobulinemia, decreased antibody responses," "white matter cerebral lesions."

**Screening:** proposed **newborn screening** via existing homocysteine/G6PD assays (low homocysteine + high G6PD) — unvalidated. Carrier/cascade screening irrelevant (de novo).

## 11. Outcome / Prognosis

- **Survival/mortality:** no deaths among the 4; no survival/life-expectancy/mortality statistics. (The constitutive-NRF2 Keap1-null *mouse* dies ~P21 from esophageal hyperkeratosis — not the human course.)
- **Morbidity:** chronic — recurrent infections, failure to thrive/short stature, mild ID/learning disability, weakness/fatigability, stable leukoencephalopathy. No EQ-5D/SF-36/PROMIS data.
- **Complications:** chronic lung/sinus disease, cardiac defects, transaminitis; theoretical (unobserved) **malignancy risk** given the oncogenic alleles.
- **Prognostic factors:** none formal; pre-existing structural lung/sinus disease plausibly drives infection morbidity (IVIG did not reduce infections in P2–3, "possibly due to the preexisting lung and sinus disease ... and perhaps coincident T-cell dysfunction").
- **Recovery:** one treated patient showed parent-reported improvement (liver enzymes normalized, fewer/milder infections, better exercise tolerance/school) on luteolin+ascorbate over 6 months — "a preliminary result to be viewed with caution." Homocysteine did **not** correct.

## 12. Treatment

**No approved/standardized therapy.** Supportive care + an experimental pathway-directed approach (lowest evidence tier; treatable-ID review PMID 33845862 grades therapies "4 to 5").

**Supportive (inferred from phenotype):** **IVIG** — NCIT:C121331 (*Intravenous Immunoglobulin Therapy*) — given P2/P3, did **not** reduce respiratory infections; antibiotic prophylaxis/infection management — NCIT:C51993 (*Antibiotic Prophylaxis*); vaccination (NCIT:C15346) noting poor polysaccharide responses; nutritional/GERD support; cardiac surveillance; developmental support — physical therapy (NCIT:C15302), occupational therapy (NCIT:C121351), speech-language therapy (NCIT:C159273).

**Pathway-directed/experimental (rationale: reduce NRF2):**
- **Luteolin** (CHEBI:15864; NCIT:C68467) — flavonoid NRF2 inhibitor; 50 µM reduced NRF2 "up to 90%" and lowered AKR1B10/AKR1C1 mRNA in P1 fibroblasts (acts KEAP1-independently; cf. A549 data PMID 21402146); given orally 50 mg/day.
- **Ascorbic acid** (CHEBI:29073; NCIT:C285) — weaker/inconsistent in vitro; 200 mg/day with luteolin.
- Combined 6-month treatment of P1: normalized liver enzymes, clinical improvement, **no homocysteine change**, no reported side effects — uncontrolled, single patient, both drugs together.
- Treatable-ID review lists "NRF2 superactivity": **ascorbic acid + luteolin**, evidence "4 to 5," expected effect "A" (improves psychomotor/cognitive development), no patient outcome data.

**Cautioned against:** NRF2-inducing drugs, e.g., **dimethyl fumarate** (CHEBI:76004).

**Advanced therapeutics / pharmacogenomics / surgery / combination / personalized algorithms / trial outcomes:** **none disease-specific**; no IMDDHH trials on ClinicalTrials.gov (only cancer/other NRF2–KEAP1 studies). Not applicable.

## 13. Prevention

- **Primary:** none for a de novo dominant mutation; only avoidance of NRF2-inducing exposures in diagnosed patients.
- **Secondary:** proposed (unvalidated) **newborn screening** via homocysteine + G6PD.
- **Tertiary:** infection prophylaxis/Ig support, cardiac/hepatic surveillance, developmental/rehabilitative support, trial pathway therapy.
- **Genetic counseling** (NCIT:C15240): de novo origin (low recurrence, caveat for germline mosaicism); 50% transmission if affected individual reproduces.
- Immunization/behavioral/public-health/prophylactic programs: none established.

## 14. Other Species / Natural Disease

- **Taxonomy/orthologs:** human *NFE2L2* Gene 4780 (NCBITaxon:9606); mouse *Nfe2l2* Gene **18024** (NCBITaxon:10090); zebrafish *nfe2l2a* Gene **360149** (NCBITaxon:7955); mouse *Keap1* Gene 50868.
- **Natural disease in other species:** none reported (no OMIA entry retrieved); no veterinary relevance established.
- **Comparative biology:** pathway deeply conserved. Constitutive NRF2 activation is **lethal in mice and zebrafish** when KEAP1 is removed, and **rescued by reducing NRF2** in both (PMID 14517554; PMID 36934645) — strong evidence for a conserved dosage-sensitive mechanism. Tissue-specific constitutive-NRF2 mouse models reproduce human-relevant phenotypes (bone PMID 29542224; renal PMID 28233855; cardiac PMID 32064894).
- **Transmission/zoonosis:** N/A (non-infectious genetic disease).

## 15. Model Organisms

No model carrying a patient-specific NFE2L2 degron allele is reported. Relevant surrogates (all modeling **constitutive NRF2 activation**):

- **Mouse (NCBITaxon:10090):** *Keap1*-null — constitutive Nrf2 activation; normal at birth, severe postnatal growth retardation, death by ~P21 from esophageal/forestomach hyperkeratosis; **rescued by Nrf2 knockout** (PMID 14517554). Recapitulates postnatal failure-to-thrive; does **not** recapitulate the immune/white-matter phenotype, and the lethal esophageal hyperkeratosis is largely absent in patients (key limitation). Conditional *Keap1* deletions model organ branches: bone (PMID 29542224), renal/NDI (PMID 28233855), T-cell infection control/Th17-Treg (PMID 39612322, PMID 42970945), NKT development (PMID 30995469), cardiomyopathy (PMID 32064894, PMID 36497112). *Nfe2l2*-null mice (opposite direction) show vacuolar leukoencephalopathy with astrogliosis (PMID 17525273) — a dose contrast.
- **Zebrafish (NCBITaxon:7955):** *keap1a/keap1b* double-KO — larval lethality from Nrf2 hyperactivation, rescued by an Nrf2 mutation (PMID 36934645).
- **In vitro:** patient **skin fibroblasts** (P1 only; CL:0000057) — the sole disease-specific cell model (NRF2 accumulation, ARE overexpression, reductive shift, luteolin response); heterologous 293T/HaCaT systems in cited degron studies; **saturation genome editing** of NFE2L2 (PPR1271599, 2026).
- **Resources:** MGI, ZFIN, Alliance of Genome Resources, IMPC/IMSR for Keap1/Nfe2l2 alleles.

## Key references (retrieved this session)

- **Huppke P, Weissbach S, et al.** Activating de novo mutations in NFE2L2 encoding NRF2 cause a multisystem disorder. *Nat Commun* 2017;8:818. **PMID 29018201**; PMCID PMC5635015; DOI 10.1038/s41467-017-00932-7. *(Defining clinical/mechanistic paper; 4 patients.)* https://www.nature.com/articles/s41467-017-00932-7
- Shibata T, et al. Cancer related mutations in NRF2 impair its recognition by Keap1-Cul3 E3 ligase and promote malignancy. *PNAS* 2008. **PMID 18757741**.
- Wakabayashi N, et al. Keap1-null mutation leads to postnatal lethality due to constitutive Nrf2 activation. *Nat Genet* 2003;35:238-45. **PMID 14517554**.
- Genetic hyperactivation of Nrf2 causes larval lethality in Keap1a/Keap1b-double-knockout zebrafish. *Redox Biol* 2023. **PMID 36934645**.
- Hubbs AF, et al. Vacuolar leukoencephalopathy … in mice lacking Nrf2. *Am J Pathol* 2007. **PMID 17525273**.
- Kobayashi EH, et al. Nrf2 suppresses macrophage inflammatory response. *Nat Commun* 2016;7:11624. **PMID 27211851**.
- Zhu Z, et al. KEAP1 facilitates adaptation of T cells to chronic antigen stimulation. *Sci Immunol* 2024. **PMID 39612322**.
- Pyaram K, et al. Keap1-Nrf2 System … invariant NKT cells. *Cell Rep* 2019. **PMID 30995469**.
- Suzuki T, et al. Hyperactivation of Nrf2 … nephrogenic diabetes insipidus. *Nat Commun* 2017;8:14577. **PMID 28233855**.
- Yoshida E, et al. Hyperactivation of Nrf2 leads to hypoplasia of bone. *Genes Cells* 2018;23:386-392. **PMID 29542224**.
- Reductive Stress Causes Pathological Cardiac Remodeling. *Antioxid Redox Signal* 2020. **PMID 32064894**.
- Luteolin inhibits Nrf2 … A549 cells. *Free Radic Biol Med* 2011. **PMID 21402146**.
- Tangye SG, et al. Human Inborn Errors of Immunity: 2019 Update (IUIS). *J Clin Immunol* 2020;40:24-64. **PMID 31953710** (+ 2024 update, PMC12829761).
- Hoytema van Konijnenburg EMM, et al. Treatable inherited metabolic disorders causing intellectual disability: 2021. *Orphanet J Rare Dis* 2021;16:170. **PMID 33845862**.
- Database records: ClinVar VCV000445148/445149/445150/376466 (E-utilities); gnomAD v4 (variants absent); HGNC:7782/23177; Orphanet ORPHA:619979/Orphadata; MONDO:0060591 & MONDO:0850071 (OLS4); HPO annotations for OMIM:617744.

### Curation caveats
1. **n = 4** — every frequency/clinical statement derives from one 2017 report; percentages are case fractions, not population estimates.
2. **Mechanism is largely inferred** from Keap1-knockout animals and cell lines, not patient tissue (only one patient's fibroblasts studied; no patient omics). Immunodeficiency, leukoencephalopathy, low-homocysteine, and low-creatinine mechanisms are explicitly **hypotheses** in the source.
3. **Direction matters:** this is NRF2 **gain**-of-function — do not conflate with the much larger NRF2-*deficiency* or somatic-cancer literatures.
4. **Duplicate MONDO classes** (MONDO:0060591 / MONDO:0850071) and a minor ICD-10 discrepancy (E72.8 vs E72.1) should be reconciled.
5. Later "cases" (Iranian PID VUS; short-stature WES; PCD exon-deletion modifier) are **not validated IMDDHH diagnoses**, and a deletion would be mechanistically opposite.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 28 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41467-017-00932-7` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.70962/jhi.20250003` (1 mention) - Identifier did not resolve to a record
- `DOI:10.64898/2026.06.30.735631` (4 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42260890` *(abstract only)*: "this model remains hypothetical"
  - Text part not found as substring: 'this model remains hypothetical' (note: only abstract available for PMID:42260890, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.64898/2026.06.30.735631`: "a rare NFE2L2 germline variant linked to a developmental syndrome"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 122 |
| Resolved | 102 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 16 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 87 |
| Terms named correctly | 77 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 5 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0850071` (10 mentions) - the report calls it "developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome", "OLS4"; MONDO calls it **developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome**
- `HP:0410178` (3 mentions) - the report calls it "Elevated circulating glucose-6-phosphate dehydrogenase activity", "elevated erythrocyte G6PD"; HP calls it **Elevated circulating glucose-6-phosphate dehydrogenase activity**
- `UBERON:0002048` (2 mentions) - the report calls it "Respiratory/skin:** lung"; UBERON calls it **lung**
- `MONDO:0015517` (2 mentions) - the report calls it "common variable immunodeficiency", "CVID"; MONDO calls it **common variable immunodeficiency**
- `NCBITaxon:9606` (2 mentions) - the report calls it "Homo sapiens", "Taxonomy/orthologs:** human *NFE2L2* Gene 4780"; NCBITaxon calls it **Homo sapiens**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0500152` (3 mentions) - the report calls it "Hypocystinemia", "cysteine"; HP calls it **Hypocystinemia**
- `UBERON:0000178` (2 mentions) - the report calls it "Immune/hematologic:** blood"; UBERON calls it **blood**, and lists "whole blood" among its other names
- `UBERON:0002107` (2 mentions) - the report calls it "liver", "Hepatic:** liver"; UBERON calls it **liver**
- `HP:0000006` (2 mentions) - the report calls it "Autosomal dominant inheritance", "autosomal dominant", "Inheritance:** **autosomal dominant"; HP calls it **Autosomal dominant inheritance**, and lists "Autosomal dominant" among its other names
- `MONDO:0009352` (2 mentions) - the report calls it "classic homocystinuria", "classic homocystinuria/CBS deficiency"; MONDO calls it **classic homocystinuria**, and lists "homocystinuria due to CBS deficiency" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0850071` - called "developmental delay-immunodeficiency-leukoencephalopathy-hypohomocysteinemia syndrome", "OLS4"
- `ORPHA:619979` - called "Orphanet", "Orphadata, 2026-12-14"
- `HP:0410178` - called "Elevated circulating glucose-6-phosphate dehydrogenase activity", "elevated erythrocyte G6PD"
- `HP:0500152` - called "Hypocystinemia", "cysteine"
- `UBERON:0002316` - called "white matter", "Brain/nervous system:** cerebral **white matter"
- `UBERON:0002107` - called "liver", "Hepatic:** liver"
- `HP:0000006` - called "Autosomal dominant inheritance", "autosomal dominant", "Inheritance:** **autosomal dominant"
- `NCIT:C16809` - called "Magnetic Resonance Imaging", "MRI"
- `MONDO:0015517` - called "common variable immunodeficiency", "CVID"
- `MONDO:0009352` - called "classic homocystinuria", "classic homocystinuria/CBS deficiency"
- `NCIT:C15240` - called "Genetic Counseling", "Genetic counseling"
- `NCBITaxon:9606` - called "Homo sapiens", "Taxonomy/orthologs:** human *NFE2L2* Gene 4780"
- `NCBITaxon:10090` - called "Mus musculus", "Mouse"
- `NCBITaxon:7955` - called "Danio rerio", "Zebrafish"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617744` (6 mentions)
- `Orphanet:619979` (1 mention)
- `ORPHA:619979` (4 mentions), reported as "Orphanet", "Orphadata, 2026-12-14"
- `GARD:0022468` (1 mention)

### Terms the ontology service could not be reached for

7 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0060591` (11 mentions)
- `HP:0002315` (2 mentions)
- `HP:0030353` (2 mentions)
- `CL:0000236` (2 mentions)
- `CL:0000972` (3 mentions)
- `GO:0002250` (2 mentions)
- `UBERON:0002316` (3 mentions)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0011108` (2 mentions)
- `HP:0002750` (2 mentions)
- `HP:0000964` (2 mentions)
- `HP:6000397` (2 mentions)
- `HP:0500152` (3 mentions)
- `CL:0000232` (3 mentions)
- `GO:0005829` (3 mentions)