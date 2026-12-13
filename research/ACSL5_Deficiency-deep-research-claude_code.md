---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-08T21:37:15.656905'
end_time: '2026-12-08T21:41:30.424630'
duration_seconds: 254.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ACSL5 Deficiency
  mondo_id: MONDO:0957253
  category: Mendelian
  causal_genes: ACSL5
  omim_id: OMIM:620357
  synonyms: DIAR13; acyl-CoA synthetase 5 deficiency; ACSL5-related congenital diarrhea
    and enteropathy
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
  web_search_requests: 3
  num_turns: 12
  total_cost_usd: 0.7556846549999998
  session_id: bd2440d0-f6a1-4746-a73a-7a9207c4fdf7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 98
  retrieval_calls: 96
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 9
  on_topic: 9
  validator_version: 0.8.0
term_validation:
  total_terms: 52
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 14
  labels_matching: 14
  not_configured: 6
  not_configured_terms:
  - OMIM:620357
  - MedGen:1841113
  - UMLS:C5830477
  - MIM:620357
  - EXT_ID:33191500
  - EXT_ID:41572200
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ACSL5 Deficiency
- **MONDO ID:** MONDO:0957253 (if available)
- **Causal gene(s):** ACSL5
- **OMIM:** OMIM:620357
- **Synonyms:** DIAR13; acyl-CoA synthetase 5 deficiency; ACSL5-related congenital diarrhea and enteropathy
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ACSL5 Deficiency** covering all of the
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

Still gathering primary sources: next I'm pulling the original 2021 report, the gene identifiers and the mouse-model data.

**Disease:** ACSL5 deficiency, also called diarrhea 13 (DIAR13); MONDO:0957253 (diarrhea 13); OMIM:620357. **Causal gene:** *ACSL5* (HGNC:16526).

**How I read the request:** This report covers the autosomal recessive neonatal/congenital diarrhea and failure-to-thrive disorder caused by biallelic *ACSL5* variants. It does not cover the other numbered "diarrhea" disorders (DIAR1–12), which are caused by other genes.

**Retrieval limits:**
- PubMed's web pages, MedGen, PanelApp Australia and LOVD blocked automated access. Bibliographic data and abstract content came from the Europe PMC REST API instead.
- My retrieval tool limited verbatim abstract quotes to about 125 characters. The "quotes" below are short exact fragments, and everything else is paraphrase.
- I did not retrieve gnomAD, ClinVar or Orphanet records. Sections that depend on them say so.

---

## 1. Disease Information

**Overview.** DIAR13 is an autosomal recessive disorder. It starts in the neonatal or early-infant period with recurrent vomiting and chronic diarrhea, which lead to severe failure to thrive. It is caused by biallelic loss-of-function variants in *ACSL5*.
- *ACSL5* encodes long-chain acyl-CoA synthetase 5. This enzyme activates long-chain fatty acids to acyl-CoAs, and in mouse jejunal mucosa it accounts for about 80% of long-chain acyl-CoA synthetase (ACSL) activity (Bowman et al. 2016, PMID 26977393).
- The founding report describes "Six individuals of a large consanguineous family presented in the neonatal period with recurrent vomiting and diarrhea", which led to severe failure to thrive (Al-Thihli et al., *Clin Genet* 2021;99(3):376–383, PMID 33191500, doi:10.1111/cge.13883).
- The disorder can be treated by diet. Patients responded to TPN or a medium-chain triglyceride (MCT)-based formula restricted in long-chain fat (PMID 33191500).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0957253 (diarrhea 13). OLS cross-references: OMIM:620357, MedGen:1841113, UMLS:C5830477 |
| OMIM (phenotype) | 620357 (UniProt Q9ULC5 lists the disease as "Diarrhea 13 (DIAR13) [MIM:620357]") |
| OMIM (gene) | 605677 |
| Parent concept | MONDO:0000824 (congenital diarrhea) |
| Orphanet, ICD-10/11, MeSH | Not retrieved. No disease-specific code was found, so it would fall under generic congenital diarrhea/malabsorption codes |

