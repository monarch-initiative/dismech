---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-6
cached: false
start_time: '2026-12-25T01:30:28.057221'
end_time: '2026-12-25T01:42:39.492679'
duration_seconds: 731.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: '"GUCY2C-Related Meconium Ileus"'
  mondo_id: MONDO:0013843
  category: Mendelian
  causal_genes: GUCY2C
  omim_id: OMIM:614665
  synonyms: meconium ileus caused by mutation in GUCY2C; GUCY2C meconium ileus; meconium
    ileus due to guanylate cyclase 2C deficiency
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
  web_search_requests: 16
  num_turns: 44
  total_cost_usd: 2.7054647500000004
  session_id: 877f99f1-190f-4ec9-8666-17451cee6a69
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 233
  retrieval_calls: 228
  assistant_text_blocks: 4
citation_count: 37
reference_validation:
  total_references: 36
  verified: 33
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.083
  quotes_checked: 9
  quotes_valid: 9
  quotes_not_checkable: 1
  relevance_assessed: 33
  on_topic: 15
  unresolved_references:
  - DOI:10.3389/fonc.2018.00299
  - DOI:10.1038/ejhg.2014.236
  - DOI:10.1136/gutjnl-2015-309441
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 11
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 43
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0013843
    reported_labels:
    - intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency
    - EBI OLS4
    ontology_label: intestinal obstruction in the newborn due to guanylate cyclase
      2C deficiency
  not_configured: 6
  not_configured_terms:
  - ORPHA:314376
  - OMIM:614665
  - MGI:106903
  - RGD:2771
  - GARD:0017418
  - GENCC:100002
  service_unreachable: 5
  obsolescence_unchecked: 3
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** "GUCY2C-Related Meconium Ileus"
- **MONDO ID:** MONDO:0013843 (if available)
- **Causal gene(s):** GUCY2C
- **OMIM:** OMIM:614665
- **Synonyms:** meconium ileus caused by mutation in GUCY2C; GUCY2C meconium ileus; meconium ileus due to guanylate cyclase 2C deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **"GUCY2C-Related Meconium Ileus"** covering all of the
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

Case reports and ontology IDs are in hand. I'm now pulling variant-level detail, a 2025 mechanism review and treatment sources, then I'll write the report.

# GUCY2C-Related Meconium Ileus (MONDO:0013843, OMIM 614665): Disease Characteristics Report

**Causal gene.** This report covers the autosomal recessive form of neonatal meconium ileus caused by biallelic loss-of-function variants in **GUCY2C**, HGNC:4688 (GUCY2C). The gene encodes guanylyl cyclase C (GC-C). It is a different disease from cystic fibrosis (CFTR) and from the dominant, gain-of-function GUCY2C disorder MONDO:0013825 (congenital diarrhea 6).

**How to read the evidence**
- **Interpretation.** I followed the MONDO ID and gene supplied. "Affected" means postnatal meconium ileus (MI) unless stated otherwise.
- **Access limits.** Publisher, OMIM, ClinVar, gnomAD and PMC pages blocked automated reading. Evidence tiers are marked as follows:
  - **[A]** abstract, record or database entry retrieved through an API or page fetch.
  - **[S]** full-text or database detail seen only through search-engine extracts. Check these against the paper before curating them.
- **Stopped search.** One literature-search step was halted by a safeguard: "Haiku 5.5 can't help with this… Details: `[bio]`" (request req_011CiMah2nE1N7Fb9BeLy3Dq). I did not redo it. It covered original knockout-mouse papers, CF meconium ileus modifier studies, outcome series for non-CF meconium ileus, and enema/surgery reviews. The affected sections say so.
- **Evidence base.** I found seven published families, so most frequencies below are weak estimates.

---

## 1. Disease Information

