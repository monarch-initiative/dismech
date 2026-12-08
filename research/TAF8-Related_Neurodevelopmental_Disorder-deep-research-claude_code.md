---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T21:50:11.024575'
end_time: '2026-12-05T21:55:09.612794'
duration_seconds: 298.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Neurodevelopmental Disorder With Severe Motor Impairment, Absent Language,
    Cerebral Hypomyelination, And Brain Atrophy
  mondo_id: MONDO:0859266
  category: Mendelian
  causal_genes: TAF8
  omim_id: OMIM:619972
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
  - claude-opus-5-5
  web_search_requests: 2
  num_turns: 14
  total_cost_usd: 1.249893435
  session_id: 3d0c942b-5b2c-439b-aeb1-06356a3abeca
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 35
  retrieval_calls: 33
  assistant_text_blocks: 3
citation_count: 14
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 14
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 96
  verified: 90
  not_found: 0
  obsolete: 0
  unverifiable: 6
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 1
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: MONDO:0859266
    reported_labels:
    - MONDO
    ontology_label: neurodevelopmental disorder with severe motor impairment, absent
      language, cerebral hypomyelination, and brain atrophy
  - term_id: HP:0001762
    reported_labels:
    - Listed in MedGen/HPO annotations (frequency not given)
    ontology_label: Talipes equinovarus
  unresolvable_prefixes:
  - EXT_ID
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Neurodevelopmental Disorder With Severe Motor Impairment, Absent Language, Cerebral Hypomyelination, And Brain Atrophy
- **MONDO ID:** MONDO:0859266 (if available)
- **Causal gene(s):** TAF8
- **OMIM:** OMIM:619972
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Neurodevelopmental Disorder With Severe Motor Impairment, Absent Language, Cerebral Hypomyelination, And Brain Atrophy** covering all of the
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

Still researching: reading the Wong et al. 2022 TAF8 paper, then I'll write the report.

## Results for the coordinator's follow-up

**Note on the PMC full text for 35361962:** The `fullTextXML` request returned HTTP 500. That is not a retryable status, so I did not retry it. The mouse Cre driver, tissue details and quantitative phenotype are therefore unknown to me. Only the abstract is confirmed.

**Note on the PMC full text for 39169228:** The first 39,913 of 52,966 characters were read verbatim and contain the case details below. The tool's summary of the remainder says it contains only references and a data statement. That conflicts with the verbatim text, so I relied on the verbatim portion only.

**Quote limit:** Quotes are kept under 125 characters and are taken from the sources as fetched. Other content is paraphrased.

### 1. PMID 39169228: "Novel fetal phenotype of TAF8 deficiency"
- **Authors (12):** Nadav G, Odeh M, Mesika A, Abarbanel Har-Tal Y, Goldfeld M, Zalatkin T, Livoff A, Khoury RJ, Sgayer I, Ben-Sira L, Kalfon L, Falik-Zaccai TC
- **Journal:** Eur J Hum Genet 33(1):24-29. Epub 2024-08-21; print January 2025.
- **DOI:** 10.1038/s41431-024-01679-8. **PMCID:** PMC11711379 (open access, CC BY).

**Families and fetuses.** Three couples from one extended Muslim Arab family in a single village. All were consanguineous: first cousins once removed, first cousins, and first and second cousins. Four affected fetuses were diagnosed across the three pregnancies. Table 1 gives the following:
- Fetus 1: diagnosed at 24w+5d, terminated at 32w. Male, 1229 g (5th percentile). Microcephaly, corpus callosum hypoplasia, delayed sulcation.
- Fetus 2: diagnosed at 19w, terminated at 21w (text says 20 weeks). Female, 275 g (<3rd percentile). Cerebellar hypoplasia. This fetus underwent autopsy and post-mortem MRI.
- Fetus 3: diagnosed at 23w+2d, terminated at 30w+3d. Male, 1175 g (14th percentile). Short corpus callosum, cerebellar hypoplasia, microcephaly, cortical atrophy.
- Fetus 4: diagnosed at 23w, terminated at 31w. Female, 1141 g (9th percentile). Microcephaly, severe brain atrophy.

**Variant.** A novel homozygous splice variant, c.45+5G>A in TAF8, predicted to affect splicing. It is listed in ClinVar as SUB13973570. Segregation analysis supported pathogenicity. Exome sequencing in two fetuses found no other loss-of-function or pathogenic variant. Quote: "TAF8 deficiency was diagnosed in four affected fetuses."

**Population.** Village screening found two carriers among 77 people (2.6%), which the authors describe as a founder variant. Quote: "There were no healthy individuals who were homozygous for this genetic variant."

**Imaging and autopsy.**
- Ultrasound: massive cerebellar atrophy or hypoplasia, microcephaly, and corpus callosum anomalies.
- Fetal MRI (two fetuses): microcephaly, small vermis, open sylvian fissures, flat pons, abnormal gyral pattern, and corpus callosum shortening.
- Autopsy of fetus 2 (20 weeks): head circumference 16 cm versus 17.2 cm expected, brain weight 24 g versus 45.5 g expected. Partial posterior corpus callosum agenesis, severe cerebellar hypoplasia, and leptomeningeal glioneuronal heterotopia on microscopy.
- Dysmorphic features: hypertelorism, wide nasal bridge, clinodactyly and hirsutism.

**Other findings.** Fibroblasts from the autopsied fetus showed markedly reduced TAF8 protein and absent TAF8 mRNA. The authors state that eight TAF8 patients had been reported before this study. In a later pregnancy, chorionic villus sampling in one couple found a non-homozygous fetus.

