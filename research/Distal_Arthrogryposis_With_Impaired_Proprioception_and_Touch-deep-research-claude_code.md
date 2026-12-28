---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-25T00:49:30.451410'
end_time: '2026-12-25T00:59:01.427387'
duration_seconds: 570.98
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: '"Distal Arthrogryposis With Impaired Proprioception and Touch"'
  mondo_id: MONDO:0014941
  category: Mendelian
  causal_genes: PIEZO2
  omim_id: OMIM:617146
  synonyms: arthrogryposis, distal, with impaired proprioception and touch; DAIPT;
    DAIPT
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
  - claude-opus-5-6
  web_search_requests: 7
  num_turns: 26
  total_cost_usd: 1.81573364
  session_id: 01996049-447a-4891-85a6-02828531a8ad
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 194
  retrieval_calls: 191
  assistant_text_blocks: 3
citation_count: 22
reference_validation:
  total_references: 50
  verified: 50
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 11
  quotes_valid: 11
  relevance_assessed: 50
  on_topic: 34
  validator_version: 0.8.0
term_validation:
  total_terms: 90
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 9
  confabulation_rate: 0.0
  labels_checked: 66
  labels_matching: 65
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014941
    reported_labels:
    - arthrogryposis, distal, with impaired proprioception and touch
    - Mondo
    ontology_label: arthrogryposis, distal, with impaired proprioception and touch
  not_configured: 3
  not_configured_terms:
  - OMIM:617146
  - MGI:1918781
  - RGD:1582973
  service_unreachable: 8
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** "Distal Arthrogryposis With Impaired Proprioception and Touch"
- **MONDO ID:** MONDO:0014941 (if available)
- **Causal gene(s):** PIEZO2
- **OMIM:** OMIM:617146
- **Synonyms:** arthrogryposis, distal, with impaired proprioception and touch; DAIPT; DAIPT
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **"Distal Arthrogryposis With Impaired Proprioception and Touch"** covering all of the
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

The shell needs approval that I can't get in a non-interactive run, so I'm switching to web search and the page-fetch tool.

All three PubMed pages loaded directly (HTTP 200), so the E-utilities fallback was not needed. I kept every hit. Searches 1 and 3 are restricted to title/abstract for PIEZO2, so each hit contains PIEZO2 in its title or abstract by query design.

**Caveats**
- **Search 1** (130 results): I received results 1-90. Rows 1-38 are verbatim page text. Rows 39-90 come from a model-extracted summary of the rest of the page, not verbatim text. Row 90's title is cut off in the source. Results 91-100 and page 2 (101-130) were not received.
- **Search 3** (73 results): all 73 received. Rows 1-37 are verbatim. Rows 38-73 are from the model-extracted summary.
- **Search 2** (8 results): all verbatim.
- Titles ending in "…" are truncated in the source text. The full title is at the PMID link on PubMed.
- Dates are as displayed on the page. Journal names are PubMed abbreviations.

**Search 1: PIEZO2[tiab] AND (arthrogryposis OR proprioception OR proprioceptive)**
Source: https://pubmed.ncbi.nlm.nih.gov/?term=PIEZO2%5Btiab%5D+AND+%28arthrogryposis+OR+proprioception+OR+proprioceptive%29&size=100

