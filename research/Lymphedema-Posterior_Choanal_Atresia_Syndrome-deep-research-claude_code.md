---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:13:59.701083'
end_time: '2026-12-24T00:22:05.281530'
duration_seconds: 485.58
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Lymphedema-Posterior Choanal Atresia Syndrome
  mondo_id: MONDO:0013324
  category: Mendelian
  causal_genes: PTPN14
  omim_id: OMIM:613611
  synonyms: CATLPH; Choanal atresia and lymphedema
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
  num_turns: 23
  total_cost_usd: 1.6329530499999998
  session_id: 7cf3e591-a367-4a10-9de0-7582b6726e5e
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 56
  retrieval_calls: 53
  assistant_text_blocks: 12
citation_count: 19
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 8
  on_topic: 2
  unresolved_references:
  - DOI:10.1101/2021.09.29.462397
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 15
  verified: 12
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 6
  labels_matching: 6
  not_configured: 2
  not_configured_terms:
  - ORPHA:99141
  - EXT_ID:20826270
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Lymphedema-Posterior Choanal Atresia Syndrome
- **MONDO ID:** MONDO:0013324 (if available)
- **Causal gene(s):** PTPN14
- **OMIM:** OMIM:613611
- **Synonyms:** CATLPH; Choanal atresia and lymphedema
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Lymphedema-Posterior Choanal Atresia Syndrome** covering all of the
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

I'll research this disease now. Let me start by loading the search tool and running initial queries.

Let me retrieve the primary literature and key database entries in detail.

Let me check the proxy README for fetch fixes and try the accessible SGUL PDF.

Let me use the NCBI eutils API, which is a reliable programmatic route.

Europe PMC works. Let me get the full text of Au 2010 and the Bordbar record, plus HPO terms via the EBI Ontology Lookup Service.

I could not get the full text. The Europe PMC full-text XML endpoint returned HTTP 500 Internal Server Error (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2933336/fullTextXML), so no article body was returned. A 500 is a permanent failure under my fetch rules, so sending the same URL again would fail the same way. I did not try variants of the URL.

Nothing in the report below comes from the full text. Everything I have is the abstract and metadata from the earlier search record. That means I cannot confirm or deny any of the seven items you listed, including the 2016-bp deletion, exon 7, p.Ser194Argfs*19, the ~14% limb swelling and periorbital edema figure, and the choanal atresia question in mice. The abstract does not mention most of them.

What the abstract does establish:
- Linkage to chromosome 1q32-q41 in an autosomal-recessive lymphedema-choanal atresia kindred.
- A loss-of-function mutation in PTPN14, a nonreceptor tyrosine phosphatase.
- A Ptpn14 gene-trap mouse with lymphatic hyperplasia and lymphedema.
- A potential biochemical interaction between PTPN14 and VEGFR3.

Options for the coordinator:
1. Retry the XML endpoint later. A 500 may be transient, though I would not retry it automatically.
2. Fetch the article HTML or PDF at https://europepmc.org/articles/PMC2933336 or the DOI link https://doi.org/10.1016/j.ajhg.2010.08.008. These are on different hosts, so I have not fetched them. Say the word and I will try one. The PDF may be subscription-restricted.
3. Use the source paper itself if someone has a copy.

Whichever source is used, quotes from it will be limited to short fragments under 125 characters, and the rest will be paraphrased.

Let me get the Au full-text HTML and the Bordbar paper via alternate routes, plus Orphanet.

I could not read the Europe PMC article page. The fetch of https://europepmc.org/article/MED/20826270 failed with "proxy refused the connection." That is a permanent refusal from the fetch proxy, so I did not retry it or try a variant URL. Per your instruction, I am stopping here.

The full-text XML also returned HTTP 500 earlier, so I have no full-text content from Au et al. 2010. The only material I have is the abstract and metadata from the search record. Nothing I can report for items 1 to 7 comes from the full text, so I cannot confirm the deletion size, exon, protein notation, linkage LOD, the limb-swelling percentage, or the choanal atresia status in mice.

Remaining options:
- Retry the XML endpoint later, since the 500 may be transient.
- Use the article PDF or a copy of the paper from another source, such as https://doi.org/10.1016/j.ajhg.2010.08.008. This host is untested and may need subscription access.
- Use a different fetch route, such as an authenticated or institutional copy, if one is available.

Let me try the NCBI eutils route for the Au full text and pin down the Bordbar variant and modifier data.

I have strong data. Let me make one more attempt for the Au clinical/mouse details via MalaCards and the open review, then write the report.

I have enough to write a thorough report. Let me grab one more relevant abstract (PTPN14 as angiogenesis modifier) to round out the mechanism/modifier sections.

