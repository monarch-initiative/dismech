---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T17:04:53.070499'
end_time: '2026-12-05T17:10:57.189542'
duration_seconds: 364.12
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Celia's Encephalopathy
  mondo_id: MONDO:0014402
  category: Mendelian
  causal_genes: BSCL2
  omim_id: OMIM:615924
  synonyms: severe neurodegenerative syndrome due to BSCL2 deficiency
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
  web_search_requests: 12
  num_turns: 21
  total_cost_usd: 1.180221995
  session_id: 9e09d8b1-be55-4252-a4ac-04f7667a455d
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 29
  assistant_text_blocks: 3
citation_count: 19
reference_validation:
  total_references: 32
  verified: 32
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 6
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:27391332
  - PMID:26282322
  - PMID:23564749
  quotes_not_checkable: 1
  relevance_assessed: 32
  on_topic: 25
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_mismatched: 1
  mislabelled_terms:
  - term_id: MONDO:0014402
    reported_labels:
    - MONDO
    ontology_label: severe neurodegenerative syndrome with lipodystrophy
  unresolvable_prefixes:
  - HSA
  - ORPHA
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Celia's Encephalopathy
- **MONDO ID:** MONDO:0014402 (if available)
- **Causal gene(s):** BSCL2
- **OMIM:** OMIM:615924
- **Synonyms:** severe neurodegenerative syndrome due to BSCL2 deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Celia's Encephalopathy** covering all of the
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

Collecting core sources (OMIM, 2021 review, mouse model); fetching full texts now.

## Report: Celia's encephalopathy review (J Clin Med 2021;10(7):1435)

