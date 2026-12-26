---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:32:43.711731'
end_time: '2026-12-24T08:40:35.541917'
duration_seconds: 471.83
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder With Impaired Language And Dysmorphic
    Facies
  mondo_id: MONDO:0032851
  category: Mendelian
  causal_genes: DDX6
  omim_id: OMIM:618653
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
  web_search_requests: 6
  num_turns: 26
  total_cost_usd: 1.674219075
  session_id: dcb6c0d6-fd21-4100-bb08-e1e3b7aefd6d
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Read
  tool_calls: 89
  retrieval_calls: 84
  assistant_text_blocks: 11
citation_count: 10
reference_validation:
  total_references: 3
  verified: 3
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 3
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 24
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: GO:0000932
    reported_labels:
    - P-body
    - Subcellular compartments involved:** cytoplasmic P-body
    - Subcellular level:** cytoplasmic P-body
    ontology_label: P-body
  not_configured: 2
  not_configured_terms:
  - OMIM:618653
  - RHEA:13065
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder With Impaired Language And Dysmorphic Facies
- **MONDO ID:** MONDO:0032851 (if available)
- **Causal gene(s):** DDX6
- **OMIM:** OMIM:618653
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder With Impaired Language And Dysmorphic Facies** covering all of the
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

I'll research this disease. Let me start by loading the search tools and running initial queries.

Let me fetch the primary paper full text and key database entries.

PMC blocked the bot. Let me try Europe PMC full text and the HPO/OMIM sources.

I'll run these separately.

Bash curl needs approval. Let me use fetch agents pointed at alternative hosts.

Good progress from MedGen. Let me check the proxy README and try more sources for the full text and HPO IDs.

Several hosts are proxy-blocked, but OLS4 (EBI) and NCBI MedGen work. Let me get HPO term IDs via OLS4 and DDX6 gene info via NCBI, plus the full abstract via search.

I have strong coverage. Let me get GO/CL/UBERON term IDs and DDX6 protein function via EBI resources.

Let me get the P-body GO cellular-component ID, which the earlier query missed.

I have enough for a thorough report. Let me run two final searches to cover model organisms and management.

I have gathered enough from primary and authoritative sources. Note that several key resources (OMIM full entry, PMC/Europe PMC full text, HPO/Monarch APIs, GeneCards, Orphanet) were blocked by the fetch proxy, so some sections rest on the Balak et al. 2019 abstract (via PubMed/search), the NCBI MedGen record, UniProt, and EBI OLS4 rather than the primary full text. Gaps are flagged in-line. Here is the report.

---

# Research Report: Intellectual Developmental Disorder With Impaired Language And Dysmorphic Facies (IDDILF)

**Scope note / interpretation:** This report covers the autosomal dominant neurodevelopmental disorder **IDDILF** (MONDO:0032851; OMIM:618653) caused by heterozygous de novo missense variants in the **DDX6** gene (DEAD-box RNA helicase 6; HGNC:2747). The disease name is descriptive rather than a serial number, and both the OMIM phenotype number (618653) and the causal gene (DDX6, gene MIM 600326) in the template are mutually consistent across every record retrieved. This is an ultra-rare disorder defined by a single primary report (Balak et al., 2019). Because that report's full text and the OMIM clinical synopsis were not retrievable in this session (proxy/bot blocks), phenotype-frequency and some molecular details are drawn from the paper's abstract (PubMed/search), the NCBI MedGen HPO-derived feature list, and the UniProt curated record. Where I could not retrieve support, I say so rather than fill from memory.

**Evidence-source legend:** [human-clinical], [in-vitro], [computational/curated-DB], [model-organism].

---

## 1. Disease Information