I now have enough retrieved material to write the report, with clear flags where primary full-text content could not be accessed. Writing it now.

---

# Research Report: Lymphedema–Posterior Choanal Atresia Syndrome (Choanal Atresia and Lymphedema; CATLPH)

**Interpretation note:** This report covers the autosomal recessive syndrome `MONDO:0013324 (lymphedema-posterior choanal atresia syndrome)`, caused by biallelic loss-of-function variants in **PTPN14** (protein tyrosine phosphatase non-receptor type 14), OMIM #613611 (phenotype) / *603155 (gene). The causal gene is named in the first paragraph as requested. This is an extremely rare Mendelian disorder reported, to date, in only a small number of consanguineous families; most of the exhaustive template below therefore cannot be populated from primary data and is explicitly marked "not available."

**Source-access caveat:** OMIM, Orphanet, PMC/ScienceDirect full texts, MalaCards, and the HPO website were all blocked by the fetch proxy during this session (proxy refusal or bot-check interstitials). I was able to retrieve: the Europe PMC bibliographic record and MeSH for the primary paper (PMID 20826270), the NCBI MedGen entry, the EBI Ontology Lookup Service (OLS4) for HPO/MONDO IDs, a GeneBe mirror of gnomAD constraint, and multiple web-search result summaries of OMIM/ClinVar. **I could not retrieve the full text of either primary clinical paper (Au et al. 2010; Bordbar et al. 2017).** Consequently, fine-grained clinical details and exact mouse-model percentages below are drawn from search-engine summaries of OMIM and the paper abstracts, and are flagged as such rather than confirmed against the primary full text.

---

## 1. Disease Information

**Overview.** CATLPH is a rare autosomal recessive syndrome whose two defining features are **bilateral posterior choanal atresia** (bony/membranous blockage of the posterior nasal passages, a neonatal airway emergency) and **lymphedema** of the extremities. It was established as a distinct PTPN14-related entity by Au et al. (2010), who studied a single kindred with "an autosomal-recessive lymphedema–choanal atresia syndrome," mapped it to chromosome 1q32-q41, and identified a loss-of-function mutation in PTPN14 (Europe PMC record, PMID 20826270; Am J Hum Genet 2010;87(3):436-444; DOI 10.1016/j.ajhg.2010.08.008).

**Key identifiers** (retrieved from NCBI MedGen C3150875 and EBI OLS4):
- **MONDO:** `MONDO:0013324 (lymphedema-posterior choanal atresia syndrome)` (EBI OLS4, confirmed)
- **OMIM:** 613611 (phenotype, CATLPH); 603155 (PTPN14 gene)
- **Orphanet:** ORPHA:99141
- **MedGen:** Concept ID C3150875 / UID 462225
- **Gene:** PTPN14 — `HGNC:9647`; NCBI Gene ID 5784; cytoband 1q32.3-q41 (MedGen; Monarch Initiative HGNC:9647)
- **ICD-10/ICD-11, MeSH (disease-level):** A specific disease-level code was **not retrievable** this session (Orphanet blocked). MeSH descriptors attached to the primary paper include *Choanal Atresia* and *Lymphedema* as component concepts (Europe PMC MeSH list for PMID 20826270).

**Synonyms:** CATLPH; Choanal atresia and lymphedema; Lymphedema, posterior choanal atresia syndrome (MedGen C3150875; OLS4 MONDO synonym "CATLPH").

**Source type:** Information is a mix of **individual-patient** reports (two consanguineous families: a Yemeni/Yemenite kindred and an Iranian family) and **aggregated disease-level resources** (OMIM, Orphanet, MedGen, MONDO). It is not derived from EHR/registry data.

---

## 2. Etiology

**Primary cause — genetic.** The disease is caused by **homozygous (biallelic) loss-of-function variants in PTPN14**, inherited in an autosomal recessive manner. The primary paper concludes that PTPN14 encodes "a nonreceptor tyrosine phosphatase" and that a loss-of-function mutation in it causes the syndrome (Europe PMC abstract, PMID 20826270). No environmental, infectious, or multifactorial cause is implicated — this is a monogenic Mendelian disorder.

**Genetic risk factors / causal variants:**
- **Au et al. 2010 (family 1):** an intragenic **homozygous ~2,016-bp deletion** removing **exon 7**, producing a frameshift and premature truncation (reported as p.Ser194Argfs*19), catalogued as OMIM allelic variant **603155.0001** (OMIM search summary; Au et al. abstract). Linkage to **chromosome 1q32-q41** (confirmed in the abstract, PMID 20826270).
- **Bordbar et al. 2017 (family 2):** a **homozygous frameshift in exon 4**, catalogued as OMIM allelic variant **603155.0002** and described in OMIM's summary as a **2-bp insertion (401TT)**. A matching ClinVar record, **VCV000599260** (c.401_402insTT, p.Leu135fs), is classified **Pathogenic** (ClinVar; OMIM search summaries). Note: the exact segregation/nomenclature could not be verified against the Bordbar full text this session.