### 2. PMID 35361962: "Loss of TAF8 causes TFIID dysfunction and p53-mediated apoptotic neuronal cell death"
- **Authors (13):** El-Saafin F, Bergamasco MI, Chen Y, May RE, Esakky P, Hediyeh-Zadeh S, Dixon M, Wilcox S, Davis MJ, Strasser A, Smyth GK, Thomas T, Voss AK
- **Journal:** Cell Death Differ 29(5):1013-1027. Epub 2022-03-31; print May 2022.
- **DOI:** 10.1038/s41418-022-00982-5. **PMCID:** PMC9091217 (free in Europe PMC).
- **Abstract (paraphrase):** Loss of TAF8 in the developing central nervous system changes expression of many genes, though not all. Taf8 deletion causes apoptosis that is restricted to forebrain regions. Nuclear p53 is elevated, along with mRNAs of the pro-apoptotic targets Noxa, Puma and Bax. Losing p53 fully rescues the cell death, but the Taf8/p53 double-loss brains still fail to start a neuronal expression program. Taf8 loss also causes aberrant promoter transcription and splicing anomalies. The authors propose that TAF8 supports transcription directionality and co-transcriptional splicing.
- **Short quotes:** "Taf8 deletion caused apoptosis, unexpectedly restricted to forebrain regions." and "The cell death in Taf8 forebrain regions was completely rescued by additional loss of p53"
- **Not confirmed:** the Cre driver, whether the knockout is conditional, and quantitative phenotype details. These are in the full text, which I could not retrieve.

### 3. PMID 39352809 (context only)
- **Title:** "RNA polymerase II transcription initiation in holo-TFIID-depleted mouse embryonic stem cells."
- **Authors:** Hisler V, Bardot P, Detilleux D, Bernardini A, Stierle M, Sanchez EG, Richard C, Arab LH, Ehrhard C, Morlet B, Hadzhiev Y, Jung M, Le Gras S, Négroni L, Müller F, Tora L, Vincent SD
- **Journal:** Cell Rep 43(10):114791. Published 2024-10. **DOI:** 10.1016/j.celrep.2024.114791. **PMCID:** PMC11551524.
- **Paraphrase:** The study depletes TAF7 or TAF10 in mouse embryonic stem cells. Partial TFIID complexes still support TBP recruitment and Pol II transcription early on. TAF10 is needed for efficient Pol II pausing. Partial complexes cannot replace holo-TFIID over several cell divisions or during development. This study concerns TAF7 and TAF10, not TAF8.
- **Short quote:** "cannot replace holo-TFIID over several cell divisions and/or development"

### 4. GeneReviews chapter, PMID 41343687 (NBK619575)
- **Title:** "TAF8-Related Neurodevelopmental Disorder." **Authors:** Falik Zaccai TC, Mesika A. **Publisher:** University of Washington, Seattle (GeneReviews). **DOI:** none listed.
- The EXT_ID query worked, so the NBK query was not needed. The record gives first publication 2025-12-04. Its `pubYear` of 1993 is the GeneReviews series year.
- **Summary (paraphrase):** TAF8-NDD involves brain malformations, microcephaly, severe-to-profound developmental delay and often epilepsy. Features can begin in utero with growth restriction and prenatal imaging anomalies. The condition is progressive, with global cerebral and cerebellar atrophy and enlarged ventricles. Motor decline begins with infantile hypotonia and progresses to spasticity. Most affected people develop epilepsy. Short quote: "No reported affected individual has achieved the ability to sit independently, ambulate, or use verbal language skills."
- **Number of individuals:** not stated in the record. The 39169228 paper cites eight previously reported patients.
- **Founder variant or population:** not stated in the record.
- **Management (paraphrase):** Anti-seizure medication from an experienced neurologist for epilepsy. Feeding therapy, with a low threshold for gastrostomy. Standard treatment for developmental delay, spasticity, contractures, reflux and low vision. Surveillance includes growth, nutrition and aspiration checks, and a repeat brain MRI 2 to 3 years after the first. Short quote: "Standardized treatment with anti-seizure medication by an experienced neurologist for epilepsy."
- **Genetic counseling (paraphrase):** Autosomal recessive. For each sibling, the record gives a 25% chance of being affected, 50% of being a carrier, and 25% of being unaffected and not a carrier. Carrier testing and prenatal or preimplantation testing are possible.
- Differential diagnosis and the full chapter text are not in the record.

### URLs read
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39169228%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35361962%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39352809%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41343687%20AND%20SRC:MED&resultType=core&format=json
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11711379/fullTextXML (read to about 75% of the text, then truncated)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9091217/fullTextXML (HTTP 500, no content)

# TAF8-related neurodevelopmental disorder (NEDMLHB; OMIM 619972; MONDO:0859266): research report

**How I approached this:** I researched the disease defined by MONDO:0859266 and OMIM 619972. Its cause is **biallelic (autosomal recessive) pathogenic variants in *TAF8***. *TAF8* is on chromosome 6p21.1 (HGNC:17300; OMIM gene 609514) and encodes a subunit of the general transcription factor TFIID. The literature is very small: about 8 born patients plus 4 affected fetuses.

**Sources I could read, and their limits:**
- I read the **author-accepted manuscript of Wong et al. 2022 (Brain) in full**. Quotes marked "Wong 2022" come from it.
- For the other papers I only had Europe PMC metadata and abstract paraphrases, plus part of one full text. Quotes from those sources are short.
- I could not open the PubMed, NCBI Gene, GeneReviews full text, ClinVar Miner or Orphanet pages; they were blocked or refused by the network.
- Where I have no data, the report says so.

**Main sources**