**Synonyms:** DIAR13; diarrhea 13; ACSL5 deficiency; acyl-CoA synthetase 5 deficiency; ACSL5-related congenital diarrhea and enteropathy (CODE) (PMID 41572200).

**Source of the data:** Everything comes from individual case reports: one multiplex family (6 patients) and one single-patient report. There are no registry or EHR-aggregated data.

---

## 2. Etiology

**Causal factors**
- The cause is genetic: biallelic germline loss-of-function variants in *ACSL5* (PMID 33191500, 41572200).
- No environmental or infectious cause is known.

**Genetic risk factors**
- The two reported variants were both homozygous, and both families were consanguineous (Section 4).
- Consanguinity is therefore the main risk factor identified for population-level risk.

**Environmental and diet-related factors**
- Exposure to dietary long-chain fat is the key modifiable factor. Symptoms resolved when dietary long-chain triglycerides were replaced with MCT or the infant was moved to TPN (PMID 33191500, 41572200).
- Whether long-chain fat exposure *worsens* symptoms is an inference from this treatment response. It has not been directly tested.

**Protective factors**
- None are known.
- Age may protect: follow-up "suggests that treatment is only required during early life" (PMID 33191500). Older children appear to tolerate a normal diet, possibly through compensation by other ACSL isoforms (this is speculative).

**Gene–environment interaction**
- The interaction between genotype and dietary long-chain fat is the core of the disease. The genotype causes symptoms in combination with a diet rich in long-chain triglycerides.
- The mouse models show the same dependence on diet. Intestine-specific *Acsl5* knockout mice ate less on a high-fat diet but not on chow (PMID 38499083).

---

## 3. Phenotypes

| Phenotype | HPO | Type | Onset | Severity/course | Frequency (n=7 reported) | Source |
|---|---|---|---|---|---|---|
| Chronic diarrhea | HP:0002028 (Chronic diarrhea) | Symptom | Neonatal (HP:0003623, Neonatal onset) | Severe; resolves with diet and age | 7/7 | 33191500, 41572200 |
| Watery stools | HP:0002014 (Diarrhea). No exact "watery diarrhea" term was found | Symptom | Neonatal | — | Described in OMIM/MedGen summaries (secondary) | — |
| Recurrent / postprandial vomiting | HP:0002013 (Vomiting); HP:0002572 (Episodic vomiting) | Symptom | Neonatal | Recurrent | 7/7 | 33191500, 41572200 |
| Failure to thrive / severe growth faltering | HP:0001508 (Failure to thrive) | Sign | Neonatal–infancy | Severe; reversible with treatment | 7/7 | 33191500, 41572200 |
| Fat malabsorption (inferred) | HP:0002630 (Fat malabsorption) | Lab/physiological | — | — | Not directly documented in the abstracts | Inferred from the diet response and the dog model (33106515) |
| Steatorrhea | HP:0002570 (Steatorrhea) | Sign | — | — | Reported in the dog model, not confirmed in humans | 33106515 |

- **Inheritance term:** HP:0000007 (Autosomal recessive inheritance).
- **Not documented in the retrieved abstracts:** dehydration, hypoalbuminemia and villous atrophy. They are plausible in severe congenital diarrhea, but I did not annotate them.
- **Quality of life:** There are no formal measures (EQ-5D, PedsQL). Before treatment the burden is high: one family needed TPN. After dietary treatment the Iranian patient was "asymptomatic" at 4 years, with weight and height near the 50th percentile and normal development (PMID 41572200, paraphrased).

---

## 4. Genetic / Molecular Information

**Gene (HGNC REST):** *ACSL5*, HGNC:16526, "acyl-CoA synthetase long chain family member 5".
- Location: 10q25.2
- Previous symbol and aliases: FACL5; ACS5, ACS2
- Database IDs: Entrez 51703; Ensembl ENSG00000197142; UniProt Q9ULC5
- Transcripts: MANE Select NM_203379.2 / ENST00000354655.9; RefSeq NM_016234