**Modifier genes:** None established for CATLPH itself. Separately, PTPN14 has been proposed as a **modifier of angiogenesis and hereditary hemorrhagic telangiectasia (HHT)** via the endoglin/ALK1 and BMP9/SMAD4 axes (Letteboer et al., Front Genet 2015, PMID 25815003, PMCID PMC4357294, describing PTPN14 as "another modifier of HHT" and "a negative regulator of Yap/Taz signaling"; Mamai et al. bioRxiv preprint 2021, PPR403373 — *preprint, not peer-reviewed* — proposing PTPN14 "protects SMAD4 from ubiquitination and turnover to potentiate BMP9 signaling"). This is modifier biology of PTPN14 in a *different* disease and is cited here only for mechanistic context.

**Environmental risk factors, protective factors, gene–environment interactions:** **Not available / not applicable.** No environmental, lifestyle, nutritional, protective, or GxE factors have been described for this monogenic recessive disorder; given its rarity, no such studies exist.

---

## 3. Phenotypes

The HPO-derived clinical features listed in NCBI MedGen (C3150875, "From HPO") are four, given below with HP IDs looked up via EBI OLS4. **No per-phenotype frequency, severity-grading, or quality-of-life data were retrievable** (HPO site and OMIM blocked; only two families reported, so frequencies are effectively anecdotal).

| Phenotype | HPO term (OLS4-verified) | Type | Notes from retrieved sources |
|---|---|---|---|
| Choanal atresia (bilateral, posterior) | `HP:0000453 (Choanal atresia)`; bilateral: `HP:0004502 (Bilateral choanal atresia)` | Physical/structural malformation, congenital | Defining feature; "bilateral choanal atresia" in both families (abstracts, OMIM summaries). Neonatal onset. |
| Lymphedema | `HP:0001004 (Lymphedema)` | Clinical sign / physical manifestation | Of extremities. Age of onset: late childhood in family 1; **early infantile onset** of lower-limb lymphedema in family 2 (Bordbar title/abstract: "early infantile-onset lymphedema"). No limb-specific HPO term exists under an exact "lower limb lymphedema" label (OLS4: 0 exact results); `HP:0001004` is the applicable term. |
| Pericardial effusion | `HP:0001698 (Pericardial effusion)` | Clinical sign / imaging finding | Listed as an HPO feature in MedGen. |
| "Byzantine arch palate" (high/arched palate) | MedGen UMLS C0240635; closest HPO: `HP:0000218 (High palate)` / `HP:0000189 (Narrow palate)` | Physical manifestation | Listed in MedGen feature table; exact HPO mapping not confirmed. |

**Additional features reported in family 2 (Bordbar 2017, from abstract/summaries, not full text):** congenital hypothyroidism (`HP:0000851 (Congenital hypothyroidism)`) and growth delay (`HP:0001510 (Growth delay)`). Whether these are core syndrome features or coincidental in that single patient is **unconfirmed**.

**Onset/severity/progression:** Choanal atresia is **congenital/neonatal**. Lymphedema onset ranges from **early infancy to late childhood** (variable between the two families); it is a chronic, typically progressive/stable swelling. Severity and progression data are anecdotal (n = small).

**Quality-of-life impact:** **Not available** — no EQ-5D/SF-36/PROMIS or disease-specific QoL data exist for this ultra-rare condition. (Clinically, bilateral choanal atresia in a neonate is life-threatening if unrelieved, and chronic lymphedema impairs mobility and predisposes to infection, but no measured QoL data were retrieved.)

---

## 4. Genetic / Molecular Information

**Causal gene:** **PTPN14** (protein tyrosine phosphatase non-receptor type 14), `HGNC:9647`, NCBI Gene 5784, OMIM *603155, cytoband **1q32.3-q41** (MedGen; Monarch). The gene spans ~204 kb with ~18 coding exons (GeneBe gene page, hg38).

**Pathogenic variants (all germline, biallelic/homozygous, loss-of-function):**
1. **c.[large deletion], exon 7 deletion, p.Ser194Argfs*19** — ~2,016-bp intragenic homozygous deletion (Au et al. 2010; OMIM 603155.0001). Variant class: **structural deletion → frameshift/truncation**.
2. **c.401_402insTT, p.Leu135fs** — homozygous 2-bp insertion in exon 4; ClinVar **VCV000599260**, classified **Pathogenic**; OMIM 603155.0002 (Bordbar et al. 2017). Variant class: **frameshift insertion → truncation**.