| # | PMID | Year | Journal | First author | Title |
|---|---|---|---|---|---|
| 1 | 39251883 | 2024 | Nat Rev Mol Cell Biol | Xiao B | "Mechanisms of mechanotransduction and physiological roles of PIEZO channels." |
| 2 | 34153212 | 2021 | Annu Rev Biochem | Szczot M | "The Form and Function of PIEZO2." |
| 3 | 36717101 | 2023 | Am J Physiol Cell Physiol | Savadipour A | "The role of PIEZO ion channels in the musculoskeletal system." |
| 4 | 37321223 | 2023 | Neuron | Villarino NW | "Labeling PIEZO2 activity in the peripheral nervous system." |
| 5 | 27653382 | 2016 | N Engl J Med | Chesler AT | "The Role of PIEZO2 in Human Mechanosensation." |
| 6 | 26551544 | 2015 | Nat Neurosci | Woo SH | "Piezo2 is the principal mechanotransduction channel for proprioception." |
| 7 | 29261642 | 2018 | Nature | Saotome K | "Structure of the mechanically activated ion channel Piezo1." |
| 8 | 36634173 | 2023 | Science | Ma S | "Excessive mechanotransduction in sensory neurons causes joint contractures." |
| 9 | 35689908 | 2022 | Curr Opin Neurobiol | Nagel M | "PIEZO2 ion channels in proprioception." |
| 10 | 40674812 | 2025 | Neuromuscul Disord | Akinci G | "Genetic and clinical spectrum of PIEZO2-related disorders: insights from a multicenter study of 26 patients." |
| 11 | 39147733 | 2024 | Nat Commun | Gabrielle M | "Phosphatidic acid is an endogenous negative regulator of PIEZO2 channels and mechanical sensitivity." |
| 12 | 28728817 | 2017 | Curr Top Membr | Anderson EO | "Piezo2 in Cutaneous and Proprioceptive Mechanotransduction in Vertebrates." |
| 13 | 30305456 | 2018 | Sci Transl Med | Szczot M | "PIEZO2 mediates injury-induced tactile pain in mice and humans." |
| 14 | 41925518 | 2026 | Pain | Fernández-Trillo J | "Piezo2 mediates mechanical sensitivity and injury-induced hypersensitivity in MrgprD-expressing nociceptors." |
| 15 | 37820892 | 2023 | Exp Eye Res | Zhu Y | "Differential expression of PIEZO1 and PIEZO2 mechanosensitive channels in ocular tissues implicates diverse functional roles." |
| 16 | 31166705 | 2019 | Am J Physiol Renal Physiol | Dalghi MG | "Expression and distribution of PIEZO1 in the mouse urinary tract." |
| 17 | 38456626 | 2024 | J Physiol | Hamed YMF | "PIEZO ion channels: force sensors of the interoceptive nervous system." |
| 18 | 35819364 | 2022 | J Gen Physiol | Del Rosario JS | "TMEM120A/TACAN inhibits mechanically activated PIEZO2 channels." |
| 19 | 42496149 | 2026 | Brain | Capece G | "Beyond distal arthrogryposis: refining the phenotypic landscape of PIEZO2-related disorders." |
| 20 | 35430481 | 2022 | Curr Opin Neurobiol | Wilkinson KA | "Molecular determinants of mechanosensation in the muscle spindle." |
| 21 | 42247293 | 2026 | Cell Rep | Sindoni M | "Piezo2 tension sensitivity and its modulation by alternative splicing." |
| 22 | 42636812 | 2026 | Neuron | Nickolls AR | "An inherited hypomorphic variant in PIEZO2 reveals structural features of mechanotransduction." |
| 23 | 30941898 | 2019 | Am J Med Genet A | Yamaguchi T | "PIEZO2 deficiency is a recognizable arthrogryposis syndrome: A new case and literature review." |
| 24 | 39682086 | 2024 | Cancers (Basel) | Sonkodi B | "Proton-Mediated PIEZO2 Channelopathy: Linking Oxaliplatin Treatment to Impaired Proprioception and Cognitive Deficits." |
| 25 | 37712912 | 2024 | Anat Rec (Hoboken) | Martín-Cruces J | "Proprioceptive innervation of the human lips." |
| 26 | 40772608 | 2025 | Mol Genet Genomic Med | Bellardita M | "Functional Characterization of a Novel Intronic Variant in PIEZO2 in a Recessive Form of Distal Arthrogryposis With Impaired Proprioception and Touch (DAIPT)." |
| 27 | 40443119 | 2025 | Ann Clin Transl Neurol | Pérez-Vidarte F | "Fetal Akinesia/Hypokinesia and Arthrogryposis of Neuromuscular Origin: Etiologic Groups, Genetics, and Phenotypic Spectrum." |
| 28 | 30938034 | 2019 | Am J Med Genet A | Zapata-Aldana E | "Distal arthrogryposis type 5 and PIEZO2 novel variant in a Canadian family." |
| 29 | 40464503 | 2025 | Front Biosci (Landmark Ed) | Sonkodi B | "Acquired Piezo2 Channelopathy is One Principal Gateway to Pathophysiology." |
| 30 | 38928429 | 2024 | Int J Mol Sci | Cuendias P | "Axonal and Glial PIEZO1 and PIEZO2 Immunoreactivity in Human Clitoral Krause's Corpuscles." |
| 31 | 28728825 | 2017 | Curr Top Membr | Alper SL | "Genetic Diseases of PIEZO1 and PIEZO2 Dysfunction." |
| 32 | 40766726 | 2025 | bioRxiv [Preprint] | Littleton S | "The Cornea Harbors a Tricellular Neuro-Immune Niche that Underpins Touch Sensation." |
| 33 | 30095484 | 2018 | Curr Opin Neurol | Kröger S | "Proprioception 2.0: novel functions for muscle spindles." |
| 34 | 32561714 | 2020 | Nat Commun | Romero LO | "A dietary fatty acid counteracts neuronal mechanical sensitization." |
| 35 | 39086452 | 2023 | J Pediatr Genet | Al Balushi A | "Distal Arthrogryposis with Impaired Proprioception and Touch: A Novel Variant in PIEZO2 Gene in Omani Patients and a Genotype-Phenotype Review from a Single-Center Experience." |
| 36 | 35340591 | 2022 | Biophys Rev | Martinac B | "2021 Nobel Prize for mechanosensory transduction." |
| 37 | 36139045 | 2022 | Biomolecules | Sonkodi B | "Delayed Onset Muscle Soreness and Critical Neural Microdamage-Derived Neuroinflammation." |
| 38 | 41364594 | 2026 | Adv Sci (Weinh) | Hulme AJ | "Induced Proprioceptor and Low-Threshold Mechanoreceptor Neurons Derived from Human Pluripotent Stem Cells Exhibit Distinct Functional Mechanosensory Properties." |
| 39 | 32576830 | 2020 | Nat Commun | Assaraf E | "Piezo2 expressed in proprioceptive neurons is essential for skeletal integrity." |
| 40 | 36983813 | 2023 | Life (Basel) | Sonkodi B | "Miswired Proprioception in Amyotrophic Lateral Sclerosis in Relation to Pain Sensation…" |
| 41 | 37203456 | 2023 | J Orthop Res | Lau KKL | "Proprioception-related gene mutations in relation to the aetiopathogenesis of idiopathic scoliosis: A scoping review." |
| 42 | 42679748 | 2026 | Curr Opin Pharmacol | Zhao L | "Piezo1 and Piezo2 in neurological disorders: From mechanotransduction to therapeutic potential." |
| 43 | 40076941 | 2025 | Int J Mol Sci | Sonkodi B | "Delayed-Onset Muscle Soreness Begins with a Transient Neural Switch." |
| 44 | 40781923 | 2026 | Cell Prolif | Cheng Z | "Piezo2 in Mechanosensory Biology: From Physiological Homeostasis to Disease-Promoting Mechanisms." |
| 45 | 36278870 | 2022 | Elife | Espino CM | "Na(V)1.1 is essential for proprioceptive signaling and motor behaviors." |
| 46 | 27607563 | 2017 | Clin Genet | Mahmud AA | "Loss of the proprioception and touch sensation channel PIEZO2 in siblings with a progressive form of contractures." |
| 47 | 27714920 | 2017 | Am J Med Genet A | Alisch F | "Familial Gordon syndrome associated with a PIEZO2 mutation." |
| 48 | 35340618 | 2022 | Open Med (Wars) | Sonkodi B | "Amyotrophic lateral sclerosis and delayed onset muscle soreness in light of the impaired blink…" |
| 49 | 30800044 | 2019 | Mol Syndromol | Behunova J | "Distal Arthrogryposis with Impaired Proprioception and Touch: Description of an Early Phenotype…" |
| 50 | 41780226 | 2026 | Eur J Paediatr Neurol | Diodato D | "Distal arthrogryposis with impaired proprioception and touch: description of 9 additional cases…" |
| 51 | 39941012 | 2025 | Int J Mol Sci | Sonkodi B | "PIEZO2 Proton Affinity and Availability May Also Regulate Mechanical Pain Sensitivity…" |
| 52 | 27743844 | 2017 | Trends Biochem Sci | Wu J | "Touch, Tension, and Transduction - The Function and Regulation of Piezo Ion Channels." |
| 53 | 30988732 | 2019 | Exp Ther Med | Ma Y | "Mutations in PIEZO2 contribute to Gordon syndrome, Marden-Walker syndrome and distal arthrogryposis…" |
| 54 | 35861699 | 2022 | J Gen Physiol | Lin Y | "Characterizing the lipid fingerprint of the mechanosensitive channel Piezo2." |
| 55 | 24726473 | 2014 | Am J Hum Genet | McMillin MJ | "Mutations in PIEZO2 cause Gordon syndrome, Marden-Walker syndrome, and distal arthrogryposis type 5." |
| 56 | 27974811 | 2017 | J Hum Genet | Haliloglu G | "Recessive PIEZO2 stop mutation causes distal arthrogryposis with distal muscle weakness…" |
| 57 | 27843126 | 2016 | Am J Hum Genet | Delle Vedove A | "Biallelic Loss of Proprioception-Related PIEZO2 Causes Muscular Atrophy with Perinatal Respiratory…" |
| 58 | 27164907 | 2016 | Neurosci Bull | Xu XZ | "Demystifying Mechanosensitive Piezo Ion Channels." |
| 59 | 38464030 | 2024 | bioRxiv [Preprint] | Gabrielle M | "Phosphatidic acid is an endogenous negative regulator of PIEZO2 channels and mechanical sensitivity." |
| 60 | 34236889 | 2021 | Annu Rev Neurosci | Syeda R | "Physiology and Pathophysiology of Mechanically Activated PIEZO Channels." |
| 61 | 33369052 | 2021 | Am J Med Genet A | Seidahmed MZ | "Confirming the involvement of PIEZO2 in the etiology of Marden-Walker syndrome." |
| 62 | 41884172 | 2026 | Front Cell Neurosci | Seki S | "The mesencephalic trigeminal neuron: electrophysiological insights into function and dysfunction." |
| 63 | 25305018 | 2014 | J Biol Chem | Bagriantsev SN | "Piezo proteins: regulators of mechanosensation and other cellular processes." |
| 64 | 37502624 | 2023 | ArXiv [Preprint] | Kodali S | "Wearable Sensory Substitution for Proprioception via Deep Pressure." |
| 65 | 41212491 | 2025 | Indian J Pediatr | Acharya R | "Novel Homozygous PIEZO2 Splice Site Mutation Causing Distal Arthrogryposis with Impaired Proprioception." |
| 66 | 42873640 | 2026 | Cell Rep | Song I | "Proprioceptive sensory-driven mechanisms shape Clarke's column development." |
| 67 | 41756966 | 2026 | bioRxiv [Preprint] | Sindoni M | "Piezo2 tension sensitivity and its modulation by alternative splicing." |
| 68 | 38534336 | 2024 | Cells | Sonkodi B | "Progressive Irreversible Proprioceptive Piezo2 Channelopathy-Induced Lost Forced Peripheral Oscillatory…" |
| 69 | 30285720 | 2018 | BMC Med Genet | Li S | "Novel mutations in TPM2 and PIEZO2 are responsible for distal arthrogryposis (DA) 2B and mild DA…" |
| 70 | 35586339 | 2022 | Front Cell Dev Biol | Chuang YC | "Force From Filaments: The Role of the Cytoskeleton and Extracellular Matrix in the Gating of Mechanosensitive Channels." |
| 71 | 29171028 | 2018 | J Physiol | Wang Y | "The mechanosensitive Piezo1 channel: structural features and molecular bases underlying its ion…" |
| 72 | 29212024 | 2017 | Cell Rep | Szczot M | "Cell-Type-Specific Splicing of Piezo2 Regulates Mechanotransduction." |
| 73 | 42123705 | 2026 | Int J Mol Sci | Sonkodi B | "Piezo2-Initiated Ultrafast Signaling and Its Acquired Channelopathy in Light of Quantum Gravity Theory." |
| 74 | 30500111 | 2019 | FEBS J | Zhao Q | "The mechanosensitive Piezo1 channel: a three-bladed propeller-like structure and a lever-like…" |
| 75 | 30578100 | 2019 | Neuromuscul Disord | Masingue M | "A novel nonsense PIEZO2 mutation in a family with scoliosis and proprioceptive defect." |
| 76 | 33577748 | 2021 | Neuron | Picton LD | "A spinal organ of proprioception for integrated motor action feedback." |
| 77 | 36233237 | 2022 | Int J Mol Sci | Sonkodi B | "Psoriasis, Is It a Microdamage of Our 'Sixth Sense'? A Neurocentric View." |
| 78 | 31513102 | 2020 | Spine (Phila Pa 1976) | Wu Z | "PIEZO2: A Novel Molecule Involved in the Development of AIS." |
| 79 | 42558134 | 2026 | Front Physiol | Liu Z | "From mechanotransduction to manual therapy: advances in piezo/TRP channels and lumbar degeneration." |
| 80 | 35698866 | 2022 | Am J Med Genet A | Sherlaw-Sturrock CA | "PIEZO2-related distal arthrogryposis type 5: Longitudinal follow-up of a three-generation family…" |
| 81 | 36317804 | 2023 | Am J Med Genet A | Oliwa A | "Lethal respiratory course and additional features expand the phenotypic spectrum of PIEZO2-related…" |
| 82 | 29921656 | 2018 | Sci Signal | Raouf R | "Inhibition of somatosensory mechanotransduction by annexin A6." |
| 83 | 34881452 | 2022 | J Anat | García-Martínez I | "Sensory innervation of the human palmar aponeurosis in healthy individuals and patients with palmar fibromatosis." |
| 84 | 39519393 | 2024 | Int J Mol Sci | Sonkodi B | "Prohibited Olympic Medalist with PIEZO1 VUS Who Claims Innocence." |
| 85 | 41631962 | 2026 | J Physiol | Oribamise EI | "Coordinated regulation of PIEZO2 by alternative splicing, post-translational modification…" |
| 86 | 27912047 | 2016 | Am J Hum Genet | Delle Vedove A | "Biallelic Loss of Proprioception-Related PIEZO2 Causes Muscular Atrophy with Perinatal Respiratory…" |
| 87 | 31968264 | 2020 | Cell Rep | Nickolls AR | "Transcriptional Programming of Human Mechanosensory Neuron Subtypes from Pluripotent Stem Cells." |
| 88 | 43054744 | 2026 | NPJ Biol Phys Mech | Bavi N | "Interacting partners regulate PIEZO channel force sensing." |
| 89 | 42647377 | 2026 | Proteomes | Shukla S | "A Propeller with a Flexible Twist: A Computational Analysis of Intrinsically Disordered Regions…" |
| 90 | 41572728 | 2026 | Am J Med Genet A | Battiston GS | "Expanding the Genotyp…" (cut off in source) |