**Access:** The MDPI page (https://www.mdpi.com/2077-0383/10/7/1435/htm) returned HTTP 403, a permanent failure, so I did not retry it. I used Europe PMC instead: the search endpoint for the metadata and abstract, then the full-text XML for PMC8037292 (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8037292/fullTextXML). The full-text read was partial. Roughly characters 40k to 140k of the body and the last ~65k of the reference list were available only as a model-extracted summary, so the clinical and mechanistic details below are less reliable than the metadata. The source is non-preapproved, so quotes are limited to 125 characters.

**Identifiers and authors**
- PMID 33916074; PMCID PMC8037292; DOI 10.3390/jcm10071435. Open access, CC BY.
- Title: "Celia's Encephalopathy (BSCL2-Gene-Related): Current Understanding." Review article, J Clin Med, 2021 Apr, vol 10, issue 7, article 1435. Received 2021 Feb 14, accepted 2021 Mar 27.
- Authors: Sánchez-Iglesias S, Fernández-Pombo A, Cobelo-Gómez S, Hermida-Ameijeiras Á, Alarcón-Martínez H, Domingo-Jiménez R, Ruíz Riquelme AI, Requena JR, Araújo-Vilar D. Affiliations: University of Santiago de Compostela; Hospital Virgen de la Arrixaca (Madrid); DZNE (Tübingen).

**Abstract (paraphrased; the full text is not reproduced under the 125-character limit)**
The abstract says BSCL2 variants can cause generalized congenital lipodystrophy type 2, upper/lower motor neuron disease, or progressive encephalopathy with a poor childhood prognosis. Celia's encephalopathy, with or without generalized lipodystrophy, is caused by c.985C>T. The authors describe a short quote: "This cytosine to thymine transition creates a cryptic splicing zone that leads to intronization of exon 7" (about 105 characters). This produces Celia seipin, and they propose its accumulation in the ER and neuronal nuclei as the pathogenic mechanism. Most other variants associated with lipodystrophy or epileptic encephalopathy also appear to cause loss of exon 7.

**Patients, variants, and countries (model summary of Table 1, not verbatim)**
- About 23 patients, from 8 countries: Spain (9), Italy (6), USA (2), Taiwan (2), Brazil, Iran, China, France (1 each). The text gives no explicit total.
- c.985C>T: homozygous in several patients, and compound heterozygous with c.507_511del, c.538G>T, or c.1004A>C. The summary calls the first nine cases the "9 known cases to date" for this variant.
- c.974dupG (also listed as 782dupG, 783insG): homozygous in five patients. Compound heterozygous with c.1015C>T, c.1020_1021delAA, or c.757G>T. One heterozygous case (reported as 1126insG).
- Other variants: c.1048C>T (homozygous sisters); c.1076dupC (homozygous, one patient); c.566T>A (p.Met189Lys, missense, heterozygous de novo, likely germline mosaicism, in two siblings).
- Parents of affected children are described as asymptomatic heterozygous carriers.

**Clinical features (summary, no percentages given)**
- Classic course: normal birth, feeding problems and weight loss in the first month, language delay, then regression from about age 3 to 5.
- Later: gait disturbance, falls, speech loss, spasticity, myoclonus, refractory tonic-clonic seizures, dysphagia, PEG feeding.
- Age at onset is not tabulated. Some cases, the Opri et al. series, began at 4 to 5 years with absence seizures and myoclonus.
- Generalized lipodystrophy: present in about 18 of 23 patients (summary). Hypertriglyceridemia and hepatic steatosis are common. Other reported features include hypertransaminasemia, hypertrophic cardiomyopathy (one case), acanthosis nigricans, glucose intolerance or diabetes, and hyperinsulinemia.
- Leptin is described as "severely hypoleptinemic," with no values given.

**MRI, EEG, neuropathology (summary)**
- Consistent caudate involvement: caudate atrophy on MRI, and post-mortem caudate and putamen neuronal loss with astrogliosis.
- Ubiquitin-positive intranuclear inclusions in neurons, later identified as seipin macroaggregates.
- PET showed parietal and occipital hypometabolism in one patient.
- Two patients had unremarkable imaging. One post-mortem case without nuclear inclusions showed microglial activation.
- EEG findings are not reported in the portion I could read.

**Age at death (summary)**
- Deaths reported at ages from under 1 to 28 years. Most occurred between about 6 and 11. Causes listed: status epilepticus, or pneumonia and respiratory sepsis secondary to neurodegeneration. The exact list is not reliable from the summary alone.

**Metabolic findings**
Summarized above. Diet (low fat, low simple carbohydrate) improved triglycerides and steatosis in reported cases.

**Molecular mechanism (summary, partly inferred)**
- c.985C>T creates a cryptic splice change that skips exon 7. This yields a seipin lacking the second transmembrane domain, so the protein ends up in the ER lumen.
- The authors propose neurotoxic gain of function for the neurological phenotype, and loss of function for CGL2.
- Nuclear seipin aggregates (ref 34, Ruiz-Riquelme et al. 2015) and ER stress on overexpression are described.
- A heterozygote-protection hypothesis (wild-type seipin sequesters the mutant) is proposed.
- The peroxisome link (reduced seipin and absent PEX16 in one hypothalamus sample) is described as unconfirmed.
- The summary does not confirm exon numbering, length, or NMD claims for the other variants.

**Treatments and outcomes (summary)**
- Diet: low fat, low simple carbohydrate.
- Antiseizure medication: seizures often refractory. ACTH had "without much success"; ketogenic diet showed no apparent benefit; vagus nerve stimulation gave a temporary improvement.
- Metreleptin plus omega-3: one patient treated from 2012 (slowed decline, fewer seizures; walks with support at 11.5 years). Fenofibrate and pioglitazone were added in 2018 and were well tolerated.
- Another patient received metreleptin and fish oil from 6 months and was doing well at 4.5 years.
- Pedicelli et al. (ref 90) reported one year of metreleptin reducing seizures in an 11-year-old boy homozygous for c.1076dupC.
- The authors say evidence is limited to case reports with no controlled data.

**Proposed therapies:** metreleptin, omega-3 fatty acids, PPAR agonists (fenofibrate, pioglitazone, not tested for PELD), dietary management, vagus nerve stimulation, and multidisciplinary care.

**Carrier frequency and founder effect:** not stated in the portions I could read.

**Reference list**
- Verbatim from the reference tail: ref 34, Ruiz-Riquelme A, et al. "Larger aggregates of mutant seipin in Celia's Encephalopathy, a new protein misfolding neurodegenerative disease." Neurobiol Dis 2015;83:44–53. PMID 26282322.
- From the summary, with PMIDs as listed (not verified in verbatim text):
  - Ref 1: Guillen-Navarro E, et al. (2013), J Med Genet, PMID 23564749 (first description by this group, Celia's encephalopathy).
  - Ref 2: Magre J, et al. (2001), Nat Genet, PMID 11479539 (BSCL2 identified; not verified).
  - Ref 3: Sánchez-Iglesias S, et al. (2019), Neuroscience, PMID 30447390 (brain expression and peroxisome genes).
  - Ref 58: Poisson A, et al. (2019), Biol Psychiatry, PMID 30150100.
  - Ref 59: Opri R, et al. (2016), Seizure, PMID 27632409.
  - Ref 60: Sánchez-Iglesias S, et al. (2019), Neurogenetics, PMID 30903322 (c.974dupG).
  - Ref 61: Ferranti S, et al. (2020), Neurol Sci, PMID 32440981.
  - Ref 68: Windpassinger C, et al. (2004), Nat Genet, PMID 14981520 (heterozygous BSCL2 missense in motor neuropathy).
  - Ref 69: Fernandez-Marmiesse A, et al. (2019), Seizure, PMID 31369919 (de novo heterozygous BSCL2 variant in siblings).
  - Ref 74: Ito D, Suzuki N (2007), Ann Neurol, PMID 17387721 (motor neuron disease mechanism).
  - Ref 78: Brown RJ, et al. (2018), Endocrine, PMID 29644599 (metreleptin long-term).
  - Ref 79: Akinci B, et al. (2019), J Clin Endocrinol Metab, PMID 31314093.
  - Ref 80: Lima JG, et al. (2018), PLoS ONE, PMID 29883474.
  - Ref 89: Serino D, et al. (2019), Epileptic Disord, PMID 30767895.
  - Ref 90: Pedicelli S, et al. (2020), Ital J Pediatr, PMID 33099310 (metreleptin in PELD).
  - Ref 94: Araujo-Vilar D, et al. (2018), Eur J Hum Genet, PMID 29367704.
  - Ref 106: Sánchez-Iglesias S, et al. (2016), PLoS ONE, PMID 27391332 (skipped BSCL2 transcript).

The summary's PMIDs and titles for refs 58 to 106 should be checked against PubMed before use.

# Celia's Encephalopathy (Progressive Encephalopathy With or Without Lipodystrophy, PELD): Research Report

**Scope.** This report covers the disease defined by OMIM #615924, caused by biallelic (two-copy) variants in **BSCL2**, the gene that encodes the protein seipin. BSCL2 is NCBI Gene 26580 (KEGG HSA:26580). I did not retrieve the MONDO record, so the mapping MONDO:0014402 is taken from the request and has not been checked.

**How the sources were gathered.** PubMed and PMC pages blocked automated access with a CAPTCHA, so most details come from Europe PMC metadata, publisher pages and database mirrors. Several full texts could only be read in part, and those spots are marked "(partial-text summary)". Quotes are taken from abstracts or indexed snippets. I did not retrieve any ontology IDs (HPO, GO, CL, UBERON, NCIT, CHEBI) in this session. Terms are therefore given as labels only, and their IDs should be added after looking them up.

---

## 1. Disease information

**What it is.** Celia's encephalopathy is a rare, autosomal recessive brain disease of childhood. It causes developmental regression of motor and cognitive skills in the first years of life and often leads to death in the first decade. Patients can have little fat loss, typical generalized lipodystrophy (loss of body fat), or something in between, which is why the formal name says "with or without lipodystrophy" (OMIM #615924, [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/615924)).

The disease was first described in 2013 in 6 children from 4 unrelated families in Murcia, Spain. The authors concluded that "exon 7 skipping in the BSCL2 gene due to the c.985C>T mutation is responsible for a novel early onset, fatal neurodegenerative syndrome involving cerebral cortex and basal ganglia" (Guillén-Navarro et al., *J Med Genet* 2013;50:401–9, **PMID 23564749**, DOI 10.1136/jmedgenet-2013-101525).

**Identifiers**

| System | ID | Source |
|---|---|---|
| OMIM | #615924 (PELD) | OMIM mirror |
| Orphanet | ORPHA:363400 | OMIM, MedGen, GARD |
| ICD-11 | 8E47, "Encephalopathy, not elsewhere classified" | [KEGG H03121](https://www.kegg.jp/entry/H03121) |
| KEGG DISEASE | H03121 | KEGG |
| MedGen / GTR | 863137 / C4014700 ("Severe neurodegenerative syndrome with lipodystrophy") | [MedGen](https://https.ncbi.nlm.nih.gov/medgen/863137), [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C4014700) |
| MONDO | MONDO:0014402 | From the request; not checked |
| ICD-10, MeSH | No specific code found | — |

**Synonyms.** Celia's encephalopathy (CE); PELD; progressive encephalopathy with or without lipodystrophy; severe neurodegenerative syndrome with lipodystrophy; severe neurodegenerative syndrome due to BSCL2 deficiency.

**Where the evidence comes from.** Almost everything known comes from individual case reports and small case series, which are then aggregated in OMIM, Orphanet and reviews. There are no registry or EHR cohorts.

---

## 2. Etiology

**Cause.** The disease is genetic and Mendelian. It is caused by homozygous or compound heterozygous BSCL2 variants that make the cell skip **exon 7** when it splices the BSCL2 RNA. The result is an abnormal protein called "Celia seipin."

The 2021 review describes the founding variant this way: "This cytosine to thymine transition creates a cryptic splicing zone that leads to intronization of exon 7." It adds that most other variants linked to lipodystrophy with epileptic encephalopathy also appear to cause loss of exon 7 (Sánchez-Iglesias et al., *J Clin Med* 2021;10:1435, **PMID 33916074**).

**Genetic risk factors**
- **c.985C>T** is the founding Spanish variant. Its predicted effect is p.(Arg329Ter), but in practice exon 7 is skipped and the protein becomes the truncated **p.(Tyr289Leufs\*64)** ([Frontiers 2025 case report, PMID 40092559](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2025.1528563/full)).
- **c.974dupG** (also written c.782dupG or c.783insG) was shown to "lead[] to the skipping of exon 7 of the BSCL2 gene." The authors describe it as a variant of Celia's encephalopathy "with variable phenotypic expression" (Sánchez-Iglesias et al., *Neurogenetics* 2019;20:73–82, **PMID 30903322**).
- No susceptibility loci from genome-wide association studies and no confirmed modifier genes have been reported.

**Environmental risk factors.** None are known.

**Protective factors.**
- **Heterozygous parents.** Parents who carry one copy are asymptomatic. The 2021 review proposes that normal seipin may sequester the mutant protein, which would protect carriers (PMID 33916074, partial-text summary). This is a hypothesis.
- **Unsaturated fatty acids.** In cultured fat-precursor cells (preadipocytes) from a homozygous c.985C>T patient, unsaturated fatty acids "significantly reduced expression of the BSCL2 transcript without exon 7, by 34 to 63%" (Sánchez-Iglesias et al., *PLoS ONE* 2016, DOI 10.1371/journal.pone.0158874; the PMID 27391332 comes from the review's reference list and is unverified). The authors concluded that Celia seipin expression "can be altered by exogenous factors such as fatty acids." This is in vitro evidence only.

**Gene–environment interaction.** The fatty-acid effect above is the only reported example. It is the rationale for the omega-3 dietary approach described in Section 12. Nothing relevant was found in CTD or other gene–environment databases.

---

## 3. Phenotypes

No study gives percentage frequencies. The counts below come from the 2021 review's patient table of about 23 patients (PMID 33916074, partial-text summary) and from case reports.

| Phenotype | Type | Onset and course | Frequency | Suggested HPO label | Evidence |
|---|---|---|---|---|---|
| Developmental (psychomotor) regression | Sign | Ages 2–5; progressive | Universal, a defining feature | Developmental regression | OMIM; PMID 23564749 |
| Language delay, then loss of speech | Sign | Early childhood | Common | Delayed speech and language development; Loss of speech | OMIM; PMID 33916074 |
| Intellectual disability or cognitive decline | Sign | Childhood; progressive | Universal | Intellectual disability; Cognitive decline (dementia) | PMID 40092559 |
| Seizures (tonic-clonic, absence, myoclonic), often refractory, with status epilepticus | Sign | Ages 3–9 | Very common | Seizure; Myoclonus; Status epilepticus | PMIDs 27632409, 40092559 |
| Progressive myoclonus epilepsy | Sign | About ages 4–5 in the Opri series | Subset of patients | Progressive myoclonus epilepsy | PMID 27632409 |
| Ataxia, gait disturbance, falls | Sign | Childhood | Common | Ataxia; Gait disturbance | OMIM; PMID 40092559 |
| Spasticity, hyperreflexia, tetraparesis | Sign | Late stage | Common | Spasticity; Hyperreflexia; Spastic tetraparesis | OMIM |
| Tremor, dystonia, dysarthria | Sign | Late stage | Frequent | Tremor; Dystonia; Dysarthria | OMIM; PMID 40092559 |
| Dysphagia needing a feeding tube (PEG) | Sign | Advanced stage | Common in advanced disease | Dysphagia; Feeding difficulties | PMID 33916074 |
| Hyperactivity | Behavioral | Childhood | Some patients | Hyperactivity | OMIM |
| Generalized lipodystrophy | Physical | Infancy | About 18 of 23 patients | Generalized lipodystrophy | PMID 33916074 |
| Hypertriglyceridemia, hepatic steatosis, hepatomegaly, raised liver enzymes | Lab / sign | Childhood | Common | Hypertriglyceridemia; Hepatic steatosis; Hepatomegaly; Elevated circulating hepatic transaminase concentration | PMIDs 33916074, 40092559 |
| Very low leptin, insulin resistance, acanthosis nigricans, glucose intolerance or diabetes | Lab / sign | Childhood | Subset | Hypoleptinemia; Insulin resistance; Acanthosis nigricans | PMIDs 33916074, 33099310 |
| Hypertrophic cardiomyopathy | Sign | — | 1 case | Hypertrophic cardiomyopathy | PMID 33916074 |
| Caudate and diffuse brain atrophy on MRI | Imaging | Progressive | Consistent finding | Caudate atrophy; Cerebral atrophy | PMIDs 33916074, 40092559 |
| Precocious puberty, hypercortisolism, splenomegaly | Sign | Childhood | Single c.974dupG case | Precocious puberty; Hypercortisolism; Splenomegaly | PMID 40092559 |

**Quality of life.** No formal measures such as EQ-5D or SF-36 have been published. Qualitatively, the impact is profound: loss of walking and speech, dependence on tube feeding, and refractory epilepsy.

---

## 4. Genetic and molecular information

**Causal gene.** BSCL2 (seipin), OMIM 606158, on chromosome 11q12.3 (NCBI Gene 26580). The HGNC ID was not retrieved. The original OMIM reference for gene identification is Magre et al., *Nat Genet* 2001 (PMID 11479539, taken from the review's reference list).

**Same gene, different diseases.** BSCL2 variants also cause congenital generalized lipodystrophy type 2 (CGL2, OMIM 269700) through loss of function. Heterozygous dominant missense variants cause seipinopathy motor-neuron disease (Windpassinger et al. 2004, PMID 14981520, per the review). The 2021 review attributes the neurological picture in Celia's encephalopathy to a toxic gain of function by Celia seipin, and the lipodystrophy to loss of function (PMID 33916074, partial-text summary).

**Reported variants**

| Variant | Type | Effect | Genotypes reported |
|---|---|---|---|
| c.985C>T, p.(Arg329Ter) → p.(Tyr289Leufs\*64); OMIM allelic variant 606158.0017 | Nonsense, creates a cryptic splice site | Exon 7 skipped | Homozygous; compound heterozygous with c.507_511del, c.538G>T or c.1004A>C |
| c.974dupG, p.(Ile326HisfsTer12) | Frameshift, splicing effect | Exon 7 skipped (PMID 30903322) | Homozygous (≥5 patients); compound heterozygous with c.1015C>T, c.1020_1021delAA or c.757G>T |
| c.1048C>T | Nonsense | — | Homozygous (sisters) |
| c.1076dupC | Frameshift | — | Homozygous (Italian boy, PMID 33099310, per the review) |
| c.566T>A, p.(Met189Lys) | Missense, de novo heterozygous | — | Two siblings, which suggests germline mosaicism in a parent; presentation was developmental and epileptic encephalopathy (Fernández-Marmiesse et al., *Seizure* 2019, **PMID 31369919**) |

Sources for the variant list: PMID 33916074 (partial-text summary); [Frontiers 2025](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2025.1528563/full).

The 2025 review table counts 24 patients: 12 homozygous, 9 compound heterozygous and 3 heterozygous (PMID 40092559). The c.974dupG variant in the 2025 case was classified **Pathogenic under ACMG criteria**. ClinVar classifications and gnomAD allele frequencies were not retrieved.

**Origin.** All reported variants are germline. No somatic involvement is known.

**Modifiers.** None identified. Severity differs by variant: "individuals with c.974dupG mutation exhibit delayed disease progression and extended survival compared to c.985C>T mutation carriers" (PMID 40092559).

**Epigenetics and chromosomal abnormalities.** No data. Not applicable.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Diet acts as a modifier of the metabolic features and possibly of transcript expression (Sections 2 and 12).

---

## 6. Mechanism and pathophysiology

### Causal chain
1. **Biallelic BSCL2 variant** (c.985C>T, c.974dupG and others) **leads to** a cryptic splice signal or splicing disruption around exon 7. This is shown directly by splicing and cDNA analysis (PMIDs 23564749, 30903322).
2. **This results in** exon 7 being skipped and more of the BSCL2-201 transcript (the one lacking exon 7) being made. This was measured by qPCR in patient fibroblasts and white blood cells (PMID 30903322).
3. **The transcript is translated into** Celia seipin, p.(Tyr289Leufs\*64), which has a new C-terminal end and lacks the second transmembrane domain. The 2021 review argues this places the protein in the ER lumen instead of the ER membrane (PMID 33916074). The topology is inferred.
4. **Celia seipin misfolds and forms abnormally large aggregates.** The authors report that mutant seipin forms much larger aggregates than normal seipin, pointing to impaired oligomerization. They describe Celia's encephalopathy as "a new protein misfolding neurodegenerative disease" (Ruiz-Riquelme et al., *Neurobiol Dis* 2015;83:44–53, **PMID 26282322**). This is in vitro work.
5. **Two branches follow.**
   - **5a (neurons).** Aggregates accumulate in the ER and in neuronal nuclei. Ubiquitin-positive intranuclear inclusions containing mutant seipin were found in a homozygous patient's brain (PMID 26282322). These **are proposed to cause** ER stress and activation of the unfolded protein response (UPR), and then apoptosis. The 2016 paper states: "we have proposed a toxic gain of function mechanism, so that Celia seipin accumulation in the ER of neurons might induce the unfolded protein response (UPR)…" (PLoS ONE 2016). The ER stress link is partly inferred.
   - **5b (fat tissue).** Loss of normal seipin function in lipid-droplet formation and adipocyte maturation **leads to** generalized lipodystrophy and very low leptin. Celia seipin "may play an underappreciated role in adipocyte maturation but not in senescence" (PLoS ONE 2016). The lipodystrophy then **leads to** high triglycerides, fatty liver and insulin resistance. The mouse model shows MASLD (metabolic-associated fatty liver disease) with dysregulated FGF21 (Cobelo-Gómez et al., *Int J Mol Sci* 2025;26:12037, **PMID 41465464**).
6. **Possible modifying step.** In postmortem brain tissue, the authors reported reduced seipin and absent PEX16, raising a possible peroxisome-biogenesis and oxidative-stress defect (Sánchez-Iglesias et al., *Neuroscience* 2019;396, **PMID 30447390**). The review calls this unconfirmed.
7. **Neuronal loss and astrogliosis** in the caudate, putamen and cerebral cortex follow. This is shown postmortem: "severe neurone loss, astrogliosis and intranuclear changes in the brain" (PMID 23564749). One case showed microglial activation without inclusions. In mice, Purkinje cells are lost in patches and brain glucose uptake falls (PMID 37717662).
8. **This results in** regression, refractory epilepsy and a progressive movement disorder, and then death in childhood.

### Mechanism checklist
- **Pathways.** Lipid-droplet biogenesis and triglyceride storage; ER protein quality control and the UPR (proposed); peroxisome biogenesis (unconfirmed); leptin and FGF21 endocrine signalling.
- **Suggested GO process labels.** Lipid droplet formation; fat cell differentiation; response to endoplasmic reticulum stress; neuron apoptotic process; peroxisome organization.
- **Suggested GO compartment labels.** Endoplasmic reticulum membrane; nucleus (intranuclear inclusion body); lipid droplet.
- **Suggested CL cell-type labels.** Neuron; Purkinje cell; astrocyte (reactive gliosis); microglial cell; fat cell (adipocyte); preadipocyte; hepatocyte.
- **Immune involvement.** Only microglial activation in one autopsy.
- **Omics.** Only targeted qPCR of BSCL2 transcripts has been done. No published transcriptomic, proteomic, metabolomic, single-cell or CRISPR datasets were found.

---

## 7. Anatomical structures affected

- **Primary organ.** Brain: caudate nucleus, putamen and cerebral cortex in humans; cerebellar cortex and Purkinje cells in mice. Bilateral and diffuse, with the caudate most affected (PMIDs 23564749, 33916074, 40092559, 37717662).
- **Secondary organs.** Adipose tissue (lipodystrophy); liver (steatosis, hepatomegaly); heart (one case of hypertrophic cardiomyopathy); spleen (one case).
- **Body systems.** Nervous, endocrine/metabolic, hepatic.
- **Suggested UBERON labels.** Caudate nucleus; putamen; cerebral cortex; cerebellar cortex; adipose tissue; liver.
- **Subcellular.** ER, nucleus (aggregates) and peroxisome (proposed).

---

## 8. Temporal development

- **Onset.** Infancy to early childhood. In the classic course, birth is normal, feeding problems and weight loss appear in the first month, language is delayed, and regression begins at about ages 2–5. With c.974dupG, regression can start as late as age 9 (PMIDs 33916074, 40092559).
- **Course.** Steadily progressive and insidious, with no remissions reported.
- **Stages (informal).**
  1. Developmental delay.
  2. Regression with seizures.
  3. Loss of walking and speech, with dysphagia.
  4. Death.
- **Critical period.** The early preschool years, before regression. The metreleptin cases suggest that treating early may matter (PMID 29367704), but this is unproven.

---

## 9. Inheritance and population

- **Inheritance.** Autosomal recessive (OMIM). The one de novo heterozygous missense family (PMID 31369919) is an exception.
- **Penetrance and expressivity.** Penetrance is apparently complete in biallelic patients. Expressivity varies by variant, with c.974dupG milder than c.985C>T.
- **Germline mosaicism.** Suggested in the de novo c.566T>A sibling pair.
- **Founder effect.** c.985C>T clusters in Murcia, Spain (4 unrelated families, PMID 23564749). No formal haplotype study was retrieved.
- **Prevalence.** Orphanet-derived data says "No data available." For comparison, all lipodystrophies in Spain have an estimated prevalence of about 2.78 per million ([PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12458)).
- **Reported patients.** About 23–24 patients from Spain (9), Italy (6), the USA (2), Taiwan (2), and Brazil, Iran, China and France (1 each) (PMIDs 33916074, 40092559).
- **Consanguinity.** Present in some families but not required; for example, the 2025 Chinese patient's parents were not related.
- **Carrier frequency and sex ratio.** Not reported. Both sexes are affected.

---

## 10. Diagnostics

- **Genetic testing.** Exome sequencing or a lipodystrophy or epilepsy gene panel that includes BSCL2 (PMID 40092559 used WES), then parental segregation. Because the disease variants work through mis-splicing, RNA or cDNA analysis showing exon 7 skipping, or qPCR of the BSCL2-201 transcript in fibroblasts or leukocytes, can confirm pathogenicity (PMID 30903322). CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not relevant.
- **Laboratory tests.** Triglycerides, liver enzymes, leptin (very low), glucose and insulin.
- **Imaging.** MRI shows caudate and diffuse brain atrophy. FDG-PET showed parieto-occipital hypometabolism in one patient, and PET improvement was tracked during metreleptin treatment.
- **EEG.** Slow background with diffuse epileptiform discharges (PMID 40092559).
- **Neuropathology.** Ubiquitin- and seipin-positive intranuclear inclusions, neuronal loss and astrogliosis (PMIDs 23564749, 26282322).
- **Diagnostic criteria.** No formal criteria exist.
- **Differential diagnosis.**
  - CGL2 without neurodegeneration: intellectual disability without regression.
  - Other progressive myoclonus epilepsies and neuronal ceroid lipofuscinoses: no lipodystrophy.
  - CGL1 (AGPAT2): no neurological involvement.
  - Seipinopathy motor-neuron disease: dominant, adult onset.
- **Screening.** No newborn screening. Cascade carrier testing within families.

---

## 11. Outcome and prognosis

- **Survival.** Deaths are reported between under 1 year and 28 years, mostly at ages 6–11 (PMID 33916074, partial-text summary). In the founding series, 5 of 6 children died at ages 6–8 (OMIM summary). The 2025 c.974dupG patient died at 11 years 11 months from status epilepticus.
- **Causes of death.** Status epilepticus; pneumonia or respiratory sepsis secondary to neurodegeneration.
- **Morbidity.** Total dependence in daily life, tube feeding and refractory epilepsy.
- **Prognostic factors.** The variant: c.974dupG gives later onset and longer survival than c.985C>T (PMID 40092559). No other prognostic biomarkers are established.

---

## 12. Treatment

There is no approved disease-specific therapy. All evidence comes from uncontrolled case reports.

- **Metreleptin (recombinant leptin) plus omega-3 PUFA diet** (suggested NCIT labels: Metreleptin; Omega-3 Fatty Acid).
  - One c.985C>T girl started metreleptin at age 3 and omega-3 at age 6. At 7.5 years she was "alive and leads a normal life for her mental age of 30 months." PET showed better glucose uptake in the thalamus, cerebellum and brainstem. The authors described "a clear slowdown in neurological regression." In cell culture, the aberrant transcript fell by 32% (Araújo-Vilar et al., *Eur J Hum Genet* 2018, **PMID 29367704**).
  - Per the 2021 review, she was walking with support at 11.5 years. Fenofibrate and pioglitazone were added in 2018 and were well tolerated.
- **Metreleptin in an Italian boy (c.1076dupC, 0.06 mg/kg/day).** His lipids and insulin resistance improved within 2 months and his fatty liver improved by 1 year. "Seizure frequency decreased but was not eliminated" (Pedicelli et al., *Ital J Pediatr* 2020, **PMID 33099310**). The authors note that they could not fully exclude CGL2.
- **Antiseizure drugs** (levetiracetam, topiramate, valproate and others). Seizures are often refractory. ACTH gave "without much success," the ketogenic diet showed no clear benefit, and vagus nerve stimulation gave temporary improvement (PMID 33916074).
- **Supportive care.** A diet low in fat and simple sugars, a PEG feeding tube, and physiotherapy, occupational and speech therapy within multidisciplinary care.
- **Gene, cell, RNA or antisense (ASO) therapy and clinical trials.** No published or registered intervention for this disease was found. A splice-correcting ASO approach would be a logical option given the mechanism, but this is my inference and has not been reported. AAV delivery of BSCL2 has restored fat tissue in Bscl2 knockout (CGL2) mice ([Mol Ther Methods Clin Dev 2022](https://doaj.org/article/d43c02e6cbf049fbb35281ccc31309ac)), but it has not been tested in a Celia's encephalopathy model.
- **Pharmacogenomics.** None.

---

## 13. Prevention

- **Primary.** Genetic counseling for carrier parents, who have a 25% recurrence risk with each pregnancy. Prenatal or preimplantation testing is possible once the family variants are known.
- **Secondary.** Early molecular diagnosis in infants with generalized lipodystrophy, which may allow early metreleptin (unproven).
- **Tertiary.** Metabolic control, seizure management and prevention of aspiration.
- **Not applicable.** Vaccines, public-health measures and environmental interventions.

---

## 14. Other species and natural disease

No naturally occurring disease has been reported in animals; nothing was found in OMIA. Seipin is conserved from yeast to mammals. The mouse orthologue is Bscl2. A 2022 review covers seipin across experimental animal models (*Biomolecules* 2022, PMID 35740965). There is no zoonotic relevance.

---

## 15. Model organisms

- **Celia knock-in mouse.** Global knock-in of the aberrant human BSCL2 transcript (Cre/loxP).
  - "Around 12% of homozygous and 5.4% of heterozygous knock-in mice showed severe neurological symptoms early in life," with dramatically shortened lifespan, lower brain glucose uptake, patchy Purkinje cell loss and intranuclear inclusions in cerebellar cortex cells.
  - The authors call it "the first murine model of Celia's encephalopathy which partially recapitulates the phenotype" (Cobelo-Gómez et al., *Neurobiol Dis* 2023;187, **PMID 37717662**).
  - **Limitations.** Low penetrance. Cerebellar rather than caudate predominance. Neurological symptoms in heterozygotes, unlike human carriers.
- **The same Celia knock-in and a Bscl2 knockout** both develop MASLD with higher Fgf21. The knockout mice have more severe ballooning and fibrosis (PMID 41465464).
- **Cell models.** Patient fibroblasts and preadipocytes; adipose-derived mesenchymal stem cells; cell lines overexpressing Celia seipin (PMIDs 26282322, 30903322; PLoS ONE 2016).
- **Not found.** No zebrafish, fly or iPSC-neuron Celia models were found in this search.

---

## Key references (PMIDs from Europe PMC metadata unless noted)

| PMID | Reference |
|---|---|
| 23564749 | Guillén-Navarro et al., *J Med Genet* 2013 |
| 26282322 | Ruiz-Riquelme et al., *Neurobiol Dis* 2015 |
| 27391332 (unverified) | Sánchez-Iglesias et al., *PLoS ONE* 2016, doi:10.1371/journal.pone.0158874 |
| 27632409 | Opri et al., *Seizure* 2016 |
| 29367704 | Araújo-Vilar et al., *Eur J Hum Genet* 2018 |
| 30447390 | Sánchez-Iglesias et al., *Neuroscience* 2019 |
| 30903322 | Sánchez-Iglesias et al., *Neurogenetics* 2019 |
| 31369919 | Fernández-Marmiesse et al., *Seizure* 2019 |
| 33099310 | Pedicelli et al., *Ital J Pediatr* 2020 |
| 33916074 | Sánchez-Iglesias et al., *J Clin Med* 2021 (review) |
| 37717662 | Cobelo-Gómez et al., *Neurobiol Dis* 2023 |
| 40092559 | Wang et al., *Front Genet* 2025 |
| 41465464 | Cobelo-Gómez et al., *Int J Mol Sci* 2025 |

**Sources consulted:** [PMC8037292](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8037292/) (via Europe PMC), [OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/615924), [KEGG H03121](https://www.kegg.jp/entry/H03121), [Frontiers 2025](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2025.1528563/full), [PubMed 37717662](https://pubmed.ncbi.nlm.nih.gov/37717662/), [PubMed 26282322](https://pubmed.ncbi.nlm.nih.gov/26282322/), [PubMed 30903322](https://pubmed.ncbi.nlm.nih.gov/30903322/), [PMC4938205](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4938205/), [PMC7585287](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7585287/), [PMC5839047](https://pmc.ncbi.nlm.nih.gov/articles/PMC5839047), [MDPI IJMS 2025](https://www.mdpi.com/1422-0067/26/24/12037), [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/12458), [MedGen](https://https.ncbi.nlm.nih.gov/medgen/863137), [GTR](https://https.ncbi.nlm.nih.gov/gtr/conditions/C4014700), [Biomolecules 2022 review](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9221541/), [Mol Ther Methods Clin Dev 2022](https://doaj.org/article/d43c02e6cbf049fbb35281ccc31309ac), [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 32 |
| Resolved | 32 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 3 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 32 |
| On topic | 25 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:27391332`: "significantly reduced expression of the BSCL2 transcript without exon 7, by 34 to 63%"
  - closest text in source: "RESULTS: the treatment of preadipocytes with unsaturated fatty acids significantly reduced the expression of the BSCL2 transcript without exon 7 by 34 to 63%"
- `PMID:26282322` *(abstract only)*: "a new protein misfolding neurodegenerative disease"
  - closest text in source: "Celia's Encephalopathy (MIM #615924) is a recently discovered fatal neurodegenerative syndrome associated with a new BSCL2 mutation (c.985C>T) that results in an aberrant isoform of seipin (Celia seipin)"
- `PMID:23564749`: "severe neurone loss, astrogliosis and intranuclear changes in the brain"
  - closest text in source: "Neuropathological studies showed severe neurone loss, astrogliosis and intranuclear ubiquitin(+) aggregates in neurones from multiple cortical regions and in the caudate nucleus"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1371/journal.pone.0158874`: "significantly reduced expression of the BSCL2 transcript without exon 7, by 34 to 63%"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014402` (2 mentions) - the report calls it "MONDO"; MONDO calls it **severe neurodegenerative syndrome with lipodystrophy**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `HSA`, `ORPHA`.