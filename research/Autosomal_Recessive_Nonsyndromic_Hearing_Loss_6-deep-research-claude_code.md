---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:04.857919'
end_time: '2026-12-23T22:36:32.640652'
duration_seconds: 447.78
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 6
  mondo_id: MONDO:0010965
  category: Mendelian
  causal_genes: TMIE
  omim_id: OMIM:600971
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
  web_search_requests: 10
  num_turns: 27
  total_cost_usd: 1.797197975
  session_id: 752ad0b1-cc1c-4aa8-9e3b-e209948ce847
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 79
  retrieval_calls: 78
  assistant_text_blocks: 10
citation_count: 0
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 5
  quotes_valid: 3
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:32343945
  - PMC:PMC6380590
  relevance_assessed: 16
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 28
  verified: 26
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 25
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0010965
    reported_labels:
    - autosomal recessive nonsyndromic hearing loss 6
    - label via EBI OLS4
    ontology_label: autosomal recessive nonsyndromic hearing loss 6
  not_configured: 1
  not_configured_terms:
  - MGI:2159400
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 6
- **MONDO ID:** MONDO:0010965 (if available)
- **Causal gene(s):** TMIE
- **OMIM:** OMIM:600971
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 6** covering all of the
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

I'll research this disease thoroughly. Let me start by loading the search tool and running initial queries.

Let me gather the primary sources in detail and additional topics.

The PMC fetch hit a bot-check. Let me check the proxy README for the recommended approach, and meanwhile fetch other key sources.

Let me retrieve the primary papers via Europe PMC (no bot-check) and other hosts.

Excellent detail from the Iranian paper. Let me get the spinner mouse paper, Naz abstract, Turkish founder data, Orphanet, and ontology IDs.

I have strong primary-source material. Let me look up the ontology terms I'll need, and make one more attempt at the Naz/Mitchem abstracts via PubMed.

Let me try NCBI E-utilities (plain XML, no captcha) for the two 2002 abstracts, and verify remaining ontology IDs.

Let me find the correct Mitchem PMID and gather remaining items.

Let me confirm two final sources: the Cunningham 2020 Neuron paper and the Pakistan prevalence figure.

I now have enough well-sourced material to write the report.

---

# Research Report: Autosomal Recessive Nonsyndromic Hearing Loss 6 (DFNB6)

**Interpretation note:** The identifiers in the template are mutually consistent and point to a single entity: the phenotype **OMIM #600971 (DEAFNESS, AUTOSOMAL RECESSIVE 6; DFNB6)**, `MONDO:0010965 (autosomal recessive nonsyndromic hearing loss 6)` (label verified via EBI OLS4), caused by biallelic variants in **TMIE** (Transmembrane Inner Ear; gene OMIM 607237). This report is built on primary literature retrieved in this session. The causal gene is named in the first paragraph of Section 1 below. Where a required detail could not be retrieved from a primary source, that is stated explicitly rather than filled from memory.

A recurring data-availability limitation applies throughout: DFNB6 is a rare, genetically-defined subtype of nonsyndromic deafness. Several template sections (formal prevalence/incidence registries, QoL instrument scores, drug therapy, metabolomics/proteomics, veterinary natural disease) have **no DFNB6-specific published data**; these are flagged in place.

---

## 1. Disease Information

DFNB6 is an autosomal recessive, **nonsyndromic sensorineural hearing loss** caused by homozygous or compound-heterozygous loss-of-function variants in **TMIE** (transmembrane inner ear protein), located on chromosome 3p21.31. The hearing loss is congenital/prelingual and severe-to-profound, occurring in the absence of other clinical features or gross inner-ear malformation. TMIE was identified as the DFNB6 gene by Naz et al. (2002), who found "five different homozygous recessive mutations in a novel gene, TMIE" in consanguineous families with severe-to-profound prelingual deafness (Naz et al. 2002, *Am J Hum Genet* 71(3):632–636, PMID 12145746, DOI 10.1086/342193).

**Key identifiers**
- Phenotype OMIM: **#600971** (DEAFNESS, AUTOSOMAL RECESSIVE 6; DFNB6)
- Gene OMIM: **607237** (TMIE)
- MONDO: **MONDO:0010965** (autosomal recessive nonsyndromic hearing loss 6) — label verified via EBI OLS4
- HGNC: **HGNC:30800** (TMIE); NCBI Gene **259236**; Ensembl **ENSG00000181585** (gene databases via GeneCards/NCBI)
- Broader parent concept: `MONDO:0019588 (hearing loss, autosomal recessive)` (OLS4-verified)
- ICD-10 / ICD-11 / MeSH / Orphanet: **No DFNB6-specific code retrieved.** DFNB6 maps to the general ICD category for hereditary/sensorineural hearing loss (e.g., ICD-10 H90.x), but a specific crosswalk was not retrieved in this session and is therefore not asserted.