**Search 2: PIEZO2 deficiency syndrome**
Source: https://pubmed.ncbi.nlm.nih.gov/?term=PIEZO2+deficiency+syndrome&size=100 (8 results, all verbatim)

| # | PMID | Year | Journal | First author | Title |
|---|---|---|---|---|---|
| 1 | 30941898 | 2019 | Am J Med Genet A | Yamaguchi T | "PIEZO2 deficiency is a recognizable arthrogryposis syndrome: A new case and literature review." |
| 2 | 38168273 | 2023 | bioRxiv [Preprint] | Bouchatta O | "PIEZO2-dependent rapid pain system in humans and mice." |
| 3 | 36859399 | 2023 | Nat Commun | Romero LO | "Linoleic acid improves PIEZO2 dysfunction in a mouse model of Angelman Syndrome." |
| 4 | 33369052 | 2021 | Am J Med Genet A | Seidahmed MZ | "Confirming the involvement of PIEZO2 in the etiology of Marden-Walker syndrome." |
| 5 | 35681537 | 2022 | Cells | Gong Y | "Peroxisome Metabolism Contributes to PIEZO2-Mediated Mechanical Allodynia." |
| 6 | 41545316 | 2026 | Fly (Austin) | Geier B | "Loss of Drosophila UBE3A phenocopies Piezo dysfunction and drives hyperphagic feeding in Drosophila." |
| 7 | 37461494 | 2023 | Res Sq [Preprint] | Geier B | "Drosophila UBE3A regulates satiety signaling through the Piezo mechanosensitive ion channel." |
| 8 | 31770315 | 2020 | Spine (Phila Pa 1976) | Uehara M | "Proximal Junctional Kyphosis After Posterior Spinal Fusion for Severe Kyphoscoliosis in a Patient With PIEZO2-deficient Arthrogryposis Syndrome." |

**Search 3: PIEZO2[tiab] AND (individuals OR patients) AND (touch OR bladder OR gut OR scoliosis OR pain)**
Source: https://pubmed.ncbi.nlm.nih.gov/?term=PIEZO2%5Btiab%5D+AND+%28individuals+OR+patients%29+AND+%28touch+OR+bladder+OR+gut+OR+scoliosis+OR+pain%29&size=100 (73 results)