| Ref | Citation | Evidence type |
|---|---|---|
| **[W22]** | Wong KM, …, Maroofian R, Huppke P. "Mutations in TAF8 cause a neurodegenerative disorder." *Brain* 2022. **PMID 35759269**; doi:10.1093/brain/awac154. AAM: https://discovery.ucl.ac.uk/id/eprint/10153123 | Human clinical (7 patients) + patient fibroblasts |
| **[ES18]** | El-Saafin F, …, Dobyns W, Devys D, Tora L. "Homozygous TAF8 mutation in a patient with intellectual disability results in undetectable TAF8 protein, but preserved RNA polymerase II transcription." *Hum Mol Genet* 2018;27(12):2171-2186. **PMID 29648665**; PMC5985725; doi:10.1093/hmg/ddy126 | Human (1 patient), fibroblasts, mouse ESCs, blastocysts |
| **[ES22]** | El-Saafin F, …, Thomas T, Voss AK. "Loss of TAF8 causes TFIID dysfunction and p53-mediated apoptotic neuronal cell death." *Cell Death Differ* 2022;29(5):1013-1027. **PMID 35361962**; PMC9091217 | Mouse in vivo |
| **[N25]** | Nadav G, …, Falik-Zaccai TC. "Novel fetal phenotype of TAF8 deficiency." *Eur J Hum Genet* 2025;33(1):24-29 (epub 2024-08-21). **PMID 39169228**; PMC11711379 | Human fetal (4 fetuses), fibroblasts |
| **[GR25]** | Falik Zaccai TC, Mesika A. "TAF8-Related Neurodevelopmental Disorder." GeneReviews, first published 2025-12-04. **PMID 41343687**; NBK619575 | Expert review |
| **[V00]** | Voss AK, Thomas T, Petrou P, Anastassiadis K, Schöler H, Gruss P. "Taube nuss is a novel gene essential for the survival of pluripotent cells of early mouse embryos." *Development* 2000;127(24):5449-61. **PMID 11076765** | Mouse knockout |
| MedGen | C5774185 (https://www.ncbi.nlm.nih.gov/medgen/C5774185); carries the OMIM clinical synopsis text | Aggregated |
| UniProt | Q7Z7C8 (TAF8_HUMAN) | Curated protein data |

---

## 1. Disease information

**Overview.** The OMIM text, as shown in MedGen C5774185, describes the disorder this way:

> "Neurodevelopmental disorder with severe motor impairment, absent language, cerebral hypomyelination, and brain atrophy (NEDMLHB) is characterized by the onset of these features soon after birth or in early infancy. Affected individuals make almost no developmental progress, are unable to sit or walk, do not acquire speech, have poor visual fixation, and show poor overall growth associated with feeding problems. Some may have a progressive disease course, suggesting neurodegeneration. Additional more variable features include seizures, spasticity, and joint contractures. Brain imaging shows hypomyelination, thin corpus callosum, and cerebral and cerebellar atrophy (Wong et al., 2022)."

The GeneReviews summary [GR25] adds two points:
- Features can begin in utero, with growth restriction and abnormal prenatal imaging.
- The disease is progressive, with global cerebral and cerebellar atrophy.

GeneReviews quote: "No reported affected individual has achieved the ability to sit independently, ambulate, or use verbal language skills."

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859266 |
| OMIM (phenotype) | 619972 |
| OMIM (gene) | 609514 (*TAF8*) |
| MedGen / UMLS | C5774185 (MedGen UID 1823958) |
| GeneReviews | NBK619575 (PMID 41343687) |
| Orphanet | Not retrieved; I could not confirm an Orphanet-specific code |
| ICD-10 / ICD-11 | No specific code. Coded under generic headings, e.g., ICD-10 Q04.x / G31.8 / F72-F73 and ICD-11 LD9x / 8A0x. *(My suggestion, not from a retrieved source.)* |
| MeSH | No specific heading |

**Synonyms:**
- NEDMLHB
- TAF8-related neurodevelopmental disorder (TAF8-NDD) [MedGen; GR25]
- "TAF8 deficiency" [N25]

**Data provenance.** Everything here comes from individual patient reports: case series with per-patient narratives and imaging. It is then aggregated into the disease-level resources (OMIM, MedGen, GeneReviews, UniProt). There is no EHR or registry data.

---

## 2. Etiology

**Causal factor.** The disease is purely genetic. It is caused by biallelic loss-of-function or hypomorphic variants in *TAF8*. Wong 2022 concludes: "we confirm that biallelic mutations in TAF8 cause a very severe neurodevelopmental disorder characterized by almost no development, microcephaly and epilepsy." [W22]

**Genetic risk factors:**
- Homozygosity or compound heterozygosity for pathogenic *TAF8* splice variants. All variants reported so far affect splicing; see §4.
- Parental consanguinity was present in most families [W22, N25].
- A founder allele (c.45+5G>A) circulates in one Muslim Arab village in Israel, with 2 carriers found among 77 people screened (2.6%) [N25].

**Environmental risk factors.** None are known or plausible, since this is a Mendelian disorder.

**Protective factors.** None are known. Some residual TAF8 protein appears necessary for survival: complete loss of Taf8 is lethal in mouse embryos (death after E4.0) [V00, ES18]. The patients most likely survive because their variants are leaky or hypomorphic. This is inferred in [W22] and [ES18].

**Gene–environment interactions.** None described.

---

## 3. Phenotypes

**Cohort used for frequencies.** The 7 patients in Wong 2022 [W22], from 4 families: German, US-Mexican, Moroccan and Iranian.
- Sex: 4 female, 3 male.
- Ages at last examination: from about 2 years 4 months to 19 years.
- The El-Saafin 2018 patient [ES18] and the 4 fetuses [N25] are noted separately.

**Overall picture.** Wong 2022 describes it this way:
- "All were born after a normal pregnancy without dysmorphic features. The postnatal period was marked by severe feeding problems involving poor sucking and swallowing and ongoing difficulties have necessitated tube feeding. Poor growth has led to short stature and microcephaly."
- "Motor development is severely impaired in all patients, initially by axial hypotonia in infancy and later by progressive spasticity in childhood and adolescence. None of the patients have achieved sitting or walking and head control remains poor. All patients show severe intellectual disability with no language development and poor visual fixation. Except for the youngest patient, all developed epilepsy in early childhood."

| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO |
|---|---|---|---|---|---|
| Severe/profound global developmental delay; almost no development | Sign | Neonatal / infancy | Profound; static, then regression in some | 7/7 [W22] + ES18 patient | HP:0011344 Severe global developmental delay; HP:0012736 Profound global developmental delay |
| Inability to sit or walk | Sign | Infancy | Lifelong | 7/7 | HP:0001288 Gait disturbance / HP:0002540 Inability to walk; HP:0025336 Delayed ability to sit |
| Poor head control | Sign | Infancy | Lifelong | Most (P1–P7 narratives) | HP:0032988 Persistent head lag |
| Absent speech | Sign | Infancy | Lifelong | 7/7 | HP:0001344 Absent speech |
| Severe intellectual disability | Sign | Infancy | Lifelong | 7/7 | HP:0010864 Intellectual disability, severe |
| Feeding difficulties, poor suck/swallow, dysphagia; tube feeding | Symptom/sign | Neonatal | Persistent | 7/7 | HP:0011968 Feeding difficulties; HP:0002033 Poor suck; HP:0002015 Dysphagia |
| Gastroesophageal reflux | Sign | Infancy | Persistent | ≥2/7 (P3, P4) | HP:0002020 |
| Postnatal / progressive microcephaly | Sign | Infancy (normal head size at birth in P1: 34.5 cm) | Progressive | ~6/7 explicit (P1, P2, P4–P7); also mild microcephaly in ES18 patient | HP:0005484 Postnatal microcephaly; HP:0000253 Progressive microcephaly |
| Growth retardation, short stature, underweight | Sign | Infancy | Persistent | ~6/7 | HP:0001510 Growth delay; HP:0004322 Short stature; HP:0004325 Decreased body weight |
| Axial hypotonia (infancy) | Sign | Neonatal / infancy | Later replaced by spasticity | ≥4/7 (P3, P4, P5 explicit) | HP:0008936 Axial hypotonia |
| Spasticity, progressive (limbs) | Sign | Childhood | Progressive | ≥5/7 (P1, P2, P5, P6, P7); "progressive spasticity" in GeneReviews | HP:0001257 Spasticity; HP:0002191 Progressive spasticity |
| Joint contractures | Sign | Childhood | Progressive | 1/7 (P1) | HP:0001371 Flexion contracture |
| Talipes equinovarus | Sign | — | — | Listed in MedGen/HPO annotations (frequency not given) | HP:0001762 |
| Epilepsy (generalized, tonic, focal clonic, GTC) | Sign | Neonatal (40–50 days in P6/P7), 4 months to 5 years in others | Variable. Refractory in some; resolved by 6 years in the Moroccan brothers (P4/P5) | 6/7 (all except youngest, P3) | HP:0001250 Seizure; HP:0002197 Generalized-onset seizure; HP:0032792 Tonic seizure; HP:0002069 Bilateral tonic-clonic seizure |
| Multifocal epileptiform EEG discharges | Lab/test | Childhood | — | 1 reported (P1) | HP:0010841 Multifocal epileptiform discharges |
| Poor visual fixation / visual impairment (normal ERG and VEP in P3) | Sign | Infancy | Persistent | ≥5/7 | HP:0007010 Poor visual fixation; HP:0000505 Visual impairment |
| Dystonia with parkinsonism | Sign | Adolescence | Progressive | 1/7 (older Iranian sister) | HP:0001332 Dystonia; HP:0001300 Parkinsonism |
| Psychomotor restlessness, self-injury (finger biting), crying bouts, sleep disturbance | Behavioral | About 10 years | Episodic | 1/7 (P5) | HP:0000742 Self-mutilation; HP:0000737 Irritability; HP:0002360 Sleep abnormality |
| Neurological regression (loss of movement) | Sign | Adolescence | Progressive | ≥1/7 (P5, parent report) | HP:0002376 Developmental regression |
| Neonatal problems: jaundice, hypoxia, hypoglycemia, delayed cry, cyanosis | Sign | Neonatal | Transient | P3, P5 | HP:0000952; HP:0001998 Neonatal hypoglycemia |
| Cerebral hypomyelination | Imaging | Infancy | Persistent | 7/7 with imaging data (P3 equivocal at 4 months) | HP:0006808 Cerebral hypomyelination |
| Thin / hypoplastic corpus callosum (agenesis in ES18; short CC in fetuses) | Imaging | Prenatal / infancy | Static | ~7/7 + ES18 + fetuses | HP:0033725 Thin corpus callosum; HP:0002079 Hypoplasia of the corpus callosum; HP:0001274 Agenesis of corpus callosum |
| Enlarged lateral ventricles | Imaging | Infancy | Progressive | ≥5/7 | HP:0006956 Dilation of lateral ventricles |
| Progressive cerebral and cerebellar atrophy | Imaging | Infancy → childhood | Progressive (shown on MRI repeated 3 and 6 years apart in P1/P2) | 2/2 with serial MRI; atrophy in ≥5/7 | HP:0002059 Cerebral atrophy; HP:0001272 Cerebellar atrophy; HP:0007369 Atrophy/Degeneration affecting the cerebrum |
| Reduced NAA on MR spectroscopy (cortical grey matter) | Lab / imaging | Childhood | — | 1/1 tested (P1) | HP:0012707 Reduced brain N-acetyl aspartate level by MRS |
| Fetal: microcephaly, cerebellar hypoplasia, short/hypoplastic CC, delayed sulcation, cortical atrophy, IUGR | Prenatal imaging | 19–25 weeks' gestation | — | 4/4 fetuses [N25] | HP:0011451 Primary microcephaly; HP:0001321 Cerebellar hypoplasia; HP:0001511 Intrauterine growth retardation |
| Dysmorphism (variable): hypertelorism, wide nasal bridge, clinodactyly, hirsutism (fetuses); brachycephaly, long philtrum, tented upper lip, ptosis (MedGen HPO list) | Physical | — | — | Inconsistent; the 7 Wong patients were "without dysmorphic features" at birth | HP:0000316; HP:0000431; HP:0030084; HP:0000248; HP:0000343; HP:0010804; HP:0000508 |

**Quality of life.** No validated QoL instrument (EQ-5D, SF-36, PedsQL) has been used in this disease. The burden can be inferred from the clinical picture:
- complete dependence for all activities of daily living
- non-ambulatory, non-verbal
- tube feeding
- refractory epilepsy in some patients
- severe visual impairment
- progressive spasticity and contractures
- behavioral distress in one adolescent

---

## 4. Genetic / molecular information

**Gene: *TAF8* (TATA-box binding protein associated factor 8).** Details from UniProt Q7Z7C8:
- Aliases: TAFII43, TBN ("Protein taube nuss"), "TBP-associated factor 43 kDa".
- Identifiers: HGNC:17300; NCBI Gene 129685; Ensembl ENSG00000137413; MANE Select ENST00000372977.8 / NM_138572.3 (Wong 2022 used NM_138572.2).
- Protein: 310 aa (34.3 kDa).
- Histone-fold domain at residues 35–102, "involved in forming hexamer structure in TFIID complex".
- Nuclear localization signal at residues 294–307.
- Forms a heterodimer with TAF10 through the histone fold.
- Part of TFIID (TFIID-B module, with TAF5) and of the SMAT complex (with TAF10 and SUPT7L).
- Required for integrating TAF10 into the TAF complex.

**Pathogenic variants reported**

| Variant (NM_138572.2) | Zygosity / families | Effect | Classification | Population data | Source |
|---|---|---|---|---|---|
| **c.781-1G>A** (canonical acceptor splice site, intron 7/8 region) | Homozygous. 1 patient in ES18; 5 patients in W22 (US-Mexican family with distantly related parents; Moroccan family of first cousins; Iranian family of first cousins) | Frameshift; unstable protein; TAF8 "undetectable" in fibroblasts and in purified TFIID [ES18] | W22 calls it a "ClinVar pathogenic" variant | Recurs in Mexican-ancestry US, Moroccan and Iranian families (independent families; the haplotype was not analysed) | ES18, W22 |
| **c.45+4A>G** (intron 1 donor) | Compound heterozygous with c.489G>A; German sibs, non-consanguineous; maternal allele | Leaky splice defect. Normal transcript reduced by about 70% (qRT-PCR) | Novel in 2022; not in ClinVar or HGMD at the time | Absent from gnomAD | W22 |
| **c.489G>A** (last base of exon 5; synonymous at the DNA level but disrupts the splice donor); rs554917914 | Compound heterozygous; paternal allele | Exon 5 skipping → **p.Pro122Hisfs\*4**; exon 5+6 skipping → **p.Pro122Leufs\*98** | Novel | Rare in gnomAD (listed as a "minor" allele) | W22 |
| **c.45+5G>A** (intron 1 donor) | Homozygous; 4 fetuses, 3 consanguineous couples, one extended Muslim Arab family (Israel) | TAF8 mRNA absent and protein markedly reduced in fetal fibroblasts | Submitted to ClinVar (SUB13973570) | Founder allele; carrier rate 2/77 (2.6%) in the village | N25 |

**Key points:**
- **Variant types.** Every reported allele affects splicing: canonical splice-site, deep-donor (+4, +5) and exonic last-base variants. No missense, nonsense or CNV alleles have been reported yet.
- **Origin.** All variants are germline. Segregation was confirmed by Sanger sequencing in the parents [W22]. No somatic involvement is known.
- **Functional consequence.** Loss of function, but **hypomorphic**. Complete loss is embryonic-lethal in mice [V00], and Wong 2022 argues that patients survive on "low levels of residual TAF8 protein, that escape detection." Wong 2022 also notes that the compound heterozygous alleles "exert a less severe effect than that reported for the c.781–1G>A mutation … Nevertheless, the clinical phenotype in all seven patients is equally severe." There is no evidence of a dominant-negative or gain-of-function effect. Heterozygous carriers are unaffected.
- **Genotype–phenotype.** There is no clear correlation. The fetal-onset presentation of c.45+5G>A (absent mRNA) may be at the severe end of the spectrum [N25]; this is an inference.
- **ClinVar / ClinGen.** I could not retrieve the ClinVar list for MONDO:0859266 (the proxy refused the connection). There is no ClinGen gene-disease validity curation in the sources I checked. The gene is on the Genomics England and PanelApp Australia panels (search results only; I did not verify the ratings).
- **Modifier genes.** None known. In mouse, *Trp53* acts as a genetic modifier of neuronal death: loss of p53 rescues apoptosis but not neuronal differentiation [ES22].
- **Epigenetics.** No patient methylation or chromatin data. TAF8 is part of the promoter-recognition machinery. Mouse data show "aberrant promoter transcription and splicing anomalies" (paraphrased abstract) [ES22].
- **Chromosomal abnormalities.** None reported. *TAF8* lies at 6p21.1, and no 6p21.1 microdeletion phenotype has been attributed to it in the sources I retrieved.

---

## 5. Environmental information

None of these categories apply:
- **Environmental factors:** none known.
- **Lifestyle factors:** none known.
- **Infectious agents:** none.

The CTD has no disease-specific chemical associations; I did not query it directly.

---

## 6. Mechanism / pathophysiology

### Causal chain

1. **Biallelic *TAF8* splice variants** (germline) **result in** aberrant splicing: exon skipping or frameshift and premature stop codons, plus a reduced amount of correctly spliced mRNA. *Demonstrated* in patient fibroblasts [W22, ES18, N25].
2. The aberrant transcripts **lead to** severely reduced or undetectable TAF8 protein. No truncated protein is detected, consistent with instability or NMD. *Demonstrated* by Western blot [W22, ES18].
3. Low TAF8 **reduces** nuclear import of the TAF8–TAF10(–TAF2) cytoplasmic submodule, which **leads to** reduced nuclear TAF10 while cytoplasmic TAF10 is unchanged. *Demonstrated* in fibroblasts [W22]. Wong 2022: "we can assume that less functional TAF8-TAF10-TAF2 complex will be incorporated into the core-TFIID complex in the nucleus." The step to impaired TFIID assembly is *inferred*.
4. Defective TFIID assembly **results in** partial TAF complexes and impaired canonical TFIID. *Demonstrated* in patient cells [ES18]. In fibroblasts, though, global Pol II occupancy and transcription stay largely preserved [ES18].
   - **Branch A (non-neural tissues, e.g., fibroblasts).** The residual function is tolerated, and no overt cellular phenotype appears [ES18]. This explains why the disease is almost exclusively neurological.
   - **Branch B (neural progenitors and developing neurons).** Loss of TAF8 **leads to** widespread misregulation of gene expression, aberrant promoter (bidirectional) transcription and splicing defects. *Demonstrated in mouse brain* [ES22].
5. In the developing forebrain, TFIID dysfunction **leads to** p53 stabilization: elevated nuclear p53 and induction of *Noxa*, *Puma* and *Bax*. This **results in** apoptosis of neural cells, which is "unexpectedly restricted to forebrain regions" [ES22, mouse]. Loss of p53 completely rescues the death, but the double-mutant brain still "fail[s] to start a neuronal expression program" (paraphrased abstract). So there are two parallel effects:
   - **5a.** Apoptotic neuronal loss (p53-dependent).
   - **5b.** Failure of neuronal differentiation and gene programs (p53-independent).
6. In humans, neuronal loss and failed differentiation **lead to** prenatal and early-postnatal microcephaly, corpus callosum hypoplasia or agenesis, cerebellar hypoplasia and hypomyelination. Hypomyelination is probably secondary to axonal loss or oligodendrocyte dysfunction; this is *inferred*, and there is no direct oligodendrocyte data.
7. Ongoing neurodegeneration **results in** progressive cerebral and cerebellar atrophy, ventricular enlargement and reduced cortical tNAA on MRS. *Demonstrated* on serial MRI and MRS [W22]. Wong 2022: MRS showed "a markedly reduced tNAA peak … a sign of reduced vital neuronal tissue."
8. Clinically this **manifests as** profound developmental delay, absent speech, inability to sit or walk, poor visual fixation, epilepsy, progressive spasticity and contractures, and (in one patient) dystonia-parkinsonism. Dysphagia and poor growth are likely of central origin; this is *inferred*.

**Selective neural vulnerability.** Wong 2022 suggests "a specific vulnerability of neuronal tissue to widespread deregulation of gene expression as also seen in Rett syndrome or Cornelia de Lange syndrome." This is a hypothesis.

### Detail by checklist category

- **Molecular pathway.** RNA polymerase II transcription initiation and pre-initiation complex assembly. Relevant Reactome pathways: "RNA Polymerase II Transcription Initiation" and "RNA Polymerase II Pre-transcription Events". Also the p53-dependent apoptosis pathway (in mouse) [ES22].
- **Protein dysfunction.** Loss of function and reduced abundance. TAF8's histone fold is needed for the TAF8–TAF10 heterodimer. Its C-terminal NLS drives nuclear import of the TAF2–TAF8–TAF10 submodule. These are UniProt annotations, and Wong 2022 cites Trowitzsch et al. 2015 (*Nat Commun* 6:6011) and Soutoglou et al. 2005 (PMID 15870280).
- **Cellular processes:** neural progenitor apoptosis, failed neuronal differentiation, and possibly hypomyelination.
- **Metabolic, immune, lipid:** none described.
- **Transcriptomics:**
  - Mouse brain: widespread but selective changes in gene expression, aberrant promoter transcription and splicing anomalies [ES22].
  - Patient fibroblasts: genome-wide Pol II occupancy and pre-mRNA transcription not significantly changed [ES18].
- **Proteomics:** mass spectrometry of TFIID purified from patient cells found no TAF8 and partial TAF complexes [ES18].
- **Single-cell, spatial, CRISPR screens:** none specific to this disease.

**Suggested GO terms (biological process):**
- GO:0006367 transcription initiation at RNA polymerase II promoter
- GO:0051123 RNA polymerase II preinitiation complex assembly
- GO:0045786 negative regulation of cell cycle (p53-related)
- GO:0072332 intrinsic apoptotic signaling pathway by p53 class mediator
- GO:0051402 neuron apoptotic process
- GO:0030182 neuron differentiation
- GO:0042552 myelination
- GO:0021987 cerebral cortex development
- GO:0007420 brain development
- GO:0006606 protein import into nucleus
- GO:0008380 RNA splicing

**Suggested CL terms:**
- CL:0000540 neuron
- CL:0000047 neuronal stem cell
- CL:0011020 neural progenitor cell
- CL:0000128 oligodendrocyte
- CL:0000057 fibroblast (study material)

---

## 7. Anatomical structures affected

**Organ level.** The primary organ is the brain: UBERON:0000955 brain, within the central nervous system UBERON:0001017.
- Cerebrum / forebrain: UBERON:0001869 cerebral hemisphere; UBERON:0001890 forebrain (mouse apoptosis was forebrain-restricted).
- Cerebral cortex grey matter: UBERON:0000956.
- Cerebral white matter: UBERON:0002437. This is where the hypomyelination is.
- Corpus callosum: UBERON:0002336.
- Cerebellum: UBERON:0002037; cerebellar vermis: UBERON:0004720.
- Lateral ventricles: UBERON:0002285.
- Pons: UBERON:0000988 (flat pons on fetal MRI [N25]).

**Secondary involvement:**
- Digestive system (UBERON:0001007): dysphagia, GERD, tube feeding.
- Musculoskeletal system: contractures, talipes.
- Visual system: visual impairment with normal ERG and VEP in one patient, which suggests a cortical cause [W22]; this is inferred.
- Growth: short stature, low weight.

**Tissue and cell level:** nervous tissue (UBERON:0003714); neurons and neural progenitors; oligodendrocyte or myelin involvement is implied by imaging.

**Subcellular level:**
- GO:0005669 transcription factor TFIID complex
- GO:0005634 nucleus
- GO:0005737 cytoplasm (cytoplasmic TAF8–TAF10–TAF2 submodule)
- GO:0000123 histone acetyltransferase complex / SAGA-related SMAT complex

**Lateralization:** bilateral, diffuse and symmetric.

---

## 8. Temporal development

- **Onset.** Congenital or neonatal.
  - Feeding problems start from birth.
  - Developmental delay is evident by about 4 months.
  - Seizures start between 40 days and 5 years.
  - In the c.45+5G>A family, onset is **prenatal**, with brain anomalies visible on ultrasound at 19–25 weeks [N25].
  - Head circumference can be normal at birth, followed by postnatal microcephaly [W22].
- **Progression.** The disease is progressive and neurodegenerative:
  - Infantile hypotonia gives way to progressive spasticity.
  - Brain atrophy progresses on serial MRI, involving grey and white matter as well as the cerebellum.
  - Some patients lose movements, and one developed dystonia-parkinsonism in adolescence [W22].
  - Wong 2022: "This indicates that the TAF8-associated disorder has a neurodegenerative disease course."
  - Epilepsy can **remit**: in the Moroccan brothers seizures resolved by 6 years. In others it is refractory.
- **Duration.** Lifelong. The oldest reported patient was 19 years old.
- **Formal staging:** none exists.
- **Critical periods.** Prenatal brain development (mouse forebrain apoptosis during embryogenesis [ES22]) and infancy. There is no evidence about therapeutic windows.

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM; UniProt; GR25). Biallelic variants are required, and heterozygous parents are unaffected.
- **Epidemiology.** Ultra-rare: 8 born individuals from 5 families as of 2022 [W22, ES18], plus 4 fetuses from 3 couples [N25]. Prevalence and incidence are unknown; Orphanet data were not retrieved.
- **Penetrance:** apparently complete for biallelic splice variants.
- **Expressivity.** Fairly consistent (severe in all). The range runs from fetal-onset severe brain malformation [N25] to the Wong phenotype. The ES18 patient had "mild microcephaly, corpus callosum agenesis and poor growth" (abstract).
- **Anticipation, germline mosaicism:** not reported, and not expected.
- **Consanguinity.** Present in 4 of the 6 kindreds reported: Moroccan first cousins, Iranian first cousins, the Israeli Arab family, and the US-Mexican eighth cousins. The German family was not consanguineous.
- **Founder effects:**
  - c.45+5G>A is a founder variant in one Muslim Arab village in Israel (2.6% carrier rate) [N25].
  - c.781-1G>A recurs across Mexican, Moroccan and Iranian families. Whether this is a hotspot or an ancient founder allele has not been studied.