**Synonyms / alternative names:** "Deafness, autosomal recessive 6"; "DFNB6"; "nonsyndromic sensorineural deafness type DFNB6"; "TMIE-related nonsyndromic hearing loss." The template records "not recorded"; these synonyms derive from OMIM #600971 and GeneCards.

**Data source type:** The knowledge base derives from **individual-patient data aggregated into small clinical/molecular case series** (consanguineous families studied by linkage + sequencing), not from EHR-scale or population registries. Representative primary series: Naz et al. 2002 (PMID 12145746); Sirmaci et al. 2009 (PMID 19438934); Rayat et al. 2022 (PMID 35710363); Park et al. 2020 (PMID 33269433).

---

## 2. Etiology

**Primary cause — genetic.** DFNB6 is a monogenic Mendelian disorder caused by biallelic (homozygous or compound-heterozygous) pathogenic variants in **TMIE**. No environmental, infectious, or acquired cause produces DFNB6; it is defined by genotype. Naz et al. (2002) established causation by finding segregating homozygous TMIE mutations in DFNB6-linked consanguineous families (PMID 12145746).

**Genetic risk factors**
- The only established risk determinant is **biallelic TMIE loss-of-function** (see Section 4 for the variant catalogue).
- **Consanguinity** is a major contextual risk factor: essentially all originally described families were consanguineous (Naz et al. 2002, PMID 12145746; Rayat et al. 2022, PMID 35710363 — three consanguineous Iranian families).
- **Founder effect:** the recurrent **p.Arg84Trp (R84W)** allele is a founder mutation with a conserved flanking haplotype, estimated to derive from a common ancestor ~1,250 years ago (95% CI 650–2,500 years) (Sirmaci et al. 2009, PMID 19438934).

**Environmental / lifestyle / protective factors:** **Not applicable.** No environmental, occupational, dietary, or lifestyle risk or protective factors have been reported for this monogenic disease, and no protective modifier alleles are documented. This reflects absence of evidence consistent with a fully penetrant Mendelian mechanism.

**Gene–environment interactions:** No DFNB6-specific gene–environment interaction data were retrieved. (In principle, as with other hereditary sensorineural losses, exogenous insults such as ototoxic drugs or noise could compound an existing deficit, but no TMIE-specific study supports this and it is not asserted.)

---

## 3. Phenotypes

DFNB6 is phenotypically narrow: it is defined by the auditory phenotype alone, with no reported extra-auditory manifestations in humans.

**Core phenotype — hearing loss**
- **Type:** Sensorineural (cochlear/neuroepithelial origin). Suggested term: `HP:0000407 (Sensorineural hearing impairment)`.
- **Severity:** Severe-to-profound. Rayat et al. (2022) describe affected individuals with "non-syndromic severe-to-profound HL" (PMID 35710363); the OMIM entry and Naz et al. (2002) likewise describe severe-to-profound loss (PMID 12145746). Suggested terms: `HP:0012715 (Profound hearing impairment)`, `HP:0011476 (Profound sensorineural hearing impairment)`.
- **Age of onset:** Congenital/prelingual. All affected individuals in Rayat et al. (2022) had prelingual onset (PMID 35710363). Suggested terms: `HP:0008527 (Congenital sensorineural hearing impairment)`, `HP:0000399 (Prelingual sensorineural hearing impairment)`.
- **Laterality:** Bilateral (implied by the clinical presentation and cochlear-implant management; the word "bilateral" is standard for this entity though not every source states it explicitly). Suggested term: `HP:0008619 (Bilateral sensorineural hearing impairment)`.
- **Progression:** Characterized as stable/non-progressive severe-to-profound congenital loss in the human literature; the deficit is present from birth. (Postnatal progressive hair-cell degeneration is documented in the mouse model — see Section 6/15 — but human longitudinal natural-history data were not retrieved.)
- **Frequency among affected individuals:** Hearing loss is obligate (100% — it is the defining feature). No other phenotype is reported at appreciable frequency.