| # | PMID | Year | Journal | First author | Title |
|---|---|---|---|---|---|
| 1 | 30941898 | 2019 | Am J Med Genet A | Yamaguchi T | "PIEZO2 deficiency is a recognizable arthrogryposis syndrome: A new case and literature review." |
| 2 | 27653382 | 2016 | N Engl J Med | Chesler AT | "The Role of PIEZO2 in Human Mechanosensation." |
| 3 | 40296251 | 2025 | Gut Microbes | Zheng H | "Mechanosensory Piezo2 regulated by gut microbiota participates in the development of visceral hypersensitivity and intestinal dysmotility." |
| 4 | 38168273 | 2023 | bioRxiv [Preprint] | Bouchatta O | "PIEZO2-dependent rapid pain system in humans and mice." |
| 5 | 40674812 | 2025 | Neuromuscul Disord | Akinci G | "Genetic and clinical spectrum of PIEZO2-related disorders: insights from a multicenter study of 26 patients." |
| 6 | 30305456 | 2018 | Sci Transl Med | Szczot M | "PIEZO2 mediates injury-induced tactile pain in mice and humans." |
| 7 | 40154477 | 2025 | Neuron | Xie W | "Vascular motion in the dorsal root ganglion sensed by Piezo2 in sensory neurons triggers episodic pain." |
| 8 | 31281886 | 2019 | Sci Adv | Nagi SS | "An ultrafast system for signaling mechanical pain in human skin." |
| 9 | 42913133 | 2026 | Auton Neurosci | Lowenstein ED | "Vagal mechanoreceptors controlling gastrointestinal function." |
| 10 | 38176935 | 2023 | J Integr Neurosci | Hamill OP | "Pressure Pulsatility Links Cardio-Respiratory and Brain Rhythmicity." |
| 11 | 36208286 | 2023 | Exp Dermatol | Bataille-Savattier A | "Do Merkel complexes initiate mechanical itch?" |
| 12 | 39398533 | 2024 | Front Pain Res (Lausanne) | Xu Y | "The mechanism and potential therapeutic target of piezo channels in pain." |
| 13 | 42323468 | 2026 | Commun Biol | Dyckow-Schubart J | "Oligodendrocyte Piezo2 is a regulator of age-dependent myelin integrity and dysregulated in multiple sclerosis." |
| 14 | 41416413 | 2025 | FASEB J | Wang Y | "PIEZO2 Expression Decreases in Bladder Smooth Muscle Cells of Males With Partial Bladder Outlet Obstruction and Its Role in Detrusor Underactivity." |
| 15 | 38928429 | 2024 | Int J Mol Sci | Cuendias P | "Axonal and Glial PIEZO1 and PIEZO2 Immunoreactivity in Human Clitoral Krause's Corpuscles." |
| 16 | 42496149 | 2026 | Brain | Capece G | "Beyond distal arthrogryposis: refining the phenotypic landscape of PIEZO2-related disorders." |
| 17 | 35797829 | 2022 | Differentiation | Nie X | "Piezo channels for skeletal development and homeostasis: Insights from mouse genetic models." |
| 18 | 32702253 | 2020 | J Dent Res | Emrick JJ | "Transcriptomic Classification of Neurons Innervating Teeth." |
| 19 | 42490435 | 2026 | Sci Adv | Zhang Q | "LPA/LPAR signaling drives temporomandibular disorders-like pain through regulating the expression and sensitization of PIEZO2." |
| 20 | 38054043 | 2023 | Front Physiol | Garcia-Mesa Y | "Relationship of PIEZO1 and PIEZO2 vascular expression with diabetic neuropathy." |
| 21 | 32697985 | 2020 | Cell Rep | Michel N | "Maturational Changes in Mouse Cutaneous Touch and Piezo2-Mediated Mechanotransduction." |
| 22 | 42108484 | 2026 | Cell Biosci | Liu YY | "BDNF-TrkappaB-PLCgamma signaling drives BPA-induced mechanical allodynia through activating mechanosensitive Piezo2 channels." |
| 23 | 28955292 | 2017 | Front Neurol | Ivanusic JJ | "Molecular Mechanisms That Contribute to Bone Marrow Pain." |
| 24 | 41594706 | 2026 | Biomolecules | Del Rio AS | "Immunohistochemical Detection of the Mechano-Gated Piezo Channels in the Normal Endometrium and in Endometriosis." |
| 25 | 42474506 | 2026 | J Mol Med (Berl) | Lv L | "Pressure-mediated mechanosensitive Piezo2 channel is activated in neurogenic bladder and promote bladder fibrosis in children." |
| 26 | 38627713 | 2024 | BMC Oral Health | Yang W | "Expression patterns of mechanosensitive ion channel PIEZOs in irreversible pulpitis." |
| 27 | 37840481 | 2024 | J Back Musculoskelet Rehabil | You X | "Asymmetric expression of PIEZO2 in paraspinal muscles of adolescent idiopathic scoliosis." |
| 28 | 39539345 | 2024 | Front Cell Neurosci | Chuinsiri N | "A nociceptive-nociplastic spectrum of myofascial orofacial pain: insights from neuronal ion channel studies." |
| 29 | 40772608 | 2025 | Mol Genet Genomic Med | Bellardita M | "Functional Characterization of a Novel Intronic Variant in PIEZO2 in a Recessive Form of Distal Arthrogryposis With Impaired Proprioception and Touch (DAIPT)." |
| 30 | 40806339 | 2025 | Int J Mol Sci | Sonkodi B | "The Microbiota-Gut-Brain Axis in Light of the Brain Axes and Dysbiosis Where Piezo2 Is the Critical Initiating Player." |
| 31 | 38359825 | 2024 | Neuron | Yamada A | "ASICs mediate fast excitatory synaptic transmission for tactile discrimination." |
| 32 | 39822254 | 2025 | Cureus | Gudin J | "Piezo Ion Channels and Their Association With Haptic Technology Use: A Narrative Review." |
| 33 | 37741584 | 2023 | Ann Anat | Martín-Cruces J | "Exploring somatosensory innervation of the human lip: A focus on the vermilion." |
| 34 | 41807486 | 2026 | Sci Rep | Tereshenko V | "Trapezius fascia reveals mechanosensory capacity and predominance of nociceptive axons in occipital neuralgia." |
| 35 | 38074145 | 2023 | Front Pharmacol | Wan X | "Astragaloside IV improves slow transit constipation by regulating gut microbiota and enterochromaffin cells." |
| 36 | 41656918 | 2026 | Ann Med | Xie Y | "A review of preclinical research on mechanically gated ion channels as therapeutic targets in neuropathic pain." |
| 37 | 30306510 | 2018 | Adv Exp Med Biol | Gu JG | "Molecular Mechanisms of the Sense of Touch: An Overview of Mechanical Transduction and Transmission in Merkel Discs of Whisker Hair Follicles and Some Clinical Perspectives." |
| 38 | 37721527 | 2023 | EMBO Rep | Xie H | "Defective branched-chain amino acid catabolism in dorsal root ganglia contributes to mechanical pain." |
| 39 | 31513102 | 2020 | Spine (Phila Pa 1976) | Wu Z | "PIEZO2: A Novel Molecule Involved in the Development of AIS." |
| 40 | 27607563 | 2017 | Clin Genet | Mahmud AA | "Loss of the proprioception and touch sensation channel PIEZO2 in siblings with a progressive form of contractures." |
| 41 | 37502624 | 2023 | ArXiv (Preprint) | Kodali S | "Wearable Sensory Substitution for Proprioception via Deep Pressure." |
| 42 | 30578100 | 2019 | Neuromuscul Disord | Masingue M | "A novel nonsense PIEZO2 mutation in a family with scoliosis and proprioceptive defect." |
| 43 | 39363413 | 2024 | Int Neurourol J | Bellucci CHS | "Downregulation of PIEZO2 in the Detrusor of Men With Bladder Outlet Obstruction and Its Association with Urinary Retention…" |
| 44 | 30936034 | 2019 | Neurosci Lett | Chang W | "Impairment of tactile responses and Piezo2 channel mechanotransduction in mice following chronic vincristine treatment." |
| 45 | 28905996 | 2017 | J Anat | García-Mesa Y | "Merkel cells and Meissner's corpuscles in human digital skin display Piezo2 immunoreactivity." |
| 46 | 39086452 | 2023 | J Pediatr Genet | Al Balushi A | "Distal Arthrogryposis with Impaired Proprioception and Touch: A Novel Variant in PIEZO2 Gene in Omani Patients…" |
| 47 | 37895134 | 2023 | Int J Mol Sci | Sonkodi B | "Disrupted Neural Regeneration in Dry Eye Secondary to Ankylosing Spondylitis-With a Theoretical Link between Piezo2…" |
| 48 | 36993253 | 2023 | bioRxiv (Preprint) | Handler A | "Three-dimensional reconstructions of mechanosensory end organs suggest a unifying mechanism underlying dynamic, light touch." |
| 49 | 30924930 | 2019 | J Anat | García-Piqueras J | "Ageing of the somatosensory system at the periphery: age-related changes in cutaneous mechanoreceptors." |
| 50 | 34640627 | 2021 | J Clin Med | García-Mesa Y | "Involvement of Cutaneous Sensory Corpuscles in Non-Painful and Painful Diabetic Neuropathy." |
| 51 | 37361323 | 2023 | JOR Spine | Stover JD | "Multiplex epigenome editing of ion channel expression in nociceptive neurons abolished degenerative IVD-conditioned…" |
| 52 | 38989142 | 2024 | Front Pharmacol | Liu J | "Activation of Piezo1 or TRPV2 channels inhibits human ureteral contractions via NO release from the mucosa." |
| 53 | 35069237 | 2022 | Front Physiol | Zhao M | "Functional Expression of Transient Receptor Potential and Piezo1 Channels in Cultured Interstitial Cells of Human-Bladder…" |
| 54 | 41780226 | 2026 | Eur J Paediatr Neurol | Diodato D | "Distal arthrogryposis with impaired proprioception and touch: description of 9 additional cases harbouring novel PIEZO2…" |
| 55 | 27702909 | 2016 | Mol Pain | Chung MK | "Transcriptome analysis of trigeminal ganglia following masseter muscle inflammation in rats." |
| 56 | 35837327 | 2022 | Front Cell Dev Biol | Emmi A | "Infrapatellar Fat Pad-Synovial Membrane Anatomo-Fuctional Unit: Microscopic Basis for Piezo1/2 Mechanosensors…" |
| 57 | 27974811 | 2017 | J Hum Genet | Haliloglu G | "Recessive PIEZO2 stop mutation causes distal arthrogryposis with distal muscle weakness, scoliosis and proprioception…" |
| 58 | 30800044 | 2019 | Mol Syndromol | Behunova J | "Distal Arthrogryposis with Impaired Proprioception and Touch: Description of an Early Phenotype in a Boy with Compound…" |
| 59 | 42568529 | 2026 | Front Mol Neurosci | Li P | "Brain heart crosstalk after ischemic stroke toward a unified framework for pathophysiology and precision medicine." |
| 60 | 27843126 | 2016 | Am J Hum Genet | Delle Vedove A | "Biallelic Loss of Proprioception-Related PIEZO2 Causes Muscular Atrophy with Perinatal Respiratory Distress…" |
| 61 | 29626181 | 2018 | Neurology | Dai S | "Disability in adults with arthrogryposis is severe, partly invisible, and varies by genotype." |
| 62 | 33510158 | 2021 | Nat Commun | Case LK | "Innocuous pressure sensation requires A-type afferents but not functional ΡΙΕΖΟ2 channels in humans." |
| 63 | 39920984 | 2025 | Life Sci | Zhai J | "The effect of modulation Piezo2 by IGF-1 on tactile hypersensitivity in BTBR model mice." |
| 64 | 35698866 | 2022 | Am J Med Genet A | Sherlaw-Sturrock CA | "PIEZO2-related distal arthrogryposis type 5: Longitudinal follow-up of a three-generation family broadens phenotypic…" |
| 65 | 35580186 | 2022 | Proc Natl Acad Sci U S A | Hoffman BU | "Focused ultrasound excites action potentials in mammalian peripheral neurons in part through the mechanically gated…" |
| 66 | 38188501 | 2023 | Front Genet | Moch J | "Case report: Complete paternal isodisomy on chromosome 18 induces methylation changes in PARD6G-AS1 promotor…" |
| 67 | 41531622 | 2025 | Cureus | Lee G | "Expanding the Clinical Spectrum of PIEZO2 Duplications: A Case of Global Motor Delay, Congenital Sensory Neuropathy…" |
| 68 | 42619858 | 2026 | bioRxiv (Preprint) | Mehta P | "Colon-to-hind paw cross-organ sensitization is partially mediated by TrkB.T1-facilitated spinal neuroinflammation…" |
| 69 | 41494870 | 2026 | Pract Neurol | Seneor DD | "Arthrogryposis as a neuromuscular phenotype: lessons from PIEZO2 loss-of-function." |
| 70 | 33995476 | 2021 | Front Genet | Klaniewska M | "Case Report: Further Delineation of Neurological Symptoms in Young Children Caused by Compound Heterozygous Mutation…" |
| 71 | 31770315 | 2020 | Spine (Phila Pa 1976) | Uehara M | "Proximal Junctional Kyphosis After Posterior Spinal Fusion for Severe Kyphoscoliosis in a Patient With PIEZO2-deficient…" |
| 72 | 30389422 | 2018 | Neuromuscul Disord | Quade A | "Microangiopathy and mild mixed neuromyopathic alterations in a patient with homozygous PIEZO-2 mutation." |
| 73 | 31609726 | 2020 | Clin Dysmorphol | Oakley-Hannibal E | "A neuromuscular disorder with homozygosity for PIEZO2 gene variants: an important differential diagnosis for kyphoscoliotic…" |

# Distal Arthrogryposis With Impaired Proprioception and Touch (DAIPT): Disease Characteristics Report