- **Carrier frequency in general populations:** not reported. I did not retrieve gnomAD counts.
- **Sex ratio:** 4 female : 4 male among born patients (including ES18, whose sex I did not retrieve, so 4F:3M among the Wong patients); 2 male : 2 female among the fetuses.
- **Geographic distribution:** Germany, USA (Mexican ancestry), Morocco, Iran, Israel (Arab), plus the ES18 patient (US-based investigators; ancestry not retrieved).

---

## 10. Diagnostics

- **Genetic testing is definitive.**
  - Exome or genome sequencing found every reported case: WES for patients 1–2 and 4–7, PCR-free WGS for patient 3 [W22], and exome sequencing for the fetuses [N25].
  - Multigene panels for epileptic encephalopathy, hypomyelinating leukodystrophy, microcephaly or intellectual disability may include *TAF8*; it is in Genomics England PanelApp (search result).
  - Single-gene testing or targeted variant testing suits known families and founder populations (c.45+5G>A).
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not informative, except to exclude other diagnoses.
- **RNA studies** help classify splice VUS. RT-PCR and RNA-seq on fibroblasts or blood showed exon skipping and reduced mRNA [W22, N25].
- **Protein assay (research).** Western blot of TAF8 in fibroblasts, and fractionation showing reduced nuclear TAF10 [W22].
- **Imaging:**
  - Brain MRI shows hypomyelination, a thin or hypoplastic corpus callosum, enlarged ventricles, and progressive cerebral and cerebellar atrophy.
  - MRS shows reduced tNAA in cortical grey matter.
  - GeneReviews recommends repeating the MRI 2–3 years after the first scan [GR25].
  - Prenatal ultrasound or fetal MRI can show microcephaly, cerebellar hypoplasia and a short corpus callosum [N25].
