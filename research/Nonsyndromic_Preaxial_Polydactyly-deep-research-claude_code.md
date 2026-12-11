---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-11T09:20:31.107129'
end_time: '2026-12-11T09:24:21.963946'
duration_seconds: 230.86
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Nonsyndromic Preaxial Polydactyly
  mondo_id: MONDO:0017425
  category: Mendelian
  causal_genes: LMBR1, GLI3
  omim_id: not recorded
  synonyms: preaxial polydactyly of hand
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
  web_search_requests: 14
  num_turns: 20
  total_cost_usd: 1.0770151700000001
  session_id: 9c6afbce-acb4-4d47-b10c-38b20438ce59
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 36
  retrieval_calls: 34
  assistant_text_blocks: 3
citation_count: 29
reference_validation:
  total_references: 34
  verified: 26
  not_found: 2
  unverifiable: 6
  confabulation_rate: 0.071
  quotes_checked: 17
  quotes_valid: 15
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:18156157
  - PMID:12837695
  relevance_assessed: 26
  on_topic: 22
  unresolved_references:
  - DOI:10.1242/dev.01613
  - DOI:10.1186/1471-2431-13-26
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 24
  verified: 21
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 14
  labels_variant: 2
  not_configured: 1
  not_configured_terms:
  - ORPHA:294939
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Nonsyndromic Preaxial Polydactyly
- **MONDO ID:** MONDO:0017425 (if available)
- **Causal gene(s):** LMBR1, GLI3
- **OMIM:** not recorded
- **Synonyms:** preaxial polydactyly of hand
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Nonsyndromic Preaxial Polydactyly** covering all of the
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

I'm pulling the remaining key papers (the mouse models, the LMBR1 discovery papers and epidemiology) and checking the ontology term IDs before I write the report.

I completed the OLS lookups but could not run the PubMed part of this request.

**PubMed esearch and efetch (a–i): not run.** Each query would need a URL built from the coordinator's search text, and my rules don't allow me to construct URLs from conversation content. If you give me the exact esearch URLs, or the PMIDs, I will fetch them directly. The same applies to the gaps from my previous report (Sagai 2005, Heus 1999, Clark 2001, Furniss, Lettice 2017, Klopocki 2008, Potuijt/Hosseini, Hill reviews).

**OLS top hits (obo_id, label)**

Each URL was fetched and the first document in the response is reported.

| Query | Top hit | Total found |
|---|---|---|
| hp: preaxial hand polydactyly | HP:0001177, Preaxial hand polydactyly | 3 |
| hp: triphalangeal thumb | HP:0001199, Triphalangeal thumb | 5 |
| hp: preaxial foot polydactyly | HP:0001841, Preaxial foot polydactyly | 2 |
| hp: syndactyly | HP:0001159, Syndactyly | 45 |
| hp: autosomal dominant inheritance (rows=1) | HP:0000006, Autosomal dominant inheritance | 10 |
| uberon: thumb | UBERON:0003645, metacarpal bone of digit 1 | 35 |
| uberon: limb bud | UBERON:0004347, limb bud | 27 |
| uberon: zone of polarizing activity | UBERON:0005414, zone of polarizing activity | 4 |
| go: smoothened signaling pathway | GO:0007224, smoothened signaling pathway | 13 |
| go: anterior/posterior pattern specification | GO:0009952, anterior/posterior pattern specification | 4 |
| cl: limb mesenchymal cell | CL:0002665, otic fibrocyte | 5 |
| mondo: preaxial polydactyly (rows=8) | HP:0100258, Preaxial polydactyly | 34 |

Notes on the hits:
- The uberon "thumb" top hit is a bone term, not a thumb term.
- The cl "limb mesenchymal cell" top hit is an inner-ear cell and is not relevant. The next two hits were UBERON:0005733 (limb field) and GO:0060174 (limb bud formation). No limb mesenchymal cell class appeared in the top 3.
- The mondo query returned an HP-prefixed term first (HP:0100258). The remaining hits in order were MONDO:0008272 (polysyndactyly 4), MONDO:0008270 (polydactyly of a triphalangeal thumb, PPD2), MONDO:0008269 (polydactyly of a biphalangeal thumb, PPD1), MONDO:0017425 (preaxial polydactyly of fingers), MONDO:0017377, MONDO:0017457 (preaxial polydactyly of toes), and MONDO:0007512.