**Scope and evidence notes**
- This report covers MONDO:0014941 (arthrogryposis, distal, with impaired proprioception and touch) / OMIM:617146. It is the **autosomal recessive, loss-of-function** disorder caused by biallelic variants in **PIEZO2**, HGNC:26270 (PIEZO2). The dominant PIEZO2 disorders (DA3, DA5, Marden-Walker syndrome) are separate entries and appear only for contrast.
- Most clinical statements come from PubMed abstracts. I read four open-access papers in full or in large part: Klaniewska 2021, Moch 2023, Bellardita 2025 and Lee 2025. I read about half the text of Marshall 2020 and part of Assaraf 2020.
- I could not open the OMIM entry, Orphanet, GTR, or the full texts of Chesler 2016, Delle Vedove 2016 and Akinci 2025.
- Quotation marks show short fragments of abstracts or papers. Page-reading tools extracted them, so check them against the source before curating them as exact evidence strings.
- PMIDs resolve at `https://pubmed.ncbi.nlm.nih.gov/<PMID>/`.

---

## 1. Disease Information

**Overview.** DAIPT is a rare congenital disorder of mechanosensation caused by biallelic inactivating variants in *PIEZO2*, which encodes a stretch-gated ion channel.
- Affected newborns typically have hypotonia, respiratory distress and feeding difficulty (Capece 2026, PMID:42496149).
- Distal contractures, delayed motor milestones, areflexia, loss of proprioception and progressive scoliosis are also characteristic (Akinci 2025, PMID:40674812).
- The founding description reported a "variable clinical phenotype that comprises arthrogryposis, spontaneously resolving respiratory insufficiency at birth", distal-predominant muscle atrophy, scoliosis and mild distal sensory involvement (Delle Vedove 2016, PMID:27843126).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0014941 | [OLS4](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0014941) |
| OMIM phenotype | 617146 | OLS4; [MedGen](https://www.ncbi.nlm.nih.gov/medgen/934659) |
| OMIM gene | 613629 | [HGNC](https://rest.genenames.org/fetch/symbol/PIEZO2) |
| MedGen / UMLS | 934659 / C4310692 | MedGen |
| GARD | 0025036 | OLS4 |
| Orphanet | No disease code in the Mondo cross-references; Orphanet itself could not be opened. HGNC lists 332055 as the Orphanet **gene** ID, not a disease ID | OLS4; HGNC |
| ICD-10/ICD-11, MeSH | None in the Mondo cross-references; not otherwise verified | OLS4 |

**Synonyms.** DAIPT; "arthrogryposis, distal, with impaired proprioception and touch" (OLS4). The literature also uses "PIEZO2 deficiency" as an arthrogryposis syndrome (PMID:30941898), "PIEZO2-Deficiency Syndrome" ([NCT06052631](https://clinicaltrials.gov/study/NCT06052631)) and "PIEZO2 loss of function syndrome" ([conference abstract 491P](https://sciencedirect.com/science/article/pii/S0960896624005017)).

**Data provenance.** The information is aggregated from published case reports, family studies and retrospective cohorts, plus disease-level resources (HPO, Mondo, MedGen). It is not derived from EHR data.

---

## 2. Etiology

**Causal factor.** The cause is genetic: biallelic germline loss of function of *PIEZO2*.
- Delle Vedove et al. found homozygous frameshifts and a two-exon deletion "leading to nonsense-mediated transcript decay and consequently to lack of PIEZO2 protein" (PMID:27843126).
- Chesler et al. independently reported that "Each patient carried compound-inactivating variants in PIEZO2" (PMID:27653382).

**Genetic risk factors**
- Being the child of two heterozygous carriers.
- Parental consanguinity. All four founding families were consanguineous (PMID:27843126).
- Uniparental isodisomy, rarely. One child was homozygous for a paternal variant through complete paternal isodisomy of chromosome 18 (Moch 2023, PMID:38188501).

**Environmental risk factors, protective factors and gene-environment interactions.** I found no evidence for any of these. No protective alleles or validated modifier genes were identified.

---

## 3. Phenotypes

### Frequencies

Two aggregated sources give counts:
- **HPO** (mostly from Delle Vedove 2016), via the [JAX annotation API](https://ontology.jax.org/api/network/annotation/OMIM:617146).
- **Literature table** in Bellardita 2025 (PMID:40772608), covering about 26–27 patients. The paper is internally inconsistent on the total.

These sources overlap, so the counts must not be summed.

| Phenotype | HPO term | HPO count | Literature table | Onset / course |
|---|---|---|---|---|
| Motor delay | HP:0001270 (Motor delay) | 10/10 | 27/27 | Infantile |
| Areflexia | HP:0001284 (Areflexia) | 9/9 | 19/21 (absent reflexes) | Not stated in the sources read |
| Scoliosis | HP:0002650 (Scoliosis) | 10/10 | 20/22 | Childhood, progressive |
| Neonatal hypotonia | HP:0001319 (Neonatal hypotonia) | 8/8 | 22/25 (hypotonia) | Congenital |
| Impaired proprioception | HP:0010831 (Impaired proprioception) | Not listed | 7/7 of those assessed | Demonstrable once testable |
| Neonatal respiratory distress | HP:0002643 (Neonatal respiratory distress) | 6/6, as HP:0002093 (Respiratory insufficiency) | 14/18 | Neonatal; often resolves |
| Feeding difficulty | HP:0008872 (Feeding difficulties in infancy) | 2/11 | 14/21 | Neonatal/infantile |
| Camptodactyly / hand anomalies | HP:0012385 (Camptodactyly) | 6/10 | 22/27 (hand abnormalities) | Congenital |
| Foot deformity | HP:0001762 (Talipes equinovarus) | Not given | 22/25 (foot abnormalities) | Congenital |
| Pes planus | HP:0001763 (Pes planus) | 6/7 | – | – |
| Sandal gap | HP:0001852 (Sandal gap) | 7/9 | – | – |
| Short stature | HP:0004322 (Short stature) | 8/9 | 13/16 | Prenatal-onset growth impairment in one report (PMID:30941898) |
| Lower limb weakness | HP:0007340 (Lower limb muscle weakness) | 8/9 | – | Distal predominance |
| Upper limb weakness | HP:0003484 (Upper limb muscle weakness) | 5/8 | – | – |
| Dysarthria | HP:0001260 (Dysarthria) | 7/7 | – | – |
| Arachnodactyly | HP:0001166 (Arachnodactyly) | 4/10 | – | – |
| Hip dysplasia | HP:0001385 (Hip dysplasia) | Not given | 7/22 | Congenital |
| Dysmorphic features | HP:0002058 (Myopathic facies) | Not given | 14/20 | – |
| Cognitive / global delay | HP:0001263 (Global developmental delay) | 3/9 | 4/26 (cognitive delay) | Usually spared |
| Raised creatine kinase | HP:0003236 (Elevated circulating creatine kinase activity) | 1/5 | – | Laboratory finding |

HPO also lists, without counts:
- HP:0010871 (Sensory ataxia)
- HP:0003390 (Sensory axonal neuropathy)
- HP:0002136 (Broad-based gait)
- HP:0007010 (Poor fine motor coordination)
- HP:0002540 (Inability to walk)
- HP:0001371 (Flexion contracture)

### Sensory phenotype
- **Touch, HP:0010830 (Impaired tactile sensation).** Two patients had selective loss of discriminative touch but still responded to some gentle stimulation of hairy skin (PMID:27653382).
- **Vibration, HP:0002495 (Impaired vibratory sensation).** The authors concluded that PIEZO2 is specifically required for vibration sensing and light-touch discrimination ([NIH release](https://www.nih.gov/node/32131), via search result).
- **Proprioception.** It was profoundly reduced, with ataxia and HP:0001310 (Dysmetria) markedly worse without vision. Patients could still walk, talk and write (PMID:27653382). HP:0002403 (Positive Romberg sign) was recorded in a 43-year-old (PMID:41494870).
- **Preserved senses.**
  - Seven people with *PIEZO2* mutations "are nearly as good at sensing pressure as healthy control subjects" (PMID:33510158).
  - "Human mechanical pain does not require PIEZO2" (PMID:31281886).
- **Altered pain.** Patients did not develop painful touch after skin inflammation (PMID:30305456). A preprint reports that hair-pull pain is PIEZO2-dependent (PMID:38168273).

### Visceral and sexual phenotype
- **Bladder.** Twelve patients from 11 families were studied (Marshall 2020, PMID:33057202; [PMC7725878](https://pmc.ncbi.nlm.nih.gov/articles/PMC7725878)).
  - They reported deficient bladder-filling sensation. Some voided only once or twice daily, against a stated norm of 5–6.
  - Many reported sudden urge incontinence, and four had stress incontinence.
  - Terms: HP:0000012 (Urinary urgency), HP:0000020 (Urinary incontinence).
- **Bowel.** Eight patients completed symptom questionnaires. They reported constipation in childhood and diarrhea in adulthood, and most had difficulty sensing bowel movements ([NCCIH summary](https://www.nccih.nih.gov/research/research-results/piezo2-ion-channel-plays-a-key-role-in-gastrointestinal-motility-and-bowel-sensation); PMID:37541196). Terms: HP:0002019 (Constipation), HP:0002014 (Diarrhea).
- **Sexual function.** "Humans with complete loss of PIEZO2 function have genital hyposensitivity" (PMID:37616369).

### Less common or single-report features
- Patellar dislocation at 32 months, syringohydromyelia and microcephaly in one boy (PMID:30800044). HP:0002999 (Patellar dislocation).
- Joint hyperlaxity and cutis laxa in two sisters, with a moderate restrictive respiratory pattern (PMID:30578100). HP:0001382 (Joint hypermobility), HP:0002091 (Restrictive ventilatory defect).
- Laryngomalacia as part of variable multisystem involvement (PMID:42496149).

### Quality of life
I found no DAIPT-specific EQ-5D, SF-36 or PROMIS data. Reported burdens:
- **Mobility.** Loss or late acquisition of walking (Section 8). One 8-year-old used leg orthoses, walkers and a wheelchair ([PMC10768175](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10768175/fullTextXML)).
- **Fatigue and fine motor difficulty** in an 11-year-old who otherwise walked independently (PMID:40772608).
- **Continence problems** as above.

---

## 4. Genetic and Molecular Information

**Gene.** *PIEZO2* (HGNC:26270; NCBI Gene 63895; UniProt Q9H5I5; 18p11.22-p11.21; MANE transcript NM_001378183.1) ([HGNC](https://rest.genenames.org/fetch/symbol/PIEZO2)). The protein has 2,752 amino acids ([UniProt](https://rest.uniprot.org/uniprotkb/Q9H5I5.txt)).

### Reported DAIPT variants
Numbering is as published, mostly on NM_022068.

| Variant | Type | Zygosity | Source |
|---|---|---|---|
| Three frameshifts; one two-exon deletion | Frameshift / CNV | Homozygous | PMID:27843126 |
| c.2708C>G (p.S903*) | Nonsense | Homozygous | PMID:27607563 |
| c.1384C>T (p.R462*) | Nonsense | Recessive; consanguineous family | PMID:27974811 |
| c.3241C>T (p.Arg1051*) | Nonsense | Homozygous | PMID:30578100 |
| c.4171_4174delGTCA (p.Val1391Lysfs*39) | Frameshift; no detectable mRNA | Homozygous | PMID:30941898 |
| c.1080+1G>A, c.4092+1G>T, c.6355+1G>T, c.7613+1G>A | Splice | Compound heterozygous | PMID:33995476 |
| c.6088C>T (p.Arg2030Ter); c.6175_6191del (p.Ser2059Glufs*73) | Nonsense; frameshift | Compound heterozygous | PMID:33995476 |
| c.1741G>T (p.Gly581*) | Nonsense; likely pathogenic | Homozygous by paternal isodisomy | PMID:38188501 |
| c.1591T>C (p.Trp531Arg) | Missense | Homozygous | PMID:39086452 |
| c.1924G>T (p.Glu642*) with c.2170-15A>G | Nonsense with deep-splice intronic | Compound heterozygous | PMID:40772608 |
| p.N2434K with a null allele | Missense, defective gating | Compound heterozygous | PMID:42636812 |
| Exon 8–17 intragenic duplication | CNV | Reported homozygous | PMID:41531622 |

The duplication report is internally inconsistent: the text says homozygous and the figure legend says heterozygous.

**Variant spectrum.** The 2025 multicentre study found 20 unique variants, 14 of them novel, across 21 biallelic and 5 heterozygous patients (PMID:40674812). The variants therefore appear to be largely private to families.

**Classification.** ClinVar held 1,721 *PIEZO2* records, 175 matching the "pathogenic" filter ([ClinVar esearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmode=json&retmax=0&term=PIEZO2%5Bgene%5D)). These cover all PIEZO2 disorders, not only DAIPT. I could not retrieve a likely-pathogenic count. The c.2170-15A>G variant was initially a VUS; RNA studies showed that it creates a new acceptor site and frameshift, supporting reclassification (PMID:40772608).

**Population data.** In gnomAD (GRCh38), 172 predicted loss-of-function variants were observed against 337.3 expected (o/e 0.51, upper bound 0.58; pLI about 1.4×10⁻¹⁹) ([gnomAD API](https://gnomad.broadinstitute.org/api?query={gene(gene_symbol:%22PIEZO2%22,reference_genome:GRCh38){gnomad_constraint{pli%20oe_lof%20oe_lof_upper%20mis_z%20obs_lof%20exp_lof}}})). My reading is that heterozygous loss is tolerated, which fits recessive inheritance and healthy carrier parents.

**Origin.** Germline. Parental somatic mosaicism was documented once, in a mother carrying c.6175_6191del ([PMC8113815](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8113815/)).

**Functional consequence.** Loss of function. By contrast, heterozygous, mostly C-terminal gain-of-function missense variants cause the dominant disorders (PMID:27843126).

**Modifiers.** None established.

**Epigenetics.** No disease-wide epigenetic signature was found. The isodisomy case had demethylation of the *PARD6G-AS1* promoter, which reflects the isodisomy rather than PIEZO2 deficiency (PMID:38188501).

**Chromosomal abnormalities.** Exon-level deletions and duplications and isodisomy, as above. One of nine patients in a 2026 series had a large homozygous CNV (PMID:41780226).

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause or trigger was found. This section is not applicable to a fully penetrant-appearing Mendelian disorder.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. **Biallelic *PIEZO2* variants** (nonsense, frameshift, splice, CNV) **lead to** nonsense-mediated decay and absent protein. *Demonstrated in patient-derived material* (PMID:27843126; PMID:40772608). Rare missense alleles instead **result in** a channel that reaches the membrane but gates poorly (PMID:42636812).
2. Loss of the channel **results in** loss of rapidly adapting, mechanically activated cation current in somatosensory neurons and Merkel cells. *Demonstrated in mice* (PMID:24717433; PMID:26551544) and supported by human stem-cell neurons (PMID:41364594).
3. The mechanism then branches by cell type:
   - **3a. Proprioceptors.** Loss of transduction at muscle spindles and Golgi tendon organs **leads to** sharply reduced stretch-evoked firing (mouse, PMID:26551544). This **results in** proprioceptive loss, sensory ataxia and dysmetria (human, PMID:27653382) and, *by inference*, absent stretch reflexes.
   - **3b. Touch receptors and Merkel cells.** Loss of transduction **leads to** loss of discriminative touch (human, PMID:27653382; mouse, PMID:25471886).
   - **3c. Airway-innervating sensory neurons.** Loss of stretch sensing **leads to** respiratory distress and death in newborn mice (PMID:28002412). That the same process causes neonatal respiratory distress in DAIPT is *inferred*. Hypotonia and laryngomalacia may also contribute.
   - **3d. Bladder urothelium and afferents.** Loss of low-threshold stretch sensing **leads to** poor filling sensation and impaired bladder control (human and mouse, PMID:33057202).
   - **3e. Gut-innervating DRG neurons.** Loss of content sensing **leads to** accelerated transit in mice, and impaired bowel sensation and motility in humans (PMID:37541196).
4. Step 3a **leads to** abnormal muscle development and function, and then distal atrophy and weakness. *Proposed by the authors, not directly demonstrated* (PMID:27843126).
5. Disturbed proprioceptive input **results in** spinal malalignment and hip dysplasia. *Demonstrated in mice*: deletion in proprioceptive neurons reproduces these features, while deletion in cartilage- or bone-forming lineages does not (PMID:32576830). *Inferred in humans.*
6. Reduced sensory feedback or movement before birth **leads to** congenital contractures. *Hypothesis only.* The mouse study's authors reportedly acknowledged that hand contracture remains unexplained by the model ([PMC7311488](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7311488/), from a machine summary of the later text).

### Supporting detail

**Protein.** Mouse PIEZO2 is a three-bladed, propeller-like trimer that "comprises 114 transmembrane helices (38 per protomer)" (PMID:31435011). The N2434K residue lies in the cap-pore linker, a region essential for the channel-wide shape change during gating (PMID:42636812).

**Splicing.** Sensory neurons express many PIEZO2 isoforms, while non-neuronal tissues express mainly one (PMID:29212024). This could influence variant effects, but it has not been tested in DAIPT.

**Opposite directions, overlapping skeletal outcome.** Gain-of-function PIEZO2 in proprioceptive neurons "is sufficient to induce DA5-like phenotypes in mice" (PMID:36634173). Too much and too little proprioceptive signalling therefore both disturb musculoskeletal development.

**Muscle.** Biopsy findings are variable and generally nonspecific:
- Myopathic change with neonatal myosin expression (PMID:27974811).
- Atrophic fibres, abnormal mitochondria, focal myofibrillar disruption and capillary microangiopathy (PMID:30389422).
- Severe myofibrillar disarray in one case (PMID:42496149).
- Normal biopsy in other patients (PMID:30578100).

Whether these changes are primary or secondary is unresolved. The 2026 *Brain* cohort argues that disease extends beyond peripheral nerve and Merkel cells, suggesting broader early developmental expression (PMID:42496149).

**Not found.** I found no evidence of metabolic, immune or inflammatory mechanisms, and no patient proteomic, metabolomic, lipidomic or spatial transcriptomic studies.

### Ontology suggestions
- **Molecular function:** GO:0140135 (mechanosensitive monoatomic cation channel activity)
- **Biological process:** GO:0050976 (detection of mechanical stimulus involved in sensory perception of touch); GO:0019230 (proprioception); GO:0098655 (monoatomic cation transmembrane transport); GO:0042391 (regulation of membrane potential); GO:0060073 (micturition); GO:0050885 (neuromuscular process controlling balance)
- **Cell types:** CL:1001451 (sensory neuron of dorsal root ganglion); CL:0000242 (Merkel cell); CL:0000199 (mechanoreceptor cell); CL:1001428 (bladder urothelial cell); CL:0008002 (skeletal muscle fiber), affected secondarily
- **Chemical entity:** CHEBI:29108 (calcium(2+)). Calcium modulation of the channel differs among splice variants (PMID:29212024).

---

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary | UBERON:0000044 (dorsal root ganglion); UBERON:0003718 (muscle spindle); UBERON:0004012 (golgi tendon organ); UBERON:0002097 (skin of body), at Merkel cells |
| Secondary, musculoskeletal | UBERON:0001130 (vertebral column); UBERON:0001486 (hip joint); UBERON:0002398 (manus); UBERON:0002387 (pes); UBERON:0001134 (skeletal muscle tissue) |
| Visceral | UBERON:0001255 (urinary bladder); UBERON:0002048 (lung); UBERON:0005363 (inferior vagus X ganglion), the last from mouse evidence |
| Subcellular | GO:0005886 (plasma membrane) |

**Body systems.** Peripheral nervous, musculoskeletal, respiratory, urinary and digestive.

**Lateralization.** Several reports describe bilateral involvement:
- Bilateral hip dislocation in two of three Polish children (PMC8113815).
- Bilateral dorsal column-medial lemniscal involvement on evoked potentials (PMID:27974811).
- Selective change in both gastrocnemii (PMID:30389422).

---

## 8. Temporal Development

**Onset.** Congenital, HP:0003577 (Congenital onset). In an Omani series, "All patients showed clinical manifestation shortly after birth" (PMID:39086452). A 2024 conference series noted reduced fetal movements in 6 patients (491P, seen only as a search excerpt). HP:0001558 (Decreased fetal movement).

**Course.** Chronic, lifelong and slowly progressive. These stages are my synthesis, not a formal staging system:

| Stage | Typical features |
|---|---|
| Neonatal | Hypotonia, respiratory distress, feeding difficulty, contractures, foot and hip deformity |
| Infancy to early childhood | Marked motor delay; areflexia and ataxia become evident |
| Childhood to adolescence | Progressive scoliosis; walking achieved late, or not at all |
| Adulthood | Persisting sensory ataxia, areflexia and deformity (43-year-old, PMID:41494870) |

**Walking.** In the 491P series, eight patients who walked independently did so at 5–16 years (search excerpt). Others walk earlier: one boy walked at 3 years, with imbalance and falls (PMID:40772608). One 5-year-old could not crawl, stand or walk (PMC8113815).

**Remission.** Neonatal respiratory insufficiency can resolve spontaneously (PMID:27843126). The overall disorder does not remit.

**Critical period.** In mice lacking *Piezo2* in proprioceptive neurons, abnormal spinal curvature was present by postnatal day 40 and scoliosis appeared in some animals by day 60 (PMC7311488). No human treatment window has been defined.

---

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** No published estimate was found. The evidence base is small:
  - 16 patients from 8 families had been reported by 2019 (PMID:30941898).
  - Later cohorts added 21 (PMID:40674812), 16 (PMID:42496149) and 9 (PMID:41780226) patients. Overlap between them is possible, so these should not be summed.
- **Contribution to arthrogryposis:** *PIEZO2* accounted for 5 of 55 genetic diagnoses (9.1%) in a 105-person arthrogryposis cohort (PMID:40443119). The abstract does not separate recessive from dominant cases.
- **Penetrance:** Appears complete in reported biallelic cases, though it has not been formally estimated and case reports are subject to ascertainment bias.
- **Expressivity:** HP:0003828 (Variable expressivity). Severity varied considerably in the 2025 cohort (PMID:40674812).
- **Anticipation:** None reported. This is not a repeat-expansion disorder.
- **Consanguinity:** Common but not required. Compound heterozygotes from unrelated parents are well documented (PMID:33995476).
- **Founder effects and carrier frequency:** Not established in the sources I found.
- **Geography:** Reported families include Turkey, India, Libya and Pakistan (PMID:27843126), Oman (PMID:39086452), Poland (PMC8113815), Italy and Chile (PMID:41780226). This probably reflects where cases were ascertained.
- **Sex ratio:** No consistent bias. One cohort had 14 females and 12 males, including dominant cases (PMID:40674812). The biallelic group in another had 10 males and 6 females (PMID:42496149).

---

## 10. Diagnostics

**Clinical suspicion.** Congenital hypotonia, distal contractures, areflexia, sensory ataxia worse with eyes closed, and progressive scoliosis. One group argues it is "a clinical entity involving characteristic neuromuscular abnormalities and physical features" (PMID:30941898). No formal consensus criteria were found.

| Test | Findings |
|---|---|
| Creatine kinase | Usually normal; elevated in 1/5 (HPO) and mildly in one child at 285 U/l (PMC8113815) |
| Nerve conduction | Sensory neuropathy (PMID:40674812); reduced sensory amplitudes, absent H reflex (PMID:30941898); **normal** in some children (PMID:40772608; PMC8113815) |
| Somatosensory evoked potentials | Dorsal column-medial lemniscal involvement (PMID:27974811) |
| Muscle biopsy | Nonspecific or normal; not required if genetics is diagnostic (my inference) |
| Brain/spine MRI | Abnormal in 3/11 (PMID:40772608) |
| Muscle MRI | Selective gastrocnemius atrophy in one patient (PMID:30389422) |
| Pulmonary function | Moderate restrictive pattern reported (PMID:30578100) |

HP:0007078 (Decreased amplitude of sensory action potentials) fits the electrophysiology. No circulating biomarker is known.

**Genetic testing.** These suggestions are synthesised from case evidence, not from a guideline:
1. **Exome or genome sequencing, or an arthrogryposis/neuromuscular panel including *PIEZO2*.** Trio exome was diagnostic in PMID:40772608. In the 105-person arthrogryposis cohort, exome, panel and genome testing gave a combined yield of 55% (PMID:40443119).
2. **Copy-number analysis**, because exon-level deletions and duplications occur (PMID:27843126; PMID:41531622; PMID:41780226).
3. **RNA or minigene studies** for intronic variants or a missing second allele (PMID:40772608).
4. **Parental testing** to establish phase and detect isodisomy (PMID:38188501).

Karyotyping, FISH, mitochondrial and repeat-expansion tests have no specific role supported by the sources found.

**Differential diagnosis**

| Condition | Distinguishing points |
|---|---|
| MONDO:0007158 (arthrogryposis- oculomotor limitation-electroretinal anomalies syndrome), i.e. DA5 | Dominant *PIEZO2*; ophthalmoplegia and ptosis (PMID:27843126) |
| MONDO:0007252 (Gordon syndrome), i.e. DA3 | Dominant *PIEZO2*; cleft palate (PMID:24726473) |
| MONDO:0009564 (Marden-Walker syndrome) | Heterozygous *PIEZO2*; prominent neurological involvement (PMID:41572728) |
| MONDO:0016002 (Ehlers-Danlos syndrome, kyphoscoliotic type 1) | Overlapping hypotonia, laxity and kyphoscoliosis. DAIPT has been called "an important differential diagnosis" for it (PMID:31609726, title only; no abstract) |

**Screening.** No newborn screening programme was found. Cascade testing of relatives is reasonable once familial variants are known.

---

## 11. Outcome and Prognosis

- **Survival.** Human PIEZO2 loss was described as slowly progressive and not life-threatening, unlike in mice, where complete loss is postnatally lethal (PMID:27843126). No survival rates or life-expectancy data were found. The oldest patient in a recent cohort of mixed genotypes was 51 (PMID:40674812).
- **Respiratory risk.** Neonatal distress may need intensive care (PMID:40772608). One report lists progressive respiratory failure as part of the phenotype (PMID:27974811). Reports of lethal respiratory failure (PMID:36317804) and recurrent pneumothorax (PMID:41699910) involve **heterozygous** variants and should not be attributed to DAIPT.
- **Function.** Outcomes range from independent but unsteady walking (PMID:27974811) to non-ambulation (PMC8113815).
- **Cognition.** Usually preserved. Cognitive delay was recorded in 4/26 (PMID:40772608).
- **Complications.** Severe kyphoscoliosis, falls, hip dislocation, incontinence and bowel dysfunction (sources above).
- **Prognostic factors.** No validated predictors or biomarkers were found.

---

## 12. Treatment

**No disease-modifying therapy exists in the sources I found, and no DAIPT-specific treatment guideline was identified.** Care is supportive and multidisciplinary.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Physiotherapy | NCIT:C15302 (Physical Therapy) | Authors suggest early proprioception-focused therapy "may result in a significant improvement in prognosis". This is opinion, not trial data (PMC8113815) |
| Occupational therapy | NCIT:C121351 (Occupational Therapy) | No DAIPT-specific evidence; reasonable for fine motor difficulty |
| Speech therapy | NCIT:C159273 (Speech Language Therapy) | Used in one patient (PMC10768175) |
| Orthoses, walkers, wheelchair | NCIT:C86054 (Brace) | Used in one patient (PMC10768175) |
| Spinal surgery | NCIT:C157986 (Spinal Fusion) | See below |
| Neonatal ventilation | NCIT:C70909 (Mechanical Ventilation) | One neonate was ventilated for a week (PMC8113815) |
| Feeding support | NCIT:C52006 (Gastrostomy) | Gavage or temporary tube feeding (PMID:40772608; PMC10768175); gastrostomy in the duplication case (PMC12794585) |
| Respiratory follow-up | – | Recommended regularly for both recessive and dominant forms (PMID:42496149) |

**Scoliosis surgery.** In a 13-year-old, T2–L2 posterior fusion improved the thoracic curve from 78° to 11° and kyphosis from 83° to 34°. She developed proximal junctional kyphosis with neurological deficits that required revision. At 2 years 3 months she walked with a crutch and questionnaire scores had improved (PMID:31770315). This is a single level-5 report. Surgery is also described in PMID:27974811 and PMID:30578100.

**Experimental approaches**
- **Gene, cell and RNA therapies.** No DAIPT trial was found.
- **PIEZO2-boosting strategies (preclinical, not tested in DAIPT).**
  - CHEBI:17351 (linoleic acid) improved PIEZO2 activity and gait in Angelman syndrome model mice (PMID:36859399).
  - CHEBI:16337 (phosphatidic acid) inhibits PIEZO2, and lowering its production raised channel activity in mice (PMID:39147733).
  - *My inference:* these need some residual channel, so they would not be expected to help patients with two null alleles.
- **Avoid extrapolating from dominant disease.** Botulinum toxin and a PIEZO2-modulating dietary fatty acid reduced contractures in **gain-of-function** mice (PMID:36634173). CHEBI:32365 (heptadecanoic acid), also called margaric acid, *decreases* PIEZO2 function (PMID:32561714), which is the wrong direction for DAIPT.

**Studies on ClinicalTrials.gov**
- [NCT06052631](https://clinicaltrials.gov/study/NCT06052631): NIH observational microneurography study in PIEZO2-deficiency syndrome. Estimated enrolment 16; listed as not yet recruiting, with an estimated start in December 2026. Cases must be enrolled in NIH protocol 16-AT-0077.
- [NCT07360574](https://clinicaltrials.gov/study/NCT07360574): Grenoble study for **gain-of-function** PIEZO2 arthrogryposis, so not DAIPT.

**Pharmacogenomics.** No data found.

---

## 13. Prevention

- **Primary.** No environmental prevention applies. Options rest on reproductive genetics.
- **Genetic counselling, NCIT:C15240 (Genetic Counseling).** Recurrence risk is 25% when both parents are carriers, as stated for one family (PMC12794585). It is lower when isodisomy is the cause (PMID:38188501). Parental mosaicism is possible (PMC8113815).
- **Prenatal and preimplantation testing, NCIT:C15709 (Genetic Testing).** Feasible in principle once both familial variants are known. The only prenatal diagnosis I found, at 23 weeks, was in a **heterozygous** case (PMID:42496149).
- **Secondary.** Early genetic diagnosis allows spine, hip, respiratory, bladder and bowel surveillance. This is a reasoned recommendation; no outcome studies were found.
- **Tertiary.** Regular respiratory follow-up (PMID:42496149), scoliosis monitoring and physiotherapy. Good lighting and fall precautions follow logically from patients' reliance on vision, but are untested.
- **Immunization, public health and prophylactic drugs.** No disease-specific measures found.

---

## 14. Other Species / Natural Disease

- **Natural disease.** None recorded. A search of [OMIA](https://omia.org/results/?search_type=advanced&gene_symbol=PIEZO2) for PIEZO2 returned "No phene records found". Breed and veterinary fields are therefore not applicable.
- **Orthologues.** Mouse *Piezo2* (NCBI Gene 667742; [MGI:1918781](https://www.informatics.jax.org/marker/MGI:1918781)) and rat (RGD:1582973, via HGNC).
- **Conservation.** The roles of PIEZO2 in touch, proprioception, and bladder and gut sensing are shared between mice and humans (PMID:27653382; PMID:33057202; PMID:37541196).
- **Key species difference.** Complete loss is lethal in newborn mice but survivable in humans (PMID:27843126).
- **Transmission.** Not applicable, as this is a genetic disorder.

---

## 15. Model Organisms

| Model | Findings | Recapitulation of DAIPT |
|---|---|---|
| Global or sensory-neuron *Piezo2* knockout mouse | Respiratory distress and neonatal death (PMID:28002412) | Mirrors neonatal respiratory distress, but far more severe |
| Proprioceptor-specific knockout (two lines) | "severely uncoordinated body movements and abnormal limb positions" (PMID:26551544) | Strong for ataxia |
| PValb-Cre; *Piezo2* floxed mouse | Scoliosis, kyphosis and hip dysplasia; curvature was less severe at P90 (PMID:32576830; PMC7311488) | Strong for spine and hip; not hand contractures |
| Prx1-, Col1a1- or Col2a1-Cre; *Piezo2* floxed mouse | No human-like skeletal abnormality (PMID:32576830) | Negative control; supports a neuronal origin |
| Adult sensory neuron and Merkel cell knockout | "an almost complete deficit in light-touch sensation" (PMID:25471886) | Strong for touch loss |
| Skin (Merkel cell) knockout | Reduced static firing; moderately reduced gentle-touch responses (PMID:24717433) | Partial |
| N2434K gene-edited mouse | Impaired sensory neuron mechanical responses (PMID:42636812) | Models a patient hypomorphic allele |
| Bladder and gut *Piezo2* models | Impaired bladder control (PMID:33057202); fast transit (PMID:37541196) | Models visceral features |
| Human stem-cell-derived sensory neurons | Proprioceptor-like and touch-receptor-like cells rely mainly on PIEZO2 (PMID:41364594). Another system modelled inactivating mutations (PMID:31968264) | Cell-level model; suited to variant testing and drug screening |

**Limitations**
- Global knockouts die too early to study later disease.
- Conditional knockouts miss effects in other tissues.
- No model found reproduces the full combination of contractures, distal weakness, neonatal recovery and progressive scoliosis.

**Resources.** MGI lists 21 *Piezo2* mutations/alleles, 13 of them endonuclease-mediated and 8 targeted ([MGI](https://www.informatics.jax.org/marker/MGI:1918781)).

---

## Recent Developments (2023–2026)

- **Larger cohorts** now define the recessive form as clinically distinct from the dominant forms (PMID:40674812; PMID:41780226; PMID:42496149).
- **Visceral and sexual roles** of PIEZO2 were shown in humans in 2023 (PMID:37541196; PMID:37616369).
- **Hypomorphic missense and intronic alleles** widen the variant spectrum beyond classic null variants (PMID:40772608; PMID:42636812).

## Key Gaps and Conflicts

1. No prevalence, survival or quality-of-life data were found.
2. No controlled treatment evidence was found.
3. The origin of congenital contractures and of muscle pathology is unresolved.
4. Nerve conduction may be normal or show sensory neuropathy, so normal studies do not exclude DAIPT.
5. One genetically confirmed child was recorded as having **undisturbed** proprioception and sensation (PMC10768175), at odds with the other reports. This may reflect the difficulty of bedside testing in children, though that is my speculation.
6. Published counts are sometimes inconsistent. The genotype tallies in the abstract of PMID:41780226 do not add up to nine patients.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 50 |
| Resolved | 50 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 50 |
| On topic | 34 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 90 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 9 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 66 |
| Terms named correctly | 65 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014941` (4 mentions) - the report calls it "arthrogryposis, distal, with impaired proprioception and touch", "Mondo"; MONDO calls it **arthrogryposis, distal, with impaired proprioception and touch**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0014941` - called "arthrogryposis, distal, with impaired proprioception and touch", "Mondo"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617146` (3 mentions)
- `MGI:1918781` (4 mentions)
- `RGD:1582973` (1 mention)

### Terms the ontology service could not be reached for

8 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0010830` (1 mention)
- `HP:0002495` (1 mention)
- `HP:0000012` (1 mention)
- `HP:0002019` (1 mention)
- `HP:0002014` (1 mention)
- `UBERON:0002387` (1 mention)
- `MONDO:0007252` (1 mention)
- `NCIT:C15302` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001263` (1 mention)
- `HP:0002136` (1 mention)
- `HP:0000020` (1 mention)
- `UBERON:0001134` (1 mention)
- `HP:0007078` (1 mention)
- `MONDO:0007158` (1 mention)