- **Electrophysiology.** EEG can show multifocal epileptiform discharges. ERG and VEP were normal in one patient [W22].
- **Metabolic laboratory tests:** no specific biomarker.
- **Clinical criteria:** no formal diagnostic criteria exist.
- **Differential diagnosis.**
  - Rett syndrome (*MECP2*). The German sisters were first diagnosed as Rett, and *MECP2* was sequenced and found negative [W22].
  - Other TFIID-opathies with overlapping microcephaly and ID [W22]: *TAF1* (X-linked ID; XDP), *TAF2* (microcephaly, thin corpus callosum, ID), *TAF6* (Alazami-Yuan syndrome), *TAF13* (ID, microcephaly), *TBP* (6q deletion; SCA17).
  - Cornelia de Lange and Angelman syndromes [W22].
  - Hypomyelinating leukodystrophies (e.g., Pelizaeus-Merzbacher, *POLR3*-related) and pontocerebellar hypoplasias. *(My suggestion, based on the imaging pattern; I did not retrieve a source.)*
- **Screening.** No newborn screening. Carrier screening and prenatal or preimplantation testing are available in known families [GR25]. Chorionic villus sampling has been used successfully in the founder family [N25].

---

## 11. Outcome / prognosis

- **Survival.** No life-expectancy data. The oldest reported living patient was 19 years old [W22]. All 4 fetal-onset pregnancies were terminated [N25].
- **Morbidity and disability.** Profound and lifelong:
  - non-ambulatory and non-verbal
  - tube feeding
  - severe visual impairment
  - progressive spasticity and contractures
  - epilepsy (refractory in some)