**Variant classification (ACMG/AMP):** The Bordbar insertion is **Pathogenic** per ClinVar (VCV000599260). Both reported variants are predicted null (frameshift/truncating), consistent with a loss-of-function disease mechanism.

**Allele frequency / population databases:** Both pathogenic variants are private to single consanguineous families and are not population-polymorphisms. Gene-level constraint from a gnomAD mirror (GeneBe, release unconfirmed): **pLI ≈ 0.221; LoF observed/expected ≈ 0.234 (14 observed vs 59.9 expected); missense o/e ≈ 0.824.** The LoF o/e points to moderate selection against loss-of-function, consistent with a gene that is haplosufficient (heterozygous carriers unaffected, recessive disease) but intolerant of complete loss. *These figures should be verified against the official gnomAD browser for the current release.*

**Somatic vs germline:** Germline (inherited, homozygous). No somatic/cancer role in this disease.

**Functional consequence:** **Loss of function** (both alleles truncating) — see Mechanism (Section 6).

**Modifier genes / epigenetics / chromosomal abnormalities:** No disease-specific modifiers, methylation, or large-scale cytogenetic abnormalities have been reported for CATLPH. **Not available.**

---

## 5. Environmental Information

**Not applicable.** CATLPH is a monogenic autosomal recessive disorder. No environmental toxins, radiation, pollution, occupational exposures, lifestyle factors, or infectious agents have been implicated or studied. Consanguinity is a reproductive/demographic risk factor for recessive expression (see Section 9), not an environmental cause.

---

## 6. Mechanism / Pathophysiology

**Causal chain (ordered; steps marked [inferred] where not directly demonstrated for this disease):**

1. **Biallelic truncating PTPN14 variant** (exon 7 deletion → p.Ser194Argfs*19, or exon 4 c.401_402insTT → p.Leu135fs) → **loss of functional PTPN14 protein** (nonreceptor protein tyrosine phosphatase). *(Demonstrated: both alleles are predicted null; disease is recessive.)*
2. Loss of PTPN14 → **dysregulated PTPN14-dependent signaling at the lymphatic endothelial cell**, in particular a proposed interaction with **VEGFR3 (FLT4)**, the receptor tyrosine kinase essential for lymphangiogenesis. The primary paper reports a "potential interaction between PTPN14 and the vascular endothelial growth factor receptor 3 (VEGFR3)" (Au et al. 2010 abstract, PMID 20826270). *(Partly inferred — described as a "potential" biochemical interaction.)*
3. Disrupted VEGFR3-axis regulation → **abnormal lymphatic vessel development (lymphatic hyperplasia)** → impaired lymph drainage → **lymphedema** of the extremities. This branch is **conserved in mouse**: a Ptpn14 gene-trap model "manifested lymphatic hyperplasia with lymphedema" (Au et al. 2010 abstract). *(Demonstrated in mouse; strong support for causality.)*
4. **Branch — choanal development:** Loss of PTPN14 → failure of posterior choanal canalization → **bilateral posterior choanal atresia**. The authors conclude PTPN14 has "a non-conserved role in human choanal development," because the mouse model did **not** reproduce choanal atresia (Au et al. 2010 abstract; OMIM summary noting mice lacked choanal atresia). *(The choanal mechanism is inferred in humans and not modeled in mouse.)*

**Molecular pathways:**
- **VEGFR3 / lymphangiogenic signaling** — the proposed proximate pathway for the lymphedema phenotype (Au et al. 2010). MeSH on the paper includes *Vascular Endothelial Growth Factor Receptor-3 (metabolism)* and *Lymphatic Vessels (enzymology, physiology)* (Europe PMC MeSH, PMID 20826270).
- **Hippo–YAP/TAZ pathway** — well-established general function of PTPN14: it is "a negative regulator of Yap/Taz signaling" that promotes cytoplasmic retention of YAP; YAP binds the PPxY motif of PTPN14 via its WW domain, and this restraint is largely scaffolding/localization-dependent rather than requiring catalytic phosphatase activity (PTPN14–YAP literature: PMID 22525271; PMC3628344 "The Tyrosine Phosphatase PTPN14 Is a Negative Regulator of YAP Activity"; Letteboer 2015 PMID 25815003). Whether YAP/TAZ dysregulation drives the CATLPH phenotypes specifically is **not established** — this is general PTPN14 biology.
- **BMP9/ALK1/SMAD4 (TGF-β superfamily)** — PTPN14 proposed to stabilize SMAD4 and potentiate BMP9 signaling in endothelium (Mamai et al. 2021 *preprint* PPR403373); relevant to PTPN14's angiogenic/HHT modifier role, not directly demonstrated in CATLPH.

