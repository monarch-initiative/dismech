---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T14:21:14.756451'
end_time: '2026-12-03T14:29:37.353885'
duration_seconds: 502.6
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Histoplasma Pericarditis
  mondo_id: MONDO:0000981
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Histoplasma caused pericarditis (disease); Histoplasma pericarditis (disease)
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
  - claude-fable-5-2
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 8
  num_turns: 21
  total_cost_usd: 2.4194148249999996
  session_id: f1e5af28-44dd-4d5f-9303-99f2bde860b7
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 113
  retrieval_calls: 110
  assistant_text_blocks: 6
citation_count: 14
reference_validation:
  total_references: 39
  verified: 39
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 2
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:17806045
  - DOI:10.1086/521259
  relevance_assessed: 39
  on_topic: 16
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 72
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 19
  confabulation_rate: 0.0
  labels_checked: 15
  labels_matching: 9
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0000981
    reported_labels:
    - SAIL Concept Library, HTTP 200
    ontology_label: Histoplasma pericarditis
  - term_id: DOID:10234
    reported_labels:
    - DOID
    ontology_label: histoplasmosis pericarditis
  - term_id: GO:0001806
    reported_labels:
    - type IV hypersensitivity
    - inferred
    ontology_label: type IV hypersensitivity
  labels_variant: 3
  unresolvable_prefixes:
  - GARD
  - ICD9
  - SCTID
  - UMLS
  - ICD10CM
  - ICD10WHO
  - Orphanet
  - EXT_ID
  service_unreachable: 3
  obsolescence_unchecked: 2
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Histoplasma Pericarditis
- **MONDO ID:** MONDO:0000981 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Histoplasma caused pericarditis (disease); Histoplasma pericarditis (disease)
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Histoplasma Pericarditis** covering all of the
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

Eight of the 18 came back. Ten timed out, and timeouts are worth one retry, so I am retrying those ten now.

All 18 PMIDs now have a result from Europe PMC. Ten timed out on the first try and succeeded on one retry.

I could not reproduce full abstracts verbatim. The source is a non-preapproved site, so quotes are capped at 125 characters, and I have kept each quote short and paraphrased the rest. Where an abstract was missing or lacked the detail asked for, I say so. Quotes are verbatim, with [sic] where the source has a typo.

**6827979** (abstract retrieved)
- Wheat LJ, Stein L, Corya BC, Wass JL, Norton JA, Grider K, Slama TG, French ML, Kohler RB. Pericarditis as a manifestation of histoplasmosis during two large urban outbreaks. Medicine (Baltimore). 1983 Mar;62(2):110-119. doi:10.1097/00005792-198303000-00004
- "During two histoplasmosis outbreaks in Indianapolis 45 patients presented with pericarditis."
- "Risk factors for this complication included young age, immunocompetence, and male sex" (paraphrase: the risk factors apply to men and women aged 20 to 39 years)
- "Intrathoracic adenopathy was present in 66% of cases."
- "Since cultures were uniformly negative, including pericardial fluid or tissue from nine patients"
- "nine patients presented with tamponade and another with constrictive pericarditis."
- "Although the course was usually benign"
- "none had evidence of constriction but three had pericardial thickening by echocardiography." (20 patients re-examined at 1 year)
- Treatment: "Prompt response to antiinflammatory medications" is the only treatment statement.

**1244738** (abstract retrieved)
- Picardi JL, Kauffman CA, Schwarz J, Holmes JC, Phair JP, Fowler NO. Pericarditis caused by Histoplasma capsulatum. Am J Cardiol. 1976 Jan;37(1):82-88. doi:10.1016/0002-9149(76)90504-x
- "Sixteen patients with pericarditis caused by Histoplasma capsulatum were studied."
- "All patients experienced a flu-like prodromal illness lasting from 2 weeks to 4 months."
- "pleural effusion, uncommon in primary pulmonary histoplasmosis, was found in seven patients."
- "Pericardial fluid, pleural fluid and bone marrow cultures yielded no growth."
- "in six patients symptomatic pericarditis recurred." "Ultimately all recovered."
- Treatment: "only one required treatment with ampholericin B [sic]."
- "Only one patient had pericardial calcification, and none had constrictive pericarditis." (10 restudied 6 months to 12 years later)
- "appears to carry a good prognosis."

**38847350** (no abstract)
- Bredehoeft CT, Ouellette CP. Acute Histoplasmosis With Pericarditis in Children: A Single-Center Experience. J Pediatric Infect Dis Soc. 2024 Aug;13(8):440-442. doi:10.1093/jpids/piae060
- Europe PMC lists it as a letter with no abstract text.

**7224378** (abstract retrieved)
- Wheat LJ, Slama TG, Eitzen HE, Kohler RB, French ML, Biesecker JL. A large urban outbreak of histoplasmosis: clinical features. Ann Intern Med. 1981 Mar;94(3):331-337. doi:10.7326/0003-4819-94-3-331
- "In the 435 cases evaluated, 52% of the patients were between 15 and 34 years old"
- "Fifteen patients died, and 46 progressive disseminated infection."
- "Twenty-four patients had pericarditis, and 26 had rheumatologic syndromes."

**9352737** (abstract retrieved)
- Wheat J. Histoplasmosis. Experience during outbreaks in Indianapolis and review of the literature. Medicine (Baltimore). 1997 Sep;76(5):339-354. doi:10.1097/00005792-199709000-00002
- Pericarditis is named as a common finding: "Pericarditis, rheumatologic manifestations, esophageal compression, and sarcoidlike manifestations"
- "itraconazole to be an excellent alternative to amphotericin B in persons with mild or moderately severe infection." The abstract gives no numbers.

**17806045** (abstract retrieved)
- Wheat LJ, Freifeld AG, Kleiman MB, Baddley JW, McKinsey DS, Loyd JE, Kauffman CA; Infectious Diseases Society of America. Clinical practice guidelines for the management of patients with histoplasmosis: 2007 update by the IDSA. Clin Infect Dis. 2007 Oct;45(7):807-825. doi:10.1086/521259
- "Evidence-based guidelines for the management of patients with histoplasmosis were prepared by an Expert Panel"
- The abstract contains no pericarditis-specific recommendations, numbers, prednisone dose or drainage advice. Those are in the full guideline, which I did not get.

**37996150**
- Jawahar AP, Thattaliyath B, Badheka A, Chegondi M. Histoplasma associated pericarditis with pericardial tamponade in a child. BMJ Case Rep. 2023 Nov 23;16(11):e256265. doi:10.1136/bcr-2023-256265
- "Histoplasma-mediated pericarditis is rare"
- "host-mediated inflammatory or immune response to adjacent mediastinal adenitis"
- "It is usually self-limited and rarely progresses to a disseminated infection in an immunocompetent individual."
- "presented with an isolated pericardial effusion with tamponade needing emergent pericardiocentesis"