**Protein (UniProt Q9ULC5):**
- 683 amino acids, single-pass membrane protein, EC 6.2.1.3.
- Activates long- and medium-chain fatty acids, preferring C16–C18 unsaturated fatty acids. Substrates include oleate, palmitate, linoleate and arachidonate.
- Annotated locations are the mitochondrion (outer membrane), ER membrane and plasma membrane.

**Pathogenic variants**

| Variant | Type | Zygosity / family | Functional evidence | Source |
|---|---|---|---|---|
| NM_203379.1:c.1358C>A, p.(Thr453Lys) | Missense | Homozygous; 6 affected, large consanguineous Omani family (the authors are from Oman) | In vitro: "Thr453Lys is a loss-of-function mutation without any remaining activity". UniProt: loss of oleoyl-CoA ligase activity, with mitochondrial/ER localization unaffected | PMID 33191500; UniProt Q9ULC5 |
| NM_016234.4:c.1748G>A, p.(Gly583Asp) | Missense | Homozygous; 1 female, consanguineous family (the authors are from Iran) | Not functionally tested in the abstract | PMID 41572200 (Vafadar et al., *BMC Pediatr* 2026;26:176) |

- **Classification:** I did not retrieve ClinVar or ACMG classifications.
- **Mechanism:** Loss of function. Both variants are germline.
- **Allele frequencies:** I did not retrieve gnomAD data.
- **Common polymorphisms in UniProt:** p.Met182Val (rs3736946) and p.Thr486Ala (rs12254915).
- **Somatic variants:** Somatic p.Lys388Arg and p.Gly466Asp were seen in colorectal cancer samples. They are unrelated to DIAR13.

**Modifiers, epigenetics, chromosomal abnormalities:** None reported for DIAR13. A canine deletion that includes *ACSL5* is described in Section 14.

---

## 5. Environmental Information

- **Diet:** Dietary long-chain triglyceride is the only relevant exposure (see Section 2).
- **Toxins and infections:** No toxic, occupational or infectious factors are known. Infection does not apply as a cause.

---

## 6. Mechanism / Pathophysiology

**Causal chain** (D = demonstrated in humans; M = shown in mouse or dog; I = inferred)

1. Biallelic *ACSL5* missense variants (Thr453Lys, Gly583Asp) **lead to** loss of ACSL5 enzyme activity. This is D for Thr453Lys (in vitro, PMID 33191500) and not tested for Gly583Asp.
2. Loss of ACSL5 **results in** sharply reduced activation of long-chain fatty acids to long-chain acyl-CoA (CHEBI:33184, long-chain fatty acyl-CoA) in enterocytes. ACSL5 provides about 80% of jejunal mucosal ACSL activity in mice (M, PMID 26977393).
3. Reduced acyl-CoA supply **impairs** re-esterification of absorbed fatty acids into triglyceride and chylomicron assembly. This **leads to** delayed or reduced transfer of dietary long-chain fat into the circulation.
   - M: delayed appearance of serum triglyceride after an olive-oil gavage (PMID 26977393).
   - M: higher fecal free fatty acids in knockout mice (PMID 41623902).
   - M: lipid malabsorption and steatorrhea in dogs lacking ACSL5 (PMID 33106515).
4. At this point the mechanism branches:
   - **4a.** Unabsorbed long-chain fatty acids reaching the distal small intestine **cause** osmotic/secretory diarrhea and loss of calories. This is I in humans; the dog steatorrhea is M.
   - **4b.** Fatty acids in the distal gut **trigger** release of the "ileal brake" hormones GLP-1 and PYY. This **leads to** delayed gastric emptying and reduced food intake.
     - M: shown in intestine-specific and global knockout mice and with an ACSL5 inhibitor (PMID 38499083, 41623902).
     - I: this may explain the vomiting and feeding intolerance seen in infants.
5. Calorie and fat loss combined with reduced intake **results in** severe neonatal failure to thrive (D).
6. Replacing long-chain triglyceride with MCT (medium-chain fatty acids, CHEBI:59554, can be absorbed directly via the portal route) or giving TPN **bypasses** the defect and **leads to** catch-up growth (D, PMID 33191500, 41572200).
7. With age, symptoms resolve and diet therapy can stop (D, as an observation). The reason is unknown; compensation by other ACSL isoforms is I.