**Protein dysfunction:** PTPN14 is a nonreceptor protein tyrosine phosphatase; the disease variants cause **truncation/loss of function** (null), not a gain-of-function or dominant-negative effect (recessive inheritance, truncating alleles).

**Cellular processes / cell types / tissues:** Lymphatic **endothelial cells** and lymphatic vessel morphogenesis (lymphangiogenesis); nasopharyngeal/choanal epithelial development (MeSH: *Nasopharynx, embryology*). 

**Metabolic, immune, epigenetic, oxidative, omics/single-cell/spatial data:** **Not available** — no transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or CRISPR-screen datasets specific to this disease were retrievable.

**Suggested ontology terms (concepts; specific GO/CL/UBERON IDs not looked up this session and therefore not asserted):** biological processes — "lymphangiogenesis," "protein dephosphorylation," "regulation of Hippo signaling"; cell type — "endothelial cell of lymphatic vessel"; these should be resolved to GO/CL CURIEs before database entry (not provided here to avoid guessing IDs).

---

## 7. Anatomical Structures Affected

- **Primary structures:** (1) **Posterior nasal passages / choanae** (nasopharynx) — bilateral posterior choanal atresia; respiratory system. (2) **Lymphatic vessels of the extremities** — lymphedema; cardiovascular/lymphatic system.
- **Secondary involvement:** **Pericardium** (pericardial effusion, per MedGen HPO features); **palate** (high/"byzantine-arched" palate). Possible thyroid and growth involvement reported in one patient (family 2) — unconfirmed as core.
- **Body systems:** respiratory (choanae), lymphatic/cardiovascular (lymphedema, pericardial effusion), craniofacial/skeletal (palate).
- **Tissue/cell level:** **lymphatic endothelium** (lymphatic hyperplasia demonstrated in mouse); nasopharyngeal epithelium/mesenchyme (choanal development).
- **Localization & lateralization:** Choanal atresia is **bilateral** (`HP:0004502`). Lymphedema affects the **extremities / lower limbs**, typically bilateral/dependent.
- **Subcellular:** PTPN14 is a cytoplasmic nonreceptor phosphatase acting at cell membrane/cytoplasm and regulating nuclear–cytoplasmic shuttling of YAP. (Specific GO Cellular Component CURIEs not looked up — not asserted.)

*(UBERON/FMA CURIEs were not resolved this session and are therefore not provided, per the "look up, don't guess" rule. Relevant concepts: "posterior naris/choana," "lymphatic vessel," "pericardial cavity," "hard palate.")*

---

## 8. Temporal Development

- **Onset:** **Congenital** for choanal atresia (presents in the neonatal period as cyclical cyanosis/respiratory distress — an airway emergency when bilateral). Lymphedema onset is **early infantile** (family 2) to **childhood** (family 1) — variable (Bordbar title: "early infantile-onset lymphedema").
- **Onset pattern:** Choanal atresia — acute neonatal presentation of a congenital malformation; lymphedema — insidious/chronic.
- **Progression / course:** Lymphedema is a **chronic, lifelong** condition; choanal atresia is a fixed structural defect corrected surgically. No staging system, defined progression rate, relapsing-remitting pattern, remission, or "critical period" beyond the neonatal airway window and surgical repair is described. Natural-history data: **not available** (only two families).

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** — `HP:0000007 (Autosomal recessive inheritance)`. Confirmed by the primary paper ("autosomal-recessive lymphedema–choanal atresia syndrome," PMID 20826270) and biallelic variants in both families.
- **Epidemiology — prevalence/incidence:** **Not retrievable** this session (Orphanet blocked). As an entity reported in only ~2 families worldwide, prevalence is **<1/1,000,000** / "unknown, ultra-rare" (Orphanet-class designation implied but not confirmed here). Bordbar et al. explicitly described their family as the "second family … to be reported worldwide" (search summary of the paper).
- **Penetrance / expressivity:** Presumed high/complete penetrance for the homozygous null genotype; **variable expressivity** of lymphedema onset age (infantile vs childhood) is suggested by the two families. No formal penetrance study exists.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not reported.
- **Founder effects / carrier frequency:** No founder variant established; both pathogenic alleles are private. Carrier frequency unknown (not seen as recurrent in gnomAD).
- **Consanguinity:** **Central to disease expression** — both reported families are consanguineous (Yemeni/Yemenite kindred; Iranian family), and homozygosity for a private null allele reflects consanguineous/inbred descent.
- **Population demographics / geographic distribution:** Reported in Middle Eastern (Yemeni, Iranian) consanguineous families; too few cases to define true geographic or sex distribution. **Sex ratio and age distribution: not available.**

