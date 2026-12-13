---
provider: claude_code
model: claude-haiku-4-5-20251001, claude-opus-5[1m]
cached: false
start_time: '2026-12-05T23:19:58.267443'
end_time: '2026-12-05T23:38:33.308208'
duration_seconds: 1115.04
template_file: templates/disease_pathophysiology_research.md
template_sha: f452f0a9c7e3536175154b9683c45663f686f283
template_variables:
  disease_name: Giant Cell Tumor of Soft Tissue
  mondo_id: MONDO:0006232
  category: ''
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: GCT-ST; Osteoclastoma of soft tissue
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
  web_search_requests: 14
  num_turns: 83
  total_cost_usd: 6.242531999999996
  session_id: 9cf66fca-c5b7-43d2-9efc-74112d05ef42
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 82
  retrieval_calls: 81
  assistant_text_blocks: 4
citation_count: 55
reference_validation:
  total_references: 54
  verified: 54
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 54
  on_topic: 44
  validator_version: 0.8.0
term_validation:
  total_terms: 48
  verified: 30
  not_found: 1
  obsolete: 1
  unverifiable: 16
  confabulation_rate: 0.031
  labels_checked: 3
  labels_matching: 0
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: MONDO:0006232
    reported_labels:
    - MONDO
    ontology_label: giant cell tumor of soft tissue
  - term_id: NCIT:C49107
    reported_labels:
    - NCI Thesaurus
    ontology_label: Giant Cell Tumor of Soft Tissue
  - term_id: EFO:1000281
    reported_labels:
    - EFO
    ontology_label: obsolete_Giant Cell Tumor of Soft Tissue
  unresolved_terms:
  - HP:0003476
  obsolete_terms:
  - term_id: EFO:1000281
    ontology_label: obsolete_Giant Cell Tumor of Soft Tissue
    replaced_by: http://purl.obolibrary.org/obo/MONDO:0006232
  unresolvable_prefixes:
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Giant Cell Tumor of Soft Tissue
- **MONDO ID:** MONDO:0006232 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** GCT-ST; Osteoclastoma of soft tissue
- **Category:** 

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Giant Cell Tumor of Soft Tissue** covering all of the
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

I'll research this disease now. Let me start by loading the search tools.

I'll research Giant Cell Tumor of Soft Tissue now, starting with identifier resolution and core literature.

Let me fetch the core sources in parallel.

**Interpretation note:** This report covers **giant cell tumour of soft tissue (GCT‑ST / GCTST)**, the entity indexed as **MONDO:0006232**, ICD‑O‑3 **9251/1**, NCIT **C49107** — i.e. the WHO "so‑called fibrohistiocytic" soft‑tissue neoplasm first described by Salm and Sissons in 1972. It is **not** tenosynovial giant cell tumour (ORPHA:66627, *CSF1*-driven), **not** giant cell tumour of bone (*H3‑3A*‑driven), and **not** keratin‑positive giant cell‑rich tumour (*HMGA2::NCOR2*‑driven); all three are discussed only as differential diagnoses. Because this is a sporadic somatic neoplasm, several template sections (inheritance, penetrance, carrier frequency, newborn screening, genetic counselling) have no applicable content, and this is stated explicitly rather than filled in.

---

# Giant Cell Tumour of Soft Tissue (GCT‑ST) — Comprehensive Disease Report

## 1. Disease Information

### 1.1 Overview and the causal‑gene question

