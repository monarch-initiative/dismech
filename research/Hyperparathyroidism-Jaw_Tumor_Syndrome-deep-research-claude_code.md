---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-03T18:01:01.283994'
end_time: '2026-12-03T18:03:46.243654'
duration_seconds: 164.96
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Hyperparathyroidism-Jaw Tumor Syndrome
  mondo_id: MONDO:0007768
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:145001
  synonyms: hyperparathyroidism type 2; parathyroid adenoma with cystic changes; HPT-JT;
    hyperparathyroidism-2; hyperparathyroidism-jaw tumour syndrome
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
  web_search_requests: 15
  num_turns: 20
  total_cost_usd: 0.9303522999999998
  session_id: 935de065-7aa4-4905-ae20-ac8ed99b8f8b
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Write
  tool_calls: 19
  retrieval_calls: 15
  assistant_text_blocks: 2
citation_count: 28
reference_validation:
  total_references: 22
  verified: 21
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.045
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:12434154
  quotes_not_checkable: 1
  relevance_assessed: 21
  on_topic: 12
  unresolved_references:
  - PMC:PMC9532749
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 5
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  - ORPHA
  - MGI
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Hyperparathyroidism-Jaw Tumor Syndrome
- **MONDO ID:** MONDO:0007768 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:145001
- **Synonyms:** hyperparathyroidism type 2; parathyroid adenoma with cystic changes; HPT-JT; hyperparathyroidism-2; hyperparathyroidism-jaw tumour syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Hyperparathyroidism-Jaw Tumor Syndrome** covering all of the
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

Still researching: I'm gathering sources on CDC73 and HPT-JT (penetrance, mechanism, mouse models, clinical features) before writing the report.

**Interpretation and scope:** This report covers hyperparathyroidism‑jaw tumor syndrome (HPT‑JT; OMIM:145001; MONDO:0007768). The template lists the causal gene as "not recorded." The literature I retrieved identifies the gene as **CDC73** (formerly *HRPT2*), which encodes **parafibromin**. Carpten et al. 2002 (PMID:12434154) found germline inactivating variants in this gene in HPT‑JT families.

**Method limits:** Only web search worked in this session. Direct PubMed/E‑utilities queries and file writes were blocked. So:
- I give a PMID only where a search result showed it. Otherwise I give the DOI, PMC ID or journal citation.
- Ontology terms (HPO, GO, CL, UBERON, NCIT, CHEBI) are **labels only**. I could not look up their numeric IDs, so they need mapping before you load them into the knowledge base.
- Quotes are taken from search-result excerpts of abstracts or reviews. I did not check them against full texts.
- Some sections (epigenomics, omics, QoL, other species) had little or no retrievable evidence, and I say so where that applies.

---

## 1. Disease Information

**Overview.** HPT‑JT is an autosomal dominant tumor‑predisposition syndrome. Its main features are:
- primary hyperparathyroidism (PHPT), with a high risk of parathyroid carcinoma;
- ossifying fibromas of the maxilla or mandible;
- kidney lesions (cysts, hamartomas, rarely Wilms tumor);
- uterine tumors.

Key sources:
- GeneReviews, "CDC73‑Related Disorders," NBK3789; PMID:20301744 ([NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK3789/)).
- Torresan & Iacobone 2019, *Int J Endocrinol*, doi:10.1155/2019/1761030, PMC6935818 ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6935818)). It describes PHPT as "the most common, and sometimes the only feature of HPT‑JT."