**Checklist detail**

| Category | Finding | Terms |
|---|---|---|
| Biochemical defect | Acyl-CoA ligase deficiency | GO:0004467 (long-chain fatty acid-CoA ligase activity) |
| Pathways | — | GO:0001676 (long-chain fatty acid metabolic process); GO:0098856 (intestinal lipid absorption); GO:0019432 (triglyceride biosynthetic process); GO:0034378 (chylomicron assembly); GO:0044539 (long-chain fatty acid import into cell); GO:0006635 (fatty acid beta-oxidation) |
| Cells | — | CL:0019033 (enterocyte); CL:0019035 (small intestine enterocyte); CL:0002563 (intestinal epithelial cell); CL:0000182 (hepatocyte). Hepatocytes are a minor site: liver ACSL activity falls about 50% in knockout mice (PMID 26977393) |
| Subcellular location | — | GO:0005789 (endoplasmic reticulum membrane); GO:0005741 (mitochondrial outer membrane) |
| Chemicals | — | CHEBI:15904 (long-chain fatty acid); CHEBI:30823 (oleate); CHEBI:7896 (hexadecanoate); CHEBI:15534 (oleoyl-CoA); CHEBI:15346 (coenzyme A); CHEBI:17855 (triglyceride) |
| Immune involvement, tissue damage | None reported | — |
| Omics, single-cell, CRISPR data | None specific to DIAR13 | — |

UniProt also lists roles in TRAIL-mediated enterocyte apoptosis and sphingosine-1-phosphate metabolism. Neither has been linked to DIAR13.

---

## 7. Anatomical Structures Affected

- **Primary organ:** Small intestine, UBERON:0002108 (small intestine). Within it, the jejunum (UBERON:0002115, jejunum) is the main site of ACSL5 activity in mice, along with the intestinal mucosa (UBERON:0001242, intestinal mucosa) and villi (UBERON:0001213, intestinal villus).
- **Distal small intestine:** The ileum (UBERON:0002116, ileum) is where the ileal-brake signalling occurs (PMID 38499083, 41623902).
- **Secondary effects:** Systemic undernutrition and growth.
- **Liver:** The liver (UBERON:0002107, liver) expresses ACSL5, but no liver phenotype has been reported in patients.
- **Body system:** Digestive.
- **Lateralization:** Not applicable.

---

## 8. Temporal Development

- **Onset:** Neonatal (HP:0003623, Neonatal onset), within the first weeks of life (PMID 33191500). Onset is acute or subacute once feeding starts.
- **Course:** Severe in infancy and responsive to treatment.
- **Remission:** Remission depends on age. "Treatment is only required during early life" (PMID 33191500). The OMIM-derived summary in MedGen (retrieved only as a search snippet) states that symptoms resolve after about 18 months.
- **Critical period:** Early infancy. Starting MCT or TPN promptly prevents severe growth failure. In the Iranian case, the diet started at 8 months and gastrointestinal symptoms resolved within weeks (PMID 41572200).

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive (HP:0000007).
- **Penetrance and expressivity:** Penetrance appears complete in homozygotes in the Omani family (6 of 6 homozygotes affected). Expressivity data are insufficient.
- **Anticipation and germline mosaicism:** Not applicable or not reported.
- **Consanguinity:** Both reported families are consanguineous.
- **Prevalence:** Unknown. Seven patients from two families have been published. The Iranian case was also posted as a 2024 Research Square preprint.
- **Geography:** Oman (Middle East) and Iran.
- **Sex:** The Iranian patient is female. The sex split of the Omani patients was not available in the abstract.
- **Carrier frequency:** Not retrieved. No gnomAD data.
- **Founder effect:** Possible within the Omani family; not established.

---

## 10. Diagnostics

