---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:34:28.758651'
end_time: '2026-12-24T08:43:50.900674'
duration_seconds: 562.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Alfadhel Syndrome
  mondo_id: MONDO:0958001
  category: Mendelian
  causal_genes: RAP1GDS1
  omim_id: OMIM:620655
  synonyms: AFDL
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
  web_search_requests: 9
  num_turns: 31
  total_cost_usd: 1.9886534150000001
  session_id: dc476be4-a772-412b-ac5c-c52a40cc6444
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  - Read
  tool_calls: 104
  retrieval_calls: 101
  assistant_text_blocks: 14
citation_count: 13
reference_validation:
  total_references: 6
  verified: 5
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.167
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:32431071
  relevance_assessed: 5
  on_topic: 5
  unresolved_references:
  - DOI:10.1038/s41436-021-01159-0
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 54
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 10
  labels_matching: 9
  labels_variant: 1
  not_configured: 4
  not_configured_terms:
  - MEDGEN:1845825
  - OMIM:620655
  - UMLS:C5882735
  - MGI:2385189
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Alfadhel Syndrome
- **MONDO ID:** MONDO:0958001 (if available)
- **Causal gene(s):** RAP1GDS1
- **OMIM:** OMIM:620655
- **Synonyms:** AFDL
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Alfadhel Syndrome** covering all of the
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

I'll research Alfadhel Syndrome (RAP1GDS1-related). Let me start retrieving sources.

Let me fetch the primary sources: the OMIM entry, the Asiri 2020 paper, and clinical characteristics.

Let me check the proxy README for fetch fixes and find the PMID via PubMed.

The PMC version is accessible. Let me fetch it and request README permission.

Let me try NCBI E-utilities via the API (more automation-friendly) to retrieve the abstract.

Bash/Read need approval unavailable in non-interactive mode. I'll rely on WebSearch and web-fetch on accessible hosts. Let me try Europe PMC and gather more detail.

PhenomeGene reports a 10-patient cohort — there's more data. Let me fetch that and MalaCards for identifiers, and search for newer publications.

Let me find the 2021 report and gather identifiers and the OMIM clinical synopsis.

Let me fetch the MedGen mirror, GeneCards, and UniProt for identifiers, variants, and protein function.

The MedGen page was rich. Now let me get the 2021 Bertoli-Avella paper, the NCBI Gene page, and HPO term IDs.

PMID 33875846 (Bertoli-Avella 2021) is the 2nd report. Let me fetch its full text via EBI and try Monarch/OLS for HPO IDs.

Let me fill remaining ontology terms and get protein GO annotations via EBI.

I have comprehensive data. Let me do one final lookup to confirm taxonomy, HGNC, and MONDO labels.

I now have enough well-sourced data to write the report. Note that fetches to OMIM, Wiley, GeneCards, UniProt.org, HPO, PhenomeGene and MalaCards were blocked by the proxy, but I retrieved the two primary papers (via Europe PMC/EBI), NCBI MedGen, the EBI Proteins API, and OLS ontology lookups — the core primary literature and identifiers are covered. Gaps (no formal epidemiology, prognosis, or treatment literature exists for this ultra-rare disease) are flagged in-place.

---

# Comprehensive Research Report: Alfadhel Syndrome (AFDL)