**Overview.** Meconium ileus is obstruction of the distal ileum and cecum by inspissated meconium, present from birth ([MedGen C2939175](https://ncbi.nlm.nih.gov/medgen/C2939175)) [A]. In the GUCY2C form it occurs without other cystic fibrosis features such as lung or pancreatic disease. The Orphanet-derived definition calls it extremely rare and autosomal recessive, with partial penetrance ([MedGen C4518781](https://ncbi.nlm.nih.gov/medgen/C4518781)) [A].

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0013843 (intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency) | [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0013843&ontology=mondo) |
| Parent concept | MONDO:0054868 (meconium ileus) | [MedGen](https://ncbi.nlm.nih.gov/medgen/C2939175) |
| OMIM phenotype / gene | 614665 / 601330 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C2939175) |
| Orphanet | ORPHA:314376 | [GARD](https://rarediseases.info.nih.gov/assets/singles/17418.json) |
| GARD | 17418 | [GARD](https://rarediseases.info.nih.gov/assets/singles/17418.json) |
| UMLS/MedGen | C4518781 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C4518781) |
| SNOMED CT | 733447005 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C4518781) |
| ICD-11 | KB87.Y (KEGG mapping) | [KEGG H03054](https://www.kegg.jp/entry/H03054) |
| ICD-9-CM | 777.1 (MONDO mapping) | [OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0013843&ontology=mondo) |
| ICD-10, MeSH | No disease-specific code found | – |

**Synonyms** ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0013843&ontology=mondo)) [A]
- Meconium ileus caused by mutation in GUCY2C
- GUCY2C meconium ileus
- Meconium ileus due to guanylate cyclase 2C deficiency
- "Meconium ileus" alone is only a broad synonym

**Data provenance.** Knowledge comes from published family and case reports, aggregated by OMIM, Orphanet and HPO. I found no registry, EHR cohort or natural-history study.

**Gene–disease validity.** One GenCC submitter (Labcorp Genetics, formerly Invitae) rates the relationship **Strong**, autosomal recessive, evaluated in April 2020 ([GenCC](https://thegencc.org/submissions/SGC-111198.1)) [A].

---

## 2. Etiology

**Primary cause.** The cause is genetic: germline biallelic GUCY2C variants that reduce or abolish receptor activity. In the founding report, two unrelated consanguineous Bedouin kindreds carried different homozygous mutations (Romi et al. 2012, [PMID:22521417](https://pubmed.ncbi.nlm.nih.gov/22521417/)) [A].

**Genetic risk factors**
- Biallelic GUCY2C variants.
- Parental consanguinity, seen in several but not all families (Section 9).
- Modifier genes are suspected because penetrance is incomplete. None has been identified for this disease.

**Environmental risk factors.** None identified in the sources retrieved.

**Protective factors**
- No protective allele or exposure has been shown for the meconium ileus itself.
- The variants may protect carriers against another disease. The authors reasoned from mice: "Because GUCY2C heterozygous and homozygous mutant mice are resistant to E. coli STa enterotoxin-induced diarrhea…" ([PMID:22521417](https://pubmed.ncbi.nlm.nih.gov/22521417/)) [A]. They proposed a selective advantage in the Bedouin desert setting ([press summary, 3 May 2012](https://medicalxpress.com/news/2012-05-group-genetic-mutations-intestinal-obstruction.pdf)). This is a hypothesis and has not been tested in people.

**Gene–environment interaction.** The enterotoxin hypothesis above is the only candidate found. It concerns infection risk, not the onset of meconium ileus.

---

## 3. Phenotypes

| Phenotype | HPO term | Onset / severity | Frequency | Evidence |
|---|---|---|---|---|
| Meconium ileus (sign) | HP:0004401 (Meconium ileus) | Congenital; moderate to life-threatening | 11/15 (73%) of c.1160A>G homozygotes | [PMID:22521417](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/) [S]; [HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665) [A] |
| Congenital onset | HP:0003577 (Congenital onset) | – | 11/11 affected | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665) [A] |
| Second-trimester echogenic bowel (imaging) | HP:0010943 (Echogenic fetal bowel) | Prenatal, 18 and 19 weeks | Affected members of the Lebanese family | [PMID:25370039](https://pubmed.ncbi.nlm.nih.gov/25370039/) [A]; weeks [S] |
| Microcolon (imaging) | HP:0004388 (Microcolon) | Congenital | Not quantified | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665) [A] |
| Chronic diarrhea (symptom) | HP:0002028 (Chronic diarrhea) | Infancy; can be severe | 2/15 | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665) [A] |
| Late distal obstruction with meconium pellets | No specific term assigned | Age 5 years | 1 Indian patient | [PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext) [S] |
| Abnormal sweat electrolytes (laboratory) | HP:0040128 (Abnormal sweat electrolytes) | – | **Absent**, 0/15 | [HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665) [A] |

**Points for curation**
- **Prenatal sign.** "The earliest manifestation of the affected individuals was the presence of second trimester fetal echogenic bowel" (Smith et al. 2015, [PMID:25370039](https://pubmed.ncbi.nlm.nih.gov/25370039/)) [A].
- **Prenatal signs can resolve.** One clinically unaffected Bedouin homozygote had clear sonographic evidence of meconium ileus late in pregnancy, yet passed stool unaided after birth ([PMC3376486](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/)) [S].
- **Diarrhea is paradoxical.** Reduced secretion would not predict it. In the original kindred, first described by Tal et al. in 1985, two affected siblings developed chronic diarrhea in infancy. One died at 4 months of sepsis and severe malnutrition ([OMIM 614665](https://www.ncbi.nlm.nih.gov/omim/614665)) [S].
- **Pancreas and lung are spared.** The Bedouin kindred had no clinical steatorrhea, qualitatively normal stool trypsin, and no CF-type lung disease ([PMC3376486](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/)) [S].

**General neonatal presentation, not GUCY2C-specific.** Signs include HP:0003270 (Abdominal distention), HP:0034754 (Bilious emesis), delayed stool passage, or signs of septic shock ([Connecticut Children's](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus)) [A].

**Quality of life.** No quality-of-life instrument data were found. Likely burdens are neonatal surgery, temporary ileostomy and later bowel symptoms (inferred).

---

## 4. Genetic and Molecular Information

**Gene**

| Item | Value |
|---|---|
| Gene | HGNC:4688 (GUCY2C), 12p12.3, NCBI Gene 2984, MANE NM_004963.4 ([HGNC](https://rest.genenames.org/fetch/symbol/GUCY2C)) [A] |
| Protein | UniProt P25092, 1,073 amino acids ([UniProt](https://rest.uniprot.org/uniprotkb/P25092.txt)) [A] |
| Domains | Extracellular 24–430; transmembrane 431–454; kinase homology 489–749 (predicted inactive); guanylate cyclase 824–954 [A] |

**Reported variants**

Genomic positions, frequencies and predictions come from Ensembl VEP (GRCh38, ENST00000261170; [example query](https://rest.ensembl.org/vep/human/hgvs/ENST00000261170:c.1160A>G?content-type=application/json)) [A]. The gnomAD version was not stated.

| Variant | Domain | Genotype in patients | gnomAD exomes | In silico (SIFT / PolyPhen) | ClinVar label via Ensembl | Family |
|---|---|---|---|---|---|---|
| c.1160A>G, p.Asp387Gly (rs587776905) | Extracellular, ligand-binding | Homozygous | 1.4×10⁻⁶ | Tolerated / benign | Pathogenic | Bedouin 1 |
| c.2270dupA, frameshift | Truncates before the catalytic domain | Homozygous | Not returned | N/A | Not returned | Bedouin 2 |
| c.2782T>C, p.Cys928Arg (rs587784573) | Catalytic | Homozygous, or in trans with A670T | 1.4×10⁻⁶ | Deleterious / probably damaging | Pathogenic | Lebanese |
| c.2008G>A, p.Ala670Thr (rs587784572) | Kinase homology | Compound heterozygous | 3.3×10⁻⁵ | Deleterious / benign | Uncertain significance and pathogenic (conflicting) | Lebanese |
| c.2575A>G, p.Ile859Val | Catalytic | Compound heterozygous | Not retrieved | Not retrieved | Not retrieved | US infant |
| c.2864_2865delinsTA, p.Ser955Leu | One residue past the annotated catalytic domain | Compound heterozygous | Not retrieved | Not retrieved | Not retrieved | US infant |
| c.2113C>T, p.Arg705Cys (rs771103086) | Kinase homology | Homozygous | 8.9×10⁻⁶ | Deleterious / probably damaging | Uncertain significance | Indian case 1 |
| c.1997A>G, p.Tyr666Cys (rs562942379) | Kinase homology | Homozygous | 4.0×10⁻⁵ | Deleterious / probably damaging | Likely pathogenic and uncertain significance | Indian cases 2 and 3 |

**Sources for genotypes**
- Bedouin: [PMID:22521417](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/) [S]
- Lebanese: [PMID:25370039](https://pmc.ncbi.nlm.nih.gov/articles/PMC4463511/) [S]
- US infant: Woods et al. 2019, [PMID:31079856](https://pubmed.ncbi.nlm.nih.gov/31079856/) for compound heterozygosity [A]. Variant names come from the review by Bose et al. 2020, [PMID:32293781](https://pmc.ncbi.nlm.nih.gov/articles/PMC7611479/) [S].
- Indian: Varkki et al. 2021, [PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext) [S]. The source extract gave only the protein change for Tyr666Cys. I inferred c.1997A>G, and VEP confirmed that it encodes p.Tyr666Cys.

**Strength of variant evidence**
- **D387G** is the best supported, with segregation in a large kindred plus a functional assay. Standard predictors nevertheless call it benign, so in silico scores can miss pathogenic alleles here.
- **c.2270dupA** is a predicted null allele.
- **A670T is doubtful.** PolyPhen results conflict between VEP (benign) and the original paper (damaging [S]). The unaffected mother also carried A670T with C928R, the same genotype as her affected child.
- **I859V and S955L** are both classed as uncertain in the 2020 review [S]. I859V is also listed as a natural variant (rs34890806) in [UniProt](https://rest.uniprot.org/uniprotkb/P25092.txt) [A].
- **The Indian variants** were not functionally tested, so causality is inferred ([PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext)) [S].

**Functional consequence: loss of function**
- D387G, tested in HEK293 cells, lowered cyclase activation. The size of the reduction is reported inconsistently:

| Reported reduction | Source |
|---|---|
| About 60% | [UniProt](https://rest.uniprot.org/uniprotkb/P25092.txt) [A]; [OMIM 601330](https://omim.org/entry/601330) [S] |
| About 50% | A review seen in search extracts [S] |
| 40% | [PMID:32293781](https://pmc.ncbi.nlm.nih.gov/articles/PMC7611479/) [S] |

- Check the primary figure before curating a number.
- C928R has been *proposed* to impair the dimer-dependent catalytic domain. This was not assayed ([PMC4463511](https://pmc.ncbi.nlm.nih.gov/articles/PMC4463511/)) [S].

**Allelic contrast.** Heterozygous activating variants cause secretory diarrhea instead. "Dominant gain-of-function GUCY2C mutations lead to elevated intracellular cyclic guanosine monophosphate levels" (Müller et al. 2016, [PMID:25994218](https://pubmed.ncbi.nlm.nih.gov/25994218/)) [A].

**Origin.** Variants are germline. No somatic role in this disease was found.

**Modifier genes.** None established. The founding paper proposed the reverse relationship, that GUCY2C may itself modify meconium ileus in CF ([PMID:22521417](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/)) [S]. I did not review CF modifier studies (stopped search).

**Epigenetic and chromosomal abnormalities.** No disease-specific information found.

---

## 5. Environmental Information

- **Environmental and lifestyle factors:** none identified. The disease begins before birth.
- **Infectious agents:** none cause it. GC-C is, however, the receptor for *E. coli* heat-stable enterotoxin ([UniProt P25092](https://rest.uniprot.org/uniprotkb/P25092.txt)) [A], which underlies the resistance hypothesis in Section 2.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. **Biallelic GUCY2C loss-of-function variants** result in a GC-C receptor that is absent, truncated or poorly activated. *Demonstrated for D387G. Predicted for c.2270dupA. Inferred for the others.*
2. **Defective GC-C** leads to reduced cGMP synthesis from GTP when guanylin or uroguanylin bind. *Demonstrated in vitro for D387G.*
3. **Low epithelial cGMP** leads to reduced activation of cGMP-dependent protein kinase II (PKGII). *Inferred from normal physiology.* The pathway then branches:
   - **3a. Secretory branch.** Less CFTR phosphorylation results in less chloride and bicarbonate secretion. *Inferred in patients.*
   - **3b. Absorptive branch.** Loss of NHE3 inhibition results in continued sodium and water absorption. *Inferred in patients.*
4. **Branches 3a and 3b converge**, resulting in a dehydrated, poorly alkalinized fetal gut lumen. *Inferred.*
5. **Luminal dehydration** leads to thick, adherent meconium in the distal ileum. *Inferred by analogy with CF.*
6. **Inspissated meconium** causes intraluminal obstruction, seen before birth as echogenic bowel. *Observed clinically.*
7. **Obstruction** results in upstream dilation and an unused, narrow colon (microcolon). *Observed clinically.*
8. **Untreated or complicated obstruction** can lead to volvulus, atresia, necrosis, perforation and meconium peritonitis. *Established for meconium ileus generally, not shown specifically for GUCY2C.*

**Modulating branch.** Unknown factors allow some homozygotes to clear meconium. This explains the 73% penetrance. *Mechanism unknown.*

**Unexplained branch.** Chronic diarrhea and high ileostomy output occur in a few patients. The Indian authors noted that high output looked more like gain of function ([PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext)) [S]. No mechanism has been demonstrated.

### Supporting evidence

- **Pathway steps.** cGMP-activated PKGII phosphorylates both CFTR and NHE3. This raises chloride and bicarbonate secretion and inhibits sodium uptake (review, Rappaport & Waldman 2018, [PMID:30131940](https://www.frontiersin.org/articles/10.3389/fonc.2018.00299/full), and related reviews) [S].
- **CFTR link, mouse.** "GC-C activation leads to CFTR-mediated ASR in all segments of the intestine" (ASR = airway-type label used in the abstract for the anion secretory response) (Xiu et al. 2026, [PMID:41297905](https://pubmed.ncbi.nlm.nih.gov/41297905/)) [A].
- **PKGII is not the only route, mouse.** "50% of the linaclotide-induced fluid loss in vivo, while dependent on CFTR activation and NHE3 inhibition, does not involve cGKII" (Liu et al. 2020, [PMID:32422138](https://pubmed.ncbi.nlm.nih.gov/32422138/)) [A]. Step 3 is therefore a simplification.
- **Regulatory proteins, 2025.** The NHERF4 PDZ domain "inhibited GCC catalytic activity, while NHERF1-3 binary binding had no impact" (Ramananda et al. 2025, [PMID:40759370](https://pubmed.ncbi.nlm.nih.gov/40759370/)) [A].
- **Why newborns.** GC-C levels are reported to be highest in newborns ([PMC3376486](https://pmc.ncbi.nlm.nih.gov/articles/PMC3376486/)) [S]. This fits the timing but does not prove it.

### Annotation summary

| Category | Terms |
|---|---|
| Molecular function | GO:0004383 (guanylate cyclase activity), decreased |
| Biological process | GO:0007168 (receptor guanylyl cyclase signaling pathway); GO:0006182 (cGMP biosynthetic process); GO:0006821 (chloride transport); GO:0015701 (bicarbonate transport); GO:0050892 (intestinal absorption) |
| Cell types | CL:0002563 (intestinal epithelial cell); CL:0019033 (enterocyte) |
| Chemicals | CHEBI:16356 (3',5'-cyclic GMP); CHEBI:15996 (GTP); CHEBI:17996 (chloride) |
| Pathway genes | HGNC:4682 (GUCA2A); HGNC:4683 (GUCA2B); HGNC:9416 (PRKG2); HGNC:1884 (CFTR); HGNC:11073 (SLC9A3) |

### Other categories

- **Immune involvement:** not shown in patients. Mouse data are mixed (Section 15).
- **Metabolic changes:** none reported beyond fluid and ion transport.
- **Transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data:** none found for this disease.

---

## 7. Anatomical Structures Affected

| Level | Structure |
|---|---|
| Primary organ | UBERON:0002116 (ileum), distal part, within UBERON:0002108 (small intestine) |
| Also involved | UBERON:0001153 (caecum) |
| Secondary | UBERON:0001155 (colon), narrow from disuse |
| Tissue | UBERON:0001277 (intestinal epithelium) |
| Luminal material | UBERON:0007109 (meconium) |
| Cells | CL:0019033 (enterocyte) |
| Subcellular | GO:0016324 (apical plasma membrane), inferred site of signaling; GO:0005789 (endoplasmic reticulum membrane), location of an immature 130 kDa form ([UniProt](https://rest.uniprot.org/uniprotkb/P25092.txt)) [A] |

- **Body system:** digestive. Lung, pancreas and sweat gland are spared, unlike CF.
- **Lateralization:** not applicable.

---

## 8. Temporal Development

- **Onset:** congenital, and detectable from the second trimester. Obstruction presents acutely at birth.
- **Course:** usually a single neonatal episode. After relief, some children do well.
- **Late events:** one patient obstructed again at age 5. Her previous abdominal surgery may have contributed ([PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext)) [S].
- **Spontaneous resolution:** possible around birth, as shown by the Bedouin homozygote with prenatal signs only [S].
- **Critical periods:** the second trimester onward for detection, and the first days of life for relieving the obstruction.
- **Staging:** no GUCY2C-specific system. Clinicians use "simple" versus "complicated" meconium ileus.

---

## 9. Inheritance and Population

**Inheritance.** HP:0000007 (Autosomal recessive inheritance) ([HPO](https://ontology.jax.org/api/network/annotation/OMIM:614665)) [A].

**Penetrance.** Incomplete, HP:0003829 (Typified by incomplete penetrance): 11 of 15 c.1160A>G homozygotes, or 73% [S]. The unaffected Lebanese mother is another probable example, if A670T is truly pathogenic.

**Expressivity.** Variable. The Lebanese proband (C928R homozygote) needed surgical bowel cleansing. The younger compound-heterozygous sibling cleared with hydration ([PMC4463511](https://pmc.ncbi.nlm.nih.gov/articles/PMC4463511/)) [S].

**Published families located**

| Population | Families | Consanguinity | Reference |
|---|---|---|---|
| Negev Bedouin | 2 | Yes | [PMID:22521417](https://pubmed.ncbi.nlm.nih.gov/22521417/) |
| Lebanese | 1 | Yes, first cousins | [PMID:25370039](https://pubmed.ncbi.nlm.nih.gov/25370039/) |
| "Non-Middle Eastern origin" | 1 | Not stated | [PMID:31079856](https://pubmed.ncbi.nlm.nih.gov/31079856/) |
| South Indian | 3 | Case 1 yes; case 3 no; case 2 not established | [PMID:33883099](https://pubmed.ncbi.nlm.nih.gov/33883099/) |

**Epidemiology**
- **Prevalence and incidence:** not established. [GARD](https://rarediseases.info.nih.gov/assets/singles/17418.json) shows broad placeholder-style estimates without a source. They should not be used.
- **All-cause meconium ileus:** quoted at about 1 in 25,000 neonates, with up to 80% having CF ([Connecticut Children's](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus)) [A]. The GUCY2C share of the remainder is unknown.

**Carrier frequency**
- In 240 unrelated Bedouin controls, 3 were heterozygous for the c.1160A>G variant and none were homozygous [S]. That is about 1.25% (my calculation).
- c.2270dupA was absent from 240 Bedouin controls [S].

**Founder effects.** A founder effect was assumed for the Bedouin variant [S]. The variant shared by two unrelated Indian families suggests possible local enrichment, but this is unproven.

**Sex ratio, anticipation and mosaicism.** No sex bias has been established. Anticipation is not expected for this variant type. No mosaicism was reported in the sources retrieved.

---

## 10. Diagnostics

**When to suspect it.** A newborn with meconium ileus, or a fetus with echogenic bowel, in whom CF has been excluded.

**Clinical tests**

| Test | Expected finding |
|---|---|
| Sweat test | Normal in Bedouin patients. One Indian patient had 43 mmol/L [S]. |
| CFTR analysis | No causal genotype |
| Stool elastase or trypsin | Normal in the patients tested [S] |
| Contrast enema | Microcolon and meconium-pellet filling defects |
| Abdominal X-ray | Air-filled loops with a right-lower-quadrant "soap-bubble" pattern |
| Fetal ultrasound | Echogenic bowel |

The general imaging findings are from [Connecticut Children's](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus) [A]. They are not specific to GUCY2C.

**Biomarkers and biopsy.** No validated biomarker or characteristic histology was found. Measuring cGMP response in patient tissue is a research idea only.

**Genetic testing**
- **Exome sequencing**, NCIT:C101295 (Whole Exome Sequencing), has the best track record. It solved the US case in the neonatal period ([PMID:31079856](https://pubmed.ncbi.nlm.nih.gov/31079856/)) [A] and all three Indian cases.
- **Author recommendation:** "gene sequencing tests, paying particular attention to variations in the GUCY2C gene, should be considered in all non-cystic fibrosis cases of meconium ileus" ([ECFS lay summary, 2021](https://www.ecfs.eu/sites/default/files/cf-research-article-files/JCF-D-20-00530R2_FINAL_Connett_180421.pdf)) [A].
- **Targeted testing** suits relatives and communities with a known variant.
- **Panel pitfall.** The Genomics England infantile enterocolitis panel now lists GUCY2C as *monoallelic*, for familial diarrhea only ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/176/gene/GUCY2C/)) [A]. A pipeline using that setting could miss biallelic meconium ileus.
- **Microarray, karyotype, FISH, mitochondrial and repeat-expansion tests:** no role shown.
- **Interpretation:** confirm phase, and treat rare missense variants cautiously without functional data.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| MONDO:0009061 (cystic fibrosis) | CFTR variants, abnormal sweat chloride, pancreatic or lung disease |
| MONDO:0018309 (Hirschsprung disease) | Absent ganglion cells on rectal biopsy (general knowledge, not retrieved here) |
| MONDO:0013825 (congenital diarrhea 6) | Heterozygous activating GUCY2C variant with elevated cGMP |
| Meconium plug, small left colon, ileal atresia, volvulus | Imaging or operative findings ([list source](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus)) |

**Important mimic.** Activating variants can also look obstructive at birth. A 2026 report describes a de novo heterozygous variant (c.2732A>G) with prenatal bowel dilatation, polyhydramnios and neonatal functional obstruction, but no mechanical stenosis (Cantagalli et al., [PMID:42318326](https://pubmed.ncbi.nlm.nih.gov/42318326/)) [A]. Zygosity and direction of effect must therefore both be established.

**Screening.** No newborn screening program for this disease was found. Cascade testing in known families is reasonable.

---

## 11. Outcome and Prognosis

No survival rate, life expectancy or disability data exist for this disease specifically. Individual outcomes reported:

| Patient | Outcome |
|---|---|
| Bedouin sibling | Chronic diarrhea; died at 4 months of sepsis and malnutrition [S] |
| Indian case 1 (R705C) | Repeat surgery and high ileostomy output; fatal cardiac arrest after ileostomy closure [S] |
| Indian case 2 (Y666C) | Ileostomy and short bowel resection; later thrived with normal stools [S] |
| Indian case 3 (Y666C) | Ileostomy closed; obstruction at age 5 needing ileocecal resection; then well on daily laxatives, BMI near the 50th centile [S] |
| Lebanese siblings | One needed surgical cleansing; one cleared with hydration [S] |

Sources: [PMID:33883099](https://www.cysticfibrosisjournal.com/article/S1569-1993(21)00105-3/fulltext), [OMIM 614665](https://www.ncbi.nlm.nih.gov/omim/614665), [PMC4463511](https://pmc.ncbi.nlm.nih.gov/articles/PMC4463511/).

- **General benchmark:** survival above 80% is quoted for meconium ileus of all causes ([Connecticut Children's](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus)) [A]. I did not review outcome series for non-CF meconium ileus (stopped search).
- **Expected advantage over CF:** without CF lung and pancreatic disease, long-term outlook should be better. This is an inference, not a measured result.
- **Prognostic factors:** none validated. Homozygosity for a severe allele looked worse than compound heterozygosity in one family only.

---

## 12. Treatment

There is no disease-specific therapy. Care follows general meconium ileus practice. Except where noted, the figures below come from one institutional page ([Connecticut Children's](https://www.connecticutchildrens.org/specialties-conditions/fetal-care-center/fetal-care-conditions/meconium-ileus)) [A], because the literature search on enema and surgery was stopped.

| Step | Approach | NCIT term | Notes |
|---|---|---|---|
| 1. Stabilize | Fluids, decompression, nutrition | NCIT:C29484 (Total Parenteral Nutrition) if feeding is delayed | Hydration alone sufficed in one Lebanese sibling [S] |
| 2. Simple disease | Fluoroscopic hyperosmolar contrast enema | NCIT:C28148 (Enema Administration) | 36–83% success; risks are perforation, hypovolemic shock and ischemia |
| 3. Failed enema or complicated disease | Surgical decompression | NCIT:C15266 (Laparotomy) | Always indicated in complicated disease |
| 3a. | Diversion | NCIT:C15257 (Ileostomy) | Used in all three Indian patients [S] |
| 3b. | Resection | NCIT:C51652 (Intestine Resection) | Anastomotic leak in up to 31% |
| 4. Long term | Laxatives as needed, follow-up | – | Authors suggest long-term follow-up [S] |
| 5. Family | Counseling | NCIT:C15240 (Genetic Counseling) | Section 13 |

**Avoiding overtreatment.** Indian case 2 received pancreatic enzymes for suspected CF. He thrived after they were stopped, once elastase and CFTR tests were normal [S].

**GC-C agonists (NCIT:C81001 (Linaclotide); CHEBI:68551 (linaclotide))**
- In CF models the approach has a rationale. "Linaclotide treatment improved intestinal transit in mice carrying either F508del or null Cftr mutations" (McHugh et al. 2018, [PMID:30118317](https://pubmed.ncbi.nlm.nih.gov/30118317/)) [A].
- GC-C agonism also rescued mutant CFTR in mice and patient-derived intestinal spheres (Arora et al. 2017, [PMID:28978796](https://pubmed.ncbi.nlm.nih.gov/28978796/)) [A].
- **These results should not be extrapolated to this disease.** The drug acts through the receptor that is defective here. A truncating genotype should not respond, while a partly active allele such as D387G might respond weakly. Both statements are inferences, and no patient data were found.
- Drugs acting downstream of GC-C are a logical research direction but untested in this disease.

**Gene, cell and RNA therapies; pharmacogenomics.** None found.

**Clinical trials.** A partial review of ClinicalTrials.gov meconium ileus records found none mentioning GUCY2C. NCT06048614 studies saline enemas for meconium obstruction of prematurity, a different condition ([search](https://clinicaltrials.gov/api/v2/studies?query.cond=meconium%20ileus&pageSize=20)) [A].

---

## 13. Prevention

- **Primary prevention:** no medical or lifestyle measure exists. Reproductive options for couples with known variants include carrier testing, prenatal diagnosis and preimplantation testing. This is general recessive-disease practice, and no GUCY2C guideline was found.
- **Genetic counseling:** each pregnancy of two carriers has a 25% chance of a biallelic genotype. Applying the 73% penetrance gives roughly an 18% chance of an affected child (my calculation). It applies only to c.1160A>G. The ECFS summary also stresses "a significant risk of it recurring in subsequent pregnancies" ([source](https://www.ecfs.eu/sites/default/files/cf-research-article-files/JCF-D-20-00530R2_FINAL_Connett_180421.pdf)) [A].
- **Secondary prevention:** in at-risk pregnancies, second-trimester ultrasound for echogenic bowel and delivery where pediatric surgery is available (inferred good practice). An abnormal scan does not guarantee postnatal disease.
- **Tertiary prevention:** watch for recurrent obstruction, constipation, diarrhea and poor weight gain.
- **Immunization, public health, environmental measures and drug prophylaxis:** not applicable.

---

## 14. Other Species and Natural Disease

- **Orthologs:** mouse *Gucy2c*, MGI:106903, NCBI Gene 14917, NCBITaxon:10090 (Mus musculus) ([Alliance](https://www.alliancegenome.org/api/gene/MGI:106903)) [A]; rat RGD:2771 ([HGNC](https://rest.genenames.org/fetch/symbol/GUCY2C)) [A].
- **Natural disease in animals:** I did not search OMIA or the veterinary literature, so no conclusion can be drawn. No breed information is available.
- **Conservation:** signaling is broadly conserved, but receptors differ. A 2024 study reports "important differences in ligand-binding affinity and GC activity between mouse GC-C and human GC-C" (Mishra et al., [PMID:38029963](https://pubmed.ncbi.nlm.nih.gov/38029963/)) [A].
- **Zoonotic potential:** none. This is a genetic disease.

---

## 15. Model Organisms

| Model | Finding | Relevance |
|---|---|---|
| *Gucy2c* knockout mouse | Viable, with no apparent change in intestinal fluidity ([review extract](https://www.frontiersin.org/articles/10.3389/fonc.2018.00299/full)) [S] | **Does not reproduce meconium ileus** |
| *Gucy2c* mutant mice, heterozygous and homozygous | Resistant to STa-induced diarrhea ([PMID:22521417](https://pubmed.ncbi.nlm.nih.gov/22521417/)) [A] | Confirms the secretory role |
| *Cftr*-null mouse | Severe obstruction with high mortality [S] | Better model of the obstruction, but wrong gene |
| GC-C⁻/⁻ with chemical (DSS) colitis | Damage "significantly less severe in GC-C(-/-) mice" ([PMID:21555532](https://pubmed.ncbi.nlm.nih.gov/21555532/)) [A] | Immune role |
| GC-C⁻/⁻ IL-10⁻/⁻ | Spontaneous colitis "significantly more severe" ([PMID:24244444](https://pubmed.ncbi.nlm.nih.gov/24244444/)) [A] | Opposite direction; depends on context |
| HEK293 cells with D387G | Reduced cGMP response [S] | Main human functional evidence |

**Why the mouse differs from humans.** Reviews suggest that cAMP–protein kinase A signaling may compensate in mice [S]. The species differ

I have enough well-sourced material. Writing the report now.

# Research Report: GUCY2C-Related Meconium Ileus (MONDO:0013843)

*Interpretation note: This report covers the autosomal-recessive, non-cystic-fibrosis form of meconium ileus caused by biallelic **loss-of-function variants in GUCY2C** (guanylate cyclase 2C; HGNC:4688), mapped to OMIM phenotype 614665 and MONDO:0013843. This is a distinct entity from the autosomal-dominant **gain-of-function** GUCY2C disorders (familial diarrhea 6 / congenital secretory diarrhea, OMIM 614616), which involve the same gene but opposite functional consequences; those are cited only for contrast. Because this is an extremely rare disorder (≈6–9 published families), many template sections have limited or no disease-specific data, and I flag these explicitly rather than extrapolating.*

*Evidence-access note: Several primary full texts (PMC, PubMed, OMIM, journal sites) were blocked by bot-challenges during retrieval. Content below was assembled from the open-access Europe PMC REST API (abstracts/metadata), EBI OLS4, HGNC/UniProt/Ensembl REST APIs, NCBI MedGen, GARD JSON, KEGG, GenCC, PanelApp, and web search snippets of the primary articles. Where a figure comes from a secondary summary (e.g., OMIM-derived) rather than the verified primary text, I say so.*

---

## 1. Disease Information

**Overview.** GUCY2C-related meconium ileus is an extremely rare autosomal-recessive gastrointestinal disorder of the newborn in which the distal ileum is obstructed by inspissated meconium, occurring **in the absence of cystic fibrosis** (normal sweat electrolytes, no pulmonary or pancreatic CF disease). It is caused by biallelic (homozygous or compound-heterozygous) loss-of-function variants in **GUCY2C**, which encodes the intestinal receptor guanylyl cyclase C (GC-C), an activator of CFTR-dependent fluid/ion secretion in the gut epithelium. The MONDO definition is: *"Any meconium ileus in which the cause of the disease is a mutation in the GUCY2C gene"* (MONDO:0013843, via EBI OLS4). KEGG frames it as: meconium ileus is usually caused by cystic fibrosis, but a non-CF autosomal-recessive form caused by GUCY2C mutations has been reported (KEGG H03054).

**Key identifiers** (verified via EBI OLS4, NCBI MedGen C4518781, GARD JSON id 17418, KEGG):
- **MONDO:** MONDO:0013843 (intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency)
- **OMIM:** 614665 (MECONIUM ILEUS)
- **Orphanet:** ORPHA:314376
- **MedGen:** UID 1390359 / CUI C4518781
- **GARD:** 17418 (GARD:0017418)
- **UMLS:** C4518781
- **SNOMED CT:** 733447005
- **ICD-9-CM:** 777.1 (MONDO mapping); **ICD-11:** KB87.Y per KEGG ("Intestinal obstruction of newborn"); no specific ICD-10 listed in GARD
- **MeSH:** no specific descriptor found for this concept in readable sources
- **Causal gene:** GUCY2C (HGNC:4688; NCBI Gene 2984; Ensembl ENSG00000070019; 12p12.3)

**Synonyms** (MONDO / GARD / MedGen / SNOMED): "intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency" (preferred); "meconium ileus caused by mutation in GUCY2C"; "GUCY2C meconium ileus"; "meconium ileus due to guanylate cyclase 2C deficiency"; broad synonym "meconium ileus."

**Nature of the evidence.** Information is derived almost entirely from **individual-patient case reports and small family studies** (aggregated into ~6–9 kindreds worldwide), not from large registries or EHR-derived cohorts. Disease-level aggregation exists only in curated ontology/knowledge resources (OMIM, Orphanet, MONDO, MedGen, GARD, KEGG, GenCC).

Ontology terms: MONDO:0013843 (intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency); HGNC:4688 (GUCY2C).

---

## 2. Etiology

**Primary cause — genetic.** The disease is monogenic and recessive: biallelic loss-of-function variants in GUCY2C abolish or sharply reduce GC-C enzymatic activity. The founding study (Romi et al., Am J Hum Genet 2012; PMID 22521417; DOI 10.1016/j.ajhg.2012.03.022) identified two unrelated consanguineous Negev Bedouin kindreds with autosomal-recessive meconium ileus not associated with CF, caused by **different homozygous GUCY2C mutations** that "sharply reduce or abolish guanylate cyclase 2C activity" (abstract, via Europe PMC). GenCC classifies the gene–disease relationship as **Strong**, autosomal recessive (submitter Labcorp Genetics/Invitae; GENCC:100002; accession SGC-111198.1), citing PMIDs 22521417, 25370039, 31079856.

**Genetic risk factors.**
- *Causal variants:* see Section 4. Loss-of-function or strongly hypomorphic missense/frameshift alleles in GUCY2C on both chromosomes.
- *Consanguinity:* A major risk factor — most reported homozygous cases are from consanguineous unions (Bedouin first-cousin families, Romi 2012; Lebanese first-cousin parents, Smith/Nikkel 2015 PMID 25370039; South Indian case 1 first cousins, Varkki 2021 PMID 33883099).
- *Founder effect:* In the Bedouin tribes a founder effect was assumed from the extended pedigrees (Romi 2012, via web summary of PMC3376486). GeneReviews catalogs GUCY2C among Bedouin founder-variant disorders (NBK583118; page retrievable only as a listing).
- *Modifier genes:* GUCY2C itself was proposed by Romi et al. as a **candidate modifier of the meconium-ileus phenotype in cystic fibrosis** ("Thus, GUCY2C is a likely candidate modifier of the meconium ileus phenotype in CF," per OMIM-derived summary). No specific modifier locus for the recessive disease has been demonstrated.

**Environmental risk factors.** None established. The condition is fully genetically determined; there is no known toxin, infectious, dietary, or lifestyle contribution to disease causation. (No data.)

**Protective factors.**
- *Genetic/heterozygote advantage (hypothesis):* GC-C loss of function confers resistance to *E. coli* heat-stable-enterotoxin (STa)–induced secretory diarrhea. Romi et al. noted mutant mice are "resistant to E. coli STa enterotoxin-induced diarrhea" and proposed a selective advantage against diarrheal fluid loss in a desert environment (abstract via Europe PMC; and lay summary, MedicalXpress 2012: *"mice with a GUCY2C mutation do not [die of E. coli diarrhea]... the mutation might have evolved in the Bedouin to make them more immune to diarrheal diseases"*). This is a protective effect against enterotoxigenic diarrhea in carriers, not against the meconium-ileus disease itself.
- No environmental protective factors are described.

**Gene–environment interactions.** The only described interaction is GC-C status × enterotoxigenic *E. coli* (STa) exposure: loss of GC-C blunts the secretory diarrheal response (mouse data; Romi 2012). No GxE data bear on the meconium-ileus phenotype per se.

CHEBI: CHEBI:16356 (3',5'-cyclic GMP); CHEBI:15996 (GTP).

---

## 3. Phenotypes

The clinical spectrum is narrow and dominated by neonatal intestinal obstruction. Frequencies below are small-denominator estimates; the JAX/HPO annotation of OMIM:614665 (via ontology.jax.org) is based on the Romi 2012 kindred (n≈15 homozygotes).

| Phenotype | HPO term | Type | Onset | Frequency | Notes / source |
|---|---|---|---|---|---|
| Meconium ileus | HP:0004401 (Meconium ileus) | Clinical sign / obstruction | Congenital/neonatal | "Frequent" (30–79%); 11/15 in JAX annotation; postnatal penetrance 73% in c.1160A>G homozygotes | Core feature (PMID 22521417) |
| Microcolon | HP:0004388 (Microcolon) | Radiologic/physical | Neonatal | Reported, no frequency | Distal unused colon (JAX, OMIM:614665) |
| Chronic diarrhea (infancy) | HP:0002028 (Chronic diarrhea) | Symptom | Infancy | "Occasional" (5–29%); 2/15 in JAX annotation | Two affected sibs in historical Tal 1985 kindred developed infantile chronic diarrhea, one died at 4 mo of sepsis/malnutrition (PMID 22521417 summary) |
| Congenital onset | HP:0003577 (Congenital onset) | Course descriptor | Birth | 11/11 (JAX) | PMID 22521417 |
| Abnormal sweat electrolytes — ABSENT | HP:0040128 (Abnormal sweat electrolytes) | Lab | — | 0/15 (normal in all) | Distinguishes from CF (PMID 22521417) |
| Fetal echogenic bowel | HP:0010943 (Echogenic fetal bowel) | Prenatal imaging | 2nd trimester | Earliest manifestation in Lebanese family (18–19 wk) | PMID 25370039 |
| Dilated fetal bowel / prenatal obstruction | (HP:4000140 Fetal bowel dilatation) | Prenatal imaging | Prenatal | Reported | Romi 2012: one homozygote had "unequivocal intrauterine sonographic evidence of meconium ileus" yet passed stools unassisted postnatally |
| Abdominal distention, bilious vomiting, delayed meconium passage | HP:0003270 (Abdominal distention); (bilious emesis HP:0034754) | Signs | Neonatal | Typical of obstruction | General meconium-ileus presentation (Connecticut Children's) |
| Constipation / distal obstruction (later) | HP:0002019 (Constipation) | Symptom | Childhood | Rare late complication | Varkki case 3: emergency obstruction at age 5, later maintained on daily laxatives (PMID 33883099) |

**Severity / progression.** Highly variable, from lethal neonatal obstruction with complications to mild self-resolving disease (one homozygote passed stools unassisted despite prenatal signs — Romi 2012). Expressivity is variable even within a family (Smith/Nikkel 2015 describe "decreased penetrance" and "variable expressivity in compound heterozygotes"). After neonatal resolution the course is generally stable; late distal intestinal obstruction can occur (Varkki case 3).

**Quality-of-life impact.** No disease-specific QoL instrument data (EQ-5D/SF-36/PROMIS) exist. Impact is driven by the neonatal surgical course (ostomy, possible short-bowel/parenteral nutrition) and, in survivors, generally good long-term function (Varkki case 3 maintained BMI ~50th centile on laxatives). (No formal QoL data available.)

Ontology terms: HP:0004401 (Meconium ileus); HP:0004388 (Microcolon); HP:0002028 (Chronic diarrhea); HP:0003577 (Congenital onset); HP:0040128 (Abnormal sweat electrolytes); HP:0010943 (Echogenic fetal bowel); HP:0003270 (Abdominal distention); HP:0002019 (Constipation); HP:0000007 (Autosomal recessive inheritance).

---

## 4. Genetic / Molecular Information

**Causal gene.** GUCY2C (HGNC:4688; previous symbol GUC2C; aliases STAR, HSER, GC-C, GCC), 12p12.3; NCBI Gene 2984; Ensembl ENSG00000070019; MANE Select ENST00000261170.5 / NM_004963.4; OMIM gene 601330; protein UniProt P25092 (GUC2C_HUMAN, 1073 aa) (HGNC and UniProt REST).

**Protein/domain architecture** (UniProt P25092): signal peptide 1–23; extracellular ligand-binding domain 24–430; single transmembrane helix 431–454; cytoplasmic region 455–1073 containing a catalytically inactive protein-kinase-homology (pseudokinase) domain 489–749 and a guanylate-cyclase catalytic domain 824–954. It is a homotrimer; the catalytic domain is active only as an oligomer. N-glycosylated at multiple Asn residues; the 145-kDa mature form is plasma-membrane/glycosylated, a 130-kDa high-mannose form is ER-resident. EC 4.6.1.2.

**Pathogenic / reported variants in recessive meconium ileus.** (Nomenclature per transcript NM_004963 / ENST00000261170; genomic coordinates GRCh38 and gnomAD frequencies from Ensembl VEP.)

| Variant (cDNA) | Protein | Type | Domain | GRCh38 (chr12) | rsID | ClinVar / predictions | gnomAD | Family |
|---|---|---|---|---|---|---|---|---|
| c.1160A>G | p.Asp387Gly | missense | extracellular ligand-binding | 14672883 | rs587776905 | ClinVar **pathogenic** (RCV000024308); SIFT tolerated(0.12)/PolyPhen benign but experimentally damaging | exomes ~1.4×10⁻⁶ | Bedouin family 1 (PMID 22521417) |
| c.2270dup (2270dupA) | frameshift p.(Asn757Lysfs*) → truncation before cyclase domain | frameshift | pseudokinase/pre-catalytic | 14625896 | — | HIGH impact; absent in 240 Bedouin controls | not reported | Bedouin sporadic case (PMID 22521417) |
| c.2782T>C | p.Cys928Arg | missense | **catalytic (cyclase)** | 14619304 | rs587784573 | ClinVar **pathogenic** (RCV000148340); SIFT deleterious, PolyPhen 0.999 | exomes ~1.4×10⁻⁶ (EAS 2.5×10⁻⁵) | Lebanese family (homozygous proband; PMID 25370039) |
| c.2008G>A | p.Ala670Thr | missense | pseudokinase | 14641142 | rs587784572 | ClinVar uncertain / pathogenic (RCV000148339) | exomes 3.3×10⁻⁵ | Lebanese family (compound het w/ C928R; PMID 25370039) |
| c.2113C>T | p.Arg705Cys | missense | pseudokinase | 14639906 | rs771103086 | ClinVar VUS (RCV001958350); SIFT deleterious, PolyPhen 0.993 | exomes 8.9×10⁻⁶ | South Indian case 1 (PMID 33883099) |
| c.1997A>G | p.Tyr666Cys | missense | pseudokinase | 14641153 | rs562942379 | ClinVar likely-pathogenic/VUS (RCV001090047); SIFT deleterious, PolyPhen 0.976 | exomes 4.0×10⁻⁵ | South Indian cases 2 & 3 (PMID 33883099) |
| c.2575A>G + c.2864_2865delCCinsTA | p.Ile859Val + p.Ser955Leu | missense + indel | cyclase region | — | — | both VUS (review table) | low | Woods 2019 compound het (PMID 31079856; variants per secondary review) |

**Variant classification (ACMG/AMP context).** The two "classic" alleles (D387G, C928R) are ClinVar pathogenic; several newer missense alleles remain VUS/likely-pathogenic, reflecting the small number of families and limited functional testing. Variant **type/class:** predominantly missense, plus one frameshift/truncating allele. **Origin:** germline, biallelic (homozygous or compound heterozygous). **Functional consequence:** loss of function — reduced or abolished ligand-stimulated cGMP production. For D387G, OMIM-derived summary states guanylate-cyclase activation was "60% lower with the D387G mutant than with wildtype" (HEK293 assay); secondary reviews variously cite ~40–50% reduction in ligand-induced cGMP — figures differ between sources, so treat the exact percentage as approximate (~40–60% reduction). The frameshift truncates the protein before the catalytic domain, rendering it unresponsive to ligand.

**Allele frequency / carrier data.** All reported disease alleles are rare in gnomAD (≤~4×10⁻⁵). In the Bedouin study, 3/240 unrelated Bedouin controls were heterozygous for the c.1160A>G allele and none homozygous (local founder enrichment).

**Somatic vs germline.** Germline only for this disease. (GUCY2C somatic variants occur in cancers but are unrelated to meconium ileus.)

**Modifier genes.** None validated for the recessive disease. GC-C acts upstream of CFTR, so CFTR genotype and ion-transport modifiers plausibly influence severity, but no modifier has been demonstrated for GUCY2C meconium ileus specifically. (General meconium-ileus CF-modifier loci such as SLC26A9/SLC6A14 pertain to CF, not this gene — not confirmed relevant here.)

**Epigenetic information.** No disease-specific methylation/histone data. (No data.)

**Chromosomal abnormalities.** None; this is a single-gene point-mutation/small-indel disorder, not a structural/aneuploidy syndrome. (Not applicable.)

Ontology: HGNC:4688 (GUCY2C); HGNC:1884 (CFTR).

---

## 5. Environmental Information

- **Environmental factors / toxins / radiation / occupational exposure:** None implicated. (Not applicable.)
- **Lifestyle factors:** None. Disease manifests at birth. (Not applicable.)
- **Infectious agents:** None cause the disease. The relevant microbial link is inverse/protective: GC-C is the receptor for *E. coli* heat-stable enterotoxin (STa); loss of GC-C blunts enterotoxin-driven secretory diarrhea (UniProt P25092; Romi 2012). NCBITaxon for the relevant pathogen context: *Escherichia coli* (not independently looked up here). (No infectious cause of meconium ileus.)

---

## 6. Mechanism / Pathophysiology

**Causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic loss-of-function GUCY2C variants** (missense disrupting ligand binding/catalysis, or a truncating frameshift) **lead to** reduced or absent functional GC-C receptor at the apical membrane of intestinal epithelial cells (loss of catalytic cyclase activity; ~40–60% reduction for D387G, near-complete for the frameshift). *(demonstrated by in vitro cGMP assays, Romi 2012.)*
2. Loss of GC-C catalytic activity **results in** failure to synthesize intracellular cGMP from GTP in response to the endogenous ligands guanylin (GUCA2A) and uroguanylin (GUCA2B) and to bacterial STa. *(demonstrated biochemically; ligands per UniProt P25092.)*
3. Low cGMP **leads to** reduced activation of cGMP-dependent protein kinase II (PKGII / PRKG2). *(inferred from canonical pathway; PKGII is the effector in intestine.)*
4. Reduced PKGII activity **results in** (a) decreased phosphorylation/activation of **CFTR**, lowering apical Cl⁻ and HCO₃⁻ secretion, and (b) decreased inhibition of **NHE3 (SLC9A3)**, so Na⁺ (and water) absorption is not restrained. *(mechanism from GC-C signaling reviews; "cGMP-activated PKGII phosphorylates both CFTR and NHE3... phosphorylation of NHE3 inhibits sodium uptake.")*
5. The net effect **leads to** reduced luminal fluid/anion secretion and relatively increased absorption in the fetal/neonatal small intestine → **desiccated, inspissated meconium**. *(inferred from fluid-balance model; "perinatal meconium ileus secondary to impaired GUCY2C-mediated fluid secretion.")*
6. Inspissated meconium **results in** obstruction of the distal ileum with proximal dilatation and distal **microcolon** → neonatal intestinal obstruction (meconium ileus), with a branch to **complicated disease** (volvulus, atresia, perforation, meconium peritonitis) when obstruction is severe. *(clinical, PMID 22521417; general meconium-ileus pathology.)*

**Branch / contrast — opposite-direction disease:** *Activating* (gain-of-function) GUCY2C variants **raise** cGMP, hyperactivate CFTR/inhibit NHE3, and cause secretory diarrhea (DIAR6; Fiskerstrand 2012 PMID 22436048, c.2519G>T p.Ser840Ile; Müller 2016 PMID 25994218), confirming the mechanism's directionality.

**Molecular pathways:** receptor guanylyl-cyclase / cGMP signaling (GC-C → cGMP → PKGII → CFTR/NHE3). **Cellular processes:** regulation of intestinal fluid and ion (Cl⁻, HCO₃⁻, Na⁺) transport and absorption; no cell death/inflammation central to the recessive phenotype. **Protein dysfunction:** loss of catalytic cyclase function (missense in catalytic/pseudokinase or ligand-binding domains; truncation removing the cyclase domain) — loss-of-function (not aggregation or dominant-negative, though the obligate-oligomer catalytic domain raises the possibility of partial dominant-negative effects for some catalytic-domain missense alleles — hypothesis only). **Biochemical abnormality:** deficient guanylate-cyclase activity (EC 4.6.1.2). **Metabolic/immune/epigenetic:** not central to the recessive meconium-ileus phenotype (GC-C has colitis/tumor-suppressor roles shown in mice, but those pertain to other phenotypes).

**Molecular profiling (omics):** No transcriptomic/proteomic/metabolomic/lipidomic or single-cell/spatial datasets specific to GUCY2C meconium ileus. Normal GC-C expression is intestine-enriched (Human Protein Atlas "tissue enriched (intestine)"; Bgee jejunal mucosa) per UniProt. Functional-genomics screens: not applicable. (No disease-specific omics data.)

Ontology terms: GO:0004383 (guanylate cyclase activity); GO:0006182 (cGMP biosynthetic process); GO:0007168 (receptor guanylyl cyclase signaling pathway); GO:0006821 (chloride transport); GO:0015701 (bicarbonate transport); GO:0050892 (intestinal absorption); GO:0016324 (apical plasma membrane); GO:0005789 (endoplasmic reticulum membrane); CHEBI:16356 (3',5'-cyclic GMP); CHEBI:15996 (GTP); CHEBI:17996 (chloride); CL:0019033 (enterocyte); CL:0002563 (intestinal epithelial cell).

---

## 7. Anatomical Structures Affected

- **Primary organ:** small intestine, specifically the **distal/terminal ileum** (site of meconium impaction). Body system: digestive/gastrointestinal.
- **Secondary involvement:** **colon** (distal **microcolon** from disuse); in complicated disease, peritoneum (meconium peritonitis), and bowel segments affected by volvulus/atresia/perforation; secondary systemic effects (sepsis, malnutrition) in severe cases.
- **Tissue level:** intestinal **epithelium** (mucosa); the apical brush border of absorptive/secretory epithelial cells.
- **Cell populations:** intestinal epithelial cells — **enterocytes** (apical GC-C), with GC-C also in other intestinal epithelial lineages.
- **Subcellular level:** **apical plasma membrane** (mature glycosylated GC-C) and **endoplasmic reticulum membrane** (immature high-mannose form) (UniProt P25092).
- **Localization / lateralization:** luminal/intra-intestinal obstruction, not lateralized; bilateral concept not applicable.

Ontology terms: UBERON:0002116 (ileum); UBERON:0002108 (small intestine); UBERON:0001155 (colon); UBERON:0001153 (caecum); UBERON:0001277 (intestinal epithelium); UBERON:0007109 (meconium); CL:0019033 (enterocyte); CL:0002563 (intestinal epithelial cell); GO:0016324 (apical plasma membrane); GO:0005789 (endoplasmic reticulum membrane).

---

## 8. Temporal Development

- **Onset:** congenital/neonatal; earliest detectable manifestation is **second-trimester fetal echogenic bowel** (18–19 weeks, Smith/Nikkel 2015 PMID 25370039), sometimes prenatal bowel dilatation; obstruction presents at or shortly after birth (delayed meconium passage, distention, bilious vomiting). Onset pattern: acute neonatal obstruction on a congenital substrate. Age of onset per Orphanet: **neonatal**.
- **Progression / stages:** the acute neonatal obstruction is the defining event; it may be "simple" or "complicated" (volvulus, atresia, perforation, meconium peritonitis/pseudocyst — complicated forms in up to ~50% of meconium ileus overall, Connecticut Children's). After surgical/medical relief, most survivors are stable long-term.
- **Course:** essentially a neonatal event rather than a chronic progressive disease, though a minority have infantile chronic diarrhea (historical Tal kindred) or **late distal intestinal obstruction** in childhood (Varkki case 3: emergency obstruction at age 5, thereafter well on daily laxatives, PMID 33883099).
- **Remission:** treatment-induced (surgical/enema relief). Spontaneous resolution is possible in mild cases — one prenatally affected homozygote "did pass stools unassisted after birth" (Romi 2012).
- **Critical period / window for intervention:** the immediate neonatal period (prompt diagnosis and relief of obstruction to prevent perforation/necrosis).

---

## 9. Inheritance and Population

- **Inheritance pattern:** autosomal recessive (HP:0000007; GenCC Strong, AR; OMIM 614665). (Note: Genomics England PanelApp lists GUCY2C on its monogenic-IBD panel as MONOALLELIC for the *dominant* diarrhea phenotype; curator comments explicitly record "Meconium ileus 614665 is biallelic"/AR — the recessive meconium-ileus relationship is biallelic.)
- **Penetrance:** **incomplete** — postnatal meconium-ileus penetrance in c.1160A>G homozygotes was **73% (11/15)** (Romi 2012). Smith/Nikkel 2015 likewise invoke decreased penetrance.
- **Expressivity:** **variable**, even intrafamilially (Smith/Nikkel 2015), ranging from lethal complicated obstruction to spontaneous postnatal stool passage.
- **Genetic anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** not reported. (No data.)
- **Founder effects / consanguinity:** founder enrichment in Negev Bedouin tribes (Romi 2012; GeneReviews Bedouin founder-variant list NBK583118); consanguinity is a prominent feature across reported families (Bedouin, Lebanese, one South Indian).
- **Carrier frequency:** no population carrier-frequency estimate; disease alleles are very rare in gnomAD (≤~4×10⁻⁵) but locally enriched in founder populations (3/240 Bedouin controls heterozygous for c.1160A>G).

**Epidemiology.** Extremely rare. MedGen/Orphanet describe it as "an extremely rare autosomal recessive gastroenterological disorder reported in [a handful of] families." Approximately 6–9 families are published to date (2 Bedouin, 1 Lebanese, 3 South Indian, ≥1 North American; Romi 2012, Smith 2015, Varkki 2021, Woods 2019). GARD lists rough curated prevalence estimates (USA ≈1,000; world "1 to 8,000") that appear to be unsourced placeholders and should be treated with caution. No validated incidence/prevalence per 100,000 exists. For reference, *all-cause* meconium ileus occurs in ~1/25,000 neonates, of which up to ~80% have cystic fibrosis (Connecticut Children's) — the GUCY2C form is a small minority of the non-CF remainder.

**Demographics.** Reported in Bedouin (Israel), Lebanese, South Indian, and non–Middle-Eastern North American infants (Woods 2019 noted an infant "of non-Middle Eastern origin"). No established sex bias (small numbers; cases of both sexes reported). Age distribution: neonates.

Ontology: HP:0000007 (Autosomal recessive inheritance); NCBITaxon:9606 (Homo sapiens).

---

## 10. Diagnostics

**Clinical/laboratory tests.**
- **Sweat chloride test** — the pivotal differentiating test: **normal** sweat electrolytes exclude CF (normal in all Bedouin cases; Varkki case 3 sweat chloride 43 mmol/L — borderline/normal) (PMID 22521417; 33883099). (LOINC concept: sweat chloride.)
- Fecal pancreatic elastase / stool fat / trypsin — normal (no pancreatic insufficiency); Romi: "no clinical evidence of steatorrhea... trypsin activity in the stools was qualitatively normal."
- No specific circulating biomarker exists for GC-C deficiency.

**Imaging.**
- **Prenatal ultrasound:** fetal echogenic bowel (2nd trimester), dilated bowel loops, non-visualized gallbladder.
- **Neonatal abdominal radiograph:** dilated air-filled loops, "soap-bubble"/Neuhauser sign in RLQ; free air/calcification suggests perforation.
- **Contrast enema:** microcolon with meconium-pellet filling defects (both diagnostic and therapeutic).
- **Fetal MRI:** T1-bright meconium signal terminating at the obstruction. (All per Connecticut Children's / general meconium-ileus imaging.)

**Genetic testing (the definitive route).** After CF is excluded, molecular diagnosis is by sequencing GUCY2C. Reported diagnoses used **whole-exome sequencing** (Varkki 2021; Woods 2019 used *rapid neonatal WES*), which is the recommended approach. Single-gene GUCY2C sequencing or inclusion of GUCY2C on neonatal/CODE (congenital diarrhea/enteropathy) or monogenic-IBD gene panels is appropriate. Varkki et al. explicitly recommend: non-CF meconium ileus should prompt gene sequencing "paying particular attention to variations in the GUCY2C gene" (PMID 33883099). WGS, chromosomal microarray, karyotype, FISH, mtDNA, and repeat-expansion testing are **not indicated** (point-mutation single-gene disorder). ClinVar is the reference for variant interpretation (D387G, C928R pathogenic; several VUS).

**Omics-based diagnostics:** not used clinically. (No data.)

**Clinical criteria / differential diagnosis.** No formal diagnostic criteria. Diagnosis = neonatal meconium ileus + exclusion of CF + biallelic GUCY2C variants. **Differential:** cystic fibrosis (by far the commonest cause of meconium ileus; exclude by sweat test/CFTR analysis), meconium plug syndrome, small left colon syndrome, Hirschsprung disease (MONDO:0018309), jejunoileal atresia, volvulus, anorectal malformation; and, for prenatal echogenic bowel, aneuploidy (Down syndrome), CMV, IUGR. Within GUCY2C disease, distinguish the recessive loss-of-function (meconium ileus) from dominant gain-of-function (secretory diarrhea, DIAR6 / congenital secretory diarrhea MONDO:0045032).

**Screening.** No population newborn screening for GUCY2C exists (CF newborn screening may flag some infants but will be negative/normal here). After a diagnosis, **cascade carrier testing** of relatives and **prenatal/preimplantation testing** in subsequent pregnancies is the main screening application (recurrence risk 25%).

Ontology: NCIT:C101295 (Whole Exome Sequencing); NCIT:C15240 (Genetic Counseling); MONDO:0009061 (cystic fibrosis); MONDO:0018309 (Hirschsprung disease); MONDO:0045032 (congenital secretory diarrhea).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No disease-specific survival statistics. Outcomes track those of neonatal meconium ileus generally, where survival is reported at **>80%** with modern surgical/neonatal care (Connecticut Children's). Deaths have occurred in GUCY2C cases: a historical affected infant died at 4 months of sepsis/malnutrition after infantile diarrhea (Romi 2012 summary), and Varkki case 1 died of an **unexpected postoperative cardiac arrest** after ileostomy closure (PMID 33883099) — a surgical/perioperative rather than intrinsic-disease death.
- **Morbidity/function:** driven by surgical course — stoma care, risk of short-bowel syndrome if >33% bowel resected, TPN-associated cholestasis, anastomotic leak (up to ~31% in meconium-ileus anastomoses), and later distal intestinal obstruction. Long-term, many survivors do well (Varkki case 3: free of GI problems on daily laxatives, BMI ~50th centile; case 2 thrived once enzymes stopped).
- **Quality of life:** no validated measures (see §3). (No data.)
- **Complications:** volvulus, intestinal atresia, perforation, meconium peritonitis/pseudocyst (complicated meconium ileus); postoperative obstruction; infantile chronic diarrhea in a minority.
- **Recovery potential:** good for uncomplicated, promptly treated cases; some mild cases resolve spontaneously postnatally.
- **Prognostic factors:** simple vs complicated obstruction at presentation; extent of bowel resection; presence of perforation/peritonitis; perioperative complications. No molecular prognostic biomarker established. The authors advise **long-term follow-up** because of late complications (Varkki 2021).

---

## 12. Treatment

Management is that of neonatal meconium ileus; there is **no gene- or GC-C–specific therapy** in clinical use, though the signaling biology suggests rational targets.

**Non-operative (simple meconium ileus).**
- **Hyperosmolar/contrast enema** — diluted Gastrografin (diatrizoate/amidotrizoate, ~25–50%, ~10 mL/kg) under fluoroscopy, or iso-osmolar agents (e.g., iohexol) with lower dehydration/colitis risk; repeatable while contrast progresses. Non-operative evacuation success ~36–83% in simple disease (Connecticut Children's). Requires concurrent IV hydration.
- **N-acetylcysteine** irrigation as a mucolytic adjunct (standard meconium-ileus adjunct). (CHEBI:28939 N-acetyl-L-cysteine.)
- Supportive: bowel decompression, fluid/electrolyte management, nutrition (enteral advancement; parenteral nutrition if needed).

**Surgical (complicated disease, or failed enema).**
- Enterotomy with decompression/irrigation; enterostomy (ileostomy) with later closure; bowel resection with primary anastomosis or stoma; laparotomy for volvulus/atresia/perforation/peritonitis. Ostomy is often preferred over primary anastomosis given leak risk. (These were the interventions used across GUCY2C cases — ileostomy in Varkki cases 1–3; surgical bowel cleansing in the Lebanese proband.)

**Disease-biology–rational / experimental directions (not established therapy for this disease).**
- Because the defect is *loss* of GC-C/cGMP signaling upstream of CFTR, **GC-C agonists** (linaclotide — CHEBI:68551, NCIT:C81001; plecanatide) that raise intestinal cGMP and promote fluid secretion are mechanistically plausible to soften/mobilize inspissated intestinal contents, and have been shown to improve GI transit/fluidity in CF mouse models (McHugh 2018 PMID 30118317: "Linaclotide treatment improved intestinal transit in mice carrying either F508del or null Cftr mutations"). However, their action *requires functional GC-C*, so they would be expected to work only for hypomorphic (partial) alleles, not null genotypes — this is a hypothesis, untested in GUCY2C meconium ileus. No clinical trials target this disease; a ClinicalTrials.gov scan for "meconium ileus" returned studies on bowel preparation and saline enema in meconium obstruction of prematurity (e.g., NCT06048614), none mentioning GUCY2C.
- Zinc and other modulators of GC-C signaling are under preclinical study for related GC-C disorders (Bose 2026 PMID 42339686) — not applicable clinically here.

**Pharmacogenomics / targeted / cell / gene / RNA / immunotherapy:** none applicable or reported for this disease. (No data.)

Ontology: NCIT:C81001 (Linaclotide); NCIT:C15257 (Ileostomy); NCIT:C15266 (Laparotomy); NCIT:C51652 (Intestine Resection); NCIT:C15240 (Genetic Counseling); CHEBI:68551 (linaclotide); CHEBI:28939 (N-acetyl-L-cysteine); CHEBI:53691 (amidotrizoic acid).

---

## 13. Prevention

- **Primary prevention:** none possible for an affected fetus (congenital monogenic). At the family level: **genetic counseling** and reproductive options (carrier testing of partners in consanguineous/founder populations, prenatal diagnosis, preimplantation genetic testing) to avoid recurrence (25% risk per pregnancy).
- **Secondary prevention / early detection:** prenatal ultrasound surveillance (echogenic/dilated bowel) in at-risk pregnancies, and prompt neonatal recognition/treatment of obstruction to prevent perforation and bowel loss. Cascade/carrier testing of relatives once a familial variant is known.
- **Tertiary prevention:** meticulous surgical/neonatal care to limit short-bowel syndrome and TPN complications; long-term follow-up for late distal obstruction (laxatives/diet; Varkki 2021).
- **Immunization / infectious control / public-health / environmental measures:** not applicable (non-infectious, non-environmental).
- **Counseling:** genetic counseling is central, especially in consanguineous families and Bedouin founder communities (NBK583118); emphasize that prenatal ultrasound severity does not reliably predict postnatal severity (one prenatally affected homozygote passed stools unassisted — Romi 2012).

Ontology: NCIT:C15240 (Genetic Counseling); NCIT:C101295 (Whole Exome Sequencing).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** Human GUCY2C (NCBITaxon:9606; NCBI Gene 2984) has a mouse ortholog **Gucy2c** (NCBITaxon:10090; MGI:106903; NCBI Gene 14917; UniProt Q3UWA6/Q61150) and rat ortholog (RGD:2771) (Alliance/MGI). Ligand genes: GUCA2A (HGNC:4682), GUCA2B (HGNC:4683); effector PRKG2 (HGNC:9416); NHE3/SLC9A3 (HGNC:11073).
- **Naturally occurring disease in other species / breeds (OMIA, VBO):** no naturally occurring GUCY2C meconium-ileus analog reported in companion animals or livestock. (No data.)
- **Comparative biology / evolutionary conservation:** GC-C signaling (GC-C → cGMP → PKGII → CFTR/NHE3) is conserved across mammals, but with important species differences: mouse GC-C and human GC-C differ in ligand-binding affinity and cyclase activity (Mishra 2024 PMID 38029963: "important differences in ligand-binding affinity and GC activity between mouse GC-C and human GC-C"), which has "implications for preclinical models." Notably, **Gucy2c-knockout mice do NOT develop meconium ileus/obstruction** — they are viable with "no apparent changes in intestinal fluidity," unlike CFTR-null mice which die of obstruction. This species discordance (possibly explained by redundant cAMP/PKA signaling, since PKGII-deficient mice are also healthy) is a key caveat for comparative modeling.
- **Transmission / zoonosis:** not applicable (genetic, non-communicable).

Ontology: NCBITaxon:9606 (Homo sapiens); NCBITaxon:10090 (Mus musculus); HGNC:4682 (GUCA2A); HGNC:4683 (GUCA2B); HGNC:9416 (PRKG2); HGNC:11073 (SLC9A3).

---

## 15. Model Organisms

- **Primary model:** **Gucy2c-knockout mouse** (MGI:106903; two independent GC-C–null lines). Also relevant: Prkg2 (PKGII)-null mice and guanylin (Guca2a)-null mice.
- **Model types available:** knockout (null) mice; transgenic/knock-in *activating* mutant mice exist for the opposite (diarrhea) phenotype (e.g., a mouse model of an activating GUCY2C mutation, Mishra 2021 PMID 34546338); intestinal **organoids/enteroids** and patient-derived intestinal spheres are used for GC-C/CFTR functional studies (Arora 2017 PMID 28978796).
- **Phenotype recapitulation — LIMITED for meconium ileus:** GC-C–null mice are viable and do **not** reproduce human meconium ileus/neonatal obstruction (no spontaneous obstruction; normal intestinal fluidity). They do recapitulate **resistance to STa/E. coli enterotoxin-induced secretory diarrhea** (the basis of the proposed heterozygote advantage) and show secondary phenotypes — increased susceptibility to colonic injury/inflammation (Steinbrecher 2011 PMID 21555532: DSS damage "significantly less severe in GC-C(-/-) mice"; Harmel-Laws 2013 PMID 24244444: GC-C deficiency worsens spontaneous colitis in IL-10 nulls), impaired barrier/pathogen defense (Mann 2013 PMID 24004613), and metabolic changes. These relate to GC-C's broader roles, not to the meconium-ileus obstruction.
- **Model limitations:** the central human disease feature (neonatal obstruction) is not captured in mice, attributed to redundant intestinal fluid-secretion pathways (cAMP/PKA compensation) and human–mouse GC-C divergence (Mishra 2024 PMID 38029963). This limits use of standard mouse knockouts for modeling the obstruction; organoid/humanized systems may be more faithful.
- **Research applications:** GC-C/cGMP signaling in intestinal fluid-ion transport, enterotoxin resistance, barrier function, inflammation, and testing of GC-C agonists (linaclotide/plecanatide) and CFTR-rescue strategies.
- **Resources/databases:** MGI/Alliance (MGI:106903), IMPC/IMSR for alleles; Cellosaurus for cell lines; GEO for expression datasets (none disease-specific for GUCY2C meconium ileus).

Ontology: NCBITaxon:10090 (Mus musculus).

---

## Key References (verified in this session)

1. **Romi H, et al.** Meconium ileus caused by mutations in GUCY2C, encoding the CFTR-activating guanylate cyclase 2C. *Am J Hum Genet.* 2012;90(5):893–899. **PMID 22521417**; DOI 10.1016/j.ajhg.2012.03.022. *(Founding study; two Bedouin kindreds; c.1160A>G p.Asp387Gly, 73% penetrance; c.2270dupA.)*
2. **Smith A / Nikkel SM, et al.** Meconium ileus in a Lebanese family secondary to mutations in the GUCY2C gene. *Eur J Hum Genet.* 2015;23(7):990–992. **PMID 25370039**; DOI 10.1038/ejhg.2014.236. *(p.Cys928Arg homozygous; p.Ala670Thr compound het; echogenic bowel; incomplete penetrance.)*
3. **Varkki S, et al.** Meconium Ileus due to GUCY2C gene mutations in three unrelated South Indian families. *J Cyst Fibros.* 2021;20(5):e84–e86. **PMID 33883099**; DOI 10.1016/j.jcf.2021.03.023. *(p.Arg705Cys; p.Tyr666Cys; recommends WES focusing on GUCY2C.)*
4. **Woods JD, et al.** Non–Cystic Fibrosis-Related Meconium Ileus: GUCY2C-Associated Disease Discovered through Rapid Neonatal Whole-Exome Sequencing. *J Pediatr.* 2019;211:207–210. **PMID 31079856**; DOI 10.1016/j.jpeds.2019.04.022. *(Compound-het infant of non–Middle Eastern origin.)*
5. **Fiskerstrand T, et al.** Familial diarrhea syndrome caused by an activating GUCY2C mutation. *N Engl J Med.* 2012;366(17):1586–1595. **PMID 22436048**; DOI 10.1056/NEJMoa1110132. *(Contrast: dominant gain-of-function c.2519G>T p.Ser840Ile.)*
6. **Müller T, et al.** Congenital secretory diarrhoea caused by activating germline mutations in GUCY2C. *Gut.* 2016;65(8):1306–1313. **PMID 25994218**; DOI 10.1136/gutjnl-2015-309441.
7. **Bose A, Banerjee S, Visweswariah SS.** Mutational landscape of receptor guanylyl cyclase C: functional analysis and disease-related mutations. *IUBMB Life.* 2020;72(6):1145–1159. **PMID 32293781**; DOI 10.1002/iub.2283.
8. **Prasad H, Mathew JKK, Visweswariah SS.** Receptor Guanylyl Cyclase C and Cyclic GMP in Health and Disease. *Front Endocrinol.* 2022;13:911459. **PMID 35846281**; DOI 10.3389/fendo.2022.911459.
9. **Bose A, Visweswariah SS.** Gut reactions and gut instincts: regulation of intestinal homeostasis by receptor guanylyl cyclase C (GC-C). *Biochem J.* 2025;482(16):1079–…. **PMID 40801095**; DOI 10.1042/BCJ20253055.
10. **Mishra V, et al.** The evolutionary divergence of receptor guanylyl cyclase C has implications for preclinical models. *J Biol Chem.* 2024;300(1):105505. **PMID 38029963**; DOI 10.1016/j.jbc.2023.105505.
11. **Steinbrecher KA, et al.** Murine guanylate cyclase C regulates colonic injury and inflammation. *J Immunol.* 2011;186(12):7205–7214. **PMID 21555532**.
12. **Harmel-Laws E, et al.** Guanylate cyclase C deficiency causes severe inflammation in a murine model of spontaneous colitis. *PLoS One.* 2013;8(11):e79180. **PMID 24244444**.
13. **McHugh DR, et al.** Linaclotide improves gastrointestinal transit in cystic fibrosis mice by inhibiting NHE3. *Am J Physiol Gastrointest Liver Physiol.* 2018;315(5):G868–G878. **PMID 30118317**.
14. **Arora K, et al.** Guanylate cyclase 2C agonism corrects CFTR mutants. *JCI Insight.* 2017;2(19):e93686. **PMID 28978796**.

Database sources: OMIM 614665 / 601330; Orphanet ORPHA:314376; MONDO:0013843 (EBI OLS4); NCBI MedGen C4518781; GARD 17418; KEGG H03054; GenCC SGC-111198.1; HGNC:4688; UniProt P25092; Ensembl ENSG00000070019 / ENST00000261170; ClinVar (RCV000024308, RCV000148340, RCV000148339, RCV001958350, RCV001090047); Genomics England PanelApp panel 176; MGI:106903; Connecticut Children's Fetal Care (meconium-ileus clinical management).

---

*Evidence-type summary: Human clinical/genetic evidence for this disorder rests on ~6–9 case-report families (small denominators; several variants remain VUS). Mechanistic claims about the GC-C→cGMP→PKGII→CFTR/NHE3 axis are supported by biochemical and mouse-model (in vivo/in vitro) and organoid studies, but the key disease phenotype (neonatal obstruction) is NOT recapitulated in mouse knockouts, so the human pathophysiology above is partly inferred. Several precise figures (e.g., exact % reduction in GC activity for D387G) differ between primary and secondary sources and are reported as ranges.*

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 33 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 9 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 33 |
| On topic | 15 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fonc.2018.00299` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/ejhg.2014.236` (1 mention) - Identifier did not resolve to a record
- `DOI:10.1136/gutjnl-2015-309441` (1 mention) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:33883099`: "paying particular attention to variations in the GUCY2C gene"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 11 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 44 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0013843` (12 mentions) - the report calls it "intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency", "EBI OLS4"; MONDO calls it **intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0013843` - called "intestinal obstruction in the newborn due to guanylate cyclase 2C deficiency", "EBI OLS4"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:314376` (3 mentions), reported as "Orphanet"
- `OMIM:614665` (9 mentions)
- `MGI:106903` (7 mentions), reported as "Resources/databases:** MGI/Alliance"
- `RGD:2771` (2 mentions)
- `GARD:0017418` (1 mention), reported as "GARD:** 17418"
- `GENCC:100002` (1 mention)

### Terms the ontology service could not be reached for

5 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `UBERON:0002108` (2 mentions)
- `HP:0003829` (1 mention)
- `MONDO:0009061` (2 mentions)
- `NCIT:C15240` (4 mentions)
- `MONDO:0045032` (2 mentions)

### Terms whose obsolescence could not be checked

3 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `NCIT:C15266` (2 mentions)
- `NCIT:C81001` (3 mentions)
- `NCBITaxon:9606` (3 mentions)