**38188317**
- Qureshi NQ, Foley J, Mufarrih SH, Kazimuddin M. Pericardial effusion in an immunocompetent host: a unique presentation of histoplasmosis. J Cardiol Cases. 2024 Jan;29(1):35-38. doi:10.1016/j.jccase.2023.10.002
- "presenting solely with acute pericarditis with pericardial effusion and early cardiac tamponade physiology"
- "The patient improved with itraconazole therapy."
- Learning point: "antifungal therapy can be curative" (in addition to pericardiocentesis).

**29082045**
- Soriano PK, Iqbal M, Kandaswamy S, Akram S, Kulkarni A, Hudali T. H. capsulatum: A Not-So-Benign Cause of Pericarditis. Case Rep Cardiol. 2017;2017:3626917. doi:10.1155/2017/3626917. PMC5610866.
- "Serologic testing confirms active H. capsulatum infection, and he responded well to Itraconazole treatment."
- "histoplasmosis be considered as an etiology, especially in endemic regions." (paraphrase: patients who fail NSAIDs and steroids should be evaluated for histoplasmosis)

**40514797**
- Ramcharan P, Katwaroo A, Maharaj M, Seecheran V, Seecheran R, Peram L, Giddings S, Seecheran N. Disseminated Histoplasmosis-Associated Cardiac Tamponade in a Patient With Acquired Immunodeficiency Syndrome. J Investig Med High Impact Case Rep. 2025;13:23247096251342922. doi:10.1177/23247096251342922
- "The patient underwent emergent pericardiocentesis with immediate normalization of his hemodynamic status"
- Patient is a 57-year-old man with concealed HIV/AIDS, per the abstract.

**39455074**
- Sehgal A, Beydoun N, Davidson L, Sweis R. Oesophagopericardial fistula from mediastinal histoplasmosis presenting as purulent pericarditis with cardiac tamponade. BMJ Case Rep. 2024 Oct 24;17(10):e260427. doi:10.1136/bcr-2024-260427
- "Pathology from biopsy of the subcarinal mass returned with focal large necrotising granulomas consistent with histoplasmosis."
- The pericardial fluid reaccumulated despite drainage and intrapericardial fibrinolytic therapy, "necessitating a surgical pericardial window."
- Outcome: "the patient was eventually discharged home with nasogastric feeding tube and oral antibiotics and antifungals."

**5666698** (no abstract)
- Saslaw S, Norfleet RG, Dapra DJ. Acute histoplasma pericarditis. Arch Intern Med. 1968 Aug;122(2):162-166. doi:10.1001/archinte.1968.00300070066013
- Europe PMC has no abstract text for this item.

**6866597**
- Weinberg GA, Kleiman MB, Grosfeld JL, Weber TR, Wheat LJ. Unusual manifestations of histoplasmosis in childhood. Pediatrics. 1983 Jul;72(1):99-105. doi:10.1542/peds.72.1.99
- "Nine previously healthy children were seen with unique, and in several instances, unreported manifestations"
- Pericardial involvement is listed as "mediastinal mass and pericardial effusion."
- "All patients recovered fully without antifungal therapy."

**30532791**
- Abdel-Haq N, Moussa Z, Farhat MH, Chandrasekar L, Asmar BI. Infectious and Noninfectious Acute Pericarditis in Children: An 11-Year Experience. Int J Pediatr. 2018;2018:5450697. doi:10.1155/2018/5450697
- "Thirty-two children were identified (median age 10yr/11mo)."
- "Pericardiocentesis was performed in 24/32 (75%) patients."
- "The most common cause of pericarditis was infection in 11/32 (34%)"
- "Other infections were due to Histoplasma capsulatum (2)"
- "Five children had recurrent pericarditis."
- "Systemic antibiotics were used in 21/32 (66%) and prednisone was used in 11/32 (34%) patients."

**38826985**
- Yeates AC, Quimby DS. Histoplasmosis Causing Overt Inflammation Presenting as Pericarditis: A Case Report. Cureus. 2024 May 2;16(5):e59512. doi:10.7759/cureus.59512
- "mounted a robust inflammatory response to histoplasmosis resulting in pericarditis"
- Pericarditis is described as "often treated based on suspicion." The abstract has no numbers or outcome.

**1314107**
- Wheat LJ. Histoplasmosis in Indianapolis. Clin Infect Dis. 1992 Mar;14 Suppl 1:S91-99. doi:10.1093/clinids/14.supplement_1.s91
- "Inflammatory manifestations, including arthritis, erythema nodosum, and pericarditis, commonly occur with acute histoplasmosis."
- "Amphotericin B remains the gold standard for treatment and is highly effective, even in immunocompromised individuals."
- "Itraconazole shows promise as an alternative to amphotericin B for treatment of less severely ill patients."

**15380276**
- Thompson GR 3rd, LaValle CE 3rd, Everett ED. Unusual manifestations of histoplasmosis. Diagn Microbiol Infect Dis. 2004 Sep;50(1):33-41. doi:10.1016/j.diagmicrobio.2004.04.020
- "We present 6 cases of infection with Histoplasma capsulatum that have been uncommonly or not previously reported."
- The abstract names "relapsing pericarditis" as one case type, with no further detail.

**13786625** (no abstract)
- Wooley CF, Hosier DM. Constrictive pericarditis due to Histoplasma capsulatum. N Engl J Med. 1961 Jun 15;264:1230-1232. doi:10.1056/NEJM196106152642403
- Europe PMC has no abstract text for this item.

**Notes**
- The Europe PMC REST endpoints were used for all 18 PMIDs. The first-round PubMed page-level failures are unchanged.
- Items 1 and 2 from my first report are now answered for the IDSA guideline (17806045): the abstract has no numbers, and the guideline body was not retrieved.
- The Adelaide PDF from the first report is still unretrieved. It redirected to the site root, not the PDF.

I could not get the IDSA guideline text, so item A is unresolved. I got case details for B and C from the PMC pages. D worked. E was blocked.

Quotes are capped at 125 characters because the sources are not preapproved. Anything marked "secondhand" is Soriano's summary of the 2007 IDSA guideline, not the guideline text.

**A. IDSA 2007 guideline (PDF)**
- https://miravistalabs.com/wp-content/uploads/2015/01/CID-100107-IDSA-Guidelines-Histoplasmosis.pdf returned HTTP 200 as a PDF, but the content was compressed binary. The page reader could not extract text, and the file was saved locally. I cannot read that file.
- https://mycology.adelaide.edu.au/ua/media/1725/idsa-histo.pdf returned the same kind of binary PDF. Its content was also unreadable.
- Not retrieved: the numbered PERICARDITIS recommendations and evidence grades, prednisone dose and duration, itraconazole-with-steroid statement, pericardial drainage indication, pathogenesis and culture-yield background, the fibrosing mediastinitis and mediastinal granuloma sections, and itraconazole monitoring, interaction and adverse-event statements.
- Fix: the coordinator can run `pdftotext` on the saved copy and paste the PERICARDITIS section, or paste the text here.

