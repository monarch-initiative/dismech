---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T01:54:00.495455'
end_time: '2026-12-05T01:57:54.213737'
duration_seconds: 233.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hypomyelinating Leukodystrophy 22
  mondo_id: MONDO:0025701
  category: Mendelian
  causal_genes: CLDN11
  omim_id: OMIM:619328
  synonyms: HLD22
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
  web_search_requests: 11
  num_turns: 17
  total_cost_usd: 0.874212405
  session_id: 3333b452-016d-45dc-a644-4dd3878ecbc3
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 28
  retrieval_calls: 26
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:33313762
  - PMID:42448642
  relevance_assessed: 13
  on_topic: 7
  off_topic: 4
  off_topic_references:
  - PMID:19047465
  - PMID:15306639
  - DOI:10.1523/jneurosci.1640-04.2004
  - PMC:PMC2592840
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 2
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 0
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0025701
    reported_labels:
    - MONDO
    ontology_label: leukodystrophy, hypomyelinating, 22
  - term_id: DOID:0070402
    reported_labels:
    - DOID
    ontology_label: hypomyelinating leukodystrophy 22
  unresolvable_prefixes:
  - OMIM
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hypomyelinating Leukodystrophy 22
- **MONDO ID:** MONDO:0025701 (if available)
- **Causal gene(s):** CLDN11
- **OMIM:** OMIM:619328
- **Synonyms:** HLD22
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hypomyelinating Leukodystrophy 22** covering all of the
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

Still gathering sources: I've confirmed the original 2021 stop-loss paper and found a 2026 recessive start-loss case. Next I'm pulling the abstracts and PMIDs.

# Hypomyelinating Leukodystrophy 22 (HLD22; CLDN11): research report

