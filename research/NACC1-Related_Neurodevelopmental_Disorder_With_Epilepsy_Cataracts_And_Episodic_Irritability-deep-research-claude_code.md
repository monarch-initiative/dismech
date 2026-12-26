---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-25T20:06:53.598271'
end_time: '2026-12-25T20:12:25.929001'
duration_seconds: 332.33
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NACC1-Related Neurodevelopmental Disorder with Epilepsy, Cataracts
    and Episodic Irritability
  mondo_id: MONDO:0044306
  category: Mendelian
  causal_genes: NACC1
  omim_id: OMIM:617393
  synonyms: NECFM; NACC1-related neurodevelopmental disorder; NACC1-related disease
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
  web_search_requests: 7
  num_turns: 15
  total_cost_usd: 1.0553965400000003
  session_id: ed035a92-8793-4cce-bc87-f20b7e8b3885
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 119
  retrieval_calls: 117
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 17
  verified: 15
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:28132692
  quotes_not_checkable: 5
  relevance_assessed: 15
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 57
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 51
  not_configured: 3
  not_configured_terms:
  - OMIM:617393
  - ORPHA:500545
  - MGI:8172584
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NACC1-Related Neurodevelopmental Disorder with Epilepsy, Cataracts and Episodic Irritability
- **MONDO ID:** MONDO:0044306 (if available)
- **Causal gene(s):** NACC1
- **OMIM:** OMIM:617393
- **Synonyms:** NECFM; NACC1-related neurodevelopmental disorder; NACC1-related disease
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NACC1-Related Neurodevelopmental Disorder with Epilepsy, Cataracts and Episodic Irritability** covering all of the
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

I'm checking the remaining sources: the 2023 synaptic study, the 2025 human stem-cell neuron study, the 2023 parent survey, and the OMIM/Orphanet entries.

# NACC1-Related Neurodevelopmental Disorder with Epilepsy, Cataracts and Episodic Irritability (NECFM): Research Report

**Scope and caveats.** This report covers the disorder catalogued as MONDO:0044306 (neurodevelopmental disorder with epilepsy, cataracts, feeding difficulties, and delayed brain myelination), OMIM:617393. The causal gene is **NACC1** (nucleus accumbens associated 1; HGNC:20967 (NACC1)).

