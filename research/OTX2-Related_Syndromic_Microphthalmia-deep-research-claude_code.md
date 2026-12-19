---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T04:50:51.915958'
end_time: '2026-12-05T04:56:12.260934'
duration_seconds: 320.35
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: OTX2-Related Syndromic Microphthalmia
  mondo_id: MONDO:0012413
  category: Mendelian
  causal_genes: OTX2
  omim_id: OMIM:610125
  synonyms: microphthalmia, syndromic type 5; MCOPS5; OTX2 syndromic microphthalmia;
    syndromic microphthalmia caused by mutation in OTX2; syndromic microphthalmia/anophthalmia
    due to OTX2 mutation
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
  web_search_requests: 16
  num_turns: 24
  total_cost_usd: 1.17378206
  session_id: 403661da-1437-4166-bc46-052d1ffb8372
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 42
  retrieval_calls: 40
  assistant_text_blocks: 6
citation_count: 19
reference_validation:
  total_references: 43
  verified: 42
  not_found: 0
  unverifiable: 1
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 42
  on_topic: 32
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 7
  labels_matching: 1
  labels_mismatched: 5
  mislabelled_terms:
  - term_id: DOID:0111806
    reported_labels:
    - DOID
    ontology_label: syndromic microphthalmia 5
  - term_id: HP:0001998
    reported_labels:
    - Laboratory
    ontology_label: Neonatal hypoglycemia
  - term_id: HP:0002308
    reported_labels:
    - Imaging
    ontology_label: Chiari malformation
  - term_id: HP:0011003
    reported_labels:
    - Sign
    ontology_label: High myopia
  - term_id: UBERON:0000970
    reported_labels:
    - Primary organs:** eye
    ontology_label: eye
  labels_variant: 1
  unresolvable_prefixes:
  - ORPHA
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** OTX2-Related Syndromic Microphthalmia
- **MONDO ID:** MONDO:0012413 (if available)
- **Causal gene(s):** OTX2
- **OMIM:** OMIM:610125
- **Synonyms:** microphthalmia, syndromic type 5; MCOPS5; OTX2 syndromic microphthalmia; syndromic microphthalmia caused by mutation in OTX2; syndromic microphthalmia/anophthalmia due to OTX2 mutation
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **OTX2-Related Syndromic Microphthalmia** covering all of the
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

Fetching key abstracts and identifier records next.

Two background fetches are running (key abstracts; ontology/identifier records). Meanwhile I'll search for mouse-model and mechanism literature.

## Results

**1. MONDO:0012413 (source: https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0012413&ontology=mondo and https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012413)**

- **Label:** "syndromic microphthalmia type 5"
- **Exact synonyms:** "microphthalmia, syndromic type 5", "MCOPS5", "OTX2 syndromic microphthalmia", "syndromic microphthalmia caused by mutation in OTX2", "syndromic microphthalmia type 5", "syndromic microphthalmia/anophthalmia due to OTX2 mutation"
- **Related synonyms:** "microphthalmia, syndromic 5", "microphthalmia syndromic 5", "OTX2-related eye disorders"
- **Definition:** Paraphrased from the MONDO description: a syndrome of ocular anomalies (anophthalmia, microphthalmia, retinal abnormalities) with variable developmental delay and CNS malformations.
- **Xrefs (from the terms endpoint):**
  - OMIM: 610125
  - Orphanet: 178364
  - UMLS: C1864690
  - MeSH: C566441
  - DOID: 0111806
  - MedGen: 350491
  - GARD: 0003692
  - SNOMED CT: 718761007
  - No ICD code is listed.
- The MalaCards card is also listed as a curated resource: https://www.malacards.org/card/microphthalmia_syndromic_5_2