**There is no established causal gene for giant cell tumour of soft tissue.** The single most important molecular fact about this disease is a *negative* one: GCT‑ST **lacks mutations in *H3‑3A*** (HGNC:4764; formerly *H3F3A*, encoding histone H3.3), the Gly34Trp driver that defines its morphological twin, giant cell tumour of bone. The most recent review states this flatly: *"To date, no pathogenetic mutations or gene fusions have been identified"* (Nishio & Aoki, *Cancer Genomics Proteomics* 2026;23:899–913, [PMID 42674819](https://pubmed.ncbi.nlm.nih.gov/42674819/), DOI 10.21873/cgp.20607; full text at [PMC13531115](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531115/)).

GCT‑ST is defined by WHO as *"a locally aggressive mesenchymal neoplasm of intermediate malignancy that predominantly occurs in the superficial soft tissue of the extremities. It is histologically similar to a giant cell tumor of bone (GCTB) and shows a mixture of round to oval mononuclear cells and osteoclast-like multinucleated giant cells"* (Nishio J, Nakayama S, Koga K, Aoki M. *J Clin Med* 2024;13(10):2870, [PMID 38792412](https://pubmed.ncbi.nlm.nih.gov/38792412/), DOI 10.3390/jcm13102870; full text [PMC11122090](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122090/)).

The MONDO/NCIT definition reads: *"A painless, well circumscribed tumor arising in soft tissue, usually of the upper and lower extremities. Morphologically, it is characterized by a multinodular growth pattern. The cellular infiltrate is composed of mononuclear round or oval cells and multinucleated osteoclast-like giant cells, in a rich vascular stroma. It rarely metastasizes."* (retrieved from [EBI OLS4 — MONDO:0006232](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0006232) and [NCIT:C49107](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FNCIT_C49107)).

### 1.2 Key identifiers (all retrieved this session)

| Resource | Identifier | Source |
|---|---|---|
| MONDO | **MONDO:0006232** | [OLS4 MONDO](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0006232) |
| NCI Thesaurus | **NCIT:C49107** | [OLS4 NCIT](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FNCIT_C49107) |
| ICD‑O‑3 morphology | **9251/1** (uncertain/borderline malignancy) | MONDO + NCIT xrefs |
| UMLS CUI | **C0334553** | MONDO, NCIT, MedGen xrefs |
| MedGen | **87264** | [MedGen 87264](https://www.ncbi.nlm.nih.gov/medgen/87264) |
| SNOMED CT | **82125002**; **1295264007** | MedGen cross‑references |
| EFO | **EFO:1000281** | MONDO xref |
| WHO classification | *WHO Classification of Soft Tissue and Bone Tumours*, 5th ed., IARC, Lyon, 2020, pp. 141–142; category **"so‑called fibrohistiocytic tumours"**, biological potential **"intermediate (rarely metastasising)"** | Sbaraglia M, Bellan E, Dei Tos AP. *Pathologica* 2020/2021;113(2), DOI [10.32074/1591-951X-213](https://old.pathologica.it/article/view/213) |

**Identifiers NOT found / not applicable:**
- **OMIM** — no OMIM cross‑reference is present in the MONDO, NCIT or MedGen records retrieved. GCT‑ST is a sporadic somatic neoplasm, not a Mendelian phenotype; an OMIM entry is not expected.
- **Orphanet** — an OLS4 search across ORDO returned **no dedicated ORPHA code for GCT‑ST**. The only closely related ORDO terms retrieved were **ORPHA:66627** (tenosynovial giant cell tumour — a *different* entity) and the broad grouping **ORPHA:71209** "rare soft tissue tumour."
- **MeSH** — there is **no MeSH descriptor specific to GCT‑ST**. The nearest descriptor retrieved is **D005870 "Giant Cell Tumors"** (tree C04.557.450.565.380), defined as bone and soft tissue growths *"characterized by the presence of giant cells"*; **D018212** is "Giant Cell Tumor of Bone" (a different entity) and **D013586** is "Synovitis, Pigmented Villonodular" (tenosynovial GCT) (NCBI MeSH via E‑utilities).
- **ICD‑11** — a dedicated ICD‑11 MMS stem code could **not be confirmed** in this session (the WHO ICD‑11 browser is JavaScript‑rendered and the API requires authentication). A web search returned the claim that 2F7B/XH4TC2 denotes giant cell tumour **of bone**, not the soft‑tissue entity; I could not verify this against WHO directly and therefore do not assert an ICD‑11 code.

### 1.3 Synonyms and alternative names

From NCIT:C49107 and MONDO:0006232 synonym lists (verified this session):
- **GCT‑ST / GCTST** (abbreviation)
- **Osteoclastoma of soft tissue**
- **Giant cell tumor of soft parts, NOS**
- **Giant cell tumor of low malignant potential**

Historical / superseded terms from the primary literature:
- **"Malignant giant cell tumor of soft parts (MGCT)"** — the original designation of Guccion & Enzinger (*Cancer* 1972;29:1518–29, PMID 5031245), now restricted to histologically high‑grade lesions.
- **"Malignant fibrous histiocytoma, giant cell type" / "giant cell MFH"** — abandoned. Sbaraglia et al. note: *"Giant cell MFH is currently replaced by three distinct tumour types: giant cell tumour of soft tissues, extraskeletal osteosarcoma and giant cell rich osteosarcoma"* (DOI 10.32074/1591-951X-213).
- **"Soft tissue giant cell tumor of low malignant potential"** — proposed by Folpe AL, Morris RJ, Weiss SW, *Mod Pathol* 1999;12(9):894–902 ([PMID 10496598](https://pubmed.ncbi.nlm.nih.gov/10496598/)).

### 1.4 Nature of the evidence base

**All disease‑level knowledge for GCT‑ST derives from aggregated pathology‑archive case series and individual case reports — not from EHR cohorts or disease registries.** The defining studies are consultation‑file series of 15–31 cases (Folpe 1999 n=31; Oliveira 2000 n=22; O'Connell 2000 n=18; Lee 2017 n=15; Mancini 2017 n=8). The *only* population‑level dataset retrieved is a SEER analysis, and it pools malignant giant cell tumour of **bone or** soft tissue into a single category (Chen W, Yan Z, Tirumala V. *J Orthop Res* 2020;38(10):2139–48, [PMID 32293747](https://pubmed.ncbi.nlm.nih.gov/32293747/)). A PubMed search for SEER‑based studies of GCT‑ST specifically returned **zero results**. This is a critical caveat for any epidemiological figure in Section 9.

---

## 2. Etiology

### 2.1 Disease causal factors

**Primary cause: unknown.** GCT‑ST is a sporadic clonal (presumed) mesenchymal neoplasm with no identified initiating genetic lesion, no environmental trigger, and no infectious association in the retrieved literature.

The definitive negative finding is from Lee JC, Liang CW, Fletcher CDM. *Mod Pathol* 2017;30(5):728–733 ([PMID 28084336](https://pubmed.ncbi.nlm.nih.gov/28084336/), DOI 10.1038/modpathol.2016.236). Verbatim abstract:

> *"Point mutations of the H3F3A gene (coding for a histone H3.3 protein) at the Gly34 codon, mostly G34W resulting from a GGG>TGG nucleotide change, have recently been identified in a vast majority of giant cell tumors of bone. To delineate the possible pathogenic linkage between both tumor types, we analyzed the H3F3A genotypes in a series of 15 giant cell tumors of soft tissue by Sanger sequencing and found no mutation in any case. We then sequenced cognate histone H3 genes with an identical nucleotide sequence ('GGG') at the codon Gly34, including the H3F3B, H3F3C, HIST2H3A, HIST2H3C, and HIST2H3D genes, and no somatic mutation was detected. These results reveal that giant cell tumors of soft tissue are probably genetically distinct from their bone counterparts and suggest that they might be pathogenically unrelated. Given the prominence of non-neoplastic cells in these tumors and the limitations of the current study, however, analyses using more sensitive techniques might be required to solve the issue."*

Independently replicated by Mancini I, Righi A, Gambarotti M, Picci P, Dei Tos AP, Billings SD, Simi L, Franchi A. *Histopathology* 2017;71(3):453–460 ([PMID 28477388](https://pubmed.ncbi.nlm.nih.gov/28477388/), DOI 10.1111/his.13249): *"None of the seven GCT-STs that could be analysed showed H3F3A mutations, whereas 14 GCT-Bs (93.3%) were mutated."*

For contrast, the GCTB driver (Behjati S et al. *Nat Genet* 2013;45:1479–82, [PMID 24162739](https://pubmed.ncbi.nlm.nih.gov/24162739/)): *"in 92% (49/53) of giant cell tumors of bone, we found histone H3.3 alterations exclusively in H3F3A, leading to p.Gly34Trp or, in one case, p.Gly34Leu alterations. The mutations were restricted to the stromal cell population and were not detected in osteoclasts or their precursors."* — GCT‑ST shares the morphology but **not** this mechanism.

### 2.2 Risk factors

**Genetic risk factors:**
- No germline susceptibility locus, GWAS signal, or familial clustering has been reported for GCT‑ST in any source retrieved. No ClinVar/ClinGen gene–disease validity assertion exists for this entity.
- **One** germline‑relevant observation: a **splicing variant of *PALB2*** (HGNC:26144) was detected by next‑generation sequencing in a single case of metastatic orbital GCT‑ST (Rajaii F, Aronow ME, Campbell AA, Boahene KDO, Gallia GL, Rodriguez FJ. *JAMA Ophthalmol* 2020;138(12):1322–1324, [PMID 33090178](https://pubmed.ncbi.nlm.nih.gov/33090178/), DOI 10.1001/jamaophthalmol.2020.4308). The 2024 review notes this as *"a splicing variant of partner and localizer of BRCA2 (PALB2)"* in one metastatic case. **n=1; somatic versus germline origin was not clarified in the retrieved record; this is not established as a risk factor.**

**Environmental / demographic risk factors:**
- **Age** — peak incidence in the **fifth decade**; the 2024 review gives a range of **5–89 years** (PMID 38792412). Oliveira's series: 5–80 years, median 43 (PMID 10680893); O'Connell's: 25–89, mean 54 (PMID 10716152); Folpe's: 14–84, mean 40 (PMID 10496598).
- **Sex** — *"No gender predilection"* (PMID 38792412). Oliveira: 12 male / 10 female; O'Connell: 8 men / 10 women; Folpe: 19 female / 12 male. See Section 9.
- **No** association with radiation, occupational exposure, smoking, alcohol, diet, trauma, or prior bone GCT has been reported. O'Connell explicitly documented that *"In each patient the skeleton was normal and there was no history of prior osseous GCT."*

### 2.3 Protective factors

**None identified.** No genetic protective variants, no dietary, lifestyle or pharmacological chemoprevention data exist for GCT‑ST in any source retrieved. A gnomAD/Cochrane/USPSTF search frame is not meaningful for a sporadic tumour with no known predisposition locus.

### 2.4 Gene–environment interactions

**No data.** No CTD, PheGenI, or GxE database entries for GCT‑ST were retrievable, and no published study addresses gene–environment interaction for this entity.

---

## 3. Phenotypes

GCT‑ST produces a **monosymptomatic local phenotype**: a mass. There is no syndromic, systemic, metabolic, neurological, or laboratory phenotype. The HPO is poorly suited to this entity — it is a localised neoplasm, not a constitutional phenotype — and only generic neoplasia terms apply.

### 3.1 Core phenotype table

| Phenotype | Type | Frequency | Onset | Severity | Progression | Suggested HPO |
|---|---|---|---|---|---|---|
| **Painless soft‑tissue mass** | Clinical sign / physical manifestation | Near‑universal; *"a painless growing mass was the most common complaint"* (PMID 10680893); *"Most common symptom is a painless, slow-growing mass in a superficial location"* (PMID 31323108) | Adult (peak 5th decade); paediatric cases documented down to age 3 | Mild–moderate (mass effect only) | Slowly progressive over 2–12 months | **HP:0031459** (Soft tissue neoplasm)¹ |
| **Superficial / subcutaneous location** | Physical manifestation | **86.4%** superficial (Oliveira, PMID 10680893); 11/18 superficial vs 7/18 deep (O'Connell, PMID 10716152); 16 superficial / 13 deep (Folpe, PMID 10496598) | — | — | — | **HP:0008069** (Neoplasm of the skin)¹ for cutaneous/dermal cases |
| **Extremity predilection** | Localisation | Lower limb **50%**, trunk **31.8%**, upper limb **13.6%** (Oliveira); *"Approximately two-thirds arise in upper/lower extremities"* (PMID 38792412) | — | — | — | — |
| **Well‑circumscribed, multinodular mass** | Imaging/gross sign | Circumscribed **72.7%**; multinodular **86.4%** (Oliveira) | — | — | — | — |
| **Small tumour size** | Physical measurement | Range **0.7–10 cm**; Oliveira 1–10 cm; Folpe 0.7–6.5 cm (mean 2.1); O'Connell 0.8–9.0 cm | — | — | — | — |
| **Peripheral/metaplastic ossification** | Radiological + histological sign | Metaplastic bone in **~40–50%** (PMID 38792412); 40.1% in Oliveira; *"Nine tumors were partially surrounded by a shell of reactive bone"* (9/18, O'Connell) | — | — | — | **HP:0003837**‑family (soft‑tissue ossification) is anatomically restricted; no precise HPO term exists |
| **Pain / acute inflammatory presentation** | Symptom | **Atypical but reported** — a 9‑year‑old presented with *"acute left buttock pain and difficulty walking"* mimicking septic arthritis (Hagino T et al. *JBJS Case Connect* 2025;15(3), [PMID 40966367](https://pubmed.ncbi.nlm.nih.gov/40966367/)) | Paediatric | Moderate–severe | Acute/subacute | **HP:0003476**‑type pain terms not specific; no dedicated term |
| **Local recurrence** | Disease course | **6.2–21%** (PMID 38792412, PMID 42674819) | Post‑operative | Moderate | Episodic | — |
| **Pulmonary metastasis** | Complication | Up to **6.2%** in conventional GCT‑ST; higher in high‑grade variants | Months–years after primary | Severe/fatal | Progressive | **HP:0100526** (Neoplasm of the lung) — label verified by concept, ID **not independently verified in this session** |

¹ HP:0031459 "Soft tissue neoplasm", HP:0030448 "Soft tissue sarcoma", and HP:0008069 "Neoplasm of the skin" were **retrieved and verified** via the [HPO API](https://ontology.jax.org/api/hp/search?q=soft%20tissue%20neoplasm). Other HP IDs in this report that are not marked as verified should be re‑checked before ingestion.

### 3.2 Symptom duration and onset pattern

- Oliveira 2000 (PMID 10680893): *"Duration of symptoms ranged from 2 to 12 months (median, 4.5 months)."*
- Nishio 2024 (PMID 38792412): *"2 to 12 months, with a mean duration of 6.1 months."*
- Onset pattern: **insidious / chronic**, with rare acute presentations (above).

### 3.3 Laboratory abnormalities

**None characteristic.** No serum, urine, enzyme, or LOINC‑codable biomarker abnormality is described for GCT‑ST in any retrieved source. Note that in the acute‑presentation mimics, CRP and synovial WBC elevation reflect the inflammatory/necrotic reaction, not a tumour marker (cf. the intra‑articular tumour series, Graif N et al. *BMC Musculoskelet Disord* 2026;27(1):675, [PMID 42249292](https://pubmed.ncbi.nlm.nih.gov/42249292/), which concerned TGCT, not GCT‑ST).

### 3.4 Behavioural phenotype

**Not applicable.** No DSM/RDoC‑codable behavioural manifestation.

### 3.5 Quality‑of‑life impact

**No GCT‑ST‑specific QoL data exist.** No EQ‑5D, SF‑36, PROMIS, or disease‑specific PRO study for GCT‑ST was retrievable. The only functional‑outcome instrument encountered in the adjacent giant‑cell‑tumour literature is the **International Society of Limb Salvage (ISOLS/MSTS) score**, reported for tenosynovial GCT in the Japanese Bone and Soft Tissue Tumor registry (Takeuchi A et al. *Int J Clin Oncol* 2026;31(11):2666–72, [PMID 42640375](https://pubmed.ncbi.nlm.nih.gov/42640375/)) — a **different entity**, cited here only to indicate the instrument that would be appropriate. Inferred (not measured) QoL burden: limited, given small superficial tumours cured by excision; substantial in the rare unresectable head/neck, orbital and visceral cases requiring mutilating surgery or systemic therapy.

---

## 4. Genetic / Molecular Information

### 4.1 Causal genes

**None.** This is the defining molecular feature of GCT‑ST and should be recorded explicitly in any knowledge base:

> *"GCTST lacks mutations of the H3.3 histone A gene that are present in the vast majority of giant cell tumors of bone… To date, no pathogenetic mutations or gene fusions have been identified."* — Nishio & Aoki 2026, PMID 42674819

Genes **sequenced and found wild‑type** in GCT‑ST (Lee 2017, PMID 28084336; Sanger sequencing, n=15):
- ***H3‑3A*** (*H3F3A*) — **HGNC:4764** (verified via [HGNC REST](https://rest.genenames.org/))
- ***H3‑3B*** (*H3F3B*)
- ***H3‑4*** (*H3F3C*)
- ***H2BC*** cluster homologues *HIST2H3A*, *HIST2H3C*, *HIST2H3D*

### 4.2 Reported somatic variants (all n=1 anecdotes; none recurrent)

| Gene | HGNC ID (verified) | Alteration | Context | Source |
|---|---|---|---|---|
| ***PALB2*** | HGNC:26144 | Splicing variant | Metastatic orbital GCT‑ST | Rajaii 2020, [PMID 33090178](https://pubmed.ncbi.nlm.nih.gov/33090178/) |
| ***PIK3CA*** | HGNC:8975 | Mutation (specific variant not stated in retrieved record) | Primary renal GCT‑ST with peritoneal dissemination / malignant transformation | Hata C et al. *Diagnostics* 2023;13(4):752, [PMID 36832239](https://pubmed.ncbi.nlm.nih.gov/36832239/) |
| ***CDKN2A/B*** | CDKN2A HGNC:1787 | Deletion | same case | PMID 36832239 |
| ***MTAP*** | HGNC:7413 | Deletion | same case (co‑deleted with CDKN2A, as expected from 9p21 locus architecture) | PMID 36832239 |
| ***KDM6A*** | HGNC:12637 | Deletion | same case | PMID 36832239 |

**ACMG/AMP classification:** not applicable — these are somatic findings in single tumours, not germline variants. **No ClinVar submission, no gnomAD allele frequency, no COSMIC recurrent hotspot** is attributable to GCT‑ST as an entity. Functional consequence is inferable but undemonstrated: *PALB2* splice disruption → loss of homologous‑recombination function; *CDKN2A/B* and *KDM6A* deletion → loss of function (tumour suppressor); *PIK3CA* mutation → presumed gain of function. **All of these are inferences from gene‑level knowledge, not experiments in GCT‑ST.**

### 4.3 Chromosomal abnormalities

A single cytogenetic study exists. Guo H, Garcia RA, Perle MA, Amodio J, Greco MA. *Pediatr Dev Pathol* 2005;8:718–24 ([PMID 16328671](https://pubmed.ncbi.nlm.nih.gov/16328671/)), verbatim:

> *"No cytogenetic chromosomal abnormalities have been reported in the literature of GCTST. Interestingly, the osseous counterpart of giant cell tumor, which shares similar histologic features, quite often displays a telomeric association at the cytogenetic level, a finding that has never been reported in GCTST. We report the case of a 12-year-old girl with GCTST of the right leg that metastasized to the lung. Cytogenetic studies from the primary tumor showed the phenomenon of telomeric association involving multiple chromosomes."*

So: **telomeric associations involving multiple chromosomes, n=1.** No recurrent translocation, no fusion gene, no aneuploidy pattern. Karyotype/FISH/CMA have no established diagnostic role.

### 4.4 Modifier genes

**None identified.**

### 4.5 Epigenetic information

**No GCT‑ST‑specific epigenomic data were retrievable.** Genome‑wide DNA methylation classification is now routine for sarcoma (Koelsche C et al., *Nat Commun* 2021;12:498, "Sarcoma classification by DNA methylation profiling", trained on *"1077 methylation profiles… comprising 62 tumour methylation classes"* — [DOI 10.1038/s41467-020-20603-4](https://www.nature.com/articles/s41467-020-20603-4)), but **I could not verify whether a GCT‑ST methylation class is among the 62** (the Nature full text redirected to an authentication gate). This is a concrete, named gap worth flagging: *a dedicated methylation class for GCT‑ST has not been demonstrated in any source I could retrieve.*

By contrast, the GCTB epigenome is well characterised (H3.3‑G34W produces a *"globally altered epigenetic landscape and delayed osteogenic differentiation"*, [PMC7591516](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7591516/)) — and this mechanism **does not apply to GCT‑ST** because the mutation is absent.

### 4.6 Molecular contrast with the differential‑diagnosis entities (diagnostically essential)

| Entity | Molecular driver | Source |
|---|---|---|
| **GCT‑ST** | **None known** | PMID 42674819, 28084336, 28477388 |
| Giant cell tumour of **bone** | ***H3‑3A* p.Gly34Trp** (92–93%) | Behjati 2013 [PMID 24162739](https://pubmed.ncbi.nlm.nih.gov/24162739/); Mancini 2017 (14/15, 93.3%) |
| **Tenosynovial** GCT | ***CSF1*** rearrangement (1p13.3) in **72%**, commonest partner **COL6A3**; ***CBL*** exon 8–9 mutations in **29–35%** | Nishio & Aoki 2026, PMID 42674819 |
| **Keratin‑positive giant cell‑rich tumour** (KPGCT) | ***HMGA2::NCOR2*** fusion (HGNC:5009 / HGNC:7673); high *CSF1* expression | Nishio J et al. *Cancers* 2024;16:1940, [PMID 38792018](https://pubmed.ncbi.nlm.nih.gov/38792018/); Dehner et al., [PMC8295036](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8295036/) |
| Undifferentiated pleomorphic sarcoma w/ giant cells | Complex, non‑recurrent cytogenetics | PMID 38792412 |

---

## 5. Environmental Information

- **Environmental factors:** none known. No toxin, radiation, pollutant, or occupational exposure has been linked to GCT‑ST in any retrieved source. No CTD entry for this disease was retrievable.
- **Lifestyle factors:** none known. No smoking, diet, alcohol, or exercise association reported.
- **Infectious agents:** none. GCT‑ST has no known infectious aetiology. One cautionary report concerns *mis*diagnosis in the opposite direction — **chromoblastomycosis misdiagnosed as GCT‑ST** in a kidney transplant recipient (Wang SK, Cowper SE, Ko CJ. *J Am Acad Dermatol* 2025;92(3):668–669, [PMID 39549847](https://pubmed.ncbi.nlm.nih.gov/39549847/)) — i.e. a fungal granulomatous process can imitate the histology, which is a diagnostic pitfall rather than an aetiological link.

---

## 6. Mechanism / Pathophysiology

### 6.1 Ordered causal chain

The mechanism below is **partly demonstrated and partly inferred**, and I mark each step. The pivotal experimental work is Lau YS, Sabokbar A, Gibbons CL, Giele H, Athanasou N. *Hum Pathol* 2005;36:945–54 ([PMID 16153456](https://pubmed.ncbi.nlm.nih.gov/16153456/), DOI 10.1016/j.humpath.2005.07.005) — primary human tumour cell culture plus functional resorption assays.

1. **An unidentified initiating somatic lesion** arises in a mesenchymal precursor in soft tissue → **leads to** clonal expansion of a mononuclear stromal cell population. *[INFERRED — the lesion is unknown; by analogy with GCTB the stromal cell is assumed to be neoplastic, but clonality in GCT‑ST has not been demonstrated. Lee 2017 explicitly warns that "the prominence of non-neoplastic cells in these tumors" limits mutation detection.]*

2. The neoplastic mononuclear stromal cells **acquire an osteoblast‑like phenotype** → **results in** expression of alkaline phosphatase (ALP), **RUNX2** (HGNC:10472), and — at low level relative to GCTB — **SATB2** (HGNC:21637). *[DEMONSTRATED: Lau 2005 — "The mononuclear stromal cells derived from GCTB and GCTST exhibited an osteoblast phenotype, expressing alkaline phosphatase"; Mancini 2017 — "All eight GCT-STs were positive for RANK and RUNX2, whereas RANKL and SATB2 were detected in only two cases (25%)".]*

3. These stromal cells **express RANKL** (*TNFSF11*, HGNC:11926) → **which binds RANK** (*TNFRSF11A*, HGNC:11908) on monocyte/macrophage‑lineage precursors recruited into the lesion → **drives** their fusion and differentiation into multinucleated osteoclasts. *[DEMONSTRATED: Lau 2005 — "the receptor activator for nuclear factor kappaB ligand (RANKL), a factor that is essential for osteoclast formation."]*

   - **Branch point:** RANKL expression in GCT‑ST is markedly **lower** than in GCTB (25% vs higher, Mancini 2017), yet the giant cells still accumulate abundantly. *[This quantitative discrepancy is unexplained and is a genuine open question — it suggests either RANKL‑independent contributions or a lower RANKL threshold in soft tissue.]*

4. The same stromal cells **co‑express osteoprotegerin** (OPG, *TNFRSF11B*, HGNC:11909), the decoy receptor that sequesters RANKL, and **TRAIL** (*TNFSF10*, HGNC:11925) → **establishing** a local RANKL/OPG rheostat that sets the rate of osteoclastogenesis. *[DEMONSTRATED: Lau 2005 — "These cells also expressed osteoprotegerin (OPG), an inhibitor of osteoclastogenesis, and TRAIL, a receptor that binds OPG."]*

5. The resulting multinucleated cells **are functionally competent osteoclasts**, not inert reactive giant cells → **they express TRAP and the vitronectin receptor (αvβ3 integrin) and perform lacunar resorption**. *[DEMONSTRATED: Lau 2005 — "Giant cells in GCTB and GCTST exhibited an osteoclast phenotype expressing tartrate-resistant acid phosphatase and vitronectin receptor and being capable of lacunar resorption."]*

6. Osteoclastic resorptive activity → **produces** the osteolysis/bone erosion seen when GCT‑ST abuts bone, and contributes to the local aggressiveness. *[DEMONSTRATED/INFERRED: Lau 2005 — "RANKL expression by osteoblastlike mononuclear stromal cells in these tumors stimulates osteoclast formation and resorption; this would account for the osteolysis associated with these giant-cell-rich tumors."]*

7. In parallel, the osteoblast‑like stromal compartment **deposits metaplastic bone**, typically at the nodule periphery → **producing** the characteristic peripheral "eggshell" mineralisation and the gritty gross texture, present in **~40–50%** of cases. *[DEMONSTRATED by histology: PMID 38792412; Oliveira 40.1%, PMID 10680893.]*

8. A rich, thin‑walled vascular stroma with stromal haemorrhage (**50%** of cases) **leads to** aneurysmal‑bone‑cyst‑like cystic change (**27%**) and, on MRI, **fluid–fluid levels**. *[DEMONSTRATED: Oliveira 2000; Meana Moris et al., *Eur Radiol* 2010;20:1539–43, cited as ref 22 in PMID 38792412.]*

9. The expanding multinodular mass **presents clinically** as a painless, slowly enlarging superficial lump. *[DEMONSTRATED.]*

10. **Malignant branch:** in a minority of tumours, acquisition of additional lesions — in the single sequenced case, ***PIK3CA* mutation plus *CDKN2A/B*, *MTAP* and *KDM6A* deletions** → **leads to** loss of cell‑cycle restraint and chromatin‑regulatory control → **results in** nuclear pleomorphism, high mitotic rate (mean 25/10 HPF vs 3/10 HPF in benign cases), necrosis → **and thence** haematogenous dissemination, preferentially to lung. *[PARTLY DEMONSTRATED (morphology, O'Connell 2000); the genomic step is n=1 and the causal link to malignancy is INFERRED, not shown — PMID 36832239.]*

### 6.2 Molecular pathways

- **RANK–RANKL–OPG / NF‑κB osteoclastogenesis axis** — the only pathway with direct functional evidence in GCT‑ST (Lau 2005). Suggested GO terms (all **verified** via OLS4): **GO:0030316** osteoclast differentiation; **GO:0072674** multinuclear osteoclast differentiation; **GO:0045672** positive regulation of osteoclast differentiation; **GO:0072675** osteoclast fusion; **GO:0045453** bone resorption; **GO:0046849** bone remodeling.
- **PI3K–AKT** — implicated only by the single *PIK3CA*‑mutant malignant case (PMID 36832239). Not established.
- **Homologous recombination / DNA damage response** — implicated only by the single *PALB2* case (PMID 33090178). Not established.
- **MAPK, Wnt, mTOR, Hedgehog** — **no evidence** in GCT‑ST. Do not annotate.
- **CSF1–CSF1R** — this axis drives tenosynovial GCT and KPGCT, **not** GCT‑ST; GCT‑ST lacks *CSF1* rearrangement (PMID 42674819). Important negative for knowledge‑base disambiguation.

### 6.3 Cellular processes

Cell fusion and multinucleation; monocyte/macrophage recruitment; osteoclast‑mediated lacunar resorption; osteoblastic/osteogenic metaplasia; angiogenesis (richly vascular stroma); haemorrhage and secondary cyst formation. Apoptosis is relevant therapeutically — bisphosphonates *"induce apoptosis of stromal tumor cells in giant cell tumor of bone"* (Cheng YY et al. *Calcif Tissue Int* 2004;75:71–77, ref 45 in PMID 38792412) — but this was shown in GCTB, not GCT‑ST.

### 6.4 Protein dysfunction

**No altered protein structure is known in GCT‑ST.** Unlike GCTB (where H3.3‑G34W is a histone‑tail substitution altering chromatin and RNA processing — see [Sci Rep 2017, s41598-017-13887-y](https://www.nature.com/articles/s41598-017-13887-y)), GCT‑ST has no identified mutant protein. The relevant proteins (RANK, RANKL, OPG, RUNX2, TRAP/ACP5, αvβ3) appear **structurally normal but dysregulated in expression/localisation**.

### 6.5 Metabolic, immune, biochemical

- **Metabolic changes:** no data (no HMDB/metabolomics study of GCT‑ST exists).
- **Immune system involvement:** the giant cells are monocyte/macrophage‑lineage derived; CD68 is strongly and diffusely positive in giant cells and focally in mononuclear cells; **CD14** marks only mononuclear elements whereas **CD33** is expressed by giant cells and a subset of mononuclear cells (Mancini 2017, verbatim: *"CD14 was detected only in mononuclear elements, whereas multinucleated giant cells and a proportion of the mononuclear population expressed CD33."*). This is tumour‑associated myeloid recruitment, **not autoimmunity and not immunodeficiency**. **PD‑L1 status in GCT‑ST is unknown** — *"No current studies on PD-L1 expression in GCTST"* (PMID 38792412); in GCTB, PD‑L1 expression in ~28% of cases associates with shorter recurrence‑free survival (Metovic J et al. *Cancer Immunol Immunother* 2020;69:1905–16, ref 59).
- **Biochemical abnormalities:** no enzyme deficiency, receptor defect, or channelopathy. TRAP (ACP5) and ALP are *markers* of the osteoclast/osteoblast phenotypes, not defective enzymes.

### 6.6 Molecular profiling — status by modality

| Modality | Status for GCT‑ST |
|---|---|
| Genomics / targeted NGS | Two single cases only (PMID 33090178; PMID 36832239). No cohort study. |
| Transcriptomics (GEO/ArrayExpress) | **No dataset retrieved.** No RNA‑seq study of GCT‑ST found. |
| Proteomics (PRIDE/ProteomeXchange) | **None.** Protein‑level data are limited to immunohistochemistry panels. |
| Metabolomics / lipidomics | **None.** |
| Epigenomics / methylation | **None specific** (see 4.5). |
| Single‑cell / spatial transcriptomics | **None.** |
| Functional genomics (CRISPR/RNAi, DepMap) | **None** — no GCT‑ST cell line exists (Cellosaurus search for "giant cell tumor of soft tissue" returned **0 hits**). |

This modality table is itself a useful knowledge‑base entry: GCT‑ST is one of the least molecularly characterised entities in the WHO soft‑tissue classification.

### 6.7 Suggested Cell Ontology terms (all verified via OLS4)

- **CL:0000092** osteoclast — the multinucleated component
- **CL:0000779** multinuclear osteoclast
- **CL:0000778** mononuclear osteoclast
- **CL:0000576** monocyte / **CL:0000235** macrophage (precursor pool) — *labels standard; IDs not independently verified this session*
- **CL:0000062** osteoblast (phenotype adopted by the stromal cells) — *ID not independently verified this session*

---

## 7. Anatomical Structures Affected

### 7.1 Organ level

**Primary site — superficial soft tissue of the limbs.** *"Approximately two-thirds arise in upper/lower extremities; can occur in trunk, head/neck"* (PMID 38792412). Oliveira's distribution (n=22): **lower limbs 50%, trunk 31.8%, upper limbs 13.6%** (PMID 10680893). Folpe's (n=31): *"Most occurred on the arm or hand (n = 16)"* (PMID 10496598). O'Connell's (n=18): extremities 14, trunk/abdomen/pelvis 4 (PMID 10716152).

**Depth:** superficial (dermal/subcutaneous) in **86.4%** (Oliveira); 11/18 superficial vs 7/18 deep (O'Connell); intramuscular cases documented (Yammine K, Dib EY, Ghanem MB. *Clin Case Rep* 2025;13:e70371, [PMID 40161038](https://pubmed.ncbi.nlm.nih.gov/40161038/)).

**Documented unusual / visceral primary sites (each a published case report, 2017–2026):**

| Site | Reference |
|---|---|
| Thyroid gland | Chen J et al. *J Med Case Rep* 2024;18:123, [PMID 38515205](https://pubmed.ncbi.nlm.nih.gov/38515205/) |
| Nasopharynx | Nepucpan EB, Sacdalan DB. *Cancer Treat Res Commun* 2020;23:100171, [PMID 32179497](https://pubmed.ncbi.nlm.nih.gov/32179497/) |
| Kidney (with peritoneal dissemination) | Hata C et al. *Diagnostics* 2023;13:752, [PMID 36832239](https://pubmed.ncbi.nlm.nih.gov/36832239/) |
| Renal pelvis | Ou Y et al. *Medicine* 2026;105:e50142, [PMID 42566557](https://pubmed.ncbi.nlm.nih.gov/42566557/) |
| Colon | Lee SW et al. *BMC Gastroenterol* 2022;22:317, [PMID 35761215](https://pubmed.ncbi.nlm.nih.gov/35761215/) |
| Uterus | Jiang Y et al. *Medicine* 2023;102:e35414, [PMID 37861517](https://pubmed.ncbi.nlm.nih.gov/37861517/) |
| Common hepatic duct | Nguyen KT et al. *Int J Surg Pathol* 2026;34:793–798, [PMID 41334783](https://pubmed.ncbi.nlm.nih.gov/41334783/) |
| Breast | Sawa A et al. *J Med Ultrason* 2019;46:257–261, [PMID 30062496](https://pubmed.ncbi.nlm.nih.gov/30062496/) |
| Orbit | Rajaii F et al. *JAMA Ophthalmol* 2020;138:1322–24, [PMID 33090178](https://pubmed.ncbi.nlm.nih.gov/33090178/) |
| Periocular skin (3‑year‑old) | Hogeboom AG et al. *Am J Dermatopathol* 2021;43:939–941, [PMID 34291745](https://pubmed.ncbi.nlm.nih.gov/34291745/) |
| Mediastinum | Hu Q, Peng J, Xia L. *World J Surg Oncol* 2017;15:137 (ref 19 in PMID 38792412) |
| Periosteum of tibia | Ahmed SK, Shehzad MN. *Pak J Med Sci* 2024;40:S97–S99, [PMID 38328648](https://pubmed.ncbi.nlm.nih.gov/38328648/) |
| Head & neck generally (12‑case review) | Hafiz SM et al. *Int J Health Sci* 2018;12(4):88–91, [PMID 30022909](https://pubmed.ncbi.nlm.nih.gov/30022909/) |

**Secondary organ involvement:** **lung** is the dominant metastatic site (PMID 38792412; Guo 2005 PMID 16328671; Lin X, Wan R, Ye T. *Asian J Surg* 2024;47:2693–94, [PMID 38531738](https://pubmed.ncbi.nlm.nih.gov/38531738/)). Peritoneal dissemination has been reported once (PMID 36832239).

**Body systems:** musculoskeletal/integumentary primarily; respiratory secondarily (metastasis). No cardiovascular, neurological, endocrine‑functional, or digestive systemic involvement beyond local mass effect at visceral sites.

### 7.2 Tissue and cell level

- **Tissues:** dermis and subcutis/hypodermis; superficial and deep fascia; skeletal muscle (intramuscular cases); periosteum; organ stroma at visceral sites.
- **Cell populations:** mononuclear round‑to‑oval stromal cells with osteoblast‑like phenotype; osteoclast‑like multinucleated giant cells; foamy macrophages (**68%** of cases, PMID 38792412); siderophages; endothelial cells of the rich vascular network.

### 7.3 Subcellular level

No disease‑specific compartment is implicated. Mechanistically relevant GO cellular components would be the **ruffled border** and **sealing zone** of the resorbing osteoclast (functionally demonstrated by the lacunar resorption assays in Lau 2005) — *GO IDs for these components were not retrieved this session and should be looked up before ingestion.*

### 7.4 Localisation and lateralisation

**Unilateral and solitary** in essentially all reported cases; no bilateral, symmetric, or multifocal presentation is described in the retrieved literature. Tumours are well circumscribed (72.7%) and multinodular (86.4%) (PMID 10680893).

**Suggested UBERON terms (verified via OLS4):**
- **UBERON:0002072** hypodermis
- **UBERON:0002190** subcutaneous adipose tissue
- **UBERON:0011818** superficial fascia
- **UBERON:0002048** lung (metastatic site)
- Upper limb / lower limb / skeletal muscle tissue — standard UBERON terms exist but **their IDs were not individually verified this session**; look up before ingestion.

---

## 8. Temporal Development

### 8.1 Onset

- **Typical age:** adult, peak **fifth decade** (PMID 38792412; PMID 42674819: *"a peak incidence in the fifth decade of life, with no sex predominance"*).
- **Full reported range:** **5–89 years** (PMID 38792412). Youngest well‑documented case: **3 years** (periocular, PMID 34291745). A 9‑year‑old hip case is reported (PMID 40966367); a 12‑year‑old with pulmonary metastasis (PMID 16328671).
- **Congenital/neonatal onset:** not reported.
- **Onset pattern:** **insidious, chronic** — painless slowly enlarging mass over 2–12 months (median 4.5 months, Oliveira; mean 6.1 months, Nishio). **Acute presentation is exceptional** and has mimicked septic arthritis (PMID 40966367).

### 8.2 Staging and grading

There is **no GCT‑ST‑specific staging system.** Two practical grades are used in the literature:
- **Conventional / low‑grade GCT‑ST** — mild‑to‑moderate nuclear atypia, mean 2–3 mitoses/10 HPF (Folpe) or median 9.5/10 HPF (Oliveira), no necrosis, no marked pleomorphism. O'Connell's benign group: *"mean, three mitoses per 10 high-power fields."*
- **Malignant / high‑grade GCT‑ST** — *"the mononuclear cells exhibited anisocytosis, nuclear atypia, pleomorphism, and readily detectable mitoses including atypical forms (mean, 25 mitoses per 10 HPF)"* (O'Connell 2000, PMID 10716152); frequent necrosis (PMID 38792412).

AJCC soft‑tissue sarcoma staging may be applied to malignant cases but is not validated for this entity. Campanacci grading is a **bone** GCT system and does not apply.

### 8.3 Progression

- **Rate:** slow. Mean symptom duration before presentation 6.1 months.
- **Course pattern:** **episodic/recurrent after incomplete excision**, otherwise **stable after complete excision**. *"Local recurrence occurs in 6.2-21% of cases"* (PMID 42674819). *"Incomplete surgical resection with positive margins is associated with an increased risk of local recurrence"* (PMID 38792412).
- **Duration:** effectively **self‑limited once completely excised**. Oliveira's conclusion: *"Provided that GCT-ST is treated adequately by complete excision, a benign clinical course is expected because episodes of distant metastasis and tumor-associated death seem to be exceedingly rare."*
- **Late events do occur:** O'Connell documented a local recurrence at **84 months** (7 years) in a malignant case — relevant to surveillance duration.

### 8.4 Remission patterns

- **Spontaneous remission:** never reported.
- **Treatment‑induced remission:** complete surgical excision is curative in the large majority. Systemic treatment‑induced regression has been documented anecdotally with denosumab and pazopanib (Section 12).

### 8.5 Critical periods / windows for intervention

The decisive window is **the index operation**. Achieving R0 margins at first excision is the single modifiable determinant of outcome; re‑resection is recommended for positive margins (PMID 38792412). There is no developmental critical period (this is not a developmental disorder).

---

## 9. Inheritance and Population

### 9.1 Epidemiology

**Formal incidence and prevalence figures for GCT‑ST do not exist.** I searched PubMed explicitly for SEER/registry studies of GCT‑ST and found **zero**. Orphanet has no entry with a prevalence estimate. The available statements are qualitative:

- *"GCTST is an ultra-rare soft tissue tumor"* (PMID 38792412).
- *"an extremely rare, locally aggressive neoplasm first described by Salm and Sissons in 1972"* (PMID 38792412).
- A secondary web source states GCT‑ST *"has been described in almost 70 cases only"*; **I was unable to verify this count against a primary source and it is inconsistent with the aggregate of the published series (Folpe n=31, Oliveira n=22, O'Connell n=18 alone exceed 70). Do not ingest this figure.**

The only population‑level dataset retrieved pools bone and soft tissue: Chen W, Yan Z, Tirumala V. *J Orthop Res* 2020;38(10):2139–48 ([PMID 32293747](https://pubmed.ncbi.nlm.nih.gov/32293747/)) identified **357 patients with malignant giant cell tumour of bone or soft tissue in SEER across 1975–2016 in the USA** — i.e. roughly 8–9 malignant cases per year nationally, across both tissue compartments combined.

**Recommendation for the knowledge base: record prevalence/incidence as "not established; ultra‑rare" rather than imputing a number.**

### 9.2 Genetic etiology parameters

All of the following are **not applicable** — GCT‑ST is a sporadic somatic neoplasm with no identified germline basis:

| Parameter | Status |
|---|---|
| Inheritance pattern | **Not applicable** (sporadic somatic) |
| Penetrance | Not applicable |
| Expressivity | Not applicable |
| Genetic anticipation | Not applicable |
| Germline mosaicism | Not reported |
| Founder effects | Not reported |
| Consanguinity | No role reported |
| Carrier frequency | Not applicable |

The *PALB2* splicing variant in one metastatic case (PMID 33090178) is the **only** germline‑capable gene ever implicated, in a single patient, with germline‑versus‑somatic status not resolved in the retrieved record. It does not support a hereditary cancer syndrome association.

### 9.3 Population demographics

- **Ethnicity/ancestry:** no population‑specific predilection reported; no gnomAD‑type data applicable.
- **Geographic distribution:** none; cases are reported from North America, Europe, Japan, China, Korea, India, Vietnam, Turkey, Tunisia, the Philippines, Saudi Arabia and Lebanon across the retrieved case literature — i.e. worldwide with no endemic focus.
- **Sex ratio:** **approximately 1:1.** *"No gender predilection"* (PMID 38792412). Series‑level counts: Oliveira **12 M : 10 F**; O'Connell **8 M : 10 F**; Folpe **12 M : 19 F**; Chand (n=7) **5 M : 2 F** ([PMID 27407881](https://pubmed.ncbi.nlm.nih.gov/27407881/)). Pooling these four series gives 37 M : 41 F ≈ **0.90:1**, consistent with no meaningful predilection. (Note the contrast with KPGCT, which has a distinct **female predominance, median age 23** — PMID 38792412.)
- **Age distribution:** unimodal with a **fifth‑decade peak**; median 43 (Oliveira), mean 40 (Folpe), mean 54 (O'Connell). Paediatric cases are genuine but rare.

---

## 10. Diagnostics

### 10.1 The diagnosis is histological, by exclusion

*"Immunohistochemistry does not play a significant role in the diagnosis of GCTST"* (PMID 38792412) — immunostains are used to **exclude mimics**, not to confirm GCT‑ST. There is no confirmatory molecular test, because there is no molecular driver.

### 10.2 Laboratory tests and biomarkers

**None.** No serum, urine or tissue‑chemistry test supports the diagnosis. **No FDA‑listed or published diagnostic, prognostic or predictive circulating biomarker exists for GCT‑ST.** Liquid biopsy has no reported role.

### 10.3 Imaging

From the 2024 review (PMID 38792412):

| Modality | Findings |
|---|---|
| **Radiographs** | May be normal or show a non‑specific soft‑tissue mass; *"peripheral calcification of the tumor may be seen"* |
| **Ultrasound** | Variable — homogeneous hypoechoic or heterogeneous echoic areas; increased vascularity on Doppler. Core needle biopsy under US guidance can give a preoperative diagnosis (PMID 30062496) |
| **CT** | *"Solid, heterogeneous, predominantly hypodense mass"* with heterogeneous enhancement |
| **MRI** | Low‑to‑intermediate T1 signal; variable T2; **fluid–fluid levels** suggesting secondary ABC‑like change; avid contrast enhancement. A detailed MRI/DWI description is given by Kang JY et al. *World J Clin Cases* 2021;9:9564–70 ([PMID 34877291](https://pubmed.ncbi.nlm.nih.gov/34877291/)): *"heterogeneous signal intensity within the lesion on T2-weighted image (T2WI) and T1-weighted fat-saturation spoiled gradient recalled echo (T1 FSPGR), nodular enhancement with blurred margins"*, with slow progressive enhancement; DWI aided benign/malignant differentiation |
| **¹⁸F‑FDG PET/CT** | **High FDG uptake — a recognised false‑positive for malignancy** (PMID 38792412). Clinically important pitfall |
| **⁹⁹ᵐTc‑MDP** | Uptake reported in a mediastinal GCT‑ST (Chen H et al. *Clin Nucl Med* 2020;45:477–79, ref 23) |

**Suggested RadLex‑adjacent descriptors:** soft‑tissue mass; peripheral eggshell calcification; fluid–fluid level; avid enhancement. (RadLex RIDs not retrieved this session.)

### 10.4 Biopsy, histopathology and immunohistochemistry

**Gross:** *"Well-circumscribed, mostly solid, nodular mass with fleshy, red-brown or gray cut surface"*, gritty peripherally where mineralised, haemorrhage/necrosis in high‑grade cases (PMID 38792412).

**Microscopic (diagnostic criteria):**
- *"Multinodular architecture, with cellular nodules separated by fibrous septa"*
- Uniform admixture of round‑to‑oval mononuclear cells with vesicular nuclei and osteoclast‑like multinucleated giant cells distributed **evenly** throughout (Oliveira; O'Connell)
- Mean **2–3 mitoses per 10 HPF** (review; Folpe 1–10/10 HPF); Oliveira reported a wider range (2 to >30/10 HPF, median 9.5) — **typical in aspect**, not atypical
- **No marked cytologic atypia or pleomorphism** in conventional GCT‑ST
- Metaplastic bone **40–50%**; ABC‑like change **27%**; stromal haemorrhage/haemosiderin **50%**; foamy macrophages **68%**; **vascular invasion ~32%** — note that vascular invasion is *not* a malignancy criterion here (Folpe: angiolymphatic invasion in 10/31 with **no** metastases)
- Necrosis absent in conventional GCT‑ST (Oliveira: absent in all but one)

**Immunohistochemistry (Folpe 1999, verbatim):** *"The mononuclear cells expressed CD68, tartrate-resistant acid phosphatase, and smooth muscle actin, but lacked CD45, S100 protein, desmin, and lysozyme, an immunophenotypic profile identical to that of giant cell tumor of bone."*

| Marker | GCT‑ST |
|---|---|
| **CD68** | Giant cells **strong, diffuse +**; mononuclear cells focally + |
| **SMA** | Mononuclear cells focally +; giant cells **−** |
| **TRAP, vitronectin receptor** | Giant cells + (Lau 2005) |
| **RANK, RUNX2** | **+ in all 8/8** (Mancini 2017) |
| **RANKL, SATB2** | + in only **2/8 (25%)** — *lower than GCTB* |
| **p63** | Only few mononuclear cells; **much lower than GCTB** (14/15 GCTB had >50% positive mononuclear cells) |
| **CD14** | Mononuclear elements only |
| **CD33** | Giant cells + and a proportion of mononuclear cells |
| **Desmin, CD31, CD45, lysozyme, S‑100** | **Negative** |
| **H3.3 G34W** | **Negative** — key discriminator from GCTB (Creytens D. *Appl Immunohistochem Mol Morphol* 2020;28(5):e47–48, [PMID 29489506](https://pubmed.ncbi.nlm.nih.gov/29489506/); Amary MF et al. *Am J Surg Pathol* 2017;41:1059–68) |
| **Keratin** | **Negative** — key discriminator from KPGCT |

### 10.5 Recommended diagnostic algorithm

Per PMID 38792412: *"Immunohistochemistry for H3.3 G34W (GCTB) and keratin (KPGCT) recommended initially; molecular testing for HMGA2-NCOR2 fusions, CSF1 fusions useful for confirmation."* In practice:

1. Core needle or excisional biopsy → morphology (multinodular, evenly distributed osteoclast‑like giant cells, no atypia).
2. **H3.3 G34W IHC** → if **positive**, the lesion is GCT of bone (soft‑tissue recurrence/extension), not GCT‑ST.
3. **Pan‑keratin IHC** → if **positive in mononuclear cells**, consider KPGCT (confirm *HMGA2::NCOR2*) or sarcomatoid SCC (add p63).
4. **Desmin** → a desmin‑positive dendritic subpopulation favours tenosynovial GCT (present in ~43% of TSGCT; Folpe AL et al. *Mod Pathol* 1998;11:939–44, ref 64); confirm with *CSF1* FISH/RNA fusion assay.
5. **Imaging of the adjacent bone** must be normal — O'Connell required *"In each patient the skeleton was normal and there was no history of prior osseous GCT."*
6. Grade: assess atypia, mitotic count and necrosis to separate conventional from malignant GCT‑ST.

### 10.6 Genetic testing

**No genetic test is indicated for diagnosis of GCT‑ST.** There is no gene panel, no single‑gene test, no WES/WGS indication, no CMA, karyotype, FISH, mtDNA or repeat‑expansion test with established utility. GTR lists no GCT‑ST test. Molecular testing is used **negatively** — to exclude *H3‑3A*‑mutant GCTB, *CSF1*‑rearranged TSGCT, and *HMGA2::NCOR2*‑fused KPGCT.

**Research‑context NGS** has been used in two malignant/metastatic cases (PMID 33090178; PMID 36832239) and may be reasonable for advanced disease to look for actionable alterations, but this is investigational.

### 10.7 Omics‑based diagnostics

- RNA‑seq: used only for fusion detection to exclude mimics.
- Proteomics, metabolomics, epigenomics, liquid biopsy: **no established or investigational role**; no published GCT‑ST data.

### 10.8 Differential diagnosis

| Entity | Discriminating features |
|---|---|
| **Giant cell tumour of bone** (incl. soft‑tissue recurrence/extension) | H3.3 G34W IHC **+**; *H3‑3A* mutation; bone origin on imaging. Note soft‑tissue recurrence of GCTB occurs in **2–3%** of GCTB (Jamshidi K et al. *J Bone Oncol* 2025;55:100725, [PMID 41312375](https://pubmed.ncbi.nlm.nih.gov/41312375/)) or **2.1% (6/291)** after intralesional curettage (Xu L et al. *J Bone Oncol* 2017;9:10–14, [PMID 29018768](https://pubmed.ncbi.nlm.nih.gov/29018768/)); Mirioğlu A et al. found STR in **7/69 (10.1%)** with 42.9% pulmonary metastasis among those (*Acta Orthop Traumatol Turc* 2025;59:470–476, [PMID 41578816](https://pubmed.ncbi.nlm.nih.gov/41578816/)). **This is the single most important mimic.** |
| **Tenosynovial giant cell tumour** | *CSF1* rearrangement (72%), *CBL* mutation (29–35%); desmin+ dendritic subpopulation; prominent stromal collagenisation; metaplastic bone extremely rare; synovial/tendon‑sheath origin |
| **Keratin‑positive giant cell‑rich tumour** | Keratin+ mononuclear cells; *HMGA2::NCOR2*; uninodular; female predominance, median age 23; perilesional lymphoid reaction; lacks metaplastic bone |
| **Undifferentiated pleomorphic sarcoma with giant cells** | Marked pleomorphism, abundant atypical mitoses; 10–15% contain osteoclast‑like giant cells; complex karyotype; diagnosis of exclusion |
| **Extraskeletal osteosarcoma / giant‑cell‑rich osteosarcoma** | Neoplastic osteoid produced *by atypical tumour cells* — O'Connell: *"None of the benign or malignant tumors exhibited neoplastic bone production"* in GCT‑ST |
| **Cutaneous sarcomatoid squamous cell carcinoma** | Can closely mimic cutaneous GCT‑ST; distinguish with cytokeratin and p63 (McAlpine SG et al. *Am J Dermatopathol* 2024;46:623–625, [PMID 38842396](https://pubmed.ncbi.nlm.nih.gov/38842396/)) |
| **Chromoblastomycosis / granulomatous infection** | Fungal elements on special stains; a documented misdiagnosis (PMID 39549847) |
| **Nodular fasciitis, juvenile xanthogranuloma, phosphaturic mesenchymal tumour, giant cell fibroblastoma, giant‑cell‑rich solitary fibrous tumour** | Each with a defining driver (*USP6*, *NTRK1*, *FN1*, *COL1A1::PDGFB*, *NAB2::STAT6* respectively) — see Nishio & Aoki 2026, PMID 42674819 |

### 10.9 Screening

**No screening is indicated or possible.** There is no asymptomatic phase amenable to detection, no newborn screening, no carrier screening, no cascade testing. Post‑treatment **surveillance** (not screening) is appropriate — see Section 13.

---

## 11. Outcome / Prognosis

### 11.1 Survival and mortality

**No 5‑ or 10‑year survival rate specific to conventional GCT‑ST has been published.** The entity is too rare and too often cured for registry survival analysis. What exists:

- **Conventional GCT‑ST:** Oliveira 2000 — of 16 patients with follow‑up (2–130 months, median 51), *"Only one of the 16 patients (6.2%) had local recurrence and lung metastases; this patient died of the tumor."* → crude disease‑specific mortality **6.2%**.
- **Folpe 1999** — 19 patients followed (mean 3 years): *"recurrences in four patients, but none developed metastasis."* → **0% metastasis, 0% mortality**.
- **O'Connell 2000** — benign group: *"No benign tumor has recurred or metastasized."* Malignant group (4 with follow‑up): *"one died of metastatic disease at 13 months and one developed a local recurrence at 84 months but is alive."*
- **Malignant GCT of bone or soft tissue (SEER, pooled):** Chen 2020 analysed 10‑year cancer‑specific and overall survival in 357 patients; *"After propensity score matching, there was no statistical difference between the two treatment groups"* — the paper reports comparative, not absolute, survival, so no absolute 10‑year figure can be extracted.
- A comparative framing from Mavrogenis AF, Tsukamoto S, Antoniadou T, Righi A, Errani C. *Orthopedics* 2019;42(4):e364–e369 ([PMID 31323108](https://pubmed.ncbi.nlm.nih.gov/31323108/)): GCT‑ST *"demonstrates lower mean local recurrence rate compared to GCT of bone but has a higher metastatic and death rate."*

**Life expectancy:** normal for completely excised conventional GCT‑ST. Markedly reduced in the malignant variant and in unresectable/metastatic disease — *"Development of unresectable, locally advanced, or metastatic disease is associated with a worse prognosis"* (PMID 38792412).

### 11.2 Recurrence and metastasis

| Outcome | Rate | Source |
|---|---|---|
| **Local recurrence** | **6.2–21%** | PMID 38792412; PMID 42674819 |
| **Distant metastasis (conventional)** | **up to 6.2%** | PMID 38792412 |
| **Metastasis (malignant variant)** | *"Possess high metastatic potential"*; high‑grade tumours *"demonstrate higher rates of distant metastasis"* | PMID 38792412 |
| **Dominant metastatic site** | **Lung** | PMID 38792412; PMID 16328671; PMID 38531738 |

### 11.3 Fatal / aggressive cases on record

- Oliveira's single death: multiple local recurrences, lung metastases, died 12 months after treatment.
- Malignant GCT‑ST of back muscles: local recurrence plus multiple lung metastases despite systemic treatment (Iwai 2022, PMID 35200563).
- Primary renal GCT‑ST: peritoneal dissemination with malignant transformation; died 6 months after peritoneal resection (PMID 36832239).
- Primary renal pelvic GCT‑ST with malignant transformation and fatal outcome (PMID 42566557).
- Metastatic orbital GCT‑ST: multiple recurrences, skull‑base invasion, pulmonary metastases (PMID 33090178).

### 11.4 Prognostic factors

1. **Margin status at excision — the dominant modifiable factor.** *"Incomplete surgical resection with positive margins is associated with an increased risk of local recurrence"* (PMID 38792412).
2. **Histological grade.** High‑grade features — nuclear pleomorphism, mitotic rate (mean 25 vs 3/10 HPF), atypical mitoses, necrosis — predict metastasis (PMID 10716152; PMID 38792412).
3. **Vascular invasion is NOT prognostic** in conventional GCT‑ST — present in ~32% of cases without corresponding metastatic risk (Oliveira; Folpe explicitly found angiolymphatic invasion in 10 cases with zero metastases). This is a clinically important non‑association to record.
4. **Site** — visceral and head/neck primaries carry worse outcomes, largely because R0 margins are unachievable.

**Prognostic biomarkers:** **none validated.** PD‑L1 is prognostic in GCTB (~28% positive; shorter recurrence‑free survival, ref 59 in PMID 38792412) but **has never been studied in GCT‑ST**.

### 11.5 Morbidity, disability, recovery

- **Morbidity** is almost entirely surgical/local: wound morbidity, functional deficit proportional to resection extent, cosmetic effect. Limb‑ and function‑sparing surgery is preferred where feasible (PMID 38792412).
- **Recovery potential:** excellent with complete excision; recurrences are generally salvageable by re‑excision (O'Connell's 84‑month recurrence patient remained alive and disease‑free after further surgery).
- **GBD/ICF/disability‑registry data:** none — GCT‑ST is far below the resolution of GBD.
- **No quality‑of‑life instrument has been applied to GCT‑ST** (see 3.5).

---

## 12. Treatment

### 12.1 Surgery — the standard of care

*"Surgical resection is the standard treatment for localized GCTST"* with *"a wide resection with negative margins (R0, no residual microscopic tumor)"* (PMID 38792412). *"Complete surgical excision is the mainstay of treatment for GCTST"* (PMID 42674819).

- **Re‑resection** is recommended for positive margins.
- **Reconstructive surgery** may be required to achieve R0.
- **Limb/function‑sparing** approaches preferred when feasible.
- **Adequate margin width is not established** for GCT‑ST; **2 mm** has been suggested for low‑grade soft‑tissue sarcoma generally (Fujiwara T et al. *Surg Oncol* 2020;35:303–308, ref 39 in PMID 38792412).

**NCIT term:** **NCIT:C94441** Wide Local Excision — *"A surgical procedure in which normal tissue is cut out in addition to the lesion or tumor"* (verified via OLS4).

### 12.2 Radiotherapy — controversial, generally not recommended

- **May be considered** for incomplete margins where critical structures preclude wider resection, *"particularly in the head and neck region"* (PMID 38792412).
- **Evidence argues against routine use.** Chen 2020 (SEER, n=357 malignant GCT of bone or soft tissue): *"Unadjusted Kaplan-Meier curves suggested that the surgery alone group had a better 10-year survival profile than the surgery + RT group. After propensity score matching, there was no statistical difference between the two treatment groups with respect to the 10-year cancer-specific survival and overall survival distributions… The results of our study suggest that RT should not be recommended as a regular therapeutic method for MGCTBS, even for patients with high-grade histology and distant metastasis"* (PMID 32293747).
- Note a dissenting older review: Hafiz 2018 (head/neck, 12 cases) states *"Post-operative radiology is suggested to prevent local recurrence and in case of incomplete excision of the tumor"* (PMID 30022909) — a weaker, smaller‑evidence recommendation.
- In **GCTB**, radiotherapy is *"generally contraindicated due to malignant transformation risk"* (PMID 41312375) — a consideration that plausibly transfers.

### 12.3 Systemic therapy for advanced/metastatic disease

> *"Currently, there is no regulatory approved treatment for advanced/metastatic GCTST."* (PMID 38792412)

All systemic evidence is **case‑report level (n=1 each)**:

| Agent | Class / MoA | Evidence in GCT‑ST | Ontology |
|---|---|---|---|
| **Denosumab** | Anti‑RANKL IgG2 monoclonal antibody; *"blocks the interaction of RANKL with RANK"* to inhibit osteoclast activity | **3 cases, variable response.** (a) Chen et al., 70‑year‑old, thyroid GCT‑ST: *"Three months after initiation of denosumab, the patient demonstrated symptom relief and tumor regression. The patient continued to have tumor regression after one year."* (b) Nepucpan & Sacdalan, nasopharyngeal GCT‑ST: *"Three months after denosumab treatment, the patient showed symptom improvement and stable disease"* (PMID 32179497). (c) Rajaii et al., orbital GCT‑ST: *"Clinical benefits were not observed following denosumab treatment"*; recurrence with intracranial extension at 4 months (PMID 33090178). Review verdict: *"Place of denosumab is still up for further investigation."* | **NCIT:C61313** Denosumab (verified); **NCIT:C160023** Denosumab Regimen |
| **Zoledronic acid** | Nitrogen‑containing bisphosphonate; induces stromal‑cell apoptosis and inhibits osteoclast resorption (Lau 2005 showed zoledronate inhibits lacunar resorption by GCT‑ST giant cells *in vitro*) | **2 unresectable cases, stable disease.** Mokrani et al. 2017: *"The patient received zoledronic acid injections for 8 months and had stable disease"* (ref 52); also used before denosumab in the nasopharyngeal case (PMID 32179497) | **NCIT:C1699**; **CHEBI:46557** (both verified) |
| **Pazopanib** | Multi‑target receptor tyrosine kinase inhibitor (VEGFR/PDGFR/KIT); *"a small molecule inhibitor of multiple protein tyrosine kinases"* | **1 case.** Iwai T, Oebisu N, Hoshi M, Takada N, Nakamura H. *Curr Oncol* 2022;29(2):758–765 ([PMID 35200563](https://pubmed.ncbi.nlm.nih.gov/35200563/)): 78‑year‑old woman, malignant GCT‑ST of the back with local recurrence and lung metastasis; pazopanib **400 mg daily** → *"a partial response in the pulmonary lesions was observed, and stable disease effects lasted for 11 months."* | **NCIT:C74547**; **CHEBI:71219** (both verified) |
| **Lenvatinib** | Multi‑kinase inhibitor | **No GCT‑ST data.** *"Promising role"* in GCTB; trials ongoing in advanced bone/soft tissue sarcoma combined with pembrolizumab (refs 43–44 in PMID 38792412) | — |
| **Immunotherapy (checkpoint inhibitors)** | — | **No GCT‑ST data at all**; *"No current studies on PD-L1 expression in GCTST"* (PMID 38792412) | — |

**Pharmacogenomics:** no PharmGKB/CPIC guideline applies to GCT‑ST. No genotype‑guided dosing.

### 12.4 Advanced therapeutics

- **Gene therapy, cell therapy, CAR‑T, RNA‑based therapy (ASO/siRNA/mRNA):** **none developed, none in trial, none applicable** — there is no target.
- **Targeted therapy:** no OncoKB/CIViC‑level actionable alteration is defined for GCT‑ST. The *PIK3CA* mutation in the single malignant renal case is theoretically actionable with PI3K inhibitors, but **no such treatment was reported**.

### 12.5 Clinical trials

**No GCT‑ST‑specific interventional trial was identified.** Patients with advanced disease would be eligible only for basket/soft‑tissue‑sarcoma trials. The only trial activity referenced is lenvatinib + pembrolizumab in advanced bone/soft tissue sarcomas (PMID 38792412), which is not GCT‑ST‑specific. **No NCT identifier for a GCT‑ST trial could be retrieved.**

### 12.6 Supportive care and rehabilitation

No GCT‑ST‑specific guideline exists. Standard post‑surgical analgesia, wound care and physiotherapy apply, scaled to the resection. **No Cochrane review covers this entity.**

### 12.7 Treatment algorithm (synthesised)

```
Soft-tissue mass → imaging (MRI ± US) → biopsy
  ↓ histology: multinodular, evenly distributed osteoclast-like giant cells
  ↓ H3.3 G34W IHC (−), keratin (−), desmin (−), CSF1/HMGA2-NCOR2 (−)
  ↓ bone normal on imaging, no prior osseous GCT
→ DIAGNOSIS: GCT-ST → grade (atypia / mitoses / necrosis)
  │
  ├─ Localised, resectable → WIDE EXCISION, R0 margins
  │      ├─ margins negative → surveillance (long-term; recurrence up to 84 months reported)
  │      └─ margins positive → RE-RESECTION (preferred)
  │             └─ re-resection impossible (critical structures, head/neck) → consider adjuvant RT
  │                (weak evidence; SEER data argue against routine RT)
  │
  └─ Unresectable / locally advanced / metastatic
         → no approved therapy; consider, on case-report evidence only:
           denosumab (anti-RANKL) · zoledronic acid · pazopanib 400 mg/day
         → enrol in a soft-tissue-sarcoma trial where possible
```

### 12.8 Mechanistic rationale for the bone‑targeted agents

The use of denosumab and zoledronic acid in a *soft‑tissue* tumour is not arbitrary — it follows directly from Lau 2005's demonstration that GCT‑ST giant cells are *bona fide* osteoclasts whose formation is RANKL‑dependent and whose resorptive activity is pharmacologically suppressible: *"Lacunar resorption by giant cells isolated from GCTB and GCTST was inhibited by OPG, zoledronate, and calcitonin… Inhibitors of osteoclast formation and activity are likely to be effective in controlling the osteolysis associated with GCTB and possibly other giant-cell-rich lesions."* (PMID 16153456). **Caveat:** these agents target the *reactive* giant‑cell compartment, not the neoplastic stromal cell — which plausibly explains the inconsistent and non‑durable responses observed.

---

## 13. Prevention

### 13.1 Primary prevention

**None possible.** With no known cause, no germline predisposition and no environmental or lifestyle risk factor, there is nothing to modify. No vaccine, chemoprophylaxis, or risk‑factor modification applies.

### 13.2 Secondary prevention (early detection)

**No population or targeted screening programme exists or is justified** — the disease is ultra‑rare, has no premalignant phase, and no detectable biomarker. No USPSTF, CDC or WHO recommendation addresses it.

### 13.3 Tertiary prevention — this is where all preventive effort lies

1. **Achieve R0 margins at the index operation.** This is the only intervention demonstrated to reduce the principal adverse outcome (local recurrence). Re‑resect positive margins rather than observing (PMID 38792412).
2. **Long‑term clinical and imaging surveillance.** *"Long-term follow-up is recommended to monitor for potential local recurrence or metastasis"* (PMID 38792412). The 84‑month recurrence in O'Connell's series argues against a short surveillance window.
3. **Chest surveillance** is reasonable given lung is the dominant metastatic site, particularly for high‑grade tumours — though **no evidence‑based surveillance interval has been published for GCT‑ST**.
4. **Avoid routine adjuvant radiotherapy** in malignant cases on current evidence (PMID 32293747).

### 13.4 Genetic screening, counselling, prenatal/preimplantation testing

**Not applicable.** No heritable basis, no carrier state, no cascade testing indication. There is no NSGC/ACMG guidance for this entity, and none is warranted. The single *PALB2* case (PMID 33090178) does not establish a counselling indication, but if a germline *PALB2* pathogenic variant were independently confirmed in a patient, standard *PALB2* hereditary‑breast‑cancer counselling would apply **on its own merits**, not because of the GCT‑ST.

### 13.5 Public health and environmental interventions

**Not applicable** — no environmental or infectious determinant.

### 13.6 Behavioural interventions

**None identified.**

---

## 14. Other Species / Natural Disease

### 14.1 Taxonomy

- ***Homo sapiens*** — **NCBI:txid9606** (verified via NCBI Taxonomy E‑utilities)
- ***Canis lupus familiaris*** (dog) — **NCBI:txid9615** (verified)

### 14.2 Naturally occurring disease in other species

**GCT‑ST as defined in humans has no established animal counterpart.** Osteoclast‑like giant cell tumours *are* described in domestic animals, but in bone and viscera rather than as the WHO soft‑tissue entity, and they are *"extremely rare in domestic animals, with most case reports involving the cat and dog"* ([Comparative Oncology, NCBI Bookshelf NBK9551](https://www.ncbi.nlm.nih.gov/books/NBK9551/)).

The closest documented analogue retrieved is a **visceral osteoclast‑like giant cell tumour in a dog** (Haziroglu R, Kul O, Tunca R, Guvenc T. *Acta Vet Hung* 2005;53(2):225–30, [PMID 15959980](https://pubmed.ncbi.nlm.nih.gov/15959980/)), verbatim:

> *"In this study, a case of osteoclast-like giant cell tumour arising from the kidney is reported in an eight-year-old female Anatolian Shepherd dog. Macroscopically, the tumorous mass covered the hilus of the left kidney. It was 26 x 22 x 12 cm in size and 3700 g in weight. Metastatic tumorous nodules, 0.5-2.0 cm in diameter, were found on the abdominal side of the diaphragm and in the lungs. Microscopically, numerous large osteoclast-like multinucleated giant cells and spindle-spheroidal-shaped cells were seen. Osteoblastic differentiation and osteoid matrix were noted in a few areas at the periphery of the tumour, near the connective tissue septa. The stroma of the tumour tissue was vascular, oedematous and loose. By immunoperoxidase staining, tumour cells showed immunoreactivity for vimentin but not for keratin and desmin, indicating that the tumour had mesenchymal origin. This is the first report in the literature on a malignant osteoclast-like giant cell tumour arising from a visceral organ in animals."*

**Comparative note of real interest:** this canine case is strikingly parallel to the human **primary renal GCT‑ST** reported by Hata et al. (PMID 36832239) and the renal‑pelvic case of Ou et al. (PMID 42566557) — same organ, same osteoclast‑like morphology, same peritoneal/pulmonary dissemination, same mesenchymal immunoprofile (vimentin+, keratin−, desmin−). This cross‑species concordance is worth recording even though it rests on single cases.

**Breed:** no breed predisposition established; the single canine case was an Anatolian Shepherd (VBO identifier not retrieved this session).

### 14.3 Orthologous genes

**Not applicable in the usual sense** — there is no causal gene to find an ortholog of. The mechanistically relevant genes (*TNFSF11*/RANKL, *TNFRSF11A*/RANK, *TNFRSF11B*/OPG, *RUNX2*) are deeply conserved across mammals, and the RANKL‑dependent osteoclastogenesis pathway itself is evolutionarily conserved — which is the basis for any cross‑species comparison here. **NCBI Gene IDs for the canine orthologs were not retrieved this session.**

### 14.4 Veterinary relevance

Minimal. These are curiosities of veterinary oncology rather than conditions of economic or welfare significance. **No OMIA entry for GCT‑ST was retrievable.**

### 14.5 Transmission

**Not applicable** — GCT‑ST is a neoplasm with no zoonotic potential and no cross‑species transmissibility.

---

## 15. Model Organisms

### 15.1 Overall status

**There is no animal model, no cell line, and no organoid model of giant cell tumour of soft tissue.** This is a direct consequence of having no identified driver: there is nothing to knock in, knock out, or transgenically express.

- **Cellosaurus:** a search for "giant cell tumor of soft tissue" returned **0 hits — "No entries found"** ([cellosaurus.org](https://www.cellosaurus.org/)).
- **DepMap / GenomeRNAi / BioGRID ORCS:** no GCT‑ST line exists, therefore no functional genomics screen is possible.
- **MGI / RGD / ZFIN / FlyBase / WormBase / IMPC / KOMP / IMSR / EMMA / MMRRC:** no GCT‑ST model is registered in any model‑organism resource retrieved.

### 15.2 What *does* exist

**(a) Primary human *in vitro* / *ex vivo* culture — the only functional system for GCT‑ST.** Lau YS et al. (PMID 16153456) isolated mononuclear stromal cells and giant cells directly from GCT‑ST surgical specimens and assayed them. This is an **in vitro, human primary‑cell model**, and it generated essentially all the mechanistic knowledge in Section 6: osteoclast phenotype confirmation (TRAP, vitronectin receptor), functional lacunar resorption on bone slices, RANKL/OPG/TRAIL expression profiling, and pharmacological inhibition by OPG, zoledronate and calcitonin.

- **Recapitulation:** excellent for the osteoclastogenesis arm — it reproduces the giant‑cell compartment faithfully because those cells *are* osteoclasts.
- **Limitations:** short‑lived primary culture; cannot model tumour initiation, clonal evolution, local invasion, recurrence, or metastasis; the putative neoplastic stromal cell cannot be propagated or immortalised; no *in vivo* readout.

**(b) A GCTB (bone) surrogate model.** Lau CP, Wong KC, Huang L, Li G, Tsui SK, Kumta SM. *"A mouse model of luciferase-transfected stromal cells of giant cell tumor of bone."* *Connect Tissue Res* 2015;56:493–503 (cited as ref 48 in PMID 38792412). **This models giant cell tumour of *bone*, which is now known to be genetically distinct from GCT‑ST** (PMID 28084336; PMID 28477388) — so it is **not** a valid model of GCT‑ST and should not be annotated as one. It is listed here specifically to flag the misattribution risk.

### 15.3 Research applications that would be enabled by a model (gap statement)

Open questions a GCT‑ST model would address, none currently tractable:
- Is the mononuclear stromal cell clonal and neoplastic, or is GCT‑ST a reactive/low‑clonality proliferation? (Lee 2017 flagged this directly.)
- What drives osteoclast recruitment given RANKL is expressed in only ~25% of cases (Mancini 2017) — i.e. is there a RANKL‑independent route?
- What distinguishes the ~6–21% that recur and the small fraction that transform?
- Does PI3K or PARP inhibition have activity in the rare *PIK3CA*‑mutant or *PALB2*‑altered tumours?

---

## Summary of Evidence Quality and Major Gaps

| Domain | Evidence strength | Note |
|---|---|---|
| Morphological definition | **Strong** | Four independent series (n=31, 22, 18, 7), consistent, 1999–2006 |
| Absence of *H3‑3A* mutation | **Strong** | Two independent studies, Sanger sequencing, 15 + 7 cases, concordant |
| Osteoclastogenesis mechanism | **Moderate** | One functional study (Lau 2005), human primary cells, well‑designed, never replicated |
| Clinical behaviour / recurrence rates | **Moderate** | Consistent across small series; no registry validation |
| Positive molecular drivers | **Absent** | *"No pathogenetic mutations or gene fusions have been identified"* |
| Epidemiology (incidence/prevalence) | **Absent** | No registry study; do not impute numbers |
| Systemic therapy | **Very weak** | Six single case reports total (3 denosumab, 2 zoledronate, 1 pazopanib); no trial |
| Omics (transcriptome, proteome, methylome, single‑cell) | **Absent** | No dataset of any modality retrieved |
| Animal/cellular models | **Absent** | 0 cell lines, 0 animal models |
| Quality of life | **Absent** | No PRO instrument ever applied |

The three facts most worth propagating into a knowledge base are: (1) **GCT‑ST has no causal gene and is defined molecularly by the *absence* of *H3‑3A* G34W**, which makes H3.3 G34W immunohistochemistry the single most valuable ancillary test; (2) its giant cells are **functionally genuine, RANKL‑dependent osteoclasts**, which is the entire rationale for denosumab and bisphosphonates in advanced disease; and (3) **margin status at the index excision is the only established modifiable determinant of outcome**.

---

## Sources

- [Nishio J et al., Giant Cell Tumor of Soft Tissue: An Updated Review, J Clin Med 2024 (PMID 38792412)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11122090/)
- [Nishio J, Aoki M, An Update on Selected Giant Cell-Rich Tumors of Soft Tissue, Cancer Genomics Proteomics 2026 (PMID 42674819)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13531115/)
- [Lee JC, Liang CW, Fletcher CDM, Mod Pathol 2017 (PMID 28084336)](https://pubmed.ncbi.nlm.nih.gov/28084336/)
- [Mancini I et al., Histopathology 2017 (PMID 28477388)](https://pubmed.ncbi.nlm.nih.gov/28477388/)
- [Oliveira AM et al., Am J Surg Pathol 2000 (PMID 10680893)](https://pubmed.ncbi.nlm.nih.gov/10680893/)
- [O'Connell JX et al., Am J Surg Pathol 2000 (PMID 10716152)](https://pubmed.ncbi.nlm.nih.gov/10716152/)
- [Folpe AL, Morris RJ, Weiss SW, Mod Pathol 1999 (PMID 10496598)](https://pubmed.ncbi.nlm.nih.gov/10496598/)
- [Lau YS et al., Hum Pathol 2005 (PMID 16153456)](https://pubmed.ncbi.nlm.nih.gov/16153456/)
- [Guo H et al., Pediatr Dev Pathol 2005 (PMID 16328671)](https://pubmed.ncbi.nlm.nih.gov/16328671/)
- [Behjati S et al., Nat Genet 2013 (PMID 24162739)](https://pubmed.ncbi.nlm.nih.gov/24162739/)
- [Chen W, Yan Z, Tirumala V, J Orthop Res 2020 (PMID 32293747)](https://pubmed.ncbi.nlm.nih.gov/32293747/)
- [Iwai T et al., Curr Oncol 2022 (PMID 35200563)](https://pubmed.ncbi.nlm.nih.gov/35200563/)
- [Rajaii F et al., JAMA Ophthalmol 2020 (PMID 33090178)](https://pubmed.ncbi.nlm.nih.gov/33090178/)
- [Hata C et al., Diagnostics 2023 (PMID 36832239)](https://pubmed.ncbi.nlm.nih.gov/36832239/)
- [Nepucpan EB, Sacdalan DB, Cancer Treat Res Commun 2020 (PMID 32179497)](https://pubmed.ncbi.nlm.nih.gov/32179497/)
- [Mavrogenis AF et al., Orthopedics 2019 (PMID 31323108)](https://doi.org/10.3928/01477447-20190624-04)
- [Hafiz SM et al., Int J Health Sci 2018 (PMID 30022909)](https://pubmed.ncbi.nlm.nih.gov/30022909/)
- [Nishio J et al., Keratin-Positive Giant Cell-Rich Tumor, Cancers 2024 (PMID 38792018)](https://pubmed.ncbi.nlm.nih.gov/38792018/)
- [Dehner et al., HMGA2-NCOR2 fusions in keratin-positive giant cell-rich soft tissue tumors](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8295036/)
- [Haziroglu R et al., Acta Vet Hung 2005 (PMID 15959980)](https://pubmed.ncbi.nlm.nih.gov/15959980/)
- [Sbaraglia M, Bellan E, Dei Tos AP, Pathologica 2020](https://old.pathologica.it/article/view/213)
- [Koelsche C et al., Sarcoma classification by DNA methylation profiling, Nat Commun 2021](https://www.nature.com/articles/s41467-020-20603-4)
- [MedGen 87264 — Giant cell tumor of soft tissue](https://www.ncbi.nlm.nih.gov/medgen/87264)
- [EBI OLS4 — MONDO:0006232](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0006232)
- [EBI OLS4 — NCIT:C49107](https://www.ebi.ac.uk/ols4/api/ontologies/ncit/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FNCIT_C49107)
- [HGNC REST — gene symbol/ID lookup](https://rest.genenames.org/)
- [HPO API — term search](https://ontology.jax.org/api/hp/search?q=soft%20tissue%20neoplasm)
- [Cellosaurus](https://www.cellosaurus.org/)
- [Comparative Oncology — Bone and Joint Tumors, NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK9551/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 54 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 54 |
| On topic | 44 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 48 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 1 |
| Obsolete | 1 |
| Unverifiable | 16 |
| Terms whose name was checked | 3 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 3 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0006232` (5 mentions) - the report calls it "MONDO"; MONDO calls it **giant cell tumor of soft tissue**
- `NCIT:C49107` (4 mentions) - the report calls it "NCI Thesaurus"; NCIT calls it **Giant Cell Tumor of Soft Tissue**
- `EFO:1000281` (1 mention) - the report calls it "EFO"; EFO calls it **obsolete_Giant Cell Tumor of Soft Tissue**

### Unresolved terms

These identifiers do not exist in an ontology that resolved other terms from the same prefix, so they were most likely invented:

- `HP:0003476` (1 mention) - HP does not contain this term

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `EFO:1000281` (obsolete_Giant Cell Tumor of Soft Tissue) (1 mention) - replaced by `http://purl.obolibrary.org/obo/MONDO:0006232`

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:26144` - called "One** germline‑relevant observation: a **splicing variant of *PALB2", "PALB2"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.
