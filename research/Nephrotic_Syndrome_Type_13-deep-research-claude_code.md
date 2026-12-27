---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T07:21:58.611716'
end_time: '2026-12-23T07:27:59.556599'
duration_seconds: 360.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nephrotic Syndrome Type 13
  mondo_id: MONDO:0014818
  category: Mendelian
  causal_genes: NUP205
  omim_id: OMIM:616893
  synonyms: NPHS13; NUP205 familial nephrotic syndrome; familial nephrotic syndrome
    caused by mutation in NUP205; nephrotic syndrome, type 13; NPHS13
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
  web_search_requests: 6
  num_turns: 16
  total_cost_usd: 0.935741045
  session_id: bb28a1ef-f1cc-4f78-9174-fcf7f9dd5b65
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 99
  retrieval_calls: 97
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 3
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:26878725
  - PMC:PMC4811732
  relevance_assessed: 12
  on_topic: 10
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 49
  verified: 45
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 43
  labels_matching: 43
  not_configured: 3
  not_configured_terms:
  - CCID:009001
  - MGI:2141625
  - MGI:6209645
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nephrotic Syndrome Type 13
- **MONDO ID:** MONDO:0014818 (if available)
- **Causal gene(s):** NUP205
- **OMIM:** OMIM:616893
- **Synonyms:** NPHS13; NUP205 familial nephrotic syndrome; familial nephrotic syndrome caused by mutation in NUP205; nephrotic syndrome, type 13; NPHS13
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nephrotic Syndrome Type 13** covering all of the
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

Still gathering sources: I have the original family report and a 2023 YAP/TAZ mechanism study. Now looking at curation records, reviews, and model-organism data.

# Nephrotic Syndrome Type 13 (NPHS13; MONDO:0014818; OMIM #616893): research report

**Scope:** This report covers MONDO:0014818 (nephrotic syndrome, type 13), caused by biallelic variants in **NUP205** (HGNC:18658 (NUP205); nucleoporin 205; chromosome 7q33; NCBI Gene 23165). It does not cover other numbered NPHS entries.

**Retrieval limits:**
- PubMed pages and some full texts only partly loaded. Some details below come from curator summaries (Genomics England PanelApp) rather than the primary paper, and are marked as such.
- I could not retrieve the OMIM page itself, Orphanet, ICD-10/11, MeSH, ClinVar or gnomAD records for NUP205. Fields that depend on them are marked "not retrieved."
- Verbatim quotes were limited by the fetch tools. Quotes below are short excerpts.

---

## 1. Disease information