**2. Orphanet/ORDO search for OTX2 microphthalmia (source: https://www.ebi.ac.uk/ols4/api/search?q=OTX2%20microphthalmia&ontology=ordo)**

- One hit: ORPHA:178364 (ORDO_178364), label "Syndromic microphthalmia type 5".
- Its description matches the MONDO definition above.
- The response contains **no prevalence information**. I did not check the Orphanet website for prevalence, since the caller's URL for it was not confirmed.

**3. MedGen (source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=medgen&term=610125[MIM])**

- The search for MIM 610125 returned two MedGen UIDs: **350491** and **907424**.
- 350491 is the MedGen concept for this disease, since MONDO cross-references it as MEDGEN:350491.
- I did not identify 907424. The esearch response gives only IDs.
- No clinical summary or HPO features were retrieved. I did not fetch the MedGen concept pages.

**4. MedlinePlus OTX2 (https://medlineplus.gov/genetics/gene/otx2): not retrieved.** The fetch failed with "proxy refused the connection." This is a permanent failure, so retrying the same URL will fail the same way. I have no content from this page.

**5. UniProt P32243 (https://rest.uniprot.org/uniprotkb/P32243.txt): not retrieved.** The fetch failed with "proxy refused the connection." This is a permanent failure, so retrying will fail the same way. I have none of the requested UniProt facts (length, isoforms, domains, function, location, HGNC ID, or disease annotations).

## Gaps

- Items 4 and 5 need another route, such as a different network path or a direct fetch by the user.
- Prevalence for OTX2 syndromic microphthalmia was not found in the sources I could reach.

All 15 efetch records came back with abstracts except PMID 26860946, which had no abstract in the record. The esearch returned 10 hits and the esummary covered all 10. Quotes are kept under 125 characters per the source-quoting rules for this non-preapproved source, and the rest is paraphrase.

## Part 1: efetch (15 PMIDs)

**1. PMID 33950863**: Gregory LC, 2021, *Eur J Endocrinol* 185(1):121-135. "The phenotypic spectrum associated with OTX2 mutations in humans."
- Screened 409 patients: UK n=103, international n=24, Brazil n=282. 145 were in the septo-optic dysplasia spectrum and 264 had no eye phenotype.
- Two chromosomal deletions and six haploinsufficient mutations were found in individuals with eye abnormalities. An affected relative carried one mutation without an ocular phenotype.
- OTX2 truncations significantly reduced transactivation in GT1-7 cells. A missense variant in a patient without eye abnormalities was most likely not causative.
- In mice, truncations proximal to aa219 caused anophthalmia; distal truncations and the missense variant were tolerated.
- Conclusion: "OTX2 mutations are rarely associated with hypopituitarism in isolation without eye abnormalities."

**2. PMID 20486942**: Schilter KF, 2011, *Clin Genet* 79(2):158-68. "OTX2 microphthalmia syndrome: four novel mutations and delineation of a phenotype."
- 52 unrelated anophthalmia/microphthalmia (A/M) individuals were screened. Disease variants were found in 4 families (8%).
- All four variants are predicted to truncate the protein. Three were de novo and one was inherited from an affected parent.
- Four of five OTX2-positive patients had systemic findings, including novel Wolff-Parkinson-White syndrome and an anteriorly placed anus.
- Pituitary anomalies were linked to mutations in the second half of OTX2. Inherited cases were 35%, often from mildly or unaffected parents.
- Conclusion: "emphasizing the importance of careful parental examination/testing."

**3. PMID 18781617**: Wyatt A, 2008, *Hum Mutat* 29(11):E278-83. "Novel heterozygous OTX2 mutations and whole gene deletions in anophthalmia, microphthalmia and coloboma."
- In a novel AM cohort, four new mutations were found in six individuals, plus two whole-gene deletions.
- OTX2 mutations and deletions account for 2-3% of AM cases.

**4. PMID 18728160**: Diaczok D, 2008, *J Clin Endocrinol Metab* 93(11):4351-9. "A novel dominant negative mutation of OTX2 associated with combined pituitary hormone deficiency."
- Two unrelated children had combined pituitary hormone deficiency (CPHD) with neonatal hypoglycemia and deficiencies of GH, TSH, LH, FSH and ACTH.
- MRI showed anterior pituitary hypoplasia with an ectopic posterior pituitary.
- Novel heterozygous N233S. Mutant and wild-type OTX2 bound bicoid sites equivalently, but the mutant had decreased transactivation.
- Conclusion: the mutant "acts as a dominant negative inhibitor of HESX1 gene expression."

**5. PMID 18854396**: Tajima T, 2009, *J Clin Endocrinol Metab* 94(1):314-9. "OTX2 loss of function mutation causes anophthalmia and combined pituitary hormone deficiency with a small anterior and ectopic posterior pituitary."
- One Japanese patient had growth disturbance, anophthalmia, severe developmental delay, and GH, TSH, LH, FSH and ACTH deficiencies.
- MRI showed a small anterior pituitary, invisible stalk, ectopic posterior lobe and Chiari malformation.
- Heterozygous two-base insertion S136fsX178 (c.576-577insCT) in exon 3. The mutant localized to the nucleus but did not activate HESX1 or POU1F1. No dominant-negative effect was seen.
- Conclusion: "This case indicates that the OTX2 mutation is a cause of CPHD."

**6. PMID 22577225**: Chassaing N, 2012, *J Med Genet* 49(6):373-9. "OTX2 mutations contribute to the otocephaly-dysgnathia complex."
- In a large family, two cousins with micro/anophthalmia each had a child with otocephaly. A frameshift mutation was found.
- One unrelated otocephalic patient had a sporadic OTX2 mutation.
- In zebrafish, otx2 interacted genetically with pgap1, prrx1 and msx1. Sequencing those loci in the OTX2-positive families found no likely pathogenic lesions.
- Conclusion: OTX2 loss of function alone does not fully explain the defects, suggesting a second genetic hit is needed.

**7. PMID 25293953**: Vincent A, 2014, *J Med Genet* 51(12):797-805. "OTX2 mutations cause autosomal dominant pattern dystrophy of the retinal pigment epithelium."
- Two families with autosomal dominant pattern dystrophy (PD). Family 1 had 8 genotyped members (5 affected), with a maximum LOD score of 2.09. Exome sequencing of two affected members found 15 shared variants.
- A novel heterozygous missense variant, E79K, segregated with disease in family 1. Family 2 (two affected) had the same variant. A shared 19.68 cM haplotype encompassed OTX2.
- All but one affected individual had macular patterns. Retinal imaging showed RPE-photoreceptor separation in all cases. Electroretinogram showed generalized photoreceptor degeneration in three cases.
- Mild developmental anomalies: optic nerve head dysplasia (4), microcornea (1), Rathke's cleft cyst (1). Pituitary hormone levels were normal.
- Conclusion: "This is the first report implicating OTX2 to underlie PD."

**8. PMID 15846561**: Ragge NK, 2005, *Am J Hum Genet* 76(6):1008-22. "Heterozygous mutations of OTX2 cause severe ocular malformations."
- Heterozygous coding changes were found in eight families with ocular malformations.
- Phenotypes ranged from bilateral anophthalmia to retinal defects resembling Leber congenital amaurosis and pigmentary retinopathy. MRI showed optic nerve, chiasm and sometimes brain defects.
- Two families had de novo mutations in severely affected offspring. Two had inheritance from a gonosomal mosaic parent. Four more families showed complex inheritance.
- Conclusion: "OTX2 heterozygous loss-of-function mutations cause ocular malformations." (The record notes an erratum, *Am J Hum Genet* 2005 Aug;77(2):334.)

**9. PMID 18628516**: Dateki S, 2008, *J Clin Endocrinol Metab* 93(10):3697-702. "OTX2 mutation in a patient with anophthalmia, short stature, and partial growth hormone deficiency: functional studies using the IRBP, HESX1, and POU1F1 promoters."
- One Japanese girl with bilateral anophthalmia, height -3.3 SD and isolated partial GH deficiency. Peak GH was 3.1 and 9.7 µg/L after insulin and arginine stimulation. IGF-I was 37 ng/ml. Age 3 years 9 months.
- MRI showed an apparently normal pituitary.
- De novo heterozygous frameshift c.402insC. Wild-type OTX2 transactivated IRBP about 27-fold, HESX1 about 4.5-fold and POU1F1 about 19-fold. The mutant barely transactivated and had no dominant-negative effect.
- Conclusion: "It is likely that the heterozygous severe OTX2 loss-of-function mutation caused GH deficiency and short stature."

**10. PMID 26860946**: Jones GE, 2016, *Ophthalmic Genet* 37(3):352-3. "14q22.3 Microdeletion encompassing OTX2 in a five-generation family with microphthalmia, pituitary abnormalities, and intellectual disability."
- The record returned contains no abstract, so no findings or numbers can be reported from it.

**11. PMID 28388256**: Somashekar PH, 2017, *Ophthalmic Genet* 38(6):533-536. "Intrafamilial variability in syndromic microphthalmia type 5 caused by a novel variation in OTX2."
- Background: MAC spectrum has an incidence of about 2 in 10,000 births.
- A three-generation family with syndromic microphthalmia. Exome sequencing of the proband and an affected maternal aunt; targeted OTX2 sequencing in other members.
- Novel heterozygous c.278G>T (p.W93L). Phenotypes varied: unilateral and bilateral microphthalmia, and nonpenetrance. All affected members and the unaffected mother carried the variant.
- Conclusion: "Syndromic microphthalmia due to mutations in OTX2 can present with significant intrafamilial phenotypic variability."

**12. PMID 20396904**: Ashkenazi-Hoffnung L, 2010, *Hum Genet* 127(6):721-9. "A novel loss-of-function mutation in OTX2 in a patient with anophthalmia and isolated growth hormone deficiency."
- One patient of Sephardic Jewish descent with unilateral anophthalmia, short stature and isolated GH deficiency. MRI showed a small anterior pituitary, invisible stalk, ectopic posterior lobe and right anophthalmia.
- Novel heterozygous c.270A>T, p.R90S in the homeodomain. The mutation inhibited both DNA binding and transactivation.
- The authors recommend checking OTX2 in GH deficiency with ocular malformation when PROP1, POU1F1, HESX1 and LHX4 testing is negative.
- Conclusion: "This novel loss-of-function mutation is associated with anophthalmia and IGHD."

**13. PMID 25315894**: Mortensen AH, 2015, *Hum Mol Genet* 24(4):939-53. "Deletion of OTX2 in neural ectoderm delays anterior pituitary development."
- Mouse study using several Cre lines.
- Homozygous Otx2 deficiency in early head development and pituitary oral ectoderm caused craniofacial defects and pituitary dysmorphology, with normal pituitary cell specification.
- Deficiency in pituitary neural ectoderm made the posterior lobe and stalk extremely hypoplastic. Rathke's pouch expression was intact, but the anterior lobe was hypoplastic and FGF signaling was ablated.
- Hormone-producing cell differentiation was not impaired. Conclusion sentence: "The lack of FGF signaling from the neural ectoderm was sufficient to impair anterior lobe growth."

**14. PMID 31845906**: Matsumoto R, 2020, *J Clin Invest* 130(2):641-654. "Congenital pituitary hypoplasia model demonstrates hypothalamic OTX2 regulation of pituitary progenitor cells."
- Patient-derived iPSCs with a heterozygous OTX2 mutation, grown in 3D organoids. This is a single patient line, so there are no cohort numbers.
- Mutant organoids showed increased apoptosis of pituitary progenitors and severely impaired differentiation into hormone-producing cells.
- Hypothalamic OTX2, not oral-ectoderm OTX2, was required for progenitor maintenance, acting through FGF10 to regulate LHX3.
- Correcting the mutation reversed the phenotype. Haploinsufficiency in control iPSCs reproduced it.
- Conclusion sentence: "the phenotype was reversed by the correction of the mutation."

**15. PMID 20657788**: Béby F, 2010, *PLoS One* 5(7):e11673. "Otx2 gene deletion in adult mouse retina induces rapid RPE dystrophy and slow photoreceptor degeneration."
- Conditional self-knockout mice (CreERT2 knock-in plus floxed Otx2) with tamoxifen-induced deletion in adults.
- Loss of Otx2 caused slow photoreceptor degeneration, with rapid changes in RPE activity.
- Conclusion sentence: "Our novel mouse model uncovers new Otx2 functions in adult retina."

## Part 2: esearch and esummary

Esearch (`Otx2[ti] AND (heterozygous OR haploinsufficiency) AND (eye OR microphthalmia) AND mouse`): Count = 10, all 10 returned. The query is broad, and several hits are about fertility or retina rather than eye malformation.

| PMID | First author | Year | Title |
|---|---|---|---|
| 33950863 | Gregory LC | 2021 | The phenotypic spectrum associated with OTX2 mutations in humans. |
| 30261489 | Hoffmann HM | 2019 | Haploinsufficiency of Homeodomain Proteins Six3, Vax1, and Otx2 Causes Subfertility in Mice via Distinct Mechanisms. |
| 26565912 | Kim HT | 2015 | Mitochondrial Protection by Exogenous Otx2 in Mouse Retinal Neurons. |
| 25315894 | Mortensen AH | 2015 | Deletion of OTX2 in neural ectoderm delays anterior pituitary development. |
| 25293953 | Vincent A | 2014 | OTX2 mutations cause autosomal dominant pattern dystrophy of the retinal pigment epithelium. |
| 24234651 | Bernard C | 2014 | Graded Otx2 activities demonstrate dose-sensitive eye and retina phenotypes. |
| 23811236 | Larder R | 2013 | Gene dosage of Otx2 is important for fertility in male mice. |
| 15846561 | Ragge NK | 2005 | Heterozygous mutations of OTX2 cause severe ocular malformations. |
| 9895322 | Suda Y | 1999 | Functional equivalency between Otx2 and Otx1 in development of the rostral head. |
| 7590242 | Matsuo I | 1995 | Mouse Otx2 functions in the formation and patterning of rostral head. |

Four of these (33950863, 25315894, 25293953, 15846561) are also in the efetch list. The other six were not fetched for abstracts.

## URLs read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33950863,20486942,18781617,18728160,18854396,22577225,25293953,15846561,18628516,26860946,28388256,20396904,25315894,31845906,20657788&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Otx2[ti]+AND+(heterozygous+OR+haploinsufficiency)+AND+(eye+OR+microphthalmia)+AND+mouse&retmax=20
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=33950863,30261489,26565912,25315894,25293953,24234651,23811236,15846561,9895322,7590242

Nearly done collecting. One more batch: mouse-model abstracts and the missing PMIDs.

# OTX2-Related Syndromic Microphthalmia (MCOPS5; MONDO:0012413; OMIM 610125): Disease Knowledge-Base Report

**Scope.** This report covers the entity defined by MONDO:0012413 / OMIM 610125, which is syndromic microphthalmia type 5. It is caused by heterozygous variants in **OTX2** (orthodenticle homeobox 2, chromosome 14q22.3; OMIM gene *600037; NCBI Gene 5015; UniProt P32243). It is a different disease from other "syndromic microphthalmia" types, such as MCOPS3 (*SOX2*). The phenotype spectrum covered is the one usually reported in the literature: anophthalmia and microphthalmia (A/M), with or without pituitary, brain and craniofacial involvement. Related OTX2 conditions (CPHD6, retinal dystrophy or pattern dystrophy, otocephaly-dysgnathia) are discussed where they show the same disease spectrum.

**Methods and limits.** Sources were PubMed E-utilities records (abstracts), EBI OLS (MONDO and ORDO), ClinGen and web searches. MedlinePlus and UniProt could not be fetched directly through the proxy, so UniProt facts come from secondary pages (GeneCards, NCBI). Direct quotes are short excerpts taken from PubMed abstracts. Everything in this report is aggregated disease-level literature (case reports and cohorts), not EHR data.

---

## 1. Disease Information

**Overview.** MONDO describes MCOPS5 as a syndrome of ocular anomalies (anophthalmia, microphthalmia, retinal abnormalities) with variable developmental delay and CNS malformations (MONDO:0012413 via OLS, https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0012413).

The founding study (Ragge et al. 2005, *Am J Hum Genet*, **PMID 15846561**) concluded that "OTX2 heterozygous loss-of-function mutations cause ocular malformations". It described a range from bilateral anophthalmia to retinal defects resembling Leber congenital amaurosis (LCA), with optic nerve, chiasm and brain defects on MRI.

**Identifiers** (MONDO xrefs, retrieved from OLS):

| Resource | ID |
|---|---|
| MONDO | MONDO:0012413 ("syndromic microphthalmia type 5") |
| OMIM | 610125 |
| Orphanet | ORPHA:178364 ("Syndromic microphthalmia type 5") |
| UMLS | C1864690 |
| MeSH (SCR) | C566441 |
| DOID | DOID:0111806 |
| MedGen | 350491 |
| GARD | 0003692 |
| SNOMED CT | 718761007 |
| ICD-10/ICD-11 | MONDO lists none. In practice, Q11.1/Q11.2 (anophthalmia/microphthalmia) and ICD-11 LA12 are used. *This mapping is my inference and was not retrieved.* |

**Synonyms.** Microphthalmia, syndromic type 5; MCOPS5; OTX2 syndromic microphthalmia; syndromic microphthalmia caused by mutation in OTX2; syndromic microphthalmia/anophthalmia due to OTX2 mutation; OTX2-related eye disorders (MONDO related synonym); OTX2 microphthalmia syndrome (Schilter et al. 2011, **PMID 20486942**).

---

## 2. Etiology

**Causal factor.** The disease is monogenic. It is caused by heterozygous germline loss-of-function (LoF) OTX2 variants or by whole-gene and 14q22.3 deletions:
- Ragge 2005, PMID 15846561
- Wyatt 2008, *Hum Mutat*, **PMID 18781617**: "OTX2 mutations and deletions account for 2-3% of AM cases"
- Schilter 2011, PMID 20486942

**Genetic risk factors.**
- **Variant type.** Most variants are truncating (nonsense, frameshift) or whole-gene deletions. Some are homeodomain missense variants, for example p.R90S (PMID 20396904) and p.W93L (PMID 28388256).
- **Variant position.** Gregory 2021 (*Eur J Endocrinol*, **PMID 33950863**) found that in mice, truncations proximal to amino acid 219 caused anophthalmia, while more distal truncations were tolerated.
- **Mosaicism.** Parental gonosomal mosaicism is a recognised risk for recurrence (PMID 15846561).

**Modifiers and second hits.**
- Chassaing 2012 (*J Med Genet*, **PMID 22577225**) concluded that OTX2 LoF alone does not fully explain otocephaly, which points to a second genetic hit. In zebrafish, *otx2* interacted genetically with *pgap1*, *prrx1* and *msx1*. However, no pathogenic lesions were found at those loci in patients.
- In mice, the strain background strongly modifies the Otx2+/− phenotype. Hide et al. 2002 (*Development* 129:4347–57) mapped a modifier locus, *Otmf18*, on chromosome 18 (LOD 3.33). C57BL/6 crosses were severely affected and CBA crosses were not (search-result summary; PMID not verified).

**Environmental risk factors.** None have been established specifically for OTX2 disease. One chick study reported that embryonic exposure to the insecticide flubendiamide altered OTX2 expression and caused eye defects (Danes 2024, **PMID 39588769**; title only retrieved). This is model-organism evidence only and has no human relevance established.

**Protective factors and G×E.** None are known. In mice, a higher residual Otx2 dose is protective in a graded way: phenotype severity tracks Otx2 activity (Bernard 2014, **PMID 24234651**).

---

## 3. Phenotypes

No single cohort gives robust frequencies. The figures below come from the cohorts retrieved. Schilter 2011 states that 4 of 5 OTX2-positive patients had systemic findings (PMID 20486942).

| Phenotype | Type | Suggested HPO | Onset | Severity/course | Frequency/evidence |
|---|---|---|---|---|---|
| Anophthalmia (uni- or bilateral) | Physical sign | HP:0000528 Anophthalmia | Congenital | Severe, stable | Common; the hallmark feature (PMID 15846561, 18628516, 20396904) |
| Microphthalmia | Physical sign | HP:0000568 Microphthalmia | Congenital | Variable, stable | Common; intrafamilial variation between unilateral and bilateral (PMID 28388256) |
| Coloboma | Sign | HP:0000589 Coloboma | Congenital | Variable | Reported in the A/M/coloboma spectrum (PMID 18781617) |
| Retinal dystrophy, LCA-like, early onset | Sign | HP:0000556 Retinal dystrophy; HP:0000510 Rod-cone dystrophy | Infancy | Stable vision in one report | PMID 15846561; Henderson 2009, **PMID 19956411** (1/142 LCA/EORD patients) |
| Pattern dystrophy of the RPE (missense p.E79K) | Sign | HP:0007814 Retinal pigment epithelial atrophy | Adult/variable | Slowly progressive | Vincent 2014, **PMID 25293953** |
| Optic nerve hypoplasia/dysplasia; chiasm defects | Sign/imaging | HP:0000609 Optic nerve hypoplasia | Congenital | Stable | PMID 15846561; 25293953 |
| Growth hormone deficiency / short stature | Laboratory/sign | HP:0000824 GH deficiency; HP:0004322 Short stature | Infancy–childhood | Treatable | PMID 18628516 (height −3.3 SD); 20396904; 19956411 |
| Combined pituitary hormone deficiency (GH, TSH, LH, FSH, ACTH) | Laboratory | HP:0000830 Anterior hypopituitarism | Neonatal | Can be life-threatening (hypoglycaemia) | Diaczok 2008, **PMID 18728160**; Tajima 2009, **PMID 18854396** |
| Neonatal hypoglycaemia | Laboratory | HP:0001998 | Neonatal | Acute | PMID 18728160 |
| Anterior pituitary hypoplasia; ectopic posterior pituitary; invisible stalk | Imaging | HP:0012506; HP:0011755 | Congenital | Stable | PMID 18728160, 18854396, 20396904 |
| Developmental delay / intellectual disability | Behavioural/neuro | HP:0001263; HP:0001249 | Childhood | Variable | PMID 18854396 (severe); 14q22.3 deletion family, **PMID 26860946** (title) |
| Chiari malformation / brain anomalies | Imaging | HP:0002308 | Congenital | Variable | PMID 18854396; 15846561 |
| Otocephaly / agnathia / dysgnathia | Physical | HP:0000347 Micrognathia; HP:0009939 Mandibular aplasia | Congenital (often lethal) | Severe | PMID 22577225 |
| Wolff–Parkinson–White syndrome; anteriorly placed anus | Signs | HP:0001716; HP:0001545 | Congenital | — | Novel findings in PMID 20486942 |
| Rathke cleft cyst; microcornea | Imaging/sign | HP:0012781 (approx.); HP:0000482 | — | Mild | PMID 25293953 |
| Severe myopia | Sign | HP:0011003 | — | — | Wangding 2022, **PMID 34957897** (title only) |

**Quality-of-life impact.** No disease-specific QoL data were found. Bilateral anophthalmia means congenital total blindness. Socket underdevelopment affects facial appearance, and a well-fitting prosthesis is reported to improve QoL in anophthalmic patients (Clinical Ophthalmology 2021 review, https://dx.doi.org/10.2147/OPTH.S325652).

---

## 4. Genetic and Molecular Information

**Gene.** OTX2. HGNC:8522 is my inference and was not retrieved. NCBI Gene 5015; UniProt P32243.

**Protein.** The canonical protein is 289 aa (~31.6 kDa), with a paired-class homeodomain at about aa 39–95 (GeneCards, https://www.genecards.org/card/OTX2). NCBI CDD maps Pfam PF00046 (Homeobox) to aa 42–94 and PF03529 (TF_Otx, the C-terminal Otx region) to aa 155–234 in one isoform (https://www.ncbi.nlm.nih.gov/gene/5015). UniProt lists two isoforms; the boundaries above were not checked directly against UniProt.

**Dosage sensitivity.** ClinGen haploinsufficiency score is 3 (sufficient evidence) and triplosensitivity score is 0. gnomAD constraint per ClinGen is pLI 1, LOEUF 0.32, and DECIPHER %HI 0.72 (https://dciw.clinicalgenome.org/clingen_gene.cgi?sym=OTX2).

**Representative pathogenic variants (all germline, heterozygous):**

| Variant | Class | Phenotype | PMID |
|---|---|---|---|
| c.402insC (frameshift; keeps the homeodomain, loses the transactivation domain); de novo | Frameshift, LoF, not dominant-negative | Bilateral anophthalmia, partial GHD | 18628516 |
| c.576_577insCT, p.S136fsX178 | Frameshift, LoF | Anophthalmia, CPHD, Chiari, severe developmental delay | 18854396 |
| p.N233S | Missense; reported as dominant-negative on HESX1 | CPHD, ectopic posterior pituitary | 18728160 |
| c.270A>T, p.R90S (homeodomain) | Missense; abolishes DNA binding | Unilateral anophthalmia, isolated GHD | 20396904 |
| c.278G>T, p.W93L | Missense (homeodomain); incomplete penetrance in a 3-generation family | Uni- or bilateral microphthalmia | 28388256 |
| p.S138X; de novo | Nonsense | Early-onset retinal dystrophy, GHD | 19956411 |
| p.Glu105X | Nonsense | A/M | 22204637 |
| c.651delC, p.(Thr218Hisfs*76) | Frameshift | Syndromic bilateral anophthalmia | 26130484 |
| p.E79K | Missense | AD pattern dystrophy of the RPE | 25293953 |
| Whole-gene / 14q22.3 deletions | Structural (CNV) | A/M ± pituitary ± ID | 18781617; 26860946; 33950863 |

**ACMG classification.** ClinVar has many P/LP OTX2 submissions linked to MONDO:0012413 (ClinVarMiner, https://clinvarminer.genetics.utah.edu/variants-by-mondo-condition/12413). Exact counts were not retrieved.

**Population frequency.** Disease alleles are absent or ultra-rare. For example, p.S138X was absent from 181 control samples (PMID 19956411). Strong LoF constraint (pLI 1) is consistent with purifying selection.

**Functional consequence.**
- Most variants act through haploinsufficiency or LoF. Truncated proteins localise to the nucleus but fail to transactivate HESX1 and POU1F1 (PMID 18854396).
- Wild-type OTX2 transactivated IRBP about 27-fold, HESX1 about 4.5-fold and POU1F1 about 19-fold, while the c.402insC mutant barely transactivated (PMID 18628516).
- Only N233S has been reported as dominant-negative (PMID 18728160).

**Modifiers.** See §2. The human modifier genes are hypothesised but unidentified (PMID 22577225).

**Epigenetics.** No disease-specific epigenetic data were found. OTX2 proteostasis is regulated by O-GlcNAcylation (Wulff-Fuentes 2023, **PMID 38026167**, title only) and by JNK1 phosphorylation (**PMID 36434388**, title only).

**Chromosomal abnormalities.**
- 14q22–q23 deletions that include OTX2 cause A/M, pituitary anomalies and ID (PMID 26860946).
- Contiguous deletions of BMP4 and OTX2 have been reported (Takenouchi 2013, **PMID 23103883**; Capkova 2017, **PMID 29299063**).
- OTX2 *duplications* cause a different phenotype, the oculo-auriculo-vertebral spectrum (Celse 2023, **PMID 36368868**). They are not MCOPS5.

---

## 5. Environmental Information

There are no established environmental, lifestyle or infectious causes. The only exposure evidence is the chick flubendiamide study (PMID 39588769), which is model-organism evidence only.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain
1. **Germline heterozygous OTX2 LoF variant or deletion** (often de novo, or inherited from a mosaic or mildly affected parent) **leads to** about 50% functional OTX2 protein. In some cases a truncated protein lacks its C-terminal transactivation domain (PMID 15846561, 18628516, 18854396).
2. **Reduced OTX2 dosage results in** reduced transactivation of target genes during early eye and forebrain development. Mouse graded-allele series show that "phenotype severity parallels Otx2 activity" (PMID 24234651).
   - **Branch A, eye:**
     - A1. Reduced Otx2 in the optic vesicle and presumptive RPE **leads to** failed specification of RPE and optic tissue. Otx1/Otx2 are needed in a dose-dependent way for eye tissue specification (Martinez-Morales 2001, *Development* 128:2019–30; PMID not retrieved). Human-level inference: this **results in** anophthalmia, microphthalmia or coloboma.
     - A2. Later, reduced OTX2 in photoreceptor precursors **leads to** reduced *CRX* transactivation and poor photoreceptor fate determination. Otx2 conditional loss converts photoreceptors into amacrine-like cells (Nishida 2003, **PMID 14625556**: "Otx2 is a key regulatory gene for the cell fate determination of retinal photoreceptor cells"). This **results in** LCA-like retinal dystrophy in humans (inferred link, PMID 19956411).
     - A3. Adult RPE needs continued Otx2. Adult deletion **leads to** rapid RPE dystrophy and slow photoreceptor degeneration (Béby 2010, **PMID 20657788**), consistent with pattern dystrophy (PMID 25293953).
   - **Branch B, pituitary/hypothalamus:**
     - B1. Reduced OTX2 in hypothalamic (neural ectoderm) progenitors **leads to** loss of FGF signaling, including FGF10, to Rathke's pouch (Mortensen 2015, **PMID 25315894**: "The lack of FGF signaling from the neural ectoderm was sufficient to impair anterior lobe growth"). In patient iPSC pituitary organoids, hypothalamic OTX2 acts through FGF10 → LHX3, and the mutation **leads to** progenitor apoptosis and impaired hormone-cell differentiation, which reverses on gene correction (Matsumoto 2020, **PMID 31845906**).
     - B2. In parallel, reduced transactivation of *HESX1* and *POU1F1* (in vitro, PMID 18628516, 18854396) **is proposed to lead to** GH or combined pituitary hormone deficiency. Gregory 2021 concludes the endocrine phenotype is of hypothalamic origin (PMID 33950863).
     - B3. This **results in** pituitary hypoplasia, ectopic posterior pituitary, short stature and neonatal hypoglycaemia.
   - **Branch C, rostral head and brain:** Otx2 is a "gap-like gene in the rostral head" (Matsuo 1995, **PMID 7590242**). Null mice lack forebrain and midbrain (Acampora 1995, **PMID 7588062**). Haploinsufficiency plus modifier background **leads to** otocephaly or agnathia (mouse) and otocephaly-dysgnathia (human, PMID 22577225). Brain malformations and developmental delay in patients are an inferred extension of this.
   - **Branch D, postnatal visual cortex (hypothesis, not shown in patients):** Otx2 protein is transferred into cortical parvalbumin interneurons and gates critical-period plasticity (Sugiyama 2008, **PMID 18692473**).
3. **Clinical result.** Congenital A/M is fixed at birth, because the critical window is the first trimester of eye morphogenesis. Endocrine deficits may appear or progress after birth.

**Pathways and processes.** The FGF signaling axis (hypothalamus → Rathke's pouch), OTX2 → CRX photoreceptor transcriptional network, Wnt/β-catenin regulation of Otx2/Mitf in RPE (Westenskow 2009, **PMID 19553286**, title only), and the SOX9/MITF/OTX2 → BEST1 network in RPE (**PMID 20530484**, title only).

Immune, metabolic and tissue-injury mechanisms do not apply beyond degeneration of retinal cells. One mouse study reports exogenous Otx2 protecting mitochondria in retinal neurons (Kim 2015, **PMID 26565912**, title only). No transcriptomic, proteomic or single-cell patient data were found beyond the iPSC organoid study (PMID 31845906).

**Suggested GO terms:**
- GO:0043010 camera-type eye development
- GO:0003406 retinal pigment epithelium development
- GO:0042461 photoreceptor cell development
- GO:0021983 pituitary gland development
- GO:0030900 forebrain development
- GO:0008543 fibroblast growth factor receptor signaling pathway
- GO:0045944 positive regulation of transcription by RNA polymerase II
- GO:0000981 DNA-binding transcription factor activity, RNA pol II-specific

**Suggested CL terms:**
- CL:0002586 retinal pigment epithelial cell
- CL:0000210 photoreceptor cell
- CL:0000573 retinal cone cell
- CL:0000748 retinal bipolar neuron
- CL:0000653-adjacent pituitary cells; suggested specific terms are CL:0000295 somatotroph and CL:0002672 pituitary progenitor (approximate, not verified)
- CL:0000681 radial glia / hypothalamic progenitors (approximate)
- CL:4023069-type PV interneuron (verify)

---

## 7. Anatomical Structures Affected

- **Primary organs:** eye (UBERON:0000970), retina (UBERON:0000966), RPE (UBERON:0001782), optic nerve (UBERON:0000941), optic chiasm (UBERON:0000959).
- **Secondary organs:** pituitary gland (UBERON:0000007), with adenohypophysis (UBERON:0002196), neurohypophysis (UBERON:0002198) and pituitary stalk; hypothalamus (UBERON:0001898); brain (UBERON:0000955); mandible and jaw (UBERON:0001684) in otocephaly; heart conduction system (WPW, PMID 20486942).
- **Systems:** visual, endocrine, nervous, craniofacial skeletal.
- **Subcellular:** OTX2 is a nuclear transcription factor (GO:0005634 nucleus). Mutants still localise to the nucleus (PMID 18854396). OTX2 is also a secreted, transferred homeoprotein (PMID 18692473).
- **Lateralization:** unilateral, bilateral and asymmetric presentations all occur, including within one family (PMID 28388256, 20396904).

---

## 8. Temporal Development

- **Onset:** congenital, with eye malformation present at birth. Neonatal hypoglycaemia can occur with CPHD (PMID 18728160). GHD or short stature shows in early childhood; one patient was diagnosed at 3 yr 9 mo (PMID 18628516).
- **Course:** the structural eye phenotype is stable lifelong. Retinal dystrophy can be stable in childhood (PMID 19956411) or slowly progressive (pattern dystrophy, PMID 25293953). In mice, cone and bipolar cell death is progressive and age-dependent (PMID 24234651). Pituitary deficits may evolve, so serial testing is needed (expert inference).
- **Critical periods:** embryonic eye morphogenesis is the window for the malformation; there is no postnatal reversal. Two postnatal windows matter for management: socket and orbital growth (conformers until about age 2, NEI, https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/anophthalmia-and-microphthalmia/eye-devices-anophthalmia-and-microphthalmia), and the growth period for GH therapy.
- **Remission:** none.

---

## 9. Inheritance and Population

- **Epidemiology:** there is no OTX2-specific prevalence. Orphanet/ORDO gives no figure. A/M overall occurs in about 1–3.2 per 10,000 births. The Texas Birth Defects Registry found 3.0 per 10,000 live births from 1999–2009 (https://www.rti.org/publication/epidemiology-anophthalmia-microphthalmia-prevalence-patterns-texas-1999-2009). The MAC spectrum is about 2 in 10,000 (PMID 28388256).
- **Share of A/M cases due to OTX2:**
  - 2–3% of A/M (PMID 18781617)
  - 8% (4/52) in Schilter 2011 (PMID 20486942)
  - 5/150 (3 point mutations + 2 deletions) in Chassaing 2014 (*Clin Genet*, DOI 10.1111/cge.12275; PMID not retrieved)
  - 1/50 MAC cases in Gonzalez-Rodriguez 2010 (**PMID 20494911**)
  - 1/142 LCA/EORD cases (PMID 19956411)
- **Inheritance:** autosomal dominant. Most cases are de novo; in Schilter 2011, 3 of 4 were de novo and about 35% were inherited, often from mildly affected or unaffected parents (PMID 20486942).
- **Penetrance and expressivity:** penetrance is incomplete and expressivity is highly variable. An unaffected mother carried p.W93L (PMID 28388256), and an affected relative carried a mutation without an eye phenotype (PMID 33950863). Ragge notes "high incidence of mosaicism and the reduced penetrance" (PMID 15846561).
- **Germline/gonosomal mosaicism:** documented in 2 of 8 founding families (PMID 15846561).
- **Not established:** anticipation, founder effects or ethnic predilection. Cases have been reported in European, Japanese, Han Chinese (**PMID 22268617**), Sephardic Jewish (PMID 20396904), Brazilian and Indian (PMID 28388256) patients. Consanguinity plays no role, except one homozygous OTX2 case with possible modifiers (Catania 2019, **PMID 30773800**, title only).
- **Carrier frequency:** not applicable for this dominant condition.
- **Sex ratio:** no sex bias is expected or reported.

---

## 10. Diagnostics

- **Clinical and imaging work-up:**
  - Ophthalmic examination, ocular ultrasound and ERG. In the retinal phenotype, ERG shows electronegative or subnormal responses (PMID 19956411) or generalized photoreceptor dysfunction (PMID 25293953).
  - Brain and pituitary MRI, looking for anterior pituitary hypoplasia, ectopic posterior pituitary, absent stalk, optic nerve or chiasm hypoplasia, and Chiari malformation (PMID 18854396, 20396904).
  - Endocrine testing: GH stimulation (peak GH 3.1 and 9.7 µg/L, IGF-I 37 ng/mL in PMID 18628516), plus TSH/fT4, ACTH/cortisol, gonadotropins and glucose.
- **Genetic testing:**
  - Use a multigene A/M panel, or exome/genome sequencing, **together with CNV detection** (QMPSF/MLPA/CMA), because whole-gene deletions make up a large share. Chassaing 2014 found 2 OTX2 deletions among 5 OTX2-positive patients, and Wyatt 2008 found 2 whole-gene deletions (PMID 18781617).
  - Overall A/M yield is about 21% (32/150, Chassaing 2014) and about 11% by WES after SOX2/FOXE3-negative screening (PMID 26130484).
  - Test parents, including looking for low-level mosaicism (PMID 15846561, 20486942).
  - Panels: Genomics England PanelApp lists OTX2 on its retinal disorders panel (https://panelapp.genomicsengland.co.uk/panels/307/gene/OTX2), and PanelApp Australia also lists it.
  - Ashkenazi-Hoffnung recommends OTX2 testing in GHD with ocular malformation when PROP1/POU1F1/HESX1/LHX4 are negative (PMID 20396904).
  - Not relevant: mtDNA testing, repeat-expansion testing and omics-based diagnostics.
- **Differential diagnosis:**
  - SOX2 anophthalmia syndrome (MCOPS3), which also has pituitary involvement
  - RAX, VSX2, FOXE3 and PAX6 microphthalmia
  - BMP4 (MCOPS6)
  - Septo-optic dysplasia (HESX1, SOX2/SOX3)
  - CHARGE syndrome (CHD7)
  - Other LCA genes
  - Environmental causes such as fetal alcohol, congenital rubella or toxoplasmosis (general A/M knowledge, not retrieved here)
- **Screening:** no newborn screening exists. Prenatal ultrasound or targeted NGS can detect cases; one de novo variant was followed by prenatal diagnosis (**PMID 34791963**, title only), and a fetal OTX2 case was reported in 2025 (**PMID 41070657**, title only).

---

## 11. Outcome and Prognosis

- **Survival:** no mortality data exist. Life expectancy is presumed normal for isolated A/M (not sourced). Undiagnosed CPHD (hypoglycaemia, adrenal insufficiency) is the main preventable risk to life (inferred from PMID 18728160). Otocephaly is usually perinatal-lethal (general; PMID 22577225 describes the phenotype).
- **Morbidity:** blindness (bilateral cases), facial asymmetry or socket hypoplasia, short stature, hypogonadism, and developmental or intellectual disability in a subset.
- **Prognostic factors:**
  - Variant position: proximal truncations are more severe in mice (PMID 33950863), and pituitary anomalies are associated with variants in the second half of the protein (PMID 20486942).
  - Deletion size: contiguous gene effects (BMP4) add to severity.
  - Severity cannot be predicted reliably within a family (PMID 28388256).
- **QoL instruments:** none have been validated for this disease. No data found.

---

## 12. Treatment

There is no disease-modifying therapy. Management is supportive and multidisciplinary.

| Intervention | Indication | Evidence | Suggested NCIT term |
|---|---|---|---|
| Recombinant human GH (somatropin) | GHD/short stature | Standard; used in reported cases (PMID 18628516, 20396904) | Somatropin (NCIT C1355 – verify); Hormone Replacement Therapy (NCIT C15445 – verify) |
| Levothyroxine, hydrocortisone, sex-steroid replacement | CPHD | Standard endocrine care (PMID 18728160) | Hormone Therapy |
| Neonatal glucose management | Hypoglycaemia | — | Supportive Care (NCIT C15292) |
| Serial acrylic conformers, then custom ocular prosthesis | Orbital/socket expansion in A/M | Case series: good expansion with conformers alone, 24 eyes/18 patients (Watanabe 2022 via search); NEI guidance | Ocular Prosthesis (verify) |
| Surgical orbital expansion: dermis-fat graft, hydrogel or inflatable expanders | Severe socket hypoplasia | Reviews (PMC2892132; Clin Ophthalmol 2021) | Surgical Procedure (NCIT C15329) |
| Low-vision services, early intervention, educational support, developmental therapy | Visual impairment/DD | Standard of care | Rehabilitation Therapy |

- **Pharmacogenomics:** not applicable.
- **Gene, cell and RNA therapy:** none in clinical trials. An iPSC line from an OTX2 c.259G>A patient exists for research (Zhang 2024, **PMID 38852423**, title only). Patient iPSC organoids were rescued by gene correction (PMID 31845906), which is preclinical evidence only.
- **ClinicalTrials.gov:** no OTX2-specific trials were identified. The registry was not searched directly.

---

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counseling:** recurrence risk depends heavily on parental mosaicism and reduced penetrance. Both "have implications for genetic counseling" (PMID 15846561), and careful parental examination and testing is emphasised (PMID 20486942). Affected individuals have up to a 50% transmission risk, with variable expressivity.
- **Reproductive options:** prenatal diagnosis and PGT are possible once the familial variant is known (PMID 34791963).
- **Tertiary prevention:** early endocrine surveillance to prevent hypoglycaemic or adrenal crises, and early conformer therapy to prevent orbital hypoplasia.
- **Not applicable:** vaccines, prophylaxis and public-health measures.

---

## 14. Other Species / Natural Disease

- **Orthologs:** mouse *Otx2* (MGI:97451; NCBI Gene 18424), zebrafish *otx2b/otx2a*, chick and Drosophila *otd*. The ortholog IDs are my inference and need verification.
- **Conservation:** Otx1 can largely substitute for Otx2 (Suda 1999, **PMID 9895322**: "most Otx2 functions were replaceable by Otx1"). Human OTX2 and CRX rescue overlapping functions in the Drosophila eye (Terrell 2012, **PMID 22113834**, title only).
- **Naturally occurring disease:** no OMIA entry for OTX2 microphthalmia was found. No breed associations were found. There is no zoonotic relevance.

---

## 15. Model Organisms

| Model | Phenotype and how well it matches human disease | PMID |
|---|---|---|
| *Otx2*−/− null mouse (lacZ knock-in) | Lacks forebrain and midbrain; embryonic lethal. Shows the requirement for anterior neuroectoderm | 7588062; 7590242 |
| *Otx2*+/− mouse | Otocephaly; eye defects that depend on background. MGI reports eye defects in about 53% of B6-crossed mutants (https://informatics.jax.org/allele/allgenoviews/MGI:1857543). Good model of human variable penetrance | 7590242; Hide 2002 |
| Graded-allele series (GFP, AA alleles) | Dose-dependent microphthalmia; progressive cone and bipolar cell loss | 24234651 |
| Retina conditional KO | Photoreceptors become amacrine-like cells; no pineal gland | 14625556 |
| Adult inducible KO | RPE dystrophy and photoreceptor degeneration; models pattern dystrophy | 20657788 |
| Neural-ectoderm conditional KO (Cre lines) | Posterior lobe and stalk hypoplasia, anterior lobe hypoplasia, loss of FGF signaling; models ectopic posterior pituitary/CPHD | 25315894 |
| C-terminal truncation knock-in mice | Truncations proximal to aa 219 cause anophthalmia | 33950863 |
| Otx2 haploinsufficiency (fertility) | Subfertility via the GnRH axis | 30261489; 23811236 (titles) |
| Zebrafish *otx2* morphants/genetics | Craniofacial interactions with *pgap1/prrx1/msx1*; photoreceptor differentiation | 22577225; 25999792 |
| Human iPSC pituitary organoids (patient line, isogenic correction) | Progenitor apoptosis; hormone-cell defect rescued by correction | 31845906 |

**Model limitations.** Mouse heterozygote phenotypes depend strongly on strain. In mice, otocephaly dominates over the isolated A/M seen in most human patients. Mice do not model human-specific endocrine dosage thresholds well.

**Resources:** MGI (Otx2 alleles), IMSR, ZFIN, and Cellosaurus (LEIi019-A iPSC line, PMID 38852423).

---

### Evidence-type summary
- **Human clinical:** PMIDs 15846561, 18781617, 20486942, 18628516, 18728160, 18854396, 20396904, 19956411, 28388256, 25293953, 22577225, 33950863, 26130484, 20494911, 22204637.
- **Model organism:** PMIDs 7588062, 7590242, 9895322, 14625556, 20657788, 24234651, 25315894, 18692473.
- **In vitro / iPSC:** PMIDs 18628516, 18854396, 31845906.

### Gaps
- Not retrieved: PMIDs for Martinez-Morales 2001, Hide 2002 and Chassaing 2014.
- Not retrieved: direct UniProt and HGNC records, the MedlinePlus page, Orphanet prevalence, ClinVar variant counts and ClinicalTrials.gov searches.
- Not found: QoL data or natural-history registries.
- Entries marked "title only" were taken from PubMed esummary without reading the abstract.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 43 |
| Resolved | 42 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 42 |
| On topic | 32 |
| Off topic | 0 |

42 of 43 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 7 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 5 |
| Terms whose name is worth a second look | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0111806` (1 mention) - the report calls it "DOID"; DOID calls it **syndromic microphthalmia 5**
- `HP:0001998` (1 mention) - the report calls it "Laboratory"; HP calls it **Neonatal hypoglycemia**
- `HP:0002308` (1 mention) - the report calls it "Imaging"; HP calls it **Chiari malformation**
- `HP:0011003` (1 mention) - the report calls it "Sign"; HP calls it **High myopia**
- `UBERON:0000970` (1 mention) - the report calls it "Primary organs:** eye"; UBERON calls it **eye**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0000007` (1 mention) - the report calls it "Secondary organs:** pituitary gland"; UBERON calls it **pituitary gland**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `ORPHA:178364` - called "ORDO_178364", "Syndromic microphthalmia type 5"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`.