**Interpretation note:** This report concerns **Alfadhel syndrome** (MONDO:0958001; OMIM phenotype #620655), the autosomal recessive neurodevelopmental disorder caused by biallelic variants in **`RAP1GDS1`** (HGNC:9859; the gene's own OMIM entry is *179502, a different number from the phenotype entry). The gene product is the small-GTPase chaperone/exchange factor **SmgGDS**. This is a very recently defined, ultra-rare Mendelian disease described in only two publications (2020, 2021); many template sections (epidemiology, prognosis, treatment trials, model organisms, prevention) have **no disease-specific published data**, and this is stated explicitly where it occurs rather than filled from general knowledge.

**Evidence base (everything below rests on these retrieved sources):**
- **Asiri et al. 2020**, *Ann Clin Transl Neurol* 7(6):956–964 — PMID **32431071**, PMC7318102, DOI 10.1002/acn3.51059 (full text read via EBI Europe PMC REST). The original report and the paper that named the syndrome.
- **Bertoli-Avella et al. 2021**, *Genet Med* 23(8):1551–1568 — PMID **33875846**, PMC8354858, DOI 10.1038/s41436-021-01159-0 (full text read via EBI Europe PMC REST). Added further patients.
- **NCBI MedGen** C5882735 / UID 1845825 (OMIM-derived definition, HPO feature list).
- **EBI Proteins API / UniProt P52306** (SmgGDS protein annotation).
- **EBI OLS4** (ontology term verification: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC).
- Supporting index pages: Alliance of Genome Resources (HGNC:9859), OMIM/NCBI search snippets.

---

## 1. Disease Information

Alfadhel syndrome is **an autosomal recessive neurodevelopmental disorder characterized by global developmental delay, intellectual disability, speech delay, hypotonia, and dysmorphic facial features**, first delineated by Asiri et al. in 2020 and named after the senior author Majid Alfadhel (King Abdullah International Medical Research Center / King Abdulaziz Medical City, Riyadh) (PMID 32431071). The MedGen OMIM-derived definition describes it as "an autosomal recessive neurodevelopmental disorder" with global developmental delay, hypotonia and facial dysmorphism; the UniProt disease annotation adds "global developmental delay and regression, intellectual disability, hypotonia, stereotypy, behavioral abnormalities and dysmorphic features" (MedGen C5882735; UniProt P52306).

**Key identifiers (verified this session):**
| Resource | Identifier |
|---|---|
| MONDO | **MONDO:0958001** (Alfadhel syndrome) — OLS4 confirmed |
| OMIM (phenotype) | **#620655** (ALFADHEL SYNDROME; AFDL) |
| OMIM (gene) | *179502 (RAP1GDS1) |
| MedGen | **C5882735** (UID 1845825) |
| UMLS | **C5882735** (MONDO xref) |
| HGNC (gene) | **HGNC:9859** (RAP1GDS1) |
| NCBI Gene | **5910** |
| Ensembl | ENSG00000138698 |
| UniProt | **P52306** (GDS1_HUMAN) |
| Orphanet | **None found** (no ORPHA number located) |
| ICD-10 / ICD-11 | **None found** (no specific code located) |
| MeSH | **No dedicated MeSH ID** (MedGen shows a MeSH hierarchy tab but no disease-specific MeSH ID) |

The MONDO record's only cross-references are MEDGEN:1845825, OMIM:620655, UMLS:C5882735 (OLS4) — confirming how sparse the identifier footprint is for this new entity.

**Synonyms / alternative names:** **AFDL** (the only listed synonym, per MedGen and OMIM). Descriptively it has been published as "a new syndrome of dysmorphic feature, intellectual disability & speech delay" (PMID 32431071).

**Source type:** Information is derived from **individual-patient data** (detailed case descriptions and family segregation in two consanguinity-enriched research/diagnostic cohorts), not from aggregated population-level disease registries. No EHR-scale or registry data exist.

*Ontology:* MONDO:0958001 (Alfadhel syndrome).

---

## 2. Etiology

**Primary cause — genetic (monogenic):** Biallelic (homozygous) loss-of-function variants in **`RAP1GDS1`** on chromosome **4q23**. OMIM assigns the number sign to #620655 "because of evidence that Alfadhel syndrome (AFDL) is caused by homozygous mutation in the RAP1GDS1 gene … on chromosome 4q23." Asiri et al. concluded: *"We are the first to report the mutation of the RAP1GDS1 gene as a potential cause of GDD and hypotonia"* (PMID 32431071).

**Genetic risk factors:**
- **Causal variants:** homozygous splice-acceptor `c.1444-1G>A` (NM_001100426) and homozygous frameshift `c.83delT (p.Leu28fs)` — see §4.
- **Consanguinity is the principal risk factor.** Both original families were consanguineous Saudi families (patient IV-2's parents were first cousins; PMID 32431071), and the additional patients were also consanguineous (PMID 33875846: *"All cases presented homozygous variants compatible with autosomal recessive disorders"*). Consanguinity raises the probability of homozygosity for a rare recessive allele.
- **No susceptibility loci, modifier genes, or GWAS associations** have been reported (none found; this is a monogenic, not complex, trait).

**Environmental risk factors / protective factors / gene–environment interactions:** **None reported.** There is no published evidence of environmental, lifestyle, infectious, dietary, or protective factors, and no gene–environment interaction data. As a fully penetrant-appearing recessive Mendelian disorder, environmental contribution is not expected to be primary. (No data retrieved — stated as a gap.)

---

## 3. Phenotypes

The phenotype is drawn from the two primary reports and the OMIM-curated HPO feature set (MedGen C5882735). **Frequencies must be read cautiously**: the total published cohort is very small (Asiri 2020: 4 patients; Bertoli-Avella 2021: 4 patients, IDs 22–25). OMIM's clinical synopsis (per search snippet, curated Dec 2023) states **six patients** have been reported. Feature frequencies below are therefore qualitative unless a specific count is cited.

**Core / highly consistent features:**

| Phenotype | Type | Evidence & frequency | HPO term (verified) |
|---|---|---|---|
| Global developmental delay | clinical sign | All patients in both reports; a defining feature | **HP:0001263** (Global developmental delay) |
| Intellectual disability | clinical sign | Present in original cohort (e.g., IV-4 attended learning-disability classes) | **HP:0001249** (Intellectual disability) |
| Motor delay | clinical sign | Gross motor delay noted at 6–9 months in infants (PMID 32431071) | **HP:0001270** (Motor delay) |
| Expressive/speech (language) delay | clinical sign | All 4 original patients had expressive speech delay | **HP:0002474** (Expressive language delay) |
| Axial / muscular hypotonia | clinical sign | All original patients had axial hypotonia (improving with age in some); hypotonia in patients 23–25 | **HP:0008936** (Axial hypotonia) |
| Dysmorphic facial features | physical | All patients | — (composite; see below) |

**Dysmorphic facial features (from PMID 32431071 and MedGen HPO list):**
- Triangular face — **HP:0000325**
- Bulbous nose — **HP:0000414**
- Short philtrum / smooth (flat) philtrum — **HP:0000322** (short philtrum)
- Thin lips (thin vermilion) — **HP:0000233**
- Retrognathia — **HP:0000278**
- Low-set ears — **HP:0000369**
- Highly arched eyebrow — **HP:0002553**
- High forehead; hypertelorism — **HP:0000316** (hypertelorism); nasal flaring reported
- (Family 1 showed arched eyebrows, bulbous nose, flat philtrum, thin lips, retrognathia; Family 2 showed triangular face, bulbous nose, retrognathia, low-set/everted ears, short philtrum — PMID 32431071.)

**Variable / less frequent features:**
- **Microcephaly** — **HP:0000252**. Note a discrepancy: a registry summary cited "microcephaly 7/10" and OMIM lists it, but in the *original* Asiri patients head circumference was largely in the 10th–25th percentile or higher; Bertoli-Avella patient 22 had "mild microcephaly" (PMID 33875846). Severity/frequency is uncertain.
- **Short stature** — **HP:0004322** (both Family 2 patients were below 3rd percentile for all growth parameters; PMID 32431071).
- **Seizures** — **HP:0001250**; generalized tonic-clonic seizures (**HP:0002069**) with onset at age 10 in patient IV-4, partially controlled by valproic acid (PMID 32431071).
- **Delayed CNS myelination** — **HP:0002188** (listed in OMIM/MedGen and reported in Bertoli-Avella patient 23; note IV-9's brain MRI was reported normal in Asiri 2020).
- **Developmental regression** — **HP:0002376** (patient 23; also in UniProt disease summary).
- **Motor stereotypy** — **HP:0000733**; **aggressive behavior / self-mutilation** — **HP:0000718** (IV-9 showed recent aggressive behavior and self-mutilation of the hands; PMID 32431071).
- **Joint hypermobility / laxity** — **HP:0001382** (PMID 32431071).
- **Decreased/absent tendon reflexes (hyporeflexia)** — MedGen lists decreased tendon reflexes; spastic paraplegia (**HP:0001258**) and dorsal clonus were also reported variably.
- **Talipes equinovarus (clubfoot)** — **HP:0001762**; bilateral clubfeet in both Family 2 patients (PMID 32431071).
- **Horseshoe kidney** — **HP:0000085** (prenatal finding in IV-9).
- **Cryptorchidism** — **HP:0000028** (patient 24, PMID 33875846).
- **Unsteady gait / difficulty standing and walking** reported across patients.

**Age of onset:** Infantile/early-childhood (motor delay recognized at 6–9 months); seizures later (age 10 in one patient); clubfeet congenital. **Severity:** mild-to-moderate overall, variable. **Progression:** generally static developmental disorder, though "developmental regression" was reported in one patient (patient 23). **Quality-of-life impact:** not formally assessed with any instrument (EQ-5D/SF-36/PROMIS) — **no QoL data published** (gap); functional impact is inferred from intellectual disability, speech impairment, and (in some) seizures and behavioral disturbance.

---

## 4. Genetic / Molecular Information

**Causal gene:** `RAP1GDS1` ("Rap1 GTPase-GDP dissociation stimulator 1"; aliases **SmgGDS**, GDS1, SMGGDS). HGNC:9859; NCBI Gene 5910; Ensembl ENSG00000138698; UniProt P52306; cytogenetic location **4q23**; canonical transcript NM_001100426 / MANE ENST00000408927.8 (NP_001093897.1); protein 607 aa (UniProt P52306).

**Pathogenic variants reported:**

| Variant (NM_001100426) | Genomic (hg19) | Type | Zygosity | Patients | Source |
|---|---|---|---|---|---|
| **c.1444-1G>A** (p.?) | Chr4:g.99355086G>A | splice-acceptor (intron 12 / exon 13 boundary) → exon 13 skipping | homozygous | Original 4 (two Saudi families); Bertoli-Avella patients 22, 24, 25 | PMID 32431071; 33875846 |
| **c.83delT** (p.Leu28fs) | — | single-base deletion → frameshift | homozygous | Bertoli-Avella patient 23 | PMID 33875846 |

**Variant classification & population frequency:** The splice variant was classified **ACMG PVS1** and was **absent from gnomAD, ExAC, dbSNP, 1000 Genomes, ESP/EVS, and ~2,000 in-house Saudi exomes** (PMID 32431071). In-silico splice tools (NNSplice, MutPred Splice, SKIPPY, Human Splice Finder, dbscSNV 0.9999) "revealed that the identified variant completely abolished the corresponding acceptor splice site" (PMID 32431071). GeneCards/ClinVar indexing (search snippet) lists pathogenic splice and frameshift variants for this disease.

**Origin:** **Germline** (inherited, segregating in consanguineous families); no somatic/cancer context for this disease. (Separately, UniProt notes a somatic chromosomal translocation t(4;11)(q23;p15) fusing RAP1GDS1 with NUP98 in some acute leukemias — this is an unrelated oncogenic rearrangement, *not* Alfadhel syndrome.)

**Functional consequence — loss of function:** RT-PCR on patient RNA showed the splice variant "affected RAP1GDS1 gene splicing, thereby leading to a reduction in the size" of the transcript, and cDNA sequencing confirmed **complete skipping of exon 13**; patients showed markedly reduced RAP1GDS1 mRNA versus controls (qRT-PCR, GAPDH-normalized) (PMID 32431071). Exon-13 skipping was independently detected in blood mRNA in the 2021 cohort (PMID 33875846). The authors predicted the aberrant transcript loses one armadillo motif and "may lead to a shorter non-functional protein" (prediction; **protein-level studies were not performed** because families declined further sampling). The frameshift `p.Leu28fs` is an early truncation, also consistent with LoF. Mechanistically this is a **loss-of-function / likely null** mechanism.

**Modifier genes, epigenetics, chromosomal abnormalities:** **None reported** for the disease (gaps). No methylation/chromatin data; no CNV/aneuploidy mechanism (the disease is caused by point/small variants, not large structural changes).

*Ontology:* HGNC:9859 (RAP1GDS1); gene product molecular function GO:0005085 (guanyl-nucleotide exchange factor activity).

---

## 5. Environmental Information

**No environmental, lifestyle, toxic, radiation, occupational, or infectious factors** are implicated or reported for Alfadhel syndrome. It is a monogenic autosomal recessive disorder (PMID 32431071; 33875846). This section is **not applicable** beyond consanguinity (a population/social structure factor that raises recessive-disease risk, covered in §2 and §9). (No data retrieved — stated as a gap.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **homozygous LoF variant in `RAP1GDS1`** (splice-acceptor `c.1444-1G>A` or frameshift `c.83delT`) is inherited from consanguineous carrier parents. *(demonstrated — PMID 32431071; 33875846)*
2. The splice variant **abolishes the exon-13 acceptor site**, which **leads to skipping of exon 13** during pre-mRNA splicing. *(demonstrated by RT-PCR/cDNA sequencing — PMID 32431071)*
3. Aberrant splicing **results in a markedly reduced level of RAP1GDS1 mRNA** (nonsense-mediated decay of the out-of-frame transcript is the likely route) **and a predicted truncated/non-functional SmgGDS protein** lacking an armadillo repeat. *(mRNA reduction demonstrated; protein loss inferred/predicted — PMID 32431071)*
4. **Loss of SmgGDS function** → **impaired chaperoning and guanine-nucleotide exchange for small GTPases** (RhoA/RhoB/RhoC, Rac1, Rap1A/Rap1B, KRAS), i.e. disrupted prenylation-pathway processing and GDP→GTP cycling of these GTPases. *(inferred from known protein function — UniProt P52306; PMID 32431071)*
5. **Dysregulated small-GTPase (Rho/Rap/Ras) signaling** → perturbed **cytoskeletal dynamics, cell migration, proliferation**, and (given SmgGDS roles) altered ER→mitochondrial Ca²⁺ handling and mitochondrial fission. *(inferred — UniProt P52306)*
6. Because `RAP1GDS1` is **highly expressed in brain** (abstract, PMID 32431071), these defects **lead to impaired neurodevelopment** — plausibly affecting neuronal migration/maturation and myelination (delayed CNS myelination observed in some patients). *(mechanistic link inferred; the authors explicitly state the mechanism "still needs investigation")*
7. The neurodevelopmental disruption **manifests as** global developmental delay, intellectual disability, speech delay, hypotonia, and (variably) seizures, stereotypy and regression. *(clinical observation — PMID 32431071; 33875846)*

**Branch point:** Rho-GTPase dysregulation plausibly branches into (a) a **neuronal/CNS-developmental arm** (delay, ID, myelination) and (b) a **musculoskeletal/connective arm** (hypotonia, joint laxity, clubfoot). Both are inferred, not experimentally dissected.

**Molecular pathways:** Small-GTPase signaling — Rho family (RhoA/B/C, Rac1), Ras family (KRAS), Rap1 (GO:0007264 small GTPase-mediated signal transduction; GO:0051056 regulation of small GTPase-mediated signal transduction). SmgGDS is an atypical GEF (GO:0005085 guanyl-nucleotide exchange factor activity) and a **prenylation chaperone** for CaaX-box GTPases (UniProt FUNCTION comment: GEF for Rho-family GTPases; chaperones processing/trafficking of small GTPases bearing a C-terminal polybasic region).

**Cellular/subcellular processes & localization:** SmgGDS acts in the **cytoplasm/cytosol (GO:0005737 / GO:0005829), nucleus (GO:0005634), endoplasmic reticulum (GO:0005783), and mitochondrion (GO:0005739)** (UniProt P52306, IDA evidence). Reported processes include CAAX-box protein maturation (GO:0080120), protein localization to nucleus (GO:0034504), regulation of mitochondrion organization (GO:0010821), negative regulation of ER Ca²⁺ (GO:0032471) and positive regulation of mitochondrial Ca²⁺ (GO:0051561). Two functionally distinct isoforms exist — **SmgGDS-607 (isoform 1)** acts on unprenylated RhoA (favoring geranylgeranylation) and **SmgGDS-558 (isoform 2)** on prenylated RhoA/RhoC and escorts Rac1 to the nucleus (UniProt P52306).

**Protein structure:** 607-aa armadillo-repeat protein with **five ARM repeats** (residues ~89–519), a nuclear export signal (4–13), a region critical for catalytic activity (379–428), and a polybasic-binding region (239–255) (UniProt P52306). Exon-13 skipping is predicted to delete an armadillo motif, disrupting the ARM-repeat superhelix that mediates GTPase binding.

**Metabolic / immune / omics / single-cell / CRISPR data:** **None published for this disease** (gaps). No transcriptomic, proteomic, metabolomic, lipidomic, single-cell, spatial, or functional-screen studies specific to Alfadhel syndrome were retrieved.

*Ontology suggestions:* GO:0005085, GO:0007264, GO:0051056, GO:0042552 (myelination), GO:0015031 (protein transport); cellular component GO:0005737/GO:0005829/GO:0005634/GO:0005783/GO:0005739; cell types CL:0000540 (neuron), CL:0000128 (oligodendrocyte).

---

## 7. Anatomical Structures Affected

- **Primary organ/system — central nervous system / brain** (UBERON:0000955 brain; UBERON:0001017 central nervous system): the dominant involvement is neurodevelopmental (global delay, ID, speech delay, hypotonia, seizures, delayed myelination). High brain expression of RAP1GDS1 is emphasized (PMID 32431071).
- **Musculoskeletal system:** hypotonia, joint hypermobility, clubfoot (talipes equinovarus), short stature.
- **Craniofacial structures:** characteristic dysmorphism (triangular face, bulbous nose, short/smooth philtrum, retrognathia, low-set ears, arched eyebrows, hypertelorism).
- **Secondary/variable involvement:** genitourinary (horseshoe kidney, cryptorchidism), cardiac (heart murmur in patient 24), ear (otitis media).
- **Tissue/cell level:** affected cell populations are inferred, not directly demonstrated — principally **neurons (CL:0000540)** and, given myelination delay, **oligodendrocytes (CL:0000128)**. No histopathology/biopsy data exist.
- **Subcellular compartments** (from SmgGDS biology, inferred): cytosol (GO:0005829), nucleus (GO:0005634), ER (GO:0005783), mitochondrion (GO:0005739).
- **Lateralization:** manifestations (clubfeet, hypotonia, dysmorphism) are **bilateral/symmetric**.

---

## 8. Temporal Development

- **Onset:** congenital-to-infantile. Clubfeet and horseshoe kidney present at/before birth; motor delay recognized at **6–9 months**; pregnancy/delivery and birth parameters were normal in the original 4 patients (PMID 32431071).
- **Onset pattern:** insidious/chronic (developmental), with one patient showing later **developmental regression** (HP:0002376) and another developing **seizures at age 10**.
- **Progression:** generally a **static (non-degenerative) developmental disorder**; axial hypotonia even improved with age in several patients. Disease course appears **chronic/lifelong** (the oldest reported patient was 27).
- **Stages / rate / remission / critical periods:** no formal staging, progression-rate, or remission data; no defined therapeutic window published (gaps).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (HP:0000007). All affected individuals were homozygotes, parents consanguineous carriers (PMID 32431071; 33875846).
- **Penetrance / expressivity:** Appears complete in reported homozygotes; **expressivity is variable** (differences in growth, seizures, clubfoot, regression between families). Formal penetrance estimates not established.
- **Consanguinity:** **Central** — all families consanguineous (first-cousin unions documented).
- **Founder effect:** The recurrent `c.1444-1G>A` allele appears in multiple apparently unrelated families and "cosegregates in two unrelated families" (PMID 33875846), consistent with a possible founder allele in the Arabian Peninsula, though not formally proven. It was absent from ~2,000 in-house Saudi exomes (PMID 32431071), i.e. very rare even locally.
- **Carrier frequency:** Not established (gap).
- **Epidemiology (prevalence/incidence):** **No formal estimates.** The disorder is ultra-rare; OMIM's clinical synopsis (curated Dec 2023) reflects roughly **six reported patients**, with the published literature comprising Asiri 2020 (4 patients, 2 Saudi families) and Bertoli-Avella 2021 (patients 22–25). No Orphanet prevalence class, GBD, or registry data exist.
- **Population demographics:** All molecularly confirmed patients reported to date are from **consanguineous (Saudi/Arabian Peninsula) backgrounds**; this likely reflects ascertainment and consanguinity rather than a true population restriction. **Sex ratio:** the original 4 were male; subsequent patients include both sexes — no reliable ratio. **Geographic distribution:** concentrated in the Middle East in current reports.

*Ontology:* HP:0000007 (Autosomal recessive inheritance); NCBITaxon:9606 (Homo sapiens).

---

## 10. Diagnostics

- **Primary diagnostic modality — genomic sequencing.** The disease was discovered by **whole-genome sequencing** (CENTOGENE, HiSeqX, ~30× , GRCh37) with **Sanger confirmation and family segregation** (PMID 32431071); the 2021 patients were identified by **exome/genome sequencing with data-repository matching** (PMID 33875846). **WES, WGS, or a neurodevelopmental/intellectual-disability gene panel including RAP1GDS1** is the appropriate approach; **single-gene testing** is reasonable where the recurrent `c.1444-1G>A` founder allele is suspected.
- **Supporting molecular/RNA diagnostics:** **RT-PCR / RNA studies** demonstrating exon-13 skipping and reduced RAP1GDS1 transcript provide functional confirmation of the splice variant (PMID 32431071; 33875846) — a useful adjunct for splice-variant interpretation.
- **Neuroimaging:** brain MRI is variable — reported **normal** in original patient IV-9, but **delayed CNS myelination** (HP:0002188) in others; MRI is used to characterize, not diagnose.
- **Other tests:** metabolic workup was **normal** (useful to exclude metabolic mimics); EEG where seizures occur; renal imaging may reveal horseshoe kidney.
- **Clinical diagnostic criteria:** none formally established (new disease). Diagnosis rests on compatible phenotype + biallelic pathogenic RAP1GDS1 variants.
- **Differential diagnosis:** other autosomal recessive syndromic intellectual-disability/hypotonia disorders of consanguineous populations (e.g., other GEF/GTPase-pathway NDDs). Distinguishing feature is the specific RAP1GDS1 genotype; the paper contextualized it against other Rho-GTPase-regulator NDD genes (e.g., ARHGEF2, RAC1, ARHGAP15 cited in discussion). CMA/karyotype/FISH/mtDNA/repeat-expansion testing are **not specifically indicated** (the cause is a small sequence variant).
- **Omics/liquid-biopsy diagnostics:** not applicable/none published.
- **Screening:** **cascade carrier testing** within affected consanguineous families is the practical screening tool; no newborn or population screening exists.

---

## 11. Outcome / Prognosis

**No formal survival, mortality, morbidity, or validated quality-of-life/prognostic data exist** (the cohort is too small and too recently described). What can be stated from case descriptions:
- The disorder is **non-lethal and apparently non-progressive** in most patients; the oldest reported individual was a **27-year-old** living with intellectual disability, seizures (partially controlled), and short stature (PMID 32431071).
- **Morbidity** derives from lifelong intellectual disability, speech impairment, motor/hypotonia issues, and in subsets seizures, behavioral disturbance (aggression/self-injury), clubfoot and short stature.
- **Prognostic factors / biomarkers:** none identified (gap). Hypotonia improved with age in several patients, a modestly favorable natural-history observation.

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy, and no clinical trials** (no NCT identifiers found). Management is **entirely symptomatic/supportive and multidisciplinary**, inferred from the reported interventions:
- **Antiseizure medication:** **valproic acid** gave partial seizure control in patient IV-4 (PMID 32431071). *(CHEBI:39867 valproic acid; NCIT:C29536 Valproic Acid.)*
- **Orthopedic management:** conventional treatment of **clubfeet** (bilateral talipes equinovarus) (PMID 32431071).
- **Developmental/rehabilitative therapies** (standard of care for global developmental delay/ID): physical therapy (**NCIT:C15302 Physical Therapy**), occupational therapy, and speech–language therapy (**NCIT:C159273 Speech Language Therapy**).
- **Behavioral support** for aggression/self-injury; special education (one patient attended learning-disability classes).
- **Pharmacogenomics, gene/cell/RNA/targeted/immuno-therapies, personalized medicine:** **none** (gaps; not applicable at present). As a loss-of-function recessive disorder, it is conceptually a candidate for future gene-replacement approaches, but nothing has been published.

---

## 13. Prevention

- **Primary prevention:** **genetic counseling** for consanguineous families; **carrier/cascade testing** for the familial RAP1GDS1 variant; options including **prenatal diagnosis** and **preimplantation genetic testing** for known-variant families. These follow standard recessive-disease genetics (no AFDL-specific guideline exists).
- **Public-health angle:** consanguinity-related counseling programs in populations where the founder allele circulates could reduce recurrence.
- **Secondary prevention:** early developmental intervention and seizure surveillance once diagnosed.
- **Immunization / behavioral / environmental / prophylaxis:** not applicable (no environmental or infectious component). No data beyond the above (gaps).

---

## 14. Other Species / Natural Disease

- **Orthologs (confirmed this session):** mouse **Rap1gds1** (MGI:2385189; NCBITaxon:10090 *Mus musculus*) and zebrafish **rap1gds1** (ZFIN ZDB-GENE-101230-2; NCBITaxon:7955 *Danio rerio*); human gene via Alliance of Genome Resources HGNC:9859. The gene is evolutionarily conserved across vertebrates (and has a bovine ortholog, NCBI Gene 282516).
- **Naturally occurring disease in animals (OMIA), breeds (VBO), veterinary relevance, comparative pathology, zoonosis:** **No naturally occurring RAP1GDS1/Alfadhel-equivalent disease in other species was retrieved** (gaps). No zoonotic or cross-species transmission applies (non-infectious genetic disease).

*Ontology:* NCBITaxon:9606, NCBITaxon:10090, NCBITaxon:7955.

---

## 15. Model Organisms

**No published disease model of Alfadhel syndrome exists** (no RAP1GDS1 knockout/knock-in neurodevelopmental model reported in either primary paper; Asiri et al. explicitly state the mechanism "still needs investigation" and that "further functional studies are required"). 

- **Available resources that could support modeling** (not yet applied to this disease): mouse ortholog *Rap1gds1* (MGI:2385189) and zebrafish *rap1gds1* (ZFIN ZDB-GENE-101230-2) are tractable systems; patient fibroblast/iPSC models were **not** generated because families declined further sampling (PMID 32431071).
- **Phenotype recapitulation, model limitations, functional applications:** **not available** (gaps).

---

## Summary of Evidence Gaps (explicitly not available for this disease)
No formal epidemiology (prevalence/incidence), no survival/prognostic statistics, no validated QoL measures, no environmental/lifestyle/infectious factors, no modifier genes or epigenetic data, no disease-specific omics/single-cell studies, no animal or cellular disease models, no clinical trials or disease-modifying therapy, and no Orphanet/ICD/dedicated-MeSH identifiers. These reflect the disease's very recent description (2020) and tiny reported cohort (~6–8 individuals), not omissions in this search.

---

## Sources
- Asiri A, et al. "Mutated RAP1GDS1 causes a new syndrome of dysmorphic feature, intellectual disability & speech delay." *Ann Clin Transl Neurol.* 2020;7(6):956–964. PMID 32431071. [PMC7318102](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7318102/) · [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/acn3.51059) (full text read via [EBI Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7318102/fullTextXML))
- Bertoli-Avella AM, et al. "Combining exome/genome sequencing with data repository analysis reveals novel gene–disease associations…" *Genet Med.* 2021;23(8):1551–1568. PMID 33875846. [PMC8354858](https://pmc.ncbi.nlm.nih.gov/articles/PMC8354858/) · [Nature](https://www.nature.com/articles/s41436-021-01159-0) (full text read via [EBI Europe PMC REST](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8354858/fullTextXML))
- NCBI MedGen — Alfadhel syndrome, Concept ID [C5882735](https://www.ncbi.nlm.nih.gov/medgen/C5882735)
- UniProt / EBI Proteins API — [P52306 (SmgGDS / RAP1GDS1)](https://www.ebi.ac.uk/proteins/api/proteins/P52306)
- OMIM — [#620655 Alfadhel syndrome](https://www.omim.org/entry/620655); [*179502 RAP1GDS1](https://omim.org/entry/179502) (via search snippets; omim.org direct fetch blocked)
- Alliance of Genome Resources — [RAP1GDS1 (HGNC:9859)](https://www.alliancegenome.org/gene/HGNC:9859)
- EBI Ontology Lookup Service (OLS4) — MONDO:0958001; HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon term verifications
- MGI mouse ortholog [MGI:2385189](https://www.informatics.jax.org/marker/MGI:2385189); ZFIN zebrafish [ZDB-GENE-101230-2](https://zfin.org/ZDB-GENE-101230-2)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 5 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1038/s41436-021-01159-0` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:32431071`: "a new syndrome of dysmorphic feature, intellectual disability & speech delay"
  - closest text in source: "28 In light of the data presented above, the affected individuals in our study, exhibiting features, such as intellectual disability and speech delay were subjected to WGS using standard methods"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 54 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 10 |
| Terms named correctly | 9 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000007` (2 mentions) - the report calls it "Autosomal recessive", "Inheritance pattern:** **Autosomal recessive", "Autosomal recessive inheritance"; HP calls it **Autosomal recessive inheritance**

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:9859` - called "Supporting index pages: Alliance of Genome Resources", "RAP1GDS1"
- `HP:0000007` - called "Autosomal recessive", "Inheritance pattern:** **Autosomal recessive", "Autosomal recessive inheritance"
- `MGI:2385189` - called "Rap1gds1", "MGI mouse ortholog"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `MEDGEN:1845825` (1 mention)
- `OMIM:620655` (1 mention)
- `UMLS:C5882735` (1 mention), reported as "OLS4"
- `MGI:2385189` (5 mentions), reported as "Rap1gds1", "MGI mouse ortholog"

54 of 59 terms resolved to a current term; the rest could not be looked up either way.