**Scope.** This report covers HLD22 as defined by MONDO:0025701 and OMIM:619328. The causal gene is **CLDN11** (claudin-11, also called oligodendrocyte-specific protein, OSP), located at 3q26.2, NCBI Gene ID 5010 ([MedGen C5543406](https://www.ncbi.nlm.nih.gov/medgen/C5543406)). All three identifiers belong to the same disorder, so no other gene had to be ruled out.

**Limits of what I could retrieve.**
- PubMed's site and API were blocked in this session. I confirmed PMIDs only through PMC pages and search results, and I give each PMID's verification status where it is used.
- Ontology IDs (HPO, GO, CL, UBERON, NCIT, CHEBI, Orphanet, ICD) were **not looked up**. Terms are given as labels only, and the IDs need to be checked in the ontology browsers.
- The published evidence is small: three patients with dominant variants (2021) and one patient with a recessive variant (2026).

---

## 1. Disease information

**Overview.** OMIM, as quoted in MedGen, defines the disorder as follows: "Hypomyelinating leukodystrophy-22 (HLD22) is a neurologic disorder characterized by global developmental delay with mildly impaired intellectual development." The definition continues with marked motor impairment, dysarthria, spasticity, nystagmus, hypermetropia and astigmatism ([MedGen C5543406](https://www.ncbi.nlm.nih.gov/medgen/C5543406)).

The founding paper is Riedhammer KM et al., "De novo stop-loss variants in CLDN11 cause hypomyelinating leukodystrophy," *Brain* 2021;144(2):411–419, doi:10.1093/brain/awaa410, **PMID 33313762** ([PMC7940174](https://pmc.ncbi.nlm.nih.gov/articles/PMC7940174)). A corrigendum appeared in *Brain* 2021;144(5):e48.

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0025701 | Confirmed on MedGen |
| OMIM | 619328 | |
| MedGen / UMLS | C5543406 (UID 1787833) | |
| DOID | DOID:0070402 | Seen in a search result only, not verified |
| KEGG | H00679 (hypomyelinating leukodystrophy group) | [KEGG](https://www.kegg.jp/entry/H00679) |
| Orphanet | None specific found | MedGen lists no Orphanet ID |
| ICD-10 / ICD-11 / MeSH | No disease-specific codes | Leukodystrophy group codes would apply; not looked up |

**Synonyms.** HLD22; Leukodystrophy, hypomyelinating, 22; CLDN11-related hypomyelinating leukodystrophy ([BCCHR study page](https://bcchr.ca/biochemical-genetics/projects/hld22-study)).

**Evidence base.** All information comes from individual case reports (three patients plus one), summarized in aggregate resources (OMIM, MedGen, PhenomeGene). There is no EHR or registry data.

## 2. Etiology

**Causal factors.** The disease is genetic. Two allelic mechanisms have been reported.

1. **Autosomal dominant, de novo stop-loss variants.**
   - The variants are NM_005602.5:c.622T>C p.(\*208Glnext\*39) in two patients and c.622T>G p.(\*208Gluext\*39) in one patient. All arose de novo (PMID 33313762).
   - Abstract: "stop-loss variants c.622T>C, p.(*208Glnext*39) in two individuals and c.622T>G, p.(*208Gluext*39) in one individual" (PMID 33313762).
2. **Autosomal recessive, biallelic start-loss variant.**
   - A homozygous c.1A>G p.(Met1Val) variant was found in one child of consanguineous parents. Acquaviva F et al., *Clin Genet* 2026;110(4):508–512, doi:10.1111/cge.70212, **PMID 42448642** ([PMC13533868](https://pmc.ncbi.nlm.nih.gov/articles/PMC13533868/)).
   - Abstract: "This case supports an autosomal recessive mechanism of CLDN11-related disease."

**Risk factors.**
- Genetic: the variants above. For recessive transmission, parental consanguinity is a factor; the recessive patient had about 95.8 Mb of loss of heterozygosity on SNP array (PMID 42448642).
- Environmental: none described.

**Protective factors and gene–environment interactions.** None reported. This is not applicable to a monogenic disorder of this kind, as far as current data show.

## 3. Phenotypes

**Data from the Riedhammer series (n = 3; PMID 33313762)**

| Phenotype (suggested HPO label) | Frequency | Onset / course |
|---|---|---|
| Global developmental delay, especially motor | 3/3 | Infancy (4–11 months) |
| Spasticity, lower-limb hypertonia, pyramidal signs | 3/3 | Onset 4–11 months; one child lost walking at 5.5 years |
| Axial (truncal) hypotonia | 2/3 explicitly reported | Infancy |
| Delayed ability to walk / unable to walk | 3/3 severely affected | Two walked only a few metres; one never walked |
| Dysarthria, severe | 3/3 | Speech limited to simple sentences of up to about 6 words |
| Delayed articulatory and language development | 3/3 | |
| Borderline intellectual disability | 3/3 | Cognition in the low-normal range; not formally tested; "intellectual disability seems to be mild at most" |
| Nystagmus | 3/3 | |
| Hypermetropia | 3/3 | +2.0 to +4.5 dioptres |
| Astigmatism | 2/3 or more | |
| Strabismus (esotropia or exotropia) | 3/3 | Two required surgery |
| Seizure | 1/3 | Single seizure at age 3 |
| Abnormal somatosensory evoked potentials | 1/1 tested | |
| CNS hypomyelination | 3/3 | Slow gain in myelination over time |
| Cerebral atrophy (telencephalon) | 1/3 on follow-up | |

- Hearing was normal in all three patients, and no internal organs were involved (PMID 33313762).
- Abstract quote on hypermetropia: "all individuals had hypermetropia which has not been described in any other hypomyelinating leukodystrophy" (PMID 33313762).

**Other HPO terms listed by MedGen.** Pes planus; upper limb hypertonia; extensor plantar response; lower limb hyperreflexia; delayed ability to sit; flexion contracture; dribbling from mouth; short neck; pallor of optic disc ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5543406)).

**Recessive start-loss patient (PMID 42448642)**
- At 10 months: esotropia, absent babbling, axial hypotonia and upper-limb hypertonia.
- Motor milestones: walked at 26 months.
- At age 3: broad-based gait, poor coordination and brisk reflexes.
- Hyperopic astigmatism.
- Developmental quotient below 20, which is more severe cognitive impairment than in the dominant cases.

**Quality of life.** No EQ-5D, SF-36 or other quality-of-life data exist. The functional burden comes from inability to walk independently, severe dysarthria and visual impairment.

## 4. Genetic and molecular information

**Gene.** CLDN11 (HGNC symbol CLDN11; OMIM gene entry not retrieved). Transcript NM_005602.5; the protein is 207 amino acids.

**Variants**

| Variant | Zygosity / origin | Type | gnomAD | Classification |
|---|---|---|---|---|
| c.622T>C p.(\*208Glnext\*39) | Heterozygous, de novo (2 patients) | Stop-loss; adds a 39-residue C-terminal extension | Absent | Pathogenic per OMIM association; ClinVar status not retrieved |
| c.622T>G p.(\*208Gluext\*39) | Heterozygous, de novo (1 patient) | Stop-loss | Absent | Same as above |
| c.1A>G p.(Met1Val) | Homozygous; parents are heterozygous carriers | Start-loss | Novel | Likely pathogenic (ACMG PVS1, PM2) per the authors |

- Population data: "The gnomAD does not list any stop-loss variants in CLDN11 (in v.2.1.1, or in v.3)" (PMID 33313762).
- Origin: all variants are germline. No somatic involvement.
- CADD scores were not retrieved.

**Functional consequence**
- **Stop-loss variants:** the transcript escapes nonsense-mediated decay. Quote: "the variant c.622T>C did not lead to a loss of expression in fibroblasts" (PMID 33313762). The extended protein is predicted to carry an extra cytoplasmic alpha-helix.
  - The mechanism is proposed to be dominant (gain of function or dominant-negative), not haploinsufficiency.
  - Heterozygous *Cldn11* knockout mice are normal: "one functional copy of Cldn11 is sufficient for normal physiological function" (Gjervan et al., 2024, review cited below).
  - The review favours ER stress or toxic gain of function: "a claudin-11 loss-of-function scenario appears unlikely as the cause of HLD22, though dominant negative effects cannot be ruled out."
- **Start-loss variant:** proposed biallelic loss of function. The authors write that the protein "would lack the first N-terminal 58 amino acids" (PMID 42448642). No functional studies have been done.

**Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities. CLDN11 deletions in DECIPHER were not assessed.

**Review cited above.** Gjervan SC, Ozgoren OK, Gow A, Stockler-Ipsiroglu S, Pouladi MA, "Claudin-11 in health and disease," *Front Cell Neurosci* 2024;17:1344090, doi:10.3389/fncel.2023.1344090, [PMC10827939](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10827939/). The PMID was not verified.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. This section is not applicable.

## 6. Mechanism and pathophysiology

**Causal chain** (inferred steps are marked)

1. A de novo c.622T>C/G variant removes the stop codon. This **leads to** read-through translation and a claudin-11 protein carrying a 39-amino-acid C-terminal extension; the mRNA is stable and escapes nonsense-mediated decay (demonstrated in fibroblast RNA studies, PMID 33313762).
2. The extended cytoplasmic tail is **predicted to** perturb claudin-11's interactions with intracellular partners, its trafficking or its folding. Possible results are ER retention or stress, or dominant interference with the wild-type protein (*computational prediction and hypothesis*; PMID 33313762; Gjervan 2024).
   - **Branch, recessive form:** the homozygous start-loss variant **is predicted to cause** absent or N-terminally truncated protein, that is, loss of function (*inferred*; PMID 42448642).
3. Dysfunctional claudin-11 in oligodendrocytes **results in** defective tight junctions in the radial component of myelin and/or impaired myelin formation (*inferred for humans*). In mice, loss of claudin-11 removes the tight-junction strands of CNS myelin (Gow 1999, PMID 10612400, cited below).
4. Defective myelin tight junctions **lead to** reduced myelin series resistance and slower conduction, especially in small-diameter axons (*mouse evidence*; Devaux & Gow 2008, PMID 19047465). In patients, myelin deficiency is also seen on MRI, which indicates a myelination defect beyond the null-mouse phenotype. This points to a dominant toxic mechanism in the stop-loss form (*inferred*).
5. Hypomyelination of motor and visual pathways **results in** spasticity, motor delay, dysarthria, nystagmus and strabismus. Hypermetropia is unexplained.

**Key mouse papers**
- Gow A et al., "CNS myelin and Sertoli cell tight junction strands are absent in Osp/claudin-11 null mice," *Cell* 1999;99:649–659, PMID 10612400. The PMID comes from secondary sources.
- Devaux J & Gow A, "Tight junctions potentiate the insulative properties of small CNS myelinated axons," *J Cell Biol* 2008;183:909–921, PMID 19047465 ([PMC2592840](https://pmc.ncbi.nlm.nih.gov/articles/PMC2592840)). Null mice show "preserved myelin and axonal architecture, but as much as a 60% decrease in conduction."

**Checklist coverage**
- **Pathway:** tight-junction assembly.
- **Cellular processes:** myelination; possibly ER stress / unfolded protein response (hypothesis only).
- **Suggested GO terms (labels only):** myelination; bicellular tight junction assembly; tight junction; plasma membrane; endoplasmic reticulum.
- **Suggested cell types (CL labels):** oligodendrocyte; myelinating oligodendrocyte. Also Sertoli cell and stria vascularis basal cell, which are relevant to models only.
- **Metabolic, immune and epigenetic involvement:** none reported.
- **Omics:** fibroblast RNA-seq from patient 3 showed normal CLDN11 expression; altered ESYT1, ZNF160 and DPM1 were judged incidental (PMID 33313762). No single-cell, proteomic or other omics data exist.

## 7. Anatomical structures affected

- **Primary:** brain white matter, diffusely and supratentorially, with symmetric bilateral hypomyelination. The corpus callosum was markedly thinned in the recessive patient (PMID 42448642).
- **Secondary:** eye and visual system (refractive error, strabismus, optic disc pallor).
- **Spared:** the peripheral nervous system (nerve conduction normal), hearing, and internal organs (PMID 33313762).
- **Suggested UBERON labels:** cerebral white matter; corpus callosum; central nervous system; eye.
- **Subcellular:** myelin sheath radial component (interlamellar tight junctions).

## 8. Temporal development

- **Onset:** infancy (4–11 months), insidious, with hypotonia and then spasticity.
- **Course:**
  - Myelination improves slowly. Quote: "some progress in myelination especially involving the central and peripheral white matter" (PMID 33313762).
  - Motor function can still worsen: one child lost walking at 5.5 years, and one developed telencephalic atrophy.
  - In the recessive patient, hypomyelination was stable from 10 months to 3 years (PMID 42448642).
- **Duration:** lifelong.
- **Remission:** none.
- **Critical periods:** not defined.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant, by de novo heterozygous stop-loss variants (OMIM). An autosomal recessive form has been proposed from a single family (PMID 42448642).
- **Epidemiology:** extremely rare. Four published patients:

| Patient | Sex | Origin |
|---|---|---|
| Riedhammer 1 | Female | German |
| Riedhammer 2 | Male | Polish |
| Riedhammer 3 | Male | Canadian |
| Acquaviva | Female | Ethnicity not stated |

- The Gjervan review reports "at least three more individuals" who are unpublished.
- **Not known:** prevalence, incidence, sex ratio, founder effects.
- **Penetrance:** appears complete for the de novo variants. The heterozygous parents in the recessive family are unaffected.
- **Recurrent position:** all dominant variants fall at nucleotide c.622 (the stop codon).
- **Not reported:** germline mosaicism, anticipation.
- **Carrier frequency:** not estimable from these data.

## 10. Diagnostics

- **MRI** is the key imaging test. It shows diffuse hypomyelination with a T1/T2 discrepancy (T2 hyperintense; T1 relatively preserved). Myelination scores rose over serial scans, for example from 4 to 14 in patient 2 (PMID 33313762). MR spectroscopy was normal in the recessive case.
- **Electrophysiology:** somatosensory evoked potentials can be abnormal; nerve conduction is normal.
- **Ophthalmology:** cycloplegic refraction for hypermetropia; strabismus and nystagmus assessment. The review suggests hypermetropia as a possible distinguishing marker (Gjervan 2024).
- **Laboratory tests and biomarkers:** none specific. PLP1 is not expressed in fibroblasts (PMID 33313762).
- **Genetic testing:**
  - Trio exome or genome sequencing found all reported cases. A stop-loss variant can be missed by filters that do not prioritize this variant class.
  - Leukodystrophy panels should include CLDN11; the Genomics England white matter panel lists it ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/476/gene/CLDN11)).
  - Not relevant: chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing, unless used to exclude other diagnoses. A SNP array helped identify the loss of heterozygosity in the recessive case.
- **Differential diagnosis:** other hypomyelinating leukodystrophies, including Pelizaeus–Merzbacher disease (PLP1), POLR3-related disease, TUBB4A, GJC2, and HLD with other gene causes. HLD22 is distinguished by hypermetropia, normal hearing and relatively preserved cognition (PMID 33313762).
- **Screening:** no newborn or carrier screening exists.

## 11. Outcome and prognosis

- **Survival and life expectancy:** unknown. Follow-up is short, with the oldest patient 13 years old.
- **Function:**
  - Severe motor disability: wheelchair dependence or walking only a few metres.
  - Severe dysarthria.
  - Cognition mildly affected in the dominant form; developmental quotient below 20 in the recessive patient.
- **Complications:** contractures, strabismus requiring surgery, and rarely seizures.
- **Prognostic factors and biomarkers:** none established.

## 12. Treatment

- **Disease-specific therapy:** none. The review states that "effective treatments are currently lacking" (Gjervan 2024).
- **Supportive care** (suggested NCIT intervention concepts, labels only):
  - Physiotherapy and spasticity management.
  - Occupational and speech therapy.
  - Augmentative communication.
  - Strabismus surgery, which was done in two patients (PMID 33313762).
  - Corrective lenses.
  - Seizure management as needed.
- **Experimental (preclinical only):** the BC Children's Hospital (Pouladi lab) project aims at "Evaluation of silencing of mutant claudin-11 as a therapeutic strategy in mice and iPSCs" ([BCCHR](https://bcchr.ca/biochemical-genetics/projects/hld22-study)). Allele-specific silencing makes sense for the stop-loss form, because loss of one copy is tolerated in mice.
- **Not available:** no clinical trials or NCT numbers were found; no pharmacogenomic data exist.

## 13. Prevention

- **Primary prevention:** not applicable for de novo variants.
- **Counselling:**
  - For de novo stop-loss variants, recurrence risk is low, apart from the residual risk of germline mosaicism.
  - For the recessive form, recurrence risk is 25%.
  - Prenatal or preimplantation testing is possible once the familial variants are known.
- **Tertiary prevention:** surveillance for spasticity, contractures, refractive error and strabismus.

## 14. Other species and natural disease

- No naturally occurring disease is described in OMIA. This was not searched directly.
- *Cldn11* orthologs are conserved, but ortholog Gene IDs were not retrieved.
- There is no zoonotic or transmission relevance.

## 15. Model organisms

**Cldn11 knockout mouse (loss-of-function model)**
- Reported phenotypes:
  - Absent tight-junction strands in CNS myelin and in Sertoli cells (PMID 10612400).
  - Absent radial component of myelin, otherwise ultrastructurally normal myelin.
  - Slowed CNS conduction in small axons (PMID 19047465).
  - Hindlimb weakness.
  - Male sterility, with spermatogenesis arrested at meiosis; females are fertile (Gjervan 2024).
  - **Deafness** from a low endocochlear potential (under 30 mV) and thresholds raised by about 50 dB, with normal endolymph K⁺: Gow A et al., *J Neurosci* 2004;24:7051–7062, PMID 15306639, and Kitajiri S et al., *J Cell Sci* 2004;117:5087–5096 (PMID not verified).
- **Limitations as a model of human HLD22:**
  - Null mice lack the overt hypomyelination seen in patients.
  - Patients with the dominant variants have normal hearing, whereas null mice are deaf.
  - Heterozygous null mice are normal.
  - This suggests the human stop-loss disease is not simple loss of function.
- The MGI allele record is [MGI:2181029](https://www.informatics.jax.org/allele/MGI:2181029).

**Knock-in mouse.** A mutant claudin-11 knock-in ("mcKI") mouse with the patient variant is in development (BCCHR). No phenotype has been published.

**iPSC line.** A patient-derived iPSC line carrying the CLDN11 stop-loss variant has been published: Ozgoren et al., *Stem Cell Res* 2023;71:103174 ([hPSCreg](https://hpscreg.eu/browse/publication/4050)). It is suited to studying oligodendrocyte differentiation and testing allele-specific silencing.

---

### Sources
- Riedhammer et al., *Brain* 2021, PMID 33313762: https://pmc.ncbi.nlm.nih.gov/articles/PMC7940174
- Acquaviva et al., *Clin Genet* 2026, PMID 42448642: https://pmc.ncbi.nlm.nih.gov/articles/PMC13533868/
- MedGen C5543406: https://www.ncbi.nlm.nih.gov/medgen/C5543406
- Gjervan et al., *Front Cell Neurosci* 2024: https://www.frontiersin.org/articles/10.3389/fncel.2023.1344090/full
- Devaux & Gow, *J Cell Biol* 2008, PMID 19047465: https://pmc.ncbi.nlm.nih.gov/articles/PMC2592840
- Gow et al., *J Neurosci* 2004 (deafness), PMID 15306639: https://doi.org/10.1523/jneurosci.1640-04.2004
- Gow et al., *Cell* 1999, PMID 10612400: https://en.wikipedia.org/wiki/CLDN11 (secondary source for the PMID)
- BCCHR HLD22 study: https://bcchr.ca/biochemical-genetics/projects/hld22-study
- PhenomeGene CLDN11: https://humandiseasegenes.nl/cldn11/professionals
- Ozgoren et al., *Stem Cell Res* 2023 (iPSC line): https://hpscreg.eu/browse/publication/4050
- Genomics England PanelApp: https://panelapp.genomicsengland.co.uk/panels/476/gene/CLDN11
- KEGG H00679: https://www.kegg.jp/entry/H00679
- MGI allele MGI:2181029: https://www.informatics.jax.org/allele/MGI:2181029

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 4 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:33313762` *(abstract only)*: "all individuals had hypermetropia which has not been described in any other hypomyelinating leukodystrophy"
  - closest text in source: "Here, we report de novo stop-loss variants in the gene encoding claudin-11, CLDN11, in three unrelated individuals presenting with an early-onset spastic movement disorder, expressive speech disorder and eye abnormalities including hypermetropia"
- `PMID:33313762` *(abstract only)*: "The gnomAD does not list any stop-loss variants in CLDN11 (in v.2.1.1, or in v.3)"
  - closest text in source: "Here, we report de novo stop-loss variants in the gene encoding claudin-11, CLDN11, in three unrelated individuals presenting with an early-onset spastic movement disorder, expressive speech disorder and eye abnormalities including hypermetropia"
- `PMID:42448642` *(abstract only)*: "would lack the first N-terminal 58 amino acids"
  - Text part not found as substring: 'would lack the first N-terminal 58 amino acids' (note: only abstract available for PMID:42448642, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:19047465` (4 mentions) - Tight junctions potentiate the insulative properties of small CNS myelinated axons.
  - shared terms: function, form
- `PMID:15306639` (2 mentions) - Deafness in Claudin 11-null mice reveals the critical contribution of basal cell tight junctions to stria vascularis function.
  - shared terms: normal, function
- `DOI:10.1523/jneurosci.1640-04.2004` (2 mentions) - Deafness in Claudin 11 -Null Mice Reveals the Critical Contribution of Basal Cell Tight Junctions to Stria Vascularis Function
  - shared terms: normal, function
- `PMC:PMC2592840` (4 mentions) - Tight junctions potentiate the insulative properties of small CNS myelinated axons.
  - shared terms: function, form

Weighed against this report's own most characteristic terms: `patient`, `recessive`, `variant`, `stop-loss`, `cldn11`, `dominant`, `gjervan`, `strabismus`, `normal`, `novo`, `disease`, `hld22`, `loss`, `hypomyelination`, `spasticity`, `claudin-11`, `gene`, `function`, `motor`, `form`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 2 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0025701` (2 mentions) - the report calls it "MONDO"; MONDO calls it **leukodystrophy, hypomyelinating, 22**
- `DOID:0070402` (1 mention) - the report calls it "DOID"; DOID calls it **hypomyelinating leukodystrophy 22**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `MGI`.