The MONDO label differs from the disease name in the request but refers to the same entity. The OMIM number and the NACC1 gene match, and UniProt Q96RE7 annotates p.Arg298Trp as "in NECFM" ([UniProt Q96RE7](https://rest.uniprot.org/uniprotkb/Q96RE7.txt)).

Some sources could not be reached:
- **Blocked by captcha or interstitial pages:** the OMIM, Orphanet, ClinVar, NCBI Gene, MGI and ZFIN pages.
- **No abstract quotes:** the PubMed abstract pages were blocked, so I took quotes from PMC or Europe PMC copies where possible. Where I could not retrieve verbatim text I paraphrase and say so.
- **Ontology terms:** every term was checked in EBI OLS4 during this session.

The literature is small: about six primary clinical or mechanistic papers. Many sections therefore have no data, and I say so where that applies.

---

## 1. Disease information

**Overview.** NECFM is an ultra-rare, severe neurodevelopmental disorder. Almost all reported cases carry the same recurrent de novo heterozygous missense variant, NACC1 c.892C>T (p.Arg298Trp). It was first described by Schoch et al. (2017), who reported seven children with:
- microcephaly
- profound developmental delay and/or intellectual disability
- cataracts
- severe epilepsy, including infantile spasms
- irritability
- failure to thrive
- stereotypic hand movements

([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886); Am J Hum Genet 2017;100(2):343–351, DOI 10.1016/j.ajhg.2016.12.013).

Three features have since been described in more detail:
- **Episodic irritability** is a universal and incapacitating feature ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)).
- **A cyclic hyperkinetic movement disorder** with chorea and dystonia has been described ([PMID 38698576](https://doi.org/10.1002/mdc3.14051)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0044306 (neurodevelopmental disorder with epilepsy, cataracts, feeding difficulties, and delayed brain myelination) | OLS4 |
| OMIM (phenotype) | 617393 | UniProt Q96RE7; [Pharos](https://pharos.nih.gov/diseases/neurodevelopmental%20disorder%20with%20epilepsy,%20cataracts,%20feeding%20difficulties,%20and%20delayed%20brain%20myelination) |
| OMIM (gene) | 610672 | UniProt Q96RE7 |
| Orphanet | ORPHA:500545 | Pharos cross-reference |
| UMLS | C4479333 | Pharos cross-reference |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. It would fall under general categories (epilepsy, intellectual disability, congenital cataract); this is not verified. | — |

**Synonyms.** NECFM; NACC1-related neurodevelopmental disorder; NACC1-related disease (the term used in [PMID 38698576](https://doi.org/10.1002/mdc3.14051)). [NORD](https://rarediseases.org/?p=269187) lists NECFM and an alternate name that includes "bilateral cataract."

**Data source type.** All knowledge comes from aggregated published case series and family-reported (parental) survey data. There are no EHR-based or registry-based datasets.

---

## 2. Etiology

**Causal factors.** The disorder is genetic. It is caused by a recurrent de novo heterozygous NACC1 missense variant, c.892C>T (p.Arg298Trp; dbSNP rs1060505041). Schoch et al. reported an "identical recurrent de novo heterozygous c.892C>T (p.Arg298Trp) variant in … NACC1 … in seven affected individuals" ([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886)).

- **Statistical evidence:** the excess of this variant reached genome-wide significance (p = 1.25 × 10⁻¹⁴; 7 of 17,228 exome cases).
- **Interpretation:** the authors concluded that the findings are consistent with a germline recurrent mutational hotspot that produces an allele-specific neurodevelopmental phenotype.
- **Second variant:** one other de novo NACC1 missense variant, p.Thr304Ala, has been reported with epileptic encephalopathy and intellectual disability ([PMID 39421062](https://doi.org/10.3389/fpsyt.2024.1446698)). The abstract gives the cDNA position inconsistently (c.913A>G vs c.903A>G).

**Risk factors**
- **Genetic:** the only established factor is a de novo occurrence of the hotspot variant.
- **Environmental:** none known.
- **Parental age effect:** not studied.

**Protective factors and gene–environment interactions:** none reported. CTD and GWAS data are not relevant to this disorder.

---

## 3. Phenotypes

Frequencies below come from the 2017 cohort (n = 7; [PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886), Table 1) unless another source is given.

| Phenotype | HPO term | Frequency / details |
|---|---|---|
| Seizures (infantile onset) | HP:0001250 (Seizure) | 7/7. Types: spasms, focal, tonic, generalized tonic, multifocal, febrile/nocturnal. In the 2023 survey, seizures were reported in 11/14 families, and "the majority were under control (9/11)" ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)). |
| Infantile spasms | HP:0012469 (Infantile spasms) | 4/7 |
| Bilateral cataracts | HP:0000518 (Cataract); HP:0000519 (Developmental cataract) for congenital cases | 5/7. Onset from birth to about 10–12 years; surgical extraction was required. Absent in the mosaic individual. |
| Irritability / episodic irritability | HP:0000737 (Irritability) | 7/7 in 2017. All 15 children in the 2023 survey were affected. Onset was "between birth and 12 months." Episodes occur 1–4 times per month; the peak lasts 1–5 days (maximum 10). Prodrome reported by 13/14 families. Half reported improvement with age (7/14) ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)). |
| Pain behaviors during episodes | — (no single HPO term) | All 15 scored above the NCCPC-R pain cutoff (mean 51.9 ± 8.1). |
| Postnatal microcephaly | HP:0005484 (Secondary microcephaly) | 5/7. Sometimes present before seizure onset. |
| Profound developmental delay / intellectual disability | HP:0011344 (Severe global developmental delay); HP:0002187 (Profound intellectual disability) | 7/7. Patients are nonverbal and nonambulatory; the Chinese patient could not sit or walk at 4 years ([PMID 34869110](https://doi.org/10.3389/fped.2021.754261)). |
| Absent speech | HP:0001344 (Absent speech) | Common (the 2023 cohort was described as nonverbal) |
| Hypotonia | HP:0001252 (Hypotonia) | 6/7 |
| Hand stereotypies | HP:0000733 (Motor stereotypy), or the more specific HP:5200018 (Stereotypic upper-extremity movements) | 6/7 |
| Hyperkinetic movement disorder (chorea, dystonia), cyclic and during sleep | HP:0001332 (Dystonia); chorea not looked up | 4/4 in the series of [PMID 38698576](https://doi.org/10.1002/mdc3.14051) |
| Stiffness/spasticity during episodes | HP:0001257 (Spasticity) | 11/14 (2023 survey) |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | 7/7. Gastrostomy in 4/7; failure to thrive in 3/7. |
| Gastroesophageal reflux | HP:0002020 (Gastroesophageal reflux) | 1/7 in 2017. GERD and constipation also appear in the 2023 survey. |
| Constipation | HP:0002019 (Constipation) | Reported (2023); no frequency given |
| Sleep disturbance | HP:0002360 (Sleep disturbance) | 5/7 |
| Delayed CNS myelination | HP:0002188 (Delayed CNS myelination) | 4/7 |
| Decreased brain volume / atrophy | HP:0002059 (Cerebral atrophy) | 6/7 had decreased brain volume; 1 had focal cortical dysplasia; MRI abnormal in 7/7. The Chinese case had widened sulci and a thin corpus callosum. |

**Quality of life.** "Nearly all families (13/14)" described a profound impact of the irritability episodes on their lives ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)). No EQ-5D, SF-36 or other standardized QoL data exist.

---

## 4. Genetic and molecular information

**Gene.**
- Identifiers: NACC1 / NAC1 / BTBD14B; HGNC:20967 (NACC1); NCBI Gene 112939; Ensembl ENSG00000160877; chromosome 19.
- Protein: 527 amino acids. It has a BTB domain (residues 30–94), a BEN domain (374–471) and disordered regions (131–153 and 210–292).
- Function (UniProt): "Functions as a transcriptional repressor," and acts as a "transcriptional corepressor in neuronal cells through recruitment of HDAC3 and HDAC4" ([UniProt Q96RE7](https://rest.uniprot.org/uniprotkb/Q96RE7.txt)).
- Location of Arg298: between the BTB and BEN domains. This is inferred from the residue coordinates, and Daniel et al. describe the site as lying in a predicted α-helix (summary only, not verified verbatim).

**Variant c.892C>T (p.Arg298Trp; rs1060505041).**
- **Type:** missense.
- **Origin:** germline de novo. Mosaicism was seen in one individual (blood: 93 reference vs 20 alternate reads), who had a milder phenotype without cataract or microcephaly ([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886)).
- **Population frequency:** absent from ExAC and gnomAD. A different change at the same residue, p.Arg298Leu, is present (1 in ExAC, 4 in gnomAD).
- **Constraint and in-silico scores:** pLI 0.96; missense z = 5.23; CADD 25.8; GERP++ 4.89.
- **ClinVar classification:** not retrieved (ClinVar was blocked by a captcha).
- **Other variant:** p.Thr304Ala, de novo ([PMID 39421062](https://doi.org/10.3389/fpsyt.2024.1446698)).

**Functional consequence.** The evidence points to a dominant-negative or gain-of-function effect rather than loss of function:
- In mouse neurons, Nacc1-R284W (the mouse equivalent) "impaired glutamatergic neurotransmission in a cell-autonomous manner, likely through a dominant negative mechanism" ([PMID 37533751](https://doi.org/10.3389/fnmol.2023.1115880)).
- Mice lacking Nacc1 reportedly have "no gross neurological or developmental consequences" (as cited in the same paper).
- Mutant neurons show *increased* NACC1 protein, both in mice ([PMID 38388424](https://pubmed.ncbi.nlm.nih.gov/38388424/)) and in human ES cell-derived neurons ([PMID 40910719](https://pubmed.ncbi.nlm.nih.gov/40910719/)).

**Topics with no data:**
- **Modifier genes:** none known.
- **Epigenetics:** no patient methylation data and no episignature reported.
- **Chromosomal abnormalities:** a 19p13 deletion that includes NACC1 was reported in Malan syndrome ([PMID 31574590](https://pubmed.ncbi.nlm.nih.gov/31574590/)). It is not a model of NECFM, because the deletion spans many genes and the variant mechanism is not loss of function.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes or triggers.

In the 2023 survey, 9/14 families could not identify a consistent trigger for irritability episodes. Some noted associations with GI discomfort, overstimulation or lack of sleep, but "none of these are consistent triggers" ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)).

---

## 6. Mechanism and pathophysiology

**Causal chain** (each step is marked as demonstrated or inferred):

1. A de novo NACC1 c.892C>T variant arises in the parental germline or early embryo (hotspot recurrence). This **results in** p.Arg298Trp in the linker region between the BTB and BEN domains. *Human genetic evidence* ([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886)).
2. The mutant protein **shows** greatly increased SUMOylation and **reduced binding** to SynGAP1 and GluK2A. *Demonstrated in vitro and in mouse neurons* ([PMID 37533751](https://doi.org/10.3389/fnmol.2023.1115880)). Ablating SUMOylation "partially restored its interaction with SynGAP1 but did not restore binding to GluK2A."
3. Mutant NACC1 **accumulates**: protein levels rise and nuclear NACC1 increases in cortical pyramidal and parvalbumin interneurons. *Demonstrated in mouse* ([PMID 38388424](https://pubmed.ncbi.nlm.nih.gov/38388424/)) *and in human ESC-derived neurons* ([PMID 40910719](https://pubmed.ncbi.nlm.nih.gov/40910719/)).
4. The excess, altered transcriptional corepressor (via HDAC3/HDAC4 recruitment) **leads to** genome-wide transcriptional changes. In mouse P14 cortex there are more than 1,000 differentially expressed genes: glial transcripts are down and synaptic genes are up. Human neurons show altered synaptic, extracellular matrix and adhesion transcripts, and increased SNAP25, VAMP2 and SYNGAP1 protein. *Demonstrated.* That the changes run through HDAC-mediated repression is *inferred*.
5. The mechanism then branches:
   - **5a. Neurons:** loss of synaptic partner binding and dysregulated synaptic proteins **lead to** impaired glutamatergic neurotransmission. This is cell-autonomous and dominant-negative (*demonstrated in autaptic mouse neurons*). It in turn **leads to** network hyperexcitability: epileptiform EEG and behavioral seizures in Nacc1+/R284W mice (*demonstrated in mouse*) and epilepsy in patients (*the link is inferred*).
   - **5b. Glia:** reduced glial transcripts and diminished GFAP staining (*mouse*) may **contribute to** delayed myelination and reduced brain volume in patients (*inferred*).
   - **5c. Development:** in human neural stem cells, altered adhesion (to collagen I and IV) and a ventral shift in dorsoventral patterning transcripts **may impair** cortical neuron maturation (*in vitro; the link to microcephaly is inferred*) ([PMID 40910719](https://pubmed.ncbi.nlm.nih.gov/40910719/)).
   - **5d. Lens:** the mechanism of cataract is **unknown**. No lens studies were found.
   - **5e. Episodic irritability and movement disorder:** the mechanism is **unknown**. Proposed explanations include pain and paroxysmal sympathetic hyperactivity, but the episodes are "cyclical and lack observable triggers" ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)). Complex I was altered in fibroblasts from one patient (*single observation*) ([PMID 38698576](https://doi.org/10.1002/mdc3.14051)).
6. Together these **result in** profound developmental delay and intellectual disability, epilepsy, hypotonia, stereotypies and hyperkinetic movements, with feeding difficulties as a consequence.

**Suggested GO terms**
- Molecular function: GO:0003714 (transcription corepressor activity); GO:0042803 (protein homodimerization activity), which applies to BTB-domain proteins in general.
- Biological process: GO:0000122 (negative regulation of transcription by RNA polymerase II); GO:0016925 (protein sumoylation); GO:0051966 (regulation of synaptic transmission, glutamatergic); GO:0007268 (chemical synaptic transmission).

**Cell types (CL).** CL:0000679 (glutamatergic neuron); CL:0010012 (cerebral cortex neuron); CL:0000127 (astrocyte); CL:0000128 (oligodendrocyte), inferred from the myelination findings; CL:0011004 (lens fiber cell), inferred and not studied.

**Profiling data**
- Bulk RNA-seq of mouse cortex (P14) and of human ESC-derived neurons, as described above.
- No proteomics beyond Western blots and interaction screens.
- No metabolomics, single-cell or spatial data, and no CRISPR screens.

---

## 7. Anatomical structures affected

**Organs and body systems**
- **Primary:** UBERON:0000955 (brain), particularly UBERON:0000956 (cerebral cortex) and UBERON:0002316 (white matter), which shows delayed myelination.
- **Eye:** UBERON:0000970 (eye) and UBERON:0000965 (lens of camera-type eye), with bilateral cataract.
- **Secondary:** the gastrointestinal tract (feeding difficulty, GERD, constipation). Congenital hip dislocation was seen in one case ([PMID 34869110](https://doi.org/10.3389/fped.2021.754261)).
- **Body systems:** nervous system, visual system, digestive system.

**Name origin.** The gene is named for UBERON:0001882 (nucleus accumbens), where it was first identified as a cocaine-induced gene ([PMID 37533751](https://doi.org/10.3389/fnmol.2023.1115880)). No nucleus accumbens pathology has been reported in patients.

**Subcellular.** GO:0005634 (nucleus) and GO:0005737 (cytoplasm); cytoplasmic distribution depends on phosphorylation (UniProt). Also GO:0016605 (PML body), where SUMOylation regulates recruitment, and synaptic compartments, given the SynGAP1 and GluK2A interactions (GO:0014069 (postsynaptic density) is *inferred*).

**Lateralization.** Cataracts are bilateral; the brain involvement is diffuse.

---

## 8. Temporal development

- **Onset:** congenital to infantile.
  - Irritability: birth to 12 months.
  - Seizures: in infancy (e.g., 7 months in the Chinese case).
  - Cataract: birth to about 10–12 years.
  - Microcephaly: postnatal, sometimes before seizures.
- **Course:** a chronic, lifelong static encephalopathy with episodic exacerbations (irritability episodes 1–4 times per month).
  - Irritability episodes improved with age in 7/14 families.
  - Seizures are often controlled with medication (9/11).
  - Regression and formal staging have not been defined. No natural-history study exists.
- **Critical periods:** not defined. In mice, nuclear NACC1 and the long NACC1 isoform rise between 3 and 6 months ([PMID 38388424](https://pubmed.ncbi.nlm.nih.gov/38388424/)). The human ESC data suggest that embryonic molecular changes affect postnatal cortical maturation ([PMID 40910719](https://pubmed.ncbi.nlm.nih.gov/40910719/)).

---

## 9. Inheritance and population

- **Prevalence and incidence:** unknown and ultra-rare. Combined published cohorts include 7 individuals (2017) and 15 (2023 survey, which may overlap), plus single case reports from China and elsewhere. The 2023 paper's discussion reportedly mentions "over 30" individuals with the recurrent variant, but I could not verify this verbatim.
- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance)). All reported cases are de novo, and no transmission from an affected parent has been reported.
- **Penetrance:** presumed complete for the germline variant.
- **Expressivity:** variable. The mosaic individual was milder, with no cataract, microcephaly or hypotonia.
- **Germline mosaicism and recurrence risk:** not documented in a family. Parental germline mosaicism is theoretically possible.
- **Founder effects, consanguinity, carrier frequency:** not applicable (de novo hotspot).
- **Geography:** patients are reported on four continents ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)), including Chinese patients ([PMID 34869110](https://doi.org/10.3389/fped.2021.754261); [PMID 38763882](https://pubmed.ncbi.nlm.nih.gov/38763882/)).
- **Sex ratio:** 11/15 male in the 2023 survey. This is too small a sample to show a sex bias, and the variant is autosomal.

---

## 10. Diagnostics

- **Genetic testing (primary method):** exome or genome sequencing, ideally trio-based. All index cases were found by WES (NCIT:C101295 (Whole Exome Sequencing)). Epilepsy, developmental and epileptic encephalopathy (DEE) and congenital cataract panels may detect the variant only if NACC1 is on the panel; panel content was not verified. Targeted single-site testing for c.892C>T suits confirmation or parental studies. CMA and karyotype do not detect the variant.
- **Mosaicism:** sequencing depth matters. The mosaic case was detected from allele imbalance in blood.
- **Imaging:** brain MRI shows delayed myelination, decreased brain volume or atrophy, and occasionally cortical dysplasia ([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886)).
- **EEG:** infantile epileptic patterns. Whether hypsarrhythmia occurs with the spasms was not verified in the retrieved text.
- **Ophthalmology:** slit-lamp examination for cataract, which may develop late.
- **Laboratory markers:** no specific biochemical biomarker. Complex I alteration was seen in fibroblasts from one patient.
- **Diagnostic criteria:** none established. Diagnosis rests on molecular confirmation.
- **Differential diagnosis** (based on overlapping features; this list was not taken from a retrieved source):
  - Rett-like disorders (MECP2, FOXG1, CDKL5), which share hand stereotypies and epilepsy.
  - Other DEEs with infantile spasms.
  - Metabolic and peroxisomal disorders with cataract and seizures.
  - Congenital infections. Congenital CMV versus Malan syndrome is an example of this differential.
- **Screening:** no newborn or carrier screening applies (de novo).

---

## 11. Outcome and prognosis

- **Survival and life expectancy:** no data. Reported ages range up to 18 years (2017) and 25 years (2023). No disease-related deaths are reported in the retrieved texts. One family described resuscitation after a drug overdose during symptomatic treatment ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)).
- **Morbidity:** profound intellectual disability; most patients are nonambulatory and nonverbal; gastrostomy dependence (4/7); refractory seizures in a subset; recurrent incapacitating irritability; reduced vision from cataract.
- **Prognostic factors:** mosaicism is associated with a milder phenotype (single case). Irritability episodes tend to improve with age in about half of families.
- **Prognostic biomarkers:** none.

---

## 12. Treatment

There is **no disease-specific therapy**, so management is symptomatic. Clinical trials were not checked directly, and no NACC1-specific trial was found in the retrieved literature.

- **Epilepsy:** NCIT:C264 (Anticonvulsant Agent). The 2017 paper reports "multiple anti-epileptics" without naming them. The Chinese case received CHEBI:6437 (levetiracetam), then CHEBI:39867 (valproic acid) plus clobazam, and seizures were still not well controlled ([PMID 34869110](https://doi.org/10.3389/fped.2021.754261)). The p.Thr304Ala patient had recurrent seizures despite anticonvulsants ([PMID 39421062](https://doi.org/10.3389/fpsyt.2024.1446698)). Treatment of infantile spasms (e.g., ACTH or vigabatrin) is not reported specifically for NECFM.
- **Episodic irritability** ([PMID 37667351](https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/)):
  - Families tried a mean of 8.5 medications (range 1–53).
  - Psychotropic and sedative medications were most effective (7/15), including benzodiazepines such as CHEBI:3756 (clonazepam), diazepam and lorazepam.
  - CHEBI:46631 (clonidine) was effective in 6/15.
  - Medical cannabis/THC was effective in 4/15.
  - Opioids were tried by 5/15, and CHEBI:8069 (phenobarbital) was also tried.
  - A parent's comment: "Nothing we have ever tried has prevented or lessened the length of the episodes themselves."
- **Surgery:** NCIT:C157809 (Cataract Surgery); lens extraction was required in all patients with cataract. NCIT:C52006 (Gastrostomy) for feeding failure.
- **Supportive care and rehabilitation:** NCIT:C15302 (Physical Therapy) and NCIT:C121351 (Occupational Therapy); rehabilitation produced some motor improvement in case reports. Speech-language therapy (NCIT has only "Speech Language Therapy," C159273, which was found by non-exact search). Bowel regimens such as enemas for constipation, and sleep aids.
- **Pharmacogenomics:** no data.
- **Gene, RNA or cell therapy:** none. Because the mechanism appears dominant-negative or gain-of-function, allele-specific knockdown (ASO/siRNA) is a theoretical approach. That is my inference, not a published proposal.

---

## 13. Prevention

- **Primary prevention:** not possible, because the variant arises de novo.
- **Genetic counseling (NCIT:C15240 (Genetic Counseling)):** recurrence risk for parents is low but not zero, because of possible germline mosaicism. Prenatal or preimplantation testing can be offered for the known variant in later pregnancies. An affected individual would have a 50% transmission risk, but none are reported to have reproduced.
- **Tertiary prevention:**
  - Regular ophthalmologic surveillance, since cataracts can appear as late as about 12 years.
  - Seizure management.
  - Nutritional monitoring and gastrostomy.
  - Cautious sedative dosing, given the overdose event reported.
- **Immunization and public health measures:** not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** no NACC1-associated disease is reported in animals. OMIA was not retrieved.
- **Orthologs:** mouse *Nacc1*. Human R298 corresponds to mouse R284 and is "conserved in all four species shown" ([PMID 28132692](https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886)). Mouse, zebrafish and other ortholog IDs could not be retrieved because the NCBI, MGI and ZFIN pages were blocked.
- **Taxa studied:** NCBITaxon:9606 (Homo sapiens) and NCBITaxon:10090 (Mus musculus).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Description | Recapitulation | Source |
|---|---|---|---|
| **Nacc1+/R284W knock-in mouse** (allele Nacc1em1Mdif, MGI:8172584; CRISPR, C57BL/6) | Studied from E17.5 to 8 months; heterozygous and homozygous animals | "Both genders had delayed weight gain, epileptiform discharges and altered power spectral distribution in cortical electroencephalogram, behavioral seizures, and marked hindlimb clasping." Homozygosity worsened survival, weight gain and the increase in nuclear NACC1. Synapse number was unchanged; synaptic proteins were altered; glial transcripts were reduced. | [PMID 38388424](https://pubmed.ncbi.nlm.nih.gov/38388424/) (J Neurosci 2024;44(14):e1610232024); [MGI allele](https://www.informatics.jax.org/allele/MGI:8172584) |
| **Autaptic mouse glutamatergic neurons expressing Nacc1-R284W** | In vitro electrophysiology and an interaction screen | Dominant-negative impairment of glutamatergic transmission; increased SUMOylation; loss of SynGAP1/GluK2A binding | [PMID 37533751](https://doi.org/10.3389/fnmol.2023.1115880) |
| **Isogenic human ESC-derived cortical neurons** (control, heterozygous, homozygous) | In vitro human model | Increased NACC1 protein; altered synaptic, extracellular matrix and adhesion transcripts; increased SNAP25, VAMP2 and SYNGAP1; altered patterning and adhesion of neural stem cells | [PMID 40910719](https://pubmed.ncbi.nlm.nih.gov/40910719/) (Hum Mol Genet 2025;34(21):1796–1807) |
| **Patient fibroblasts** | One patient | Complex I alteration | [PMID 38698576](https://doi.org/10.1002/mdc3.14051) |
| **Nacc1 knockout mouse** | Loss of function | No gross neurological phenotype reported, which argues against haploinsufficiency as the mechanism | as cited in [PMID 37533751](https://doi.org/10.3389/fnmol.2023.1115880) |

**Model limitations**
- No cataract phenotype has been reported in the mouse, and none was described in the retrieved abstract.
- Microcephaly and the episodic irritability are not modeled.
- Mouse synapse number is unchanged, which contrasts with the human brain atrophy.

---

## Key references

1. Schoch K et al. A Recurrent De Novo Variant in NACC1 Causes a Syndrome Characterized by Infantile Epilepsy, Cataracts, and Profound Developmental Delay. *Am J Hum Genet* 2017;100:343–351. PMID 28132692. https://pmc.ncbi.nlm.nih.gov/articles/PMC5294886
2. Lyu B et al. A New Case of de novo Variant c.892C>T (p.Arg298Trp) in NACC1: A First Case Report From China. *Front Pediatr* 2021;9:754261. PMID 34869110.
3. Daniel JA et al. An intellectual-disability-associated mutation of the transcriptional regulator NACC1 impairs glutamatergic neurotransmission. *Front Mol Neurosci* 2023;16:1115880. PMID 37533751.
4. Schoch K et al. Parental perspectives of episodic irritability in an ultra-rare genetic disorder associated with NACC1. *Orphanet J Rare Dis* 2023;18:269. PMID 37667351. https://pmc.ncbi.nlm.nih.gov/articles/PMC10476425/
5. Deehan MA et al. Nacc1 Mutation in Mice Models Rare Neurodevelopmental Disorder with Underlying Synaptic Dysfunction. *J Neurosci* 2024;44(14):e1610232024. PMID 38388424.
6. Komulainen-Ebrahim J et al. Hyperkinetic Movement Disorder Caused by the Recurrent c.892C>T NACC1 Variant. *Mov Disord Clin Pract* 2024;11(6):708–715. PMID 38698576.
7. Sun DR et al. (in Chinese) *Zhonghua Er Ke Za Zhi* 2024;62(6):574–576. PMID 38763882 (no abstract available).
8. Wu J et al. Case report: A novel de novo variant of NACC1 caused epileptic encephalopathy and intellectual disability. *Front Psychiatry* 2024;15:1446698. PMID 39421062.
9. Deehan M et al. ESC derived human cortical neurons harboring the NACC1 c.892C>T p.R298W missense mutation exhibit molecular differences from controls that influence neuronal maturation. *Hum Mol Genet* 2025;34(21):1796–1807. PMID 40910719.
10. UniProt Q96RE7 (NACC1_HUMAN). https://rest.uniprot.org/uniprotkb/Q96RE7.txt
11. Pharos disease cross-references (OMIM/Orphanet/UMLS/MONDO). https://pharos.nih.gov/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 5 |
| References weighed for topical relevance | 15 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:28132692`: "identical recurrent de novo heterozygous c.892C>T (p.Arg298Trp) variant in … NACC1 … in seven affected individuals"
  - closest text in source: "We observe an identical recurrent de novo heterozygous c.892C>T (p.Arg298Trp) variant in the nucleus accumbens associated 1 (NACC1) gene in seven affected individuals"
- `PMID:28132692`: "conserved in all four species shown"
  - closest text in source: "The amino acid residue is conserved in all four species and is within a stretch of identical residues"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC5294886`: "identical recurrent de novo heterozygous c.892C>T (p.Arg298Trp) variant in … NACC1 … in seven affected individuals"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10476425`: "the majority were under control (9/11)"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10476425`: "none of these are consistent triggers"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10476425`: "cyclical and lack observable triggers"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC5294886`: "conserved in all four species shown"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 57 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 51 |
| Terms named correctly | 51 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617393` (1 mention)
- `ORPHA:500545` (1 mention), reported as "Orphanet"
- `MGI:8172584` (3 mentions)

57 of 61 terms resolved to a current term; the rest could not be looked up either way.