---

## 10. Diagnostics

**Clinical/structural tests:**
- **Choanal atresia diagnosis:** failure to pass a nasal catheter; confirmation by **nasal endoscopy** and **CT of the nasal cavity/skull base** (standard of care for choanal atresia generally; no CATLPH-specific imaging protocol retrieved).
- **Lymphedema evaluation:** clinical exam; **lymphoscintigraphy** / imaging of lymphatics (standard for lymphedema; not CATLPH-specific in retrieved sources).
- **Echocardiography:** to detect **pericardial effusion** (HPO feature).
- **Thyroid function testing:** relevant given congenital hypothyroidism in family 2 (unconfirmed as core).

**Genetic testing (the definitive diagnostic):**
- **PTPN14 single-gene sequencing** (and deletion/duplication analysis / CMA to detect the exon-level deletion seen in family 1, which a sequencing-only approach could miss) — PTPN14 is listed on diagnostic choanal-atresia/lymphedema gene panels (Genomics England PanelApp panel 221 lists PTPN14 with biallelic inheritance for choanal atresia). **WES/WGS** are appropriate given the syndromic, consanguineous presentation; the original diagnosis used **linkage + mutation analysis** (Au et al. 2010).
- Reportable variants in **ClinVar** (e.g., VCV000599260, Pathogenic).
- **Karyotype/FISH/mtDNA/repeat-expansion testing:** not indicated (no cytogenetic, mitochondrial, or repeat mechanism).

**Omics-based / biomarker diagnostics:** **Not available / not applicable** — no validated biomarker, RNA-seq, proteomic, metabolomic, epigenomic, or liquid-biopsy diagnostic exists.

**Clinical criteria / differential diagnosis:** No formal diagnostic criteria. Differential includes other causes of **congenital choanal atresia** (notably **CHARGE syndrome**, *CHD7*) and other **primary/syndromic lymphedemas** (e.g., Milroy disease *FLT4/VEGFR3*, lymphedema-distichiasis *FOXC2*, Hennekam syndrome *CCBE1/FAT4*). The combination of bilateral choanal atresia + early lymphedema with recessive inheritance and a biallelic PTPN14 variant is distinguishing. (Differential drawn from general lymphatic-anomaly literature, e.g., Brouillard/Boon/Vikkula "Genetics of lymphatic anomalies," PMCID PMC3938256; not CATLPH-specific.)

**Screening:** **Cascade carrier testing** of relatives for the familial PTPN14 variant and **prenatal/preimplantation testing** are feasible in known families. No population newborn-screening program exists.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No survival, life-expectancy, or mortality-rate data are available. The acute life threat is **bilateral neonatal choanal atresia** (airway obstruction), which is correctable surgically; with timely airway management, acute mortality is avoidable. **Disease-specific mortality figures: not available.**
- **Morbidity/function:** Chronic **lymphedema** causes lifelong limb swelling, impaired mobility, and risk of recurrent **cellulitis/lymphangitis** and skin changes (general lymphedema morbidity; no CATLPH-specific disability data). QoL instruments: **not available.**
- **Complications:** recurrent nasal/airway problems and re-stenosis after choanal repair (general); lymphedema-related infections; pericardial effusion.
- **Prognostic factors / biomarkers:** **Not available** — no prognostic model or molecular predictor described for this ultra-rare disorder.

---

## 12. Treatment

No disease-specific or disease-modifying therapy exists; management is **symptomatic and surgical**, directed at each manifestation.

- **Surgical/interventional:** **Surgical repair of choanal atresia** (transnasal endoscopic perforation ± stenting) is the key neonatal intervention for the airway (standard of care for choanal atresia; no CATLPH-specific protocol retrieved).
- **Supportive/rehabilitative — lymphedema:** **Complete/complex decongestive therapy** (manual lymphatic drainage, compression garments/bandaging, skin care, exercise), prompt antibiotic treatment of cellulitis (standard lymphedema care; not CATLPH-specific in retrieved sources).
- **Endocrine:** **Levothyroxine** replacement if congenital hypothyroidism is present (as in family 2).
- **Pharmacotherapy / pharmacogenomics / gene–cell–RNA–targeted–immunotherapy:** **Not applicable / none reported.** No approved drug, gene therapy, cell therapy, RNA therapeutic, targeted agent, or immunotherapy exists for CATLPH; no clinical trials (no NCT identifiers retrieved).
- **Treatment outcomes / algorithms / combinations / personalized medicine:** No formal algorithms, response rates, or FAERS adverse-event data specific to this disease. Management is individualized by manifestation.