**Genetic testing**
- Exome sequencing (NCIT:C101295, Whole Exome Sequencing) found both reported variants. The Omani family was studied with exome sequencing plus autozygosity mapping and Sanger confirmation. The Iranian family was studied with proband-only exome sequencing.
- *ACSL5* appears on PanelApp Australia's "Congenital Diarrhoea" and "Fatty Acid Oxidation Defects" panels. A search snippet showed a "Red List (low evidence)" rating; I could not access the page to verify it.
- Microarray, karyotype, mtDNA and repeat testing do not apply.

**Laboratory and biopsy findings**
- No specific biomarker is known.
- Histology was not described in the retrieved abstracts.
- No enzyme assay is available clinically. ACSL activity has been measured with oleate as a substrate in research settings (PMID 33191500, as annotated in UniProt).

**Differential diagnosis** (general clinical knowledge, not sourced for this disease):
- *DGAT1* deficiency, another dietary-fat-dependent congenital diarrhea that is also treated with a low-fat diet
- Abetalipoproteinemia (*MTTP*) and chylomicron retention disease (*SAR1B*)
- Congenital chloride or sodium diarrhea
- Microvillus inclusion disease
- Tufting enteropathy
- Enteroendocrine cell dysgenesis (*NEUROG3*)
- Cow's-milk protein allergy

**Screening:** No newborn screening exists. Cascade carrier testing is possible within affected families.

---

## 11. Outcome / Prognosis

- **Mortality:** No deaths were reported in the retrieved abstracts. Prognosis appears excellent with treatment.
- **Long-term outcome:** At 4 years the Iranian patient had normal growth and development (PMID 41572200). The Omani patients "responded well" (PMID 33191500).
- **Morbidity:** Severe failure to thrive before treatment; complications of TPN are possible.
- **Prognostic factors:** Probably how early treatment starts. This is inferred, not shown.
- **Formal studies:** There are no natural-history or quality-of-life studies.

---

## 12. Treatment

| Intervention | NCIT | Evidence |
|---|---|---|
| Total parenteral nutrition | NCIT:C29484 (Total Parenteral Nutrition) | Effective in the Omani patients (PMID 33191500) |
| MCT-based formula restricted in long-chain triglyceride / MCT-enriched low-fat diet | NCIT:C15447 (Dietary Intervention). There is no NCIT term for MCT; the chemical is CHEBI:757465 (medium-chain triglycerides) | Effective (PMID 33191500, 41572200) |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) | Standard for autosomal recessive conditions |

- **Response rate:** 7 of 7 reported patients responded. Diet can be relaxed in early childhood.
- **Not available:** Pharmacotherapy, pharmacogenomics, gene therapy, cell therapy, RNA therapies and surgery have not been reported. There are no clinical trials.
- **ACSL5 inhibitors:** LP-856866 is being developed as an anti-obesity drug (PMID 41623902). It would mimic the disease, so it is contraindicated in concept here.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling and carrier testing in consanguineous families with a known variant. Prenatal or preimplantation testing is possible once the familial variant is known.
- **Secondary prevention:** Early exome sequencing for neonatal-onset diarrhea with failure to thrive, so that a diet change can start early.
- **Tertiary prevention:** Long-chain fat restriction with MCT during infancy, and nutritional monitoring.
- **Not applicable:** Vaccines, prophylaxis and public-health measures.

---

## 14. Other Species / Natural Disease