**History.** Jackson et al. first defined the syndrome as a distinct entity in 1990: "Hereditary hyperparathyroidism and multiple ossifying jaw fibromas: a clinically and genetically distinct syndrome," *Surgery* 1990;108(6):1006‑13 ([ox.ac.uk record](https://rdm.ox.ac.uk/publications/94461)).

**Identifiers**

| System | ID | Note |
|---|---|---|
| OMIM | 145001 | given |
| MONDO | 0007768 | given |
| Orphanet | ORPHA:99880 | from secondary sources linking it to OMIM 145001 ([MedGen 310065](https://https.ncbi.nlm.nih.gov/medgen/310065)); confirm on orpha.net |
| ICD‑10 | E21.0 (primary hyperparathyroidism) | one secondary source only ([Rare Hematology News](https://rarehematologynews.com/?p=4199)); there is no syndrome‑specific code |
| GARD | 10829 | [GARD](https://rarediseases.info.nih.gov/diseases/10829/hyperparathyroidism-2-with-jaw-tumors) |
| MedGen | 310065 | |

ICD‑11 and MeSH identifiers were not retrieved.

**Synonyms:** HPT‑JT; hyperparathyroidism 2 (HRPT2); hyperparathyroidism 2 with jaw tumors; hyperparathyroidism‑jaw tumour syndrome; CDC73‑related disorder (umbrella term that also covers familial isolated hyperparathyroidism and sporadic parathyroid carcinoma with germline CDC73 variants) (GeneReviews).

**Data source type:** The evidence is aggregated, disease‑level: case series, family cohorts and reviews. No EHR data was found.

## 2. Etiology

- **Cause.** Heterozygous germline loss‑of‑function variants in CDC73 (1q31.2), followed by somatic "second hits" in tumor tissue.
  - Carpten 2002: "thirteen different heterozygous, germline, inactivating mutations … in fourteen families with HPT‑JT" (PMID:12434154; [doi:10.1038/ng1048](https://www.doi.org/10.1038/NG1048)).
- **Genetic risk modifiers (genotype–phenotype).** Li et al. 2020, *Endocr Relat Cancer* 27:483‑494, PMID:32590342 ([PMC8802173](https://pmc.ncbi.nlm.nih.gov/articles/PMC8802173)), studied 419 subjects (NIH cohort plus literature):
  - "high‑impact mutations were associated with a 6.6‑fold higher risk of parathyroid carcinoma compared to low‑impact mutations, despite a similar risk of developing primary hyperparathyroidism."
  - Only variants affecting the parafibromin **C‑terminal domain** raised carcinoma risk.
- **Environmental risk factors:** none documented. Age is the main non‑genetic determinant, because penetrance rises with age (Section 9).
- **Protective factors / gene–environment interactions:** none reported. No modifier genes have been established.

## 3. Phenotypes

Frequencies come from GeneReviews (NBK3789), Torresan & Iacobone 2019 (PMC6935818), and the 2024 *Int J Mol Sci* review ([PMC10889221](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10889221/)). The sources disagree on several figures, as noted below.

| Phenotype | Type | Frequency | Onset / course | Suggested HPO label |
|---|---|---|---|---|
| Primary hyperparathyroidism (often a single adenoma, sometimes cystic; can be multiglandular or recur) | sign / lab | ~95% of affected people; penetrance in carriers is age‑dependent (Section 9) | Adolescence to adulthood (often late teens to 30s); progressive | Primary hyperparathyroidism; Parathyroid adenoma |
| Hypercalcemia; raised PTH | lab | follows PHPT | — | Hypercalcemia; Elevated circulating parathyroid hormone level |
| Parathyroid carcinoma | sign | ~15% (GeneReviews range 10–15%); ~20–23% (Torresan 2019) | Adult | Parathyroid carcinoma |
| Ossifying (cemento‑ossifying) fibroma of maxilla/mandible | physical | 30–40% (GeneReviews); 5.4–50% across studies, 15.4% in the largest study (2024 review) | Can appear years before PHPT; enlarges slowly; can recur | Ossifying fibroma of the jaw (closest term may be "Jaw tumor") |
| Kidney lesions: cysts, hamartomas, mixed epithelial‑stromal tumor, rarely Wilms tumor (≥3 families) | sign | up to ~20% (GeneReviews); cysts in up to 75% and tumors in 19% (2024 review, which also says the cyst link is unproven) | Variable | Renal cyst; Wilms tumor; Renal hamartoma |
| Uterine tumors: adenomyosis, leiomyoma, adenofibroma, adenosarcoma; menorrhagia | sign | Found in women from 13 of 33 kindreds (Bradley et al., *J Intern Med* 2005;257:18‑26); Torresan calls them the second most common feature | Adult women | Uterine leiomyoma; Adenomyosis; Menorrhagia |
| Effects of hypercalcemia: nephrolithiasis, fatigue, bone loss, hypercalcemic crisis in carcinoma | symptom | variable | — | Nephrolithiasis; Osteoporosis; Fatigue |

**Quality of life:** No HPT‑JT‑specific QoL data (EQ‑5D, SF‑36) was found. Bradley 2005 suggested that uterine tumors "may contribute to reduced reproductive fitness in affected women" ([ox.ac.uk](https://rdm.ox.ac.uk/publications/16045)).

## 4. Genetic/Molecular Information

- **Gene and protein.**
  - Gene: CDC73 (cell division cycle 73; former symbol HRPT2). OMIM gene entry 607393, standard but not re‑retrieved here.
  - Protein: parafibromin, 531 amino acids (Carpten 2002).
  - Parafibromin is a core subunit of the human **PAF1 complex**, with PAF1, LEO1 and CTR9. The 2005 interaction study is indexed as PMID:15923622 (author attribution not confirmed in my search) ([Affinage CDC73](https://affinage.wi.mit.edu/gene/CDC73); [Frontiers 2022 review, PMC9532749](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9532749/)).
  - HGNC ID was not retrieved.
- **Variant classes.**
  - Mostly truncating: frameshift, nonsense, splice‑site.
  - Missense variants also occur, e.g. p.Leu64Pro, studied functionally by Woodard et al., *Oncogene* 2005;24:1272‑6.
  - Whole‑ or partial‑gene deletions are also reported.
  - Somatic exon‑1 mutations were found in 3 of 48 cystic parathyroid adenomas (Carpten 2002).
- **Germline vs somatic.**
  - Germline variants cause HPT‑JT.
  - Germline and somatic variants are common in apparently sporadic parathyroid carcinoma: 10 of 15 cases (Shattuck et al., *NEJM* 2003;349:1722‑9). So germline mutations are found in some patients with "sporadic" carcinoma.
- **Functional effect:** loss of function, consistent with a classic two‑hit tumor suppressor.
- **Classification and frequency:** I did not retrieve ClinVar/ClinGen variant counts or gnomAD frequencies. Pathogenic variants are expected to be very rare.
- **Modifier genes, epigenetics, chromosomal abnormalities:** none disease‑specific were found, apart from the CDC73 deletions noted above.

## 5. Environmental Information

No environmental, lifestyle or infectious factors were found. This category does not apply to a monogenic Mendelian disorder.

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous germline LoF variant in CDC73 is present in all cells, which **leads to** half‑normal parafibromin (demonstrated: Carpten 2002, PMID:12434154).
2. A somatic second hit in parathyroid (and probably jaw, kidney and uterine) cells **results in** complete loss of nuclear parafibromin.
   - Shown by loss of parafibromin on immunohistochemistry (IHC) in tumors.
   - A second hit in the non‑parathyroid tissues is inferred.
3. Loss of parafibromin disrupts PAF1‑complex transcriptional regulation tied to RNA polymerase II. Three branches follow:
   - **3a. Cyclin D1 de‑repression.** Wild‑type parafibromin recruits SUV39H1, which **leads to** H3K9 methylation and repression of *CCND1*. Its loss **results in** higher cyclin D1 and faster proliferation.
     - Woodard 2005: wild‑type, "but not its Leu64Pro missense mutant … inhibited cell proliferation, and blocked expression of cyclin D1."
     - Yang et al., *Nucleic Acids Res* 2009 ([PMC2811029](https://pmc.ncbi.nlm.nih.gov/articles/PMC2811029)).
     - Evidence: in vitro.
   - **3b. Wnt/β‑catenin.** Parafibromin can bind β‑catenin and act as a nuclear Wnt effector. Whether this is pro‑ or anti‑tumor depends on its phosphorylation state (dephosphorylation by SHP2), so the net effect of losing it in parathyroid is **uncertain** (in vitro; PMC9532749).
   - **3c. Growth and survival genes.** Parafibromin directly regulates *H19, Igf1, Igf2, Igfbp4, Hmga1, Hmga2, Hmgcs2*. Its loss **leads to** apoptosis or growth arrest in non‑tumor tissue (mouse; Wang et al., *Mol Cell Biol* 2008;28:2930‑40, PMID:18212049, [PMC2293088](https://pmc.ncbi.nlm.nih.gov/articles/PMC2293088)).
4. Uncontrolled growth of parathyroid chief cells **results in** adenoma, sometimes atypical or cystic, or carcinoma. The carcinoma risk is highest with C‑terminal‑domain‑disrupting variants (PMID:32590342).
5. Autonomous PTH secretion **leads to** PHPT and hypercalcemia. That in turn **results in** bone resorption and nephrolithiasis. In carcinoma it can cause severe hypercalcemia and metastases.
6. A parallel branch, by analogous loss in other tissues (inferred), **results in** ossifying fibromas of the jaw, kidney lesions and uterine tumors.

**Ontology suggestions (labels only)**
- GO biological process: "regulation of transcription by RNA polymerase II"; "histone H3‑K9 methylation"; "negative regulation of cell population proliferation"; "Wnt signaling pathway"; "negative regulation of G1/S transition of mitotic cell cycle."
- GO cellular component: "Cdc73/Paf1 complex"; "nucleus."
- CL: "parathyroid chief cell"; "osteoblast" / "fibroblast" (jaw fibroma stroma); "kidney epithelial cell"; "endometrial stromal cell"; "smooth muscle cell" (uterine).

**Omics:** No disease‑specific transcriptomic, proteomic, metabolomic, single‑cell or CRISPR data was retrieved. A 2026 somatic‑genomics study of 71 parathyroid carcinomas found that patients with CDC73 variants were "more likely to suffer from life‑threatening recurrent/metastatic parathyroid carcinoma (P = 0.024)." I saw this only as a search snippet and do not have its citation.

## 7. Anatomical Structures Affected

| Level | Structures |
|---|---|
| Primary organs (UBERON labels) | parathyroid gland; maxilla; mandible; kidney; uterus (endometrium, myometrium) |
| Secondary organs | bone (skeletal demineralization), kidney (nephrolithiasis), with carcinoma metastases to lung and bone |
| Body systems | endocrine, skeletal, urinary, female reproductive |
| Subcellular | nucleus / PAF1 complex. Parafibromin IHC is read as nuclear staining. |
| Lateralization | Jaw tumors may be single or multiple. Kidney lesions are often bilateral or multiple (GeneReviews). PHPT is often single‑gland but can be asynchronous and multiglandular. |

## 8. Temporal Development

- **Onset:** PHPT typically starts in adolescence or adulthood. Jaw tumors can come before PHPT. Penetrance is age‑dependent (Section 9).
- **Course:** chronic and lifelong, with tumors that are metachronous and recur.
  - Recurrent PHPT can follow removal of a single adenoma.
  - Carcinoma can relapse.
- **Remission:** happens only with treatment (parathyroidectomy).
- **Critical window:** surveillance from childhood, starting by age 10 per GeneReviews or age 5–10 per Torresan 2019, so that adenomas are removed before they become malignant.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant (GeneReviews).
- **Penetrance:** incomplete and age‑dependent.
  - van der Tuin et al., *JCEM* 2017;102:4534‑40, doi:10.1210/jc.2017-01249 ([Leiden](https://scholarlypublications.universiteitleiden.nl/handle/1887/115961)): "estimated penetrance of CDC73‑related disorders was 65% at age 50 years (95% CI, 48% to 82%) in 43 nonindex mutation carriers."
  - Penetrance of PHPT in the Dutch cohort was 8%, 53% and 75% at ages 25, 50 and 70 (GeneReviews).
  - An Italian study of five families found 68% penetrance after age 30.
  - Three large kindreds showed 87.5% after age 20 (PMID:19529956).
- **Expressivity:** highly variable, both within and between families (Torresan 2019).
- **Anticipation and consanguinity:** not reported or not relevant.
- **Germline mosaicism and de novo variants:** de novo cases are suggested by sporadic carcinoma patients who carry germline variants (Shattuck 2003). No mosaicism data was retrieved.
- **Founder effects:** none established in the sources retrieved.
- **Prevalence:** unknown.
  - MedlinePlus: "approximately 200 cases have been reported" ([MedlinePlus](https://medlineplus.gov/genetics/condition/hyperparathyroidism-jaw-tumor-syndrome)).
  - One 2021 case report estimated 1/1,000, but this figure is unreliable ([PMC8159647](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8159647/)).
- **Sex ratio:** PHPT occurs in both sexes. Uterine tumors are by definition female.
- **Geography:** no geographic or ethnic concentration documented.

## 10. Diagnostics

- **Laboratory:** serum calcium (total and ionized), intact PTH, 25‑OH vitamin D. Very high calcium or PTH raises suspicion of carcinoma (GeneReviews).
- **Imaging:**
  - Neck ultrasound and sestamibi scan to localize parathyroid lesions.
  - Panoramic jaw X‑ray (orthopantomogram, OPG) or CT for jaw lesions.
  - Kidney ultrasound or MRI.
  - Pelvic ultrasound for uterine lesions.
  - Pictorial review: *Insights Imaging* 2016, [PMC5110477](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5110477/).
- **Pathology:**
  - Parathyroid tumors may be cystic or atypical.
  - Jaw tumors are cemento‑ossifying fibromas. They are distinct from the brown tumors of hyperparathyroidism (case example: PMID:17052894).
  - **Loss of nuclear parafibromin on IHC** is a trigger for germline testing (GeneReviews). Caveat: "subsets of carcinomas display positive parafibromin immunoreactivity, and fractions of adenomas demonstrate absent expression" ([PMC3005812](https://pmc.ncbi.nlm.nih.gov/articles/PMC3005812)).
- **Genetic testing:**
  - Diagnosis is confirmed by a heterozygous germline P/LP CDC73 variant (GeneReviews).
  - Sequence analysis should be paired with deletion/duplication analysis, because whole‑exon or whole‑gene deletions occur.
  - Usually done as part of a hereditary hyperparathyroidism panel: MEN1, CDC73, RET, CASR, CDKN1B, GCM2 and others.
  - Exome or genome sequencing is useful when panels are negative.
  - Karyotype, FISH, mitochondrial DNA and repeat‑expansion testing are not relevant.
- **Who to test** (van der Tuin 2017): suspected HPT‑JT, familial isolated hyperparathyroidism, atypical or malignant parathyroid histology, and young patients with PHPT.
- **Differential diagnosis:**
  - MEN1: pituitary and pancreatic tumors, multigland hyperplasia.
  - MEN2A: medullary thyroid carcinoma, pheochromocytoma.
  - Familial hypocalciuric hypercalcemia (CASR): low urine calcium excretion.
  - Familial isolated hyperparathyroidism.
  - Brown tumors of hyperparathyroidism, which disappear after parathyroidectomy, unlike ossifying fibromas.
  - Other fibro‑osseous jaw lesions.
- **Screening:** cascade testing of relatives. No newborn or population screening exists.

## 11. Outcome / Prognosis

- **Main determinant:** survival depends mainly on whether parathyroid carcinoma develops.
- **Survival data:** no HPT‑JT‑specific 5‑ or 10‑year survival data was retrieved. Uncontrolled hypercalcemia from metastatic carcinoma is the main cause of disease‑specific death.
- **Morbidity:** recurrent PHPT and repeat neck surgery; jaw deformity and recurrence; menorrhagia leading to hysterectomy; kidney lesions.
- **Prognostic factors:**
  - Truncating or C‑terminal‑domain‑disrupting CDC73 variants (PMID:32590342).
  - Somatic CDC73 mutation in carcinoma (2026 snippet above, citation not retrieved).
  - Loss of parafibromin in atypical tumors may signal malignant behavior ([PMC6296846](https://pmc.ncbi.nlm.nih.gov/articles/PMC6296846)).

## 12. Treatment

- **Surgery** (NCIT label: "Parathyroidectomy"). Parathyroidectomy is the preferred treatment for PHPT (GeneReviews).
  - When carcinoma is suspected, en bloc resection with the ipsilateral thyroid lobe is used.
  - Whether to do focused, bilateral or prophylactic total parathyroidectomy is debated (Torresan 2019).
- **Jaw tumors:** surgical excision or enucleation, sometimes with jaw reconstruction.
- **Uterine tumors:** myomectomy or hysterectomy.
- **Kidney tumors:** nephron‑sparing surgery or nephrectomy (Wilms tumor follows pediatric oncology protocols).
- **Medical management of hypercalcemia** (inoperable or metastatic carcinoma):
  - calcimimetics (cinacalcet; NCIT/CHEBI label "cinacalcet");
  - bisphosphonates (zoledronic acid) and denosumab;
  - IV fluids.
  - These come from general parathyroid‑carcinoma practice and were not retrieved as HPT‑JT‑specific evidence.
- **Gene, cell, RNA or targeted therapies:** none. No HPT‑JT‑specific clinical trials (NCT numbers) were identified.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** not possible. Options are reproductive: prenatal testing or preimplantation genetic testing (PGT) when the familial variant is known.
- **Secondary prevention (surveillance)**, per GeneReviews:
  - annual serum calcium, intact PTH and 25‑OH vitamin D from age 10 at the latest;
  - periodic neck ultrasound when calcium or PTH is abnormal;
  - panoramic jaw imaging about every 5 years;
  - kidney imaging about every 5 years;
  - regular gynecologic care, with pelvic ultrasound if symptoms arise.

  The jaw, kidney and gynecologic intervals are standard GeneReviews recommendations. My search excerpts confirmed only the calcium, PTH, vitamin D and neck ultrasound parts, so check the other intervals against the current GeneReviews text.
- **Applies to all carriers:** "Patients with apparently sporadic parathyroid carcinoma or FIHP identified as carrying pathogenic CDC73 variants should be followed up as per recommendations for individuals with HPT‑JT" ([NHS Genomics Education](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/parathyroid-carcinoma/)).
- **Tertiary prevention:** early removal of abnormal parathyroid glands to prevent carcinoma; lifelong follow‑up after surgery.
- **Counseling:** each child of a carrier has a 50% risk of inheriting the variant. Predictive testing of at‑risk relatives is recommended.

## 14. Other Species / Natural Disease

- No naturally occurring HPT‑JT‑like disease was found in other species (OMIA was not searchable here).
- CDC73 / parafibromin is highly conserved: yeast Cdc73, *Drosophila* Hyrax, mouse Cdc73.
- *Drosophila* Hyrax binds Armadillo/β‑catenin as a nuclear Wnt effector (PMC9532749).
- No orthologue NCBI Gene IDs were retrieved.
- No zoonotic or transmission relevance.

## 15. Model Organisms

**Mouse (Cdc73 / Hrpt2) models**

| Model | Phenotype | Source |
|---|---|---|
| Hrpt2⁻/⁻ (germline) | Embryonic lethal by E6.5 | Wang 2008, PMID:18212049 |
| Deletion after E8.5 | Apoptosis, growth retardation | Wang 2008 |
| Deletion in adults | Severe cachexia, death within 20 days | Wang 2008 |
| Cdc73⁺/⁻; Cdc73⁺/L / PTH‑Cre; Cdc73L/L / PTH‑Cre | Atypical parathyroid adenomas from 9 months with "nuclear pleomorphism, fibrous septation and increased galectin‑3 expression"; raised serum calcium; Cdc73⁺/⁻ also had raised PTH | Walls et al., *Oncogene* 2017, PMID:28288139 ([PMC5472200](https://pmc.ncbi.nlm.nih.gov/articles/PMC5472200)) |
| Female Cdc73⁺/⁻ | Uterine neoplasms by 18 months: squamous metaplasia, adenofibroma, adenomyoma | Walls 2017 |
| Parathyroid‑specific Cdc73 deletion (2024) | Background‑dependent: homozygous knockouts on a mixed B6/129/CD1 background had *lower* calcium and PTH and smaller glands; no phenotype on other backgrounds | [Endocrine Society, J Endocr Soc 2024 abstract](https://www.endocrine.org/journals/journal-of-the-endocrine-society/phenotype-of-cdc73-deletion-in-mice) |

- **Recapitulation:** the mice reproduce the parathyroid and uterine features.
- **Limitations:**
  - "Cdc73⁺/⁻ mice did not develop bone or renal tumours," so jaw and kidney lesions are not modeled.
  - No carcinoma or metastasis was reported.
  - Results vary with genetic background.
- **Resources:** MGI allele records MGI:3794030 and MGI:3794032 ([MGI](https://www.informatics.jax.org/allele/MGI:3794030)).
- **Cell models:** HEK293 and parathyroid cell lines used in overexpression studies (Woodard 2005; Yang 2009).

---

### Sources

**Reviews and guidelines**
- [GeneReviews NBK3789](https://www.ncbi.nlm.nih.gov/books/NBK3789/) — PMID:20301744
- [Torresan & Iacobone 2019, PMC6935818](https://pmc.ncbi.nlm.nih.gov/articles/PMC6935818)
- [Insights into HPT‑JT, 2024, PMC10889221](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10889221/)
- [Roles of parafibromin in cancer, PMC9532749](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9532749/)
- [JCEM review 2025](https://academic.oup.com/jcem/article/110/4/931/7944769)
- [NHS Genomics Education: parathyroid carcinoma](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/parathyroid-carcinoma/)
- [MedlinePlus](https://medlineplus.gov/genetics/condition/hyperparathyroidism-jaw-tumor-syndrome)
- [GARD 10829](https://rarediseases.info.nih.gov/diseases/10829/hyperparathyroidism-2-with-jaw-tumors)

**Gene discovery and genotype–phenotype**
- [Carpten 2002, doi:10.1038/ng1048](https://www.doi.org/10.1038/NG1048) — PMID:12434154
- [Li 2020, PMC8802173](https://pmc.ncbi.nlm.nih.gov/articles/PMC8802173) — PMID:32590342
- [van der Tuin 2017](https://scholarlypublications.universiteitleiden.nl/handle/1887/115961)
- [Three large kindreds](https://pubmed.ncbi.nlm.nih.gov/19529956/) — PMID:19529956

**Mechanism**
- [Woodard 2005](https://www.nature.com/articles/1208274.pdf)
- [Yang 2009, PMC2811029](https://pmc.ncbi.nlm.nih.gov/articles/PMC2811029)
- [Affinage CDC73](https://affinage.wi.mit.edu/gene/CDC73)

**Models**
- [Wang 2008, PMC2293088](https://pmc.ncbi.nlm.nih.gov/articles/PMC2293088) — PMID:18212049
- [Walls 2017, PMC5472200](https://pmc.ncbi.nlm.nih.gov/articles/PMC5472200)
- [J Endocr Soc 2024 abstract](https://www.endocrine.org/journals/journal-of-the-endocrine-society/phenotype-of-cdc73-deletion-in-mice)
- [MGI allele MGI:3794030](https://www.informatics.jax.org/allele/MGI:3794030)

**Clinical features and pathology**
- [Bradley 2005](https://rdm.ox.ac.uk/publications/16045)
- [Jackson 1990](https://rdm.ox.ac.uk/publications/94461)
- [Maxillary ossifying fibroma case](https://pubmed.ncbi.nlm.nih.gov/17052894/) — PMID:17052894
- [Parafibromin IHC caveats, PMC3005812](https://pmc.ncbi.nlm.nih.gov/articles/PMC3005812)
- [Parafibromin loss in atypical tumors, PMC6296846](https://pmc.ncbi.nlm.nih.gov/articles/PMC6296846)
- [Pictorial review, PMC5110477](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5110477/)

**Identifiers and prevalence**
- [MedGen 310065](https://https.ncbi.nlm.nih.gov/medgen/310065)
- [Rare Hematology News](https://rarehematologynews.com/?p=4199)
- [2021 case report, PMC8159647](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8159647/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 21 |
| On topic | 12 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC9532749` (7 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:12434154` *(abstract only)*: "thirteen different heterozygous, germline, inactivating mutations … in fourteen families with HPT‑JT"
  - closest text in source: "Using a positional candidate approach, we identified thirteen different heterozygous, germline, inactivating mutations in a single gene in fourteen families with HPT-JT"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/ng1048`: "thirteen different heterozygous, germline, inactivating mutations … in fourteen families with HPT‑JT"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 5 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MGI`.

1 of 5 terms resolved to a current term; the rest could not be looked up either way.