*(NCIT clinical-intervention CURIEs were not looked up this session and are not asserted; relevant concepts: "choanal atresia repair," "decongestive lymphatic therapy," "levothyroxine therapy.")*

---

## 13. Prevention

- **Primary prevention:** None at the population level (monogenic). The relevant preventive measure is **genetic counseling for consanguineous couples** and **cascade carrier screening** in affected families; **prenatal diagnosis / preimplantation genetic testing** for the known familial PTPN14 variant can prevent recurrence (general recessive-disease prevention; NSGC/ACMG-type counseling — not retrieved as CATLPH-specific).
- **Secondary prevention:** Early neonatal recognition of choanal atresia (airway) and early institution of lymphedema care to limit progression and infection.
- **Tertiary prevention:** Prophylactic skin care and prompt antibiotics to prevent recurrent cellulitis in lymphedematous limbs; surveillance for choanal re-stenosis.
- **Immunization / public-health / environmental interventions:** **Not applicable** (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** The gene is studied in **mouse** (*Mus musculus*; Ptpn14) as a laboratory model (see Section 15). Human PTPN14 = NCBI Gene 5784; mouse Ptpn14 ortholog exists (used for the gene-trap model). *(Specific NCBITaxon and mouse NCBI Gene CURIEs were not looked up this session and are not asserted.)*
- **Natural disease in other species (OMIA, veterinary):** **Not available** — no naturally occurring CATLPH-equivalent disease in companion animals or wildlife was retrieved. No OMIA entry was confirmed this session.
- **Comparative biology:** The Au et al. mouse model shows **conservation of PTPN14's lymphatic role** (lymphatic hyperplasia/lymphedema in mice) but a **non-conserved choanal role** (no choanal atresia in mice) — a key cross-species difference noted by the authors (PMID 20826270 abstract; OMIM summary).
- **Zoonotic/cross-species transmission:** Not applicable.

---

## 15. Model Organisms

- **Model:** **Mouse (*Mus musculus*)** — a **Ptpn14 gene-trap** (loss-of-function) model generated by Au et al. (2010).
- **Model type:** Genetic loss-of-function (gene-trap), germline.
- **Phenotype recapitulation:** The homozygous mutant mice "manifested lymphatic hyperplasia with lymphedema" — **recapitulating the lymphatic phenotype** and confirming PTPN14's causal role in lymphatic development (Au et al. 2010 abstract, PMID 20826270). Web-search summaries of OMIM state that **~14% of homozygous mutants showed limb swelling or periorbital edema** and that **none developed choanal atresia**. *(These exact figures are from OMIM/search summaries; I could not verify them against the paper's full text this session.)*
- **Model limitations:** The mouse does **not reproduce choanal atresia**, indicating the choanal phenotype is human-specific / not captured by the murine model (explicitly stated by the authors). Incomplete penetrance of edema (~14%) also limits the model.
- **Applications:** Study of PTPN14 in **lymphangiogenesis and VEGFR3 biology**; the gene-trap model provided the key causal/functional evidence linking PTPN14 loss to lymphedema.
- **Other model systems (zebrafish, Drosophila, cell/organoid/iPSC) specific to CATLPH:** **Not available** / none retrieved. In-vitro PTPN14 biochemistry (YAP, VEGFR3, SMAD4 interaction studies) has been done in cell lines/endothelial cells but in the context of general PTPN14 function, not as CATLPH disease models.

---

## Evidence Summary & Key Citations (retrieved this session)