**Dog: intestinal lipid malabsorption in the Australian Kelpie**
- Species: NCBITaxon:9615 (Canis lupus familiaris).
- Genetics: a 103.3 kb deletion on CFA28 removes *ACSL5* and also disrupts *ZDHHC6* splicing.
- Phenotype: 17 puppies were affected. Juvenile dogs showed "stunted postnatal growth, steatorrhea, abdominal distension and a wiry coat".
- Inheritance: autosomal recessive with full penetrance; a PCR test is available (O'Brien et al., *Sci Rep* 2020;10:18223, PMID 33106515).
- Relevance: this is the closest natural analogue to DIAR13. It adds direct evidence of fat malabsorption and steatorrhea. The co-disruption of *ZDHHC6* is a confounder.
- Zoonotic potential: none.
- Gene IDs: human *ACSL5* is NCBI Gene 51703. I did not retrieve mouse or dog ortholog Gene IDs.

---

## 15. Model Organisms

All three mouse models use NCBITaxon:10090 (Mus musculus).

| Model | Phenotype | How well it matches human disease | PMID |
|---|---|---|---|
| Global *Acsl5*⁻/⁻ mouse | ACSL activity down about 80% in jejunum, about 50% in liver, about 37% in brown fat; delayed triglyceride absorption; less fat mass; higher energy expenditure; better insulin sensitivity; FGF21 raised about 13- to 16-fold | Partial. Fat absorption is delayed, but there is no neonatal diarrhea or failure to thrive | 26977393 |
| Inducible intestine-specific knockout (villin-CreERT2) | Protected from diet-induced obesity; higher postprandial GLP-1 and PYY; delayed gastric emptying; less food intake on high-fat diet; total fat absorbed not reduced | Matches the satiety and gastric-emptying parts (possibly related to vomiting) | 38499083 |
| Global knockout plus ACSL5 inhibitor LP-856866 | Ileal-brake activation; higher fecal free fatty acids; orlistat reverses the gastric-emptying delay | Supports fatty acids reaching the distal gut | 41623902 |

- **Limitations:**
  - All models were studied in adults, so the neonatal phenotype is not modeled.
  - The mice do not get diarrhea or fail to thrive.
  - Possible species differences in ACSL isoform compensation.
- **Not found:** Zebrafish, fly, iPSC or organoid models of DIAR13.
- **Resources:** I did not query MGI or IMPC.

---

## Key evidence (PMIDs)
- **33191500:** Al-Thihli K … Al-Maawali A. *Clin Genet* 2021. Founding report; homozygous p.Thr453Lys in 6 patients.
- **41572200:** Vafadar M … Kamalzadeh L. *BMC Pediatr* 2026. Homozygous p.Gly583Asp; successful MCT therapy.
- **33106515:** O'Brien MJ … Wade CM. *Sci Rep* 2020. Kelpie dog deletion that includes *ACSL5*.
- **26977393:** Bowman TA … Greenberg AS. *Mol Metab* 2016. Global knockout mouse.
- **38499083:** Griffin JD … Greenberg AS. *Mol Metab* 2024. Intestine-specific knockout mouse.
- **41623902:** Powell DR … Ding ZM. *J Endocr Soc* 2026. Knockout mouse and inhibitor.

## Sources
- [Europe PMC REST: PMID 33191500](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33191500&resultType=core&format=json)
- [Europe PMC records for 41572200, 33106515, 26977393, 38499083, 41623902](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41572200%20AND%20SRC:MED&resultType=core&format=json)
- [HGNC ACSL5](https://rest.genenames.org/fetch/symbol/ACSL5)
- [UniProt Q9ULC5](https://rest.uniprot.org/uniprotkb/Q9ULC5.txt)
- [EBI OLS4](https://www.ebi.ac.uk/ols4/) (ontology terms; MONDO:0957253)
- [PanelApp Australia – Congenital Diarrhoea, ACSL5](https://panelapp-aus.org/panels/89/gene/ACSL5/) (search snippet only)
- [MedGen C5830477 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5830477/index.html) (search snippet only)
- [GeneOnline news, 2026](https://www.geneonline.com/homozygous-acsl5-gene-variant-identified-as-cause-of-congenital-diarrhea-and-enteropathy-treated-with-nutritional-therapy/)
- [PMC4770262 (Bowman 2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4770262); [PMC10990902 (Griffin 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10990902)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 9 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 52 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 14 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000007` - called "Autosomal recessive inheritance", "Inheritance:** Autosomal recessive"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620357` (2 mentions)
- `MedGen:1841113` (1 mention)
- `UMLS:C5830477` (1 mention)
- `MIM:620357` (1 mention)
- `EXT_ID:33191500` (2 mentions)
- `EXT_ID:41572200` (2 mentions)

45 of 52 terms resolved to a current term; the rest could not be looked up either way.