**Overview.** NPHS13 is an autosomal recessive, early-onset steroid-resistant nephrotic syndrome (SRNS) with focal segmental glomerulosclerosis (FSGS). MedGen, citing OMIM, says: "Nephrotic syndrome type 13 (NPHS13) is a steroid-resistant form of nephrotic syndrome with focal segmental glomerulosclerosis" ([MedGen C4225165](https://www.ncbi.nlm.nih.gov/medgen/C4225165), citing Braun et al. 2016). OMIM lists the phenotype as provisional ("?Nephrotic syndrome, type 13"), according to [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/106/gene/NUP205/).

The disease belongs to a group of nucleoporin-associated SRNS. A 2024 review covers six such genes: NUP85, NUP93, NUP107, NUP133, NUP160 and NUP205 (Yao et al., *Pediatr Nephrol* 2025;40:629–649, PMID 39331077, DOI 10.1007/s00467-024-06494-3).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0014818 (nephrotic syndrome, type 13) | OLS4; MedGen |
| OMIM phenotype | #616893 | MedGen |
| OMIM gene | *614352 (NUP205) | MedGen; Najafi 2022 |
| MedGen | C4225165 (UID 900240) | MedGen |
| Parent concepts | MONDO:0044765 (steroid-resistant nephrotic syndrome); MONDO:0100313 (focal segmental glomerulosclerosis) | OLS4 |
| ClinGen | Glomerulopathy GCEP, **Limited** (CCID:009001), per the PanelApp curator comment; not checked on ClinGen directly | PanelApp |
| Orphanet / ICD-10 / ICD-11 / MeSH | Not retrieved. MedGen lists no Orphanet ID. | — |

**Synonyms:** NPHS13; nephrotic syndrome, type 13; NUP205 familial nephrotic syndrome; familial nephrotic syndrome caused by mutation in NUP205.

**Source of information:** All evidence is aggregated, disease-level literature built on a small number of case reports (three unrelated families in total). There is no EHR or registry data.

## 2. Etiology

- **Cause:** Homozygous (biallelic) germline missense variants in NUP205. Braun et al. reported that NUP93 knockdown reduced the presence of NUP205 in the nuclear pore complex (NPC) "and, reciprocally, a NUP205 mutation abrogated NUP93 interaction" (Braun et al., *Nat Genet* 2016, PMID 26878725, [PMC4811732](https://pmc.ncbi.nlm.nih.gov/articles/PMC4811732/)).
- **Genetic risk factors:**
  - Biallelic NUP205 variants.
  - Consanguinity: two of the three reported families come from consanguineous populations (the Iranian cohort, and a family of Arabic descent per the PanelApp summary). The original Turkish family was recorded as non-consanguineous (Braun 2016, Table 1).
- **Strength of evidence:**
  - ClinGen rates the gene–disease link "Limited."
  - PanelApp (Genomics England) is Amber, with a July 2026 proposal to promote to Green. The curator cites "three unrelated cases and functional evidence" ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/106/gene/NUP205/)).
  - An earlier 2019 PanelApp review noted "No positive cases in >600 cases referred for SRNS."
- **Environmental risk, protective factors, gene–environment interactions:** None reported. No modifier or protective alleles are known.

## 3. Phenotypes

| Phenotype | HPO | Type | Onset / course | Frequency (reported cases) | Source |
|---|---|---|---|---|---|
| Steroid-resistant nephrotic syndrome | HP:0012588 (Steroid-resistant nephrotic syndrome) | clinical / lab | Early childhood (1–3 y); progressive | 4/4 individuals | PMID 26878725; PMID 36245711 |
| Focal segmental glomerulosclerosis | HP:0000097 (Focal segmental glomerulosclerosis) | biopsy | Seen on biopsy at about 3–3.5 y | 2/2 biopsied (family A1733) | PMID 26878725 |
| Stage 5 CKD / kidney failure | HP:0003774 (Stage 5 chronic kidney disease) | clinical | 7 y in one sibling; review median 7 y | ≥1/4 | PMID 26878725; PMID 39331077 |
| Bicuspid aortic valve | HP:0001647 (Bicuspid aortic valve) | physical | Not stated | 1/4 (A1733-22) | PMID 26878725 |
| Aortic insufficiency | HP:0001659 (Aortic regurgitation) | physical | Not stated | 1/4 | PMID 26878725 |
| Aortic root enlargement | HP:0002616 (Aortic root aneurysm); nearest available HPO term | physical | Not stated | 1/4 | PMID 26878725 |

- **Expected nephrotic-syndrome features (inferred, not documented case by case):** proteinuria HP:0000093 (Proteinuria) / HP:0012593 (Nephrotic range proteinuria), HP:0003073 (Hypoalbuminemia), HP:0000969 (Edema) and HP:0003124 (Hypercholesterolemia). MedGen's HPO annotations list only FSGS, SRNS and CKD stage 5.
- **Onset:** HP:0011463 (Childhood onset).
- **Quality of life:** No disease-specific data. Burden comes from chronic nephrotic syndrome, dialysis and transplantation.

## 4. Genetic / molecular information

- **Gene:** NUP205, HGNC:18658; transcript NM_015135.
- **Reported variants:**

| Variant | Zygosity | Population | Phenotype | Classification | Source |
|---|---|---|---|---|---|
| c.5984T>C, p.Phe1995Ser (NM_015135.2, exon 43) | Homozygous; segregates maternal/paternal | Turkish siblings, family A1733 | Onset at 3 y and 2 y; FSGS; one had kidney failure at 7 y; one had BAV, AI and aortic root enlargement | PolyPhen-2 0.888; SIFT deleterious; residue conserved to *D. melanogaster*; abolishes NUP93 binding | PMID 26878725 |
| p.Cys1032Tyr | Not stated (reported as biallelic) | Arabic descent | SRNS | — | PMID 29127259, from the PanelApp curator summary. Warejko 2018 Table 1 lists 2 NUP205 families. |
| c.3329T>C, p.(Leu1110Pro) (NM_015135.3; rs1584675898) | Homozygous (trio exome) | Iranian, consanguineous cohort | Onset at 1 y | ACMG: Pathogenic; ClinVar: Likely pathogenic; not present in gnomAD | Najafi 2022, PMID 36245711, [PMC9555279](https://pmc.ncbi.nlm.nih.gov/articles/PMC9555279/) |

- **Other variant facts:**
  - All reported variants are missense and germline. No somatic involvement is relevant.
  - PanelApp gives the mode of pathogenicity as "loss-of-function variants do not cause this phenotype" (August 2026 entry), which fits the complete embryonic lethality of null alleles in mice (§15).
  - The variants are best read as hypomorphic or interaction-disrupting missense alleles. This is inferred.
- **Related non-renal phenotype:** Biallelic NUP205 missense variants (p.Thr1044Met and p.Pro1610Arg) were reported in a patient with congenital heart disease and heterotaxy (Chen et al. 2019, cited in Marquez 2021, PMID 33065118). p.Pro1610Arg failed to rescue cilia loss in *Xenopus*. Heterotaxy maps to HP:0030853 (Heterotaxy).
- **Not reported:** modifier genes, epigenetic changes, chromosomal abnormalities, and population allele frequencies beyond the gnomAD absence of p.Leu1110Pro.

## 5. Environmental information

There are no known environmental, lifestyle or infectious contributors. Infections and other general nephrotic-syndrome complications are secondary, not causal.

## 6. Mechanism / pathophysiology

**Causal chain**

1. A biallelic NUP205 missense variant (e.g., p.Phe1995Ser) disrupts the NUP205 protein. This is demonstrated.
2. The mutant protein loses its binding to NUP93 in the NPC inner ring (GO:0044611 (nuclear pore inner ring)). The co-IP in HEK293 cells is demonstrated: "The mutant NUP205 allele … p.Phe1995Ser, abrogated this interaction" (PMID 26878725). Braun et al. describe NUP205 as "a direct protein interaction partner of NUP93 within the inner ring of the NPC."
3. This leads to faulty NPC assembly or composition in podocytes (CL:0000653 (podocyte)). That this happens in vivo is inferred. In podocytes, NUP93 knockdown reduced NUP205 (PMID 26878725).
4. **Branch A: YAP/TAZ.** Loss of NUP205 impairs nuclear import of YAP and TAZ (GO:0006606 (protein import into nucleus)), which reduces TEAD1-dependent transcription in Hippo signaling (GO:0035329 (hippo signaling)). This was shown by knockdown in cultured cells: "NUP205 is essential for YAP/TAZ nuclear import" (Ester et al., *Hum Mol Genet* 2023, PMID 37565816, [PMC10630254](https://pmc.ncbi.nlm.nih.gov/articles/PMC10630254/)).
   - Target genes CYR61 and DIAPH3 decreased; CTGF and ANKRD1 showed a downward trend.
   - TAZ drives NUP205 expression, forming a feedback loop.
   - NUP205 knockdown did not change SMAD4 localization. This finding comes from a partly summarized section.
   - The patient variant itself was not tested.
5. Reduced YAP/TAZ activity leads to lower podocyte proliferation, more basal cell death and greater sensitivity to oxidative stress (H₂O₂, CHEBI:16240 (hydrogen peroxide)) and to Adriamycin (CHEBI:28748 (doxorubicin)). This is shown in vitro in immortalized mouse podocytes (PMID 37565816).
6. **Branch B: cilia.** Nup205 depletion leads to loss of cilia (GO:0060271 (cilium assembly)) and left–right patterning defects (GO:0007368 (determination of left/right symmetry)) in *Xenopus* (PMID 33065118). This may explain the cardiac or laterality findings, such as BAV and heterotaxy. Its relevance to the kidney phenotype is speculative.
7. Podocyte injury and loss break down the glomerular filtration barrier (GO:0003094 (glomerular filtration)). The result is nephrotic-range proteinuria and FSGS, which then progress to kidney failure. This step is inferred from general podocytopathy biology.

**Other mechanism categories**
- Steroid resistance likely reflects a primary structural podocyte defect rather than an immune one. This is inferred. No immune involvement is reported.
- No omics, single-cell or CRISPR-screen data specific to NPHS13 were found. The Ester proteomics data are in PRIDE PXD040448 (from the summarized part of the paper).
- GO terms for the gene product: GO:0005643 (nuclear pore); GO:0017056 (structural constituent of nuclear pore); GO:0006406 (mRNA export from nucleus).

## 7. Anatomical structures

- **Primary:** UBERON:0002113 (kidney) and UBERON:0000074 (renal glomerulus). Disease is bilateral.
- **Cell type:** CL:0000653 (podocyte).
- **Secondary:** UBERON:0000948 (heart) and UBERON:0002137 (aortic valve), seen in one patient.
- **Subcellular:** GO:0005643 (nuclear pore) and GO:0044611 (nuclear pore inner ring). There is possible localization at the cilium base: overexpressed GFP-NUP205 appeared "at the nuclear periphery as well as at the cilium base" (PMID 33065118).

## 8. Temporal development

- **Onset:** Infancy to early childhood: 1 y, 2 y and 3 y in reported cases. The review gives a median of 2 y (PMID 39331077). Onset is chronic and insidious.
- **Progression:** Progressive, leading to kidney failure. One sibling reached kidney failure at 7 y and was transplanted at 7 y. The review gives a median age at kidney failure of 7 y for NUP205 (PMID 39331077).
- **Remission:** No spontaneous remission is reported. One sibling had a partial response to steroids (PMID 26878725).

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance), recorded in PanelApp as biallelic.
- **Penetrance and expressivity:** Penetrance appears full in the reported homozygotes. Expressivity varies: the cardiac features appeared in only one sibling.
- **Anticipation and mosaicism:** None reported.
- **Epidemiology:** Ultra-rare. Prevalence and incidence are unknown.
  - Three families worldwide: Turkish, Arabic-descent and Iranian.
  - NUP205 accounted for 2/300 SRNS families (about 0.7%; Warejko 2018 Table 1, PMID 29127259) and 1/30 Iranian consanguineous families (PMID 36245711).
  - 0 positive cases among more than 600 SRNS referrals in the UK (PanelApp).
- **Sex ratio:** Not determinable. Reported cases include one female and one male sibling.
- **Founder effects and carrier frequency:** Not reported. Not retrieved from gnomAD.

## 10. Diagnostics

- **Clinical tests:**
  - Urine protein/creatinine ratio, serum albumin, lipids, and eGFR/creatinine.
  - Kidney biopsy showing FSGS.
  - Echocardiography, given the aortic valve and root findings in one patient. This is a reasonable recommendation inferred from that case.
- **Genetic testing:**
  - Exome or trio exome (used in all three families) or an SRNS gene panel that includes NUP205. NUP205 is on the Genomics England proteinuric renal disease panel (R184) as Amber.
  - CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not relevant.
- **Differential diagnosis:**
  - Other monogenic SRNS: NPHS1, NPHS2, WT1, PLCE1, and the other NUP genes (NUP93, NUP107, NUP85, NUP133, NUP160), plus XPO5.
  - Immune-mediated FSGS, and minimal change disease.
- **Screening:** There is no newborn screening. Cascade testing of siblings and carrier testing of parents are possible once the familial variants are known.

## 11. Outcome / prognosis

- Progression to kidney failure in childhood is expected. The review gives a median of 7 y for NUP205 (PMID 39331077).
- Mortality and quality-of-life data are not available.
- Complications are those of nephrotic syndrome and CKD (infection, thrombosis, dyslipidemia, hypertension HP:0000822 (Hypertension)), plus possible aortic valve and root disease. These are inferred.
- No prognostic biomarkers are known.

## 12. Treatment

There is no disease-specific therapy. Most patients with nucleoporin-related SRNS are resistant to immunosuppressants (PMID 39331077, a group-level statement).

**Glucocorticoids**
- Glucocorticoids (NCIT:C2322 (Corticosteroid); CHEBI:8382 (prednisone)): one sibling had a partial response (PMID 26878725).

**Calcineurin inhibitors**
- Calcineurin inhibitors (NCIT:C146638 (Calcineurin Inhibitor); CHEBI:4031 (cyclosporin A), CHEBI:756389 (tacrolimus)) are commonly tried in SRNS.
- I found no NUP205-specific data on their effect.

**Antiproteinuric therapy**
- ACE inhibitors (NCIT:C247 (ACE Inhibitor)) and angiotensin II receptor blockers (NCIT:C66930 (Angiotensin II Receptor Antagonist)) reduce protein leakage.
- They are standard supportive care for SRNS. There are no NUP205-specific data.

**Kidney replacement**
- Dialysis (NCIT:C15221 (Dialysis)) and kidney transplantation (NCIT:C15265 (Kidney Transplantation)).
- One sibling was transplanted at 7 y (PMID 26878725).
- Post-transplant recurrence is generally low in monogenic SRNS, but this has not been documented specifically for NUP205.

**Experimental therapy**
- No gene, RNA or targeted therapies and no clinical trials were identified.
- Restoring YAP/TAZ activity has been suggested only at the hypothesis level (PMID 37565816).

## 13. Prevention

- Genetic counseling: 25% recurrence risk for each pregnancy when both parents are carriers.
- Carrier testing of relatives, and prenatal or preimplantation testing once the familial variants are known.
- Counseling on consanguinity risk.
- Tertiary prevention: blood pressure and proteinuria control, and planning for transplantation.
- No vaccine or public-health measures apply beyond routine infection prophylaxis in nephrotic syndrome.

## 14. Other species

- No naturally occurring NUP205-related nephropathy in animals was found. OMIA was not searched successfully.
- NUP205 is conserved. The patient residue Phe1995 is conserved to *Drosophila* (PMID 26878725).
- The mouse orthologue is Nup205 (MGI:2141625).

## 15. Model organisms

- **Mouse** (NCBITaxon:10090 (Mus musculus)):
  - Allele: Nup205^em1(IMPC)J (MGI:6209645), an endonuclease-mediated null.
  - Homozygotes die before implantation: they are recovered at E3.5 but not at E7.5, and blastocysts fail to hatch ([MGI](https://www.informatics.jax.org/allele/MGI:6209645)). IMPC records preweaning lethality with complete penetrance ([IMPC](https://mousephenotype.org/data/genes/MGI:2141625)).
  - Heterozygotes show decreased lean mass, increased body fat and increased circulating cholesterol.
  - There is no kidney-specific (e.g., podocyte-conditional) model. Null mice cannot model the kidney disease.
- ***Xenopus*** (NCBITaxon:8364 (Xenopus tropicalis)) (PMID 33065118):
  - Methods: morpholino knockdown, confirmed by CRISPR mosaic knockout.
  - Cilia: a 40% reduction in cilia at the left–right organizer, and loss of cilia in epidermal cells and the pronephros.
  - Laterality: pitx2c was abnormal in 39% of embryos, dand5 in 26%, and cardiac looping in 21%.
  - Kidney: pronephric development was dysfunctional on the injected side.
  - The model reproduces the laterality and cardiac phenotypes and shows some pronephric involvement. It does not model podocyte FSGS.
- **Cellular models:**
  - Immortalized human podocytes (NUP93 knockdown, which reduced NUP205) and HEK293 co-IP (PMID 26878725).
  - Heat-sensitive immortalized mouse podocytes with siRNA knockdown of Nup205 (PMID 37565816).
- **Not found:** zebrafish, *Drosophila* nephrocyte, iPSC or organoid models of NUP205.

---

## Key references

- Braun DA et al. Mutations in nuclear pore genes NUP93, NUP205 and XPO5 cause steroid-resistant nephrotic syndrome. *Nat Genet* 2016. PMID 26878725. https://pmc.ncbi.nlm.nih.gov/articles/PMC4811732/
- Warejko JK et al. Whole exome sequencing of patients with steroid-resistant nephrotic syndrome. *Clin J Am Soc Nephrol* 2018;13:53–62. PMID 29127259. DOI 10.2215/CJN.04120417
- Marquez J, Bhattacharya D, Lusk CP, Khokha MK. Nucleoporin NUP205 plays a critical role in cilia and congenital disease. *Dev Biol* 2021;469:46–53. PMID 33065118. https://pmc.ncbi.nlm.nih.gov/articles/PMC7722132/
- Najafi M et al. High detection rate for disease-causing variants in a cohort of 30 Iranian pediatric SRNS cases. *Front Pediatr* 2022;10:974840. PMID 36245711. https://pmc.ncbi.nlm.nih.gov/articles/PMC9555279/
- Ester L et al. The role of the FSGS disease gene product and nuclear pore protein NUP205 in regulating nuclear localization and activity of YAP and TAZ. *Hum Mol Genet* 2023;32:3153–3165. PMID 37565816. https://pmc.ncbi.nlm.nih.gov/articles/PMC10630254/
- Yao L et al. Nucleoporin-associated steroid-resistant nephrotic syndrome. *Pediatr Nephrol* 2025;40:629–649. PMID 39331077.
- Genomics England PanelApp, NUP205: https://panelapp.genomicsengland.co.uk/panels/106/gene/NUP205/
- NCBI MedGen C4225165: https://www.ncbi.nlm.nih.gov/medgen/C4225165
- MGI/IMPC Nup205: https://www.informatics.jax.org/allele/MGI:6209645 ; https://mousephenotype.org/data/genes/MGI:2141625

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 12 |
| On topic | 10 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:26878725`: "and, reciprocally, a NUP205 mutation abrogated NUP93 interaction"
  - closest text in source: "NUP93 knockdown reduced the presence of NUP205 in the NPC, and, reciprocally, a NUP205 alteration abrogated NUP93 interaction"
- `PMC:PMC4811732`: "and, reciprocally, a NUP205 mutation abrogated NUP93 interaction"
  - closest text in source: "NUP93 knockdown reduced the presence of NUP205 in the NPC, and, reciprocally, a NUP205 alteration abrogated NUP93 interaction"
- `PMID:26878725`: "The mutant NUP205 allele … p.Phe1995Ser, abrogated this interaction"
  - closest text in source: "The mutant NUP205 allele identified in family A1733 with SRNS, p.Phe1995Ser, abrogated this interaction (Fig"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 49 |
| Resolved | 45 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 43 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `CCID:009001` (1 mention), reported as "Limited"
- `MGI:2141625` (4 mentions)
- `MGI:6209645` (4 mentions)

45 of 49 terms resolved to a current term; the rest could not be looked up either way.