- **Complications:**
  - aspiration risk (GeneReviews surveillance recommends checking for it)
  - malnutrition and growth failure
  - GERD
  - contractures
  - regression
- **Recovery potential:** none. Seizures may spontaneously remit (P4/P5).
- **Prognostic factors and biomarkers:** none identified. MRS NAA could be a candidate marker of neurodegeneration; this is speculative.
- **QoL measures:** not studied.

---

## 12. Treatment

There is no disease-modifying therapy. Management is supportive [GR25].

| Intervention | Details / evidence | Suggested NCIT term |
|---|---|---|
| Antiseizure medication | Levetiracetam gave initial control in P1, followed by frequent seizures. Valproate was ineffective in P4/P5 [W22]. GeneReviews: "Standardized treatment with anti-seizure medication by an experienced neurologist." | Antiepileptic Agent (C264); Levetiracetam (C47585); Valproic Acid (C907) |
| Feeding therapy; gastrostomy (low threshold) | Tube feeding was needed in many patients [W22, GR25] | Gastrostomy (C51677); Enteral Nutrition (C15265); Nutritional Support |
| GERD management | Standard therapy [GR25] | Anti-reflux therapy |
| Spasticity and contracture management | Physical therapy, orthoses, antispasticity drugs [GR25] | Physical Therapy (C15745); Muscle Relaxant |
| Developmental therapies | PT, OT, communication and AAC support [GR25] | Occupational Therapy (C15349); Speech Therapy (C15347) |
| Low-vision services | [GR25] | Vision rehabilitation |
| Surveillance | Growth, nutrition, aspiration, seizures; MRI 2–3 years after the first [GR25] | — |