**Vestibular involvement:** In **humans**, DFNB6 is nonsyndromic and no vestibular dysfunction is part of the defining phenotype (OMIM #600971; Naz et al. 2002, PMID 12145746). This contrasts with the **mouse** model, where vestibular dysfunction is prominent (Section 15). Formal human vestibular testing data were not retrieved; vestibular function in human TMIE patients is therefore not well characterized in the retrieved sources.

**Quality-of-life impact:** No DFNB6-specific EQ-5D/SF-36/PROMIS data were retrieved. Impact is that of congenital severe-to-profound prelingual deafness generally: without early intervention it impairs spoken-language acquisition. In the Iranian cohort, affected children received cochlear implants with post-implant outcomes reported on CAP-II (categories of auditory performance) and SIR (speech intelligibility rating) scales (e.g., CAP-II 6–7/9, SIR 3–5/5) (Rayat et al. 2022, PMID 35710363).

---

## 4. Genetic / Molecular Information

**Causal gene:** `HGNC:30800` **TMIE** — transmembrane inner ear protein; gene OMIM 607237; NCBI Gene 259236; Ensembl ENSG00000181585; locus **3p21.31**. Human protein length is reported as **156 amino acids** (Naz et al. 2002, PMID 12145746; isoform TMIE-202 per Human Protein Atlas); the orthologous mouse Tmie protein is **153 amino acids** (Mitchem et al. 2002, PMID 12140191). Exon count is reported as **4 exons** in the TMIE disease literature (Rayat et al. 2022, PMID 35710363) while NCBI Gene lists 5 exons — a minor annotation discrepancy noted here rather than resolved.

**Pathogenic variants (retrieved, representative — not exhaustive)**

| Variant (cDNA / protein) | Type | Zygosity | Population / family | Classification | Source |
|---|---|---|---|---|---|
| Five founding mutations: one insertion, one deletion, three missense | mixed | homozygous | Indian & Pakistani consanguineous families | pathogenic (as reported) | Naz et al. 2002, PMID 12145746 |
| **c.250C>T; p.(Arg84Trp)** ("R84W") | missense | homozygous | founder allele — India, Turkey (SE Anatolia), Iran | Likely pathogenic/Pathogenic (PM1,PM2,PM5,PP3,PP5; ClinVar VCV000003391) | Sirmaci et al. 2009 (PMID 19438934); Rayat et al. 2022 (PMID 35710363) |
| **c.122_125dup; p.Pro43AlafsTer73** (p.Pro43fs) | frameshift (4-bp dup, exon 2) | homozygous | Iran (originally reported in an Indian family) | Pathogenic (PVS1,PM2,PP5; ClinVar VCV000984396) | Rayat et al. 2022, PMID 35710363 |
| **~9.3-kb (≈10-kb) deletion spanning exon 1** (g.46694176–46703459del, GRCh38) | large structural deletion (first reported in TMIE) | homozygous | Iran | Pathogenic (PVS1,PM1,PM2) | Rayat et al. 2022, PMID 35710363 |
| **c.242G>A; p.(Arg81His)** | missense | homozygous | Pakistan (2 of 5 DFNB families) | reported as DFNB6-causing | Park et al. 2020, PMID 33269433 |

**Variant types / classes:** missense, frameshift (insertion/duplication), nonsense, splice/deletion, and large structural (CNV) deletion — i.e., a broad loss-of-function spectrum. The exon-1 deletion removes exon 1 plus intronic cis-regulatory elements and is proposed to prevent transcription initiation (Rayat et al. 2022, PMID 35710363).

**Allele frequency:** The TMIE pathogenic alleles are rare. The large exon-1 deletion was absent from DGV, gnomAD, ClinVar, UCSC and Iranome (Rayat et al. 2022, PMID 35710363). The R84W founder allele reaches appreciable carrier frequency only in specific populations (see Section 9). Precise gnomAD allele counts per variant were not individually retrieved.

**Somatic vs germline:** **Germline** (constitutional, inherited biallelic). Not a somatic/cancer gene; no COSMIC relevance.

**Functional consequence:** **Loss of function.** TMIE is an essential accessory/pore-shaping subunit of the hair-cell mechano-electrical transduction (MET) channel; loss of TMIE function abolishes mechanotransduction (Cunningham et al. 2020, *Neuron* 107(1):126–143, PMID 32343945; Pacentine & Nicolson 2019, *PLOS Genet*, PMCID PMC6380590). The recurrent deafness-associated C-terminal point mutations disrupt a **phospholipid (PIP2)-sensing** domain and TMC1/2 binding (Cunningham et al. 2020, PMID 32343945); p.Arg84Trp lies in the highly conserved intracellular C-terminus implicated in PIP2 and TMC1 binding (Rayat et al. 2022, PMID 35710363).

**Modifier genes / epigenetics / chromosomal abnormalities:** No disease-modifier genes, DFNB6-specific epigenetic changes, or aneuploidy/translocation associations were retrieved (beyond the single-gene exon-1 CNV deletion above). These appear not to be established for DFNB6.

---

## 5. Environmental Information

**Not applicable / none reported.** DFNB6 is a fully genetic Mendelian disorder. No environmental toxins, radiation, pollution, occupational exposures, lifestyle/behavioral factors, or infectious agents have been reported as causes or triggers of DFNB6 in the retrieved literature. (GJB2 testing is negative in TMIE families — i.e., DFNB6 is diagnosed after excluding the common DFNB1 cause — Rayat et al. 2022, PMID 35710363.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic loss-of-function variant in TMIE** (missense in the C-terminal PIP2/TMC-binding region, frameshift, nonsense, or exon-1 deletion) **leads to** absent or non-functional TMIE protein in cochlear hair cells (Naz et al. 2002, PMID 12145746; Rayat et al. 2022, PMID 35710363).
2. Loss of functional TMIE **results in** failure of the MET channel complex to assemble/localize/function at the tips of stereocilia — TMIE is required for TMC1/TMC2 to reach and be stabilized at the mechanotransduction site (Pacentine & Nicolson 2019, PMCID PMC6380590) and is itself required for channel function and normal gating (Cunningham et al. 2020, PMID 32343945). *Branch:* TMIE contributes both to (a) **trafficking/stabilization** of TMC1/2 to the stereocilia (demonstrated in zebrafish) and (b) **pore/gating properties and phospholipid regulation** of the assembled channel (demonstrated in mouse) — these are complementary, not mutually exclusive.
3. Non-functional MET channels **lead to** loss of mechano-electrical transduction current: deflection of the hair bundle no longer opens a cation-conducting channel, so there is no receptor potential (Cunningham et al. 2020, PMID 32343945 — "TMC1/2 cannot form mechanotransduction channels in cochlear hair cells without TMIE").
4. Loss of transduction, together with loss of TMIE's role in bundle/stereocilia integrity, **results in** structural hair-cell/stereocilia defects and progressive postnatal sensory hair-cell degeneration (demonstrated in the spinner mouse — "defects in stereocilia … a profound failure to develop normal auditory function," Mitchem et al. 2002, PMID 12140191). *Inferred* that an analogous cochlear hair-cell dysfunction/degeneration underlies the human deficit; direct human cochlear histopathology was not retrieved.
5. Absent cochlear transduction **leads to** failure to encode sound → **congenital severe-to-profound sensorineural hearing loss** (the clinical manifestation) (OMIM #600971; Naz et al. 2002, PMID 12145746).

**Upstream vs downstream:** the mutation and loss of TMIE protein are upstream; MET-channel dysfunction is the proximate (central) mechanism; hair-cell structural degeneration and the audiometric deficit are downstream.

**Molecular pathway / cellular process:** sensory mechanotransduction in inner-ear hair cells. Suggested GO terms: `GO:0050910 (detection of mechanical stimulus involved in sensory perception of sound)`, `GO:0007605 (sensory perception of sound)`, `GO:0060122 (inner ear receptor cell stereocilium organization)`, `GO:0007638 (mechanosensory behavior)`. The MET complex includes the tip-link cadherins PCDH15/CDH23, the pore-forming TMC1 (and TMC2), and accessory subunits LHFPL5, CIB2 and **TMIE** (Cunningham et al. 2020, PMID 32343945; Corey et al. review, PMID 30291150; Pan et al., TMC1 as pore, PMID 30138589).

**Protein dysfunction:** TMIE is a small (153–156 aa) single-/multi-pass transmembrane protein with a signal peptide and at least one transmembrane domain (Mitchem et al. 2002, PMID 12140191). Its C-terminal cytoplasmic domain senses phospholipids (binds PIP2) and binds TMC1/2; disease mutations in this region abolish binding and channel function (Cunningham et al. 2020, PMID 32343945). Subcellular localization: stereocilia tips / plasma membrane (`GO:0005886 (plasma membrane)`; `GO:0032421 (stereocilium bundle)`).

**Metabolic changes / immune involvement / fibrosis:** none reported or expected; this is a channel-assembly/mechanotransduction defect, not a metabolic, inflammatory, autoimmune, or fibrotic disease.

**Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/CRISPR screens):** No DFNB6 patient-level omics datasets were retrieved. Mechanistic evidence instead comes from targeted genetics and electrophysiology in **mouse** (Cunningham et al. 2020, PMID 32343945) and **zebrafish** (Pacentine & Nicolson 2019, PMCID PMC6380590), including GFP-tagged Tmc trafficking assays and single-channel recordings. Evidence source types: **human clinical/molecular** (Naz, Sirmaci, Rayat, Park); **model organism** (Mitchem mouse, Cunningham mouse, Pacentine zebrafish); **in vitro/electrophysiology** (Cunningham).

---

## 7. Anatomical Structures Affected

- **Organ level (primary):** the **inner ear / cochlea**, specifically the auditory sensory epithelium. Suggested terms: `UBERON:0001844 (cochlea)`, `UBERON:0002227 (spiral organ of cochlea)` (the organ of Corti), `UBERON:0001846 (internal ear)`.
- **Body system:** auditory/nervous (special sensory). No secondary organ involvement in humans (nonsyndromic).
- **Tissue/cell level:** cochlear **sensory hair cells** (neuroepithelium). Suggested terms: `CL:0000589 (cochlear inner hair cell)`, `CL:0000601 (cochlear outer hair cell)`, `CL:0000855 (sensory hair cell)`. Mouse data implicate both hair-cell types with stereocilia defects (Mitchem et al. 2002, PMID 12140191).
- **Subcellular level:** the **stereocilia / hair bundle** at the apical hair-cell surface and the plasma membrane there, where the MET channel resides. Suggested terms: `GO:0032421 (stereocilium bundle)`, `GO:0005886 (plasma membrane)`.
- **Localization / lateralization:** bilateral cochlear involvement.

---

## 8. Temporal Development

- **Onset:** congenital/prelingual; deficit present from birth (Rayat et al. 2022, PMID 35710363; OMIM #600971). Onset pattern is congenital rather than acute/insidious.
- **Progression (human):** generally stable severe-to-profound deficit; formal human natural-history/longitudinal data not retrieved.
- **Progression (mouse model):** **postnatal, progressive** hair-cell changes — "loss of Tmie function causes postnatal changes in cochlear sensory hair cells, including defects in stereocilia," indicating a developmental/early-postnatal critical window (Mitchem et al. 2002, PMID 12140191).
- **Duration:** chronic, lifelong.
- **Remission:** none spontaneously; hearing is restored functionally only by device intervention (cochlear implant/hearing aid), not biologically.
- **Critical period for intervention:** early childhood — early cochlear implantation drives language outcomes (Rayat et al. 2022 report implantation as early as 10 months, PMID 35710363).

---

## 9. Inheritance and Population

**Inheritance:** **Autosomal recessive** (`HP`/OMIM). Biallelic variants required; heterozygous carriers (e.g., consanguineous parents) have normal hearing (Rayat et al. 2022, PMID 35710363).

- **Penetrance:** apparently complete for biallelic loss-of-function (all biallelic individuals in the retrieved series were affected); formal penetrance estimates not retrieved.
- **Expressivity:** relatively consistent (congenital severe-to-profound); limited reported variability.
- **Genetic anticipation / germline mosaicism:** not applicable / not reported (not a repeat-expansion disorder).
- **Founder effect:** **p.Arg84Trp (R84W)** is a founder allele with a conserved haplotype, ~1,250 years old (95% CI 650–2,500) (Sirmaci et al. 2009, PMID 19438934).
- **Consanguinity:** strongly associated — described families are predominantly consanguineous (Naz et al. 2002, PMID 12145746; Rayat et al. 2022, PMID 35710363).
- **Carrier frequency:** R84W carrier frequency ~**10.3%** of hearing-loss families in **southeastern Anatolia (Turkey)** and ~**2.4%** nationally among Turkish autosomal recessive non-syndromic sensorineural hearing loss (ARNSSNHL) families (Sirmaci et al. 2009, PMID 19438934).

**Epidemiology / prevalence / incidence:** No formal population prevalence or incidence figure for DFNB6 was retrieved (Orphanet lists no prevalence for the general DFNB category). As context: autosomal recessive inheritance accounts for ~75–80% of nonsyndromic genetic hearing loss, of which ~half of severe-to-profound AR cases are DFNB1/GJB2; TMIE/DFNB6 is a rare minority. A frequently cited estimate that functional TMIE variants explain ~1.7% of Pakistani ARNSNHL families appears in review/secondary sources but the originating primary study was **not directly retrieved in this session**, so the figure is reported with that caveat.

**Population demographics / geography:** Reported in consanguineous populations of **India, Pakistan, Iran, and Turkey** (Naz et al. 2002, PMID 12145746; Rayat et al. 2022, PMID 35710363; Park et al. 2020, PMID 33269433; Sirmaci et al. 2009, PMID 19438934). The R84W variant clusters geographically in southeastern Anatolia and the broader Middle East/South Asia.
- **Sex ratio:** autosomal recessive — expected ~1:1 male:female; both sexes affected in the series (Rayat et al. 2022). No sex predilection reported.
- **Age distribution:** affected from birth; identified in childhood.

---

## 10. Diagnostics

- **Audiologic testing:** pure-tone audiometry, auditory brainstem response (ABR), otoacoustic emissions (OAE), and auditory steady-state response (ASSR) were used to characterize the severe-to-profound sensorineural loss (Rayat et al. 2022, PMID 35710363).
- **Imaging:** temporal-bone CT/imaging is typically **normal** — "no inner ear abnormality" (Rayat et al. 2022, PMID 35710363); useful to exclude malformations and for cochlear-implant planning.
- **Genetic testing (definitive):**
  - **First-line exclusion of GJB2/DFNB1** (negative in TMIE families) before/alongside broader testing (Rayat et al. 2022, PMID 35710363).
  - **Whole-exome sequencing (WES)** is the principal retrieved diagnostic route (Twist Human Core Exome, Illumina NovaSeq; ACMG interpretation; Sanger confirmation and co-segregation) (Rayat et al. 2022, PMID 35710363).
  - **Hereditary-hearing-loss NGS gene panels** including TMIE are standard in practice (TMIE is a recognized nonsyndromic-deafness panel gene).
  - **CNV detection:** large deletions (e.g., the exon-1 deletion) require CNV-aware analysis; Rayat et al. used a custom **multiplex-PCR breakpoint assay** (1,111-bp product in homozygous deletion vs 184-bp wild-type) to confirm and map the deletion (not MLPA/array) (PMID 35710363).
  - Single-gene TMIE testing / Sanger is appropriate for founder-variant populations (e.g., R84W screening in Turkish/Middle Eastern ARNSSNHL) (Sirmaci et al. 2009, PMID 19438934).
- **Variant interpretation:** per **ACMG/AMP** guidelines, using in-silico tools (MutationTaster, PolyPhen-2, SIFT, PROVEAN, CADD, HSF, NetGene2) and databases (gnomAD, 1000 Genomes, Iranome, ClinVar, HGMD, DVD) (Rayat et al. 2022, PMID 35710363).
- **Biomarkers / biopsy / omics diagnostics:** none applicable — diagnosis is audiologic + genetic. No blood/metabolic biomarker, no biopsy.
- **Differential diagnosis:** other nonsyndromic AR deafness loci (notably **DFNB1/GJB2**, the commonest), and syndromic sensorineural losses (e.g., Usher, Pendred) which must be excluded clinically/by genotype; DFNB6 is distinguished by being nonsyndromic with biallelic TMIE variants.
- **Screening:** newborn hearing screening (OAE/ABR) detects the phenotype at birth; targeted **carrier/cascade screening** for founder alleles (R84W) is advocated in high-frequency populations (Sirmaci et al. 2009, PMID 19438934).

---

## 11. Outcome / Prognosis

- **Survival/mortality:** DFNB6 is **not life-limiting**; normal life expectancy. No disease-specific mortality (nonsyndromic sensory disorder).
- **Morbidity/function:** the morbidity is the sensory/communication disability of congenital severe-to-profound deafness, affecting spoken-language development if untreated.
- **Recovery/outcome with treatment:** functional auditory outcomes after **cochlear implantation** are generally good; in the Iranian cohort, post-implant CAP-II scores were 6–7/9 and SIR 3–5/5, indicating useful auditory perception and speech intelligibility (Rayat et al. 2022, PMID 35710363).
- **Prognostic factors:** earlier implantation and early intervention are the principal determinants of language outcome (general pediatric-deafness principle; implantation as early as 10 months reported, Rayat et al. 2022).
- **QoL instruments / prognostic biomarkers:** no DFNB6-specific EQ-5D/SF-36/PROMIS data or molecular prognostic biomarkers retrieved.

---

## 12. Treatment

There is **no gene-specific or disease-modifying pharmacotherapy** for DFNB6 in the retrieved literature. Management is the standard approach to congenital severe-to-profound sensorineural hearing loss:

- **Cochlear implantation** — the mainstay for severe-to-profound loss; documented in TMIE/DFNB6 patients with favorable auditory/speech outcomes (Rayat et al. 2022, PMID 35710363). Suggested term: `NCIT:C157820 (Cochlear Implant)`.
- **Hearing aids / amplification** — for residual hearing before/instead of implantation. Suggested term: `NCIT:C183182 (Hearing Aid)`.
- **Supportive/rehabilitative:** auditory-verbal therapy, speech-language therapy, early educational intervention (standard of care; no DFNB6-specific protocol retrieved).
- **Pharmacotherapy / pharmacogenomics:** none applicable.
- **Experimental / advanced therapeutics:** No TMIE-specific gene-therapy or RNA-therapy clinical trials were retrieved (no NCT identifiers found for TMIE/DFNB6). Inner-ear **gene therapy** is an active research field for monogenic deafness generally, and TMIE's defined molecular role as an essential MET subunit makes it a mechanistic candidate, but no DFNB6 clinical program was confirmed in this session. Suggested term (for annotation of the modality, not an approved therapy): `NCIT:C15238 (Gene Therapy)`.
- **Treatment outcomes / adverse events:** cochlear-implant outcome measures as above (Rayat et al. 2022); device-related complications are those of cochlear implantation generally (not DFNB6-specific).

---

## 13. Prevention

- **Primary prevention:** not possible for a congenital monogenic disease; reduction of population incidence rests on **genetic counseling** and reproductive options in at-risk (consanguineous, carrier) families.
- **Genetic counseling / reproductive options:** autosomal recessive 25% recurrence risk per pregnancy for carrier couples; **carrier screening, cascade testing, and prenatal/preimplantation genetic testing** are applicable, especially for founder alleles such as R84W in high-frequency populations (Sirmaci et al. 2009, PMID 19438934 — recommends including R84W in ARNSSNHL mutation screening). Consanguinity counseling is relevant given the strong consanguinity association (Rayat et al. 2022, PMID 35710363).
- **Secondary prevention / early detection:** **universal newborn hearing screening** enables early identification; early amplification/implantation is "tertiary prevention" against the language-disability consequences.
- **Immunization / behavioral / public-health / environmental interventions / prophylaxis:** not applicable (no infectious or environmental component).

---

## 14. Other Species / Natural Disease

- **Taxa with orthologous disease/gene:** `NCBITaxon:10090 (Mus musculus)` and `NCBITaxon:7955 (Danio rerio)` carry functional Tmie orthologs central to the mechanistic literature; `NCBITaxon:9606 (Homo sapiens)` is the disease species.
- **Mouse ortholog:** *Tmie* at the **"spinner" (sr)** locus on mouse chromosome 9; spontaneous/engineered loss-of-function causes deafness with vestibular dysfunction (Mitchem et al. 2002, PMID 12140191). MGI marker MGI:2159400 (per search; label not independently re-verified here).
- **Zebrafish ortholog:** *tmie* required for Tmc1/Tmc2b localization and mechanotransduction in lateral-line/inner-ear hair cells (Pacentine & Nicolson 2019, PMCID PMC6380590).
- **Natural companion-animal/wildlife disease (OMIA/veterinary):** **No naturally occurring TMIE-associated deafness in companion animals or wildlife was retrieved.** The non-human disease evidence is from laboratory models, not natural animal disease.
- **Comparative biology / conservation:** the MET-complex role of TMIE is **evolutionarily conserved** across fish, mouse and human — "loss of it results in deafness in fish, mice and humans" (synthesized from Cunningham et al. 2020, PMID 32343945, and Pacentine & Nicolson 2019, PMCID PMC6380590).
- **Zoonosis / cross-species transmission:** not applicable (genetic disease).

---

## 15. Model Organisms

**Mouse (*Mus musculus*, `NCBITaxon:10090`) — the principal DFNB6 model.**
- **"spinner" (Tmie) mutant:** the recessive *spinner* (sr) mutation causes hearing loss and vestibular dysfunction arising from inner-ear neuroepithelial defects; the original sr allele carries a **~40-kb deletion** encompassing Tmie, and a second allele is a **nonsense mutation** truncating the C-terminus (Mitchem et al. 2002, PMID 12140191). A later spontaneous line, **Spinner-IBMM**, is an additional Tmie mutant (reported 2012; not independently re-verified here).
- **Model type:** spontaneous and targeted loss-of-function (allelic series); vestibular + auditory phenotype.
- **Phenotype recapitulation:** strong for the **auditory neuroepithelial/hair-cell mechanism** — postnatal cochlear hair-cell and **stereocilia defects** with "a profound failure to develop normal auditory function," and genetic mapping supporting human TMIE as the DFNB6 gene; the authors call spinner "a valuable model for insight into mechanisms of human deafness" (Mitchem et al. 2002, PMID 12140191).
- **Divergence/limitation:** the mouse shows prominent **vestibular dysfunction** (and classic circling/head-tossing behavior associated with the spinner name), whereas human DFNB6 is reported as nonsyndromic without a defining vestibular component — a phenotype-recapitulation gap to note.
- **Electrophysiology model:** mouse hair-cell recordings established TMIE's role in MET pore/gating and PIP2 regulation (Cunningham et al. 2020, PMID 32343945).

**Zebrafish (*Danio rerio*, `NCBITaxon:7955`).**
- *tmie* mutants: GFP-tagged Tmc1/Tmc2b fail to reach the hair bundle, and Tmie overexpression boosts their stereocilia targeting; Tmie acts through distinct regions to both **traffic and stabilize** the Tmc channels at the MET site (Pacentine & Nicolson 2019, PLOS Genetics, PMCID PMC6380590). Useful for in vivo trafficking/localization and FM1-43-based transduction assays.

**In vitro / heterologous systems:** mouse hair-cell cultures with mutant-TMIE expression in Tmc-null backgrounds were used to dissect pore/gating and binding (Cunningham et al. 2020, PMID 32343945).

**Model databases:** MGI (mouse Tmie/spinner), ZFIN (zebrafish tmie, record ZDB-PUB-190207-10 for Pacentine & Nicolson). OMIA: no natural-disease entry retrieved.

---

## Key References (retrieved this session)

- Naz S, Giguere CM, Kohrman DC, Mitchem KL, et al. *Mutations in a novel gene, TMIE, are associated with hearing loss linked to the DFNB6 locus.* Am J Hum Genet. 2002;71(3):632–636. **PMID 12145746**, DOI 10.1086/342193.
- Mitchem KL, Hibbard E, Beyer LA, et al. *Mutation of the novel gene Tmie results in sensory cell defects in the inner ear of spinner, a mouse model of human hearing loss DFNB6.* Hum Mol Genet. 2002;11(16):1887–1898. **PMID 12140191**, DOI 10.1093/hmg/11.16.1887.
- Sirmaci A, et al. *A founder TMIE mutation is a frequent cause of hearing loss in southeastern Anatolia.* Clin Genet. 2009. **PMID 19438934**.
- Cunningham CL, Qiu X, Wu Z, et al. *TMIE Defines Pore and Gating Properties of the Mechanotransduction Channel of Mammalian Cochlear Hair Cells.* Neuron. 2020;107(1):126–143.e8. **PMID 32343945**, DOI 10.1016/j.neuron.2020.03.033.
- Pacentine IV, Nicolson T. *Subunits of the mechano-electrical transduction channel, Tmc1/2b, require Tmie to localize in zebrafish sensory hair cells.* PLOS Genetics. 2019. **PMCID PMC6380590**, DOI 10.1371/journal.pgen.1007635.
- Rayat S, Farhadi M, Emamdjomeh H, Morovvati S, Falah M. *Analysis of TMIE gene mutations including the first large deletion of exon 1 with autosomal recessive non-syndromic deafness.* BMC Med Genomics. 2022;15:133. **PMID 35710363**, PMCID PMC9204965, DOI 10.1186/s12920-022-01287-9.
- Park HR, Kanwal S, Lim SO, et al. *Homozygous mutations in Pakistani consanguineous families with prelingual nonsyndromic hearing loss.* Mol Biol Rep. 2020;47(12):9979–9985. **PMID 33269433**, DOI 10.1007/s11033-020-06037-7.
- Pan B, et al. *TMC1 Forms the Pore of Mechanosensory Transduction Channels in Vertebrate Inner Ear Hair Cells.* 2018. **PMID 30138589**. (MET-channel pore context.)
- Corey DP, et al. *Function and Dysfunction of TMC Channels in Inner Ear Hair Cells.* 2018. **PMID 30291150**. (Review; MET-complex context.)
- OMIM #600971 (DFNB6) and gene OMIM 607237 (TMIE); MONDO:0010965 (label via EBI OLS4).

**Reliability notes:** Human DFNB6 data rest on small consanguineous case series, not population registries; several template fields (formal prevalence/incidence, QoL scores, pharmacotherapy, patient omics, veterinary natural disease) have no DFNB6-specific data and are flagged as such. The ~1.7% Pakistani-family figure and the MGI/Spinner-IBMM marker details appeared in secondary/search sources and were not confirmed against a directly retrieved primary abstract. The gnomAD per-variant allele frequencies and a formal ICD/Orphanet crosswalk were not retrieved. Ontology CURIEs were verified via the EBI OLS4 API in this session, except HGNC:30800/NCBI/Ensembl gene IDs, which come from gene databases (GeneCards/NCBI) via web search.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32343945`: "loss of it results in deafness in fish, mice and humans"
  - closest text in source: "Mice with loss-of-function alleles in Tmie, Tmc1 and Tmc2 have been described previously (Tmie−/− also referred to as TmieLacZ, ( Zhao et al., 2014 ); Tmc1dn also known as Tmc1 deafness mutant ( Kurima et al., 2002 ), Tmc2−/− ( Kim et al., 2013 ))"
- `PMC:PMC6380590`: "loss of it results in deafness in fish, mice and humans"
  - closest text in source: "Loss of TMIE results in deafness in fish, mice and humans [ 21– 26 ]"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 28 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 26 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0010965` (3 mentions) - the report calls it "autosomal recessive nonsyndromic hearing loss 6", "label via EBI OLS4"; MONDO calls it **autosomal recessive nonsyndromic hearing loss 6**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0010965` - called "autosomal recessive nonsyndromic hearing loss 6", "label via EBI OLS4"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MGI:2159400` (1 mention)