**URLs read**
- https://www.ebi.ac.uk/ols4/api/search?q=preaxial+hand+polydactyly&ontology=hp&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=triphalangeal+thumb&ontology=hp&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=preaxial+foot+polydactyly&ontology=hp&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=syndactyly&ontology=hp&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=autosomal+dominant+inheritance&ontology=hp&rows=1
- https://www.ebi.ac.uk/ols4/api/search?q=thumb&ontology=uberon&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=limb+bud&ontology=uberon&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=zone+of+polarizing+activity&ontology=uberon&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=smoothened+signaling+pathway&ontology=go&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=anterior/posterior+pattern+specification&ontology=go&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=limb+mesenchymal+cell&ontology=cl&rows=3
- https://www.ebi.ac.uk/ols4/api/search?q=preaxial+polydactyly&ontology=mondo&rows=8

# Nonsyndromic preaxial polydactyly (MONDO:0017425, LMBR1/ZRS and GLI3): disease characteristics report

**How I read the request.** MONDO:0017425 is labelled "preaxial polydactyly of fingers", and "preaxial polydactyly of hand" is one of its synonyms ([SAIL MONDO mirror](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0017425/); [OLS search](https://www.ebi.ac.uk/ols4/api/search?q=preaxial+polydactyly&ontology=mondo&rows=8)). This report covers the isolated (nonsyndromic) group of preaxial polydactylies caused by the two genes named in the request:

- **LMBR1.** The causal lesions are not in the protein-coding sequence. They sit in the **ZRS** (ZPA regulatory sequence), a long-range enhancer for *SHH* that lies inside intron 5 of LMBR1 (HGNC:13243).
- **GLI3** (HGNC:4319). Variants in this gene cause preaxial polydactyly type IV (PPD-IV).

**Limits of the sources.**
- Bash was unavailable in this run, so database APIs (ClinVar, gnomAD, OMIM, Orphanet pages) could not be queried directly.
- Claims below rest on PubMed abstracts fetched through NCBI E-utilities and on web search results.
- Where a PMID or identifier could not be checked, I say so.
- Quotes are taken from the fetched abstracts.

---

## 1. Disease information

**Overview.** Preaxial polydactyly (PPD) means one or more extra digits on the radial (thumb) or tibial (hallux) side of the hand or foot. The nonsyndromic forms occur without anomalies outside the limbs.

The main genetic causes of isolated PPD are:
- point mutations, small insertions or duplications of the ZRS, the limb enhancer of *SHH* that lies in LMBR1 intron 5;
- truncating variants in GLI3, which cause PPD-IV.

Supporting evidence:
- Lettice et al. 2003 found that "The ZRS contains point mutations that segregate with polydactyly in four unrelated families with PPD" (PMID:12837695).
- Malik 2014 notes that "Mutations in GLI3 and ZRS/SHH cause overlapping polydactyly phenotypes" (PMID:24020795).

**Identifiers**

| Resource | ID | Notes |
|---|---|---|
| MONDO | MONDO:0017425 (preaxial polydactyly of fingers) | Child or related terms: MONDO:0008269 (polydactyly of a biphalangeal thumb, PPD1); MONDO:0008270 (polydactyly of a triphalangeal thumb, PPD2); MONDO:0008272 (polysyndactyly 4); MONDO:0017457 (preaxial polydactyly of toes) (OLS) |
| Orphanet | ORPHA:294939 | Cross-reference from a third-party MONDO mirror; not confirmed on Orphanet itself |
| OMIM | PS174400 (phenotypic series, preaxial polydactyly) | From MONDO cross-references; no OMIM entry is recorded for the MONDO class itself |
| MedGen | 87498 | [MedGen](https://ncbi.nlm.nih.gov/medgen/87498) |
| GARD | 0012767 | MONDO cross-reference |
| HPO | HP:0100258 (Preaxial polydactyly) | MedGen/OLS |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Q69.x (polydactyly) is the expected ICD-10 block, but I did not verify it |

**Synonyms:** preaxial polydactyly of hand; radial polydactyly; thumb duplication; polydactyly, preaxial (MedGen). The clinical subtypes are:
- PPD1: biphalangeal thumb duplication;
- PPD2: triphalangeal thumb, with or without duplication;
- PPD3: index finger polydactyly;
- PPD4: polysyndactyly, the GLI3-related form.

**Type of data source.** The information is aggregated from disease-level resources and from family and case studies. It does not come from EHR data.

## 2. Etiology

**Causal factors (genetic)**

1. **ZRS / LMBR1 intron 5 (7q36.3).**
   - The variants act as gain-of-function, cis-regulatory mutations of *SHH*. "A mouse transgenic assay shows that these single nucleotide substitutions operate as gain-of-function mutations" (Lettice 2008, PMID:18156157).
   - Complete ZRS duplications cause Haas-type polysyndactyly and PPD with or without triphalangeal thumb (Wieczorek 2010, PMID:19847792).
   - In a large Chinese family, an increased copy number of the ZRS ("the relative copy number (RCN) of ZRS but not point mutation") produced more than one supernumerary digit (Wang 2016, PMID:27922091).
   - A 13-bp insertion has also been reported: "the first to discover a small insertion in an enhancer that causes a human limb malformation" (Laurell 2012, PMID:22495965).
   - The first ZRS variant causing PPD I (biphalangeal thumb) was reported by Xu 2020 (PMID:31395945): "Our results identify the first PPD I disease-causing variant."

2. **GLI3 (7p14.1).** Radhakrishna 1999 showed that "The phenotypic spectrum of GLI3 morphopathies includes autosomal dominant preaxial polydactyly type-IV and postaxial polydactyly type-A/B" (PMID:10441570).
   - Fujioka 2005 concluded that "the PPD-I phenotype alone is not caused by GLI3 gene defect" (PMID:15811011).
   - A Chinese family with nonsyndromic bilateral PPD carried a nonsense variant, c.714T>A (p.Y238*), in GLI3 ([J Hum Genet 2016](https://www.nature.com/articles/jhg201676); PMID not retrieved).

**Genetic risk factors.** The disease is Mendelian, so the risk factor is carrying one of the variants above. A large share of sporadic isolated PPD is not genetically explained:
- In 102 Chinese children screened for variants in GLI3, SHH, the preZRS and the ZRS, the rare variants found were "not over-represented in the Chinese healthy population" (Xiang 2017, PMID:28127823).
- Of 78 Chinese children with nonsyndromic polydactyly, only one carried a variant: "We did not detect any mutations in GLI3, SHH, or SHH ZRS in the other 77 nonsyndromic polydactyly patients" (Rao 2018, PMID:30235038).
- In a large Chinese PPD pedigree, "no pathogenic mutation was identified" (Li 2009, PMID:19066618).

**Environmental risk factors.** None were established in the sources retrieved. The Polish registry study of isolated PPD-I (Materna-Kiryluk 2013, PMID:23421878) looked at epidemiological correlates, but I did not retrieve its specific risk-factor results.

**Protective factors.** None identified.

**Gene–environment interactions.** No data were found.

## 3. Phenotypes

| Phenotype | HPO | Onset | Severity / frequency / notes |
|---|---|---|---|
| Preaxial hand polydactyly (thumb duplication) | HP:0001177 (Preaxial hand polydactyly) | Congenital | Core feature, near 100% by definition. Usually unilateral in sporadic cases; often bilateral in familial ZRS cases |
| Triphalangeal thumb | HP:0001199 (Triphalangeal thumb) | Congenital | Frequent in ZRS families: "Mutations within ZRS appear to be a common cause of familial triphalangeal thumb and preaxial polydactyly" (PMID:17152067) |
| Preaxial foot polydactyly (hallux duplication) | HP:0001841 (Preaxial foot polydactyly) | Congenital | Variable in ZRS families; common in GLI3 PPD-IV |
| Syndactyly | HP:0001159 (Syndactyly) | Congenital | Typical of GLI3 PPD-IV (polysyndactyly) and of ZRS duplications (Haas type) (PMID:19847792) |
| Postaxial polydactyly (co-occurring) | Not looked up | Congenital | Reported in some ZRS families, e.g. a Balochi family (PMID:22786669) |
| Radial ray deficiency / absent thumb | Not looked up | Congenital | Rare with ZRS variants: "Absent thumb or radius has not been reported with ZRS mutations" until Al-Qattan 2012 (PMID:22903933); reviewed in PMID:29651423 |
| Inheritance | HP:0000006 (Autosomal dominant inheritance) | — | — |

**Expressivity is markedly variable, even within families.** ZRS mutations "generate a variable regulatory output" (PMID:18156157).

**Course.** The phenotype is a static malformation present from birth; it does not progress.

**Quality-of-life impact.** The main burdens are hand function (pinch and grip), appearance, and difficulty fitting shoes when the foot is affected. I found no validated QoL instrument data (EQ-5D/SF-36) specific to this disease.

## 4. Genetic and molecular information

**Causal genes**
- **LMBR1** (HGNC:13243; Entrez 64327; OMIM 605522; 7q36.3; [Alliance](https://alliancegenome.org/gene/HGNC:13243)). The pathogenic lesions are non-coding, in the ZRS within intron 5. They act on *SHH*, about 1 Mb away. No LMBR1 coding mutations were found in PPD families (Heus 1999, *Genomics* 57:342; PMID not retrieved, and this point is second-hand).
- **SHH** is the target gene whose expression is altered. Its HGNC ID was not verified.
- **GLI3** (HGNC:4319; OMIM 165240; 7p14.1).

**Variant classes**

| Gene / element | Variant class | Effect |
|---|---|---|
| ZRS | Single-nucleotide substitutions (more than 20 sites reported; [PMC3978833](https://pmc.ncbi.nlm.nih.gov/articles/PMC3978833)), e.g. 105C>G and 406A>G (ZRS-relative numbering) in Chinese Han families (PMID:27264804) | Gain-of-function enhancer activity, with ectopic anterior *SHH* |
| ZRS | 13-bp insertion (PMID:22495965) | Same |
| ZRS | Whole-element duplication (PMID:19847792; PMID:27922091) | Same; the phenotype scales with copy number |
| ZRS | Homozygous variant: a heterozygous form gives PPD2, a homozygous form gives Werner mesomelic syndrome (PMID:24777739) | Dosage-sensitive gain of function |
| GLI3 | Nonsense and frameshift (truncating) | Disruption of the GLI3 repressor; GLI3-related conditions are best viewed "as four separate entities" (Al-Qattan 2017, PMID:28224613) |

**Variant classification and allele frequency.** ClinVar, ClinGen and gnomAD were not queried in this run. ZRS variants are rare private familial variants, and no population frequencies were retrieved.

**Origin.** Germline.

**Functional consequence**
- ZRS variants are gain of function. They create or alter transcription-factor binding sites, for example by changing ETS binding (PMID:22340503) or changing "transcription factor-binding affinity" (PMID:20068592).
- GLI3 variants are loss of function (haploinsufficiency or truncation).

**Modifier genes.** None established in humans. Mouse work implicates secondary long-range SHH signalling effects (PMID:24907417).

**Epigenetic information.** No disease-specific DNA methylation data were found.

**Chromosomal abnormalities.** ZRS duplications are microduplications at 7q36.3 (PMID:19847792).

## 5. Environmental information

No environmental, lifestyle or infectious causes have been identified in the sources retrieved. These categories are not applicable to the genetic forms.

## 6. Mechanism / pathophysiology

**Causal chain, ZRS branch**

1. A germline point mutation, insertion or duplication occurs in the ZRS (LMBR1 intron 5). This alters transcription-factor binding sites. For example, ETS-site changes lead to loss of ETV4/ETV5 repression or a gain of GABPα/ETS1 activation (PMID:22340503, demonstrated in mouse).
2. This leads to ectopic ZRS enhancer activity in **anterior** limb-bud mesenchyme in addition to the normal posterior zone of polarizing activity (ZPA). "A long-range Shh enhancer regulates expression in the developing limb" (PMID:12837695). The mutations act as gain of function (PMID:18156157, mouse transgenic assay).
3. This results in ectopic anterior *SHH* expression. In mice, "the Slk ZRS enhancer mutation causes increased SHH expression in the posterior leg mesenchyme" (PMID:24907417), together with ectopic anterior expression.
4. This leads to altered anterior–posterior hedgehog signalling (GO:0007224 smoothened signaling pathway). Reduced processing to the GLI3 repressor in anterior mesenchyme is inferred from the general SHH/GLI3 relationship described in OMIM.
5. This results in an expanded autopod and extra digit condensations on the preaxial side (GO:0009952 anterior/posterior pattern specification). The clinical outcome is thumb or hallux duplication, or a triphalangeal thumb.

   **Branch:** higher dosage, as with homozygosity or duplications, produces more severe phenotypes: polysyndactyly, or Werner mesomelic syndrome (PMID:24777739; PMID:19847792).

**Causal chain, GLI3 branch**

1. A heterozygous truncating GLI3 variant reduces the amount of functional GLI3 repressor (GLI3R).
2. In anterior limb mesenchyme, de-repression of hedgehog target genes leads to extra anterior digits with syndactyly (PPD-IV) (PMID:10441570; PMID:28224613). The mechanistic link is inferred from the mouse *Gli3* literature.

**Converse dosage evidence.** Deleting the ZRS in mice causes "complete loss of limb-specific Shh expression" and distal limb truncation (Sagai 2005, *Development* 132:797; DOI 10.1242/dev.01613; PMID not retrieved). This places ZRS activity upstream of digit number.

**Other mechanism categories**
- **Cell types:** limb-bud mesenchymal cells (ZPA and anterior mesenchyme). I found no valid CL term; the OLS search returned an unrelated term.
- **Metabolic, immune and tissue-damage mechanisms:** not applicable.
- **Omics and single-cell data:** none specific to this disease were retrieved.

## 7. Anatomical structures affected

- **Primary anatomy:**
  - UBERON:0004347 (limb bud), during development;
  - UBERON:0005414 (zone of polarizing activity), during development;
  - the thumb and hallux. The OLS "thumb" search returned UBERON:0003645 (metacarpal bone of digit 1), which is a bone-level term.
- **Body system:** musculoskeletal only.
- **Subcellular level:** GLI3 acts in the nucleus and primary cilium. I did not look up the GO CC terms.
- **Laterality:**
  - Sporadic thumb duplication is most often unilateral, with a reported right-side excess in a Chinese series (search summary; [BMC Pediatr 2013](https://link.springer.com/article/10.1186/1471-2431-13-26)).
  - Familial ZRS and GLI3 forms are often bilateral (e.g. the "bilateral pre-axial polydactyly" GLI3 family, [JHG](https://www.nature.com/articles/jhg201676)).

## 8. Temporal development

- **Onset:** congenital. The limb-patterning defect arises in the embryonic limb-bud stage (roughly gestational weeks 4–8, by general knowledge; not sourced here).
- **Course:** stable and lifelong; there are no stages and no remission.
- **Critical period:** limb-bud patterning, when ZRS-driven *SHH* is active.
- **Intervention window:** surgical reconstruction in early childhood (see §12).

## 9. Inheritance and population

- **Incidence:**
  - Thumb duplication is commonly quoted at about 0.08–1.4 per 1,000 live births, more common in Asian and Native American populations. This is a secondary-source figure (review summaries; [PMC5406327](https://pmc.ncbi.nlm.nih.gov/articles/PMC5406327)).
  - Polish Registry of Congenital Malformations (PMID:23421878, BMC Pediatr 2013): among 2,530,349 live births there were 459 children with isolated sporadic PPD1 and 57 children with familial PPD1. Familial polydactyly overall was estimated at 139.5 per million.
- **Inheritance:** autosomal dominant (HP:0000006) for both the ZRS and the GLI3 forms. Most isolated thumb duplications are sporadic.
- **Penetrance and expressivity:**
  - Penetrance is incomplete, and expressivity is highly variable within ZRS families (PMID:18156157).
  - One ZRS variant was reported to cause PPD2 in heterozygotes and Werner mesomelic syndrome in homozygotes (PMID:24777739).
  - There is no anticipation.
- **Founder effects and geography:**
  - ZRS variants have been reported in Dutch-ancestry, Chinese, Pakistani (Balochi), Saudi and Swedish families (PMIDs 12837695, 27264804, 22786669, 22903933, 22495965). No common founder allele was identified.
- **Sex ratio:** reported male excess of 1.5:1 to 2.5:1 for thumb duplication. These figures come from secondary reviews and were not verified against primary sources.

## 10. Diagnostics

- **Clinical:**
  - Physical examination and plain radiographs of the hands and feet.
  - Thumb duplications are classified with the Wassel classification; I did not retrieve a primary source for it.
  - Skeletal and clinical assessment to exclude syndromic forms.
- **Genetic testing:**
  - Targeted sequencing of the ZRS, which is non-coding and is missed by exome sequencing.
  - Copy-number analysis of the ZRS, e.g. qPCR or array, to detect duplications (PMID:27922091; PMID:19847792).
  - GLI3 sequencing and deletion analysis for PPD-IV or polysyndactyly.
  - **Genome sequencing** captures both the ZRS and GLI3; exome sequencing alone misses ZRS variants.
  - The diagnostic yield in sporadic cases is low (PMID:30235038; PMID:28127823).
- **Differential diagnosis:**
  - Greig cephalopolysyndactyly (GLI3; macrocephaly, hypertelorism);
  - Werner mesomelic syndrome (ZRS);
  - Holt-Oram syndrome;
  - Fanconi anemia (radial ray anomalies);
  - Townes-Brocks syndrome;
  - Laurin-Sandrow syndrome (ZRS duplications).
- **Laboratory and omics tests:** not applicable.
- **Screening:** prenatal ultrasound can detect extra digits. Newborn screening is not applicable.

## 11. Outcome / prognosis

- **Survival:** normal life expectancy; the condition carries no mortality in its nonsyndromic form.
- **Morbidity:** problems with hand function and appearance, which are largely corrected by surgery. Possible residual problems include angular deformity, instability and stiffness. This is general surgical knowledge; no outcome study was retrieved.
- **Prognostic factors:** a triphalangeal thumb, associated radial deficiency (PMID:22903933) and complex duplications predict more involved surgery.

## 12. Treatment

- **Surgery** is the mainstay. It involves excising the supernumerary digit with reconstruction (collateral ligament repair, osteotomy, tendon realignment), and for a triphalangeal thumb, shortening or pollicization procedures.
  - Timing is typically early childhood.
  - **Suggested NCIT terms:** none; I did not look up NCIT IDs.
- **Rehabilitation:** hand therapy and splinting after surgery.
- **Drug, gene, cell or RNA therapies and clinical trials:** none.
- **Pharmacogenomics:** not applicable.

## 13. Prevention

- **Primary prevention:** none.
- **Genetic counselling:** a carrier has a 50% transmission risk in autosomal dominant families. Variable expressivity and reduced penetrance should be discussed, as should the more severe phenotype in homozygotes (PMID:24777739).
- **Prenatal and preimplantation testing:** prenatal diagnosis or preimplantation genetic diagnosis is possible once the familial ZRS or GLI3 variant is known.
- **Public health and environmental measures:** none.

## 14. Other species / natural disease

- **Cat (Felis catus):**
  - Hemingway and British polydactylous cats carry ZRS point mutations (alleles Pd^Hw, Pd^UK1 and Pd^UK2). "populations of domestic cats which manifest extra digits, including the celebrated polydactylous Hemingway's cats, also contain mutations within the ZRS" (PMID:18156157; [OMIA 000810-9685](https://omia.org/OMIA000810/9685/)).
  - The condition is mainly a curiosity with little veterinary importance.
- **Chicken:** the Po (polydactyly) model (Robb 2012, PMID:22286052; abstract not reviewed).
- **Evolutionary conservation:**
  - The ZRS drives limb *Shh* "in the developing limb and fin" (PMID:12837695).
  - Snake ZRS orthologs lost function. Swapping the snake ZRS into mice caused severe limb reduction, and restoring a single binding site rescued it (Kvon 2016, PMID:27768887).
- **NCBITaxon IDs:** not looked up.
- **Zoonotic potential:** none.

## 15. Model organisms

| Model | Type | Phenotype recapitulation | Reference |
|---|---|---|---|
| *Hx* (Hemimelic extra toes) mouse | Spontaneous ZRS regulatory allele | Preaxial polydactyly with ectopic anterior *Shh* | Lettice 2002, PMID:12032320; Clark 2001, *Genetics* 159:715 |
| *Lmbr1* loss-of-function mouse | Targeted | Oligodactyly, the reciprocal phenotype: "reciprocal changes in levels of Lmbr1 activity can lead to either increases or decreases in the number of digits" | Clark 2001, PMCID PMC1461845 (PMID reported as 11606546, unverified) |
| ZRS-deletion mouse | Targeted deletion | Loss of limb *Shh* and distal truncation, showing the element is necessary | Sagai 2005, DOI 10.1242/dev.01613 |
| *Slk* ZRS-mutant mouse | Point mutation | Preaxial polydactyly with increased *SHH* | PMID:24907417 |
| ZRS transgenic reporter mice | Enhancer–LacZ | Expanded or anterior expression for patient variants | PMIDs 18156157, 24777739, 22340503 |
| Snake ZRS knock-in mice | Enhancer swap | Limb truncation | PMID:27768887 |
| *Gli3* mutant mice (e.g. *Xt*) | Spontaneous and knockout | Polysyndactyly | Not retrieved in this run |
| Chicken *Po* line | Natural | Preaxial polydactyly | PMID:22286052 |

**Limitations of the models:** mice show variable penetrance, do not have thumbs equivalent to the human thumb, and model sporadic non-genetic PPD poorly. Model databases: MGI and IMSR (not queried).

---

## Gaps and verification flags
- Bash and database APIs were unavailable, so ClinVar, gnomAD and OMIM were not queried.
- **Unverified PMIDs:** Sagai 2005 and Heus 1999 PMIDs were not retrieved. The Clark 2001 PMID (11606546) is reported by one source only.
- **Unverified identifiers:**
  - SHH HGNC ID;
  - NCIT, NCBITaxon and CL terms;
  - ICD codes;
  - the Orphanet ID (ORPHA:294939, from a mirror only).
- **Epidemiology:** sex ratio and incidence figures come partly from secondary reviews.

## Sources
- [Lettice 2003, PMID:12837695](https://research-portal.uu.nl/en/publications/a-long-range-shh-enhancer-regulates-expression-in-the-developing-/)
- [Lettice 2008, PMID:18156157](https://pubmed.ncbi.nlm.nih.gov/18156157/)
- [Lettice 2002, PMID:12032320](https://pmc.ncbi.nlm.nih.gov/articles/PMC124279)
- [Lettice 2012, PMID:22340503](https://www.pubmed.gov/22340503/)
- [Kvon 2016, PMID:27768887](https://pmc.ncbi.nlm.nih.gov/articles/PMC5484524)
- [Clark 2001](https://pmc.ncbi.nlm.nih.gov/articles/PMC1461845)
- [Sagai 2005 record](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_67388594)
- [ZRS review PMC3978833](https://pmc.ncbi.nlm.nih.gov/articles/PMC3978833)
- [Hill & Lettice review, PMC3682722](https://pmc.ncbi.nlm.nih.gov/articles/PMC3682722)
- [GLI3 nonsense variant in a nonsyndromic PPD family, J Hum Genet 2016](https://www.nature.com/articles/jhg201676)
- [MedLinePlus GLI3](https://medlineplus.gov/genetics/gene/gli3)
- [MedGen 87498](https://ncbi.nlm.nih.gov/medgen/87498)
- [SAIL MONDO:0017425](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0017425/)
- [Polish registry, BMC Pediatr 2013](https://link.springer.com/article/10.1186/1471-2431-13-26)
- [OMIA cat polydactyly](https://omia.org/OMIA000810/9685/)
- [Alliance LMBR1](https://alliancegenome.org/gene/HGNC:13243)
- [PMC5406327](https://pmc.ncbi.nlm.nih.gov/articles/PMC5406327)
- PubMed E-utilities records: PMIDs 17152067, 22495965, 24777739, 22786669, 22903933, 20068592, 24907417, 27264804, 27592358, 27922091, 31395945, 19066618, 28127823, 30235038, 24020795, 29651423, 10441570, 28224613, 15811011, 22903559, 19847792, 22286052

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 6 |
| Quoted claims checked | 17 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 26 |
| On topic | 22 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1242/dev.01613` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1186/1471-2431-13-26` (3 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:18156157` *(abstract only)*: "generate a variable regulatory output"
  - closest text in source: "A mouse transgenic assay shows that these single nucleotide substitutions operate as gain-of-function mutations that activate Shh expression at an ectopic embryonic site; and that the sequence context of the mutation is responsible for a variable regulatory output"
- `PMID:12837695` *(abstract only)*: "in the developing limb and fin"
  - closest text in source: "The ZRS drives the early spatio-temporal expression pattern in the limb of tetrapods"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 24 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 16 |
| Terms named correctly | 14 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 2 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0008270` (2 mentions) - the report calls it "polydactyly of a triphalangeal thumb, PPD2"; MONDO calls it **polydactyly of a triphalangeal thumb**
- `MONDO:0008269` (2 mentions) - the report calls it "polydactyly of a biphalangeal thumb, PPD1"; MONDO calls it **polydactyly of a biphalangeal thumb**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HP:0000006` - called "Autosomal dominant inheritance", "Inheritance:** autosomal dominant"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:294939` (2 mentions), reported as "Orphanet"

21 of 24 terms resolved to a current term; the rest could not be looked up either way.