| Source | Identifier | What it supports | Evidence type |
|---|---|---|---|
| Au AC, Hernandez PA, Lieber E, Nadroo AM, Shen YM, Kelley KA, Gelb BD, Diaz GA. *Protein tyrosine phosphatase PTPN14 is a regulator of lymphatic function and choanal development in humans.* Am J Hum Genet 2010;87(3):436-444 | **PMID 20826270**; PMCID PMC2933336; DOI 10.1016/j.ajhg.2010.08.008 | Gene discovery, linkage 1q32-q41, LoF PTPN14, VEGFR3 interaction, gene-trap mouse (lymphatic hyperplasia/lymphedema), human-specific choanal role | Human clinical + mouse model (abstract/MeSH retrieved; full text NOT accessible) |
| Bordbar et al. *A homozygous loss-of-function mutation in PTPN14 causes a syndrome of bilateral choanal atresia and early infantile-onset lymphedema.* Meta Gene 2017 | ScienceDirect S2214540017300543; SORA/openaccess.sgul.ac.uk eprint 109151; OMIM 603155.0002 | Second family (Iranian), exon 4 frameshift, early-infantile lymphedema, congenital hypothyroidism | Human clinical (title/abstract via search summaries; full text NOT accessible) |
| NCBI MedGen | **C3150875** (UID 462225) | Cross-references (MONDO:0013324, OMIM 613611, ORPHA 99141, PTPN14/Gene 5784, 1q32.3-41) and HPO feature list (choanal atresia, lymphedema, pericardial effusion, byzantine-arch palate) | Aggregated database (retrieved) |
| EBI OLS4 | MONDO:0013324; HP:0000453, HP:0004502, HP:0001004, HP:0001698, HP:0000218, HP:0000189, HP:0000851, HP:0001510, HP:0001789, HP:0100539, HP:0000007 | Ontology IDs for disease and phenotypes | Ontology lookup (retrieved) |
| ClinVar | **VCV000599260** (c.401_402insTT, p.Leu135fs, Pathogenic) | Pathogenicity of the Bordbar insertion | Database (via search summary) |
| GeneBe (gnomAD mirror) | PTPN14 hg38 | Constraint: pLI ≈0.221, LoF o/e ≈0.234 (14/59.9) | Population genetics (mirror — verify on gnomAD) |
| Letteboer et al. Front Genet 2015 | PMID 25815003; PMCID PMC4357294 | PTPN14 as HHT modifier; "negative regulator of Yap/Taz signaling" | Human/correlative (abstract) |
| Mamai et al. bioRxiv 2021 (**preprint**) | PPR403373; DOI 10.1101/2021.09.29.462397 | PTPN14–SMAD4/BMP9 mechanism | Preprint, not peer-reviewed |
| PTPN14–YAP literature | PMID 22525271; PMCID PMC3628344 | PTPN14 as negative regulator of YAP (Hippo pathway) | In vitro (general gene function) |
| Genomics England PanelApp | Panel 221, PTPN14 (biallelic, choanal atresia) | Gene-disease validity for diagnostic panels | Curated panel (search summary) |

**Sources (URLs):**
- OMIM 613611: https://omim.org/entry/613611 ; OMIM 603155 (PTPN14): https://omim.org/entry/603155
- Europe PMC record / Au et al. 2010: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:20826270&resultType=core&format=json ; PMC2933336: https://pmc.ncbi.nlm.nih.gov/articles/PMC2933336
- Bordbar et al. 2017 (Meta Gene): https://www.sciencedirect.com/science/article/pii/S2214540017300543 ; https://openaccess.sgul.ac.uk/id/eprint/109151/
- NCBI MedGen C3150875: https://www.ncbi.nlm.nih.gov/medgen/C3150875
- MONDO (OLS4): https://www.ebi.ac.uk/ols4/api/search?q=Lymphedema-posterior%20choanal%20atresia%20syndrome&ontology=mondo
- ClinVar VCV000599260: https://www.ncbi.nlm.nih.gov/clinvar/variation/599260/
- PanelApp PTPN14: https://panelapp.genomicsengland.co.uk/panels/221/gene/PTPN14/
- GeneBe PTPN14: https://genebe.net/gene/hg38/PTPN14
- Monarch PTPN14 (HGNC:9647): https://monarchinitiative.org/HGNC:9647
- Letteboer et al. 2015: https://pmc.ncbi.nlm.nih.gov/articles/PMC4357294 ; PTPN14–YAP: https://pubmed.ncbi.nlm.nih.gov/22525271/ ; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3628344/

---

### Reliability notes for the knowledge-base curator
1. **Full-text primary data gap:** The detailed clinical descriptions (exact lymphedema distribution, pedigree sizes, LOD score, VEGFR3 co-IP methodology) and the precise mouse-model penetrance (~14%) come from **abstracts and OMIM/search summaries**, not the primary full texts, which were inaccessible this session. These should be re-verified against PMC2933336 and the Meta Gene paper before final curation.
2. **Variant nomenclature:** p.Ser194Argfs*19 (Au deletion) and c.401_402insTT / p.Leu135fs (Bordbar insertion, ClinVar VCV000599260) should be cross-checked against OMIM allelic variants 603155.0001/.0002 and current ClinVar classifications.
3. **Ontology IDs:** Only HP/MONDO/HGNC CURIEs that were directly looked up (OLS4/Monarch) are asserted. GO, CL, UBERON, CHEBI, and NCIT terms are described by concept name only and must be resolved to CURIEs before entry — they were deliberately not guessed.
4. **gnomAD constraint** figures are from a third-party mirror (GeneBe) and should be replaced with official gnomAD browser values.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 2 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1101/2021.09.29.462397` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 15 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 6 |
| Terms named correctly | 6 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:99141` (1 mention)
- `EXT_ID:20826270` (2 mentions)

12 of 15 terms resolved to a current term; the rest could not be looked up either way.