- **Pharmacogenomics:** none.
- **Gene, RNA and cell therapies.** None exist and no trials are registered. I found no NCT entries; ClinicalTrials.gov was not directly queried.
- **Conceptual therapeutic ideas:**
  - Splice-correcting antisense oligonucleotides could in principle suit leaky donor-site variants (c.45+4A>G, c.45+5G>A).
  - The p53 dependence of neuronal death in mice [ES22] points to a pathway, but loss of p53 did not restore neuronal differentiation.
  - Both ideas are speculative and untested.
- **Treatment outcomes:** no systematic data.

---

## 13. Prevention

- **Primary prevention:** genetic counseling, carrier testing in consanguineous or founder communities, and PGT-M [GR25, N25].
- **Recurrence risk** per GeneReviews: 25% affected, 50% carrier, 25% unaffected non-carrier.
- **Village screening.** In the founder village, cascade or community carrier screening found a 2.6% carrier rate. In a later pregnancy, CVS identified a fetus that was not homozygous [N25].
- **Secondary prevention.** Prenatal ultrasound or MRI can detect brain anomalies from about 19–25 weeks in severe cases [N25]. There is no newborn screening.
- **Tertiary prevention:** aspiration prevention, nutrition, seizure control, contracture prevention, and serial monitoring [GR25].
- **Not applicable:** vaccination, behavioral or environmental interventions, and prophylactic drugs.