**B. Soriano 2017, PMC5610866** (redirected from the requested URL to https://pmc.ncbi.nlm.nih.gov/articles/PMC5610866/, fetched HTTP 200)
- Case: "A 56-year-old male with obesity, hypertension, diabetes mellitus type 2, and dyslipidemia" presented with nonexertional chest pain. Upper respiratory symptoms had resolved a few weeks earlier.
- ECG: "nonspecific ST-T wave changes and no PR abnormalities."
- Echo: "A transthoracic echocardiogram demonstrated a mildly thickened pericardium with no pericardial effusion."
- Labs: ESR 25 (0–20 mm/hr); Histoplasma yeast Ab <1:8; mycelial Ab <1:8; Histoplasma IF "Positive (M band)"; blood cultures negative; HIV and QuantiFERON negative; ACE 12.
- Treatment: "started on a course of Ibuprofen and Prednisone for suspected viral pericarditis." Pericardial pain persisted. He then had urgent CABG for three-vessel coronary disease.
- Pathology: "necrotizing granulomatous inflammation that stained positive for fungal elements." Intraoperative Gram stain and cultures for bacteria and acid-fast bacilli were negative.
- Antifungal: "Treatment with Itraconazole was initiated with instructions to complete a 6-month course."
- Outcome: the lung nodule biopsy was benign with necrotizing granuloma. The authors say "he remains asymptomatic to this day."
- Discussion:
  - "approximately 35 reported cases of pericarditis caused by H. capsulatum"
  - Pathogenesis: "hypersensitivity to antigens from the yeast-phase cells of H. capsulatum within the mediastinal lymph nodes"
  - "represents an inflammatory condition rather than infection of the pericardium"
  - "organisms are not recovered from pericardial fluid and cannot typically be isolated and cultured from biopsy specimens"
  - Secondhand from the 2007 IDSA guideline: "NSAIDs are the mainstay of therapy for mild disease"; "prednisone may be used" in hemodynamic compromise or failure on NSAIDs; "Pericardiocentesis is also indicated in those with evidence of hemodynamic compromise"; "the use of Itraconazole is advocated in moderate-to-severe disease."
  - "it is unclear whether antifungal therapy alters the course of histoplasmosis pericarditis"
  - No colchicine use is described. The case cites Picardi 1976 for "a good prognosis."

**C. Yeates 2024, PMC11143918** (redirected to https://pmc.ncbi.nlm.nih.gov/articles/PMC11143918/, fetched HTTP 200)
- Case: a 22-year-old man with no chronic conditions. Upper abdominal and chest discomfort with breathing began, then back discomfort, fevers of 38–39°C, and fatigue. He had been exposed while cleaning a coop with chickens and turkeys about three weeks earlier.
- Presentation: HR 132, BP 132/60, T 39.3°C. CRP 305 mg/L; ESR 104 mm/hour; WBC 13.5K; Hb 11.4 g/dL, down from 14.4.
- ECG: sinus tachycardia and a nonspecific T-wave abnormality.
- Echo: normal ejection fraction; "a small circumferential pericardial effusion with no evidence of tamponade." CT showed hepatomegaly, mild splenomegaly, and a 4–5 mm pulmonary nodule.
- Tests: Histoplasma immunodiffusion showed an M band only. Complement fixation was 1:128 for yeast phase (normal <1:8) and <1:8 for mycelial phase. Urinary Histoplasma antigen was negative. Cryptococcal antigen was negative. HIV was negative.
- Treatment: ceftriaxone, then scheduled indomethacin and colchicine for pericarditis. Colchicine was stopped because of loose stools. One dose of liposomal amphotericin B at 10 mg/kg, then itraconazole.
- Outcome: repeat echo one week after discharge showed "resolution of the pericardial effusion." He was asymptomatic seven weeks after discharge, and itraconazole was then stopped.
- Discussion:
  - "pericarditis may occur in over 6% of acute symptomatic histoplasmosis cases" (citing Wheat 1983, Indianapolis)
  - "the yield of an organism via biopsy or fluid studies is likely to be low"
  - "some degree of hypersensitivity within the local mediastinal lymph nodes"
  - "pericarditis is often benign without an etiology found in most cases"
  - Corticosteroids "may increase the risk of disseminated histoplasmosis," so consider histoplasmosis before steroids.

**D. MONDO:0000981 (SAIL Concept Library, HTTP 200)**
- Label: "Histoplasma pericarditis"
- Definition: "An pericarditis (disease) caused by infection with Histoplasma." (as printed)
- Synonyms: "Histoplasma caused pericarditis (disease)"; "Histoplasma pericarditis (disease)"; "acute Histoplasma pericarditis"
- Category: MONDO:0004995 cardiovascular disorder. Leaf node.
- Parents:
  - pericarditis, MONDO:0005904
  - histoplasmosis, MONDO:0018312
- Xrefs on this node: DOID:10234; GARD:0022858; ICD9:115.93; MEDGEN:509241; SCTID:187059008; UMLS:C0153279. No ICD-10 or MeSH xref on this node.
- Parent xrefs, for reference:
  - Histoplasmosis: DOID:1731; ICD10CM:B39; ICD10WHO:B39; ICD9:115.9; MESH:D006660; UMLS:C0019655; SCTID:12962009; Orphanet:390; GARD:0018692
  - Pericarditis: DOID:1787; MESH:D010493; UMLS:C0031046; SCTID:3238004; HP:0001701; Orphanet:58208; NCIT:C34915

**E. MalaCards histoplasmosis_pericarditis**
- https://www.malacards.org/card/histoplasmosis_pericarditis returned HTTP 403 Forbidden. Sending the same URL again would fail the same way. No identifiers were obtained.
- The MONDO xrefs in D give ICD-10, MeSH, UMLS, DOID and SNOMED values for the related terms, if the coordinator needs them without MalaCards.

Status: I got the IDSA 2007 pericarditis recommendations from the guideline PDF. Now I'm reading its narrative pericarditis section, then I'll run a few pathogenesis and epidemiology searches.

I finished all three parts. Europe PMC and OLS4 both answered. The only gap is the NCIT liposomal amphotericin B term, which has no exact-label match.

**1. Europe PMC core records**

- **PMID 17223625**: Kauffman CA. Histoplasmosis: a clinical and laboratory update. Clin Microbiol Rev. 2007 Jan;20(1):115-132. doi:10.1128/cmr.00027-06
  - "Dissemination of H. capsulatum within macrophages is common"
  - "Pulmonary infection is the primary manifestation of histoplasmosis"
  - "Itraconazole is the azole of choice following initial amphotericin B treatment"
  - No pericarditis content in the abstract.
- **PMID 26132276**: Huang JH, Lin CY, Wu SY, Chen WY, Chu CL, Brown GD, Chuu CP, Wu-Hsieh BA. CR3 and Dectin-1 Collaborate in Macrophage Cytokine Response through Association on Lipid Rafts and Activation of Syk-JNK-AP-1 Pathway. PLoS Pathog. 2015 Jul;11(7):e1004985. doi:10.1371/journal.ppat.1004985
  - "CR3 and Dectin-1 act collaboratively to trigger macrophage TNF and IL-6 response"
  - "in vivo studies showed that CR3 and Dectin-1 cooperatively participate in host defense against disseminated histoplasmosis"
  - Relevant to macrophage and defense-response ontology terms. No pericarditis content.

**Europe PMC search: histoplasm* AND pericard* AND (dog OR cat OR canine OR feline OR animal)**

hitCount is 738. The first 25 are listed below. None of the titles shown names histoplasmosis or pericarditis as the subject, so the animal query mostly matched general veterinary material. Most of these are unrelated (meningitis-arteritis in a dog, feline Exophiala, Talaromyces in dogs, Pneumocystis in cats, FIP in cats, and so on). Two are possibly relevant and unverified from the title alone:
- 40679158: Granger KL et al. Fibrosing Mediastinitis in a 5-Year-Old Labrador Retriever. Vet Med Sci. 2025.
- 40104544: Drake LK. Case report: Clinical fungal endocarditis as a component of presumptive systemic aspergillosis infection in a dog. Front Vet Sci. 2025 (aspergillosis, so likely not histoplasmosis).

The other titles are conference abstracts, reviews, chapters, or unrelated case reports. Two chapters on pericardial effusion in dogs and cats (PMC7152461, Cowell and Tyler's) do not mention histoplasmosis in the title.

**Felids review: PMID 33480550** (Cerreta AJ, LoBato DN, Ramsay EC, Cushing AC. Histoplasmosis in nondomestic felids: a review of six cases. J Zoo Wildl Med. 2020 Nov;51(3):720-724. doi:10.1638/2019-0211)

The animals are one leopard and five tigers, not domestic cats.
- Pericardial involvement: "Postmortem findings included granulomatous pneumonia (6/6), fibrinous pleural effusion (3/ 6), pericardial effusion (2/6)"
- Antemortem presentation was nonspecific: "lethargy (6/6), mobility deficits (4/6), and hyporexia (3/6)"
- Dissemination: "Disseminated histoplasmosis was found in five cases, with organisms present in the lung (5/5)"
- Conclusion: "histoplasmosis should be considered a differential diagnosis in any felid presenting with nonspecific clinical signs"

**2. Ontology IDs (OLS4 exact-label search)**

Every term below matched its exact label unless marked otherwise.

HP:
- pericarditis: HP:0001701
- pericardial effusion: HP:0001698
- cardiac tamponade: HP:0033415
- constrictive pericarditis: HP:0002563
- chest pain: HP:0100749
- fever: HP:0001945
- pleural effusion: HP:0002202
- dyspnea: HP:0002094
- pericardial friction rub: HP:0034788 (exists; synonym "Cardiac rub")
- mediastinal lymphadenopathy: HP:0100721
- hilar lymphadenopathy: HP:0034388, labelled "Hilar lymph node enlargement" (synonym "Hilar lymphadenopathy"; the exact label is different)
- erythema nodosum: HP:0012219
- arthralgia: HP:0002829
- elevated erythrocyte sedimentation rate: HP:0003565, labelled "Elevated erythrocyte sedimentation rate"
- elevated C-reactive protein: no exact match
- pericardial calcification: no exact match
- tachycardia: HP:0001649
- pericardial thickening: no exact match

UBERON:
- pericardium: UBERON:0002407 (defined as "the combination of pericardial sac ... plus fibrous pericardium"; the pericardial sac itself is UBERON:0002406)
- serous pericardium: UBERON:0002357
- fibrous pericardium: UBERON:0002359
- pericardial cavity: UBERON:0001074
- mediastinal lymph node: UBERON:0002524
- lung: UBERON:0002048

CL:
- macrophage: CL:0000235
- alveolar macrophage: CL:0000583
- neutrophil: CL:0000775
- T-helper 1 cell: CL:0000545
- dendritic cell: CL:0000451 (CL:0001056 is "dendritic cell, human")
- mesothelial cell: CL:0000077

GO:
- inflammatory response: GO:0006954
- granuloma formation: GO:0002432
- type IV hypersensitivity: GO:0001806
- defense response to fungus: GO:0050832

NCBITaxon:
- Histoplasma capsulatum: NCBITaxon:5037
- Histoplasma: NCBITaxon:5036

NCIT:
- itraconazole: NCIT:C1138
- prednisone: NCIT:C770
- pericardiocentesis: NCIT:C52010
- pericardiectomy: NCIT:C51643
- pericardial window: NCIT:C51618, labelled "Pericardial Window Procedure"
- indomethacin: NCIT:C576
- colchicine: NCIT:C385
- ibuprofen: NCIT:C561
- amphotericin B: NCIT:C238, labelled "Amphotericin B". No exact match for "liposomal amphotericin B" was found, so the liposomal form may need a different term.

**Requested URLs read**
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:17223625%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26132276%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=histoplasm*%20AND%20pericard*%20AND%20(dog%20OR%20cat%20OR%20canine%20OR%20feline%20OR%20animal)&resultType=lite&format=json&pageSize=25
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33480550%20AND%20SRC:MED&resultType=core&format=json
- About 50 OLS4 search URLs of the form https://www.ebi.ac.uk/ols4/api/search?q=<term>&ontology=<hp|uberon|cl|go|ncbitaxon|ncit>&exact=true

# Histoplasma Pericarditis (MONDO:0000981): Disease Characteristics Report

**How I read the request:** MONDO:0000981 is a genus-level term ("pericarditis caused by infection with *Histoplasma*"). Nearly all the clinical literature concerns *Histoplasma capsulatum* (NCBITaxon:5037; genus NCBITaxon:5036), so this report covers pericarditis caused by *H. capsulatum*. **No human gene causes this disease.** It is an infection-triggered inflammatory disease, and no causal gene, OMIM entry or Mendelian inheritance is recorded or expected. The template's genetic sections are marked "not applicable" below.

**Where the evidence comes from.** Each quote below is labelled with its source type:
- **[abstract]**: abstract text retrieved through the Europe PMC REST API.
- **[full text]**: PMC full text, or the IDSA 2007 guideline PDF, which I read page by page.
- **[snippet]**: only a web search snippet was available.

PubMed pages could not be fetched directly because of a cookie wall. Some quotes are excerpts shortened by the retrieval tool. PMIDs with no retrievable abstract are cited by title only.

---

## 1. Disease Information

**Overview.** Histoplasma pericarditis is inflammation of the pericardium that complicates infection with the dimorphic fungus *H. capsulatum*. It usually follows acute pulmonary histoplasmosis in immunocompetent young people. In most cases it is a sterile, reactive inflammation driven by nearby inflamed mediastinal lymph nodes, not a true pericardial infection.
- IDSA 2007 guideline [full text]: "Pericarditis occurs as a complication of inflammation in adjacent mediastinal lymph nodes in patients with acute pulmonary histoplasmosis. It represents an inflammatory condition rather than infection of the pericardium. Pericardial infection is a very rare complication of disseminated disease." (Wheat et al., Clin Infect Dis 2007;45:807–25, **PMID 17806045**, doi:10.1086/521259; PDF: https://miravistalabs.com/wp-content/uploads/2015/01/CID-100107-IDSA-Guidelines-Histoplasmosis.pdf)

**Identifiers.** These come from the MONDO node as retrieved from the SAIL Concept Library (https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0000981/).

| Resource | ID |
|---|---|
| MONDO | MONDO:0000981 "Histoplasma pericarditis". Parents: pericarditis MONDO:0005904; histoplasmosis MONDO:0018312 |
| DOID | DOID:10234 |
| ICD-9-CM | 115.93 |
| UMLS | C0153279 |
| SNOMED CT | 187059008 |
| GARD | 0022858 |
| MedGen | 509241 |
| ICD-10 / MeSH | **No xref on this node.** Parent-level codes only: histoplasmosis ICD-10 B39, MeSH D006660, Orphanet:390. Pericarditis: MeSH D010493, HP:0001701, Orphanet:58208, NCIT:C34915 |
| Orphanet / OMIM | None specific to this disease |

**Synonyms:** Histoplasma caused pericarditis (disease); Histoplasma pericarditis (disease); acute Histoplasma pericarditis (MONDO). The literature also uses "histoplasmosis pericarditis" and "pericarditis caused by *Histoplasma capsulatum*".

**Data provenance.** The evidence is a mix of three kinds:
- outbreak cohorts (Indianapolis, 1978–1980s);
- small case series and individual case reports;
- an expert guideline.

No registry or EHR-derived dataset specific to this disease was found.

---

## 2. Etiology

**Cause.** The infectious agent is *H. capsulatum* (NCBITaxon:5037), acquired by inhaling conidia.
- IDSA 2007 [full text]: "Bird and bat excrement enhances the growth of the organism in soil by accelerating sporulation… Activities that disturb such sites are associated with exposure to *H. capsulatum*. Air currents carry the conidia for miles."

**Risk factors** (human, outbreak data):
- Wheat 1983 [abstract], **PMID 6827979**: "During two histoplasmosis outbreaks in Indianapolis 45 patients presented with pericarditis." The abstract names young age, immunocompetence and male sex as risk factors, and the authors place the age risk at 20–39 years.
- Picardi 1976 [abstract], **PMID 1244738**: "Fourteen were less than 30 years old, and no patient had an underlying illness or was receiving immunosuppressive therapy."

Unlike disseminated histoplasmosis, reactive pericarditis is linked to a *competent* immune response.

**Environmental exposure.** Typical exposures are soil contaminated with bird or bat droppings, caves, and poultry coops. Yeates 2024 (PMC11143918) [full text] describes a 22-year-old man exposed while cleaning a chicken and turkey coop about three weeks before onset.

**Genetic risk and protective factors:** none reported (not applicable). No GWAS, ClinVar or modifier data were found.

**Protective factors:** none studied for pericarditis specifically. In general histoplasmosis, cell-mediated immunity limits infection (IDSA 2007).

**Gene–environment interaction:** no data.

---

## 3. Phenotypes

| Phenotype | HPO | Type | Frequency / evidence |
|---|---|---|---|
| Pericarditis | HP:0001701 | sign/diagnosis | Defining feature. 24 of 435 evaluated cases (≈5.5%) in the 1978–79 Indianapolis outbreak: "Twenty-four patients had pericarditis" (Wheat 1981 [abstract], **PMID 7224378**). Yeates 2024 cites a figure of ">6% of acute symptomatic histoplasmosis" from Wheat 1983; this is secondhand and its denominator was not verified. |
| Prodromal flu-like illness | (Fever HP:0001945) | symptom | Picardi [abstract]: "All patients experienced a flu-like prodromal illness lasting from 2 weeks to 4 months." (16/16) |
| Chest pain | HP:0100749 | symptom | Usual presenting symptom in case reports (Soriano 2017; Yeates 2024) |
| Fever | HP:0001945 | sign | 38–39 °C in Yeates 2024 |
| Pericardial effusion | HP:0001698 | sign/imaging | Common; small to large |
| Cardiac tamponade | HP:0033415 | sign | Wheat 1983 [abstract]: "nine patients presented with tamponade" (9/45, ≈20%) |
| Constrictive pericarditis | HP:0002563 | sign | Rare: 1/45 at presentation (Wheat 1983). Picardi: "none had constrictive pericarditis" on follow-up of 10 patients. Title-only reports: PMIDs 13786625, 14456921 |
| Mediastinal / hilar lymphadenopathy | HP:0100721 / HP:0034388 | imaging | Wheat 1983 [abstract]: "Intrathoracic adenopathy was present in 66% of cases." Picardi: pneumonitis and/or hilar adenopathy in 12/16 |
| Pleural effusion | HP:0002202 | imaging | Picardi [abstract]: "pleural effusion, uncommon in primary pulmonary histoplasmosis, was found in seven patients" (7/16) |
| Recurrent pericarditis | (HP:0001701 + clinical course) | course | Picardi [abstract]: "in six patients symptomatic pericarditis recurred" (6/16) |
| Pericardial friction rub | HP:0034788 | sign | Expected with acute pericarditis; no frequency retrieved |
| Tachycardia | HP:0001649 | sign | Case-level (HR 132 in Yeates 2024) |
| Dyspnea | HP:0002094 | symptom | Accompanies effusion or tamponade (case reports) |
| Elevated ESR | HP:0003565 | lab | ESR 104 mm/h (Yeates 2024); 25 mm/h (Soriano 2017) |
| Elevated CRP | no exact HPO term found | lab | CRP 305 mg/L (Yeates 2024) |
| Pericardial thickening / calcification | no exact HPO term found | imaging | Wheat 1983: 3 of 20 had thickening at 1 year. Picardi: 1/10 calcified |
| Erythema nodosum, arthralgia (associated inflammatory syndromes) | HP:0012219, HP:0002829 | sign | IDSA: these occur "in 5%–10% of cases" of acute pulmonary histoplasmosis. Wheat 1981 reports 26/435 with rheumatologic syndromes |

**Onset and course.** Onset is acute or subacute, after a pulmonary illness, mostly in young adults and children. Wheat 1983 [abstract]: "The pericarditis occurred as a late complication in individual patients and during the outbreak." Severity ranges from mild to life-threatening (tamponade). The course is usually self-limited, sometimes with recurrences.

**Quality of life:** no EQ-5D, SF-36 or other QoL data were found.

---

## 4. Genetic / Molecular Information

**Not applicable.** The disease has no causal genes, pathogenic variants, modifier genes, epigenetic findings or chromosomal abnormalities. The host-pathogen molecules are covered in Section 6.

---

## 5. Environmental Information

- **Infectious agent:** *Histoplasma capsulatum* var. *capsulatum* (NCBITaxon:5037), a thermally dimorphic fungus. It grows as a mold in soil and as a yeast in tissue at 37 °C.
- **Environmental reservoir:** soil enriched with bird or bat guano, forming "microfoci" (IDSA 2007).
- **Endemic regions:** the Ohio and Mississippi River valleys in the USA, plus parts of Central and South America, Africa and Asia (IDSA 2007).
- **Lifestyle and occupational risks:** construction or demolition, cleaning coops, caving, and other activities that disturb contaminated soil. These come from IDSA 2007 and case reports.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. **Exposure.** Inhaled *H. capsulatum* microconidia reach the alveoli. *(Demonstrated; general histoplasmosis, IDSA 2007.)*
2. **Macrophage uptake.** Alveolar macrophages (CL:0000583) take up the conidia, which convert to yeast. Yeasts bind CD11/CD18 integrins such as CR3. CR3 and Dectin-1 together trigger TNF and IL-6 through Syk–JNK–AP-1 signalling. *(Shown in mouse and in vitro work, not in the pericardium. Huang 2015 [abstract], **PMID 26132276**: "CR3 and Dectin-1 act collaboratively to trigger macrophage TNF and IL-6 response… cooperatively participate in host defense against disseminated histoplasmosis.")*
3. **Lymphatic spread.** Yeasts travel inside macrophages to the hilar and mediastinal lymph nodes (UBERON:0002524), leading to lymphadenitis. *(Demonstrated clinically: 66% had intrathoracic adenopathy, Wheat 1983. Kauffman 2007 [abstract], **PMID 17223625**: "Dissemination of *H. capsulatum* within macrophages is common.")*
4. **Cell-mediated immunity.** A T-cell (Th1) response develops within about a month. IDSA 2007 [full text]: "cell-mediated immunity to *Histoplasma* usually develops within the first month of infection." This response contains the infection but intensifies granulomatous inflammation in the nodes. *(Inferred link to the pericardium.)*
5. **Reactive pericardial inflammation.** Inflammation in the nearby nodes extends to the pericardium (UBERON:0002407), causing **sterile, reactive pericarditis**.
   - Wheat 1983 [abstract]: "cultures were uniformly negative, including pericardial fluid or tissue from nine patients."
   - Picardi [abstract]: "Pericardial fluid, pleural fluid and bone marrow cultures yielded no growth."
   - The idea that this is a hypersensitivity reaction is a hypothesis. Soriano 2017 (PMC5610866) [full text] describes "hypersensitivity to antigens from the yeast-phase cells of *H. capsulatum* within the mediastinal lymph nodes." Annotating it as GO:0001806 (type IV hypersensitivity) is **my inference**.
6. **Effusion.** Serosal inflammation leads to pericardial effusion. A large or rapidly accumulating effusion leads to **tamponade** and low cardiac output (IDSA: "Large pericardial effusions may impair cardiac output").
7. **Resolution or rare constriction.** Most cases resolve. Rarely, chronic inflammation leads to fibrosis or calcification and **constrictive pericarditis**. IDSA [full text]: "Pericardial constriction is rare and is not a basis for prophylactic therapy or surgical removal of the pericardium."

### Branches
- **Branch A, reactive pericarditis (most common):** steps 1–7. Culture-negative, immunocompetent host. Supported by IDSA 2007, Wheat 1983 and Picardi 1976.
- **Branch B, true infectious pericarditis in disseminated disease (rare):** in hosts with impaired cell-mediated immunity (e.g., AIDS), yeasts spread through the blood to the pericardium. Example: tamponade in AIDS, where "The patient underwent emergent pericardiocentesis with immediate normalization of his hemodynamic status" (Ramcharan 2025 [abstract], **PMID 40514797**). Corticosteroids may push a patient into this branch, which is why the guideline pairs itraconazole with prednisone.
- **Branch C, mechanical erosion:** a necrotic mediastinal granuloma erodes into the oesophagus and pericardium, forming an **oesophagopericardial fistula** that causes purulent pericarditis and tamponade (Sehgal 2024 [abstract], **PMID 39455074**: "focal large necrotising granulomas consistent with histoplasmosis"; it needed a surgical pericardial window).

**Suggested terms**
- GO: inflammatory response GO:0006954; granuloma formation GO:0002432; defense response to fungus GO:0050832; type IV hypersensitivity GO:0001806 (inferred).
- CL: macrophage CL:0000235; alveolar macrophage CL:0000583; dendritic cell CL:0000451; T-helper 1 cell CL:0000545; neutrophil CL:0000775; mesothelial cell CL:0000077.

**Not available:** transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data specific to Histoplasma pericarditis.

---

## 7. Anatomical Structures Affected

- **Primary site:** pericardium UBERON:0002407, comprising the serous pericardium UBERON:0002357, fibrous pericardium UBERON:0002359 and pericardial cavity UBERON:0001074.
- **Upstream and associated sites:**
  - lung UBERON:0002048 (pneumonitis);
  - mediastinal lymph nodes UBERON:0002524;
  - pleura (pleural effusion in 7/16, Picardi);
  - joints and skin (arthritis, erythema nodosum);
  - oesophagus (fistula, Branch C).
- **Body systems:** cardiovascular, respiratory and lymphatic/immune.
- **Cells:** see Section 6.
- **Subcellular:** *H. capsulatum* is an intracellular pathogen of macrophages, probably living in the phagosome (GO:0045335). This GO assignment is my suggestion; the compartment was not retrieved from a source.
- **Laterality:** not applicable (the pericardium is a midline structure; effusions are often circumferential).

---

## 8. Temporal Development

- **Onset:** after the pulmonary illness, with a prodrome of 2 weeks to 4 months (Picardi). It can appear late in an outbreak (Wheat 1983). Ages: children through young adults; 14/16 were under 30 (Picardi).
- **Course:** acute, usually self-limited. Recurrence in 6/16 (Picardi). Picardi [abstract]: "Ultimately all recovered."
- **Long-term follow-up:**
  - Wheat 1983 [abstract]: of 20 patients re-examined at 1 year, "none had evidence of constriction but three had pericardial thickening by echocardiography."
  - Picardi: of 10 patients restudied 6 months to 12 years later, "Only one patient had pericardial calcification, and none had constrictive pericarditis."
- **Critical window:** early recognition of tamponade, and avoiding corticosteroids without antifungal cover.

---

## 9. Inheritance and Population

- **Inheritance, penetrance, founder effects, carrier frequency:** not applicable (infectious).
- **Incidence of histoplasmosis (the underlying disease):**
  - CDC [snippet]: in states where histoplasmosis is reportable, average annual incidence is "between 1 to 2 cases per 100,000 population," with state-specific rates of 0–7 per 100,000 (https://www.cdc.gov/histoplasmosis/php/statistics/index.html).
  - 2019 MMWR surveillance [snippet]: 1,124 confirmed and probable histoplasmosis cases reported (https://www.cdc.gov/mmwr/volumes/71/ss/ss7107a1.htm).
  - Surveillance probably undercounts true cases (Armstrong et al., EID 2018 [snippet], https://wwwnc.cdc.gov/eid/article/24/3/17-1258).
- **Pericarditis-specific incidence or prevalence:** not available outside outbreaks. In the 1978–79 Indianapolis outbreak, 24 of 435 cases evaluated had pericarditis (PMID 7224378). In a US pediatric series of 32 acute pericarditis cases, 2 were caused by *H. capsulatum* (Abdel-Haq 2018 [abstract], **PMID 30532791**).
- **Sex:** Wheat 1983 reports male sex as a risk factor. **Age:** 20–39 years (Wheat 1983); children are also affected.
- **Geography:** endemic regions of the Ohio and Mississippi River valleys and Latin America.

---

## 10. Diagnostics

- **Serology:** immunodiffusion (M and H bands) and complement fixation (CF) for yeast-phase and mycelial-phase antigens.
  - Yeates 2024: an M band only, and a yeast-phase CF titre of 1:128.
  - Soriano 2017: an M band, with CF titres below 1:8.
  - Serology is the main diagnostic tool, because the organism is rarely recovered.
- **Antigen detection:** urinary and serum *Histoplasma* antigen. Sensitivity is high in disseminated disease; IDSA [full text] says it is detected "in the urine in >90% of patients and in the serum in 80% of patients who have disseminated histoplasmosis". The test was **negative** in the reactive pericarditis case of Yeates 2024. The test cross-reacts with other endemic mycoses.
- **Culture and histopathology:** pericardial fluid cultures are typically negative (Wheat 1983; Picardi). Soriano 2017 found "necrotizing granulomatous inflammation that stained positive for fungal elements" in surgical tissue.
- **Imaging:**
  - echocardiography for effusion, tamponade and thickening;
  - CT for mediastinal or hilar adenopathy, pulmonary nodules and calcification;
  - cardiac MRI has been used in atypical disseminated cases (PMID 40933514, title only).
- **ECG:** classic pericarditis changes may be absent. Soriano found "nonspecific ST-T wave changes and no PR abnormalities."
- **Inflammatory markers:** ESR and CRP are raised.
- **Clinical criteria:** no standardized criteria exist. Diagnosis rests on endemic exposure, pericarditis with mediastinal adenopathy, and serologic evidence. Case reports advise considering histoplasmosis in endemic areas, especially when NSAIDs or steroids fail (Soriano 2017 [abstract], **PMID 29082045**).
- **Differential diagnosis:**
  - viral or idiopathic pericarditis;
  - tuberculous pericarditis (Picardi says the granulomatous form "differs from tuberculous pericarditis");
  - sarcoidosis;
  - bacterial or purulent pericarditis;
  - malignancy, lymphoma, and other endemic mycoses.
- **Genetic, omics and screening tests:** not applicable.

---

## 11. Outcome / Prognosis

- **Prognosis:** generally good.
  - Picardi [abstract]: the disease "appears to carry a good prognosis"; "Ultimately all recovered."
  - Wheat 1983 [abstract]: "Although the course was usually benign" (abstract excerpt), with nine tamponades and one constriction among 45 patients.
- **Mortality:** no pericarditis-specific mortality figures were retrieved. Deaths in the 1981 outbreak series (15/435) were linked to disseminated infection (PMID 7224378).
- **Complications:**
  - tamponade (≈20% in Wheat 1983);
  - recurrence (6/16, Picardi);
  - pericardial thickening (3/20 at 1 year);
  - rare constriction or calcification;
  - rare fistula or purulent pericarditis (PMID 39455074);
  - dissemination risk if steroids are given without antifungal cover.
- **Prognostic factors:** the patient's immune status (Branch B), the size of the effusion and haemodynamic compromise. No validated biomarkers exist.
- **Quality of life:** no data.

---

## 12. Treatment

**IDSA 2007 recommendations** (PMID 17806045; [full text], p. 815):

> 7. "Nonsteroidal anti-inflammatory therapy is recommended in mild cases (B-III)."
> 8. "Prednisone (0.5–1.0 mg/kg daily [maximum, 80 mg daily] in tapering doses over 1–2 weeks) is recommended for patients with evidence of hemodynamic compromise or unremitting symptoms after several days of therapy with nonsteroidal anti-inflammatory therapy (B-III)."
> 9. "Pericardial fluid removal is indicated for patients with hemodynamic compromise (A-III)."
> 10. "Itraconazole (200 mg 3 times daily for 3 days and then once or twice daily for 6–12 weeks) is recommended if corticosteroids are administered (B-III)."

**Table 3 comments in the same guideline:**
- On NSAIDs: "Usually rapidly effective at reducing symptoms and pericardial effusion."
- On tamponade: "Tamponade requires drainage of pericardial fluid; antifungal therapy is given to reduce possible dissemination caused by prednisone-induced immunosuppression."
- Footnote: "Indomethacin (1.0–3.0 mg/kg daily, divided 3 times) is the nonsteroidal anti-inflammatory agent of choice for pericarditis in children."
- Evidence summary: "Patients respond to nonsteroidal anti-inflammatory agents without antifungal therapy, often improving after only a few days of therapy."

| Intervention | NCIT | Role |
|---|---|---|
| NSAIDs: ibuprofen, indomethacin | C561, C576 | First line for mild disease |
| Colchicine | C385 | Used in case reports (Yeates 2024; stopped for diarrhoea). **Not mentioned in IDSA 2007** |
| Prednisone | C770 | Haemodynamic compromise or NSAID failure |
| Itraconazole | C1138 | With steroids; symptoms lasting more than 1 month; moderate-to-severe disease |
| Amphotericin B (liposomal) | C238 (parent term; no exact liposomal term found) | Disseminated or severe disease; one dose of 10 mg/kg in Yeates 2024 |
| Pericardiocentesis | C52010 | Tamponade |
| Pericardial window | C51618 | Reaccumulating or purulent effusion (PMID 39455074) |
| Pericardiectomy | C51643 | Constriction (rare). IDSA says it is not used prophylactically |

**Treatment outcomes:**
- Picardi: "only one required treatment with amphotericin B" (the abstract misspells it "ampholericin B").
- Qureshi 2024 [abstract], **PMID 38188317**: "The patient improved with itraconazole therapy."
- Weinberg 1983 (pediatric) [abstract], **PMID 6866597**: "All patients recovered fully without antifungal therapy."
- Soriano 2017 (PMC full text) notes "it is unclear whether antifungal therapy alters the course of histoplasmosis pericarditis."

**Itraconazole safety** (IDSA [full text]):
- Azoles are "extensively metabolized by hepatic cytochrome P450 enzymes", so drug interactions are common. The guideline advises liver enzyme monitoring.
- Random blood concentrations of at least 1.0 µg/mL are recommended. Levels above 10 µg/mL are "likely to be associated with toxicity."

**Pharmacogenomics, gene, cell, RNA, targeted and immune therapies:** not applicable. No NCT trials specific to Histoplasma pericarditis were found.

---

## 13. Prevention

- **Primary prevention:** avoid aerosolizing contaminated soil or guano, and wear respiratory protection when exposure can't be avoided (from the IDSA exposure discussion; specific measures not retrieved from CDC). **No vaccine exists.**
- **Prophylaxis** for the underlying histoplasmosis: itraconazole 200 mg daily in people with HIV whose CD4 count is below 150 cells/mm³ in highly endemic areas (A-I; IDSA 2007, recommendation 32).
- **Tertiary prevention:**
  - give itraconazole with any corticosteroid to prevent dissemination;
  - monitor for tamponade and for constriction during follow-up.
- **Genetic screening and counselling:** not applicable.

---

## 14. Other Species / Natural Disease

- *H. capsulatum* infects dogs, cats and other mammals. In a review of six zoo felids (one leopard, five tigers) with histoplasmosis, findings included "pericardial effusion (2/6)" at necropsy (Cerreta 2020 [abstract], **PMID 33480550**). These were **disseminated** infections, not the reactive form seen in humans.
- A 2025 report of fibrosing mediastinitis in a Labrador retriever (PMID 40679158, title only; aetiology not verified).
- **Zoonotic potential:** none directly. Infection comes from the environment and does not pass from animal to human.
- **OMIA and breed data:** not applicable.

---

## 15. Model Organisms

**No animal model of Histoplasma pericarditis was found.** Mouse models of pulmonary and disseminated histoplasmosis are used to study host defence; for example, CR3 and Dectin-1 knockout studies (PMID 26132276). These models do not show recapitulation of pericarditis. Model databases such as MGI and IMSR have no pericarditis-specific entries.

---

## Key references

| PMID | Citation |
|---|---|
| 17806045 | Wheat LJ et al. IDSA histoplasmosis guidelines, 2007 update. Clin Infect Dis 2007 |
| 6827979 | Wheat LJ et al. Pericarditis as a manifestation of histoplasmosis during two large urban outbreaks. Medicine 1983 |
| 1244738 | Picardi JL et al. Pericarditis caused by *Histoplasma capsulatum*. Am J Cardiol 1976 |
| 7224378 | Wheat LJ et al. A large urban outbreak of histoplasmosis: clinical features. Ann Intern Med 1981 |
| 9352737 | Wheat J. Histoplasmosis: experience during outbreaks in Indianapolis. Medicine 1997 |
| 1314107 | Wheat LJ. Histoplasmosis in Indianapolis. Clin Infect Dis 1992 ("Inflammatory manifestations, including arthritis, erythema nodosum, and pericarditis, commonly occur with acute histoplasmosis") |
| 17223625 | Kauffman CA. Histoplasmosis: a clinical and laboratory update. Clin Microbiol Rev 2007 |
| 26132276 | Huang JH et al. CR3 and Dectin-1 collaborate. PLoS Pathog 2015 |
| 29082045 | Soriano PK et al. Case Rep Cardiol 2017 (PMC5610866) |
| 37996150 | Jawahar AP et al. Pediatric tamponade. BMJ Case Rep 2023 ("host-mediated inflammatory or immune response to adjacent mediastinal adenitis") |
| 38188317 | Qureshi NQ et al. J Cardiol Cases 2024 |
| 38826985 | Yeates AC, Quimby DS. Cureus 2024 (PMC11143918) |
| 39455074 | Sehgal A et al. Oesophagopericardial fistula. BMJ Case Rep 2024 |
| 40514797 | Ramcharan P et al. AIDS-associated tamponade. 2025 |
| 6866597 | Weinberg GA et al. Unusual manifestations in childhood. Pediatrics 1983 |
| 30532791 | Abdel-Haq N et al. Pediatric pericarditis series. Int J Pediatr 2018 |
| 33480550 | Cerreta AJ et al. Histoplasmosis in nondomestic felids. J Zoo Wildl Med 2020 |

**Title only (no abstract retrieved; no findings drawn from them):**
- 38847350: Bredehoeft & Ouellette, pediatric single-center series, JPIDS 2024
- 5666698: Saslaw 1968, acute Histoplasma pericarditis
- 13786625: Wooley 1961, constrictive pericarditis
- 14456921: 1962, fibrocalcific constrictive pericarditis

**Web sources:**
- [IDSA 2007 guideline PDF](https://miravistalabs.com/wp-content/uploads/2015/01/CID-100107-IDSA-Guidelines-Histoplasmosis.pdf)
- [MONDO node, SAIL Concept Library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0000981/)
- [CDC histoplasmosis statistics](https://www.cdc.gov/histoplasmosis/php/statistics/index.html)
- [MMWR 2019 surveillance](https://www.cdc.gov/mmwr/volumes/71/ss/ss7107a1.htm)
- [Armstrong et al., EID 2018](https://wwwnc.cdc.gov/eid/article/24/3/17-1258)
- [Soriano 2017, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC5610866/)
- [Yeates 2024, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11143918/)

Ontology IDs (HP, UBERON, CL, GO, NCIT, NCBITaxon) were checked against OLS4 by exact-label search.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 39 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 39 |
| On topic | 16 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:17806045` *(abstract only)*: "Pericarditis occurs as a complication of inflammation in adjacent mediastinal lymph nodes in patients with acute pulmonary histoplasmosis. It represents an inflammatory condition rather than infection of the pericardium. Pericardial infection is a very rare complication of disseminated disease."
  - closest text in source: "Evidence-based guidelines for the management of patients with histoplasmosis were prepared by an Expert Panel of the Infectious Diseases Society of America"
- `DOI:10.1086/521259` *(abstract only)*: "Pericarditis occurs as a complication of inflammation in adjacent mediastinal lymph nodes in patients with acute pulmonary histoplasmosis. It represents an inflammatory condition rather than infection of the pericardium. Pericardial infection is a very rare complication of disseminated disease."
  - closest text in source: "Abstract Evidence-based guidelines for the management of patients with histoplasmosis were prepared by an Expert Panel of the Infectious Diseases Society of America"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 72 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 19 |
| Terms whose name was checked | 15 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0000981` (7 mentions) - the report calls it "SAIL Concept Library, HTTP 200"; MONDO calls it **Histoplasma pericarditis**
- `DOID:10234` (2 mentions) - the report calls it "DOID"; DOID calls it **histoplasmosis pericarditis**
- `GO:0001806` (3 mentions) - the report calls it "type IV hypersensitivity", "inferred"; GO calls it **type IV hypersensitivity**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0034788` (2 mentions) - the report calls it "exists; synonym "Cardiac rub", "Pericardial friction rub"; HP calls it **Pericardial friction rub**, and lists "Cardiac rub" among its other names
- `UBERON:0002048` (2 mentions) - the report calls it "pneumonitis"; UBERON calls it **lung**, and lists "pulmo" among its other names
- `NCBITaxon:5037` (4 mentions) - the report calls it "H. capsulatum", "capsulatum"; NCBITaxon calls it **Histoplasma capsulatum**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0034788` - called "exists; synonym "Cardiac rub", "Pericardial friction rub"
- `GO:0001806` - called "type IV hypersensitivity", "inferred"
- `NCBITaxon:5037` - called "H. capsulatum", "capsulatum"

### Terms the ontology service could not be reached for

3 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MESH:D006660` (1 mention)
- `HP:0002202` (2 mentions)
- `HP:0100721` (2 mentions)

### Terms whose obsolescence could not be checked

2 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001945` (3 mentions)
- `HP:0034788` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`, `ICD9`, `SCTID`, `UMLS`, `ICD10CM`, `ICD10WHO`, `Orphanet`, `EXT_ID`.