**Overview.** IDDILF is a Mendelian autosomal dominant neurodevelopmental syndrome caused by de novo missense variants in **DDX6**, a DEAD-box ATP-dependent RNA helicase that is essential for the assembly of cytoplasmic processing bodies (P-bodies). It is characterized by global developmental delay apparent from infancy, intellectual disability, impaired/delayed language development, and a recognizable pattern of dysmorphic facial features, with variable additional involvement of feeding, cardiac, genitourinary, and skeletal systems [human-clinical; curated-DB]. The OMIM summary (as paraphrased in NCBI MedGen) describes "global developmental delay apparent from infancy, impaired language development, and dysmorphic facial features … [including] hypertelorism, epicanthal folds, and abnormal palpebral fissures. Some patients also have feeding difficulties, mild cardiac or genitourinary defects, and distal skeletal anomalies" (summary attributed to Balak et al., 2019) — source: NCBI MedGen C5231444 (https://www.ncbi.nlm.nih.gov/medgen/C5231444).

**Key identifiers** (retrieved from NCBI MedGen and EBI OLS4/MONDO records):
- **MONDO:** MONDO:0032851 (intellectual developmental disorder with impaired language and dysmorphic facies) — EBI OLS4 (https://www.ebi.ac.uk/ols4)
- **OMIM (phenotype):** 618653; **OMIM (gene):** 600326
- **MedGen UID:** 1684804; **UMLS CUI:** C5231444
- **GARD:** 0018520
- **Orphanet, ICD-10, ICD-11, MeSH, Disease Ontology (DOID):** *Not found* in the MONDO or MedGen records retrieved. The MONDO cross-reference set contained only OMIM, MedGen, UMLS, and GARD. It is likely this ultra-rare disorder has no dedicated ICD code and may lack an Orphanet entry; this could not be confirmed because Orphanet and CISMEF were proxy-blocked.

**Synonyms / alternative names:** **IDDILF** (abbreviation); "Intellectual developmental disorder with impaired language and dysmorphic facies." KEGG indexes a closely related descriptor "Intellectual developmental disorder with speech delay and dysmorphic facies" (KEGG DISEASE H02700, https://www.kegg.jp/entry/H02700). No other formal synonyms were recorded (MONDO/MedGen).

**Information provenance:** Disease-level aggregated resources (OMIM, MedGen, MONDO, UniProt) plus one primary clinical/functional cohort paper (Balak et al., 2019). It is **not** derived from large EHR cohorts; the clinical picture derives from a small set of individually described patients.

---

## 2. Etiology

**Primary cause (genetic).** Heterozygous **de novo missense variants in DDX6**. Balak et al. (2019) identified five rare de novo missense variants in five probands with intellectual disability, developmental delay, and shared dysmorphic features; all variants fall in two conserved motifs of the **RecA-2 domain** of DDX6, which is involved in RNA binding, helicase activity, and protein-partner binding (PMID 31422817; https://pubmed.ncbi.nlm.nih.gov/31422817/) [human-clinical; in-vitro].

**Genetic risk factors.** The disorder is monogenic and dominant; the pathogenic variants are the cause, not merely susceptibility loci. DDX6 is highly **constrained** against variation in population databases — a strong a-priori argument that such variants are deleterious:
- Missense constraint Z-score ≈ **3.78–3.79** (well above the ~3.09 "missense-intolerant" threshold) — gnomAD-derived values reported by Genomics England PanelApp (https://panelapp.genomicsengland.co.uk/panels/285/gene/DDX6/) and GeneBe (https://genebe.net/gene/hg38/DDX6) [computational].
- Loss-of-function intolerant: pLI reported as **1** (PanelApp); strong depletion of LoF variants (observed/expected ≈ 0.04, GeneBe) [computational].

**Environmental risk factors / protective factors / gene–environment interactions.** None established or applicable. As a de novo dominant disorder, there are no known environmental, lifestyle, dietary, occupational, or infectious contributors, and no protective alleles or GxE interactions have been reported (no data retrieved) — this is expected for a de novo Mendelian condition.

---

## 3. Phenotypes

The disorder's phenotype spectrum below is compiled from (a) the Balak et al. 2019 abstract summary and (b) the HPO-derived clinical feature list in NCBI MedGen (C5231444). **Per-phenotype frequencies (n/5) could not be retrieved** because the OMIM clinical synopsis and the paper's full text/table were blocked; features are therefore listed qualitatively (present in the cohort) unless noted. Onset is **congenital/infantile** for the core neurodevelopmental features, which are **stable/non-progressive** developmental features rather than neurodegenerative.

**Core neurodevelopmental phenotypes** [human-clinical]:
- Global developmental delay — HP:0001263 (Global developmental delay); apparent from infancy.
- Intellectual disability — HP:0001249 (Intellectual disability).
- Delayed/impaired speech and language development — HP:0000750 (Delayed speech and language development); language impairment is a defining feature of the syndrome name.
- Delayed articulatory and language development, abnormal gait, stereotyped routines/behaviors, impaired sense of smell (MedGen nervous-system features).
- CNS structural/myelination findings: Hypoplasia of the corpus callosum — HP:0002079; Delayed CNS myelination — HP:0002188.
- Tone: Axial hypotonia — HP:0008936; decreased muscle tone — HP:0001252 (Hypotonia).

**Craniofacial dysmorphism** [human-clinical] (MedGen head/neck and eye categories; emphasized in the disease name):
- Hypertelorism — HP:0000316; Telecanthus — HP:0000506; Epicanthus — HP:0000286.
- Highly arched eyebrow — HP:0002553 ("arched eyebrows").
- Narrowing of palpebral fissure, narrow forehead — HP:0000341; smooth philtrum — HP:0000319; high/byzantine arched palate.
- Low-set ears — HP:0000369; overfolded helix.
- Microcephaly — HP:0000252; frontal bossing; late fontanel closure.

**Eye:** strabismus — HP:0000486; hypermetropia; anisocoria.

**Non-CNS systemic features** (variable; MedGen) [human-clinical]:
- Digestive: feeding problem — HP:0011968 (Feeding difficulties); anteriorly placed anus.
- Cardiovascular (mild): heart murmur, patent foramen ovale, anomalous origin of right subclavian artery.
- Genitourinary (mild): cryptorchidism/undescended testicle, micropenis, hydronephrosis, vesicoureteric reflux, pelvic kidney.
- Skeletal/limb (distal anomalies): scoliosis — HP:0002650; tapering fingers; 2–3 toe syndactyly; overriding toes; tibial torsion; advanced bone age.
- Other: recurrent infections, photosensitivity, obesity, accessory nipple, inguinal hernia; prenatal oligohydramnios / single umbilical artery in some.

**Severity / progression / QoL.** Severity appears variable; the neurodevelopmental core is lifelong and static (developmental, not degenerative). Formal severity grading, standardized quality-of-life instruments (EQ-5D/SF-36/PROMIS), and per-phenotype QoL data are **not available** for this ultra-rare disorder.

**Suggested HPO anchors** for the knowledge base: HP:0001263, HP:0001249, HP:0000750, HP:0000316, HP:0000506, HP:0000286, HP:0002553, HP:0000369, HP:0000341, HP:0000319, HP:0000486, HP:0000252, HP:0002079, HP:0002188, HP:0008936, HP:0001252, HP:0011968, HP:0002650.

---

## 4. Genetic / Molecular Information

**Causal gene.** **DDX6** — "Probable ATP-dependent RNA helicase DDX6" (EC 3.6.4.13); aliases p54, DEAD box protein 6, oncogene RCK, HLR2. Identifiers (UniProt P26196 record, https://www.ebi.ac.uk/proteins/api/proteins/P26196): HGNC:2747; NCBI GeneID 1656; Ensembl ENSG00000110367; MANE Select transcript ENST00000534980 (protein ENSP00000442266); RefSeq NM_004397.6/NP_004388.2; location **11q23.3**; gene MIM 600326; protein length 483 aa [curated-DB].

**Pathogenic variants (all germline, de novo, heterozygous; all missense).** Five variants in the RecA-2 domain (Balak et al., 2019; PMID 31422817), with curated functional annotations in UniProt:
| Protein change | UniProt feature | Functional annotation |
|---|---|---|
| p.His372Arg | VAR_083368 | (disease-associated) |
| p.Arg373Gln | VAR_083369 | decreases P-body assembly; decreases interaction with LSM14A, LSM14B, EIF4ENIF1/4E-T, PATL1 |
| p.Cys390Arg | VAR_083370 | decreases P-body assembly; decreases interaction with LSM14A, LSM14B, EIF4ENIF1/4E-T |
| p.Thr391Ile | VAR_083371 | decreases P-body assembly |
| p.Thr391Pro | VAR_083372 | decreases P-body assembly |

Source: UniProt P26196 variant features [in-vitro/curated-DB]. The variants cluster in the RecA-2 (helicase C-terminal) region; UniProt domain architecture: Q motif (96–124), DEAD box motif (246–249), helicase ATP-binding domain (127–298), helicase C-terminal domain (308–468), RecA-like domain 2 (307–483), GYF-binding region (286–316), ATP-binding site (140–147). Positions 372/373 map onto helix 370–381 and 390 onto strand 384–390 (PDB 4CRW).

**Variant classification (ACMG/AMP).** Formal ClinVar classifications were not retrievable in this session. However, the gene-disease relationship is classified **Definitive** by GenCC (OMIM submission, evaluated Nov 2023; https://search.thegencc.org/genes/HGNC:2747), and the variants are de novo, recurrent at hot residues (p.Thr391 recurrent), absent from population databases, and functionally damaging — all strong ACMG pathogenic criteria (PS2, PM1, PM2, PS3-supporting) [computational inference; confirm in ClinVar].

**Allele frequency.** These specific variants are not reported in population databases (consistent with de novo origin and DDX6's strong constraint, missense Z ≈ 3.78) [computational].

**Functional consequence.** The variants act through a **loss/impairment of P-body-related function and protein-partner binding** (hypomorphic/dominant effect on a dosage-sensitive, constrained gene). Whether the mechanism is dominant-negative versus haploinsufficiency-like was not definitively resolved in the data retrieved; the paper demonstrates impaired P-body assembly and disrupted partner interactions for the tested variants [in-vitro]. Note that DDX6 is strongly LoF-intolerant yet the disease is caused by missense (not truncating) variants — suggesting specific missense effects on the RecA-2 functional surface rather than simple null alleles.

**Modifier genes, epigenetic mechanisms, chromosomal abnormalities.** No modifier genes, methylation signatures ("episignature"), or large chromosomal rearrangements are reported for IDDILF (no data retrieved). The disorder is caused by point mutations, not CNVs.

---

## 5. Environmental Information

Not applicable. No environmental, lifestyle, toxic, or infectious factors are known to cause or trigger this de novo Mendelian disorder. No data retrieved, and none expected.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A **de novo missense variant arises in the RecA-2 domain of DDX6** (p.His372Arg, p.Arg373Gln, p.Cys390Arg, p.Thr391Ile, or p.Thr391Pro) — two conserved motifs governing RNA binding, helicase activity, and protein-partner binding (PMID 31422817) [human-clinical].
2. The altered residues **lead to** impaired binding of DDX6 to its P-body/decapping partners — for p.Arg373Gln, reduced interaction with **LSM14A, LSM14B, EIF4ENIF1 (4E-T), and PATL1**; for p.Cys390Arg, reduced interaction with LSM14A, LSM14B, and 4E-T (UniProt VAR_083369/VAR_083370) [in-vitro].
3. Disrupted partner binding (and/or impaired helicase/RNA engagement) **results in** a **defect in P-body (processing body) assembly**, demonstrated in primary patient fibroblasts and model human cell lines for p.Arg373Gln and p.Cys390Arg, and in complementation assays for p.Thr391Ile and p.Thr391Pro (PMID 31422817) [in-vitro].
4. Because DDX6 within P-bodies normally coordinates **storage of translationally inactive mRNAs, translational repression, and mRNA decapping/decay**, defective P-body function **leads to** dysregulation of the post-transcriptional fate of target mRNAs ("RNA dysregulation," per the paper title) [in-vitro]. *(The precise downstream transcript set driving neurodevelopmental phenotypes is inferred rather than fully mapped in the data retrieved.)*
5. Altered mRNA storage/translational control **is proposed to** perturb gene-expression programs in the developing brain, **resulting in** abnormal neurodevelopment — manifesting clinically as developmental delay, intellectual disability, impaired language, and (through effects during embryogenesis) craniofacial, cardiac, genitourinary, and skeletal dysmorphology [inferred; human-clinical correlation].

**Branch point:** DDX6 also **blocks autophagy under nutrient-rich conditions** by repressing (degrading transcripts of) ATG-related genes (UniProt FUNCTION). Whether autophagy dysregulation contributes to the disease phenotype is not established — a plausible but unproven branch.

### Supporting detail by category

- **Molecular pathways / complexes:** DDX6 operates in the mRNA **decapping and 5′→3′ decay / translational-repression machinery** and the **CCR4-NOT deadenylation** pathway. It forms a complex with DCP1A, DCP2, EDC3, EDC4/HEDLS, and interacts with the 4E-T/CNOT1 axis (UniProt SUBUNIT; the 4E-T/DDX6/CNOT1 ternary complex is structurally characterized). Suggested GO: GO:0000932 (P-body), GO:0033962 (P-body assembly), GO:0030014 (CCR4-NOT complex), GO:0000290 (deadenylation-dependent decapping of nuclear-transcribed mRNA), GO:0000288 (nuclear-transcribed mRNA catabolic process, deadenylation-dependent decay), GO:0006402 (mRNA catabolic process), GO:0006417 (regulation of translation), GO:0035279 (miRNA-mediated gene silencing by mRNA destabilization), GO:0035278 (miRNA-mediated gene silencing by inhibition of translation).
- **Protein dysfunction:** Impaired RNA-helicase activity surface / partner-binding of the RecA-2 domain. Molecular function GO: GO:0003724 (RNA helicase activity), GO:0008186 (ATP-dependent activity, acting on RNA). Catalytic reaction: ATP + H2O → ADP + phosphate + H⁺ (RHEA:13065).
- **Cellular process:** Failure of **P-body assembly** — a liquid–liquid phase-separation/RNP-granule process (GO:0033962). DDX6 is described by UniProt as "Essential for the formation of P-bodies, cytosolic membrane-less ribonucleoprotein granules involved in RNA metabolism."
- **Subcellular compartments involved:** cytoplasmic P-body (GO:0000932), cytoplasm, cytoplasmic ribonucleoprotein granule, nucleus (imported via 4E-T piggy-back), and cytoplasmic stress granule (GO:0010494) under stress (UniProt SUBCELLULAR LOCATION).
- **Molecular profiling:** Balak et al. report transcriptomic/RNA dysregulation accompanying the P-body defect (abstract). Detailed transcriptomic/proteomic/metabolomic datasets were not retrievable here.
- **Immune/metabolic/tissue-damage mechanisms:** Not primary; no autoimmune, metabolic-enzyme-deficiency, or tissue-necrosis mechanism applies.

**Cell types / tissues (suggested):** neurons — CL:0000540 (neuron); glial cells — CL:0000125 (glial cell); developing brain — UBERON:0000955 (brain). (Cell-type-specific mechanistic data in neurons were not retrieved; involvement is inferred from the neurodevelopmental phenotype plus DDX6's ubiquitous RNA-metabolism role.)

**Comparison to related disorders:** Balak et al. place DDX6 in an emerging class of **RNA-helicase neurodevelopmental disorders alongside DDX3X and DHX30** (PMID 31422817) [human-clinical/review].

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** Central nervous system — UBERON:0000955 (brain); clinically, brain MRI findings reported include hypoplasia of the corpus callosum — UBERON:0002336 (corpus callosum) — and delayed myelination (MedGen). Cerebral cortex — UBERON:0000956 (cerebral cortex) — is the presumed substrate of intellectual/language impairment (inferred).
- **Body systems with variable involvement:** craniofacial skeleton/head (dysmorphism), cardiovascular (murmur, PFO, aberrant subclavian artery), genitourinary (cryptorchidism, hydronephrosis, reflux, pelvic kidney, micropenis), musculoskeletal/limbs (scoliosis, syndactyly, tapering fingers, tibial torsion), digestive (feeding difficulty, anteriorly placed anus).
- **Tissue/cell level:** nervous tissue (neurons CL:0000540, glia CL:0000125). DDX6 is ubiquitously expressed, so tissue specificity of the phenotype likely reflects developmental sensitivity rather than restricted expression (inferred).
- **Subcellular level:** cytoplasmic P-body (GO:0000932), cytoplasmic RNP/stress granules (GO:0010494), nucleus.
- **Lateralization:** Core features (ID, language, developmental delay) are not lateralized; some dysmorphic/structural features (e.g., cryptorchidism, aberrant right subclavian artery) can be unilateral/asymmetric. Formal lateralization data not retrieved.

---

## 8. Temporal Development

- **Onset:** Congenital / infantile — developmental delay is "apparent from infancy" (OMIM summary via MedGen); dysmorphism and congenital malformations (cardiac, GU, skeletal) are present at/before birth.
- **Pattern:** Insidious, **static (non-progressive) developmental** course — a neurodevelopmental, not neurodegenerative, disorder. There are no reported disease "stages," relapsing-remitting pattern, or progression rate; the condition is lifelong (chronic).
- **Critical period:** Embryonic/early-childhood brain development is the window of vulnerability; no intervention window for the genetic lesion is defined.

Longitudinal natural-history data are **not available** (single small cohort).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal dominant — HP:0000006 (Autosomal dominant inheritance). All reported cases arose from **de novo** heterozygous variants (PMID 31422817; MedGen). Penetrance appears complete for reported de novo carriers; expressivity is variable (range of systemic features). No genetic anticipation (not a repeat-expansion disorder), no reported germline mosaicism, no founder effect, and consanguinity plays no role (de novo dominant).
- **Carrier frequency:** Not applicable (de novo dominant; healthy carriers not expected). DDX6 is strongly LoF-intolerant (pLI ≈ 1) in gnomAD, consistent with absence of carriers in the population.
- **Epidemiology:** **Ultra-rare.** Prevalence/incidence figures are **not available**; the literature retrieved documents essentially the original cohort of **five individuals** (Balak et al., 2019), and a targeted search found no additional published cohorts in 2021–2023.
- **Demographics:** No ethnic, geographic, sex-ratio, or age-distribution predilection reported (consistent with recurrent de novo mutation). No data retrieved on sex ratio.

---

## 10. Diagnostics

- **Genetic testing is the diagnostic cornerstone.** The disorder is identified by detection of a pathogenic de novo missense variant in DDX6. In practice this is made by **exome or genome sequencing** (often trio-based to establish de novo status), which is how the original cohort was ascertained (PMID 31422817) [human-clinical]. DDX6 is included on broad **intellectual-disability / neurodevelopmental gene panels** (e.g., Genomics England PanelApp "Intellectual disability" panel, https://panelapp.genomicsengland.co.uk/panels/285/gene/DDX6/). Single-gene testing is rarely a first step given the nonspecific phenotype; chromosomal microarray/karyotype/FISH are not diagnostic (not a CNV disorder). Mitochondrial and repeat-expansion testing are not applicable.
- **Confirmation:** de novo status by parental testing; variant interpretation per ACMG/AMP (de novo PS2, functional PS3 supported by P-body assays, strong gene constraint).
- **Supportive clinical evaluation:** dysmorphology exam; brain MRI (corpus callosum hypoplasia, delayed myelination); echocardiography (PFO/murmur); renal/GU ultrasound; skeletal assessment. No specific biochemical biomarker, metabolite, or imaging signature is diagnostic.
- **Omics-based / liquid-biopsy / episignature diagnostics:** None established (no DNA-methylation episignature reported).
- **Differential diagnosis:** other RNA-helicase and P-body/translation neurodevelopmental disorders — notably **DDX3X**- and **DHX30**-related disorders (PMID 31422817) — and the broad category of syndromic intellectual disability with dysmorphism. Distinguishing feature: causal variant in DDX6.
- **Screening:** No population or newborn screening; not applicable for an ultra-rare de novo dominant condition.

---

## 11. Outcome / Prognosis

Formal survival, mortality, morbidity-index (DALY), and validated quality-of-life data are **not available** for IDDILF (no natural-history or registry study retrieved). Based on the reported phenotype:
- The condition is **not reported to be life-limiting per se**; the principal burden is lifelong intellectual disability and impaired language/communication, with variable additional morbidity from feeding difficulty and congenital cardiac/GU/skeletal anomalies [human-clinical, inferred].
- As a static developmental disorder, there is no expected neurodegeneration; outcome is dominated by the degree of cognitive/language impairment and management of structural anomalies.
- **Prognostic factors** (e.g., specific variant, severity of structural anomalies) are not formally defined given the tiny cohort. No prognostic biomarkers.

---

## 12. Treatment

**No disease-specific or disease-modifying therapy exists.** There is no pharmacotherapy, gene therapy, RNA therapy, cell therapy, or targeted therapy for IDDILF, and no clinical trials were identified (none retrieved). Management is **supportive and symptomatic**, following general practice for syndromic neurodevelopmental disorders [inferred from phenotype; no IDDILF-specific guideline retrieved]:
- Early developmental intervention; special education.
- Speech and language therapy (for the defining language impairment).
- Physical and occupational therapy (hypotonia, gait, motor delay).
- Feeding support/nutrition management for feeding difficulties.
- Surgical/medical management of congenital anomalies as indicated (e.g., cardiac monitoring for PFO/murmur, urologic management of cryptorchidism/reflux/hydronephrosis, orthopedic care for scoliosis).
- Ophthalmology (strabismus, refractive error).

Suggested NCIT clinical-intervention concepts (e.g., speech therapy, physical therapy, occupational therapy, supportive care) would apply, but specific NCIT CURIEs were not looked up in this session and are therefore not asserted here. **Pharmacogenomics and personalized/genotype-guided therapy:** none established.

---

## 13. Prevention

- **Primary prevention:** None possible for a de novo mutation; no modifiable risk factor.
- **Genetic counseling:** Appropriate after diagnosis. Recurrence risk for the parents of an affected child is low (de novo event) but not zero, owing to the theoretical possibility of parental **germline mosaicism**; **prenatal or preimplantation genetic testing** can be offered in a subsequent pregnancy once the familial variant is known [standard genetic-counseling practice; no IDDILF-specific data].
- **Secondary/tertiary prevention:** Surveillance and early management of associated anomalies (cardiac, renal/GU, orthopedic) to prevent complications.
- **Immunization / public-health / behavioral / prophylaxis measures:** Not applicable.

---

## 14. Other Species / Natural Disease

- **Taxonomy of causal gene:** human DDX6, NCBITaxon:9606 (*Homo sapiens*).
- **Orthologs (conserved DEAD-box helicase family):** budding yeast **Dhh1**, fission yeast Ste13, *Drosophila* **Me31B**, *C. elegans* **CGH-1**, vertebrate p54/DDX6/RCK (reviewed; https://pmc.ncbi.nlm.nih.gov/articles/PMC4501357 and related) [model-organism/review]. Reported sequence conservation is high (~72% identity yeast Ste13 vs Me31B; ~75% Me31B vs vertebrate p54). These orthologs share the characteristic helicase motifs and a conserved role in translational repression and P-body/mRNP-granule formation. KEGG groups them under orthology K12614 (https://www.kegg.jp/entry/K12614).
- **Natural disease in other species / veterinary relevance / zoonosis:** None — no naturally occurring animal disease equivalent (OMIA not retrieved; none expected). Not transmissible; not zoonotic.
- **Evolutionary conservation of mechanism:** The P-body/translational-repression function of this helicase family is deeply conserved from yeast to human, which is the basis for its use as a model (above).

---

## 15. Model Organisms

No **IDDILF-specific** disease model (e.g., a knock-in mouse carrying a patient variant) was identified in the retrieved literature. However, the DDX6 ortholog family is extensively studied as the core P-body/translational-repression helicase across model systems [model-organism]:
- **Yeast** (*S. cerevisiae* Dhh1): translational repressor and facilitator of P-body formation.
- **Drosophila** (Me31B): translational control of maternal mRNAs.
- **C. elegans** (CGH-1): forms Pat1/patr-1-dependent somatic P-bodies (mRNA decapping) and patr-1-independent maternal mRNA storage bodies during oogenesis.
- **Human cell models** used by Balak et al.: primary **patient fibroblasts** and model human cell lines, in which P-body-assembly defects were demonstrated for the pathogenic variants [in-vitro].

**Phenotype recapitulation / limitations:** The cellular models recapitulate the molecular phenotype (impaired P-body assembly, disrupted partner interactions, RNA dysregulation) but not the organismal neurodevelopmental/dysmorphic phenotype; the invertebrate/yeast orthologs model DDX6's conserved RNA-metabolism function rather than the human disease. Suggested model-organism resources (MGI, ZFIN, FlyBase, WormBase, SGD) would house the ortholog data; specific allele/stock identifiers were not retrieved.

---

## Key References (retrieved this session)

- **Balak C, et al.** "Rare De Novo Missense Variants in RNA Helicase DDX6 Cause Intellectual Disability and Dysmorphic Features and Lead to P-Body Defects and RNA Dysregulation." *Am J Hum Genet.* 2019;105(3):509–525. **PMID 31422817**; DOI 10.1016/j.ajhg.2019.07.010. https://pubmed.ncbi.nlm.nih.gov/31422817/
- **NCBI MedGen** C5231444 (IDDILF; MONDO:0032851; UMLS; GARD; HPO-derived feature list). https://www.ncbi.nlm.nih.gov/medgen/C5231444
- **UniProt P26196** (DDX6_HUMAN; function, subcellular location, domains, interaction partners, disease variants VAR_083368–VAR_083372). https://www.ebi.ac.uk/proteins/api/proteins/P26196
- **EBI OLS4 / MONDO:0032851** (identifiers, synonym IDDILF). https://www.ebi.ac.uk/ols4
- **GenCC** gene–disease validity ("Definitive"), HGNC:2747. https://search.thegencc.org/genes/HGNC:2747
- **Genomics England PanelApp** (DDX6, intellectual-disability panel; constraint). https://panelapp.genomicsengland.co.uk/panels/285/gene/DDX6/
- **GeneBe** (DDX6 gnomAD constraint metrics). https://genebe.net/gene/hg38/DDX6
- **KEGG DISEASE H02700** / **KEGG ORTHOLOGY K12614**. https://www.kegg.jp/entry/H02700 ; https://www.kegg.jp/entry/K12614

## Explicitly unavailable / not retrieved (flagged for completeness)

OMIM full clinical synopsis and allelic-variant table (403/blocked); Balak et al. 2019 full text and per-patient frequency table (PMC/Europe PMC/publisher blocked); HPO/Monarch machine-readable frequency annotations (proxy-blocked); ClinVar ACMG classifications; Orphanet entry and ICD-10/ICD-11/MeSH/DOID codes (not present in MONDO/MedGen records retrieved; Orphanet proxy-blocked); prevalence/incidence and natural-history/registry data; any IDDILF-specific clinical trial, treatment guideline, or animal disease model. These gaps reflect this disorder's rarity (single primary cohort) and session retrieval limits, not necessarily absence from all databases.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 3 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 3 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 25 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `GO:0000932` (3 mentions) - the report calls it "P-body", "Subcellular compartments involved:** cytoplasmic P-body", "Subcellular level:** cytoplasmic P-body"; GO calls it **P-body**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `GO:0000932` - called "P-body", "Subcellular compartments involved:** cytoplasmic P-body", "Subcellular level:** cytoplasmic P-body"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618653` (1 mention)
- `RHEA:13065` (1 mention)