---

## 14. Other species / natural disease

- **Naturally occurring disease.** None reported in animals. OMIA was not queried, and I am not aware of any *TAF8* entry.
- **Orthologs:**
  - Mouse *Taf8* ("Taube nuss", *Tbn*).
  - Vertebrates generally. Voss 2000 describes *Tbn* as conserved: "evolutionarily conserved," with orthologs in zebrafish, *Drosophila* and *C. elegans* according to the abstract paraphrase.
  - I could not retrieve NCBI Gene IDs for the orthologs because the NCBI pages were blocked.
- **Zoonotic or transmission aspects:** not applicable.

---

## 15. Model organisms

| Model | Type | Phenotype | Recapitulation | Source |
|---|---|---|---|---|
| Mouse *Taf8*/*Tbn* germline knockout | Knockout | Embryos implant but "fail beyond E4.0" because of apoptosis of inner cell mass cells. The protein is "essential for the survival of this important cell population" | Shows the gene is essential. Null alleles are lethal, so patients must be hypomorphic | V00 (PMID 11076765) |
| Mouse ESCs with inducible *Taf8* deletion; blastocysts | In vitro / ex vivo | Cell death and a global decrease in Pol II transcription. ESCs with low residual TAF8 survive and divide normally | Supports the idea that residual TAF8 is enough for survival | ES18 (PMID 29648665) |
| Mouse CNS-specific *Taf8* deletion (conditional; Cre driver not retrieved) | Conditional KO | Altered expression of many genes. Apoptosis "restricted to forebrain regions". Nuclear p53 and *Noxa*/*Puma*/*Bax* rise. Cell death "completely rescued by additional loss of p53", but no neuronal expression program. Aberrant promoter transcription and splicing anomalies | Reproduces neuronal loss and microcephaly-relevant mechanisms. Myelination, epilepsy and long-term progression were not assessed (as far as I could retrieve) | ES22 (PMID 35361962) |
| Patient fibroblasts (P1; c.781-1G>A patient; fetal) | Human primary cells | Reduced TAF8 mRNA and protein, greater reduction in the nucleus, reduced nuclear TAF10, partial TFIID | Molecular defect only. Wong 2022 calls fibroblasts a limitation and plans studies in iPSC-derived neural progenitors | W22, ES18, N25 |

- **Zebrafish, Drosophila, iPSC or organoid models.** No TAF8-specific models were found. Wong 2022 cites zebrafish *taf1* knockouts (>6,000 differentially expressed genes) as a model for a related TFIID disorder.
- **Model limitations:**
  - Germline nulls are lethal, so hypomorphic knock-in alleles that mimic the patient splice variants are still lacking.
  - Patient phenotypes are not reproduced in fibroblasts.
  - No model of the hypomyelination has been reported.
- **Resources:** MGI, IMPC and MMRRC. I did not query them directly.

---

### Gaps and caveats

- **Frequencies are small numbers.** Phenotype frequencies come from ≤8 born patients, so treat them as approximate.
- **No real epidemiology.** Prevalence, survival and quality-of-life data do not exist.
- **Unretrieved databases.** ClinVar entries, gnomAD frequencies, the Orphanet code, the full GeneReviews text, and the ortholog NCBI Gene IDs could not be retrieved in this session. They should be checked directly before entering them in the knowledge base.
- **Unconfirmed mouse model details.** The details of the conditional mouse model in ES22 (Cre driver, ages, myelin phenotype) are not confirmed.

### Sources
- [Wong et al. 2022, Brain (UCL AAM)](https://discovery.ucl.ac.uk/id/eprint/10153123/3/Houlden_Mutations%20in%20TAF8%20cause%20a%20neurodegenerative%20disorder_AAM.pdf) — PMID 35759269
- [MedGen C5774185](https://www.ncbi.nlm.nih.gov/medgen/C5774185)
- [UniProt Q7Z7C8](https://rest.uniprot.org/uniprotkb/Q7Z7C8.txt)
- [Europe PMC: El-Saafin 2018 (PMID 29648665)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:29648665%20AND%20SRC:MED&resultType=core&format=json)
- [Europe PMC: El-Saafin 2022 (PMID 35361962)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:35361962%20AND%20SRC:MED&resultType=core&format=json)
- [Europe PMC: Nadav 2025 (PMID 39169228; PMC11711379)](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11711379/fullTextXML)
- [Europe PMC: GeneReviews NBK619575 (PMID 41343687)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41343687%20AND%20SRC:MED&resultType=core&format=json)
- [Europe PMC: Voss 2000 (PMID 11076765)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22Taube%20nuss%22&resultType=core&format=json)
- [Genomics England PanelApp TAF8](https://panelapp.genomicsengland.co.uk/panels/402/gene/TAF8/) and [PanelApp Australia TAF8](https://panelapp-aus.org/panels/138/gene/TAF8/) (search snippets only)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 14 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 96 |
| Resolved | 90 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 6 |
| Terms whose name was checked | 3 |
| Terms named correctly | 1 |
| Terms named as a **different** term | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0859266` (4 mentions) - the report calls it "MONDO"; MONDO calls it **neurodevelopmental disorder with severe motor impairment, absent language, cerebral hypomyelination, and brain atrophy**
- `HP:0001762` (1 mention) - the report calls it "Listed in MedGen/HPO annotations (frequency not given)"; HP calls it **Talipes equinovarus**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `EXT_ID`.